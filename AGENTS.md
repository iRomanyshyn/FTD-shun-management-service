# Repository Working Agreement

This repository is an English-language product repository. Write source code, documentation, commit messages, configuration comments, and operator-facing text in English unless a user explicitly requests a translation.

## Current development stage — operator alignment, 2026-10-30

This is an unreleased internal project with no production use. The current
FPR1010 is the operator's desk laboratory device, not a working production firewall.
Prioritize a usable end-to-end product over compatibility tooling for disposable
development state. This section and the matching architecture amendment supersede
older per-experiment lab approval and mandatory dev-migration planning below.

Operator reaffirmation, 2026-11-02: this is still the same test FPR1010. Controlled
experiments with its shuns and this product's lab dataset are authorized without
another per-fixture approval. Announce the selected scope, retain useful failure
evidence before changing data, use fresh labelled authority and verify cleanup.
This is not production authorization or permission to bypass executable guards,
invent successful results, alter credentials/trust or silently erase the dataset.

- Ordinary in-scope development, validated lab deployments, explicit fresh-profile
  initialization and bounded semantic ADD/REMOVE/restore tests on this known lab
  may proceed without another approval for every fixture or feature switch.
  Announce device writes/configuration changes and their bounded scope, use new
  labelled test requests/keys, verify outcomes and leave a short development record.
  Historical consumed experiments remain historical evidence, not reusable receipts.
- Do not implement a legacy-dev database converter as a release prerequisite.
  Prefer a clean database in a separate path/volume, retaining the old test DB as
  a private archive. Keep inventory/credentials; transfer useful configuration
  explicitly, not old queues, managed authority or uncertain operations.
  No silent overwrite/deletion, broad volume cleanup or automatic reset is allowed;
  destructive replacement still needs an exact, explicitly authorized scope.
- Existing executable guards are real product correctness checks, not paperwork:
  implement/select compatible tested profiles rather than bypassing gates, replaying
  unknown writes, clearing evidence or inventing verified outcomes. Keep the security
  invariants below, default-safe examples, real audit identity and agent-only secrets.
- Ask again for production/unknown targets, materially broader or destructive
  operations, secrets/trust/network changes, or a test with unclear impact. Do not
  repeat approval requests solely because old runbooks called every lab step gated.
- Strict released-data compatibility, upgrade/migration and release rollback
  obligations start with the first operator-designated real release published on
  GitHub with a version tag. A dev footer/commit or experimental tag is not that
  decision; publishing a release/tag still requires the operator's request.
  Follow [Versioning](docs/manual/versioning.md). Core security applies now too.

## Version increments and operator controls

- Increment `src/ftd_shun_manager/__init__.py` for every material delivered code/
  UI increment, including lab deliveries: PATCH for fixes/refinements, MINOR for
  features or pre-release incompatible contracts. One cohesive tested delivery
  gets one increment; do not bump for each intermediate edit or plain restart.
  Never leave changed delivered artifacts labelled with the previous version.
- Container builds record a deterministic public application-source digest;
  verify installed package version, footer version and `build-info.json` agree.
  The short build ID is not a Git commit, image identity or readiness claim.
  Keep exact image IDs in rollout evidence; no tag publication without a request.
- Import and restoration pauses are independent operator scheduling controls,
  not policy retirement or recovery release. Keep existing blocks/monitoring/
  removals/Protected-IP automatic unblocking, settle already claimed operations,
  and require new causal evidence after the relevant Resume. Neither button
  clears uncertainty, recovery suspension or feature gates. Existing databases
  require explicit quiescent initialization of the optional control profile;
  startup/GET must not add it. Old writers refuse this profile.

## Lab v0.20.0 — read-only interfaces, 2026-12-22

Epoch 7550 was reconciled offline. Keep both scheduling controls paused.
The desk FPR's `management` interface is explicitly read-only. Leave its
blocks in place. One matching read-only row prevents removal of the entire
device/IP pair, including automatic unblocking. Other FTDs are independent.
See [current status](docs/project-status.md) and the
[interface procedure](docs/manual/addition-contract.md#monitor-an-interface-without-removing-blocks).

## Lab v0.19.1 — interface review, 2026-12-22

Keep both imports and automatic restoration paused at the operator's request.
Use the [current status](docs/project-status.md) for recovery evidence. Agent
diagnostics may identify up to four validated unexpected shun interface names
locally. Never learn permissions from the device or return a partial snapshot.

## Source v0.19.0 — data interfaces, 2026-12-21

Use the [device profile contract](docs/manual/addition-contract.md) for data
interfaces. Keep the SSH management address separate from actual shun interface
names. Only the opt-in `single-vf-allowlisted-v1` profile permits a new verified
row on any explicitly allowed interface. Preserve the original lab profile and
never infer permission from inventory order. Data-interface creation has
synthetic coverage only. See the latest lab entry for runtime status.

## Previous lab v0.18.3 — 2026-12-21

API/Web source `511499076db0` shortens SQLite draft writes. Follow
[project status](docs/project-status.md) and the
[draft manual](docs/manual/managed-import-preparations.md). Main remains v6.
**Epoch 7550 has been in ATTENTION since 2026-11-25** with 11 unknown ADDs.
The agent rejected an interface during verification. The last 301 active rows
are stale. Check the current FPR interface and approved profile before any
recovery. Releasing the hold could trigger a large restoration from 32,424
enabled rules. No release, profile change or mass restore was performed.

## Current lab v0.18.2 — SQLite/review follow-up, 2026-11-17

API/Web only updated 10:58:45 UTC, image f69b22fe397c/source46ae31258a29.
Ordinary Store and ExistingRuntimeStore share FULL/foreign-key/WAL checking,
five-second waiting and rollback/close/typed contention diagnostics. Existing-only
runtime still opens mode=rw without mkdir/file creation; result SQL retries retain
their separate FULL/two-second/three-attempt/seven-second bounds. No general SQL
body or SSH retry, schema, wire, settings, role, trust or network change.
Follow manual/result-storage-retry.md; review dispositions are in the working plan.

Full Python 4178 pass/four skips/one dependency deprecation warning in942.30s;
focused129 pass30.83s,23 new cases. Installed package/build/footer/50templates/
71routes/current-v6 nonexecuting preflight/Web200/nine401/34assets/TLS pass.
Synthetic100k observations:100 writes/40 pages/zero errors, not FPR throughput.
31 stable-table hashes/audit prefix/jobs including26 reviewed unknowns/32425 keys
retained; read10:59:11Z/errornone/integrityok/epoch5195 IDLE. Five other service
identities/start times, environments/mounts/CA/Cymru unchanged. Main staysv6/v7 off.
No semantic/control/recovery/cleanup submission, new FPR fixture or release/tag.
Private evidence `/tmp/ftd-review-20261117`; rollback local API/Web tags
`lab-pre-sqlite-20261117`. Initial readonly-volume inspector failed after drain;
original services were restored before corrected query-only inspection/rollout.
No new Rust/browser suite or general contention-elimination claim. Next tested
fresh-v7 selection/scale/failure work and separate audit/dependency hardening.

## Latest acceptance checkpoint — v0.18.1 unchanged, 2026-11-16

Fresh separate v7 profile accepted33 ADDs (198.51.100.96–128) in one123.230s SSH
visit, groups16/16/1;32 VERIFIED and final1 OBSERVED_PRESENT after the causal read.
Last confirmation131.687s after mutation visit start,190.792s after acceptance
including normal freshness spacing. CLI/preflight waits dominate; no per-IP login,
callback injection or forced refresh. Fresh whole-import cleanup verified all33
removals; restart/read retained absence/retirement,66 terminal jobs and original
32,425 observation keys. Consumed evidence/DB/journal/volumes remain under
`/tmp/ftd-throughput-v7-20261116`; never replay that authority.

Original main v6 containers/images/settings restored unchanged: API/Web0.18.1,
sourceac2ddaffc0be, deferredoff. Integrityok,29 authority hashes/audit prefix/jobs/
26 reviewed unknowns/drafts/roots retained; read18:43:20Z/errornone/epoch5143 IDLE.
Four unrelated service identities/start times, secrets/trust/CA/Cymru unchanged.
Installed package/footer/templates/routes/assets/auth/TLS checks pass. No code
delivery/version bump or new broad suite claimed. See current status and
manual/deferred-confirmation.md. Larger-root/failure/multi-device acceptance and
deliberate fresh-profile selection remain; no persistent main-v7 activation.

## Next priorities — operator reminder, 2026-11-12

The operator subsequently approved planning **Unblock imported IPs…**: after
import/recovery/lifecycle stabilization, prioritize cleanup of one import's
currently owned device/IP targets before whole-managed cleanup. Historical or
ALREADY_MANAGED membership is not ownership. Preview scope, retire matching
maintenance, cancel unstarted scope work and queue removals while preserving
other imports/unmanaged/Protected policy and audit. Show readable import links in
IP/Managed views. Whole-import execution remains planned; no destructive endpoint/
gate/activation follows from that plan. The0.16.0 read-only ownership page is the
first delivery slice; follow manual/import-ownership.md. Existing per-IP unblock
reviews retain their original guards and never treat list membership as ownership.
The earlier Emergency Purge name is not the intended emergency-style UI framing.
See working-version-plan.md §8 and its architecture amendment.

Return to bulk-import execution/confirmation and bounded FPR acceptance first.
Do not forget Team Cymru: the operator explicitly retained it as a planned
supplement for missing IPFire ASN/network context after that slice. Use bounded
background bulk/cache work, distinct attribution and no page-triggered queries.
Current provider remains IPFire; no Cymru activation or runtime change follows
from this documentation update. See working-version-plan.md and manual/ip-context.md.

## Current lab v0.18.1 — cleanup/recovery coordination, 2026-11-16

API/Web0.18.1/sourceac2ddaffc0be/image3f95535bac3f delivered18:15:47Z.
Offline epoch recovery/classification must refuse ACTIVE import-cleanup authority,
including before any REMOVE delegation. Healthy live visits must not be reported
as cleanup recovery problems. Report links are query-only; cancellation never
resolves unknowns or resumes maintenance. Exact proof handoff remains available.
No schema/wire/default/settings/role/secret/trust/network change; main stillv6/v7 off.

Full Python4155 pass/four skips926.43s; Browser116 pass230.04s; Rust112+9+4 pass/
one ignored/Clippy/fmt pass. Separate .186–187 deferred FPR acceptance submitted
normal cleanup consent at real first ACK: second ADD cancelled unsent, first pending
handoff/causal read then verified removal, second NOOP. COMPLETE/restart/no resurrection/
original device keys retained. Test executors exited0; consumed keys/DB/journal remain
private, not reusable. Accepted sourcea811 before final healthy-guidance refinement;
final source tests cover it. See current status/manual/deferred-confirmation.md.

Original29 authority hashes/audit/jobs including26 reviewed unknowns/32425 observations/
Settings/CA/Cymru retained. Same original agent ID/image restored; four other service
start identities unchanged. Package/build/footer/routes/cache/auth/TLS pass. No main
semantic/recovery/control request, production or release/tag. Evidence
`/tmp/ftd-cleanup-v7-20261116`; next measured deferred load/failure and deliberate
fresh-profile cutover. Do not claim persistent v7 or large/multi-device acceptance.

## Current lab v0.18.0 — confirmed import cleanup, 2026-11-16

API/Web now0.18.0/source6ee6b8ea7e05/imagef8300214593e at16:49:20Z.
Optional import-cleanup profile was explicitly initialized quiescent, with private
backup retained; lab flagtrue/tracked defaultfalse. Original27 hashes/audit/jobs/
26 reviewed unknowns/32425 observations retained; two new tables empty. Five other
services/CA/scoped secrets/Cymru unchanged. No original import cleanup submitted;
main staysv6/v7 off. Only isolated .184–185 acceptance:two ADDs/two REMOVEs VERIFIED,
one session per pair, restart/no resurrection/original device keys retained.
Accepted path used8e836/source1e9c before final SQL-only evidence-retention fix.
Final152 Python plus4 pending cases,116 Browser/Node pass; broad4137 pass/one
obsolete old-writer assertion corrected/four skips, no clean repeat full run.
Read current status/manual/import-unblocking.md and newest architecture amendment.
Evidence`/tmp/ftd-import-unblocks-20261116`; retain consumed test DB/keys/volumes,
never replay them. Old image tags require compatible storage, not blind rollback.
Wider failure/scale and persistent deferred cutover remain, whole-managed cleanup
later. No production/release/tag, credential/trust/network change.

## Source v0.18.0 — whole-import cleanup implementation, 2026-11-16

The earlier planned-only boundary is superseded by the implementation described in
manual/import-unblocking.md and the newest architecture amendment. Optional explicit
profile initialization, literal default-off API/Web flag, exact current ownership,
atomic retirement and captured original ADD settlement are required. Delegate only
32 outstanding/16-per-batch REMOVE targets under original seven-day parent consent;
never replay unknown writes or infer command success from later presence. Cancellation
preserves independent requesters and actual already-claimed terminal audit. Old
writers refuse the new profile. Current validation/deployment evidence follows in
project-status.md; source version alone is not runtime activation. Whole-managed
cleanup remains planned. Known-lab two-address acceptance and validated API/Web
rollout fit the operator's existing authorization; no repeated fixture permission.

## Current Web v0.17.0 — typography and local help, 2026-11-16

Only Web updated14:03:27Z:0.17.0/sourcec6ebed591e01/image43728f0650bd.
Shared relative type/weight tokens, consistent controls/metadata/badges and local
question-mark help cover primary tabs, ownership, list order, formats and pauses.
Help never requests/submits data or stores expanded layout; native fallback and
critical warnings/consent/IP data remain. Preserve transient-modal focus across live
replacement and defer IP-frame refresh until all close handlers restore focus.
Do not convert editor/history/operation disclosures into help. Follow
manual/operator-workspace.md. No backend route/schema/profile/gate/agent change.

Full Python4113 pass/four skips872.59s; final Browser/Node115 pass242.01s (seven
surfaces/desktop/mobile/light/dark, focus/backdrop/drag/refresh/native fallback).
Focused155 pass34.85s/final Chromium6 pass33.23s, source checks and installed
package/build/footer/48 templates/67 routes/cache/Web200/eleven anonymous401/34 assets/
TLS/auth headers pass. No Rust rerun or live authenticated-browser/device-write claim.
API0.16.0 and all six other service identities/Settings/private hashes/CA/Cymru
unchanged. Integrityok/27 authority hashes/audit prefix/jobs including26 unknowns/
32425 observations retained, latest read14:01:47Z/errornone/epoch5090 IDLE. Main v6/
v7 off; no policy/control/recovery request, credentials/trust/network or release/tag.
Rollback`ftd-shun-web:lab-pre-help-20261116`; evidence`/tmp/ftd-ui-help-20261116`.
Next execution work remains confirmed whole-import cleanup with rolling urgent
removals/task progress; this UI delivery adds none of that authority. Reload old tabs.

## Current lab v0.16.0 — read-only import ownership, 2026-11-16

API/Web only now0.16.0/source21a53698bbb3/image282da1874073 at13:29:07Z.
Readable original-import links and query-only complete ownership/counts with100-row
pages distinguish current binding from ALREADY_MANAGED/exclusions/retirement/
replacement. Existing per-IP unblock reviews retain their guards. Whole-import
confirmed retirement/cancellation/rolling removal remains the next execution slice;
this delivery adds no cleanup authority/schema/gate/profile or agent command.
Follow manual/import-ownership.md and working-version-plan.md §8.1.

Broad Python4112 pass/one obsolete route-catalog assertion failed/four skips876.25s;
catalog corrected, final affected64 pass24.24s and added opt-in GET refusal1/.54s.
No second clean full run. Browser112 pass225.99s/final mobile wording case+parent
2 pass7.18s; Ruff/compileall/JS/diff and100000-pair scope test pass. Final candidate/
live package/build/footer/47 templates/67 routes/cache/actual ownership API200,
Web200/eleven anonymous401/33 assets/TLS/auth headers pass. No Rust rerun or live
authenticated-browser/device-write claim. All27 authority hashes/audit prefix/jobs
including26 unknowns/32425 observations retained; integrityok/read13:29:33Z/errornone/
epoch5084 IDLE. Five other service identities/Settings/private hashes/CA/Cymru
unchanged, main v6/v7 off. No policy/control/recovery submission, secret/trust/
network change or release/tag. Rollback tags and exact images/evidence:
`/tmp/ftd-import-ownership-20261116`, `ftd-shun-{api,web}:lab-pre-import-ownership-20261116`.

## v0.15.2 lifecycle acceptance — 2026-11-16

Existing artifacts unchanged:184 affected Python tests pass156.32s, then fresh
separate `lifecycle` DB/sockets validate only198.51.100.181–183 on the desk FPR.
Imports pause while monitoring reads; Resume runs one ADD, and both subsequent
pauses still permit its pending confirmation. Restoration pause keeps an applied
fixture absent after a labelled typed REMOVE with API actually stopped; new
imports remain independent. Real cancellation at the first committed ACK keeps
.182 applied, stops .183 before dispatch and settles with zero attention.
After normal backoff/read, restored .181 is protected at committed pending handoff:
maintenance retires and automatic REMOVE verifies while both ADD categories pause.
Disable protection, clean .182, Resume both/restart/read: all three absent and
retired, no resurrection. Final32,425 device/IP/interface keys match the original.

Private callbacks only send existing real API requests after ACK/handoff; no
RPC/clock/result/guard substitution.15 tracked cycles all complete/three ADDs/two
queued verified removals, plus the one typed disappearance probe. Six final jobs:
three OBSERVED_PRESENT, one never-started CANCELLED and two REMOVE VERIFIED;
executor15 IDLE. Test writers exited0; private new keys/volumes/evidence retained
under `/tmp/ftd-lifecycle-20261116`, not reusable fixture authority.

Main exact images/containers restored, version/source0.15.2/11265edf0bf7, stillv6.
Integrityok/27 authority hashes/original audit prefix/all jobs including26 unknowns/
32425 observations/Settings/environment hashes/CA match; read11:51:13Z/errornone,
executor5065 IDLE. Four other service start identities unchanged; approved Cymru
retained. Package/build/footer/45 templates/66 routes/readonly cache/Web200/ten
anonymous401/33 assets pass. No product code/image/flag/schema/secret/trust/network
change, main policy/control/recovery submission or release/tag. No version bump
for acceptance records/restarts; no repeat full/Rust/browser claimed. Next functional
slice is planned per-import owned-target cleanup; persistent main-v7 cutover and
wider scale/multi-device acceptance remain separate. See manual/deferred-confirmation.md.

## Current lab v0.15.2 — original-visit expiry audit, 2026-11-16

Ordinary expired-device handling now records UNVERIFIED through the original
device/owner/epoch queue, including revoked request audit, and timestamps ATTENTION
after terminal events. Audit failure/backwards time rolls back the whole expiry.
No lease/request renewal, successor, automatic unknown success or command replay.
The existing explicit v7 offline procedure can inspect newly classified bounded
before-checkpoint interruptions; historical unscoped audit still refuses repair.
No schema/wire/agent/profile change. See manual/interrupted-v7-recovery.md.

Full Python4100 pass/four optional skips823.98s; focused93 pass21.47s, Ruff/
compileall/diff and actual configured v6/v7 API/agent preflights pass. Reproduced
the old terminal-attribution failure, tested moving/backwards clocks, missing ACK,
revoked requests,1/16/17/64-claim prefixes and atomic rollback. No new Rust/browser
run: this increment changes neither agent nor frontend behavior.

Separate fresh `expiry-audit` DB/sockets tested only198.51.100.180. Actual API
exited86 after one stage ACK, before checkpoint/END; natural original lease expiry
then retained unknown/ATTENTION. Real CLI/two checked backups/fresh decisions
preserved the unknown and released only epoch2. Causal full read found presence
without another ADD; fresh cleanup REMOVE VERIFIED, policy retired/fixture absent,
executor4 IDLE. Four SSH visits/one ADD/one REMOVE. Test executors finally exited0;
separate volumes/evidence/consumed keys are retained, not reusable authority.

Original main v6 restored with27 authority hashes/audit prefix/all26 unknowns/
32425 observations unchanged. API/Web-only delivery11:16:44Z now0.15.2/source
`11265edf0bf7`, image`d1a9f5f2d01e...`; five other services retain exact restored
identities/start times, scoped secrets/CA/Settings/Cymru unchanged. Package/build/
footer/45 templates/66 routes/readonly cache/Web200/ten anonymous401/33 assets pass;
fresh read11:17:10Z/errornone/integrityok. Main v7 remains off; no main policy/
control/recovery/device mutation submitted. Exact images/receipts/private evidence:
`/tmp/ftd-expiry-audit-20261116`; rollback API/Web tags
`ftd-shun-{api,web}:lab-pre-expiry-audit-20261116`. Next bounded pause/protection/
cancellation lifecycle acceptance, then planned per-import cleanup.

## Previous lab v0.15.1 — service environments and browser headers, 2026-11-16

API/Web0.15.1/source `a1a452bfea13`, image
`sha256:ee688144ceb9961cd9127c6be761f7a93306ca1bb21beff671da77cb207fc2d6`,
are deployed on the original v6 store. Five services were recreated10:38:29–30Z
to remove common `.env` injection; only Authelia receives its session/storage
secrets. Agent/Caddy/Authelia keep their previous image IDs and credential/secret/
CA values. Feed/worker retain exact container/image/start identities and approved
Cymru behavior. Keep explicit environment mappings when adding new settings.
See manual/service-security.md; do not restore wholesale `env_file` injection.

Workspace CSP disallows inline execution/framing and allows forms to return to
the exact sign-in origin. Native dialogs/live updates pass. Caddy retains headers
on error routes, preserves Authelia's own CSP and supplies HTTPS-only HSTS (lab1d,
production example1y, no preload/includeSubDomains). Python290/74.66s plus final
security/Compose24/1.59s, Chromium/Node111/206.41s, Ruff/compileall/JS/diff pass.
Both final Caddy configurations validate; synthetic upstream502, actual TLS
Auth200/application302 with spoofed identities rejected, API/agent nonexecuting
preflights, package/build/footer/45 templates/66 routes/Web200/ten anonymous401/
33 assets/actual readonly cache rendering pass. No new full Python/Rust or live
authenticated-browser claim. Initial browser inline-style fixture failure fixed
without relaxing CSP and the whole browser suite repeated clean.

