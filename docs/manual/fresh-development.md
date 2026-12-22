# Fresh Working-Version Lab

## Purpose and scope

Use this path for the current unreleased internal lab. It creates a separate
complete v2 database, not a converter/reset of the old development store. Keep
the old file/volume and matching images privately. No queues, observations,
receipts or standing authority are adopted from it.

`continuous-managed` connects the existing managed-import, adoption, restoration,
ready/ordered removal and cancellation workflows to one continuous fenced owner.
The default selector remains `legacy`. This is not production acceptance,
Emergency Purge, automatic uncertainty recovery or multi-device/load validation.

## 1. Prepare a new database

Install the current package, select an existing private destination directory and
an absolute public inventory path. The initializer never reads `.env`, credentials
or SSH. Example host setup (choose actual absolute private paths):

```bash
ftd-shun-dev-init \
  --database /private/lab/managed-v2.db \
  --inventory /private/lab/devices.json \
  --concurrency 1
```

The directory must already exist. The destination must not exist, including a
symlink. Setup builds privately in that directory, validates the exact storage,
checkpoints SQLite and exclusively publishes a complete mode-0600 file. There is
no overwrite/reset option. On error, inspect any retained destination instead of
deleting it or assuming initialization failed before publication.

SQLite also needs a writable temporary directory for schema work. The existing
Compose `/tmp` tmpfs supplies it; reproduce that mount in read-only-container
smoke tests instead of mounting only the destination volume.

The profile accepts 1–10 total public devices, including disabled IDs. The sealed
enabled scope/concurrency must fit the real agent. It includes ordered removal
and its shared promoter. Initial empty desired execution is ready, but no policy
or device work exists: each new standing import still needs explicit user consent
and a later complete fresh read. The maintenance audit uses a real labelled
`maintenance:development-setup` actor, not an invented Web login.

Optional `--protection-from /private/lab/old-state.db` reads only validated current
Protected-IP address/name/comment/enabled settings. Disabled rows remain disabled;
new audit records identify this settings copy. It never imports legacy environment
policy or old managed generations/jobs/history. Omit it for a completely empty
policy. The source is opened readonly and is not converted or reset.

### Optional deferred-confirmation development storage

The default `--profile verified` preserves the executable verified-read setup
used by the steps below. To prepare a **separate** database for deferred-v7
development, explicitly select:

```bash
ftd-shun-dev-init \
  --database /private/lab/deferred-development.db \
  --inventory /private/lab/devices.json \
  --concurrency 1 \
  --profile deferred-confirmation \
  --actor deferred-development-setup
```

This builds the existing exact pending-evidence/execution/retry profile before
ordered cleanup, then includes its promoter and both independent pause controls.
Jobs, managed targets and observations start empty. The output and setup event
identify `profile=deferred-confirmation`; the same exclusive publication, private
permissions, race checks and explicit settings-only copy apply. No old database,
queue, history or managed policy is converted or reused.

