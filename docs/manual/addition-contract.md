# Adding shuns and verifying interfaces

## Choose a device profile

`management_ip` is the SSH address. The interface in parentheses in
`show shun` is the one the device reports for that block. These are separate
settings. For example, a device with two uplinks could report the following
rows in the same read.

```text
shun (outside_907) 198.51.100.251 0.0.0.0 0 0 0
shun (isp-b) 198.51.100.252 0.0.0.0 0 0 0
```

Maintain a separate list for each FTD in `deploy/devices.json`. For example,
the first device below has those two uplinks and the second uses different
names. Only the relevant fields are shown. Keep each device's own management
address and pinned SSH host key in the full inventory.

```json
[
  {
    "id": 1,
    "hostname": "branch-01",
    "allowed_interfaces": ["outside_907", "isp-b"],
    "read_only_interfaces": ["management"],
    "addition_profile": "single-vf-allowlisted-v1"
  },
  {
    "id": 2,
    "hostname": "branch-02",
    "allowed_interfaces": ["WAN2", "branch.internet"],
    "addition_profile": "single-vf-allowlisted-v1"
  }
]
```

These names are synthetic examples. Copy the exact, case-sensitive name
inside the parentheses without the parentheses themselves. Each name starts
with an ASCII letter and uses up to 64 ASCII letters, digits or `/._-` in total.
There is no automatic discovery or wildcard matching. In this example a row
on `outside_907` is accepted on `branch-01` and rejected on `branch-02`.
The writable list controls removal and verification of newly created blocks.
The service sends only `shun <IPv4>`. It cannot force FTD to choose an
interface. Review every allowed name before enabling this profile.

| Inventory value | Verification behavior |
| --- | --- |
| Missing or `null` | ADD disabled. The continuous managed runtime requires a profile for every enabled device. |
| `single-vf-allowlisted-v1` | Require one source-only row per new IP on an explicitly allowed interface. Different IPs may use different interfaces. Validate creation on each selected FTD before importing. |
| `fpr1010-766-single-vf-management-v1` | Original desk-lab profile. Require exactly `management` for every new IP, even if additional names are allowed for reads and removal. |

Both profiles require the same exact `single_vf` response. An unknown interface
anywhere in a complete read invalidates the snapshot. If a newly added IP
appears on multiple interfaces, immediate verification fails. Inspect the
device output and inventory before recovery. Do not add a wildcard, retry
an uncertain write or clear the held session by editing SQLite.

### Monitor an interface without removing blocks

Use the optional `read_only_interfaces` list on the relevant device. In
the example, branch-01 accepts observations on all three interfaces. Only
`outside_907` and `isp-b` permit removal or immediate ADD verification.
The two lists must be disjoint and contain unique, exact names. Omit the
read-only list or use `[]` for the original behavior. The writable list
must still contain at least one name.

**Read-only** applies to the entire IP on that device while any matching
row uses a read-only interface. This includes a block seen on both a writable
and a read-only interface. Other devices decide independently. Automatic
unblocking skips that device/IP, including for Protected IPs. A combined
unblock or import cleanup containing such a target is refused in full.
Use individual actions on other writable devices if needed.

A complete read that no longer contains the block clears the observation.
The setting does not retire managed rules. Check both scheduling pauses
before a reboot or interface change. A missing managed block may return
when additions resume. FTD chooses the interface for a new block, so a
read-only name cannot prevent FTD from placing a new block there. Such a
row cannot verify creation. Keep additions paused until routing is suitable.

### When the agent rejects an interface

Inspect the agent log for `outside the configured allowlist`. From v0.19.1
the reason lists up to four distinct unexpected names from well-formed shun
rows. The suffix `(more omitted)` means additional names were present.
Malformed names and raw CLI output are withheld. The entire read still fails.

