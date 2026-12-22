//! Acknowledged writes are pending until one complete, strict group observation.

use super::*;

pub(super) const VERSION: u8 = 4;
pub(super) const SHARED_END_VERSION: u8 = 5;
pub(super) const MULTI_GROUP_VERSION: u8 = 6;
// Experimental: configuration also requires the explicit deferred capability.
pub(super) const PENDING_END_VERSION: u8 = 7;
pub(super) const STAGE: u8 = 0x1a;
pub(super) const VERIFY: u8 = 0x1b;
pub(super) const VERIFY_END: u8 = 0x1c;
pub(super) const END_PENDING: u8 = 0x1d;
pub(super) const MAX_PENDING: usize = 16;
pub(super) const MAX_SEQUENCE: u8 = 34;

pub(super) fn supported(version: u8) -> bool {
    matches!(
        version,
        VERSION | SHARED_END_VERSION | MULTI_GROUP_VERSION | PENDING_END_VERSION
    )
}

pub(super) fn pending_end(targets: &[Ipv4Addr], sequence: u8, version: u8) -> Result<Vec<u8>> {
    if version != PENDING_END_VERSION
        || !(1..=cycle::max_sequence(version)).contains(&sequence)
        || targets.is_empty()
        || targets.len() > MAX_PENDING
        || targets.iter().collect::<BTreeSet<_>>().len() != targets.len()
    {
        bail!("invalid pending-only terminal scope");
    }
    // 06 is deliberately neither verified creation nor an observed snapshot.
    let mut packet = vec![6, version, END_PENDING, sequence, targets.len() as u8];
    for target in targets {
        packet.extend(target.octets());
    }
    Ok(packet)
}

pub(super) fn capacity(version: u8) -> usize {
    if version >= SHARED_END_VERSION {
        MAX_PENDING
    } else {
        8
    }
}

pub(super) struct VerifiedGroup {
    pub(super) entries: BTreeSet<ObservedShun>,
    // Ordered by the original pending claims, independent of CLI output order.
    verified: Vec<(Ipv4Addr, String)>,
}

pub(super) fn verify(
    output: &str,
    targets: &[Ipv4Addr],
    allowed: &BTreeSet<String>,
    profile: addition::Profile,
) -> Result<VerifiedGroup> {
    if output.len() > snapshot::MAX_OUTPUT_BYTES
        || !output
            .bytes()
            .all(|byte| byte.is_ascii_graphic() || matches!(byte, b' ' | b'\t' | b'\r' | b'\n'))
    {
        bail!("batch verification output exceeds its bound or contains unsupported characters");
    }
    if targets.is_empty()
        || targets.len() > MAX_PENDING
        || targets.iter().collect::<BTreeSet<_>>().len() != targets.len()
    {
        bail!("invalid pending addition scope");
    }
    profile.validate(allowed)?;
    // Parse the WHOLE bounded output first; unrelated malformed lines are fatal.
    // Preserve raw qualifiers: ObservedShun intentionally contains only IP/interface.
    let entries = parse_show_shun_entries(output, allowed)?;
    let wanted: BTreeSet<_> = targets.iter().copied().collect();
    let mut interfaces = BTreeMap::new();
    for line in output.lines().filter(|line| !line.trim().is_empty()) {
        let fields: Vec<_> = line.split_ascii_whitespace().collect();
        let ip: Ipv4Addr = fields.get(2).context("missing source address")?.parse()?;
        if wanted.contains(&ip) {
            let interface = addition::verify_creation(line, ip, allowed, profile)?;
            if interfaces.insert(ip, interface).is_some() {
                bail!("batch verification observed duplicate target scope");
            }
        }
    }
    let mut verified = Vec::with_capacity(targets.len());
    for ip in targets {
        let name = interfaces
            .remove(ip)
            .context("batch verification did not observe every pending target")?;
        verified.push((*ip, name));
    }
    Ok(VerifiedGroup { entries, verified })
}

impl VerifiedGroup {
    pub(super) fn require_writable(&self, allowed: &BTreeSet<String>) -> Result<()> {
        if self
            .verified
            .iter()
            .any(|(_, name)| !allowed.contains(name))
        {
            bail!("new shun was observed on a read-only interface");
        }
        Ok(())
    }

