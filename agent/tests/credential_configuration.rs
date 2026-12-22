//! Isolated process environment: no test mutates its parent's deployment settings.

use std::fs;
use std::os::unix::fs::DirBuilderExt;
use std::path::PathBuf;
use std::process::{Command, Output};
use std::time::{SystemTime, UNIX_EPOCH};

use anyhow::{Context, Result};

struct Fixture(PathBuf);

impl Fixture {
    fn new() -> Result<Self> {
        let dir = std::env::temp_dir().join(format!(
            "ftd-agent-config-{}-{}",
            std::process::id(),
            SystemTime::now().duration_since(UNIX_EPOCH)?.as_nanos()
        ));
        fs::DirBuilder::new().mode(0o700).create(&dir)?;
        fs::write(
            dir.join("devices.json"),
            serde_json::to_vec(&serde_json::json!([{
                "id": 1, "hostname": "synthetic-only", "management_ip": "192.0.2.1",
                "ssh_host_key": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
                "allowed_interfaces": ["management"]
            }]))?,
        )?;
        fs::write(dir.join("password"), "synthetic-secret-never-log")?;
        Ok(Self(dir))
    }

    fn command(&self) -> Command {
        let mut command = Command::new(env!("CARGO_BIN_EXE_ftd-shun-agent"));
        command
            .env_clear()
            .env("FTD_SHUN_DEVICE_INVENTORY", self.0.join("devices.json"))
            .env("FTD_SHUN_SSH_USERNAME", "synthetic-basic")
            .env("FTD_SHUN_SSH_PASSWORD_FILE", self.0.join("password"))
            .env("FTD_SHUN_AGENT_SOCKET", self.0.join("must-not-bind.sock"));
        command
    }

    fn run(&self, command: &mut Command) -> Result<Output> {
        let output = command.arg("--check-config").output()?;
        assert!(!self.0.join("must-not-bind.sock").exists());
        for buffer in [&output.stdout, &output.stderr] {
            assert!(!String::from_utf8_lossy(buffer).contains("synthetic-secret-never-log"));
        }
        Ok(output)
    }
}

impl Drop for Fixture {
    fn drop(&mut self) {
        // Only this private synthetic directory; never a deployment path.
        let _ = fs::remove_dir_all(&self.0);
    }
}

#[test]
fn compatibility_check_exits_without_socket_or_ssh() -> Result<()> {
    let fixture = Fixture::new()?;
    for explicit in [false, true] {
        let mut command = fixture.command();
        if explicit {
            command.env("FTD_SHUN_SSH_CREDENTIALS_MODE", "shared");
        }
        let output = fixture.run(&mut command)?;
        assert!(output.status.success());
        let result: serde_json::Value = serde_json::from_slice(&output.stdout)?;
        assert_eq!(result["credential_mode"], "shared");
        assert_eq!(result["devices"], 1);
        assert_eq!(result["max_concurrent_devices"], 1);
        assert_eq!(result["persistent_pending_journal"], false);
    }
    Ok(())
}

#[test]
fn optional_pending_journal_preflight_is_read_only_and_requires_deferred_v7() -> Result<()> {
    let fixture = Fixture::new()?;
    let directory = fixture.0.join("journal");
    fs::DirBuilder::new().mode(0o700).create(&directory)?;
    let configure = || {
        let mut command = fixture.command();
        command
            .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", "true")
            .env("FTD_SHUN_AGENT_ADDITIONS_ENABLED", "true")
            .env("FTD_SHUN_AGENT_CYCLES_ENABLED", "true")
            .env("FTD_SHUN_LARGE_SNAPSHOTS_ENABLED", "true")
            .env("FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED", "true")
            .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "7")
            .env("FTD_SHUN_AGENT_PENDING_JOURNAL_DIRECTORY", &directory);
        command
    };
    let output = fixture.run(&mut configure())?;
    assert!(output.status.success());
    let result: serde_json::Value = serde_json::from_slice(&output.stdout)?;
    assert_eq!(result["persistent_pending_journal"], true);
    assert_eq!(fs::read_dir(&directory)?.count(), 0);
    for value in ["", "relative", "/tmp/../private"] {
        assert!(
            !fixture
                .run(configure().env("FTD_SHUN_AGENT_PENDING_JOURNAL_DIRECTORY", value))?
                .status
                .success()
        );
    }
    assert!(
        !fixture
            .run(
                configure()
                    .env("FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED", "false")
                    .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "6")
            )?
            .status
            .success()
    );
    fs::write(
        directory.join("pending-completions.bin"),
        b"invalid retained evidence",
    )?;
    let before = fs::read(directory.join("pending-completions.bin"))?;
    assert!(!fixture.run(&mut configure())?.status.success());
    assert_eq!(fs::read(directory.join("pending-completions.bin"))?, before);
    assert_eq!(fs::read_dir(&directory)?.count(), 1);
    Ok(())
}