Old API/Web exited0; no RUNNING jobs/executor5052 IDLE before replacement.
Integrityok/27 authority fingerprints/original audit prefix/all jobs including26
unknowns/32425 observations unchanged; post-update read10:38:57Z/errornone,
executor5053 IDLE. Effective API/Web Settings match exactly. No ADD/REMOVE/policy/
control/recovery submission, schema/profile/trust/network change or v7 activation.
Exact identities/private comparisons and rollback tags are recorded under
`/tmp/ftd-service-isolation-20261116`. Next remains before-checkpoint lease-expiry
audit recovery/lifecycle acceptance, then planned per-import cleanup.

## Previous lab v0.15.0 — environment protection, 2026-11-16

API/Web0.15.0/source8c41cf42152a and matching guarded agent are deployed on the
original v6 store. `FTD_SHUN_ENV_PROTECTED_NETWORKS` is now active in private `.env`
for eight private/loopback/link-local/special ranges. Preserve this separate
read-only protection; exact-IP policy remains UI-owned. One known lab10.10.10.10
rule was retired and one fresh system REMOVE VERIFIED; read09:34:28Z confirms
absence, other32,427 target rows/original authority/all26 unknowns/audit prefix
retained. No v7/profile activation or secret/trust/network change. Metadata/feed/
edge services retain exact identities and approved Cymru behavior.
Full clean dev install: Python4059 pass/four skips; Rust112+9+4/one ignored;
Chromium/Node111 pass. Missing-device rendering/dev DNS dependency/README/CI fixed.
All original full-run failures were fixed and the whole suite repeated clean.
See current status/manual/environment-protection.md and `/tmp/ftd-env-protection-20261116`
for exact images, checked private pre-update archive, new request/job and tests.
Archive is evidence, not permission to restore old managed authority. Next isolate
service environments/HTTP headers, then known before-checkpoint expiry audit gap/
v7 lifecycle acceptance and per-import cleanup. No hosted CI or release/tag claim.

## Web v0.14.2 — flat Status controls, 2026-11-13

Scheduling now uses two aligned label/state/action rows, with equal-sized short
Pause/Resume/Retry buttons and descriptive accessibility labels. Removed both
nested card borders and obsolete CSS overrides; retained only the Status popover
outline and a section divider. Independent controls and exact retry bodies remain.
Python56 pass3.97s; Chromium two affected scenarios plus38 presentation checks and
parent41 pass24.50s (69 skipped), including lost-reply retry and light/dark layouts
at375/960/1440/1920px. Screenshots inspected; Ruff/compileall/JS/diff pass.
Web-only rollout/package/build/footer/45 templates/66 routes/readonly API-cache
preflight/Web200/ten anonymous401/33 served assets pass. Six other service
identities,27 authority fingerprints, audit prefix/jobs and32426 observations
unchanged; integrityok. No live control/device submission. Prepared v7 remains off.
Evidence `/tmp/ftd-flat-status-20261113`; rollback
`ftd-shun-web:lab-pre-flat-status-20261113`. Reload existing tabs.

## Web v0.14.1 lab — Status scheduling and compact navigation, 2026-11-13

Import/restoration Pause and Resume now live together in **Status → Scheduling**
on working pages. The two controls remain independent; existing blocks, reads,
removals and Protected-IP unblocking continue. Status and Managed navigation show
one/two paused controls without hiding activity or errors. Queue keeps actual
work/attention counts. Managed retains a small Status shortcut and Import action.
Protected navigation shows green enabled / red disabled counts from existing
status data, with accessible descriptions; unavailable data is not zero. Initial
HTML and ordinary polling agree, with no extra API/device/provider lookup.
Adjacent action/control typography is shared; mobile groups stay together.
Interrupted control replies retain the exact action/revision/key for explicit
retry; polling does not repeat the POST. Real actor/CSRF/revision/gates remain.

Affected Python345 pass65.79s; final Chromium partitions35+36 scenarios and38 pure
presentation checks pass95.40s/89.98s (two harness parents). Initial partition0
had one obsolete hidden-text assertion plus parent failure; corrected and repeated
clean. Final dedicated controls subcase+parent2 pass23.65s,70 skipped, covers lost
reply/exact retry, live counts and375/960/1440/1920px. Light/dark screenshots were
inspected. Ruff/compileall/JS/diff pass. No new full Python/Rust run or live
operator-control/device-write acceptance is claimed; fixtures are synthetic.

Only Web replaced at18:30:49.068997708Z: image
`sha256:c892197c679bac2d5e09e0a94ca5a4ff17e4b142d4adba5764469f74d958c872`,
container `c59b95d07f1e58af56d656062b3d30233defb2512d1e9cd0790859bc94493acd`,
version/source0.14.1/`d632cacd1756`. Package/build/footer/45 templates/66 routes,
actual readonly v6 API/cache preflight, Web200/ten anonymous401/33 served assets
match. Six other service image/container/start identities remain exact, including
API/feed0.13.0, current v6 agent and approved Cymru worker0.11.0. Integrityok,
27 authority fingerprints, original audit prefix and all26 unknown outcomes match;
32426 observations retained. Fresh read18:30:57Z/errornone, epoch4323 IDLE.
No live pause/resume/policy/job/recovery request or FTD command was submitted.
Prepared source-v0.14.0 recovery code/gates are not activated by this Web rollout.
Rollback `ftd-shun-web:lab-pre-status-controls-20261113`; evidence
`/tmp/ftd-status-controls-20261113`. Reload existing tabs. Next bulk recovery/
lifecycle acceptance and planned per-import unblocking remain.

## Source v0.14.0 — interrupted-v7 offline recovery accepted, 2026-11-13

Separate explicit stopped-executor procedure, not automatic missing-proof success:
`python -m ftd_shun_manager.pending_offline` inspect/classify, then a fresh
inspect-reconciliation/reconcile. Classify only exact unfinished managed-v7 ADDs
as UNVERIFIED and retain ATTENTION. Second backup/review/decision can release only
that original epoch, retaining unknowns/policy. No command replay or fabricated
END/creation. A post-decision complete read is required before new current-policy
work. Both pauses/Protected/retired rules stay effective.1–64 complete claims,
<=16 unfinished, no queued/awaiting/foreign unresolved/captured cleanup/uncertain
REMOVE. Optional immutable classification/compact marker profile; no GET/startup
initialization or v6 conversion. Old writers refuse it. Preserve referenced job/
attempt hashes, claims/ACK/checkpoint/classification audit and key reservations.
Queue report distinguishes phases and never offers the v6 helper for this mode.
See manual/interrupted-v7-recovery.md and normative architecture amendment.

Python full4025 pass/two obsolete expectations failed/four optional skips748.06s.
Removed-form expectation and old control-writer positional simulator corrected;
final affected109 pass17.41s, focused255 pass126.74s/four skips. Late tests include
lost stage ACK, last-renewal timing, unknown ATTENTION phase and exact old-writer
refusal. Chromium recovery subcase+parent2 pass4.87s. Ruff/compileall/diff pass.
No clean second full Python/new Rust/live authenticated-browser claim.

Real separate-profile test only198.51.100.179: one settled ADD, API test exit86
before handoff, hard agent exit137/restart with process-local proof genuinely
lost, original RUNNING/expired lease retained. Both writers then exited0. Real
CLI classification50726c63... and fresh reconciliationf34be643... took two checked
backups, retained old ADD UNVERIFIED and policy, released exact epoch2. Next causal
read17:59:13Z found present with attention0/reviewed history1/no repeated ADD.
Fresh REMOVE VERIFIED/read18:00:29Z, target retired/absent, executor4 IDLE. Four
SSH visits/one ADD/one REMOVE. No persistent journal was deleted or manufactured.
Keep separate volumes/DB/requests/backups/evidence; consumed keys are historical.

Execution imageed543e34e527.../source2945b163eae0. Final artifact888cd8e588ba.../
source1cc51cc4a1ad/version0.14.0 adds only the readonly unclassified-ATTENTION
guidance correction; final tests, real recovered-profile preflight, installed
package/source/footer/44 templates pass. Neither replaced a main service.
Original main agent/API/Web containers/images restarted18:02:36Z, same verifiedv6/
API+feed0.13.0/Web0.13.1; feed/worker/Caddy/Authelia start identities unchanged,
worker0.11.0/Cymru still approved. Read18:02:58Z/errornone/32426 observed, executor
4315 IDLE/integrityok, original authority/audit prefix/all26 unknowns unchanged.
Fixture/authority/new schema absent in original DB. Web200/ten401/33 assets pass.
No main gate/profile/credential/trust/network change or GitHub publication.
Evidence `/tmp/ftd-pending-offline-20261113`, `/tmp/ftd-fpr-offline-20261113`.
Next broader live-interruption/lifecycle acceptance, deliberate separate-store v7
cutover, then per-import cleanup. Main remains unchanged, not v0.14 activation.
Specific next gap: before-checkpoint API restart may fall through ordinary
DeviceLeases.claim expiry using the global queue; its terminal events lack
device_executor attribution (and expiry timestamps precede per-job finishes).
Current strict fallback refuses this, correctly. Implement a compatible audited
expiry contract/tests rather than synthesizing/backdating events or relaxing all
legacy checks. Worker-bound unknown ATTENTION and direct offline RUNNING cases
are covered; this does not claim general active-interruption acceptance.

## Current Web v0.13.1 — direct actions/FPR journal acceptance, 2026-11-13

Current v2 Managed overview has no duplicate bottom action forms/shortcut menu.
Keep row Unblock/Protect/Details, IP-card Stop restoring/Unblock everywhere,
imports/independent pauses/pagination. Existing direct review endpoints remain
valid; preserve frozen consent and pre-consent ready/ordered selection. Removed
unused shortcut JS/CSS, not action execution. Python192 pass37.45s, all71 browser
scenarios+38 Node cases pass ordered partitions exit0 (74/80.58s and37/88.10s;
parent counted twice). Initial selective fixture-order failure retained. Ruff/
compileall/JS/diff,44 templates/package/build/footer/actual readonly API/cache pass.
No full Python/new Rust/authenticated live-browser acceptance claimed.

Separate fresh FPR deferred/journal acceptance passed for only198.51.100.178:
one ADD, API test-harness exit86 after actual settled END/before handoff, idle
agent hard exit137/restart, identical committed71-byte receipt, natural original
lease expiry, automatic recovery and next causal OBSERVED_PRESENT. No repeated
ADD, false VERIFIED creation, manual fence release or old authority replay.
Fresh reviewed cleanup REMOVE VERIFIED; test target retired/absent, executor
IDLE/no unknowns. Four SSH visits/one ADD/one REMOVE. Test writers exited0 before
original v6 agent/API containers/images restarted16:22:38Z. Original authority/
audit prefix/all26 unknowns unchanged; fresh16:23:00Z read/errornone/32426 observed/
integrityok, test address/authority absent from original DB. No secret/trust/network
change or main v7/journal activation. Keep separate DB/volumes/evidence/consumed
requests; private crash harness is not a product flag or reusable receipt.

Only returned Web image changed:84de72414c43..., container22d3f93d6253...,
started16:22:39Z, version0.13.1/source10373155bd99. API/feed remain0.13.0, agentv6;
feed/worker/Caddy/Authelia identities/start times unchanged, Cymru still approved.
Live200/ten401/33 asset hashes/package/footer/build pass. UI evidence
`/tmp/ftd-managed-actions-20261113`; FPR `/tmp/ftd-fpr-journal-20261113`.
Rollback Web `ftd-shun-web:lab-pre-managed-actions-20261113` (0.13.0), retain DB.
Next interrupted/missing-proof/general held recovery and broader lifecycle checks
before persistent deferred cutover, then per-import cleanup. Reload old tabs.

## Previous API/Web/feed v0.13.0 — workspace/history/storage, 2026-11-13

Keep the full mobile wordmark, thin unobtrusive navigation loader, consistent
initially closed About disclosures and immediately visible cached IP fields.
Operator history filters lease/intermediate queue/ACK noise; internal raw audit
remains. Only the exact successful empty ordinary visit may reclaim its transient
CLAIMED row inside checked release; failures, uncertainty, mutations and pending
profiles retain full proof. Observation feed must filter to IP-presence events
before quiet retention is deployed. Do not regress to a raw lease-event cursor.

Draft capacity is four active reviews/owner,16 overall. New saves and daily
maintenance reclaim cancelled/expired/confirmed preparations, never live reviews
or accepted policy/membership/jobs/receipts. GETs remain read-only; failed saves
roll back cleanup. Replay uses the original accepted request, not a disposable
report lookup. Normative amendment/manuals updated; no DDL/wire/gate change.

Python broad3996 pass/four obsolete expectations failed/four skipped718.56s;
corrected expectations/final affected307 pass86.88s, focused188 pass24.34s.
All71 browser scenarios+38 Node cases pass two bounded partitions exit0;
74+37 accounting repeats parent. Test native-navigation readiness race fixed,
strict CSRF retained. Ruff/compileall/JS/diff pass. No second clean full Python,
new Rust/live authenticated-browser acceptance claimed. Actual closed-copy
preflight:31 non-draft hashes/four roots/26 unknowns/audit retained, six reports
reclaimed, quiet visit tested; package/build/footer/44 templates match.

Image db9119b07c0e..., source b821144eec46/version0.13.0. Compatible feed replaced
15:21:27Z; original API/Web exited0, then replacements15:22:07Z. API f8844ef3ebcc...,
Web7e61dffc77c2..., feed8a6d506dfbbd.... Agent/worker/Caddy/Authelia identities/
starts unchanged. Main still verifiedv6/deferredfalse, no persistent journal;
worker0.11.0/Cymru retains approved behavior. No submitted new ADD/REMOVE/policy/
control/recovery, credentials/trust/network change. Ordinary real visit4282 had
zero mutation steps, returned IDLE, no new retained lease pair;15:22:29Z read/
errornone/32426 observed. Six closed reports reclaimed, four roots/original
authority/audit prefix/all26 unknowns unchanged, integrityok. Web200/ten401/
33 assets match. Evidence `/tmp/ftd-workspace-history-20261113`, consistent before
DB retained. Rollback API/Web/feed tags `ftd-shun-api:lab-pre-history-20261113`,
`ftd-shun-web:lab-pre-workspace-20261113`,
`ftd-shun-ip-context:lab-pre-quiet-feed-20261113`; roll API back before old feed,
no DB restore. Deferred/lifecycle acceptance and per-import cleanup remain next.

## Previous Web v0.12.1 — operator-supplied branding, 2026-11-13

Compact terminal/banana header and favicon, README/banner assets, navy/teal
light/dark tokens and decorative empty-list art. Preserve live HTML states,
existing semantic red/green/error colors and compact working tables. Editable
masters/exports in static/branding; no external fonts/resources. App source-build
digest now binds PNG/ICO as well as SVG/CSS/JS; keep this inclusion when adding
assets. See static/branding/README.md and manual/operator-workspace.md.

Python209 pass63.09s;71 Chromium scenarios +38 Node presentation cases pass in
two bounded partitions, both exit0 (74+37 accounting repeats the parent wrapper).
Ruff/compileall/JS/diff,44 templates/66 routes, installed package/build/footer,
actual readonly API/cache and25 assets pass. No full Python/Rust/live authenticated
browser/FPR acceptance claimed. Only Web replaced14:31:38Z, imagefdc616b10a4d...,
container16f7c1296243..., version0.12.1/source942f033744fe. All six other current
service container/image/start identities retained. Live200/ten401/all33 served
assets match;14:32:19Z integrityok, executor4269 IDLE,32426 observed/26 original
unknowns/read14:29:29Z/errornone. No policy/job/gate/profile/device/credential/
trust/network mutation. MainAPI0.2.0/v6 and worker0.11.0/Cymru remain. Rollback
`ftd-shun-web:lab-pre-branding-20261113`; evidence `/tmp/ftd-branding-20261113`.
Reload old tabs; ephemeral reviews must be reopened after the Web restart.
Deferred-v7/journal support remains prepared only; next priorities unchanged.

## Previous source v0.12.0 — optional persistent pending journal, 2026-11-13

Agent-only `FTD_SHUN_AGENT_PENDING_JOURNAL_DIRECTORY`, unset by default, requires
explicit deferred7. Separate0700 owner directory/0600 files, exclusive process
lock, strict bounded checksummed format and atomic file/directory fsync retain
completed pending receipts after agent restart. Only post-handler/SSH/guard/
worker-IDLE publication persists; active/prepared/read-only proof does not.
4096 shared keys; pending eviction commits before identity reuse. Corrupt data
refuses startup; persistence failure never publishes pending proof or retries
SSH. Read-only preflight never initializes/repairs. Optional storage overlay
must not be mounted into API/Web or used to activate v7 by itself. Existing
original checkpoint/ACK/inventory/expired-fence checks remain; no held/unknown
release. See manual/agent-pending-journal.md.

Rust110+9+4 pass/one child fixture ignored, Clippy/locked release/fmt pass;
affected Python249 pass58.02s includes four actual-agent/Python hard restart
cases. Ruff/compileall/diff, networkless non-root preflight and candidate package/
build/footer/43 templates pass. App image4141eb12437c..., agent27648ffcb2f2...,
application source2059b6eb3301/version0.12.0. No full Python/browser or new FPR
acceptance claimed. No runtime/profile/DB/gate/authority/device change submitted;
main API0.2.0/v6 and Web/worker0.11.0 keep exact container/image/start identities.
Evidence `/tmp/ftd-agent-journal-20261113`. Next bounded FPR restart/lifecycle
acceptance plus genuine missing-proof recovery before persistent v7 cutover;
per-import unblocking remains the next functional cleanup increment.

## Previous source v0.11.1 — deferred storage retries accepted on FPR, 2026-11-12

Deferred pre-END checkpoint and settled pending handoff now use the existing
bounded SQL-only result helper. Three attempts/2s lock waits/50–150ms delays/7s
retry-start window, exact original live-lease/ACK/profile rechecks and proved
rollback remain. Only the owning commit may clear queue memory; no ADD, END,
lookup or SSH retry. Non-BUSY, changed evidence, expired permission or exhausted
storage retries retain normal unknown/hold handling. No schema/wire/agent/gate
change or general held recovery. See manual/result-storage-retry.md.

Full Python3982 pass741.80s; focused163 pass67.27s/new20 pass15.08s. Actual writer
locks, partial-write rollback, error-code/count/expiry/changed-ACK boundaries tested.
Ruff/compileall/diff, candidate installed package/build/footer/43 templates and
both nonexecuting v7 preflights pass. No new Rust/browser run: source wire/agent/
UI unchanged. API candidate `18f491778b00...`, source `5c063b112756`, version0.11.1.

Separate fresh storage-retry DB/sockets; original writers exited0, original epoch
3924 IDLE, nine fingerprints/26 unknowns unchanged. Fresh maintenance operation
`a9900a89-574d-4e31-a539-016e6eb7524b` imported only198.51.100.176–177. Private
test-only bootstrap took a real competing SQLite writer lock once at each phase;
both production helper calls logged retry then recovered on attempt2. Actual ADD
visit: one SSH session/two ADDs/one initial full read/one END_PENDING,19.712s.
Settled18:29:53.771Z; automatic read18:29:53.850–18:30:02.881Z confirmed both
OBSERVED_PRESENT without another ADD. Two fresh removals VERIFIED; both targets
retired/absent, isolated executor IDLE, no unknowns. Private harness is not a
product feature flag or executable-guard bypass. Retain its separate DB/logs/keys;
consumed fixture authority cannot be reused.

