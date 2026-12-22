# Deployment Manual

## Scope and current boundary

Current desk-lab selection uses the [fresh managed profile](fresh-development.md).
Agent SIGTERM/SIGINT now closes admission and drains its fixed workers, including
capacity 1. Compose allows 180 seconds for agent stop; drain API first with the
explicit matching timeout. See [Graceful Agent Shutdown](agent-shutdown.md) for
ordering, evidence limits and rollback. Older rollout notes below describe their
original increments and do not supersede the current lab profile.

[Combined managed cleanup](managed-cleanup.md) has independent disabled admission
(`FTD_SHUN_MANAGED_REMOVAL_ADMISSION_ENABLED=false`), requiring socket mode and
the separate cleanup worker. It does not initialize single/fleet authority tables
or enable ADD/restoration. Keep all actual gates/profile/inventory/secrets
unchanged in the current lab; read-only rollout checks must not submit a fixture.

The [standing-grant workflow](managed-grants.md) adds only independently gated
policy admission (`FTD_SHUN_MANAGED_POLICY_ADMISSION_ENABLED=false`). API/Web
rollout does not migrate/seed optional schemas, queue ADD or unsuspend policy.
Keep this gate off alongside all existing ADD/controller/cleanup gates in the
current lab. Existing frozen browser drafts are lost on Web replacement; inspect
Managed/history before preparing another review after uncertainty.

The [experimental managed restoration controller](managed-restoration.md) is
independently default-off (`FTD_SHUN_MANAGED_RESTORATION_ENABLED=false`). Updating
API/Web does not initialize policy/attempt schemas or enable restoration. Retain
paired images and a checked SQLite-safe private backup; keep ADD/controller/
cleanup gates and explicit addition profiles unchanged in the current lab.
Startup may execute already admitted eligible ordinary work. Verify no optional
tables or new jobs were created by read-only smoke checks. Rollback with pending
system work requires the recovery procedure, not an unaware older executor.

The [queued ADD execution](import-execution.md) update rebuilds only API/Web
with a fresh SQLite-safe backup and prior paired images. No new schema/agent
format is introduced beyond the admission increment. Keep both API import gates
and agent ADD false/absent; do not edit real inventory or submit test work.

The Compose stack deploys Caddy, Authelia, Web/BFF, the internal API, and the isolated Rust FTD SSH agent. The agent implements typed complete `show shun` snapshots, five-minute polling by default, SQLite reconciliation, and device-scoped removal with immediate post-write verification. Keep the deployment in a non-production FTD lab until the validation checklist below is complete.

## Network and socket layout

The [staged import admission](import-admission.md) increment requires a checked
SQLite-safe backup and an additive startup migration before paired API/Web
rollout. Keep `FTD_SHUN_IMPORT_ADMISSION_ENABLED=false` and agent ADD disabled;
this is not an executable import release. Follow its pending-work suspension
procedure before rollback to an older worker. Agent/Caddy/Authelia are unchanged.

```text
host TCP/443 -> Caddy -> Authelia (ForwardAuth)
                      -> Web/BFF UDS -> API UDS -> agent UDS -> FTD TCP/22
```

Only Caddy publishes a host port. Web and API use `network_mode: none`; the API has no Cisco network route. The agent is the sole service on the `ftd-management` network and must be restricted by host/network firewall policy to configured FTD management addresses on TCP/22. The `socket-init` one-shot container prepares the three named socket volumes and the SQLite state volume; the agent socket is writable only by the agent and its API group.

`socket-init` changes ownership of mount roots only, never existing children.
Private 0700 backup directories, 0600 database/backup files and nested symlinks
must not be traversed or rewritten during startup. The initializer retains only
CHOWN, with no network, a read-only root filesystem and no privilege escalation.
Restored files must already have reviewed ownership for API UID/GID10001; startup
is not an ownership-repair/migration tool. If restored state is inaccessible,
stop and use an explicitly reviewed offline recovery procedure instead of
recursive chown, broader capabilities or relaxed backup permissions.