Check older entries as well as the current uplink names. A block created
before an interface change can still appear under a different name. Confirm
the actual scope with the device owner before editing the list. Adding an
interface to `allowed_interfaces` also permits scoped removal and can permit
ADD verification on it. Use `read_only_interfaces` for observations alone.
Follow [queue recovery](queue-recovery.md) separately if a write was interrupted.

## Add or rename an interface

1. Confirm the names on the affected FTD. If old and new names can both
   appear during a transition, list both only while both are authorized.
2. [Drain the API and then the agent](agent-shutdown.md). Preserve any held
   operation for review. Editing the inventory cannot resolve uncertain writes.
3. Update the matching device's writable and read-only lists. Keep its stable ID.
   On first opt-in, select the profile above and use compatible API and agent
   builds. Both services must mount the same inventory.
4. Run `ftd-shun-agent --check-config` and `ftd-shun-api --check` using the
   updated file in the configured managed runtime. These checks are local.
   Recreate the agent first, then the API. Neither service hot-reloads this
   file. Recreating also picks up a file replaced by an editor on the host.
5. Check the next complete read for this device. Remove an obsolete name
   once it no longer appears, following the same procedure. Validate the
   actual acknowledgement, mapping and cleanup before a large import.

## Agent contract

The original v3 flow verifies a single target. [Grouped cycles](batch-additions.md)
verify pending targets together. A verified receipt returns the actual interface
of each IP in request order. Deferred v7 settlement can record observed presence
without proof of creation. See [Deferred confirmation](deferred-confirmation.md).
The agent requires explicit cycle, large-read and addition gates. Unknown
profiles and invalid allowlists fail startup before SSH. The tracked inventory
example keeps additions disabled.

Python `UnixAgentClient(..., large_snapshots=True, additions_enabled=True)`
explicitly selects v3. It is a low-level transport, not an application write
route: API construction passes this option only under its independent execution
gate and exact validated device set; the agent flag alone cannot activate it.
Do not run an independent writer beside
the leased worker. Future scoped validation must coordinate exclusive execution
and authorization; this manual does not authorize an ad-hoc RPC/device write.

## Original lab evidence

Current evidence is operator-observed FPR1010 / FTD 7.6.6 Basic-user
creation of an initially absent `198.51.100.251`, followed by scoped cleanup.
It returned context `single_vf` and the source-only row on `management`.
The separately approved repeated-add transcript returned the identical success
text twice, with one identical target row after each and absence after cleanup.
That visible behavior does not reveal hidden counter/age changes. Both are
operator-provided observations under the previously reported profile, not
independently re-read model/version/role or service-executed additions.
That does not prove data-plane blocking or support on another device/version.

Agent-owned inventory must explicitly opt a device into a reviewed
creation profile; missing/unknown/disabled profile means no addition. The
existing removal-interface allowlist is not a creation profile. Never select
the first allowlisted interface or silently assume `management` for the fleet.
The original lab profile binds the recorded context and exact interface.
The allowlisted profile binds the same context and the configured set of names.
Validate the actual behavior on each supported device configuration.

The API supplies only a typed IPv4 target on the device-bound cycle. Neither
interface/context, CLI, a route, a destination/port selector nor raw source text
may occur in an ADD request. The SSH sender constructs only the
fixed source-only command form; it must not offer a generic execution method.

## Per-target evidence and outcomes

1. The agent independently validates profile, cycle limits and reserve before
   the target read. The gated worker revalidates captured authorization and live
   policy before each claim; it shares the original lease/cutoff/cooldown.
   Read and strictly parse `show shun <target>` in the existing
   session. Unknown text/interface, a different target or duplicate row is an
   error, never an empty preflight.
2. Any valid already-present target on an allowlisted interface is **Already
   present**: do not write, replace fields, relabel origin or claim import
   ownership. A duplicate import is not a request to repair or broaden a shun.
   Recorded repeat-add success text is identical to initial creation, so do
   not infer creation/no-op from acknowledgement or replace the preflight.