Experimental services exited0 and original API/agent/Web containers/images were
restarted unchanged18:33:27Z. Main remains v6/API0.2.0/Web0.11.0; the SQL fix is
validated source for deferred mode, not persistent v7 activation. Metadata worker/
feed kept exact start identities and approved Cymru behavior. At18:34:19Z fresh
read18:33:47Z/errornone/attention0/original import32425 complete/32426 observed,
fixtures absent. Original integrity/nine fingerprints/all26 unknowns match;
restored epoch3925 IDLE. Live Web200/ten anonymous401/assets/package/footer/cache
read pass. No main policy/control/recovery submission, secret/trust/network change.
Evidence `/tmp/ftd-pending-storage-20261112`. Missing-agent-journal/general held
recovery and other failure/lifecycle acceptance remain before persistent cutover;
per-import unblocking stays next functional cleanup work.

## Current Web/worker v0.11.0 — Team Cymru enabled, 2026-11-12

The operator explicitly approved the previously pending Web/worker rollout and
persistent public-IP Cymru DNS gap filling. The earlier automatic-review refusal
is resolved by that reply; do not ask again for this exact known-lab scope.
`FTD_SHUN_CYMRU_ENABLED=true` is set in private lab `.env`; tracked default is false.
Only Web/metadata worker were replaced at17:45:12Z. Web image `208c23580f07...`,
container `a93c99546b13...`; worker image `30786f1d6e82...`, container
`3cc3ed303612...`, source/version `b4e13249d625`/0.11.0. Exact image IDs and
unchanged API/agent/feed image/container/start identities are in the evidence.

Initial backfill completed17:51:37Z:3383 attempted,3380 ready/three not_mapped,
zero unattempted/failed. Seven batches (six500/one383) had start intervals
60/64/60/63/63/62s; no forced batches or accelerated cooldown. Combined context
ready for32423 current observations; primary IPFire cache fingerprint unchanged.
A clean worker-only
restart after1500 completed entries exited0; all1500 rows/attempt IDs/times and
the original next-batch deadline stayed identical after restart. Normal scheduled
work then continued. Primary IPFire remains authoritative; missing data is not invented.

Live Web200/ten anonymous401/six served assets/package/build/footer pass; ordinary
Web has no DNS dependency. Three readonly cached-IP card renders retain the same
attempt, source and separate registration-country display. Core integrity/nine
fingerprints/all26 unknowns unchanged immediately after rollout. Final17:52:33Z
comparison retains seven other fingerprints/all26 unknowns/integrityok; protected
policy/IP fingerprints changed through two authenticated operator edits at
17:48:13Z/17:52:12Z (revision3). Audit retained; operator edits were not reverted.
No ADD/REMOVE/policy/control/
recovery submissions or API/agent/feed restart. Original DB/import/overlays/seven
receipts, credentials/trust and network topology retained. Existing outbound
metadata worker alone performs approved DNS queries. Reload old tabs.

Tests and cache-copy validation remain those below; no code changed during this
activation and no repeat full suite or authenticated live-browser claim is made.
Rollback tags: `ftd-shun-web:lab-pre-cymru-20261112`,
`ftd-shun-ip-context-location:lab-pre-cymru-20261112`; disable the worker flag to
stop future queries, retain cache/core data. Evidence `/tmp/ftd-cymru-20261112`.

## Previous source v0.11.0 — candidate awaiting approval, 2026-11-12

Optional worker-only DNS supplementation fills missing IPFire ASN/network names.
Existing outbound metadata worker/feed/cache isolation remains; no API/agent/device
changes. Default false `FTD_SHUN_CYMRU_ENABLED`; refresh defaults weekly. Batches
<=500 IPs/minute, <=8 concurrent DNS questions, <=500 deduplicated ASN-name
questions and30s total. Durable occurrence attempts/15m error backoff, DNS TTL
cache, no page queries. Preserve primary IPFire fields, separate registration
country, explicit multiple origins/source/time and retained stale information.
The worker alone may add `cymru_entries` to its own metadata cache; Web reads only.
Ordinary images have no dnspython. Follow manual/ip-context.md.

Candidate Web `208c23580f07...`, worker `30786f1d6e82...`, source `b4e13249d625`.
Full Python3959 pass691.12s; final affected99 pass1.57s includes three tests added
after full collection. Browser/Node110 pass167.14s. Ruff/compileall/JS/diff,
package/build/footer/43 templates/66 routes and actual readonly API/cache preflight
pass. Real DNS probe8.8.8.8/1.1.1.1 succeeded. A temporary readonly-mounted actual
cache copy filled exactly two real misses (2.38.150.66/4.4.242.26), with primary
IPFire unchanged, view reads unchanged and no immediate restart/cooldown repeat.
No new full run covering the three late tests or live authenticated UI claimed.

Automatic approval review rejected persistent flag activation and Web/worker
deployment because existing instructions retained Cymru as planned, not activated.
An explicit operator approval question is pending; do not retry/indirectly enable
until answered. Rejected command did not execute: live flag absent/false, no live
supplement table, all five captured service IDs/images/start times unchanged.
Nine core fingerprints/all26 unknowns/integrity and primary cache hash unchanged.
Main stays Web0.10.1/API0.2.0/agentv6/local-IPFire worker0.9.0. No FTD commands or
core/schema/authority/credential/trust/network configuration change. Eligible
cache gaps3383; no live backfill has started. Rollback image tags retained:
`ftd-shun-web:lab-pre-cymru-20261112` and
`ftd-shun-ip-context-location:lab-pre-cymru-20261112`.
Evidence `/tmp/ftd-cymru-20261112`. Deployment scope, if approved, is only Web and
metadata worker plus the non-secret lab enable flag; preserve API/agent/feed and
original data. Remaining bulk recovery/lifecycle/Purge/release work still stands.

## Source v0.10.2 — isolated deferred full-tail acceptance, 2026-11-12

Final exact16 groups now use END_PENDING instead of a redundant group verification.
Bounded readonly scheduling preserves intermediate/urgent work; v5/v6 and all
wire/schema/authority/timeout/pause/uncertainty contracts remain. Source
`936da7952899`, app image `e341cf171af0...`, matching agent `c226db65e833...`.
Python broad3929 passed/one obsolete shared-IP link assertion failed796.44s;
that assertion was corrected and final version/order10 pass1.86s. Deferred/shared
176 pass120.49s. Ruff/compileall/diff and configured nonexecuting checks,
installed package/build/footer/43 templates pass. No clean second full run or new
Rust/browser suite claimed; agent source/wire unchanged.

Separate prepared deferred-tail DB/sockets were used with original inventory/
agent-only credentials/network. Original Web/API then agent actually exited0;
original epoch3877 IDLE/no RUNNING before experimental writers started. Fresh
actor-attributed operation `82603a46-dc48-474e-a05f-ec099aa23b1c` imported exactly
198.51.100.160–175 after a real complete absence read. One60.378s SSH visit sent
16 ADDs/16 retained target preflights/one initial full read, terminal pending16.
Real settlement15:28:46.154Z preceded automatic read15:28:46.263–15:28:54.528Z:
all16 OBSERVED_PRESENT, no repeated ADD or false VERIFIED creation. This is a
bounded normal-path acceptance, not bulk-throughput/general crash recovery.

Cleanup:16 fresh ready-removal requests retired all16 targets; all16 removals
VERIFIED, fixtures absent, no uncertainty. Existing ten-submissions/minute guard
refused request11 with429; after the interval the exact original frozen key/body
was used, no limiter bypass. Clean API restart/complete read retained absence,
32 terminal jobs/no new ADD. Experimental API/agent stopped exit0 at15:34:49Z;
their containers, separate volumes/DB, requests and logs are retained. Do not
replay consumed fixture authority or apply its private overlay to main services.

Same original main agent/API/Web containers/images restarted at15:35Z; main stays
v6/API0.2.0/Web0.10.1. Main IDLE epoch3878/no RUNNING, integrityok/nine authority
fingerprints/all26 unknowns unchanged; fresh read15:35:25Z, errornone/attention0,
original import32425/32425 complete,32426 observed/Unmanaged1, fixtures absent.
Web200/ten anonymous401/assets pass; metadata services unchanged. Original DB,
overlays, controls, seven recovery receipts/trust/secrets remain. Persistent v7
cutover/general held recovery remain unfinished. Evidence
`/tmp/ftd-deferred-tail-20261112`; see manual/deferred-confirmation.md. Keep Team
Cymru in the next metadata slice alongside remaining lifecycle/recovery work.

## Current Web v0.10.1 lab — IP backdrop dismissal, 2026-11-12

Web `df26509b4fc9...` / `bb0de6058fb4...` started14:35:00Z, version0.10.1/source
`46e1c68725aa`. A primary pointer press/click wholly on the native IP backdrop
uses the same history-aware close as Close/Escape. Padding clicks and drags from
inside do not dismiss; nested frozen action reviews keep their original request.
Only Web changed; every other image/container/start identity, overlays/data/
gates and worker/API/agent remain. No state/cache/policy/job/device mutation.
Python19/.56s, focused Chromium overlay subcase+parent2/10.71s (69 skipped),
source checks and built package/footer/43 templates/66 routes/readonly API
preflight pass. Web200/ten anonymous401/six served assets match. No broad suite
or live authenticated-browser/device-write acceptance claimed. Evidence
`/tmp/ftd-ip-backdrop-20261112`, rollback Web
`ftd-shun-web:lab-pre-backdrop-20261112` (0.10.0). Reload old tabs.

## Previous Web v0.10.0 lab — shared IP objects and navigable frame, 2026-11-12

Web `66f3c372de79...` / `14ae4b55611c...` started14:12:13Z, version0.10.0/source
`ec6c5836447e`. Address/badges use a fixed first line; metadata/placeholder uses
a reserved second line. Shared components cover Shuns/search/Managed/Protected/
history/Queue and displayed import rows. Readonly cache selection uses only
presented collections,100-key chunks/one snapshot, maximum1000 distinct IPs for
the whole protected list. The default cache-reader limit remains100. No traversal
of hidden parsed lists/authority manifests or provider/device demand on views.

Canonical IP links progressively open the existing GET workspace in a native
frame and update the URL. Back/Close restores the list URL/query; Forward reopens;
copy/reload/Open page/modified clicks remain ordinary canonical links. Background
refresh keeps the original document URL; modal markup strips scripts/controllers/
live ownership and namespaces IDs/label references. Frozen action reviews remain
unchanged, including when IP details open above them. Disclosure booleans/summary
focus persist through live replacement; same-tab reload uses bounded session
storage, never form/CSRF/token/body storage. Follow operator-workspace.md.

Only Web changed. Worker0.9.0/API0.2.0/agent/feed/Caddy/Authelia retain exact image/
container/start identities, all overlays/data/gates remain. No policy/job/consent/
control/recovery/device mutation. At14:12:53Z integrityok/nine original hashes/all
26 unknowns unchanged; normal3857 LEASED, not global idleness. At14:12:59Z no error/
zero unresolved attention, original import32425/32425 complete,32426 observations/
Unmanaged1. Package/source/footer/43 templates/66 routes/readonly actual API
preflight/Web200/ten anonymous401/all six served JS/CSS assets match.

Python broad284/61.62s and final86/1.59s pass, including real synthetic Web/cache
integration for protected/history and no-source-change. Browser broad107 pass/
one ADD-label case plus parent failure; restored the operation label and focused
five-case accounting (four subcases+parent)/22.07s passes. Final overlay/focus run
two-case accounting (one+parent)/10.05s passes. Initial fixture lacked new assets;
fixed and separately rechecked all six affected scenarios. No clean second full
Python/browser or live authenticated-browser/device-write acceptance claimed.
Ruff/compileall/JS/diff pass. Evidence `/tmp/ftd-ip-workspace-20261112`.
Rollback Web `ftd-shun-web:lab-pre-ip-frame-20261112` (0.9.1); reload old tabs.

## Previous Web v0.9.1 lab — exact IPFire lookup links, 2026-11-12

Web `793fef28580a...` / `0bafb1487a9f...` started13:40:06Z, version0.9.1/source
`47b0d5b73623`. Source in IPFire cards opens the exact canonical displayed IPv4
at `https://www.ipfire.org/location/lookup/<IP>`; general footer attribution and
old RDAP targets remain. Rendering does not issue a network request or alter the
cached payload. Worker0.9.0/API0.2.0/agent/feed/Caddy/Authelia retain exact image/
container/start identities. All overlays, metadata/core storage and gates remain.
No policy/job/control/consent/device change. Read-only actual217.61.226.186 cache
render verifies the lookup URL and general footer; Web200/ten anonymous401/assets/
package/build/footer/42 templates/66 routes/readonly API preflight pass.
Python81/1.44s and Chromium69/163.40s (including exact IPFire href) pass; source checks
pass. Evidence `/tmp/ftd-source-link-20261112`, rollback Web
`ftd-shun-web:lab-pre-ipfire-links-20261112` (0.9.0). Reload old tabs.

## Previous Web/worker v0.9.0 lab — local IPFire context, 2026-11-12

The operator explicitly replaced once-per-occurrence RDAP-only enrichment with
local IPFire context for all current/missing IPs and periodic refresh. The newer
architecture amendment supersedes the old no-backfill/no-active-refresh rule
for this provider. Keep isolated query-only feed/own-cache semantics; do not
send whole IP lists externally or turn metadata into policy authority.

Web image `e0f1efbe5ece...`, worker `159d343157bb...` share0.9.0/source
`7456eaac341b`. Web `560959a1c775...` started13:27:15Z; worker `444f6cdc6ff2...`
started13:27:15Z and was restart-checked at13:29:55Z. API0.2.0, agent, Caddy,
Authelia and feed0.8.0 retain exact images/containers/start times. Existing three
lab overlays plus IP-context overlay remain; deferred-v7 stays source-only/off.
Only the optional worker target installs Debian location/python3-location; no
native tools or internet were added to Web/API/agent. New `location-cache.db`/
verified `location.db` live in the existing separate metadata volume. Old RDAP
`cache.db` and its two consumed attempts are retained, never repurposed.

Default signed-source update daily, cache fallback refresh weekly, immediate
local refresh after a different source generation. Both intervals configurable.
Fixed official HTTPS download, signature/readability before atomic replacement,
bounded download/decompression/native batch execution; preserve good source/data
on failure. Missing entries retry after source change/interval, native errors
back off15m, download errors1h. Page/dialog reads never start provider work.
Follow docs/manual/ip-context.md. Team Cymru remains a documented alternative,
not enabled as a fallback or recurring bulk stream.

Actual baseline32426: 65 local batches processed32425 public IPs between13:27:33Z
and13:28:02Z,29045 ready/3380 genuinely not_in_dataset/one special-use skipped.
No local-lookup failures. Both old sampled IPs now have ASN/operator/country.
A real worker restart retained the counts/attempt times/daily schedule, with no
new download or batch. At13:28:42Z integrityok/nine original fingerprints/all26
unknowns unchanged,3842 IDLE/no RUNNING. At13:28:48Z no last_error/zero unresolved
attention, original import32425/32425 complete,32426 observations/Unmanaged1.
No new shun command, policy/job/control/consent/recovery mutation by this change.

Focused Python250/61.39s plus final config/template/core106/1.66s and Browser/
Node107/174.96s pass. Source checks/package/build/footer/42 templates/66 routes/
actual readonly API preflight, Web200/ten anonymous401/assets/cache rendering/
filtered composition/isolation pass. Signed native dataset accepted; initial
64MiB decompression-limit refusal retained, final128MiB bound verified. Initial
restricted ASGI test run stalled; the unrestricted core62/1.09s passes. No new
full Python/Rust suite or live authenticated-browser/production acceptance claimed.
Evidence `/tmp/ftd-location-20261112`. Web rollback
`ftd-shun-web:lab-pre-location-20261112` retains0.8.0; old helper image retained as
`ftd-shun-ip-context:rdap-0.8.0-20261112`. Stop the new worker to stop updates;
never reset/restore original DB or remove metadata volumes for rollback.

## Previous Web/helpers v0.8.0 lab — isolated IP context, 2026-11-12

Web/feed/worker image `26ffcb45c5e6...` runs0.8.0/source `f57df396aeba`.
Web `b9c3a9bd978a...` started12:54:25Z, feed `09e1d81a6be3...`12:53:06Z,
worker `786052dc4a6a...`12:54:03Z. API0.2.0 `454e6336b0b2...`/`6b548900c147...`
and agent `8d9f196ceea1...`/`4b2aa4744e96...` retain exact start times; neither
restarted. Original DB/v6/import/all three overlays/seven receipts remain.
Add `deploy/compose.ip-context.lab.yml --profile ip-context` for the authorized
RDAP services/cache mount; this is NOT the deferred-v7 overlay/activation.

Outbound worker has only its own cache and dedicated observation UDS, no core
DB/credentials/control/device/edge access. Networkless feed uses existing source
query-only reads, RW mount solely for WAL/SHM bookkeeping. Independent low-write
cache uses rollback journals, not source-WAL changes. Default-off RDAP, one
persisted attempt per global observed occurrence, no page/restart/age retry or
silent baseline backfill. Only confirmed disappearance/redetection permits a new
attempt. Exact fixed HTTPS registry/referral bounds, no retained contact data;
Web revalidates only displayed cache entries. Follow manual/ip-context.md.

Initial32426-observation baseline attempted exactly two existing public IPs:
one APNIC TH/TOTNET ready, one unavailable referral outside the allowlist. Do not
reset/reprime/retry that active occurrence or loosen trust. Five actual readonly
Web cache reads/renderings kept two attempts. At12:54:56Z integrityok/nine original
fingerprints/all26 unknowns unchanged,3832 IDLE/no RUNNING. At12:55:02Z no error/
zero unresolved attention, original import32425/32425 complete,Unmanaged1.
No new policy/job/control/consent/recovery or FTD command.

Full Python3889 pass/one obsolete attribute-order assertion, fixed and covered by
final focused159/34.63s; no second clean full run. Browser/Node106/162.62s passes.
Final journal correction tested by focused SQL and real Docker synthetic feed/
unchanged source/closed-cache readonly mount. Ruff/compileall/JS/diff, final
package/build/footer/42 templates/66 routes/actual readonly API preflight pass.
Web200/ten anonymous401/assets/cache render pass. Browser authentication fixtures
are synthetic, no live authenticated-browser/device-write acceptance claimed.
Evidence `/tmp/ftd-rdap-20261112.nnmWxu`, including initial cache failure retained.
Rollback Web `ftd-shun-web:lab-pre-rdap-20261112` (0.7.0); stop worker for outbound
shutdown. No original DB reset/rollback or volume cleanup. Reload old tabs.

## Previous Web v0.7.0 lab — IP action dialogs, 2026-11-12

Web `a2519be248ae...` / `4b96861ec4e9...`, source `5c95f3c5609d`, started11:57:20Z.
Native dialogs progressively enhance unblock/retirement reviews, with explicit
button consent instead of typed IP. Original scope/CSRF/actor/key/expiry/gates/
ready-versus-ordered checks remain; correctly typed old-tab submissions remain
valid. Lost/5xx replies retain exact body/key for explicit retry, no auto resend.
Ordinary HTML unblock also prepares first. Errors negotiate HTML versus JSON.
Rows expose Unblock/Make managed/Protect/Details; adoption GET only prefills.

Full Python3840 pass/12 obsolete typed-input/absence-of-row-forms assertions;
updated assertions and final focused277/76.42s pass, no second full run claimed.
Browser/Node105/152.73s pass, mobile/light/dark dialog captures; Ruff/compileall/
JS/diff and actual package/build/footer/41 templates/66 routes/readonly API
compatibility pass. Web200/ten anonymous401/served assets match. At11:57:51Z
integrityok/nine original fingerprints/all26 unknowns unchanged,3818 IDLE/no
RUNNING. API0.2.0 `454e6336b0b2...` / `6b548900c147...` and agent
`8d9f196ceea1...` / `4b2aa4744e96...` did not restart. Original DB/v6/all three
overlays/import/seven receipts retained; no consent/policy/job/device test writes.
Rollback `ftd-shun-web:lab-pre-action-dialogs-20261112`. Evidence
`/tmp/ftd-action-dialogs-20261112.MrUpBt`. Reload old tabs.

Operator explicitly authorized a separate background RDAP component and outbound
public-IP lookups on this known lab on2026-11-12. Do not ask again for that scope.
Keep Web/API/agent isolated; advisory bounded cache, once per detected global IP
occurrence, no view-triggered requests or silent full-list backfill. The announced
initial acceptance scope is two existing public IPs, no FTD write. Implementation
follows; this Web-only delivery has not enabled external lookups.

## Previous source v0.6.0 — completed pending-handoff crash recovery, not activated, 2026-11-12

Pre-END append-only checkpoint binds the original v7 visit, final ordered ACK
group and known verified/no-op prefix. Before ordinary expired-lease processing,
one bounded real local agent completion lookup may atomically hand unchanged
original RUNNING jobs to awaiting confirmation and release that exact expired
LEASED fence. No renewal/ADD replay/creation attribution; return to scheduler for
the causal full read. Retention preserves the unreleased checkpoint/prefix.
Missing/active/foreign proof, changed inventory/evidence, unknowns/ATTENTION or
persistence failure retain the old fence. Ordinary handoff keeps live checks.