For existing initialized volumes, service-only updates may use
`docker compose --env-file .env -f deploy/compose.yml up -d --no-deps api web`
(add the existing local-lab overlay when applicable). Fresh deployment still
requires the initializer. The former recursive command failed when rerun over
private backup directories; recreate `socket-init` from the updated Compose
definition before relying on dependency-based startup. No schema/data migration
is involved. Rollback to the old initializer reintroduces that failure; retain
private data permissions and use service-only startup for already prepared volumes.

Before the first agent request, validate that the host firewall/NAT policy permits the agent bridge to reach each approved FTD management address on TCP/22 and denies other destinations and ports. This policy is especially required when the FTD route uses a VPN interface: host SSH reachability does not establish that a Docker bridge has the same routed and masqueraded path. Do not relax the agent timeout, pinned host key, or FTD source ACL to work around a missing host egress rule.

## Prepare protected configuration

```bash
cp .env.example .env
cp deploy/authelia/users.example.yml deploy/authelia/users.yml
cp deploy/devices.example.json deploy/devices.json
install -d -m 700 deploy/secrets
# Supply the approved service-account SSH password through the protected secret file.
install -m 600 /approved/password/path deploy/secrets/ftd_ssh_password
# Docker Compose bind-mounts file secrets without changing their identity. Grant
# read-only access only to the agent's numeric container UID, not to a broad group.
setfacl -m u:10002:r-- deploy/secrets/ftd_ssh_password
chmod 600 .env deploy/authelia/users.yml deploy/devices.json
```

Set the following values in `.env` before deployment:

- `PUBLISH_ADDRESS`: the approved internal server IPv4 address.
- `FTD_SHUN_HOST` and `AUTH_HOST`: distinct internal DNS names.
- `AUTH_COOKIE_DOMAIN`: common parent domain, for example `internal.example`.
- `AUTHELIA_SESSION_SECRET` and `AUTHELIA_STORAGE_ENCRYPTION_KEY`: independently generated high-entropy values.
- `FTD_SHUN_AUTHELIA_UID` and `FTD_SHUN_AUTHELIA_GID`: the numeric owner of
  `deploy/authelia/users.yml` (obtain them with `id -u` and `id -g`).
- `AUTH_SENSITIVE_ACTION_MAX_AGE`: normally `24h`; set `1h` for tighter operator sessions.

Generate Authelia password hashes with the official Authelia tooling and replace the example hash. Never put a clear-text password in `users.yml`.