**Storage preparation does not enable v7.** The ordinary verified worker refuses
this database. Matched v0.5.0 API/agent may explicitly select it with the separate
deferred capability and version7; protocol selection alone refuses. Do not point
the running lab at it as part of this command. General crash recovery and bounded
real-device acceptance remain unfinished. Follow
[Deferred First Confirmation](deferred-confirmation.md#explicit-configured-selection-v050-2026-11-12).

## 2. Select the executable profile

Set `FTD_SHUN_API_RUNTIME=continuous-managed` independently for API and Web.
Require socket mode, cycles, large snapshots, development authentication off and
matching declared agent capacity. Every enabled inventory device must have an
explicit supported ADD profile. For a device using data interfaces, follow
[Choose a device profile](addition-contract.md#choose-a-device-profile).
The following historical setting is specific to the original management-only
desk FPR1010/FTD 7.6.6 fixture.

```json
"addition_profile": "fpr1010-766-single-vf-management-v1"
```

Keep its `management` interface allowlisted and its existing stable ID/address/pin.
Do not assign this profile to an unvalidated model/version. The agent independently
requires `FTD_SHUN_AGENT_ADDITIONS_ENABLED=true`, cycles and large reads; there is
no downgrade when it refuses. Credentials remain exclusively in the agent.

Keep **legacy** import admission/execution, managed-policy/removal admission,
restoration and cleanup-worker switches false. The v2 selector supplies its own
exact scoped capabilities; it does not run an additional legacy scheduler. API
startup freezes/rechecks the complete public projection against retained devices.
Missing/incompatible storage or changed trust/identity refuses, never initializes.

## 3. Compose cutover

The opt-in `deploy/compose.managed-lab.yml` keeps the existing state volume but
selects `/var/lib/ftd-shun-manager/managed-v2.db`, leaving `state.db` intact. It
changes only API/Web selection and agent semantic protocol gates, not credentials,
authentication, networking or published ports. Use the same overlays for every
command after cutover. From the repository root:

```bash
dc() {
  docker compose --env-file .env \
    -f deploy/compose.yml -f deploy/compose.local-lab.yml \
    -f deploy/compose.managed-lab.yml "$@"
}
dc build api web agent
```

First retain the previous API/Web/agent image IDs or local rollback tags. Inspect
the old private queue/policy and drain work; do not abandon unknown or running
operations simply by changing files. Stop Web/API gracefully, then agent once
remote work has settled. The retained old `state.db` becomes an inactive archive;
use SQLite's backup API for an additional backup rather than copying a live main
file without its WAL. Never use `down -v`.

Create the absent new file with no other owner (include the final option only if
explicitly carrying Protected-IP settings):

```bash
dc run --rm --no-deps api ftd-shun-dev-init \
  --database /var/lib/ftd-shun-manager/managed-v2.db \
  --inventory /etc/ftd-shun-manager/devices.json \
  --concurrency 1 \
  --protection-from /var/lib/ftd-shun-manager/state.db
dc run --rm --no-deps api ftd-shun-api --check
dc up -d --no-deps agent api web
```

The check performs no RPC, policy grant or startup migration. It is not an agent
reachability test. API startup may execute already authorized work on the selected
new profile and automatic protected removals. Use exactly one owning API process;
never multiple Uvicorn workers or old/new schedulers simultaneously.

## 4. Verify and use

Inspect private `/api/v1/status`: `runtime_mode=continuous-managed`,
`bulk_execution_enabled=true`, matching scoped v2 admission flags, device freshness
and honest errors. The old generic `manual_mutations_available` and
`managed_workflows_available` flags remain false because **legacy** write routes
remain refused. Use the v2 controls shown by their separate capability flags.

In Web, open **Imports**, paste/select devices, review diagnostics and confirm the
explicit recurring-policy consent and accepted pair count. Invalid/protected IPs
are excluded and reported; an observed unmanaged target is adopted, not rewritten.
The shared worker reads fresh state, admits bounded portions and verifies writes;
it does not dump a 100000-job backlog into the queue. Confirmed disappearance of
managed targets permits restoration. Unknown ADD never receives blind replay.

For unblocking, use the frozen device/fleet removal review; retire authority and
queue REMOVE together. Ordered removal explicitly waits behind captured current
ADD evidence. Cancel an import to stop uncompleted work while retaining already
applied/adopted targets. Stop-maintaining alone does not remove the device entry.

Enabling protection permanently retires matching managed authority and initiates
protected cleanup. Disabling/deleting protection never re-enables that policy.
Check both the durable receipt and current device state; saved policy/queued work
is not verified device success. Ordinary synthetic tests do not establish load,
data-plane or production acceptance.

Restoration retains the existing per-pair retry controls: at least 300 seconds
between attempt admissions and at most three within an hour. A disappearance
immediately after creation can therefore wait beyond the next refresh; a read
during backoff is not failed restoration and does not authorize a timer override.
The baseline is still 300 seconds and interactive reads retain their 60-second
floor. A refresh requests new evidence, not replay of a previous ADD.

New changed managed imports now request their first scoped scan automatically
after commit. No separate refresh click or 300-second baseline wait is required.
The scan still needs the minimum read spacing and available fence, and only a
read started after the newest consent notification can satisfy it. Replay and
unchanged imports add no demand. Per-IP restoration backoff remains separate.

## 5. Rollback without overwriting data

Gracefully stop/drain Web/API and then agent; inspect unresolved/current work
before switching. Retain the new DB as well. Restore matching old images,
inventory metadata and the old two-file Compose selection targeting `state.db`;
leave v2 files untouched. Never run a legacy image against fenced v2 storage or
restore an old authority snapshot over live v2 jobs to bypass uncertainty.

If new device mutations have occurred, a configuration rollback does not undo
them: inspect/clean the exact new targets through semantic verified operations
and retire their new authority first. Do not replay archived queues or erase
evidence. For continued v2 operation use a compatible image/profile, not legacy.

## Validation

### Current desk lab activation — 2026-10-30

The lab now uses the three-file Compose selection above and `managed-v2.db`.
Legacy `state.db` remains an inactive, logically unchanged archive, with checked
`state.pre-v2-20261030.db` beside it. All three current Protected-IP settings were
explicitly copied; credentials and pins were retained. The existing device-1
profile is enabled for managed work, not as a production/fleet acceptance claim.

A new trusted-host `maintenance:lab-v2-20261030` fixture on TEST-NET `.253`
completed VERIFIED creation, controlled disappearance, automatic restoration
after normal backoff and exact v2 combined retirement/removal. Independent agent
reads confirmed presence before the controlled disappearance and final absence.
The original standing request replays only its historical receipt, including
after retirement. Keep its evidence and retired generation; do not reuse it as
new authority. The fixture does not cover 10000-address load or multiple devices.

The post-cleanup API restart read at `2026-10-30T12:54:44Z` confirmed no re-add:
zero active managed targets, exactly two VERIFIED ADD jobs and one VERIFIED REMOVE,
no error and an idle device lease. The original import diagnosed one duplicate,
one invalid row and two excluded protected targets. Ordinary refresh hints were
used during the original activation to obtain new evidence after consent/backoff.
The subsequent first-scan increment above removes the extra-click/baseline
dependency for changed imports, not normal 300/60s spacing or restoration backoff.

### First-scan lab acceptance — 2026-10-30

Only API was updated, retaining compatible rollback image
`ftd-shun-api:lab-pre-first-scan-20261030`; no schema/configuration/agent changes.
A new labelled `.254` fixture was confirmed with 282 seconds to baseline and no
manual demand. The first scan started after the normal 60-second floor; ADD was
VERIFIED at `13:53:44.526Z`, before the original `13:57:21Z` baseline. New API logs
show zero refresh-hint POSTs. Replaying consent scheduled no scan. Exact v2 cleanup
was VERIFIED at `13:54:32.641Z`; independent full agent read was empty, generation
1 retired and no pending scan after replay. Both `.253` and `.254` are now closed
historical fixtures, not reusable authority. This remains one-device lab evidence.

### Local pre-BEGIN recovery rollout — 2026-10-30

Only API was updated, retaining `ftd-shun-api:lab-pre-unsubmitted-20261030` for
code-only rollback. No schema/configuration/agent/Web changes or new device test
mutations. After graceful API drain/replacement, the real startup read succeeded
at `18:15:02Z`; all five jobs remain VERIFIED, managed targets retired, lease IDLE
and three Protected-IP settings unchanged. Web health/auth boundaries still pass.

Local socket connection failures before any BEGIN send now retry automatically
with capped backoff. Those failures were validated synthetically, not induced on
the live stack. This does not recover submitted SSH/unknown-write failures or
clear old holds. See [Continuous Dispatch](continuous-dispatch.md#failure-backoff-and-shutdown).
Rollback needs no data restore; older images lose this automatic local retry.

### Proven opening-recovery rollout — 2026-10-30

API and agent now use [exact BEGIN `17` opening recovery](opening-recovery.md).
Both matching prior images remain tagged `lab-pre-opening-20261030`. After API
drain and readonly confirmation of zero RUNNING/non-IDLE state, the idle old
agent required its stop timeout/SIGKILL; graceful listener shutdown is still a
known follow-up, never proof that an unknown command can be replayed.

With API stopped, the new agent passed a real read-only v3 BEGIN `17` / END
exchange: both complete snapshots empty, terminal settlement valid, no mutation
requests. API then completed a fresh successful read at `18:49:53Z`; five jobs
remain VERIFIED, no enabled managed policy, lease IDLE, three unchanged Protected
IPs and integrity `ok`. Web was not replaced and health/auth boundaries pass.
No failed SSH connection was induced on FPR; failure paths are synthetic tests.
No schema/data restore or credential/trust/network change. Use matching rollback
code, never clear old holds or restore an earlier authority snapshot.

### Graceful agent shutdown rollout — 2026-11-02

Only agent was replaced, retaining `ftd-shun-agent:lab-pre-shutdown-20261102`.
The three-file Compose selection now gives it 180-second stop grace; explicitly
drain API first as described in [Graceful Agent Shutdown](agent-shutdown.md).
No schema, authority/gate, credentials, trust, auth or network change.

After API drain and readonly IDLE/no-active-work inspection, the new agent passed
strict read-only BEGIN `17` / v3 and END before and after stop/restart. Both
complete snapshots were empty and settled, with zero mutation requests. The real
idle container PID-1 handled SIGTERM in about 93ms and exited 0, fixing the old
timeout/exit-137 limitation. Already admitted work/repeated signals were tested
synthetically, not by interrupting real FTD work.

The unchanged API's fresh startup read completed at `2026-11-02T12:09:33Z`;
five VERIFIED jobs, no enabled managed policy, IDLE lease, three unchanged
Protected-IP settings and integrity `ok`. Web image unchanged; health/auth
boundaries pass. Retain all old outcomes/holds: clean local shutdown is not
evidence permitting unknown-write replay.

### Settled read-only recovery rollout — 2026-11-02

Matching API/agent now consume [read-only failure proof](read-failure-recovery.md)
for initial/priority/final reads with zero mutation attempts/claims and successful
cleanup. Prior pair remains `ftd-shun-{api,agent}:lab-pre-read-recovery-20261102`;
there is no schema, gate, credential/trust, auth, network or Web change.

After API drain and readonly IDLE/no-active-work inspection, agent stopped cleanly
with exit 0. The new pair passed real strict read-only BEGIN `17` / v3 plus END
before API start: complete empty snapshots and terminal settlement, no mutations.
The API's fresh read at `2026-11-02T12:47:08Z` confirmed ready/no error, unchanged
five VERIFIED jobs, zero enabled managed policy, IDLE, three protected settings
and integrity `ok`. Web/auth boundaries pass. Failed-read paths were tested only
synthetically; missing proof, old holds and unknown ADD/REMOVE remain held.

### Tracked completion lookup rollout — 2026-11-02

Configured clients now use [BEGIN `18` and local lookup `19`](session-completion-lookup.md),
with matching prior API/agent retained as `lab-pre-session-lookup-20261102`.
No schema/gate/secret/network/auth or Web change. Drain API, inspect retained
scope and deploy agent before API; old agents cannot serve the new BEGIN.

Real read-only device-1 acceptance covered normal strict v3 END and a separate
fresh-UUID session whose terminal record was deliberately not consumed. Exact
lookup recovered its completed read-only state; unknown nonce was unsafe. Both
snapshots empty, no ADD/REMOVE or device writes. After API restart, fresh read at
`2026-11-02T13:41:34Z` confirmed ready/no error, five VERIFIED jobs, no enabled
managed policy, IDLE, unchanged three protected settings and integrity `ok`.
Web/auth boundaries pass. This is not live mutation/crash/old-held-state recovery;
agent restart or missing/evicted proof retains the original hold.

### Synthetic regression

```bash
python3 -m pytest -q tests/test_dev_init.py tests/test_deferred_pauses.py tests/test_configured_managed.py tests/test_configured_runtime.py
```

These tests use disposable SQLite, actual API/BFF composition and semantic fake
RPCs. They cover exclusive publication/failure races, settings-only copy, exact
scope, no-init construction, strict mode selection, real consent/CSRF, creation,
restoration, protection retirement and confirmed cleanup admission.