This is source-only on the existing exact pending profile: no DDL, protocol/
agent/default/configuration/runtime change. Current Web0.3.2/API0.2.0/agent/v6,
original DB/import and all overlays remain. General held-epoch recovery and
bounded real-device acceptance remain before fresh-store cutover. Follow
docs/manual/pending-restart-recovery.md; never use historical receipts as proof.
Clean full Python3849/730.65s and final focused232/83.81s pass (including all103
restart/lookup cases). Real seqpacket and fresh-interpreter synthetic
probe pass: exactly one lookup, two awaiting jobs, unchanged claims/ACKs and
idempotent local replay. Maximum64-claim prefix/retention, rollback, original
fence/inventory substitution, missing/foreign proof and cancellation tested.
Ruff/compileall/diff pass. No Rust/browser rerun: no agent/JS/template changes.
Build `fd022bf7556b`, app `37b22683c92f...`, local tag
`ftd-shun-manager:source-0.6.0-pending-restart`; package/footer/39 templates,
both networkless fresh-profile preflights, wrong-profile refusal and unchanged
synthetic state/immutable archived-v6 readonly pass. Evidence
`/tmp/ftd-pending-restart-20261112.3pgwg6`. At11:09:04Z integrityok/nine original
fingerprints/all26 unknowns unchanged,3809 IDLE/no RUNNING;11:10:40Z running/
no error/zero unresolved attention,26 reviewed, original import32425/32425
complete,32426 observations/Unmanaged1. All actual image/container/start identities
unchanged. No live deployment/profile/consent/control/recovery or FTD command.

## Previous source v0.5.0 — configured deferred selection, not activated, 2026-11-12

Build `c7b297637706`, app `aaa47fe070ea...`, agent `c226db65e833...`, tags
`ftd-shun-{manager,agent}:source-0.5.0-configured-deferred`. New literal default-off
`FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED` must match grouped7/client/API/agent and
existing exact pending execution/ordered/control storage. Old flags/version7 alone
refuse. Factory binds exact DeferredContinuousDispatcher/real Unix client; no
injected substitute, initialization, conversion or verified fallback. API remains
continuous-managed with an explicit status boolean. Preflights report selection.
Optional compose.deferred-lab.yml selects separate deferred-v7.db after the other
three overlays; it has NOT been applied. Current defaults/env/data/services stay.

Full Python3793/768.42s, focused223/76.41s, Rust100+8+4/Clippy/locked release/fmt,
Ruff/compileall/diff pass. No browser rerun (no template/JS change). Real API consent
through actual local binary client tests pending handoff/later confirmation and
idempotent replay without duplicate ADD or creation attribution. Candidate package/
build/footer/39 templates, both actual configured preflights in networkless tmpfs,
wrong-profile refusal, archived-v6 readonly and release-agent synthetic check pass.
Composition check filters only flag/path fields, never dumps resolved secrets.
Evidence `/tmp/ftd-configured-deferred-20261112.5UWIQu`. At10:35:31Z integrityok/
nine original hashes/all26 unknowns unchanged,3802 IDLE/no RUNNING;10:35:36Z
running/no error/zero unresolved attention, original import32425/32425 complete,
32426 observations,Unmanaged1. Web0.3.2/API0.2.0/agent identities/start times/v6
unchanged. No live gate/schema/consent/control/recovery/device request. Next
compatible crash/held-epoch recovery and bounded real-device acceptance before
planned lab cutover. Never use current v6 DB or old receipts to activate this mode.

## Previous source-only v0.4.0 — deferred setup and pauses, 2026-11-12

Build `c9aa7db3143e`, candidate `d367a403102e...` /
`ftd-shun-manager:source-0.4.0-deferred-profile`. `ftd-shun-dev-init --profile
deferred-confirmation` creates a separate absent-destination private empty profile:
pending evidence/execution/retries before ordered cleanup/promotion and both
controls. Default verified stays unchanged. Report/audit identify profile; no old
data conversion, environment/SSH read, authority or configured v7 activation.
Ordinary configured workers refuse the new DB. Retry timing/discovery now skip
the relevant paused kind before demand/admission, preserving bounded cursors,
confirmation/manual/periodic reads, protected unblocks and strict Resume barriers.

Full Python3764/728.06s, focused206/103.67s and Ruff/compileall/diff pass. No Rust/
browser rerun (no agent/frontend change). Candidate installed package/build/
footer/39 templates, both actual fresh CLI profiles in networkless tmpfs and
immutable actual-v6 archive read compatibility pass. Evidence
`/tmp/ftd-deferred-profile-20261112.IQ4AkE`. No live profile/data/configuration,
service restart, gate, consent/control/recovery or device request. At09:51:52Z
integrityok/all nine original fingerprints/all26 unknowns unchanged; ordinary
epoch3792 LEASED, not globally idle. At09:51:56Z running/no error/zero unresolved
attention, original import32425/32425 complete,32426 observed,Unmanaged1. Current
Web0.3.2/API0.2.0/agent identities/start times/all overlays/v6 remain unchanged.
Next matching configured transport/API composition, compatible crash recovery
and bounded fresh-store lab acceptance; never enable v7 by widening old flags.

## Current Web v0.3.2 lab — plain protection wording, 2026-11-12

Web `6aa4928a4a1e...` / `3bd44ee1e4d9...`, build `2c31c6d962b1`, started09:19:29Z.
Protected IPs now explains automatic unblocking, disabling without reblocking,
turning off auto-restore and using a new import to keep an IP blocked again.
Shared Managed help, IP notices and operator manuals use the same meanings;
technical details remain separate. Write operator copy as actions/consequences,
not "matching managed maintenance", "old rules" or hidden revision mechanics.
No policy/permission/form/guard/API/agent/schema/gate change. Source-only v7
work below remains unavailable in configured services. API0.2.0 `454e6336b0b2...` /
`6b548900c147...` and agent `8d9f196ceea1...` / `4b2aa4744e96...` did not restart.

Focused248/45.47s and final browser104/172.63s pass; no full Python/Rust rerun for
this copy-only increment. Ruff/compileall/JS/diff, all39 templates/66 routes,
package/build/footer, actual readonly API compatibility and served hashes pass.
Web200/ten anonymous routes401. At09:19:50Z integrityok/all nine original hashes/
all26 unknowns unchanged,3785 IDLE/no RUNNING;09:19:54Z running/no error/zero
unresolved attention, original import32425/32425 complete. No live consent/policy/
control/recovery/device request. Preserve all overlays/DB/unknowns/seven receipts.
Rollback `ftd-shun-web:lab-pre-protection-copy-20261112` (0.2.4). Evidence
`/tmp/ftd-protection-copy-20261112.1emA7G`. Reload old tabs. Browser acceptance is
synthetic; no actual authenticated-browser/device-write acceptance claimed.

## Previous source-only v0.3.1 — lost pending-terminal response, 2026-11-12

Build `7a2ee3fd0343`, app `e4225632b119...` /
`ftd-shun-manager:source-0.3.1-pending-lookup`, agent `aaaf7e590015...` /
`ftd-shun-agent:source-0.3.1-pending-lookup`. New bounded `0x1e` journal query is
distinct from read-only `0x19`. Publish only exact executed END_PENDING scope
after successful disconnect and handler/resource/guard/worker-IDLE completion.
The original live client can query once after fully sent terminal response loss;
malformed evidence/lost stage ACK never selects it. Exact original ACK scope
still needs unchanged atomic live-lease handoff; result awaits causal read, never
VERIFIED creation. Absent/active/restarted/evicted/foreign proof and DB failure
retain unknowns/holds. No historical unknown recovery, CLI resend or live v7.

Full Python3739/693.26s, focused233/46.81s, Rust100+7+4/locked release/Clippy/fmt,
Ruff/compileall/diff pass. Candidate package/build/footer/39 templates,
archived-v6 readonly compatibility and networkless synthetic agent check pass.
Evidence `/tmp/ftd-pending-lookup-20261112.ZmmzuK`. No lab service restart/schema/
gate/consent/control/recovery/device operation. At08:47:10Z integrityok/all nine
fingerprints/all26 unknowns unchanged,3779 IDLE/no RUNNING. At08:47:12Z running/
no error/zero unresolved attention,26 reviewed, original import32425/32425 complete,
32426 observations/325pages,Unmanaged1. Both controls Active/revisions2/4/six requests.
Current Web0.2.4/API0.2.0/agent/v6 stay unchanged; all overlays/evidence retained.
Next general crash/held-epoch recovery and configured fresh-store acceptance.
No browser/live-authenticated/FTD-write or throughput acceptance claimed.

## Previous source-only v0.3.0 — initial settled-pending consent, 2026-11-11

Build `1fa9fb5b673b`, validation image `6a239f767131...` /
`ftd-shun-manager:source-0.3.0-pending-capture`. New consent may capture an exact
still-maintained AWAITING_CONFIRMATION target after original settled-v7 proof,
before its first read. Strict running/settled variants support mixed fleets.
Settled fields use kind/session/settled_at, never fabricated live lease_until;
digest binds immutable original claim/ACK/member/session. Original ADD expiry
may be historical; fresh cleanup authority cannot renew/replay that ADD. Current
full scope/protection/inventory/fences/uncertainty/capacity guards remain. A read
arriving during review rejects rather than switches mode/key. Retention/promotion
recheck stable original proof. Multi-RUNNING guards remain; no new schema, CLI,
binary wire, runtime selector or live v7 activation.

Clean full Python3688/644.99s, final focused271/62.98s/browser104/150.12s pass. Package/
build/footer/all39 templates and actual-v6 readonly compatibility pass. Actual
0.2.5 image refuses new-variant data;0.3.0 accepts old and new consent fixtures.
Evidence `/tmp/ftd-pending-capture-20261111.dgzULM`. Current Web0.2.4/API0.2.0/
agent/v6 DB/import/all overlays unchanged; no deployment, lab mutation/consent/
control/recovery. Next compatible deferred recovery, configured fresh-store
composition and bounded acceptance; do not enable v7 by widening old flags.
Additional guard refuses legacy outcome substitution for settled predecessors;
the earlier full run was stopped at33% and restarted on final source. Direct
readonly live-file validation hit a WAL/checkpoint race; final compatibility uses
exclusive consistent archive `private-backups/pending-capture-validation-20261111-52158ed5/readonly-v6.db`
(integrity/FKs ok), never execution/restore authority. No service was stopped.

## Previous source-only v0.2.5 — captured cleanup across deferred handoff, 2026-11-11

Source build `fcd5e3f4e342`, validation image `dadaed3d3b34...` /
`ftd-shun-manager:source-0.2.5-deferred-ordered`. Exact fresh pending-execution
profile may combine existing ordered reservation/promotion storage; initialize
empty deferred layout before paused/quiescent ordered extensions. No new DDL,
selector/wire/default or live initialization. Recovery combinations still refuse.
An accepted qualifying RUNNING ADD may become AWAITING_CONFIRMATION; promotion
waits for exact original claim/owner/epoch/first causal complete observation,
not IDLE/ACK alone. Current full-scope guards/deadline and unknown holds remain.
New ADD observation states are not valid REMOVE outcomes or creation proof.
Initial already-awaiting capture/multiple-RUNNING relaxation remain unsupported.

Full Python3665/663.63s, focused125/41.51s/browser103/147.03s pass. Candidate package/
build/footer/all39 templates and readonly current-v6 profile pass. Actual0.2.4
image refuses the new synthetic combination;0.2.5 accepts. Evidence
`/tmp/ftd-deferred-ordered-20261111.5MJ4ky`. No lab deployment/job/consent/control/
recovery or device experiment. Current0.2.4 Web/API0.2.0/agent/v6 DB/import/all
overlays remain as below. Finish pending capture/recovery/configured fresh-store
composition and bounded acceptance before enabling v7; do not merely widen flags.
Readonly18:22:33Z: running/no error/zero unresolved attention,26 reviewed retained,
original import32425/32425 complete,32426 observations/325 pages,Unmanaged1.
Actual Web/API/agent IDs and start times still match the prior checkpoint; no
restart or device command was submitted by this source-only increment.

## Current Web v0.2.4 lab — unified Unblock, 2026-11-11

Source0.2.4/build `e48a5a494686`, Web `5f662db4b804...` / `b7ee92aab502` unifies initial
IP Unblock preparation. Validate a complete local preflight before any consent:
READY selects the ready review from the same exact scope, WAITING_ADD selects
ordered consent with original captured work, BLOCKED/invalid data never falls
back. No existing token/confirmed/unknown request may switch mode/scope/key or
replay work. Old explicit routes and independent gates remain separate. Technical
review evidence is collapsed, not removed; consequences/blockers/confirmation
stay visible. Single-device workspace has no redundant fleet/wait button.

Full Python3646/637.56s, focused152/36.64s/browser102/146.23s and actual API readonly
compatibility pass. All39 templates/66 routes/package/footer agree. Only Web was
replaced at17:13:11Z; API0.2.0 `454e6336b0b2...` / `6b548900c147` and agent
`8d9f196ceea1...` / `4b2aa4744e96` did not restart. No schema/protocol/gate/
authority/secret/network changes. Retain
0.2.3 rollback `ftd-shun-web:lab-pre-unified-unblock-20261111` and all overlays/
original data. Evidence `/tmp/ftd-unified-unblock-20261111.qgHlnY`. Follow
docs/manual/operator-workspace.md and the pre-consent architecture amendment.
Web200/ten anonymous routes401/assets pass. At17:13:30Z integrityok/nine original
fingerprints/all26 unknown rows unchanged,3600 IDLE/no RUNNING; at17:13:37Z running/
no error/zero unresolved attention, original import32425/32425 complete,32426
observed/325 pages,Unmanaged1. Controls Active/importsrev2/restorationrev4/six
requests unchanged. No new lab job/consent/control/recovery/device experiment;
seven recovery receipts retained. Reload old tabs. UI acceptance is synthetic,
not live authenticated browser/device-write acceptance.

## Previous Web v0.2.3 lab — visible IP actions, 2026-11-11

Web `0aeccc99347c...` / `959f1f5edc81` runs0.2.3/source `a659ca2aa480`, started
16:02:07Z. Lists use Manage IP; the IP workspace exposes device retirement/ready/
ordered/fleet review actions without disclosures, including absent enabled
managed targets. Existing full local scope validation is shared as a pure read;
no token/consent on GET. Import/protection links prefill a validated IPv4 only.
Short confirmation labels retain visible consequences/all existing guards.
No API/agent/schema/protocol/gate/authority changes. API0.2.0 `454e6336b0b2...` /
`6b548900c147` and agent `8d9f196ceea1...` / `4b2aa4744e96` did not restart.
All three overlays/original DB/import/v6 remain. Compatible rollback Web:
`ftd-shun-web:lab-pre-ip-workspace-20261111` (0.2.2).

Full Python3628 pass/one pre-collected obsolete unanchored-URL assertion649.08s;
final focused173/50.80s and explicit new-case8/2.72s pass. No second clean full
run claimed. Final browser/JS102/150.78s pass; mobile/light/dark, focus retention,
disabled/readonly actions and substituted scope tested. Ruff/compileall/diff,
configured composition/all39 templates/package/build/footer and actual local-API
scope compatibility pass. Web200/eight anonymous routes401/source assets pass.
At16:02:32Z integrity ok/nine original hashes/all26 unknown rows unchanged,
3583 IDLE/no RUNNING. At16:02:39Z running/no error/zero unresolved attention,
26 reviewed retained, original import32425/32425 complete,32426 observed,Unmanaged0.
Controls unchanged Active/imports rev2/restoration rev4/six requests. No lab
mutation/control/consent/recovery request; seven receipts retained. Evidence
`/tmp/ftd-ip-workspace-20261111.nHVR54`; reload old tabs. Actual authenticated
live browser/device-write acceptance is not claimed; UI integration is synthetic.

## Previous Web v0.2.2 lab — grouped pauses and current-only Queue, 2026-11-11

Web `5fd215581cf8...` / `219bcead8193` runs0.2.2/source `c00f0cbd7a75`,
started15:27:12Z. Pause labels/state/buttons form compact outlined groups.
Queue renders current work and unresolved attention only; completed operations,
completed/cancelled imports without attention and reviewed history remain stored
but leave the popup. Active progress/unknown warnings remain. No backend changes
beyond the source version literal; API0.2.0 `454e6336b0b2...` / `6b548900c147`
and agent `8d9f196ceea1...` / `4b2aa4744e96` did not restart. All three overlays,
original DB/import/v6/gates remain. Rollback Web:
`ftd-shun-web:lab-pre-current-queue-20261111` (compatible0.2.1).

Full Python3621/671.80s, final focused91/4.33s, final browser/JS101/151.04s pass;
1920–375px group association, terminal transitions, inactive-import attention
and invalid-review conservative fallback tested. Compileall/Ruff/diff/configured
composition/all38 templates/build/package/footer/assets pass; Web200/seven
anonymous routes401. At15:27:35Z integrity ok/nine original hashes/all26 unknown
rows unchanged,3574 IDLE/no RUNNING. At15:27:42Z running/no error/zero unresolved
attention,26 reviewed retained, original import32425/32425 complete,32426 observed,
Unmanaged0. Controls unchanged Active/imports rev2/restoration rev4/six requests.
No new jobs/control/consent/recovery or device experiment. All seven receipts
retained. Evidence `/tmp/ftd-queue-ui-20261111.XbXQzR`. Reload old tabs; browser
acceptance uses synthetic fixtures, not a live authenticated session.

## Previous Web v0.2.1 lab — compact operator workspace, 2026-11-11

Web `2d364ae45a57...` / `a7fff523b558` now runs **0.2.1**, public source ID
`b4f8eccc19e8`, started13:09:55Z. API `454e6336b0b2...` / `6b548900c147`
stays0.2.0 and agent `8d9f196ceea1...` / `4b2aa4744e96` is unchanged; neither
restarted. All three overlays/original DB/import/v6 and gates remain. Web-only
layout/refinement, no schema, authority, consent, recovery or device work added.
Rollback Web: `ftd-shun-web:lab-pre-compact-ui-20261111` (compatible0.2.0).

Full Python3621/661.72s, final focused123/28.91s and browser/Node100/149.23s pass;
compileall/Ruff/diff/configured composition/template/build/footer/assets pass.
Browser harness now waits for complete HTML/deferred controllers, not a partially
parsed table. Desktop/mobile light/dark layouts checked with synthetic fixtures.
Live health200/anonymous protected routes401; no live identity spoofing.

At13:10:22Z integrity ok/all nine original hashes/all26 unknown rows unchanged,
3535 IDLE/no RUNNING. At13:10:30Z running/no error/zero unresolved attention,
26 reviewed retained; original import complete32425/32425, observations32426,
Unmanaged0. Independent controls unchanged across rollout: both Active, imports
revision2/restoration revision4 (six existing requests; no control requests sent
by this increment). Preserve all seven recovery receipts. Private evidence and
screenshots `/tmp/ftd-compact-ui-20261111.fcKSDV`. See operator-workspace.md under
docs/manual; old tabs need a reload. No large-load/live-authenticated-browser
or production acceptance claim.

## Previous v0.2.0 lab — independent pauses and consistent lists, 2026-11-11

API `454e6336b0b2...` / `6b548900c147`, Web `79a0dcfb1c10...` /
`714f72fa976a` run product **0.2.0**, public source ID `6638b65ca610`.
Agent `8d9f196ceea1...` / `4b2aa4744e96`, all three overlays/original managed DB/
completed import/v6 selection remain. No agent, secret/trust/network/gate or
protocol changes. Old API/Web actually exited 0 at IDLE epoch3512/no RUNNING.

Explicit pause-profile initialization was rehearsed then applied with checked
backup `private-backups/ux-pauses-20261111/before-controls.db`: all 31 original
tables unchanged during extension, two active control rows/empty ledger added.
Actual old image refuses this profile. `lab-pre-operator-controls-20261111` images
are forensic, NOT a supported downgrade against the new DB. Keep compatible local
`ftd-shun-{api,web}:lab-operator-controls-0.2.0-20261111` for future rollback;
never drop control guards or restore stale authority to undo the extension.

Four fresh attributed lab control requests independently paused/resumed imports
and restoration; original-key replay did not toggle them again. Both now Active,
revision2, barriers11:37:40.485Z/11:37:40.982Z. No new shun fixture/jobs were
submitted. Fresh read11:37:57Z is after both barriers; 11:38:50Z running/no error/
zero unresolved attention, 26 reviewed unknowns retained. Original import complete
32,425/32,425; 32,426 observed, Unmanaged0. Integrity ok/all nine original hashes
and all unknown rows unchanged. Normal3514 was active at11:37:56Z, not global idle.

Full regression3618 pass plus two stale display-order/route-set expectations,
corrected and rerun: final focused256 and66 pass (also cover the extra NULL-row
test added after full collection). Browser/Node97 pass/156.33s; source checks,
configured non-executing checks, package/build/footer consistency and Web200/
anonymous401/assets pass. No second clean full run or active-import/production
acceptance claimed. Private evidence `/tmp/ftd-ux-pauses-20261111.hFwoIA`.
Follow docs/manual/managed-addition-pauses.md and versioning.md; reload old tabs.

## Previous observed-maintenance increment — 2026-11-11