The SSH management address is independent of the shun interface. For devices
using data interfaces, see [Choose a device profile](addition-contract.md#choose-a-device-profile)
before setting `addition_profile`. The management-only setting is specific
to the original desk fixture. Maintain each device's list manually.
Follow [Add or rename an interface](addition-contract.md#add-or-rename-an-interface)
when changing it. API and agent read the inventory at startup.

Replace the device example's hostname, management IPv4 address, SSH host key and interface lists with verified values. Use `allowed_interfaces` for writable names and [`read_only_interfaces`](addition-contract.md#monitor-an-interface-without-removing-blocks) for observation alone. A name outside both lists invalidates the entire snapshot. The API rejects duplicate IDs/hostnames, invalid IPv4 addresses, a missing host key, overlapping lists and malformed interface names at startup.

In the base deployment's legacy shared mode, set `FTD_SHUN_SSH_USERNAME` in `.env`
to the dedicated FTD service account. The opt-in
[Per-Device Credentials](per-device-credentials.md) overlay instead maps every
stable device ID to its own login and agent-only password-secret reference, with
no shared fallback. Do not add credential fields to public `devices.json`.
`FTD_SHUN_DEVICE_INVENTORY_PATH` selects its host source path relative to `deploy/`
(or an absolute path); API and agent use the same public file.

FTD exposes the broad `Basic` and `Config` CLI roles rather than a per-command allowlist. Use `Basic`; the supported Firepower 1010 / FTD 7.6.6 laboratory fixture has verified that it permits both `show shun` and `no shun <IPv4> interface <name>`. A `Config` account is prohibited by the normal deployment profile; a version-specific exception requires explicit security approval, updated validation evidence, and a recorded risk acceptance. In every case, restrict the FTD management SSH ACL to this host's approved source address.

The agent reads the SSH password from the Compose secret at operation time, zeroizes its source buffer after authentication, and keeps no persistent writable volume. Never commit or back up `deploy/secrets/`.

`FTD_SHUN_AGENT_TIMEOUT_SECONDS` is the agent's end-to-end timeout and must be between 5 and 120 seconds. The API waits for that value plus five seconds of local Unix-socket margin, so it cannot abandon a still-running agent operation first. The direct Python client uses a safe 125-second default for controlled laboratory checks.

The Web/BFF waits for the configured agent timeout plus ten seconds when it
submits a removal to the internal API. This exceeds the API margin, so the UI
does not report an error first while a bounded removal is still awaiting its
verified agent result. If the internal API is unavailable, the BFF returns a
controlled `503` and never claims removal success.

`FTD_SHUN_POLL_INTERVAL` controls complete snapshot collection and defaults to `5m`; valid values range from `60s` through `24h`. `FTD_SHUN_INTERACTIVE_REFRESH_MIN_INTERVAL` defaults to `60s` and cannot be lower. An authenticated state page can only queue a non-blocking, globally rate-limited refresh hint; it never directly waits for FTD SSH output.

Manage **Protected IPs** through the authenticated UI, not `.env`. Every user
admitted by Authelia can manage this fleet-wide policy, without an Administrator
group requirement; restrict service admission to trusted staff. SQLite owns
this exact-address policy and its enabled state. It automatically queues
verified removal after a successful snapshot on every enabled device. For
upgrades, the old `FTD_SHUN_TRUSTED_AUTO_REMOVE_IPS` list is imported once with
a durable marker, then ignored; remove that obsolete variable after verification.
Follow the [Protected IP migration/backup procedure](protected-ips.md) before
the first upgrade. New deployments omit the variable and start with no policy.

`FTD_SHUN_HISTORY_RETENTION_DAYS` defaults to `366` and accepts whole days
from `1` through `3653`. The API purges expired history and inactive state once
daily. Active shuns are never removed by this lifecycle task. Reducing the
value can permanently delete more local audit data on the next API sweep, so
take a SQLite-safe backup before recreating the API with a smaller value.

### Provision the FTD service-account password

Use the unique high-entropy password set while creating the dedicated `Basic` FTD service account. Obtain it from the approved secret store and write it into `deploy/secrets/ftd_ssh_password` with mode `0600`; never enter the password on a shell command line or commit it to Git. The `0600` file mode, isolated agent, FTD SSH source ACL, host egress policy, and short-lived sessions are mandatory compensating controls.

```bash
install -d -m 700 deploy/secrets
install -m 600 /approved/password/path deploy/secrets/ftd_ssh_password
setfacl -m u:10002:r-- deploy/secrets/ftd_ssh_password
```

Local Docker Compose implements a file secret as a read-only bind mount and does not remap the source file owner to the agent UID. On the supported Linux/rootful-Docker profile, the explicit ACL above grants only host UID `10002` read access, which is the agent process UID inside the container. Keep ordinary owner mode `0600`; do not make the secret group- or world-readable. Verify the effective ACL without displaying the password:

```bash
getfacl -p deploy/secrets/ftd_ssh_password
```

If the host uses rootless Docker or user namespaces, validate the mapped host UID first and grant the ACL to that mapped UID instead. This deployment profile is not validated until the agent can read the secret and complete the laboratory operation.

On the supported FPR1010 / FTD 7.6.6 profile, a `Basic` user cannot add a public key to its own account; the key-management command requires higher privilege. Do not promote the service account to `Config` merely to enable public-key authentication. Test password login from the Compose host using an already verified SSH server host key; if SSH asks to trust a new server key, stop and establish the FTD server-key fingerprint through the approved out-of-band process first.

```bash
ssh -o PreferredAuthentications=password \
  -o PubkeyAuthentication=no \
  ftd-shun-lab@<FTD-management-IP> 'show shun'
```

After independently verifying the FTD server key, extract the key type and base64 payload from the verified `known_hosts` entry and put those two fields, without the host field, into `ssh_host_key` in `deploy/devices.json`:

```bash
ssh-keygen -F <FTD-management-IP> | awk '!/^#/ {print $2, $3}'
```

Do not use `ssh-keyscan` as proof of server identity. It can collect a public key, but it does not authenticate the FTD that supplied it.

## TLS and Caddy

The supplied Caddyfile assumes organization-controlled TLS is available for both hostnames. Before deployment, configure the certificate source appropriate for the organization and test the configuration. Do not expose either host to the public Internet.

Caddy must preserve the supplied `forward_auth` route and must not pass client-provided `Remote-*` identity headers to Web/BFF. Review this on every Caddy change.
The request-header removal, ForwardAuth subrequest, and Web/BFF proxy must be
inside a Caddy `route` block in that exact order. Caddy normally reorders
directives; without `route`, it can remove the authenticated headers after
ForwardAuth has copied them.

Authelia's official image normally runs an entrypoint which recursively changes
ownership of `/config`. This stack bypasses that entrypoint and starts the
Authelia binary directly because its configuration and user database are
intentionally read-only mounts. The Authelia process runs as the configured
unprivileged `FTD_SHUN_AUTHELIA_UID:FTD_SHUN_AUTHELIA_GID`, so it can read its owner-only
`users.yml`. A separate networkless one-shot initializer, with only `CHOWN`,
prepares ownership of the Authelia SQLite volume. The main container retains
`read_only: true` and `cap_drop: [ALL]`; do not restore the image entrypoint,
make the user database world-readable, or grant capabilities to the main
Authelia process merely to make it start.

Authelia's optional in-image healthcheck metadata writer is disabled because it
writes below `/app`, which is part of the read-only root filesystem. This does
not alter Caddy ForwardAuth behavior; monitor the Authelia container's process
state and authenticated browser flow until an external health check is added.

The application image keeps its server-rendered templates and static files in
`/app`; its image-only `FTD_SHUN_ASSET_ROOT=/app` setting makes the installed
Web/BFF package locate those resources. Do not set this variable for a
source-tree development run, where the built-in source-tree path is used.
The Docker build context excludes `.env`, actual identity/device/secret files,
`.local` state/backups and local build caches. Keep operational backups outside
version control and out of image build contexts; the application reads policy
only from the runtime SQLite volume after its one-time migration.

The stack also explicitly enables Authelia's configuration template filter for
the non-secret public names in `configuration.yml`. Its session and storage
secrets are not templates: `AUTHELIA_SESSION_SECRET` and
`AUTHELIA_STORAGE_ENCRYPTION_KEY` are read directly from the ignored
environment file. The local file authentication provider is read-only, so
self-service password reset and password change are disabled. When moving to
LDAP(S), review those identity-management flows and their required secrets
before enabling either feature.

For a workstation-only browser test without internal DNS or organization TLS,
use the separate [Local Browser Laboratory](local-lab-web.md) overlay. It uses
Caddy's private CA and Authelia's local file backend without weakening the
normal Caddy/ForwardAuth trust boundary. Never use that overlay for shared or
production deployment.

## Start and validate

For the current non-production lab, the operator granted standing authorization
on 2026-10-16 to deploy validated, in-scope changes without per-release approval.
Announce the services/impact, retain rollback options and record post-deployment
checks. This includes the normal possibility of existing queue/policy execution
on API restart, not permission to submit new device mutations, bulk imports,
restore/reset data or skip feature-specific validation. Confirm the target if
it changes; production rollout is not covered by this lab authorization.

The queue increment adds persistent SQLite tables and changes write responses
to asynchronous `202 Accepted`. Before upgrading, take a SQLite-safe backup,
review [queue migration/recovery](operation-queue.md#backup-restore-and-rollback),
and recreate API/Web together. The current agent remains compatible. Reload
browser tabs once so forms carry idempotency keys. Do not run an older
immediate-write API alongside the new executor.

The optional single-session protocol requires the new Rust agent as well as
API/Web. `FTD_SHUN_AGENT_CYCLES_ENABLED` defaults to `false`; the existing
Compose explicitly maps it to API and agent without a topology change.
Keep it false outside an explicitly approved run of the
[cycle lab procedure](agent-cycle-protocol.md#migration-and-laboratory-validation)
in a non-production environment; complete that validation before wider use. A flag/version
mismatch fails closed without falling back to a legacy write. Stop the old
executor before upgrading; no independent writers may share the agent.

The separate [Large Snapshots](large-snapshots.md) flag
`FTD_SHUN_LARGE_SNAPSHOTS_ENABLED` also defaults to false. Upgrade API/agent
together before lab opt-in; Web does not require a rebuild for this extension.
The explicit service environment maps it without a topology change. It selects
bounded multi-frame reads and cycle v2, not an ADD/import capability. Preserve
paired images and a SQLite-safe backup; the legacy rollback restores its old
size limits and cannot safely monitor an already oversized device population.

The separately gated [ADD/cycle v3](addition-contract.md) implementation uses
`FTD_SHUN_AGENT_ADDITIONS_ENABLED=false` by default. Keep it false for this
upgrade and do not edit actual inventory to opt in. A future approved device
needs an explicit known `addition_profile` and matching interface allowlist;
v3 also requires both other cycle/large-read flags. The API does not select v3
or dispatch additions in this increment, even when the environment flag is
true. Upgrade paired API/agent images with backup/rollback retained and stop
the old API before replacing the agent. Web, schema and real policy/inventory
need no change; this rollout does not authorize a device test write/import.

```bash
docker compose -f deploy/compose.yml --env-file .env config
docker compose -f deploy/compose.yml --env-file .env up -d --build
docker compose -f deploy/compose.yml ps
```

Expected results:

- only `${PUBLISH_ADDRESS}:443` is published;
- Authelia prompts unauthenticated users;
- a member of `ftd-shun-viewers` has read-only access;
- `ftd-shun-operators` and `ftd-shun-administrators` can see removal actions;
- the agent process is healthy and its socket is owned by UID `10002`, group `10001`, mode `0660`;
- the API reports a successful initial snapshot and the UI shows its last-confirmed refresh, next baseline countdown, and a plain-language background-refresh status;
- the refresh controls show per-device freshness/errors and update state/history in place after revision changes, preserving search text and confirmation input; concurrent refresh hints join the same sweep;
- removal admission appears in **Operation queue**; default mode executes at most one removal per device per cycle (experimental session mode has bounded batches), the persisted minimum interval survives restart, and an unstarted own request can be cancelled;
- the primary page supports exact-IP/dotted-prefix local search across current state and retained history, clearly distinguishes historical-only results, and offers a countdown-backed **Request refresh** hint;
- the collapsed **Last events log** shows up to 100 recent local audit events;
- the UI reports the configured history-retention period (366 days by default);
- if configured, the UI reports the number of exact addresses covered by the trusted-IP automatic-removal policy; the policy's audit events are visible in history;
- if configured, the primary page lists each allowed address and its **Last auto-removed** timestamp (or `Never`); editing remains `.env`-only;
- removal succeeds only for a lab shun on an allowlisted interface, then a direct FTD `show shun <IPv4>` confirms it is absent;
- a changed host key, unknown interface, malformed response, agent timeout, or unavailable agent causes a failed write and never an audit success.

## LDAP(S) migration

Authelia has one first-factor backend. To migrate, replace the `authentication_backend.file` block with its documented LDAP(S) configuration, map directory groups to the three FTD groups, install the directory CA, and validate certificate verification. Do not configure `skip_verify`.