    pub(super) fn receipt(&self, sequence: u8, version: u8, opcode: u8) -> Vec<u8> {
        let mut packet = vec![0, version, opcode, sequence, self.verified.len() as u8];
        for (target, interface) in &self.verified {
            packet.extend(target.octets());
            packet.push(interface.len() as u8);
            packet.extend(interface.as_bytes());
        }
        packet
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn whole_snapshot_verifies_only_exact_pending_source_only_rows() -> Result<()> {
        let profile = addition::Profile::Fpr1010Management;
        let allowed = BTreeSet::from(["management".into(), "outside".into()]);
        let first = Ipv4Addr::new(198, 51, 100, 251);
        let second = Ipv4Addr::new(198, 51, 100, 252);
        let row = |ip| format!("shun (management) {ip} 0.0.0.0 0 0 0\n");
        let valid = format!(
            "{}{}shun (outside) 192.0.2.9 192.0.2.10 123 443 6\n",
            row(first),
            row(second)
        );
        assert_eq!(
            verify(&valid, &[first, second], &allowed, profile)?
                .entries
                .len(),
            3
        );
        for output in [
            row(first),
            format!("{valid}{}", row(first)),
            valid.replace("(management)", "(outside)"),
            valid.replace("0.0.0.0 0 0 0", "192.0.2.1 0 0 0"),
            valid.replace("0.0.0.0 0 0 0", "0.0.0.0 123 443 6"),
            format!("{valid}unexpected output\n"),
            format!("{valid}shun (unknown) 192.0.2.20 0.0.0.0 0 0 0\n"),
        ] {
            assert!(verify(&output, &[first, second], &allowed, profile).is_err());
        }
        for targets in [vec![], vec![first, first], vec![first; MAX_PENDING + 1]] {
            assert!(verify(&valid, &targets, &allowed, profile).is_err());
        }
        Ok(())
    }

    #[test]
    fn allowlisted_profile_still_rejects_unexpected_or_ambiguous_creation() -> Result<()> {
        let profile = addition::Profile::SingleVfAllowlisted;
        let allowed = BTreeSet::from(["outside_907".into(), "isp-b".into()]);
        let ip = Ipv4Addr::new(198, 51, 100, 251);
        let row = format!("shun (outside_907) {ip} 0.0.0.0 0 0 0\n");
        assert!(profile.validate(&BTreeSet::new()).is_err());
        assert!(
            addition::Profile::Fpr1010Management
                .validate(&allowed)
                .is_err()
        );
        assert!(
            addition::acknowledgement(
                &format!("Shun {ip} added in context: other\nShun {ip} successful"),
                ip,
                profile
            )
            .is_err()
        );
        for output in [
            String::new(),
            row.replace("outside_907", "management"),
            row.replace("outside_907", "unknown"),
            row.replace("outside_907", "unsafe name"),
            row.replace("0.0.0.0 0 0 0", "192.0.2.2 1 443 6"),
            format!("{row}{}", row.replace("outside_907", "isp-b")),
            format!("{row}{row}"),
            format!("{row}shun (unknown) 192.0.2.33 0.0.0.0 0 0 0\n"),
        ] {
            assert!(verify(&output, &[ip], &allowed, profile).is_err());
            assert!(addition::verify_creation(&output, ip, &allowed, profile).is_err());
        }
        assert_eq!(
            addition::verify_creation(&row, ip, &allowed, profile)?,
            "outside_907"
        );
        Ok(())
    }

    #[test]
    fn large_full_output_does_not_use_small_target_output_limit() -> Result<()> {
        let mut output = String::from("shun (management) 198.51.100.251 0.0.0.0 0 0 0\n");
        for n in 0..3000u32 {
            output.push_str(&format!(
                "shun (management) {} 0.0.0.0 0 0 0\n",
                Ipv4Addr::from(0xc6120000 + n)
            ));
        }
        assert!(output.len() > MAX_CISCO_OUTPUT_BYTES);
        assert_eq!(
            verify(
                &output,
                &[Ipv4Addr::new(198, 51, 100, 251)],
                &BTreeSet::from(["management".into()]),
                addition::Profile::Fpr1010Management
            )?
            .entries
            .len(),
            3001
        );
        Ok(())
    }
}