API `3974a9f36ad7...` / `8c1a1e8d943d`, Web `6e39cda4cef2...` /
`01a79bad4f26` add authenticated bounded Unmanaged browsing, current device/IP
maintenance badges and existing frozen removal-review actions in rows/details.
Classification is not original creation/detector identity; malformed policy does
not become unmanaged, and retired history/import origin is not enabled policy.
Count/rows/provenance/flags share one read snapshot; anti-join precedes LIMIT.
V2 actions no longer use legacy queue admission; final consent/all guards remain.
No schema, gate, authority, protocol, timeout, secret/trust/network or agent change.

Full Python 3597/621.08s, final focused 119 and browser/Node 95 pass; the focused
set separately covers two tests added after full collection. Source checks and
configured non-executing preflight pass. Old API/Web exited 0, stopped 3463 IDLE/
no RUNNING. At 09:31:40Z successor 3464 IDLE, integrity ok/nine fingerprints and
all 26 unknowns unchanged. Agent `8d9f196ceea1...` / `4b2aa4744e96` unchanged.
All three overlays/original managed DB/import/v6 remain; v7 still source-only.
No new test mutations/import/consent/recovery. Rollback images:
`ftd-shun-{api,web}:lab-pre-unmanaged-20261111`, normal drain, never stale DB restore.
Private evidence: `/tmp/ftd-unmanaged-20261111.YSyhXE`. Reload old tabs.

Live 32,426 observations /325 pages, 100/26 first/last rows; Unmanaged correctly
zero because every current pair is maintained. New API/detail classification,
Web health200/anonymous Unmanaged401 and templates/assets checked; fresh read
09:30:29Z, running/no error/zero unresolved attention, 26 reviewed history.
Original task remains complete 32,425/32,425. Bounded query samples are not load/
production/FTD-capacity or live authenticated-browser acceptance. 24h multi-device
correlation/adoption and deferred-v7 work remain. Preserve all seven receipts and
unknowns; never reuse epoch-3044 recovery or reset/reimport to create demo data.

## Previous loading/SQLite increment — 2026-11-11

API `4ca90a19296d...` / `395b756709a7`, Web `b62bee8874f1...` /
`e29afa27d782` add native-tab loading and neutral brief GET/typed scheduling
retries, preserving persistent/auth/action/device/unknown warnings. Empty ordered
promotion sweeps validate a read snapshot without competing for SQLite's writer;
real work repeats original transaction/profile/authority checks. No new schema,
timeout, protocol, gate, authority, secret/trust/network or agent change.
Full Python 3582/649.57s, focused 117 and browser/Node 93 pass, as do source checks
and configured non-executing preflight. Old API/Web exited 0; stopped epoch 3455
IDLE/no RUNNING, integrity ok/nine fingerprints and all 26 unknowns unchanged.
Agent `8d9f196ceea1...` / `4b2aa4744e96` stayed running. All three overlays/same
managed DB/v6 selection/original import remain; v7 source-only. Rollback images:
`ftd-shun-{api,web}:lab-pre-quiet-loading-20261111`; drain normally, never restore
stale DB authority. Existing tabs need one reload. Private baseline evidence:
`/tmp/ftd-quiet-loading-20261111.bC8ugi`; six-hour pre-update filtered logs 347 lines.

Original import now reports 32,425/32,425 processed (32,403 verified/22 present),
zero outstanding; it completed before this increment. At 09:01:21Z running/no
error, fresh read 09:01:19Z, zero unresolved attention/26 reviewed history; normal
startup session active, not proof of global idleness. Web health200/anonymous401
and served asset hashes checked. No new test writes or recovery decisions.
This removes an empty-sweep contender, not every SQLite failure; no active-large-
import live contention/throughput improvement is claimed. Preserve all receipts
and unknowns; historical epoch-3044 decision remains consumed.
Final 09:02:56Z check: 3456 IDLE/no RUNNING, integrity ok/nine fingerprints and
26 unknowns unchanged; shipped templates match source. Short startup log sample
has no matching storage/maintenance/stopped error, not proof under active load.

## Previous recovery guidance and lab state — 2026-11-10

API `3713153a0892...` / `56b8447c125b`, Web `b65f21e7776d...` /
`e94577e7a389` add read-only `/api/v1/queue-recovery`, authenticated guidance/
download `/queue-recovery` and Queue attention's **Check and resume import**.
Current implementation is host-assisted, NOT online one-click recovery. The
separate `python -m ftd_shun_manager.lab_recovery` command requires explicit known
single-device lab inventory, exact epoch, real maintenance label/all overlays/
matching API image, private evidence, actual API/Web then agent exits, copy
rehearsal, fresh review and checked backup before the existing offline decision.
Failures after stop remain stopped; no Docker/host privilege is added to Web/API,
no new online release endpoint/unknown replay or implicit recovery initialization.
Follow docs/manual/queue-recovery.md. Agent `8d9f196ceea1...` / `4b2aa4744e96`
remains unchanged; current v6/original managed DB/import/all overlays remain.

Actual epoch 3044 failed on FTD prompt timeout with 13 new unknowns, 26 raw total.
After explicit operator approval and actual API/Web/agent exit 0, existing default
13-claim reconciliation was rehearsed and applied at 18:04:24.967Z, decision
`8dcf8343-c491-43d1-b5a1-01d7ceb493af`. Original schema/eleven data tables/six
prior receipts unchanged; all 26 unknowns retained, old jobs retried zero.
Backup `reconciliation-20261110-epoch3044/before-live-reconciliation.db`.
Actual new epoch 3045 settled 28 VERIFIED, 3046 read-only settled. Do not reuse
that receipt for another epoch. Timeout/SQLite contention causes are NOT cured.

Full Python 3578/659.43s, final focused 114 and browser/Node 91 pass; source
checks/configured non-executing candidate preflight pass. Final focused tests
include image-pin/stop-failure/timeout hardening added after full-run collection;
no second full-source run is claimed. New bundled control and report pass on
the archived actual 13-unknown copy; stale live epoch-3044 command refused before
stopping/restarting anything. No induced new device failure or live use of the
new whole helper is claimed. Prior real recovery used the existing offline tool.

Guidance rollout drained old API/Web exit 0, stopped epoch 3053 IDLE/no RUNNING;
agent stayed running. All nine post-recovery fingerprints and 26 unknown rows
unchanged before/after replacement, integrity ok. At 18:23:11Z fresh read, no
error/zero unresolved attention; reviewed history 26. Normal epoch 3054 LEASED,
not globally idle. Web 200/anonymous recovery+download 401, new private report
200/read-only and template/CSS hashes checked. Rollback pair:
`ftd-shun-{api,web}:lab-pre-recovery-assistance-20261110`; normal drain, never a
stale DB restore. Reload existing tabs for the new Queue link. Do not reset/
reimport/renew old consent or force-clear later uncertainty.

## Previous Web increment — stable IP action editors, 2026-11-10

Web `f8c36b7aeaeb...` / `3457285a8c0d` fixes bottom-of-page Managed-IP actions
closing during live refresh. Three review disclosures have stable IDs; explicitly
marked non-authoritative editor regions keep identical DOM (ignoring only local
details open state), preserving native selectors, inputs and summary/button focus.
Changed options/hidden fields/capabilities still refresh; removed actions stay
removed. Frozen confirmations and all server-side controls are unchanged.
Legacy review preparation gets the same protection. Status/Queue/observations
continue updating; no new Python, DB, policy, device or execution change.

Browser/Node 90 and affected Python UI 119 pass; Ruff/compileall/diff pass.
A broader Python run was interrupted after 302 passes, not a completed full run;
this increment only changes JS/templates. Only Web was rebuilt/restarted; API
`968a8fa02ff2...` / `7ba324a61af1`, agent `8d9f196ceea1...` / `4b2aa4744e96`
and all three overlays/current DB/import/v6 gates remain unchanged. Web health
200/anonymous managed page 401 and actual served JS/three file hashes checked.
Rollback Web image: `ftd-shun-web:lab-pre-stable-ip-editors-20261110`. Existing
tabs need one reload. Do not reset/reimport or reuse any old recovery key.

## Previous laboratory UI — bounded Shuns pages, 2026-11-10

API `968a8fa02ff2...` / `7ba324a61af1` and Web `b21d4d1d6e79...` /
`4246878c51cd` now display Shuns as server-side pages of 100 observations.
SQL LIMIT precedes hydration; provenance is selected-page only. Count/rows/origins
share one read snapshot; protected/newest order, global IP search and live page/
query retention remain. Continuous API explicitly permits the new read-only
`/api/v1/shuns-page` endpoint; browser never falls back to the full-list endpoint.
No schema, policy, protocol, gate, secret/trust/network or agent change.

Old API/Web exited 0; stopped epoch 2947 IDLE, zero RUNNING, integrity ok, all
nine authority/protection/inventory/recovery fingerprints and thirteen original
unknowns unchanged. All three overlays/same managed-v2 DB/original import remain;
agent `8d9f196ceea1...` / `4b2aa4744e96` stayed running. Compatible rollback tags:
`ftd-shun-{api,web}:lab-pre-shun-pages-20261110`; drain normally, never restore
stale data. API startup scheduling BUSY recovered automatically; new original-
task jobs are VERIFIED under normal epoch 2948, not globally idle. V6 remains
selected, v7 source-only. Do not reset/reimport/reuse old recovery keys.

Browser/Node 89 and final affected Python 153 pass. Full regression had 3566
pass/one initial missing-allowlist failure, fixed and explicitly rerun; no second
clean full run is claimed. Ruff/compileall/diff, built-image configured check and
actual read-only pages pass. Deployed 25,484-observation data returns 100/100/84
rows, ~28 KB per full page, not the whole list. First live response was 1.206s,
subsequent pages ~0.05–0.06s; not a production/load guarantee. Web 200/anonymous
401 and source-matching assets checked. Existing tabs need one reload. Follow
docs/manual/operations.md; preserve all original import/unknown/recovery evidence.

## Earlier laboratory runtime — SSH idle fix, 2026-11-10

Agent `8d9f196ceea1...` / container `4b2aa4744e96` now gives visit SSH transport
the unchanged hard visit budget (120s v1–v5/240s v6/v7), instead of prematurely
closing during 15s of local API persistence/root work. Standalone idle remains
15s; all CLI/opening/IPC/step/session/quota bounds and gates unchanged, no
keepalive/reconnect/resend. Actual pinned in-memory SSH reproduces old close
after 16s silence and new resumed data. Rust 97+7+4, locked release/Clippy/fmt and
configured non-executing image preflight pass; Python full 3563/shared 343 and
final wire/session 96 pass. Deferred retry replacement remains source-only; v7
is not enabled. Agent rollback: `ftd-shun-agent:lab-pre-ssh-idle-20261110` retains
compatible old image but loses this fix. Same API `20be29303cc7...` /
`6e9af86250a3` and Web `b86fac92f284...` / `f42288374e68` restarted unchanged.

After the prior epoch-2925 reconciliation, old agent failed again at epoch 2926
after 16 VERIFIED/one new UNVERIFIED, total unknowns 13. All were retained.
Actual API/Web/old-agent exits 0 preceded this rollout. Preliminary copy recovery
correctly refused 15 unstarted jobs; its full pre-maintenance copy is retained.
Existing `cancel_obsolete_policy()` cancelled exactly those 15 stale never-claimed
execution jobs, retaining standing roots, all 13 unknowns and ATTENTION unchanged.
Fresh post-maintenance rehearsal passed; new decision
`b106cc46-8d9f-4704-8644-3bdf671e2262` at 13:35:16.073Z covers only epoch 2926.
Backup: `reconciliation-20261110-epoch2926-ready/before-live-reconciliation.db`.
Schema, eleven post-maintenance tables and five old receipts unchanged; integrity/
FKs/profile valid. Neither consumed key releases a later epoch. No reset/reimport,
new consent or secret/trust/network change. All three overlays/original DB/v6
selection retained. Actual epoch 2927/owner `fa37922c-5776-4998-bad4-95ccfe17fbfe`
released at 13:39:53.445Z: 28 VERIFIED (16/12), one exact pre-write DEFER, real
settled shared session 216.921s. It crossed the old post-group failure boundary;
read-only epoch 2928 also settled. At 13:40:53Z original task 25,206 VERIFIED/
32,425 plus ten reviewed/present, 7,209 outstanding, ready/no error/zero unresolved
attention. At 13:40:46Z integrity ok, eight original authority/protection/inventory
hashes and all thirteen unknown rows unchanged; six receipts expected, zero pending
schema objects. Normal epoch 2929 LEASED, not global idleness. Web health 200/
anonymous 401 checked. Scheduling BUSY recovered in this sample; SQLite contention
and full-list speed are not fixed/proven. Source-only deferred-v7 ordered pending/
recovery and fresh-store activation remain next. See docs/manual/ssh-session-idle.md.

## Earlier source-only increment and lab reconciliation — 2026-11-10

Fresh deferred-v7 retry replacement now permits exactly proved pre-write cancelled
children, retaining original outcomes/delegations, new causal complete absence
and fresh IDs, full original current root/policy/protection/lease/freshness checks
and existing backoff/hourly limits. Missing/duplicate/foreign claim/DEFER, ACK,
pending membership or unknown result refuses. Historical replay ignores later
siblings as authority; retention preserves actual claim visits even if admission
was in another visit. No schema/default/configuration/deployment or live FTD test
write. Configured API/agent remain v6. Focused 62 pass (26 new), shared set 343
pass; clean full Python regression 3563 pass in 631.10s. Ruff/compileall/diff pass. No new Rust/browser
run. Next ordered pending capture/promotion,
compatible deferred recovery and deliberate fresh-store activation/acceptance.

Earlier read-only 13:08:18Z lab integrity ok, all nine post-recovery authority/protection/
inventory/recovery fingerprints unchanged. **New ATTENTION epoch 2925** follows
SSH shell-send failure at target read. New job
`68dbe319-361b-509c-b557-6698ff9961c6` / 151.230.131.112 is UNVERIFIED; twelve
unknown rows total, one unresolved. Original task 25,162 VERIFIED/32,425 plus ten
reviewed/present and one new unknown; 7,252 outstanding. Do not replay/relabel
that job, reset/reimport or reuse epoch-2921 receipt. Retain failure evidence.

The separate existing extended-v6 reconciliation contract was then successfully
rehearsed on a private copy: all 17 claims (16 VERIFIED/one UNVERIFIED), eleven
original tables/four prior receipts unchanged, zero old jobs retried. After actual
API/Web exit 0, then agent exit 0 and a new stopped whole-DB review, fresh decision
`921ebe04-5283-42be-9d1a-9eab92915739` at 13:20:14.995Z released only epoch 2925.
Backup: `reconciliation-20261110-epoch2925/before-live-reconciliation.db` in the
state volume; rehearsal has separate consumed key/files. Checked live comparison:
schema and eleven original tables unchanged, four old receipts unchanged,
integrity/FKs/profile valid, all twelve original unknowns retained. Same exact
API/agent/Web images and containers below restarted, agent first. No new source
deployment or v7 activation. Post-receipt continuation acceptance is being observed;
do not call mere startup/ACK a verified productive cycle. Neither old receipt can
release a later epoch. Follow docs/manual/extended-session-recovery.md.

## Earlier laboratory runtime — exact pre-write recovery, 2026-11-10

API `20be29303cc7...` / container `6e9af86250a3` now supports the distinct optional
`managed_bulk_prewrite_recovery` profile. After actual API/Web/agent exit 0,
fresh whole-DB review and exclusive checked backup, decision
`5d4551f5-609e-45f8-9587-b06d352e9e66` at 11:58:02.571Z released only held epoch
2921: 32 VERIFIED claims and one exact expired/cancelled pre-write DEFER. All
eleven original data tables and all three prior recovery receipts were unchanged
immediately after apply. The original cancelled job/request/attempt stay cancelled/
expired, never replayed or relabelled. Keep the original import and evidence.

Backup: `prewrite-recovery-20261110-epoch2921/before-prewrite-recovery.db` in the
private state volume. Older API image `ftd-shun-api:lab-pre-prewrite-20261110` is
an archive, **not compatible with this DB**. Compatible image tag:
`ftd-shun-api:lab-prewrite-recovery-20261110`. Same agent `e8cdc9925a8d...` /
`ea9085b90bf5` and Web `b86fac92f284...` / `f42288374e68` restarted unchanged.
Keep all three lab overlays, original managed-v2 DB and private v6 selection;
v7 remains unavailable/default disabled. No trust/secret/network/consent change.

Actual complete read at 11:59:13Z followed the receipt. Epoch 2922 actually
released at 12:02:27.965Z with 24 new VERIFIED ADDs in a settled shared v6 session
(203.869s); this is bounded continuation, not a speedup/load claim. Original
deferred address received a fresh VERIFIED job, while its old CANCELLED outcome
remains. At 12:03:32Z original task 25,116 VERIFIED/32,425 plus ten reviewed/
present unknowns, 7,299 outstanding, zero unresolved queue attention. Normal
epoch 2923 is active/LEASED, not global idleness. At 12:03:03Z integrity ok,
eight original authority/protection/inventory fingerprints and all eleven unknown
rows unchanged; fourth recovery receipt is the expected new one. Local scheduling
BUSY recovered once; maintenance expiry also reported database contention. Do not
claim SQLite contention fixed or status last_error clear. Web health 200/anonymous
401 checked. Full Python 3537 pass in 614.88s; focused recovery/history 116 pass,
Ruff/compileall/diff and non-executing image preflight pass. No new Rust/browser
run. Follow docs/manual/prewrite-epoch-recovery.md; this key cannot release another
epoch. Next finish deferred-v7 ordered pending/recovery/child replacement and
fresh-store configuration before bounded activation; do not widen selectors.

## Earlier lab hold and source-only lifecycle increment — 2026-11-10

Read-only 10:02:21Z lab integrity is ok, all nine original fingerprints and eleven
unknown rows unchanged, no pending-schema objects. Original import is at 25,092
VERIFIED/32,425 plus ten reviewed/present unknowns, 7,323 outstanding, but device 1
is ATTENTION epoch 2921. Audit has 33 claims: 32 VERIFIED and one exact same-owner/
epoch v6 SHUN_OPERATION_DEFERRED with write_sent=false, later CANCELLED after its
delegation expired. Final shell read/settlement failed; no new unknowns. Existing
extended recovery refuses the claimed CANCELLED/deferred member. Do not clear the
hold, replay a job, reset/reimport, reuse old receipts or pretend this is an
all-verified epoch. Implement/test compatible exact-defer recovery next. Runtime
and data were not mutated by this development slice.

Source-only deferred ordinary restoration now accepts a later causal absence
after OBSERVED_PRESENT under current exact standing scope, preserving 300s/three-
per-hour bounds and every original root/protection/lease/uncertainty check.
Retained later VERIFIED/NOOP/OBSERVED_PRESENT supersedes only strictly earlier
known absence in that same scope for scheduling; no outcome or command changes.
Ready device/fleet cleanup explicitly blocks AWAITING_CONFIRMATION; after actual
confirmation fresh whole-scope consent atomically retires policy and enqueues
REMOVE. Ordered inspection gives readable refresh/review guidance and no token
for pending confirmation. No schema, public selector, default/configuration,
authority, deployment/restart or FTD test write changed. Current runtime stays v6.

23 new synthetic lifecycle checks pass in 11.94s; focused shared set 342 pass in
85.16s, browser/Node 88 pass in 147.93s; Ruff/compileall/diff pass. Clean full
Python regression 3515 pass in 613.08s. No Rust change/run or live v7 acceptance
is claimed. Exact original API/agent/Web IDs/images were checked running;
device hold is still retained, not recovered by successful tests.
Next ordered pending capture/promotion, compatible deferred recovery, claimed/
deferred child replacement and configured fresh-store activation/acceptance;
ready cleanup and later disappearance restoration are no longer missing source
contracts. Follow docs/manual/deferred-confirmation.md and the new lab hold above.

## Earlier source-only checkpoint — continuous deferred scheduling, 2026-11-09

Default-disabled `DeferredContinuousDispatcher` now schedules causal confirmation
after actual pending handoff and fresh reads after confirmed-absence backoff.
Rotating bounded 64-candidate advisory scans use shared backoff/hourly arithmetic;
timers grant no write permission. Read-only confirmation continues during mutation
pause; pool/manual/removal priority and original scheduler backoffs remain. Only
actual complete-read publication satisfies browser demand/resets freshness, never
END_PENDING. Existing Queue UI distinguishes awaiting confirmation, known
observation/absence and neutral retry waits; actual unknown/device attention stays.
No DDL, current configured API/client/agent selector or live runtime change. Keep
the original v6 import and all authority/protection/unknown/recovery evidence.

Focused shared scheduler/worker/queue/retry/parallel set 190 pass in 66.15s;
browser/Node 88 pass in 114.97s. Ruff/compileall/diff pass; clean full Python
regression 3492 pass in 559.54s. Final new scheduler set 10 pass in 10.69s,
covering automatic confirmation/retry, paused
restart, actual-read demand causality, strict ms settlement margin, bounded scan
rotation and unknown holds. No Rust change/run or live v7 acceptance is claimed.
Next ordered managed/fleet cleanup, deferred recovery, later disappearance
restoration, claimed/deferred retry-child replacement and deliberate fresh-store
configuration before bounded lab activation. Do not widen public selectors or
convert/reset/reimport current data to demonstrate this source-only composition.
Read-only lab at 19:18:44Z: integrity ok/nine original fingerprints and eleven
unknown rows unchanged, normal epoch 2687 LEASED. At 19:22:18Z original import
17,583 VERIFIED/32,425 plus ten reviewed/present unknowns, 14,832 outstanding;
ready/no error/zero unresolved attention/zero pending-schema objects. Earlier
numeric scheduling BUSY recovered and maintenance expiry contention was observed;
do not claim contention eliminated. Exact v6 API/agent/Web containers unchanged.
See docs/manual/deferred-confirmation.md.