3. Only an observed absent target is eligible for one write. Bind the response
   to the same target and reviewed profile; the recorded acknowledgement is
   exactly these ordered nonempty lines after shell echo/prompt removal:

   ```text
   Shun 198.51.100.251 added in context: single_vf
   Shun 198.51.100.251 successful
   ```

   LF/CRLF, surrounding ASCII whitespace and empty lines are allowed. Different
   target/context/wording, partial/duplicate/reversed success, warnings/errors,
   control sequences, non-ASCII or extra lines fail closed. Acknowledgement is
   not verification. Target/write evidence retains the 64 KiB limit.
4. Require a subsequent fresh target read with exactly one expected interface
   and the exact source-only fields `0.0.0.0 0 0 0`. The general observation DTO
   omits these fields; comparing target/interface alone is insufficient. Absent,
   extra, more-specific or unexpected state is not verified creation.
5. Only valid acknowledgement plus valid post-read yields **Verified creation**
   for this operation/current occurrence. It does not prove exclusive ownership
   against another administrator racing outside the service or actual traffic
   blocking. Later external reappearance must not inherit import provenance.

Timeout/loss/unknown output after possible dispatch is **UNVERIFIED**: retain
the attempt/audit and last observations; never resend or automatically undo it.
A later complete snapshot can update observed presence, but must not promote
an uncertain import to verified creation or requeue it. Unknown acknowledgement
is a terminal error, not permission for a second write or a guessed parser.

## Exact versioned wire extension

Use cycle version `03`, retaining the peer-checked UDS, one pinned SSH session
and device-bound ordering. Require the separately validated large-read mode.
BEGIN/SNAPSHOT/REMOVE/END retain their request layouts with version `03`;
snapshot streams retain manifest/chunks/end but bind every envelope to version
`03`. Shared Python/Rust vectors cover requests, addition results and framed
snapshots. Default v2 decoders reject v3 unless selected explicitly. No auto-
negotiation or downgrade; old/disabled agent rejection aborts before ADD.

| ADD frame | Exact bytes |
| --- | --- |
| Request, 7 bytes | `14 03 seq:u8 IPv4:4` |
| Already present, 5 bytes | `00 03 14 seq 00` |
| Verified creation, 6 + name length | `00 03 14 seq 01 length:u8 interface:ASCII` |
| Deferred before any write, 4 bytes | `02 03 14 seq` |

The returned interface is agent-observed/profile-validated, not API-selected;
length is 1–64 and the existing strict name grammar applies. Reject unknown
outcomes, wrong binding, extra/truncated bytes or invalid names. Rejection/loss
is never a no-op or a signal to retry. No standalone legacy ADD opcode is
implemented: additions share the serialized cycle with reads/removals.

## Shared budgets and queue/provenance follow-up

The 16-step limit is a **combined ADD/REMOVE attempt limit**,
including no-ops and deferred attempts, not 16 of each. Keep 64 CLI commands,
120 seconds, one optional priority snapshot, the 45-second/configured step
bound, 15-second prompt waits, absolute IPC deadlines and persisted cooldown.
Reserve target read + possible write + target verification + final full read
(four commands), and a full step plus final-read time, before starting ADD.
Only explicit pre-write deferral can return a claimed job to QUEUED; verification
and END cannot be sacrificed to start another target. A priority refresh waits
for the current operation/verification and uses the same session and reserve.

The cycle tracks entry count from each complete full read and its own verified
changes. After an absent preflight, ADD fails before writing when that count
already reaches 200,000 (matching expanded snapshot bounds); an existing target
can still return no-op. This cannot
exclude external administrators racing new entries. An oversized/failed final
snapshot still fails closed without replaying/undoing an earlier verified add.
At most one ADD command is issued for a step. Any step failure aborts the session;
only exact pre-write deferral returns a reusable non-success result.