#[test]
fn extended_batch_profile_requires_canonical_selection_and_enabled_grouped_mode() -> Result<()> {
    let fixture = Fixture::new()?;
    for value in ["", "06", "+6", "6.0", " 6", "4", "7", "true"] {
        assert!(
            !fixture
                .run(
                    fixture
                        .command()
                        .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", value)
                )?
                .status
                .success()
        );
    }
    assert!(
        !fixture
            .run(
                fixture
                    .command()
                    .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "6")
            )?
            .status
            .success()
    );
    let mut command = fixture.command();
    command
        .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "6")
        .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", "true")
        .env("FTD_SHUN_AGENT_ADDITIONS_ENABLED", "true")
        .env("FTD_SHUN_AGENT_CYCLES_ENABLED", "true")
        .env("FTD_SHUN_LARGE_SNAPSHOTS_ENABLED", "true");
    assert!(fixture.run(&mut command)?.status.success());
    Ok(())
}

#[test]
fn deferred_profile_requires_its_own_literal_capability_and_version() -> Result<()> {
    let fixture = Fixture::new()?;
    let configure = || {
        let mut command = fixture.command();
        command
            .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", "true")
            .env("FTD_SHUN_AGENT_ADDITIONS_ENABLED", "true")
            .env("FTD_SHUN_AGENT_CYCLES_ENABLED", "true")
            .env("FTD_SHUN_LARGE_SNAPSHOTS_ENABLED", "true");
        command
    };
    for flag in ["false", "1", "True", " true", ""] {
        assert!(
            !fixture
                .run(
                    configure()
                        .env("FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED", flag)
                        .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "7")
                )?
                .status
                .success()
        );
    }
    for version in ["5", "6", "07", "+7", "7.0", " 7", ""] {
        assert!(
            !fixture
                .run(
                    configure()
                        .env("FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED", "true")
                        .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", version)
                )?
                .status
                .success()
        );
    }
    let output = fixture.run(
        configure()
            .env("FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED", "true")
            .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "7"),
    )?;
    assert!(output.status.success());
    let value: serde_json::Value = serde_json::from_slice(&output.stdout)?;
    assert_eq!(value["batch_session_version"], 7);
    assert_eq!(value["deferred_confirmation_enabled"], true);
    assert!(
        !fixture
            .run(
                fixture
                    .command()
                    .env("FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED", "true")
                    .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "7")
            )?
            .status
            .success()
    );
    Ok(())
}

#[test]
fn invalid_and_incomplete_per_device_mode_never_uses_valid_shared_credentials() -> Result<()> {
    let fixture = Fixture::new()?;
    for mode in ["", "per_device", "unexpected"] {
        let mut command = fixture.command();
        command.env("FTD_SHUN_SSH_CREDENTIALS_MODE", mode);
        assert!(!fixture.run(&mut command)?.status.success());
    }
    let mut command = fixture.command();
    command.env("FTD_SHUN_SSH_CREDENTIALS_MODE", "per-device");
    let output = fixture.run(&mut command)?;
    assert!(!output.status.success());
    assert!(String::from_utf8_lossy(&output.stderr).contains("FTD_SHUN_SSH_CREDENTIALS_FILE"));
    for raw in [b"[]".as_slice(), b"not-json", b"[{\"device_id\":true}]"] {
        let path = fixture.0.join("credentials.json");
        fs::write(&path, raw)?;
        let mut command = fixture.command();
        command
            .env("FTD_SHUN_SSH_CREDENTIALS_MODE", "per-device")
            .env("FTD_SHUN_SSH_CREDENTIALS_FILE", &path);
        assert!(!fixture.run(&mut command)?.status.success());
    }
    let mut command = fixture.command();
    command
        .env("FTD_SHUN_SSH_CREDENTIALS_MODE", "per-device")
        .env("FTD_SHUN_SSH_CREDENTIALS_FILE", fixture.0.join("absent"));
    assert!(!fixture.run(&mut command)?.status.success());
    Ok(())
}

#[test]
fn unknown_cli_arguments_do_not_start_a_listener() -> Result<()> {
    let fixture = Fixture::new()?;
    let output = fixture.command().arg("--unsupported").output()?;
    assert!(!output.status.success());
    assert!(String::from_utf8_lossy(&output.stderr).contains("usage:"));
    assert!(!fixture.0.join("must-not-bind.sock").exists());
    Ok(())
}

#[test]
fn zero_or_duplicate_inventory_identity_is_rejected_in_preflight() -> Result<()> {
    let fixture = Fixture::new()?;
    let path = fixture.0.join("devices.json");
    let original: serde_json::Value = serde_json::from_slice(&fs::read(&path)?)?;
    for duplicate in [false, true] {
        let mut inventory = original.clone();
        if duplicate {
            let mut second = inventory[0].clone();
            second["id"] = 2.into();
            inventory.as_array_mut().context("array")?.push(second);
        } else {
            inventory[0]["id"] = 0.into();
        }
        fs::write(&path, serde_json::to_vec(&inventory)?)?;
        assert!(!fixture.run(&mut fixture.command())?.status.success());
    }
    Ok(())
}