## Earlier source-only checkpoint — explicit deferred worker, 2026-11-09

`DeferredParallelSynchronizer` now composes the fresh execution profile with an
explicit strict tracked-v7 client, default disabled. Separate queue/session
subclasses support v7; ordinary grouped queue/session selectors remain v5/v6.
Every complete read atomically confirms bounded prior groups under its current
lease before publication, then selects guarded fresh retries/ordinary discovery.
Read identity is shared, not reconstructed between confirmation and admission.
Intermediate groups retain strict verification; only the last acknowledged group
uses real END_PENDING and atomic handoff/release without another read or false
freshness/verified progress. Original coordinator completion never releases a
successor lease. Priority refresh/REMOVE/protection flush at command boundaries;
stop/pause/cancel and caller drain preserve actual pending settlement. Unknowns,
lost/mismatched terminal scope and local handoff failure still retain fences.
Internal retry counts/next eligible UTC metadata are available, not public UI.

Source-only, not configured startup or a continuous retry daemon. Configuration,
high-level Unix client/agent and current continuous service still refuse v7; no
live DDL/deployment, `.env`/inventory/secret/trust/network change, new authority,
reset/reimport or test FTD command. Current v6 import remains untouched. Do not
enable v7 by widening selectors: continuous confirmation/wait scheduling, public
UI/configuration, ordered managed/fleet cleanup, compatible deferred recovery,
later confirmed-presence disappearance restoration and claimed/deferred retry-
child replacement remain unfinished before bounded fresh-store lab acceptance.

31 new synthetic worker checks pass in 13.37s; final focused shared-worker/queue/
pending/parallel/continuous/timing set **245 pass in 62.62s**. Ruff/compileall/diff
pass; clean full Python regression **3482 pass in 575.63s**. A
two-device test now waits for actual DB handoff, not merely earlier remote
cleanup. Synthetic 64-attempt visits are not live throughput/capacity acceptance.
Read-only 18:53:05Z lab: integrity ok/all nine original fingerprints and eleven
unknown rows unchanged, normal epoch 2679 active/LEASED. At 18:55:20Z original task
17,324 VERIFIED/32,425 plus ten reviewed/present unknowns, 15,091 outstanding,
ready/no error/zero unresolved attention/zero pending-schema objects. Exact
API/agent/Web images/containers remain unchanged and running with all overlays.
No Rust/browser run or live v7 acceptance is claimed for this Python-only slice.
See docs/manual/deferred-confirmation.md.

## Earlier source-only checkpoint — confirmed-absence fresh admission, 2026-11-09

`PendingRetries` now creates new bounded jobs after exact settled
CONFIRMED_ABSENT predecessors, under still-current original root/intent and all
protection/cancellation/lease/uncertainty/serialization checks. Old jobs/RPCs are
never replayed or relabelled; unknowns still hold. Immutable provenance binds
original absence, new IDs, complete read/visit and policy audit. Backoff is
5/10/20/40/60s capped, with 12 retry admissions/device/IP/rolling hour and typed
next-eligible UTC waits. Same-read reuse requires identical full evidence and
existing freshness; cancelled-child replacement is limited to never-claimed
work. Claimed/deferred or unknown children never gain automatic replacement.
Queue/audit retention preserves linked jobs/requests/audits/visit claims and
refuses corrupt bindings before deletion. Original short-lived requests are not
renewed; fresh execution requests remain under original standing consent.

Internal/default-disabled only, included in the explicit fresh-empty execution
profile. No converter, live DDL/deployment, public route, init CLI or configured
retry loop. Current coordinator/client/configuration/grouped queue/agent still
refuse this worker profile/v7. Next matched worker/priority/removal/UI and later
confirmed-presence disappearance restoration, then bounded separate-fresh-DB lab
acceptance. Keep the current v6 original import and all authority/unknown/recovery
evidence; do not reset/reimport or widen selectors as an activation shortcut.
Final focused profile/retry/store/history set **144 pass in 19.20s**, including
36 new retry cases; Ruff/compileall/diff pass. Current-source query-only validation
of a separate consistent lab copy passes exact profile and all four full roots /
32,430 members, with zero local changes and zero pending-schema objects. This is
compatibility evidence, not activation or live v7 acceptance. Final 18:25:40Z
read-only comparison: integrity ok/all nine fingerprints and eleven original
unknown rows unchanged; normal epoch 2671 active/LEASED. At 18:25:46Z original task
17,050 VERIFIED/32,425 plus ten reviewed/present unknowns, 15,365 outstanding,
ready/no error/zero attention/zero pending-schema objects. Same images/containers
remain running. Clean final full Python regression **3451 pass in 574.10s**;
Ruff/compileall/diff pass. No Rust/browser run or live v7 acceptance is claimed.
See docs/manual/deferred-confirmation.md.

## Earlier source-only checkpoint — fresh deferred queue handoff, 2026-11-09

`PendingExecution` adds an explicit fresh-empty execution profile and internal
default-disabled transition hooks. Original settled-v7 scope/root/delegation/
claim/ACK evidence, whole-group AWAITING_CONFIRMATION states, real-identity audits
and original live lease release commit atomically. A new same-device visit's
causal complete read settles OBSERVED_PRESENT/CONFIRMED_ABSENT, never original
creation/occurrence provenance or old-command replay. Classification/results/
original-request closure and captured import cancellation settlement are atomic.
Cancellation retains confirmed-present entries and retires exact confirmed-absent
ones without attention; enabled protection retirement is never undone. Awaiting
confirmation/known-absence retry work stay outstanding, and retention preserves
all linked evidence. Ordinary discovery refuses deferred outcomes until the
current-policy/backoff new-attempt contract exists.

No live DDL/deployment/gate change. `initialize_empty()` refuses even VERIFIED
history: use a separate fresh database, never convert/delete/reset the current
task/DB. Existing ordered-removal/recovery combinations are unsupported in this
new execution profile (standalone ledger combinations remain unchanged). The
current coordinator explicitly refuses this profile before agent calls; current
configuration/client/grouped queue/agent still select v5/v6. No operator init
CLI/public route exists. Next implement fresh retry and matched worker/priority/
UI/ordered-removal integration before bounded live acceptance. Do not widen guards
or treat generic pending receipts as a release permission for other old holds.

36 new tests pass; focused state/ledger/protection/cancellation/progress/lease/
group/uncertainty set 249 pass in 25.17s. Clean full regression **3415 pass in
544.57s**, including the corrected older-schema simulation from the earlier
ledger checkpoint. Ruff/compileall/diff pass. Final read-only 17:46:29Z lab
comparison: integrity ok,
all nine original fingerprints and eleven historical unknown rows unchanged;
normal epoch 2660 active/LEASED. Exact API/agent/Web IDs/images remain unchanged
and running. At 17:42:29Z original task 16,643 VERIFIED/32,425 plus ten reviewed/
present unknowns, 15,772 outstanding, ready/no error/zero unresolved attention,
zero pending-schema objects. Existing v6 runtime and original import continue.
No test device commands, new authority or recovery decision were submitted.
See docs/manual/deferred-confirmation.md.

## Earlier source-only checkpoint — durable pending evidence, 2026-11-09

`PendingConfirmations` implements an explicit immutable optional profile for
original settled-v7 sessions, ordered original attempt/job/claim/ACK scope and
one later complete observation. Full-root/delegation/current live-lease checks
bound atomic recording. First classification requires same device, strict
post-settlement start, complete fresh UTC evidence and identical shared read
identity/content. Labels AWAITING_CONFIRMATION/OBSERVED_PRESENT/CONFIRMED_ABSENT
are evidence only: no original creation proof or old-command replay permission.
Recording/classification leave original jobs, attempts, managed consent,
protection, cancellation waits, occurrences, task progress and leases unchanged.
RUNNING still blocks release; current configuration/client/queue/agent refuse v7.
Do not widen those guards or apply the new profile to the live DB as a shortcut.
No current runtime consumes the ledger. It has no public route or init CLI;
explicit initialization requires paused mutations/quiescence and old writers
refuse its unsupported schema. Existing recovery profiles remain compatible in
the new validator. See docs/manual/deferred-confirmation.md.

Next integrate distinct durable queue/attempt states, settled release,
current-policy/backoff fresh attempts and UI/priority/protection/cancellation
before bounded live acceptance. No deployment, `.env`, live DDL, reset/reimport,
new consent/recovery decision or test device command in this source-only slice.
Final ledger checks 55 pass; final focused persistence/transport/protection/
cancellation/lease set 270 pass in 70.15s. Full regression: 3378 pass plus one
obsolete old-schema simulation failure (it dropped the last option rather than
explicitly selecting the pre-extended profile). Corrected that test, not a guard;
the corrected test and all 55 new cases pass together (56 in 7.73s). No second
clean full run is claimed. Ruff/compileall/diff pass. Read-only 16:14:19Z comparison: integrity ok,
all nine original fingerprints and all eleven unknown rows unchanged. Status
16:14:36Z: original task 15,793 VERIFIED/32,425 plus ten reviewed/present unknowns,
zero unresolved attention, ready/no error, and zero new pending-schema objects.
Normal v6 epoch 2633 was active/LEASED; not global idleness.

## Earlier source-only checkpoint — transport foundation, 2026-11-09

Tracked-v7 END_PENDING transport is implemented and synthetic-tested, **not
deployed or selectable in current configuration**. Status 06 plus exact ordered
ACK scope and actual terminal cleanup returns a separate settled-pending value,
never verified creation/presence/retry authority. No extra Cisco read at this
terminal step; no fallback/reconnect/resend after missing/malformed evidence.
Versions 1–6 retain their original contracts. V7 retains v6 time/attempt/command/
sequence bounds and pending<=16; mutation-session lookup stays unsafe. Current
API configuration/high-level client/grouped queue and agent configuration still
refuse v7; configured-agent admission rejects it before inventory/SSH. Do not
"enable" it by widening those guards: first implement the explicit durable
pending profile, exact original attempt/ACK/session binding, causal complete
read classification, cancellation/protection/retry rules and UI. No current
RUNNING/UNVERIFIED job or lease may be released from the new transport value.

Shared vectors tests/fixtures/pending-end-v7.json; focused Python 283 pass,
Rust 95 unit +7 config +4 shutdown pass; locked release/all-target Clippy/fmt and
Ruff/compileall/diff pass. Clean final Python full suite: 3324 pass in 527.36s. One obsolete
unknown-version=7 test was corrected to 8; the earlier interrupted run had that
single stale expectation. No DDL, deployment, `.env`, credentials/trust/network,
authority/recovery decision, import reset or test device write. The existing
v6 original import keeps running on the runtime below. See
docs/manual/deferred-confirmation.md; do not claim cross-session confirmation,
automatic retry, throughput gain or live v7 acceptance from transport tests.
Actual release-binary isolated preflight accepts v6 and refuses v7 even with
all existing grouped/ADD gates enabled, without socket or SSH; synthetic config
only. No candidate image was deployed or live setting changed.
Final lab read 15:42:56Z: integrity ok/all nine original authority/protection/
inventory/recovery fingerprints and all eleven unknown rows unchanged. At
15:44:12Z original import 15,502 VERIFIED/32,425 plus ten reviewed/present
unknowns, zero unresolved attention, no error and execution recovery running.
A normal coordinator scheduling BUSY retried/recovered at 15:43:33–38Z; no
v7 command or recovery decision was submitted. Actual runtime remains below.

## Current laboratory runtime — updated 2026-11-09

API `52e05efca40d...` / container `7d82c196f5cc` now adds bounded local-only
BUSY retry for grouped ACK/ADD-result persistence. Only failed pre-write BEGIN
or a successful explicit rollback of the original still-open transaction permits
another DB-only callback; no RPC/claim/unknown commit is retried. Three attempts,
2s lock waits, 50/150ms backoff, 7s retry-start window checked after wakeup too.
All original fresh executor/profile/job/attempt bindings remain; failed rollback,
non-BUSY, lost ownership and exhausted bounds retain fences/partial results.
No schema/profile/protocol/authority/gate/deadline or Web/agent change. Compatible
rollback: `ftd-shun-api:lab-pre-result-retry-20261109` (the d3005b86a025 image,
which already understands the extended recovery marker). Keep all three overlays.

Critical final storage/group/lease/recovery checks: 161 pass; legacy/global paths:
127 pass; Ruff/compileall/diff and configured non-executing image preflight pass.
Clean final full Python regression: 3285 pass in 527.10s. Old API actually exited 0; stopped epoch 2613
IDLE, zero RUNNING, integrity ok, all nine authority/protection/inventory/recovery
fingerprints and all eleven historical unknown rows unchanged. Unchanged agent
`ea9085b90bf5` and Web `f42288374e68` did not restart. At 15:14:52Z original task
15,231 VERIFIED plus ten reviewed/present unknowns, zero unresolved attention;
startup epoch 2614 then actually released with 15 VERIFIED at 15:16:32.777Z.
Actual epochs 2614/2615 settled with 15/33 VERIFIED (48 total). At 15:20:34Z
original task 15,279 VERIFIED plus ten reviewed/present unknowns; normal epoch
2616 active/LEASED, fresh read, no new unknown/attention. Final 15:20:56Z integrity
ok, all nine original authority/protection/inventory/recovery hashes and all
eleven unknown rows unchanged. No speedup/full-list acceptance is claimed.
Web 200/401 checked. No live result-storage retry/induced lock is claimed.
Do not induce a live DB lock, reset/reimport
or replay old unknowns to test this. Follow docs/manual/result-storage-retry.md.

### Earlier checkpoint — extended recovery deployment

API `d3005b86a025...` / container `c8bb2950bdce` now supports the explicit
extended offline tracked-v6 recovery profile (17–64 system ADD claims). Agent
`e8cdc9925a8d...` / `ea9085b90bf5`, Web `f42288374e68`, all three overlays,
private v6 selection and the original 32,425-pair import are unchanged. After
actual API/Web/agent exit 0, fresh whole-DB review and checked exclusive backup,
decision `ed150402-84bc-407b-a1b2-23982d625ca0` at 14:30:43.356Z reconciled only
ATTENTION epoch 2600 (26 claims: 16 VERIFIED/10 UNVERIFIED after local SQLite BUSY).
All original job/attempt/request outcomes and old receipts remain byte-for-byte;
unknown total 11 remains, now reviewed history rather than unresolved attention.
The new optional immutable compact marker binds all claims within the unchanged
16-KiB receipt bound. **Older API writers are incompatible**; retained image
`ftd-shun-api:lab-pre-extended-recovery-20261109` is forensic, not a safe rollback
against this DB. Never remove markers/guards or restore stale authority to undo it.

Private state-volume archives: `private-backups/extended-v6-20261109/`
`source-online.db` and `before-live-reconciliation.db`, both checked. Earlier
November 4 `/tmp` evidence directories no longer exist after the host restart;
do not represent historical paths as current files. Actual-copy rehearsals passed;
Final-source full Python 3263 pass (500.21s), plus 77 focused recovery checks. Configured non-executing checks passed before/after activation,
Ruff/compileall/diff pass. Complete fresh read 14:31:33Z is after the receipt;
normal epoch 2601 admitted original-policy work, with no new hint/import/consent.
Epochs 2601/2602 actually settled with 33/32 VERIFIED ADDs (65 in 405.906s,
9.61/minute including their gap, bounded/unpaired and not a speedup claim).
At 14:38:27Z original task 14,886 VERIFIED plus ten observed/reviewed unknowns,
zero unresolved attention, original eight authority/protection/inventory hashes
and all unknown rows unchanged, integrity ok; normal epoch 2603 active/LEASED.
One coordinator-local numeric BUSY retry recovered automatically in this sample;
no unknown write was retried. It does not prove ACK/result-storage resilience.
Web health 200/anonymous 401. This does not fix SQLite contention or implement
durable cross-session first confirmation. Default recovery stays <=16; explicit
extended mode still refuses deferred/nonterminal/manual/REMOVE/FAILED/missing/
foreign scope. Later unknowns still hold; this receipt never releases later epochs.
Follow docs/manual/extended-session-recovery.md; keep the original import and
every existing authority/protection/unknown record. Do not reset or reimport.

### Historical runtime checkpoint — 2026-11-04

Latest matched API `c8e66dbd66c6...` / container `7d02442055d0`, agent
`e8cdc9925a8d...` / `ea9085b90bf5` explicitly select tracked grouped v6 via
private `FTD_SHUN_AGENT_BATCH_SESSION_VERSION=6`. All three lab overlays and the
same managed-v2 DB/original 32,425-pair import remain. V6 bounds are 240s/64
mutation attempts/256 commands/sequence <=130, pending groups <=16; only fully
verified/persisted/published fresh group reads permit new bounded queue segments.
Every claim retains original full-root/current policy/protection/lease/time/
uncertainty checks. Defaults remain v5/grouped false. Agent grace is 300s; drain
API first explicitly. Old API/agent exited 0, stopped epoch 2591 IDLE/no RUNNING/
new unknown; integrity ok/nine original fingerprints unchanged. Rollback pair
`ftd-shun-{api,agent}:lab-pre-multi-group-20261104` requires clean drain and explicit
v5 selection, never a stale DB restore. Web `f42288374e68` unchanged.
Full Python 3239, focused 244, Rust 91+7+4 pass; build/Clippy/fmt/compileall/Ruff/
diff/Compose and non-executing preflights pass. Actual released epochs 2593–2594
each VERIFIED 33 (groups 16/16/1), exact one pre-write DEFER and real settlement:
66 in 402.819s including gap, 9.83/minute. Short startup epoch 2592 verified four;
all first three visits 70/446.268s, 9.41/minute. Earlier unpaired four-visit sample
was 8.46/minute; gains are modest, not full-list/load/production acceptance.
At 14:07:10Z task 14,637/32,425, normal epoch 2595 active/LEASED, ready, integrity
ok/nine hashes unchanged, zero unresolved attention, one old reviewed unknown
retained; Web 200/401 checked. Do not reset/reimport/renew consent/clear evidence.
Known limitation: current offline recovery tools refuse epochs above 16 claims;
do not widen/bypass/reuse old receipts. Compatible larger-epoch recovery and
durable cross-session first confirmation remain unfinished. Session timing still
shows ~84s local work per ~201s visit (claims ~47s, result persistence ~13s);
diagnostics are not execution proof. Follow docs/manual/multi-group-sessions.md.

Latest API `f8ab909fdb10...` / container `2f00c613a2c7` aligns bulk admission,
attempt capture and legacy restoration to the existing 200,000-entry decoder
bound, replacing their stale 65,536-IP check. No wire/agent/schema/gate/secret/
network or authority change; old API exited 0, stopped IDLE epoch 2493 with no
RUNNING jobs, integrity ok and all nine original fingerprints unchanged. Web
`f42288374e68` / agent `e2d0128319c2` unchanged. Full Python 3213 and focused
255 checks pass; non-executing preflight passed. Rollback API reference:
`ftd-shun-api:lab-pre-policy-snapshot-cap-20261104`. Older API code can still
refuse valid snapshots above its old bound; do not clear device/database state
to fit rollback. At 11:45:54Z original task 13,412/32,425 VERIFIED, normal epoch
2495 active/LEASED, ready, integrity ok/nine fingerprints unchanged, no new unknown
or ATTENTION and zero unresolved queue attention. Deployed caps all 200,000,
fresh read and Web 200/anonymous 401 checked. Large policy evidence is validated
synthetically, not a live 200,000-IP FTD or throughput acceptance. Keep original
import, protection/receipts and all three overlays. See manual/large-snapshots.md
under docs; next work remains durable first confirmation/bounded batch execution.

Latest API/Web `7a005907d019...` / `b86fac92f284...` now separate validated
reviewed queue history from real unresolved attention. Raw UNVERIFIED=1 and its
original outcome remain; unresolved attention is zero, reviewed history one.
No new reconciliation, DDL, authority, replay or device command was submitted
by this presentation update. Old API/Web exited 0; stopped IDLE epoch 2472,
integrity ok, all nine original fingerprints unchanged. Agent stays
`e2d0128319c2` / `d972adf099df...`. Current containers API `15830248969b`, Web
`f42288374e68`; rollback tags `ftd-shun-{api,web}:lab-pre-reviewed-history-20261104`.
Full Python 3194 and browser 82 checks pass; BFF zero-attention/retained-history,
source-matching assets and Web 200/anonymous 401 checked. At 11:17:15Z original
import 13,168/32,425 VERIFIED, normal epoch 2474 active/LEASED, no new unknown/
ATTENTION, integrity ok and all nine fingerprints unchanged. Old open pages need
one reload. Later unknowns still warn; no old receipt suppresses them. Follow
docs/manual/operation-queue.md and retain all three lab overlays/current DB.