Staged private admission is atomic, idempotent and role protected. BFF
submission enforces CSRF and explicit frozen review; bind explicit
canonical targets, selected devices, actor, label/reason and policy revision to
confirmation. A local preview is never write authority. Recheck enabled Protected
IPs at admission and claim, current snapshot capacity, cancellation and short
authorization expiry. Respect existing pending-work limits without silently
accepting a truncated batch. Opposite add/remove intentions require explicit
serialization/conflict semantics; do not coalesce them as the same operation.

The [staged admission increment](import-admission.md) supplies operation kind,
immutable batch/request linkage, per-occurrence verified-add attribution,
Already-present/no-op distinction, opposite-action rejection and bounded progress.
Its default-off admission flag does not enable the independent execution gate
or select v3. See [Import Execution](import-execution.md) for the worker path.
Legacy one-time imports remain historical. Current managed rules can restore
missing blocks until their maintenance is retired.
SQLite events and sanitized structured logs must distinguish accepted, no-op,
verified, refused and uncertain outcomes without logging pasted source.

## Validation and operational impact

Tests cover exact acknowledgement, target/context binding, unexpected
fields/interfaces, duplicate/pre-existing records, missing verification, bounds,
control characters and malformed evidence. Production protocol regressions
assert no standalone ADD, refusal in v1/v2, explicit selector and gate rejection.
A captured direct-CLI
duplicate fixture checks identical acknowledgements, unchanged visible target
rows, no creation attribution for an already-present target, and scoped cleanup.
These local regressions do not independently reproduce real duplicate behavior
or validate timers/SSH dispatch, queue provenance, hidden state or traffic.

Real local SeqPacket tests cover one v3 connection, mixed add/no-op/remove/read,
wrong/malformed response, timeout, no fallback/replay, large complete framed
reads and version binding. Fake consoles test combined attempt/command/time
reserves, no writes for pre-existing targets, profile/capacity rejection and
verification uncertainty. They are not live SSH/timing/traffic evidence.

Agent cycle JSON logs include addition/combined attempt counts. Per-ADD events
are `agent.add_shun.verified`, `.noop`, `.deferred`, or `.failed` with device,
sequence, target and a sanitized reason, never raw Cisco output. Agent-verified
logging precedes response transfer: a lost response can still be UNVERIFIED at
the client, and must not cause replay or inferred database provenance.

## Deployment and rollback

For the allowlisted profile, drain API work before replacing the agent. Verify
that the paired API and agent accept the reviewed inventory while stopped.
An older image cannot read the new profile. Restore a compatible inventory
before rollback only if it still matches actual device behavior. Leave writes
stopped if that is uncertain. Changing the profile cannot settle earlier jobs.

### Historical v3 rollout

For the agent/transport-only rollout, preserve paired API/agent images and a
SQLite-safe backup. No schema/data reset is needed. Stop the API executor before agent replacement, upgrade the pair
with ADD disabled and actual inventory unchanged, then restart without another
writer. Web needs no rebuild. v1/v2 traffic remains compatible; normal API
selection cannot activate v3. Keep all existing lab/production release gates.
With queued execution configured, explicit eligible devices select v3 only;
keep that independent API flag false in a disabled-mode rollout. Follow
[Import Execution](import-execution.md#deployment-and-rollback) for this update.
For the subsequent API/Web provenance migration, follow
[Import Admission](import-admission.md#migration-deployment-and-rollback)
instead; preserve its additive schema and suspend pending ADD before downgrade.

Rollback stops API before agent replacement and restores the paired images;
keep the new flag false/absent and profiles absent for older agents. An old
strict inventory decoder rejects an unknown field even if null, so remove it
from an older agent's configuration if one was added. Actual existing inventory
is not changed by this increment. Never turn uncertain jobs into replayable work
or restore a database without the queue manual's suspension/review procedure.
A later scoped validation/import needs explicit device-change authorization;
upgrading this code alone performs no new test write or cleanup.