#[test]
fn bounded_agent_concurrency_is_preflight_only_and_does_not_enable_other_gates() -> Result<()> {
    let fixture = Fixture::new()?;
    for count in ["1", "4", "10"] {
        let mut command = fixture.command();
        command.env("FTD_SHUN_AGENT_MAX_CONCURRENT_DEVICES", count);
        let output = fixture.run(&mut command)?;
        assert!(output.status.success());
        let value: serde_json::Value = serde_json::from_slice(&output.stdout)?;
        assert_eq!(value["max_concurrent_devices"], count.parse::<u64>()?);
    }
    for count in ["0", "11", "", "01", "+2", "4 ", "invalid"] {
        let mut command = fixture.command();
        command.env("FTD_SHUN_AGENT_MAX_CONCURRENT_DEVICES", count);
        assert!(!fixture.run(&mut command)?.status.success());
    }
    let mut command = fixture.command();
    command
        .env("FTD_SHUN_AGENT_MAX_CONCURRENT_DEVICES", "4")
        .env("FTD_SHUN_AGENT_ADDITIONS_ENABLED", "true");
    let output = fixture.run(&mut command)?;
    assert!(!output.status.success());
    assert!(String::from_utf8_lossy(&output.stderr).contains("additions require both"));
    Ok(())
}

#[test]
fn batch_gate_is_literal_default_off_and_requires_existing_capabilities() -> Result<()> {
    let fixture = Fixture::new()?;
    for value in ["", "yes", "1", "TRUE", "true "] {
        let output = fixture.run(
            fixture
                .command()
                .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", value),
        )?;
        assert!(!output.status.success());
        assert!(
            String::from_utf8_lossy(&output.stderr)
                .contains("BATCH_ADDITIONS_ENABLED must be true or false")
        );
    }
    let output = fixture.run(
        fixture
            .command()
            .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", "true"),
    )?;
    assert!(!output.status.success());
    assert!(String::from_utf8_lossy(&output.stderr).contains("batch additions require"));
    for value in ["false", "true"] {
        let output = fixture.run(
            fixture
                .command()
                .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", value)
                .env("FTD_SHUN_AGENT_CYCLES_ENABLED", "true")
                .env("FTD_SHUN_LARGE_SNAPSHOTS_ENABLED", "true")
                .env("FTD_SHUN_AGENT_ADDITIONS_ENABLED", "true"),
        )?;
        assert!(output.status.success());
    }
    Ok(())
}

#[test]
fn explicit_allowlisted_profile_accepts_data_interfaces_without_management() -> Result<()> {
    let fixture = Fixture::new()?;
    let path = fixture.0.join("devices.json");
    let mut inventory: serde_json::Value = serde_json::from_slice(&fs::read(&path)?)?;
    for (profile, interfaces, expected) in [
        (
            "single-vf-allowlisted-v1",
            vec!["outside_907", "isp-b"],
            true,
        ),
        ("single-vf-allowlisted-v1", vec![], false),
        ("single-vf-allowlisted-v1", vec!["*"], false),
        ("single-vf-allowlisted-v1", vec!["isp-b", "isp-b"], false),
        ("single-vf-allowlisted-v2", vec!["outside_907"], false),
        (
            "fpr1010-766-single-vf-management-v1",
            vec!["outside_907"],
            false,
        ),
    ] {
        inventory[0]["addition_profile"] = serde_json::json!(profile);
        inventory[0]["allowed_interfaces"] = serde_json::json!(interfaces);
        fs::write(&path, serde_json::to_vec(&inventory)?)?;
        let output = fixture.run(
            fixture
                .command()
                .env("FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED", "true")
                .env("FTD_SHUN_AGENT_ADDITIONS_ENABLED", "true")
                .env("FTD_SHUN_AGENT_CYCLES_ENABLED", "true")
                .env("FTD_SHUN_LARGE_SNAPSHOTS_ENABLED", "true")
                .env("FTD_SHUN_AGENT_BATCH_SESSION_VERSION", "6"),
        )?;
        assert_eq!(
            output.status.success(),
            expected,
            "{profile} {interfaces:?}"
        );
    }
    Ok(())
}

#[test]
fn read_only_names_must_be_safe_unique_and_disjoint() -> Result<()> {
    let fixture = Fixture::new()?;
    let path = fixture.0.join("devices.json");
    let mut inventory: serde_json::Value = serde_json::from_slice(&fs::read(&path)?)?;
    for (names, expected) in [
        (vec!["inside", "outside"], true),
        (vec!["management"], false),
        (vec!["inside", "inside"], false),
        (vec!["outside *"], false),
    ] {
        inventory[0]["read_only_interfaces"] = serde_json::json!(names);
        fs::write(&path, serde_json::to_vec(&inventory)?)?;
        assert_eq!(
            fixture.run(&mut fixture.command())?.status.success(),
            expected
        );
    }
    Ok(())
}