Latest API/Web `639135b3f440...` / `7e10ec88e7b5...` add evidence-scoped automatic
retry of local scheduling SQLITE_BUSY (5–60s capped backoff) and visible recovery/
stopped guidance. The old coordinator stopped at IDLE epoch 2423 after SQLite
contention, leaving the original import at 12,582/32,425 VERIFIED with no new
unknowns. API/Web actually exited 0 before replacement; stopped DB integrity and
all nine original authority/protection/inventory/recovery fingerprints unchanged.
Agent remains `e2d0128319c2` / `d972adf099df...`; gates/secrets/networks unchanged.
At 10:09:55Z new runtime reports running and a fresh read, original rolling queue
refilled to 16, but new write acceptance is still being observed. Keep the original
task and reviewed historical unknown; do not reset/reimport or reuse old receipts.
Rollback tags `ftd-shun-{api,web}:lab-pre-storage-retry-20261104` are compatible with
the current optional reconciliation profile. Full Python 3190, final focused
classification 10 and browser 78 checks pass. Follow docs/manual/execution-recovery.md:
only coordinator-local numeric BUSY retries; unknown RPCs/results and non-BUSY
storage/profile failures retain existing holds and operator review.
Bounded post-update acceptance now confirms read-only epoch 2424 and write epoch
2425 with 14 VERIFIED ADDs and actual settlement. At 10:12:02Z original task
12,596/32,425, integrity ok, all nine fingerprints unchanged, no new unknown or
ATTENTION; normal epoch 2426 active/LEASED, not global idleness. BFF recovery
metadata and shipped asset checked; retry tests are synthetic, not an induced
live storage lock or arbitrary unknown recovery.

Latest runtime: profile-aware API `517de8921634...`, Web `45392bd7edec...` and
shared-final v5 agent `d972adf099df...` are now deployed with all three lab
overlays. At 18:20:30.926Z, after actual API/Web/agent exit 0 and a checked
exclusive backup, new decision `e73e4081-5c21-44cb-a3fc-6c9cce80e3bc` reconciled
only original ATTENTION epoch 2060. Its nine original claims and one unknown
are retained; no old job/attempt was replayed or relabelled, original policy/
protection/inventory and old recovery receipts unchanged. The new optional
`managed_bulk_reconciled_jobs` profile binds that exact unknown to this decision.
Next work requires a complete read strictly after the receipt and all current
root/protection/backoff checks; later unknowns still block. Old DB writers refuse
this profile. Do not use an old image or restore stale authority to undo it.
The private archive is `quiescent-reconciliation-20261103-epoch2060/before-reconciliation.db`.
3170 full Python checks, 53 final focused checks and 75 browser tests pass;
actual-dataset rehearsal passed before activation. Read-only startup epoch 2061
and complete write epochs 2062–2064 settled; 14 VERIFIED each, 42 in 258.069s
(9.76/min excluding startup, 9.28 including). Native v5 visits use two complete
reads rather than four. Prior small v4 sample was 8.18/min; this is a bounded
unpaired gain, not whole-list/production acceptance. At 18:26:45Z task
7,587/32,425, one old reviewed UNVERIFIED retained, no new unknowns/ATTENTION,
integrity ok and eight original policy/protection/inventory hashes unchanged.
Normal epoch 2065 active, not globally idle; status 0.729s. Batch size is dynamic.
Later complete first-five sample (2062–2066): 14 VERIFIED each, 70 in 429.536s
(9.78/minute including gaps). At 18:28:36Z task 7,615/32,425, no new unknown/
ATTENTION, integrity ok/eight hashes unchanged, normal epoch 2067 active, status
1.056s. The reviewed pair's new job `30caf7ae-3cb2-5ee4-96bb-b9fc7c1d6eaa`
became VERIFIED at 18:26:58.233Z from a post-receipt read; its predecessor remains
UNVERIFIED and expired/cancelled. Do not relabel that old outcome or reuse keys.
Follow docs/manual/quiescent-managed-reconciliation.md, preserving original
unknown history and the receipt; never reuse this key to release a later epoch.

Historical pre-rollout checkpoint: shared-final v5 was **not yet deployed**.
During validation the old API/agent independently entered ATTENTION epoch 2060:
one ADD `db174cf8-3496-53d8-aa78-1096bc39b251` is UNVERIFIED. Agent diagnostics
show eight preceding ADDs/group read and an EAGAIN idle receive failure, with an
adjacent API SQLite-lock error. Logs are not proof that the ninth ADD was never
submitted; do not relabel/replay it, release the epoch or reuse the old epoch-942
verified-only recovery receipt. API drain exited 0, but stopped DB was ATTENTION,
not IDLE, so agent replacement and the new rollout were aborted. The exact old
API container `9c58b6329751` / image `124fad2d64df...` was restarted; agent
`6c844c0e08d1` / `08e5251f765c...` and Web `a22c285d6e96` are unchanged.
At 17:37:25Z: 7,545 verified / one unverified original-task member, 24,879
outstanding; integrity ok, nine original fingerprints unchanged, Web 200/401.
A new private consistent archive `managed-v2.pre-shared-final-hold-20261103.db`
has integrity ok. Keep that evidence and original task/authority/protection.

Candidate API `ddae8a1863d2...` / agent `d972adf099df...` implement v5 up to 16
pending ADDs and one shared final verification/snapshot/settlement, retaining
120s/16-mutation/64-command bounds and all current checks. V5 stage max is 30s;
receive-only local-processing wait is 30s capped by remaining session time, while
send/transfer stays 10s and v4 retains its exact old contract. 357 focused Python
checks and 99 Rust checks pass; full regression had 3150 pass plus two stale
version-expectation failures corrected and successfully rerun. See status/log;
do not claim a second clean full run or live throughput acceptance. Compatible
old pair retained as `ftd-shun-{api,agent}:lab-pre-shared-final-20261103`.
Do not invoke ordinary `up` against these candidate tags until the held case is
resolved under an explicit tested compatible recovery contract. No new migration,
authority, fixture, credential/trust/network change or task was submitted.

Latest API-only increment is `124fad2d64df...`: direct assigned-field equality
and canonical source construction avoid temporary containers; per-call manifest
encoding reuses only bounded literal device/class bytes. Every original member,
byte and profile/root/current eligibility check remains; no authority/result
cache, changed digest/input, schema, protocol, gate, deadline or verification.
3143 full Python tests and 163 focused checks pass; compileall/Ruff/diff and
built-image configured non-executing preflight pass. Same-snapshot query-only
32,425-member root median 0.54397 -> 0.46669s, not execution throughput.
Old API exited 0, stopped DB IDLE epoch 2002 with zero RUNNING/unknown work,
integrity ok and nine original authority/protection/inventory/recovery hashes
unchanged. Compatible rollback: `ftd-shun-api:lab-pre-literal-allocation-20261103`.
Web `f00749a88b58...` / agent `08e5251f765c...` and their containers are unchanged.
New API `9c58b6329751` is ready; Web health 200/anonymous 401. Retained audit
proves startup epoch 2003 VERIFIED five addresses, then 2004–2006 VERIFIED
10/10/9: 29 in 212.758s including gaps (8.18/minute); all four visits 34 in
258.344s (7.90/minute). This is a small sample, not a stable capacity/production
claim; batch size remains dynamic. At 16:27:58Z original task 7,092/32,425,
no device error/FAILED/UNVERIFIED/ATTENTION, integrity ok and nine hashes unchanged;
normal epoch 2007 active, not globally idle. Next profile equivalent SQL/full-
profile cost without dropping validation boundaries. A private larger SQLite
page-cache trial gave little gain; service memory/cache settings are unchanged.
Keep original task/authority/protection/recovery; no reset/reimport/consent renewal.

Current agent-only increment `08e5251f765c...` adds fixed CLI phase counters/timing
and opening time to existing cycle diagnostics; no changed commands, wire,
limits, semantic verification, authority, gates, configuration or dependencies.
Returned command envelopes/timing never prove successful writes or safe replay.
API/Web images remain `72d6ba21997c...` / `f00749a88b58...`. API drained exit 0,
IDLE epoch 1962 with no RUNNING/unknown work, integrity ok and nine hashes unchanged;
old agent then drained exit 0 before replacement. Agent rollback:
`ftd-shun-agent:lab-pre-cli-timing-20261103`. Same API restarted, Web unchanged.
96 Rust tests, locked release/fmt/all-target Clippy and 133 Python wire/session
checks pass. Diagnostic session IDs correlate with actual owner-bound audit.
Epoch 1963 verified one address; 1964/1965 verified nine each in 136.248s including
their gap (7.93/minute, not a speedup). Per full session: 9 target reads + 9 ADDs
cost 28.888–29.926s; four full reads 8.706–9.338s; opening 3.536–4.309s. API
local work still costs 25.046–25.356s, including 13.016–13.248s claiming work.
Next profile remaining local claim/validation overhead without skipping original
root/current eligibility checks or changing deadlines. At 15:45:08Z original
task 6,768/32,425, ready, no error/FAILED/UNVERIFIED/ATTENTION, integrity ok and
nine fingerprints unchanged. Normal epoch 1967 active; not globally idle. Web
health 200/anonymous 401. Do not reset/reimport or renew authority for throughput.

Previous API/Web increment is `72d6ba21997c...` / `f00749a88b58...`. Short list
statuses stay on one line, while explanations wrap and wide content scrolls
locally. Successful current-epoch productive settled sessions no longer impose
the empty-defer five-second cooldown; zero-progress/error backoff and all fresh
lease/session/admission/priority/uncertainty checks remain. Bind clears stale
progress. Agent `cbb6492d90a6...`, configuration and original authority are unchanged.
API drained exit 0 / IDLE epoch 1923, zero RUNNING/unknown jobs, integrity ok and
nine original fingerprints unchanged. Compatible rollback tags:
`ftd-shun-{api,web}:lab-pre-productive-continuation-20261103`. Startup epoch 1924
was settled read-only. Write epochs 1925/1926 verified 9/9 in 135.529s including
their 0.355s gap (7.97/minute, small sample, not whole-list acceptance). Prior
measured gaps were 5.174/5.184s. At 15:01:14Z: 6,446/32,425, ready, no device
error/FAILED/UNVERIFIED/ATTENTION, integrity ok and nine hashes unchanged. Normal
epoch 1927 was active, not globally idle. Web health 200/anonymous 401; tested
asset hashes match deployed HTTP assets. Agent container is still `bbc1607fb1da`.
Validation: 120 initial / 77 final focused Python, 75 browser checks; full run
3126 passed plus two obsolete HTML assertions corrected and passing separately
(including a final two-test rerun). Next measure per-CLI phases and remaining
execution overhead; keep the original task, authority and recovery evidence.
See status/log for precise scope and limits.

Previous API-only increment `e00a76582543...` removes repeated assigned UUID/IP
object conversion during complete original-root verification. Every member and
source byte is still checked per claim; canonical acceptance, stored digests and
all authority/profile/protocol/time/write guards are unchanged. No result cache.
Full Python 3117 and final focused 79 pass. Paired complete 32,425-member root
verification median 0.63679 -> 0.53923s (~15% lower), identical full results;
not a whole-import speedup. API drained exit 0/IDLE epoch 1897, no RUNNING/unknown
jobs, integrity ok and nine original hashes unchanged. Compatible API rollback:
`ftd-shun-api:lab-pre-root-decoding-20261103`; Web/agent/configuration unchanged.
Startup epoch 1898 was settled read-only. Write epochs 1899–1901 verified 9/9/9
in 216.366s including gaps (7.49/minute), no overall throughput gain established.
Bounded status at 14:32:18Z: 6,251/32,425, ready, no unknown/error/ATTENTION,
integrity ok and original hashes unchanged. Its five-second budget-defer follow-up
is implemented above; fixed per-CLI phase aggregates remain the next measurement.

Previous API-only increment `cb8c07f85ede...` uses equivalent profile SQL and an
exact same-transaction result handoff only in device-scoped claims/results.
Both full executor/profile boundaries, base audit validation, fresh exact-row/
delegation checks and original root/current eligibility remain. Global/legacy
paths keep independent resolution; no cache, schema, profile, gate, deadline,
protocol, authority or configuration change. Full Python 3095 and focused 223
tests pass. Complete query-only profile validation median fell from 69.13 to
61.46ms in eight paired same-snapshot checks, not an import speedup claim.
Old API exited 0, IDLE epoch 1877, no RUNNING/unknown jobs, integrity ok and all
nine original fingerprints unchanged. API rollback:
`ftd-shun-api:lab-pre-result-handoff-20261103`. Web/agent did not restart.
Retained audit confirms epochs 1878–1880 each VERIFIED nine addresses:
27 in 212.379s (7.63/minute including gaps). Nine-address result persistence
costs 3.130–3.346s versus earlier 4.17–4.31s; claims still cost 13.65–13.98s.
Bounded status at 14:08:05Z: 6,098/32,425, ready, no unknown/error/ATTENTION,
integrity ok and nine original hashes unchanged. This is not whole-list/load or
production acceptance; remaining root/claim/session overhead still matters.

Previous API-only increment `d5eff09ed228...` removes two adjacent redundant
grouped-claim profile scans while retaining both executor boundaries, complete
base audit validation and every original root/current eligibility check. No
validation cache or authority/bound/schema/gate change. Fixed local timing now
separates ACK persistence, group settlement and failed settlement. Full Python
3065 tests passed; built-image non-executing preflight passed. Old API exited 0,
IDLE epoch 1856, no RUNNING/unknown jobs, integrity ok and nine original
authority/protection/recovery/inventory hashes unchanged before replacement.
Compatible batch-capable API rollback tag:
`ftd-shun-api:lab-pre-claim-scans-20261103`. Web/agent did not restart. Original
32,425-pair task continues without reimport, hint or renewed consent. Consult
status/log for bounded live observations: settled epochs 1857/1858 verified
8+8 in 133.136s (7.21/minute); final status 5,915/32,425, no unknown/error/
ATTENTION, integrity ok and unchanged fingerprints. ACK persistence costs
about 2s/group, result settlement 3.8–3.9s and claims 13.7–14.7s. No significant
overall speedup is established; prioritize remaining measured local overhead.
This small reduction is not large-list throughput acceptance.

The lab now runs matching grouped-v4 API `e00a76582543...`, Web `51dddbe0d7f5...`
and agent `cbb6492d90a6...`, with private `.env`
`FTD_SHUN_AGENT_BATCH_ADDITIONS_ENABLED=true`; examples default false. Keep all
three overlays. API/agent drained exit 0/IDLE epoch 1832 before replacement;
original authority/protection/recovery/inventory fingerprints are unchanged.
Durable owner/epoch-bound pending ACKs, priority/protection/cancellation/drain
flush and result-before-snapshot settlement preserve per-target outcomes and
all original bounds/checks. No schema, new import/consent, trust/network change
or reset. Rollback tags ftd-shun-{api,web,agent}:lab-pre-batch-20261103 retain old
matching images; drain and disable the batch gate before v3 rollback.
Real epochs 1833–1835 verified 8/9/8 (25 in 207.066s, 7.24/minute); first eight
used 19 CLI commands, one shared verification and a settled session. Latest
rollout checkpoint: 5,766/32,425, no unknown/error/ATTENTION, integrity ok. This is
not whole-list/priority-failure/multi-device/production acceptance. Full Python
3060, final focused 233, browser/Node 74 and Rust 92 checks pass. Next prioritize
measured local claim/validation overhead (15–16s per sampled session), not a
root-check bypass, expired-authority renewal, reset or reimport. See the batch
manual/status/log. Never infer uncertain ADD success from later generic presence.

Earlier API-only increment: `01a5c191d81d...` fixes restart-prefix starvation by
excluding same-device active observations before the 64-candidate scan. It retains
all fresh-snapshot/root/current-authority/protection/uncertainty checks, cutoff
and quotas. Full-root hashing reuses exact common JSON framing, never validation
results; fixed method-bound agent phases are diagnostic only. No schema/gates/
agent/Web/credentials/network changes. Compatible rollback tag:
`ftd-shun-api:lab-pre-observed-prefilter-20261103` (loses this restart fix).
API drained exit 0/IDLE epoch 1737 before replacement. Original 32,425-pair task
automatically refilled/continued without a refresh hint or new consent: 5,042 to
5,065 in a bounded sample, 23 VERIFIED/207.95s (~6.64/minute), three settled write
epochs, no unknown/error. Protection/standing roots/retained recovery receipt are
unchanged; task remains running. Full suite 3003 passed plus final-source focused
170 checks. Throughput remains inadequate for large lists: prioritize measured
ADD/verification/session execution next, not resetting work or removing checks.

Previous API-only increment: `399df3aedb97...` factors obsolete-work profile scans
within each transaction and logs bounded `device.session.timing` aggregates.
Rollback image `ftd-shun-api:lab-pre-dispatch-timing-20261103` supports the current
recovery profile. API drained exit 0/IDLE before replacement; Web/agent are unchanged.
Original 32,425-pair task continues (4,304 processed at the bounded observation),
with unchanged protected settings/standing authority/retained recovery receipt.
Observed throughput is only about six verified addresses/minute, not large-import
acceptance. Prioritize remaining execution/session overhead; do not recreate the
task, renew expired delegation, remove root checks or clear evidence to speed it up.
See current status/log for measurements and limits; timing is not execution proof.

The known desk lab now uses `deploy/compose.yml`, `deploy/compose.local-lab.yml`
and **`deploy/compose.managed-lab.yml` together**. Use all three for subsequent
lab operations. API/Web select `continuous-managed` on separate `managed-v2.db`;
device 1 / `fpr1010-lab` has its validated FTD 7.6.6 ADD profile, with agent
ADD/cycles/large reads enabled. Legacy admission/restoration controllers remain
off. Older statements below that every live feature is disabled are historical,
not the current lab configuration. Do not silently switch back to the old DB by
omitting the managed overlay.

Old `state.db` is retained unchanged alongside checked `state.pre-v2-20261030.db`;
only three current Protected-IP settings were copied, not authority or queues.
Prior images have `ftd-shun-{api,web,agent}:lab-pre-v2-20261030` rollback tags.
Credentials, pinned trust, authentication and networks were not changed.
The new labelled one-address `.253` lifecycle has VERIFIED initial creation,
automatic restoration and v2 retirement/removal, with independent absence reads.
Its generation 1 is retired; retain its requests/attempts/receipts, never reuse
them as permission to add again. See the current development-log entry for final
restart evidence and remaining acceptance limits. This is not a production
release, 10000-address/multi-device validation or uncertainty-recovery approval.

The API-only first-scan update now requests scoped fresh evidence after changed
managed consent, retaining minimum spacing and no-work behavior for replay/GET/
policy-only composition. Its separate `.254` fixture completed VERIFIED ADD and
v2 cleanup without any refresh-hint POST; that generation is also retired. The
lab has five VERIFIED jobs, no enabled targets and no outstanding scan. Do not
reuse either closed fixture's original keys as new authority.

The API now retries typed local failures before BEGIN and exact agent-proved
SSH opening failure before any Cisco command. Configured clients select strict
BEGIN `17`; missing/generic/later opening proof and unknown ADD/REMOVE retain holds.
Release needs a first-opening proof, live exact epoch and no claimed/uncertain
work; normal strict release also needs actual terminal settlement in that epoch,
including after local processing errors. Old LEASED/ATTENTION is never cleared.
Matching API/agent rollback tags are `lab-pre-opening-20261030`; Web is unchanged.
The idle old agent needed stop timeout/SIGKILL only after API drain and verified
zero RUNNING/non-IDLE state. That historical shutdown limitation is fixed by the
2026-11-02 increment below.
See docs/manual/opening-recovery.md before changing this boundary or rolling back.

Late pre-send claim eligibility expiry now has a separate local rollback-only
classification. The worker stops selecting mutations and obtains real END/final
read settlement for its existing session. No rejected job is sent or marked
successful. Lost/expired leases, generic local errors, unknown RPCs and existing
ATTENTION still retain their fences. The old lab epoch 942 is not released by
this prevention fix; its complete dataset has a separate private SQLite backup
`managed-v2.pre-claim-expiry-20261102.db` with integrity `ok`.

The subsequent narrow offline recovery design supersedes the absolute no-release
rule only for fully evidenced VERIFIED/NOOP claims after actual API/Web and agent
stop. Its optional compatible profile retains the exact original ATTENTION row
and claim evidence in an immutable ledger, checks a short-lived whole-DB review
and private backup, and permits only its receipt-bound same-epoch IDLE transition.
No unknown/missing/failed job is replayed or relabelled, old keys cannot release
later epochs, and later bulk evidence must be newer than recovery. Startup/GET
never create this ledger or recover. Follow docs/manual/verified-epoch-recovery.md;
this is the designed recovery path for the original lab import, not permission
to drop guards or reset its epoch. Old images refuse the new exact profile.

The agent now handles SIGTERM/SIGINT with listener closure and joined worker
drain, retaining original session bounds/settlement and all uncertainty. The
180-second Compose agent grace does not replace explicit API-first drain.
Capacity 1 remains serialized with successors in the existing bounded kernel
backlog. Real PID-1 idle SIGTERM exited 0 promptly after a settled read-only FPR
cycle; synthetic tests also cover admitted work and repeated signals. API/Web
images, DB, credentials, gates and networks are unchanged. Agent rollback tag is
`ftd-shun-agent:lab-pre-shutdown-20261102`; older code loses graceful shutdown.
Follow docs/manual/agent-shutdown.md. Process exit never proves unknown remote
work safe to replay.

The 2026-11-02 matching API/agent update additionally consumes exact settled
read-only failure `04 version failed_read sequence` for initial/priority/final
reads, with zero mutation steps, successful cleanup and post-handler/guard/IDLE
completion. The client/worker bind its own current read; live-epoch release also
refuses any mutation claim, even completed, and audits `DEVICE_LEASE_READ_FAILED`.
Use the existing capped backoff/new fresh session, never clear old holds or replay
unknown ADD/REMOVE. API/agent rollback tags are now
`ftd-shun-{api,agent}:lab-pre-read-recovery-20261102`; no schema/gate/secret/network
change, Web unchanged. Healthy FPR read acceptance passed with five VERIFIED jobs,
zero enabled targets, IDLE and unchanged three protected settings. Failure tests
are synthetic, not induced live outages. See docs/manual/read-failure-recovery.md.

The later 2026-11-02 tracked-session rollout now selects BEGIN `18` with the
current lease-owner UUID. Local lookup `19` can recover a lost read-only terminal
receipt from the same still-running agent's bounded 4096-entry completion journal.
It publishes only after original handler/resource/guard/worker-IDLE completion;
missing/evicted/active/restarted/unsafe state never releases a hold. Exact live
epoch and no-claim/no-uncertainty checks remain, with separate
`DEVICE_LEASE_READ_RECEIPT_RECOVERED` audit. New API needs matching tracked-capable
agent; no fallback. Rollback pair is now
`ftd-shun-{api,agent}:lab-pre-session-lookup-20261102`. Healthy and deliberately
unconsumed-END read-only FPR checks passed, unknown nonce refused; API ready,
five VERIFIED jobs, no enabled targets, IDLE and unchanged protection. No writes,
DB/schema/gate/secret/network/auth changes; Web unchanged. This does not recover
old held epochs/crashes or unknown mutations. Follow
docs/manual/session-completion-lookup.md.

## Source of truth

The 2026-11-02 import-capacity update accepts source-only Cisco shun exports and
100,000 input IPv4s/lines/rows in 16 MiB UTF-8, retaining the 100,000 device/IP
pair total. Matching API/agent complete snapshots support 200,000 entries /
16 MiB typed data / 32 MiB full CLI output, without relaxing time/write bounds.
The lab runs the matched API/Web/agent update; rollback tags are
`ftd-shun-{api,web,agent}:lab-pre-large-import-20261102`. At that rollout no real
bulk list had been applied; synthetic 95,081-row storage is not live load acceptance.
Existing operator authority/jobs/protection remain unchanged. Follow current
project status and docs/manual/imports.md / docs/manual/large-snapshots.md.

Later on 2026-11-02 the operator confirmed a 32,425-pair lab import. The old
runtime hit `Restoration lease or delegation expired during claim.` At that
checkpoint device 1 was held in ATTENTION epoch 942; do not reset/reimport to bypass
the original evidence or the explicit compatible recovery procedure.
The new API/Web task-progress/nonblocking-local-work update preserves its exact
fence, authority, 86 VERIFIED / 52 CANCELLED jobs and protected policy. It displays
80/32,425 processed with 32,345 outstanding; the import has NOT resumed. Rollback
API/Web tags are `ftd-shun-{api,web}:lab-pre-import-tasks-20261102`; agent unchanged.
No live cancellation or new authority was submitted by development checks.
See current project status/development log for validation and the retained limit.

That original epoch was explicitly recovered at `2026-11-02T19:36:55.272Z` after
verified API/Web/agent exit 0, using the tested backup/review-bound offline tool.
The optional `managed_bulk_device_recovery` profile is now installed. Its immutable
receipt retains the exact original ATTENTION row and three VERIFIED claims; no
job, root authority or protection was changed/replayed. New API image is
`553abe73cab2...`; Web/agent images are unchanged. The private checked backup is
`verified-recovery-20261102/before-recovery.db`; rehearsal files are separate.
Old pre-ledger API images refuse this schema, so do not force a source downgrade.
At first, FPR TCP/22 timed out from both agent and Docker-host namespaces. Those
pre-command failures released safely with normal backoff and no new unknown jobs.
The operator then confirmed this was their other lab work and restored access.
The same running services automatically obtained fresh reads and continued the
original import without restart/recovery/hint/new consent. An active-write sample
advanced 127 to 151/32,425: 24 new VERIFIED in 260.25s, four settled epochs,
no new ATTENTION/unknown jobs, integrity `ok`. Complete sampled epochs verified
seven operations per shared SSH session; status latency was 0.530–2.160s.
This is pre-command outage/reconnect acceptance, not unknown-write recovery or
whole-list/load acceptance. Original task remains running on the same images and
profile. Next priority is measured large-import throughput (currently 5.53/minute),
not another hold reset or reimport. Keep all three lab overlays and original
authority/protection/verification/cancellation/priority behavior.

Read these documents before making a material change:

1. [`docs/architecture-and-security-design.md`](docs/architecture-and-security-design.md) is the normative architecture and security specification.
   Its 2026-10-20 working-version alignment incorporates
   [`docs/working-version-plan.md`](docs/working-version-plan.md), the latest
   operator-approved product target; distinguish that target from current code.
2. [`docs/project-status.md`](docs/project-status.md) records what is implemented, intentionally unavailable, and next.
3. [`docs/development-log.md`](docs/development-log.md) is the chronological engineering record.
4. [`docs/manual/`](docs/manual/README.md) contains contributor, deployment, and operator procedures.
   [`System Architecture and Data Formats`](docs/manual/system-architecture.md)
   maps current components, physical stores and wire formats, separately from
   prepared options; it is descriptive, not a replacement for the normative design.

If an implementation conflicts with the architecture document, stop and resolve the design before continuing. Do not silently weaken the security model to make a feature easier to implement.

## Required development records

Keep the written project record current. For every material change to code, security controls, deployment, data schema, API or agent protocol, authentication, or operating procedure:

- update `docs/project-status.md` to reflect the new current state;
- append a dated entry to `docs/development-log.md` describing the change, validation performed, and known limitations or follow-up work; and
- update the relevant manual and architecture document when their instructions or design guarantees changed.

Do not rewrite historical log entries except to correct an objective error; add a correction entry instead. Small spelling-only edits do not need a log entry.

## Security invariants

- The product exposes semantic operations only. Never add arbitrary Cisco CLI, command strings, free-form device routes, or unvalidated protocol fields.
- Keep FTD SSH credentials exclusively in the privileged agent. The web and API services must never receive them.
- Preserve the fixed binary Unix-socket protocol and its exact length/range validation. A successful state change requires a verified agent success response; otherwise fail closed.
- Caddy must remove client-supplied `Remote-*` headers and set trusted identity headers only after successful Authelia ForwardAuth. The Web/BFF may trust these headers only on its private Caddy Unix socket.
- Do not publish Web, API, database, Authelia, or agent ports. Caddy is the sole external listener.
- Development authentication headers and mock-agent mode are local-development tools only; they must not be enabled in a deployed environment.
- Do not commit `.env`, Authelia user files, device inventory files, private keys, secrets, database files, or production logs. Use the tracked example files instead.

## Implementation and validation

The dated checkpoints below retain implementation history. Interpret their old
per-fixture approval/no-lab-activation requirements under the newer development-
stage policy above. They do not justify repeated approval requests for ordinary
known-lab work or put legacy-dev conversion back on the critical path. Actual
runtime availability, evidence limitations and correctness/security checks remain.

- On 2026-10-20 sequential product alignment prioritized a usable working version:
  managed-only service additions/adoption,10000-IP selected-device import,
  per-device credentials/parallel serialized streams, continuous dispatch,
  interactive priority, permanent whitelist retirement, automatic evidence-based
  recovery and confirmed Emergency Purge. Follow docs/working-version-plan.md and
  the normative amendment before planning more offline incident extensions.
  Conflicting older product requirements are historical/current-code contracts,
  not the next delivery target. Do not bypass them ad hoc: implement reviewed
  reconciliation/concurrency/capacity/migration contracts, preserve original
  uncertainty/receipts and all security invariants, and retain existing live gates
  and fixture/migration authorization boundaries. This alignment is not approval
  to activate features, rearm old isolation, change secrets or mutate the lab.
- While working on the current non-production lab stack, the operator authorizes
  deployment of validated, in-scope changes without a separate confirmation for
  each release (2026-10-16). Announce the affected services and operational impact,
  preserve rollback options, and record deployment checks. API restarts may
  execute already admitted queue/policy work. This does not authorize production
  rollout, new test mutations/bulk imports, destructive data changes or bypassing
  feature-specific validation/security gates. Reconfirm if the target environment
  is unclear or changes beyond the current lab.
- Prefer small, reviewable changes and preserve existing user work in a dirty tree.
- On 2026-10-19 the operator approved the exact one-address managed lifecycle
  experiment in `docs/manual/managed-lifecycle-validation.md`: device 1 /
  `fpr1010-lab`, unused TEST-NET `198.51.100.252`, reviewed seven-table migration,
  one standing intent, initial creation, one operator-induced disappearance,
  one restoration and final combined retirement/removal. The approved
  trusted-host actor is `maintenance:managed-lifecycle-validation`, with Operator
  authority limited to this fixture; do not impersonate a Web identity. Temporary
  gates/profile are limited to that runbook's <=60-minute activation window.
  Fresh Basic-session absence/unused-address evidence is required before setup.
  Restore disabled experimental gates/profile and desired suspension afterward,
  retain evidence/schema, and resume ordinary monitoring. No bulk/fleet test,
  closure migration, physical reboot, unrelated address or uncertain ADD replay
  is authorized. This bounded exception does not relax the defaults below.
  The experiment completed and closed on 2026-10-19 by10:41Z: VERIFIED initial
  ADD, VERIFIED restoration, VERIFIED combined cleanup, independent Basic
  evidence, original-key non-reenable and two no-readd baseline reads including
  restart. Authorization is consumed, not reusable. Current lab retains seven
  managed tables, one retired generation1 and two verified attempts; do not
  expect empty optional schemas or erase them. All experimental gates/profile
  are restored off, desired restoration suspended and ordinary monitoring/work
  available. New policy activation/fixtures still need separately scoped approval.
- Use parameterized SQLite access and retain audit events as append-only records.
- Automatic queue retention must preserve UNVERIFIED jobs and captured ADD
  predecessors of WAITING_ADD/ADMITTING/ATTENTION cleanup, with linked requests.
  Age or abandonment never resolves uncertainty. Malformed held fleet references
  refuse queue pruning; inspection must distinguish ADD evidence from REMOVE
  attention. Older missing evidence stays missing, never reconstructed as success.
- Offline ACKNOWLEDGE_UNRESOLVED records administrative review of an ordinary
  UNVERIFIED or single/fleet ATTENTION case. Its separate optional ledger is never
  created by startup/GET/managed initialization. Keep outcomes, policy, evidence
  holds and resume blockers unchanged; review the whole original fleet scope.
  Decision keys cannot gain queue/policy/cleanup/restoration/abandonment authority.
  Follow docs/manual/incident-acknowledgements.md. No lab migration/decision or
  new fixture is authorized by implementation or default-disabled deployment.
- Document migration, backup, rollback, and operational impact when changing schemas or deployment configuration.
- Separate offline ISOLATE_INCIDENT now supports acknowledged ordinary/single/
  fleet cases with atomic whole-scope retirement and retained pair latches.
  Preserve original outcomes, ATTENTION and evidence. Block new manual mutations,
  cleanup, MAINTAIN/restoration and recheck claims; protected removal stays
  independent. A distinct resume-isolated-policy validates every original scope,
  latch, retired policy and job/link plus every separate uncertainty/abandonment;
  neither acknowledgment nor a fleet receipt covers an independent ADD case.
  No release/rearm/HTTP exists. Follow docs/manual/incident-isolation.md. Optional
  migration, isolation/resume or new lab fixtures still require scoped approval.
- For Python changes, run at least:

  ```bash
  python3 -m compileall -q src tests
  python3 -m pytest -q
  python3 -m ruff check .
  git diff --check
  ```

- For agent changes, also run:

  ```bash
  cargo build --release --locked --manifest-path agent/Cargo.toml
  cargo test --locked --manifest-path agent/Cargo.toml
  ```

- Validate Compose changes with `docker compose --env-file .env -f deploy/compose.yml config` using temporary, non-secret local configuration. Do not commit that configuration.
- Live evidence covers device-scoped removal and the separately approved one-address ADD/v3 creation/no-op/cleanup recorded on 2026-10-16. All ADD gates remain default-off and were restored off after that experiment. Traffic, fleet creation scope, large-load and production acceptance remain pending. Default-off implementation/deployment does not authorize new device mutations or general enablement. Do not present either write path, mock mode or socket transport as production-ready.
- On 2026-10-17 the operator requested restoring service-managed manual shuns
  after confirmed disappearance. The managed-shun architecture amendment and
  design manual replace the former one-time-only target requirement, not the
  current implementation. Restoration needs explicit durable/revocable desired
  policy, protection priority and atomic retirement on service removal. Do not
  convert old imports/history into standing authority, renew expired user
  requests or replay uncertain ADD. The isolated registry foundation is now
  implemented; optional read-only API/UI visibility does not initialize or
  authorize policy. Single-target/fleet cleanup now have default-off admission;
  its optional waiting-cleanup schema is not initialized by startup. Read-only
  visibility/review preparation never invoke admission. Confirmation requires
  the independent default-off `FTD_SHUN_MANAGED_REMOVAL_ADMISSION_ENABLED` gate,
  socket mode/shared cleanup worker and explicit
  existing schemas. All live gates remain off. Follow docs/manual/managed-cleanup.md.
  Exact single intent/generation and full frozen fleet scope are rechecked;
  ready-only never silently becomes ordered waiting. Separate frozen
  fleet reviews read the observed/enabled-managed union with a transactional
  scope-comparison prerequisite. An offline ready-target fleet coordinator now
  retires enabled targets and admits one whole-scope REMOVE transaction; it
  rejects any unfinished ADD/waiting cleanup/disabled device without changes.
  A separately digested explicit ordered mode now reserves the whole scope
  behind captured RUNNING ADDs, preserving original deadlines and uncertainty;
  QUEUED one-time ADD still conflicts. Its optional retained authority/barrier
  tables are never initialized by startup. Strict fixed device/fleet private
  admission routes use those coordinators; no arbitrary action/scope. A default-off
  shared worker advances at most eight single/eight fleet roots before cutoff;
  no second executor or partial root promotion. Never simulate atomic fleet
  writes by looping over the single-target coordinator. Separate
  policy-only RETIRE and owner/Administrator waiting-cleanup cancellation are
  supported local revocation controls; neither admits device work nor cancels
  independent one-time jobs or a RUNNING ADD. A separate frozen single-pair
  standing grant now has default-off policy-only MAINTAIN admission behind
  `FTD_SHUN_MANAGED_POLICY_ADMISSION_ENABLED=false`, requiring explicit consent,
  profiles and existing optional registry/attempt schemas. It never migrates,
  adopts observations/imports, wakes work or clears attention. Old-key replay
  cannot re-enable policy. Follow docs/manual/managed-grants.md. No HTTP resume route.
  A separate pasted-list standing workflow freezes at most 1000 exact pairs/64
  devices with explicit recurring consent and 100-row POST review pages. Its
  fixed MAINTAIN batch route uses the same default-off gate and one whole-scope
  transaction, never a single-target admission loop. Invalid/conflicting members
  reject the entire scope; original-key retries never re-enable retired policy.
  It does not initialize schemas, adopt imports, queue/hint work or permit lab
  grants. Follow docs/manual/managed-batch-grants.md.
  Separate offline managed maintenance now supports reviewed atomic empty-schema
  initialization and existing-policy resume, with checked backups, exact-state
  five-minute digests and a fresh-read barrier. It never adopts observations,
  resets uncertainty, creates/re-enables intent, renews requests, queues work or
  changes gates. Never invoke migration/resume on the lab without separately
  scoped activation approval. Follow docs/manual/managed-maintenance.md.
  The offline `attention` report is read-only and snapshot-bound, combines
  retained uncertainty/cleanup cases with honest missing/inconsistent evidence,
  and never resolves a latch, writes audit, initializes state or permits retry.
  Follow docs/manual/managed-attention.md. Separate offline restoration-incident
  abandonment now has its own explicitly reviewed optional ledger migration and
  five-minute/original-key/typed-IP confirmation. It records immutable minimal
  evidence/receipt, retires current policy and retains original outcomes/latches.
  No rearm, ordinary/fleet resolution or live activation is enabled. Normal
  resume remains strict. Separate offline `resume-unrelated-policy` requires
  an existing closure ledger, exact validation of every failed/uncertain attempt's
  own abandonment and permanently retired pair, no other uncertainty or pending/
  attention cleanup, checked backup and a five-minute state-bound review. It
  resumes only other already enabled policy with a fresh-read barrier; it never
  clears latches, creates authority, queues work or changes gates. Follow
  docs/manual/managed-unrelated-resume.md; no lab invocation is authorized.
  Abandoned pairs cannot receive MAINTAIN/restoration, and closure keys
  cannot gain other authority; original receipts remain observational. Base
  initialization/startup/GET never creates the ledger. Do not invoke migration/
  abandonment in the lab without scoped approval. Follow docs/manual/managed-abandonment.md.
  Protected-IP saves now permanently retire matching maintenance in the same
  transaction, with reviewed managed revision, original authority and real-actor
  audit. Disabled/deleted protection never re-enables old policy. Unknown optional
  state is not zero: allow strengthening, retain enabled protection as a barrier
  and refuse weakening until retirement can finish after repair. GET/startup
  never retires or initializes policy; RUNNING/uncertainty/cleanup evidence remains.
  Dirty forms retain reviewed revisions. Ordinary manual removal is guarded against enabled policy,
  including missing fleet targets, and MAINTAIN rejects pending/running removal.
  Protected automatic removal remains independent. An offline system restoration
  source now binds fresh complete snapshots, intent/generation/authorization and
  retained attempts to shared jobs without fake user roles/imports. Claim has a
  separate default-false capability supplied only by the experimental restoration
  controller. `FTD_SHUN_MANAGED_RESTORATION_ENABLED=false` remains the default;
  enabling it also requires API ADD/cycles/large reads and explicit profiles,
  existing optional schemas and unsuspended standing policy. Discovery uses only
  complete successful fresh reads, bounds new work to 16 jobs/64 checks per sweep,
  and never bypasses the frozen cutoff or >=60s cooldown. Startup/GET never
  migrate, adopt or admit. All live gates remain off. Retirement/
  protection cancel unstarted system ADD atomically; RUNNING remains ordered.
  FAILED/UNVERIFIED latches survive queue retention and new generations; no rearm
  or HTTP resume route exists. Normal offline resume refuses those latches;
  the separate unrelated-policy action preserves them on retired pairs. Standing
  admission remains disabled in the lab. No startup initializes its
  optional attempt ledger. Follow docs/manual/managed-restoration.md; do not
  seed the ledger or enable dispatch/discovery in the lab as a smoke shortcut.
  Follow docs/manual/managed-controls.md. A default-off cleanup-worker hook may advance
  existing waits under the shared lease before its cycle cutoff; it does not
  enable admission, ADD or restoration and never initializes optional schemas.
  Composite offline recovery now provides a durable mutation pause and ordinary
  resume only. Older images ignore that pause; follow docs/manual/recovery.md.
  Do not seed pending handoffs or enable the worker in the lab without scoped
  approval and remaining executable controls/protection/fleet validation. All live gates
  remain off; bounded fleet status and waiting-only Web revocation are available,
  but combined admission stays disabled. Offline migration/resume tooling is
  implemented, not invoked in the lab; uncertainty resolution and separately
  approved migration/policy activation/live fixtures are still required.
- On 2026-10-16 the operator separately approved the one-address service
  experiment on lab device 1/fpr1010-lab: unused TEST-NET 198.51.100.251,
  temporary gate/profile enablement for that device only, one queued creation,
  already-present/no-op verification and device-scoped cleanup, then restore
  ADD-disabled operation. Fresh Basic-session absence was supplied. Use an
  explicitly labelled trusted-host maintenance actor, not spoofed Web identity;
  cleanup may use the same private queued API. This is a bounded CLI-lifecycle
  validation exception, not approval for a long list, unrelated IPs, production,
  data-plane changes, arbitrary CLI or leaving ADD enabled. Stop on unexpected
  pre-existing/scope state; retain uncertainty without automatic replay.
  The experiment is now complete: VERIFIED creation, NOOP, VERIFIED cleanup,
  original-key replay without re-add and restored disabled-mode observation.
  Its one-fixture authorization is consumed, not reusable for new writes.

