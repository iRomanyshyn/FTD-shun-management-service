# Project Status

## Lab v0.20.0 — monitoring restored, 2026-12-22

The API, Web and agent now support [read-only interfaces](manual/addition-contract.md#monitor-an-interface-without-removing-blocks).
The desk FPR retains its two writable data interfaces. Only `management` was
added to the observation-only list. **Keep both imports and restoration paused**
at the operator's request. Monitoring continues.

The complete standalone read and the subsequent scheduled read agreed.
At 09:12:18 UTC the executor was IDLE at epoch 7551 with zero outstanding
unknowns. Of 32,424 enabled rules, 312 were present and 32,112 were absent.
There were 310 read-only blocks and two on an outside data interface.
All 312 were managed. No protected matches or pending jobs were found.

Reconciliation of epoch 7550 preserved all 11 original UNVERIFIED outcomes.
All 11 addresses were present. No write was repeated, no new ADD or REMOVE
was sent and no device was rebooted. Existing rules survive disappearance.
Validate placement on the intended data interface before resuming additions.
The lab stays on v6. See the [development log](development-log.md) for evidence.

## Lab v0.19.1 — interface diagnostics, 2026-12-22

Imports and automatic restoration are paused by operator request (revisions
3 and 7). The API, Web and agent use the new per-device profile. A complete
read with the two operator-supplied data interfaces was rejected. The FPR
also returned `management`. The new log identifies up to four unexpected
names without returning any partial result. See the
[operator procedure](manual/addition-contract.md#when-the-agent-rejects-an-interface).

At 08:57 UTC epoch 7550 was still held with 11 unresolved ADDs. The last
accepted snapshot was from November 25. All 301 entries in it were on
`management`. The live count remains unknown until a complete read succeeds.
There are 32,424 enabled managed targets. Keep both pauses across recovery.

## Source v0.19.0 — per-device shun interfaces, 2026-12-21

The API and agent accept the optional [allowlisted creation profile](manual/addition-contract.md#choose-a-device-profile).
An immediate verified ADD reports the exact interface for each target, even if
a batch spans different interfaces and CLI order differs from request order.
The original management-only profile stays strict. Invalid interface syntax
and names outside the allowlist have distinct sanitized agent errors.

Synthetic tests cover data-only inventory, configuration drift, single and
grouped verification, cross-language v6 packets and refusals. Binary layouts,
pending-only settlement and existing-block handling are unchanged. No real
data-interface acceptance, lab upgrade, inventory change or release of the
v0.18.3 hold. Verify actual interface names and the single-row response on a
configured FTD before activation.

Interface lists are maintained manually per FTD. Both configuration loaders
accepted the [two-device example](manual/addition-contract.md#choose-a-device-profile)
with synthetic connection fields. Rust passed 130 tests with one ignored.
The parallel Python run passed 4,188 tests with four skips and a timeout in
the 100,000-target cancellation test. That case passed on serial rerun with
the relevant modules. The final inventory suite passed all 35 tests.

## Previous lab v0.18.3 — shorter draft writes, 2026-12-21

**Device synchronization is held.** Epoch 7550 entered ATTENTION on November 25.
The agent logged 11 ADDs awaiting verification and rejected an interface during
the read. The inventory allows only `management`. The error also covers invalid
interface syntax. The returned name and present device state are unknown.
The last local observation at 17:44:30 UTC on November 25 had 301 active entries.
The database has 32,424 enabled managed targets. Confirm the device/profile and
decide how to handle the potential restoration volume before releasing the hold.
Read-only review found 11 unresolved claims eligible for ordinary reconciliation.
All 37 UNVERIFIED jobs remain, including 26 previously reviewed outcomes.

API/Web updated 12:49:53–54 UTC. Version 0.18.3, source `511499076db0`, image
`sha256:b32f036db9f387854bce558c69c3c107362337c6ae907dae01c76c0dfa79b436`.
The full logical database fingerprint matched across rollout. Integrity,
foreign keys, package/build/footer, 50 templates, Web health, nine anonymous
refusals and 35 assets passed. The API responds but reports stale device data.
Five other services retained their identities and start times. No new FPR
commands, recovery, authority changes, migration, v7 activation or publication.

[Draft preparation](manual/managed-import-preparations.md) now formats and
hashes outside the writer lock in the common case. For 100,000 synthetic Cisco
rows, median writer occupancy fell from 2.189 s to 0.349 s over three paired
runs. Full pytest passed 4,184 with four skips and one warning at five workers.
At eight workers a 100,000-pair cancellation hit the test bridge timeout.
Measure cancellation and confirmation separately. See the development log
for the benchmark scope and rollout evidence.

## Current lab v0.18.2 — review reconciliation and SQLite policy, 2026-11-17

The new external review covers `1d04aa0` / v0.14.1. The current disposition is recorded
in working-version-plan.md: earlier template/dev-install/CI/environment/header
fixes remain, operator-selected shared Protected-IP editing and explicit `.env`
protection are intentional, and dependency/audit/protocol consolidation work is
not silently declared complete.

Store now shares transaction setup with ExistingRuntimeStore while
retaining its existing-only `mode=rw` open, five-second lock wait, foreign keys,
explicit FULL synchronization and no redundant WAL selection. Configuration
failures/interruption close and roll back normally. Typed BUSY/LOCKED failures
emit fixed-phase/code/elapsed diagnostics without SQL or private data and without
transaction/SSH replay. The result writer keeps its separate FULL/two-second/
three-attempt/seven-second bounds. See manual/result-storage-retry.md.

Clean full Python: 4178 passed, four optional skips, one upstream TestClient
deprecation warning in 942.30 s; final affected 129 passed in 30.83 s, including
23 new connection-policy cases. Two earlier partial runs were interrupted during
refinement; only the clean final run is counted. Ruff/compileall/diff and relative
document links pass. Host tests use Python 3.15; installed Python 3.12 package/
build/footer/50 templates/71 routes and actual current-v6 readonly preflight pass.
A disposable 100k-observation sample completed 100 writes and 40 pages across
one writer/four readers with zero SQLite errors; no FTD or comparative speed claim.

API/Web-only rollout at 10:58:45 UTC: image
`sha256:f69b22fe397cd9aef0ff3cd61b46c0cc36308d1e770291647900e9110bb1f42b`,
source `46ae31258a29`, version 0.18.2; dependencies match the previous image.
API `b35f5d20b341`, Web `a8f0fc935cd9`. Five unrelated service IDs/images/start
times, environment hashes, mounts, scoped secrets, CA/Cymru and main v6/deferred-off
selection remain. All 31 stable-table hashes, original audit prefix/jobs including
26 reviewed unknowns and 32,425 observation keys retained. Integrity OK, executor
5195 IDLE, fresh read 10:59:11 UTC / no error. Actual API FULL/WAL/foreign-key/
5000ms policy, Web200/nine anonymous401/34 assets/footer and HTTPS/spoofed-auth
rejection pass. No semantic/control/recovery/cleanup request or new fixture write.

Initial post-drain readonly-volume inspector could not create WAL/SHM bookkeeping;
original API/Web were restarted before retry. Final inspector mounted only state
writable for SQLite bookkeeping with URI read-only/query_only SQL; hashes match.
An initial Web smoke incorrectly attempted TLS on plain HTTP UDS; corrected only
the private harness, while Caddy HTTPS was tested separately. Retain evidence
`/tmp/ftd-review-20261117` and local rollback tags
`ftd-shun-{api,web}:lab-pre-sqlite-20261117`; no archive restore/reset or orphan
cleanup. No new Rust/browser/live-FPR mutation acceptance, general contention
elimination or GitHub release/tag. Dependency audits/lock/pins, audit export and
tested fresh-v7 cutover/obsolete-path consolidation remain separate work.

## Acceptance checkpoint — 33-address deferred throughput, 2026-11-16

Existing v0.18.1/sourceac2ddaffc0be ran unchanged in a fresh separate v7 DB/socket/
journal profile on the desk FPR1010. Fresh operator-attributed import
`1da22a43-cd0c-4888-8ff7-34c729d5e837` added only198.51.100.96–128 after a complete
absence read. Ordinary configured API/executor; no injected callbacks, forced
refreshes or shortened spacing. One123.230s SSH visit staged33 ADDs, groups16/16/1;
32 VERIFIED, final1 OBSERVED_PRESENT after causal read, without creation attribution.
Visit start to last confirmation131.687s (~15 IP/min); acceptance to confirmation
190.792s includes59.105s normal freshness spacing. Awaited agent116.738s versus
local6.395s; retained target preflights and ADD commands dominate. See
[measurement and limits](manual/deferred-confirmation.md#measured-33-address-acceptance--2026-11-16).

Fresh cleanup4fd8b7e2-f72e-4715-9ddf-c2152189d27b retired33 rules and verified33
removals in one172.531s SSH visit. Task COMPLETE; restart/read18:41:06Z retained
absence,66 terminal jobs, zero attention and exact original32,425 observation keys.
Experimental API/agent exited0 and remain retained with consumed requests/DB/
volumes/journal. Main writers were proved stopped/IDLE before isolated execution.

Same original API/Web/agent containers/images/settings restored, main stillv6/v7
off. Read18:43:20Z/errornone/epoch5143 IDLE; integrityok,29 authority hashes/audit
prefix/jobs including26 reviewed unknowns/original roots/drafts unchanged. Four
unrelated services retain exact identities/start times; secrets/trust/CA/Cymru
unchanged. Package/source/footer/50 templates/71 routes/cache/Web200/13 anonymous401/
34 assets/TLS/spoofed-auth rejection pass. No main policy/control/recovery/cleanup
submission. Evidence`/tmp/ftd-throughput-v7-20261116` retains exact image identities.
No source change/version bump/new Python/Rust/browser suite or GitHub release/tag.
This is33-target normal-path acceptance, not100k throughput or a controlled v6
comparison. Larger-root/failure/multi-device acceptance and fresh-profile cutover
remain before persistent v7 selection.

## Current lab v0.18.1 — recovery respects import cleanup, 2026-11-16

Fixed a reproduced missing boundary: interrupted-v7 classification and shared
offline recovery/reconciliation now refuse an ACTIVE whole-import cleanup root,
even before child REMOVE jobs exist. Recovery guidance links up to20 active tasks
for inspection/cancellation. Healthy live visits do not show that warning. Cancelling
cleanup retains stopped maintenance and original uncertainty; only a separate fresh
review may authorize recovery. Normal exact completion-proof handoff remains.
No schema/wire/default/role/credential/trust/network change. See
manual/interrupted-v7-recovery.md and manual/import-unblocking.md.

Clean full Python4155 passed/four optional skips926.43s;116 Browser/Node passed
230.04s; Rust112+9+4 passed/one ignored, Clippy warnings-denied/fmt pass. Final focused
43 passed5.49s, earlier95 passed26.48s. New tests reproduce the old omission and
cover expired/held original visits, direct reconciliation refusal, read-only linked
HTML/report, explicit cancellation and no misleading warning for healthy work.
Ruff/compileall/JS/diff and affected relative document links pass. Initial full run
was interrupted after guidance refinement; only the clean final run is counted.
Host Python3.15 tests and installed Python3.12 image preflights are distinct checks.
No live authenticated-browser claim.

Fresh isolated deferred DB/sockets/agent-private journal used only198.51.100.186–187.
A private committed-ACK callback submitted real consent through the normal API,
without replacing RPC/results/guards. Root327883dc-adf8-43d1-8334-37a6fb0b633a
captured the first RUNNING ADD and cancelled the second before dispatch. One16.538s
visit sent one ADD/pending END. Settlement17:58:05.458Z preceded full read
17:58:05.561–17:58:15.111Z; first ADD became OBSERVED_PRESENT, never VERIFIED creation.
Following29.472s visit checked the second target NOOP and removed the first VERIFIED.
Task COMPLETE/two checked targets; restart/read retained absence/retirement, exactly
four terminal jobs and all32425 original device keys. Both experimental executors
exited0; separate DB/volumes/journal/consumed requests/evidence remain. Normal-path
acceptance used imageedc4447b4cc4/sourcea811dc2d4f36 before the final healthy-state
report refinement; final tests cover that refinement. No interruption/large-load/
multi-device acceptance or persistent main-v7 activation is implied.

Main original v6 restored; final API/Web-only patch delivered18:15:47Z:
0.18.1/sourceac2ddaffc0be, image
`sha256:3f95535bac3f5c856ea60bd492381b0b6e4eef229d2b0eb126565f166e11158b`.
API4d668a7f0184/Webf0a4480bed93. Same original agent image/container/config restored;
four other service IDs/images/start times unchanged. Effective Settings/private
hashes/CA/Cymru and all29 authority hashes/audit prefix/jobs including26 reviewed
unknowns/32425 observations/drafts/roots retained. Integrityok/read2026-11-16T18:16:13Z/
errornone; final fence[[1, 5139, 'IDLE']]. Installed package/source/footer/50 templates/
71 routes/cache/Web200/13 anonymous401/34 assets/TLS/spoofed-auth rejection and
actual readonly recovery200/no cleanup warning pass. No main policy/control/
recovery/cleanup request or fixture ADD/REMOVE was submitted. Main remainsv6/v7 off.
Local rollback tags`ftd-shun-{api,web}:lab-pre-cleanup-guard-20261116`; evidence
`/tmp/ftd-cleanup-v7-20261116`. No GitHub release/tag. README/versioning and deferred
remaining-work descriptions corrected. Next measured larger deferred throughput/
failure coverage and deliberate fresh-profile selection, not another converter.

## Current lab v0.18.0 — unblock one import, 2026-11-16

**Unblock imported IPs…** now opens a frozen confirmation from the current import
page. Acceptance atomically retires only its current original ADD/adoption bindings,
cancels unstarted matching ADDs and seals one task. Historical/ALREADY_MANAGED,
protected exclusions and replaced/retired ownership never expand the scope. Running
or pending ADDs require their exact original claim, settlement and causal proof;
unknown results are never replayed. Owner/Administrator cancellation stops remaining
removals without rearming policy or revoking independent coalesced requests.
Queue groups internal batches under one verified-progress card; task details page
100 targets and import links retain receipts after completion. Rolling limits32/16,
seven-day parent/15m children, capacity128 roots/1m members; see
[Unblock Imported IPs](manual/import-unblocking.md).

Optional storage requires explicit idle initialization; startup/GET never create
it and old writers refuse it. Default flag remainsfalse; known lab API/Web now
have`FTD_SHUN_IMPORT_UNBLOCKS_ENABLED=true`. Main original DB/overlays remain, with
an exclusive private pre-profile SQLite backup and two new empty tables. No task
was submitted for the original import. Main stays verifiedv6, deferredv7 off.

Broad Python4137 passed/one obsolete old-writer simulation failed/four optional
skips923.72s; simulation corrected to omit both later capability arguments.
Final regression152 passed100.48s plus four deferred-capture cases1.42s; earlier
237 affected121.26s and116 Browser/Node cases227.75s pass. Full100000-target test
retains complete scope/100 displayed rows/32 queued, confirmation15.381s on this
host; no device throughput claim. Added actual concurrent consent, expiry during
claim rollback, lost-reply same-body/key retry, cancellation while RUNNING, shared
Protected requester preservation, short-retention/malformed-proof rollback and
v7 causal-read tests. Browser covers frozen modal/progress/focus/mobile boundaries.
Ruff/compileall/JS/diff/package/build/footer/50 templates/71 routes/cache checks pass.
No second clean full suite, Rust rerun or live authenticated-browser claim.

Separate verified-profile acceptance used only198.51.100.184–185 with fresh actor/
keys. Two ADDs VERIFIED in one23.628s session; cleanup root
`cb3c6160-c7ab-4f5a-9b1e-c0be22246fdf` retired both, replay returned its original
receipt, and two removals VERIFIED in one30.289s SSH visit. Restart/complete read
kept both absent/retired, exactly four verified jobs and all32425 original device/
IP/interface keys. Test API exited0; private DB/volumes/evidence retained. This
normal path used accepted image8e836c45d568/source1e9c9dcc56fc before the final
SQL-only proof-retention fix; final-source regression covers that fix. Consumed
fixture authority is not reusable. No additional FPR acceptance or large cleanup
is implied.

Final API/Web replaced16:49:20Z:0.18.0/source6ee6b8ea7e05, image
`sha256:f8300214593eb57bbafffb2a83a5da3ab37c0331b5caa83d22a5d9a8cb537582`.
API`7b2e301d3302f1ff064ef20a6d9c242c692f72799cb5d0b3c3fb146ca86952cc`,
Web`5f1747e81d8c80373b68f2ec9f944aa829d26f37c4023d4a739763f6440076e5`.
Five other service IDs/images/start times, private hashes/CA/Cymru unchanged.
All27 original authority hashes/audit prefix/jobs including26 reviewed unknowns/
32425 observations/drafts/confirmed roots retained; only two empty cleanup hashes
added. Integrityok/read16:49:46Z/errornone/epoch5123 IDLE. Actual readonly original
import review32424 owned pairs/capabilitytrue/taskcount0; Web200/12 anonymous401/
34 assets/TLS/spoofed-auth rejection pass. Old image tags/private backup retained;
never run an old writer against this new schema or restore an archive over newer
accepted tasks. Evidence`/tmp/ftd-import-unblocks-20261116`. No secret/trust/network
change or GitHub release/tag. Reload old tabs. Wider cancellation/failure/scale
acceptance and persistent deferred cutover remain separate; whole-managed cleanup
is still later work.

## Current Web v0.17.0 — shared typography and local help, 2026-11-16

Web-only refinement: shared relative type/weight tokens cover headings, prose,
controls, pagination, fields, timestamps and badges. IP/status labels stay intact;
compact rows and100-row bounds remain. A shared question-mark component beside
page/section/field headings opens explanatory content in one local native dialog.
Close/Escape/backdrop dismissal restores focus, including a replaced live trigger;
inside drags do not dismiss. Help performs no request/action and persists no open
layout. Native disclosures remain readable without JavaScript. Critical warnings,
IP data and action consent stay visible/separate; editor/history state is retained.
An IP frame defers its read-only refresh while help is open, then captures restored
focus after native close handlers settle. See manual/operator-workspace.md.

Full Python4113 passed/four optional skips872.59s; focused155 pass34.85s. Final
Browser/Node115 passed242.01s; final focused6 pass33.23s/71 skipped. Cases cover
seven main surfaces at1440/375px in light/dark themes, computed control/field sizes,
keyboard focus, source replacement, nested IP/help frames, backdrop/drag and native
no-JavaScript fallback. Earlier browser runs exposed focus-order and compact-row
regressions; both fixed before clean final coverage. An isolated subset also lacked
its preceding legacy fixture setup; that harness failure is retained, not a product
result. Ruff/compileall/JS/diff pass. No agent changes or new Rust run.

Only Web replaced14:03:27Z:0.17.0/sourcec6ebed591e01, image
`sha256:43728f0650bdc321a2265f653b2781fa4374ac2272ec4c246da5725ca5eaa513`,
container`c89c0a756a9ca9b20f88d0b7d00d849743bb9fbcdb925a6aeb9f43e272100fa7`.
Old Web exited0; API0.16.0 and five other services retain exact IDs/images/start
times. Settings/private environment hashes/CA/Cymru unchanged. Integrityok/27
authority hashes/original audit prefix/all jobs including26 unknowns/32425 observed
rows/drafts/confirmed roots match. Latest read14:01:47Z/errornone/epoch5090 IDLE.
Package/source/footer/48 templates/67 Web routes/actual readonly API/cache/Web200/
eleven anonymous401/34 served assets and TLS/auth-header checks pass. Browser
fixtures are synthetic; no live authenticated-browser or new device-write acceptance
claimed. No API/agent restart, schema/profile/gate/policy/control/recovery submission,
credential/trust/network change or GitHub release/tag. Main stays v6/v7 off.
Rollback`ftd-shun-web:lab-pre-help-20261116` retains0.16.0. Exact logs/images/checks/
screenshots under`/tmp/ftd-ui-help-20261116`. Reload existing tabs. Next functional
slice remains confirmed whole-import unblocking with rolling urgent work/progress;
this design delivery does not implement that action.

## Current lab v0.16.0 — current import addresses, 2026-11-16

Read-only import ownership is now delivered before whole-import cleanup. Readable
import labels link Managed/IP views and receipts to complete current counts and
100-row pages. Original addition/adoption bindings must still own enabled current
maintenance; ALREADY_MANAGED, protected exclusions, retired and replaced rules are
separate. Retained manifest validation, revision-bound pagination, explicit reload,
unresolved indicators and presented-IP cache reads add no execution authority.
Existing per-IP unblock reviews remain available; whole-import confirmation,
retirement/cancellation worker, rolling removal and progress remain next. No new
schema/profile/gate/agent/provider work. See manual/import-ownership.md.

Broad Python4112 passed/one obsolete exact-route assertion failed/four optional
skips876.25s. Corrected that catalog and checked both new GETs refuse an unprepared
profile without initialization; final affected64 passed24.24s plus final opt-in
case1 passed0.54s. No second clean full run claimed. Browser/Node112 passed225.99s;
final wording/mobile case plus parent2 passed7.18s (72 skipped).100000-pair actual
preparation/confirmation/projection test verifies complete counts/final100 rows,
not device throughput. Ruff/compileall/JS/diff pass. No agent change/Rust rerun.

API/Web-only rollout13:29:07Z: version/source0.16.0/21a53698bbb3, shared image
`sha256:282da1874073753db2b81d81856d7bda0bf29f82952d4b2805d6c5db494d9fb7`.
API container `dacc17807ec59de89fe52e7e401b1a0314839dc0096d76238397a0131acbeebe`;
Web `81e3f3bf477f2b71a1b0863d7e33d4f0645154d5ebdbe9536cc4858e7b6d3240`.
Original writers exited0/no RUNNING/epoch5083 IDLE before replacement. Five other
service IDs/images/start times, effective Settings/private hashes/CA/Cymru unchanged.
Integrityok/27 authority hashes/original audit prefix/all jobs including26 unknowns/
32425 observations/drafts/confirmed roots match. New epoch5084 IDLE, fresh read
13:29:33Z/errornone. Actual UDS ownership/labels200: original32425-member import
has32424 current owned/observed pairs,100 returned rows/325 pages. Package/source/
footer/47 templates/67 Web routes/cache/Web200/eleven anonymous401/33 assets and
TLS/auth redirect/header checks pass. Synthetic/read-only rendering is not a live
authenticated-browser or device-write acceptance claim. Main remains v6/v7 off;
no new policy/control/recovery/device mutation, credential/trust/network change or
GitHub release/tag. Rollback tags `ftd-shun-{api,web}:lab-pre-import-ownership-20261116`;
exact checks/logs/images retained under `/tmp/ftd-import-ownership-20261116`.

Last updated: 2026-11-16

The [System Architecture and Data Formats](manual/system-architecture.md)
manual now maps the current browser/authentication/API/agent/device topology,
the separate observation-feed/IPFire/Cymru path, physical stores and concrete
payload formats. Deployed v6 is distinguished from prepared deferred-v7/journal
options. The current deployment is recorded below.

## v0.15.2 lifecycle acceptance — 2026-11-16; artifacts unchanged

Passed184 affected Python tests156.32s, then the existing0.15.2 image and guarded
agent passed the bounded [deferred lifecycle matrix](manual/deferred-confirmation.md#bounded-lifecycle-acceptance--2026-11-16)
on the desk FPR with only198.51.100.181–183 in a fresh separate DB/socket scope.
Import pause prevents ADD while monitoring continues. Resume and both later pauses
still allow pending confirmation. Restoration pause preserves a deliberate fixture
absence after stopped-API typed removal, while a new import proceeds. Cancellation
after the first stage ACK retains .182 applied and stops .183 before dispatch;
the report settles RETAINED_APPLIED1/STOPPED_UNSENT1/attention0.

Following normal pair backoff and an ordinary refresh, .181 restoration succeeds.
Protection enabled at its committed pending handoff retires maintenance and
automatically unblocks it with both ADD categories paused. After protection is
disabled, remaining .182 cleanup verifies; Resume both and a real API restart/read
do not revive any of the three rules. Final fixture state: all absent/retired,
protection disabled, executor15 IDLE, three OBSERVED_PRESENT ADDs, one unstarted
CANCELLED ADD and two VERIFIED REMOVE jobs.15 tracked cycles all completed, exactly
three ADD commands; two queued removals plus one independently labelled typed
disappearance REMOVE. Final32,425 observed device/IP/interface keys exactly match
the untouched original main snapshot. No timer/backoff/gate was shortened.

Private committed-boundary callbacks issue existing real API control/protection/
cancellation requests, never synthesize RPC/results or replace guards. Their only
scope is this separate disposable test profile; they are not product switches.
Both test writers finally exited0. Keep evidence/private requests/consumed keys and
separate volumes at `/tmp/ftd-lifecycle-20261116`; never replay their authority.
Harness startup-observation/field-name corrections were private, with no product
failure or source edit. No new full Python/Rust/browser run is claimed.

Exact original main images/containers restored; API/Web remain0.15.2/source
`11265edf0bf7`, v6 and all approved flags/settings unchanged. Four other service
start identities/Cymru/CA/private environment hashes remain exact. Integrityok,
27 authority fingerprints/original audit prefix/all job counts including26 unknowns/
32425 observations match; fresh read11:51:13Z/errornone/executor5065 IDLE.
Package/build/footer/45 templates/66 routes/readonly API/cache/Web200/ten anonymous401/
33 served assets pass. No main policy/control/recovery submission, product artifact,
schema, secret/trust/network change or release/tag. Version stays0.15.2 because
this increment records acceptance of unchanged code. Next functional work is
per-import currently owned-target cleanup; wider scale/multi-device acceptance and
deliberate persistent main-v7 selection remain separate decisions.

## v0.15.2 lab — expiry audit and before-checkpoint recovery, 2026-11-16

Closed the known ordinary-expiry audit gap: original RUNNING outcomes become
UNVERIFIED with their device/owner/epoch attribution, including revoked requesters.
The held timestamp follows terminal audit; a backwards clock or audit failure
rolls back the whole transaction. No successor/replay/renewed permission or inferred
success. The existing explicit offline v7 procedure can now inspect newly generated
before-checkpoint interruptions when its other guards hold. Historical unscoped
audit remains refused. No schema/wire/agent change; main deferred-v7 stays off.

Full Python4100 passed/four optional skips823.98s, one existing testclient deprecation
warning. Final focused93 passed21.47s. Cases include real scheduler restart without
checkpoint/last ACK, revoked/expired requesters,1/16/17/64-claim verified prefixes,
manual removal audit, advancing/backwards clocks and terminal/hold audit rollback.
The old terminal-attribution failure was reproduced before fixing it. An earlier
full run was interrupted after373 passes to add the moving-clock fix; the final
whole suite was then repeated clean. Ruff/compileall/diff, configured nonexecuting
v6/v7 API and actual agent preflights pass. No new Rust/browser suite: source does
not change the agent or frontend behavior.

Actual FPR acceptance used only198.51.100.180 in a fresh separate DB/sockets. The
real API exited86 after its first stage ACK, before any checkpoint or END. Agent
closed that SSH session. Natural deadline11:06:19.947Z was not edited; restarting
API classified the original job unknown and kept epoch2 ATTENTION11:06:53.576Z.
No new SSH/ADD ran during the hold. Both test writers stopped exit0 before real
CLI classification/reconciliation with two checked backups and fresh decisions.
The already-unknown result remained unchanged; complete read11:08:44Z found the
address without another ADD or fabricated completion. Fresh cleanup request
`9dc4c471-2236-4547-89fb-b8a699c51d92` returned REMOVE VERIFIED; fixture absent,
maintenance retired, executor4 IDLE11:09:30Z. Four SSH visits/one ADD/one REMOVE.
Test writers finally exited0; retained separate volumes/keys are historical evidence.

API/Web-only rollout11:16:44Z: version0.15.2/source`11265edf0bf7`, image
`sha256:d1a9f5f2d01e85a0c9fce2b9c03c98ea8de9630a01740f0e57daeccf69151dc5`.
Web `8e24c92d47abd4f56bec21c905e59e2357d428442137fbc3d1198c54bd1354c9`;
API `4558d7d7df90e6817e73680bd32cda804de3aaaa274c368ca921411d95224740`.
Main agent retained its container/image and was restored after the isolated test;
the final two-service rollout did not restart it or the other four services.
Main27 authority fingerprints/original audit prefix/all jobs including26 unknowns/
32425 observations match before the experiment and after delivery; integrityok,
fresh read11:17:10Z/errornone. Effective Settings, CA, scoped secrets and approved
Cymru remain unchanged. Package/build/footer/45 templates/66 routes/actual readonly
cache/Web200/ten anonymous401/33 assets pass. No main policy/control/recovery or
device-mutation request, trust/network/profile change or release/tag publication.
Evidence `/tmp/ftd-expiry-audit-20261116`, including exact images, consumed test
requests/decisions and private comparisons. Rollback API/Web tags:
`ftd-shun-{api,web}:lab-pre-expiry-audit-20261116`. Never restore the test DB onto main.
Next: bounded v7 pause/protection/cancellation lifecycle acceptance, then the planned
per-import owned-target cleanup. See [Interrupted Import Recovery](manual/interrupted-v7-recovery.md).

## Previous v0.15.1 lab — service isolation and browser policy, 2026-11-16

Removed common `env_file` injection. The private `.env` remains the configuration
source, with explicit service mappings: Authelia alone receives its own secrets;
SSH credentials remain agent-only. Public settings/optional overlays retain their
previous semantics. Effective API/Web Settings and all retained environment values
match the previous deployment. Environment protection remains enabled in API/agent.

Web/application edge now serve restrictive CSP, framing/MIME/referrer/permission
headers; the exact sign-in origin is allowed for expired-session form redirects.
Native IP/action dialogs and live refresh still work. Authelia retains its own CSP.
Caddy error routes preserve status and headers without exposing connection details.
HTTPS-only HSTS is one day on the lab, one year in the production example, without
preload/subdomain coverage. See [Service and Browser Security](manual/service-security.md).

Affected Python290 pass74.66s; final security/Compose24 pass1.59s. Chromium72
scenarios+38 presentation checks+parent111 pass206.41s with CSP enforced throughout.
Initial inline-style fixture failure was corrected using same-origin CSS; the full
browser suite then repeated clean. Ruff/compileall/JS/diff, final production/lab
Caddy validation and synthetic upstream-dial502 checks pass. Actual configured
nonexecuting API/agent preflights, package/build/footer/45 templates/66 routes,
readonly API/cache render/Web200/ten anonymous401/33 served assets pass. Real
CA-verified HTTPS gives Auth200/application302 and HSTS on both, preserves separate
CSPs, and rejects spoofed Remote-* identity. API-style anonymous401 is expected;
the redirect check explicitly sends browser `Accept: text/html`. No new full
Python/Rust suite or authenticated live-browser login is claimed.

Five services recreated10:38:29–30Z; API/Web0.15.1/source `a1a452bfea13`, image
`sha256:ee688144ceb9961cd9127c6be761f7a93306ca1bb21beff671da77cb207fc2d6`.
Web `66870a1a3383cdb7ff64ae1a919dacf4ca1ca85150391822f777b67ee5caeba4`;
API `d37de82e7328fb4c05259e2fe2eef240029d22738eef09f92d206adfb21edabc`.
Agent/Caddy/Authelia retain previous images, now containers
`ffe8a8f7ed286f32d147b219a2e8fef2c3f31605bfdc627b5bc78e764826929e`,
`793265de7a8f075b94b201abc9696c77895b5cc75611698a2b8a77fd73b28f15`,
`2890c23b85b02110fc43ccd01fa2f203bfedc764c8050c9e411334b55806151d`.
Both metadata services retain exact images/container/start identities and Cymru.
Secret values/private-CA root match byte-for-byte; only Authelia has AUTHELIA_*
secrets. Restarting its memory-backed sessions may require signing in again.

Old API/Web exited0, no RUNNING jobs/executor5052 IDLE before replacement.
Integrityok/27 authority fingerprints/original audit prefix/all job counts including
26 unknowns/32425 observations are unchanged. Fresh read10:38:57Z/errornone,
executor5053 IDLE. No device mutation/policy/control/recovery request was submitted.
Original v6 DB, credentials, CA/trust, network topology and feature selection remain;
no v7 activation. Evidence `/tmp/ftd-service-isolation-20261116`, including exact
seven-service identities and private hash comparisons. Rollback images:
`ftd-shun-{web,api,agent,caddy,authelia}:lab-pre-service-isolation-20261116`.
Rollback must retain scoped environments and current data, not reintroduce the
common secret-bearing `env_file`. Next: before-checkpoint lease-expiry audit gap/
remaining v7 lifecycle acceptance, then per-import cleanup. No release/tag published.

## Previous v0.15.0 lab — deployment IP protection and regression checks, 2026-11-16

`FTD_SHUN_ENV_PROTECTED_NETWORKS` accepts up to64 canonical IPv4 addresses/CIDRs.
API preview/admission/discovery/claim/pre-send checks and the agent's final typed
ADD guard enforce it. Configured ranges are read-only in Protected IPs; import
reviews explain `.env` exclusions. Complete reads retire matching maintenance in
bounded batches and normal priority queueing performs verified unblocking.
Distinct committed detection/result logs retain the system actor; email/Teams
remain planned. See manual/environment-protection.md. Exact-IP policy stays UI-owned.
No schema/wire migration or v7 activation; original v6 and pause/uncertainty guards remain.

Also fixed missing `refresh.devices` rendering, dev-extra DNS dependency and the
paging assertion to count the actual observations table. Added SHA-pinned GitHub
Python/Rust checks (not a hosted CI run) and replaced the obsolete README overview.
Full clean-install Python4059 pass/four optional skips780.55s, one existing testclient
deprecation warning. Rust112+9+4 pass/one ignored; Clippy/fmt pass. Chromium72
scenarios+38 presentation checks+parent111 pass205.65s. Clean `.[dev]` collection4063,
clean focused66 and offline157 pass. Ruff/compileall/JS/diff and nonexecuting API/
agent config checks, package/build/footer/45 templates/66 routes/readonly cache
preflight pass. Initial full run4047 pass/12 fail retained: eleven raw offline
connections lacked the new function; one counted unrelated table rows. Fixed and
repeated the whole suite clean. No new authenticated live-browser claim.

Known lab rollout09:33:46Z: API/Web version0.15.0/source `8c41cf42152a`, image
`sha256:d9fd1e9bff501f63b49e7748d38655d9633a107ed9624864fb8b8a1d49b3907e`.
API container `376cd1983db86f78c84b460d7dc49632ba5ec75fb59434b3947220ee4c075fd1`;
Web `9f0a503235a22e0f86b663ccd6c1dd15e798745225ad9647240f2d9d7c10b6c0`.
Agent image `sha256:655a77d6db9acd57ba631bbc417336ed8b0eb5d71763f04a18b7304f23d4b169`,
container `6ed729515446eae0be292ad33472e26a8adb648b585d0f15cd85dba6f5928998`.
Feed/worker/Caddy/Authelia exact identities/start times unchanged; approved Cymru retained.
API/Web original processes exited0; archive proved no RUNNING jobs/all executors IDLE.
Private checked archive: `/var/lib/ftd-shun-manager/backups/environment-protection-20261116-before.db`.

Enabled eight announced private/loopback/link-local/special-use guard ranges in
private `.env`, changing only that key. The sole existing match10.10.10.10 on device1
was retired09:34:02Z; fresh system request `452638a8-8131-486a-a1c2-d18ba361b43c`
queued one REMOVE job `cc2c17da-f4d5-446c-8e58-463c7f6ce80c`, VERIFIED09:34:22Z.
Complete read09:34:28Z confirmed absence.32,427 other managed rows, original
protection/import authority and all26 unknown job/attempt records stayed byte-identical;
original audit prefix retained.32425 observations, attention0/errornone/integrityok,
executor5040 IDLE. This is real automatic unblock acceptance, not a new ADD or
throughput benchmark. Live Web200/ten anonymous401/33 served assets and actual
readonly rule rendering pass. Evidence `/tmp/ftd-env-protection-20261116`.
Rollback tags `ftd-shun-{web,api,agent}:lab-pre-environment-protection-20261116`;
never restore the old DB/authority to undo this update. Retired maintenance stays
retired; change `.env` and create fresh policy intentionally if blocking is wanted.

Next: isolate per-service environment/secrets and add tested HTTP headers, then
close the before-checkpoint lease-expiry audit gap and remaining v7 lifecycle
acceptance before deliberate cutover. Per-import unblocking remains next functional
cleanup; SMTP/Teams delivery remains lower priority. No GitHub release/tag published.

## Next delivery priorities — operator alignment, 2026-11-12

Return to bulk-import/session throughput and deferred confirmation/recovery lab
acceptance, then integrated lifecycle checks, per-import unblocking and release
setup. **Unblock imported IPs…** is now an approved planned feature: review and
remove only targets still maintained by that import, cancel their unstarted work
and stop their restoration. Historical membership or a duplicate ALREADY_MANAGED
entry does not confer current ownership. Show the import label/link from IP and
Managed views; preserve unrelated policy, unmanaged shuns and Protected IPs.
This is not implemented. Whole-managed cleanup (previously called Emergency
Purge) is a lower-priority bulk-action follow-up. See working-version-plan.md §8.
Team Cymru is now enabled as the optional supplemental metadata source described
below: bounded background batches/cache for missing IPFire ASN/network information,
distinct attribution and no page-triggered queries. Local IPFire remains primary.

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

Web replaced at18:36:54.633688481Z, source/version `4cae577c1233`/0.14.2.
Image `sha256:37f82fbb246eccbea80ececb471725690d69849c11278aaa514e04350009ab66`;
container `26858d00f95edc89477c97e596b5af22889c0fe39c75d76eab8a17ff93408ad3`.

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

## Source v0.14.0 — explicit interrupted-v7 offline recovery

Added a separate two-step offline procedure when a bounded managed-v7 ADD visit
lacks usable completion proof. Classification changes only original unfinished
ADD claims to UNVERIFIED, retains known outcomes/audit and keeps ATTENTION.
A fresh whole-DB reconciliation review can release that original epoch while
retaining unknown results and policy. No ADD/END/SSH is replayed. Normal scheduling
requires a complete device read starting after the decision before new work.
Current import/restoration pauses, protection and retirement remain effective.

The explicit optional profile retains immutable classification and compact-v7
receipt markers, exact job/attempt hashes, original audit and key reservations.
Old writers refuse it. No startup/GET initialization, legacy converter, online
fence release or agent/wire change. Scope:1–64 managed ADD claims, at most16
unfinished, no queued/awaiting/foreign unknown/captured cleanup work. The report
distinguishes classification from reconciliation and does not offer the v6 host
helper. See [Offline v7 Recovery](manual/interrupted-v7-recovery.md).

Full Python4025 pass/two obsolete test expectations failed/four optional skips
in748.06s. Corrected the removed Managed form expectation and the old-writer
simulator's positional flag slicing. Final affected109 pass17.41s, focused255
pass126.74s/four skips; read-only Queue Chromium subcase+parent2 pass4.87s.
Late tests include missing final stage ACK, recorded failure after last renewal,
old-writer rejection and unclassified ATTENTION guidance. Ruff/compileall/diff
pass. No clean second full Python, new Rust or authenticated live-browser claimed.

Actual separate-profile FPR acceptance imported only198.51.100.179, intentionally
lost process-local completion proof after a settled ADD, retained the hold, then
used the real CLI with two checked backups/fresh keys. Original ADD stayed
UNVERIFIED, next causal read found presence, attention0/reviewed history1,
no repeated ADD or fabricated completion/creation. Fresh cleanup REMOVE VERIFIED,
policy retired/fixture absent/test executor IDLE. Four SSH visits/one ADD/one
REMOVE. Original writers exited0 before test, test writers exited0 before return.
Original API/agent/Web containers/images restarted18:02:36Z; main remains v6,
API/feed0.13.0/Web0.13.1/worker0.11.0. No main profile/authority/credential/trust/
network change. Feed/worker/Caddy/Authelia exact start identities unchanged.
Read18:02:58Z/errornone/32426 observed/26 historical unknowns, integrityok/original
authority hashes/audit prefix unchanged; fixture/authority/new profile absent.
Web200/ten anonymous401/33 assets/package/footer/build match.

Execution acceptance image `ed543e34e527...`/source2945b163eae0/version0.14.0.
Final source artifact `888cd8e588ba...`/source1cc51cc4a1ad differs only by the
read-only unclassified-ATTENTION guidance correction; final affected tests and
actual recovered-profile preflight/package/build/footer/44 templates pass.
Neither image replaced a main service. Evidence `/tmp/ftd-pending-offline-20261113`
and `/tmp/ftd-fpr-offline-20261113`, including checked before copies, original
failures/final passes and retained separate volumes/consumed requests. Next
broader live-interruption/lifecycle checks and deliberate fresh-store v7 cutover;
per-import unblocking remains the next functional cleanup feature.

Known next recovery gap: a before-checkpoint restart can reach ordinary lease
expiry, whose global-queue finishing path does not retain per-device terminal
attribution. This new fallback deliberately refuses that incomplete audit.
Extend the real expiry path/evidence contract and test it before claiming general
active-session recovery or persistent cutover; do not invent/backdate audit.

## Current Web v0.13.1 — direct Managed actions and real restart acceptance

Removed the current Managed overview's duplicate bottom retirement/ready/ordered
forms, their Actions shortcut menu and unused navigation handlers/styles. Keep
pagination, imports, independent pauses, row actions and the IP workspace's
Stop restoring/Unblock/Unblock everywhere. Existing direct review routes, frozen
consent, automatic pre-consent mode selection and execution guards remain intact.

Python affected192 pass37.45s. All71 Chromium scenarios +38 Node cases pass in
two bounded ordered partitions, both exit0:74 accounting80.58s/37 accounting88.10s
(parent counted twice). An initial selective browser run omitted prerequisite
legacy fixture setup; the complete partitions pass. Ruff/compileall/JS/diff,
installed package/build/footer/44 templates and actual readonly API/cache checks
pass. No full Python/new Rust or authenticated live-browser run claimed.

The next planned acceptance also passed on a fresh isolated deferred profile:
one ADD of198.51.100.178, API exit86 after actual settled END/before handoff,
agent hard exit137/restart with byte-identical committed receipt, then automatic
original expired-lease recovery and causal OBSERVED_PRESENT without another ADD.
Fresh reviewed REMOVE finished VERIFIED; test authority retired/address absent/
executor IDLE/no unknowns. Four actual SSH visits performed one ADD/one REMOVE.
Original API/Web/agent were drained before the experiment; its writers exited0
before the same original v6 API/agent containers/images were restarted16:22:38Z.
No main v7 activation, original-authority rewrite or secret/trust/network change.

Only Web's image changed on return:84de72414c43..., container22d3f93d6253...,
started16:22:39Z, version0.13.1/source10373155bd99. Main API/feed0.13.0 and agentv6
images remain; feed/worker/Caddy/Authelia container/image/start identities unchanged.
At16:23:00Z fresh original read/errornone/32426 observations/26 historical unknowns,
original authority hashes/audit prefix unchanged, integrityok. Test address and
test authority absent from original DB. Live Web200/ten anonymous401/33 assets
and package/footer/build pass. Reload old tabs; ephemeral reviews must be reopened.

UI evidence `/tmp/ftd-managed-actions-20261113`; restart acceptance evidence
`/tmp/ftd-fpr-journal-20261113`, including retained separate volumes/journal/requests.
Web rollback `ftd-shun-web:lab-pre-managed-actions-20261113` (0.13.0), no DB restore.
Completed-session restart is accepted; interrupted/missing-proof/general held
recovery and broader lifecycle checks remain before persistent deferred cutover.
Per-import unblocking remains the next functional cleanup increment.

## Previous API/Web/feed v0.13.0 — clearer workspace and reusable storage

Mobile keeps the full product wordmark. A thin loading line leaves the logo
visible; consistent initially closed About disclosures keep explanations nearby.
IP pages/frames show all available cached information immediately, including
separate Cymru routing details, without starting a provider query.

History now presents changes, decisions and failures instead of lease and
intermediate queue bookkeeping. Original technical evidence is retained; a
successfully completed empty ordinary visit reclaims only its own temporary
claim in the original checked release transaction. Failed/uncertain/mutating
visits and deferred-confirmation profiles preserve their original audit.
The compatible observation-only feed was deployed first to keep metadata
cursors stable. Existing historical audit was not bulk-deleted.

Draft limits now mean four active unconfirmed reviews per owner/sixteen overall.
New saves and daily maintenance reclaim expired, cancelled and confirmed reports,
preserving live reviews and independent accepted imports/policy/jobs/receipts.
Failed saves roll their cleanup back. No schema, gate or protocol changed.

Broad Python:3996 passed/four obsolete test expectations failed/four skipped
in718.56s; the four expectations were corrected and the final affected307 tests
pass86.88s. New focused188 pass24.34s. All71 Chromium scenarios and38 Node
presentation cases pass in two bounded partitions, both exit0 (74+37 accounting
repeats the parent wrapper). One native-navigation test readiness race was fixed
without weakening CSRF checks. Ruff/compileall/JS/diff pass. No clean second full
Python, new Rust or actual authenticated live-browser run is claimed.

Candidate0.13.0/source `b821144eec46`, image `db9119b07c0e...`, was validated on
a consistent retained copy of the actual DB:31 non-draft table fingerprints,
four accepted import roots,26 original unknowns and audit remain intact after
reclaiming six closed preparations. Quiet-release and configured v6 construction
also pass on the copy, without a device connection.

Feed replaced15:21:27Z, then original API/Web exited0 before their replacement
at15:22:07Z. New API container `f8844ef3ebcc...`, Web `7e61dffc77c2...`, feed
`8a6d506dfbbd...` share the candidate image. Agent/metadata worker/Caddy/Authelia
retain exact container/image/start identities. Main stays verified v6/deferred
false; approved worker0.11.0/Cymru behavior remains. No new ADD/REMOVE, policy,
control or recovery request, credentials/trust/network change was made.

Actual ordinary FPR visit4282 completed with zero mutation steps, returned IDLE
and retained no new lease audit pair. Read15:22:29Z/errornone,32426 observations,
six closed reports reclaimed/four confirmed roots retained, unchanged authority
fingerprints/original audit prefix/all26 unknowns, integrityok. Live Web200/ten
anonymous401/all33 served asset hashes/package/build/footer match. Reload tabs.
Evidence `/tmp/ftd-workspace-history-20261113` retains the consistent before DB,
test failures/final passes and exact rollout identities. Rollback images:
`ftd-shun-api:lab-pre-history-20261113`,
`ftd-shun-web:lab-pre-workspace-20261113`,
`ftd-shun-ip-context:lab-pre-quiet-feed-20261113`; restore the previous API before
the previous feed, retaining current data. Deferred-v7/journal remains prepared
only; recovery/lifecycle acceptance and per-import cleanup remain next.

## Previous Web v0.12.1 — terminal/banana branding

The operator-supplied visual proposal is now adapted into a compact header,
favicon/touch icon, README banner and navy/teal light/dark workspace. State/error/
protection colors keep their existing meanings. Small decorative empty-list art
keeps live HTML labels and fixed dimensions; no success/outage is inferred from
an illustration. Editable SVGs and supplied exports are retained under
`static/branding`; the invalid dark-logo color and outdated slogan were corrected
and affected PNGs regenerated. No external font or resource was added.

Source-build identity now includes served PNG/ICO bytes as well as SVG/CSS/JS.
Installed package/build/footer agree on0.12.1/source `942f033744fe`;44 templates,
66 routes and25 branding assets validate. Python209 pass63.09s; all71 Chromium
scenarios and38 Node presentation tests pass in two bounded partitions (both
exit0). Desktop/mobile/light/dark screenshots inspected; compact rows, visible
actions and existing table-start limit retained. Ruff/compileall/JS/diff pass.
No full Python/Rust or actual authenticated live-browser acceptance claimed.

Only Web was replaced at14:31:38Z: image `fdc616b10a4d...`, container
`16f7c1296243...`. API/agent/feed/worker/Caddy/Authelia keep exact prior
container/image/start identities. No profile/gate/policy/job/device or secret/
trust/network change was submitted. Live health200, ten anonymous401, all33
served JS/CSS/branding assets and footer/build match. At14:32:19Z core integrity
ok, executor4269 IDLE,32426 observed,26 retained raw unknowns, read14:29:29Z/
errornone. Main remains verified v6/API0.2.0; worker0.11.0/Cymru unchanged.

Reload existing tabs. Web-only rollback image:
`ftd-shun-web:lab-pre-branding-20261113` (0.11.0); retained data/cache need no
restore. Evidence `/tmp/ftd-branding-20261113`. See
[Workspace](manual/operator-workspace.md) and
[Branding Assets](../static/branding/README.md). Deferred recovery/FPR acceptance
and per-import cleanup priorities remain unchanged.

## Previous source v0.12.0 — agent-owned pending journal across restart

Completed deferred-v7 session receipts can now persist in an optional, separate
agent-only directory. Atomic synchronized replacement, strict bounded format/
checksum, owner-only files, exclusive process locking and durable eviction keep
the existing4096-key bounds and exact completion ordering. Active/prepared and
read-only records stay process-local. Corrupt committed evidence refuses startup;
storage failure publishes no pending completion and never retries a command.
The preflight reads without initialization/repair. The optional storage-only
Compose overlay grants no API/Web access and does not select v7 or initialize
core storage. Defaults and all existing API/schema/wire/authority checks remain.

Rust110 unit +9 configuration +4 shutdown tests pass (one cfg(test)-only child
fixture is normally ignored). Clippy/locked release/fmt pass. Affected Python249
pass58.02s, including four real-agent/Python cases: completed, missing, foreign
and corrupt proof. The actual production binary was killed/restarted; only exact
persisted proof permits the existing original-lease handoff to awaiting
confirmation. No SSH/ADD, observed presence or creation attribution is invented.
Ruff/compileall/diff, networkless non-root candidate preflight and installed
package/build/footer/43 templates pass. No full Python/browser suite or FPR
restart acceptance is claimed for this increment.

Candidate application `4141eb12437c...`, agent `27648ffcb2f2...`; application
source `2059b6eb3301`, version0.12.0. These are local candidate images, not a
release/tag or deployed update. Main remains API0.2.0/v6, Web/worker0.11.0 with
the same containers/images/start times; no lab policy/job/control/device or
credentials/trust/network change was submitted. Remaining work: bounded real-FPR
restart/lifecycle acceptance and recovery when completion proof genuinely does
not exist, then persistent deferred cutover and per-import unblocking. See
[Agent Pending Journal](manual/agent-pending-journal.md). Evidence:
`/tmp/ftd-agent-journal-20261113`.

## Previous source v0.11.1 — deferred checkpoint/handoff SQLite contention

The existing bounded SQL-only retry helper now also handles the deferred pre-END
checkpoint and settled pending handoff. Short numeric SQLITE_BUSY errors retry
only after proved rollback, with fresh original lease/ACK/profile checks. The
whole handoff/state/lease release commits together; queue memory changes after
commit. No agent call or SSH session repeats. Exhausted/non-BUSY/expired/changed
cases keep ordinary uncertainty handling. No schema, wire, agent or gate change.

Full Python3982 pass741.80s, focused163 pass67.27s/new20 pass15.08s; source checks,
candidate package/build/footer/43 templates and API/agent v7 preflights pass.
Isolated FPR acceptance imported exactly198.51.100.176–177 using fresh authority.
Two actual competing SQLite writer locks were injected in a private test-only
bootstrap; both phases recovered on attempt2. One19.712s SSH visit sent two ADDs
and one END_PENDING, with one initial full read. The next automatic causal read
confirmed both; no repeated ADD. Both fixtures were then retired and removed with
VERIFIED outcomes. Experimental services stopped cleanly; separate evidence kept.

The same original containers/images were restored18:33:27Z: main API0.2.0/v6 and
Web0.11.0, metadata services unchanged. At18:34:19Z: fresh read18:33:47Z, no error/
unresolved attention, original import32425 complete,32426 observed, fixtures absent.
Integrity/nine original fingerprints/all26 unknowns match; executor3925 IDLE.
Live Web health/auth/assets/package/footer/cache checks pass. Source0.11.1/build
`5c063b112756`, candidate `18f491778b00...`; persistent v7 cutover is not claimed.
General held/missing-journal recovery remains; per-import unblocking is still
planned. See [Storage Retry](manual/result-storage-retry.md). Private evidence:
`/tmp/ftd-pending-storage-20261112`.

## Current Web/worker v0.11.0 — approved Cymru activation

The operator explicitly approved ongoing Cymru DNS gap filling and deployment of
only Web/metadata worker. The earlier approval-review rejection is resolved.
Both services run0.11.0/source `b4e13249d625`, replaced at17:45:12Z. Main API,
SSH agent and observation feed retain their original exact images/containers/
start times. The private lab flag is enabled; tracked examples stay default-off.

Initial backfill completed at17:51:37Z:3383 attempted,3380 ready/three unmapped,
no unattempted or failed lookups. Seven batches (six500/one383) respected60s
minimum intervals, including across restart. Combined cached context is ready
for32423 observations; primary IPFire values/hash remain unchanged.
A clean worker restart after1500
entries retained every result/attempt/time and the exact persisted cooldown;
normal scheduled work continued. No manual rate acceleration or cache reset.

Installed package/footer/source, live health200/ten anonymous401/six assets and
actual cached Cymru card/source/country rendering pass. Repeated reads do not
change its provider attempt. Core integrity/nine fingerprints/all26 unknowns
were unchanged immediately after rollout. Final17:52:33Z integrity/seven other
fingerprints/all26 unknowns still match. Protected-policy/IP fingerprints changed
through two audited authenticated operator edits (revision3); these legitimate
concurrent edits are retained. No queue/policy/device mutations or API/agent restart were
submitted by this delivery. Original data/import/protection/seven recovery
receipts remain. Existing tabs need a reload for the new footer/templates.

Validation is the previously completed3959 full/99 final-focused/110 browser set
below; no code change or full rerun occurred for activation. Candidate image IDs
remain the deployed image IDs. Evidence `/tmp/ftd-cymru-20261112`; rollback Web/
worker tags retained, cache/core data preserved. See [IP Context](manual/ip-context.md).

## Previous source v0.11.0 — candidate before activation approval

Implemented worker-only DNS supplementation for public active IPs missing IPFire
ASN/network names. Existing/new gaps share durable per-occurrence caching and
bounded weekly refresh/15-minute error backoff. At most500 addresses per minute,
eight DNS questions concurrently and30s per batch; ASN names deduplicate and DNS
TTL caching avoids repeated provider questions. No lookup starts from a view.

IPFire fields stay primary. Lists/cards label Cymru fields; IP/action details
show its source/time and separate routing registration country from geography.
Multiple origins remain explicit. A failed refresh preserves last useful data;
a bad supplement cannot hide valid primary data. Only the isolated worker adds
its optional metadata-cache table/dependency, never core storage or Web-read DDL.

Full Python3959 pass691.12s, final affected99 pass1.57s (includes three cases added
after full collection), Browser/Node110 pass167.14s, Ruff/compileall/JS/diff and
candidate package/build/footer/43 templates/66 routes/actual readonly API/cache
preflight pass. Real DNS probes of two public infrastructure IPs succeeded. A
temporary actual-cache copy filled two genuine misses while preserving primary
IPFire and repeated-read state; no immediate retry after simulated restart.

Source `b4e13249d625`; candidate Web `208c23580f07...`, worker `30786f1d6e82...`.
Automatic approval review rejected persistent activation/deployment, requiring
explicit approval for ongoing external DNS work. Operator question is pending.
No command was executed: live flag absent/false, no live supplemental table,
all captured container/image/start identities unchanged. Main remains Web0.10.1,
API0.2.0/agentv6 and IPFire worker0.9.0; no live backfill or FTD writes. Core
integrity/nine fingerprints/26 unknowns and primary metadata remain unchanged.
The current cache has3383 eligible gaps. See [IP Context](manual/ip-context.md).
Private evidence `/tmp/ftd-cymru-20261112`; rollback tags retained for Web/worker.

## Source v0.10.2 — deferred tail verified on the desk FPR

Fixed redundant verification of final exact16-address groups. Intermediate groups
still verify before continuing; urgent refresh/removal/protection keeps priority.
The bounded scheduling hint grants no authority. Existing verified v5/v6, pending
size16, mutation limit64 and visit budget240s remain unchanged.

An isolated prepared profile, with original writers stopped, imported exactly
198.51.100.160–175 through fresh real service authority. The real v7 SSH visit
took60.378s:16 ADDs,16 target preflights, one initial full read and a settled
pending16 tail. The next automatic causal read confirmed all16 as OBSERVED_PRESENT
without another ADD. All16 were then retired and removed with VERIFIED results;
an API restart/full read proved they stayed absent. The rate limiter correctly
refused cleanup11 until the next interval; its original frozen request/key was
retained and reused. No guard was disabled.

Experimental containers stopped exit0; separate DB/volumes and evidence remain.
Main was restored to the same v6 agent/API0.2.0/Web0.10.1 containers/images, not
switched to v7. At15:35:35Z: fresh read15:35:25Z, no error/current attention,
original import32425/32425 complete,32426 observed/Unmanaged1. Integrityok/nine
original fingerprints/all26 unknowns unchanged; epoch3878 IDLE/no RUNNING.
Web health/auth/assets pass. Metadata services and original configuration/data/
seven receipts remain. Source/build `936da7952899`, isolated app `e341cf171af0...`.

Python full3929 pass/one obsolete shared-IP link assertion failed796.44s; corrected
and final version/order10 pass1.86s. Deferred/shared176 pass120.49s; Ruff/
compileall/diff, candidate configured preflight/package/build/footer/43 templates
pass. No second clean full run, new Rust/browser suite, production/load result
or general crash-recovery acceptance claimed. Persistent cutover still needs
remaining held-epoch/lifecycle work; Team Cymru remains the next metadata slice.
See [Deferred Confirmation](manual/deferred-confirmation.md). Private evidence:
`/tmp/ftd-deferred-tail-20261112`.

## Current Web v0.10.1 — close IP details from the backdrop

Clicking the backdrop closes the IP frame through its existing history-aware
path and restores the list URL/focus. Inside/padding clicks and drags starting
inside keep it open. Frozen action confirmations are unchanged.
Web `df26509b4fc9...` / `bb0de6058fb4...`, source `46e1c68725aa`, started14:35:00Z.
All non-Web images/containers/start times and original data/gates remain unchanged.
Python19/.56s, focused Chromium overlay2/10.71s (69 skipped), source checks,
package/footer/43 templates/66 routes/actual readonly API preflight and Web200/
ten anonymous401/six assets pass. No new broad regression or device action.
Evidence `/tmp/ftd-ip-backdrop-20261112`; rollback
`ftd-shun-web:lab-pre-backdrop-20261112`. See [IP Actions](manual/ip-actions.md).

## Previous Web v0.10.0 — stable IP tiles and shareable detail frame

Shared IP presentation keeps the address/badges on a fixed first line and cached
country/ASN/operator or a placeholder on a separate reserved line. The same
bounded cache selection now covers search, protected/history, Queue and displayed
import rows as well as observations/managed policy. Whole protected lists may
read1000 unique IPs in100-key chunks within one snapshot; full parsed inputs and
hidden authority targets are not traversed.

Canonical IP links open a native GET-only frame with `/shuns/<IP>` in the address
bar. Copy/reload/Open page work; Back/Close returns to the list/query and Forward
reopens. Background refresh remains bound to its original URL. Imported IDs are
namespaced, controllers/live ownership stripped, existing action reviews stay
frozen and all original POST guards remain. Stable disclosure keys retain open
state and summary focus through live updates; bounded same-tab session storage
remembers booleans on reload, never forms or tokens. See
[Operator Workspace](manual/operator-workspace.md) and [IP Actions](manual/ip-actions.md).

Web `66f3c372de79...` / `14ae4b55611c...`, source `ec6c5836447e`/0.10.0,
started14:12:13Z. All non-Web image/container/start identities are unchanged,
including worker0.9.0/API0.2.0/agent/feed; original DB/overlays/gates/import/seven
receipts remain. At14:12:53Z integrityok/nine fingerprints/all26 unknowns unchanged,
normal3857 LEASED. At14:12:59Z no error/zero unresolved attention, original import
complete32425/32425,32426 observations/Unmanaged1. No new mutation or FTD command.

Broad Python284/61.62s and final86/1.59s pass. Browser broad107 pass/one ADD-label
case+parent failure, fixed and covered by final focused5/22.07s; overlay focus2/
10.05s passes. Initial missing fixture assets were corrected; six formerly
failing scenarios passed focused. No clean second full regression claimed.
Source checks, actual image package/footer/43 templates/66 routes/read-only API
preflight and live health200/ten anonymous401/six assets pass. Browser fixtures
are synthetic, not a live authenticated acceptance. Evidence
`/tmp/ftd-ip-workspace-20261112`; rollback `ftd-shun-web:lab-pre-ip-frame-20261112`.

## Previous Web v0.9.1 — Source opens the displayed IP

IPFire Source links now open `/location/lookup/<IP>` for the exact displayed
IPv4; the footer retains general IPFire attribution. Cached provider data and
RDAP links are unchanged, and rendering performs no external lookup.
Web `793fef28580a...` / `0bafb1487a9f...`, source `47b0d5b73623`, started13:40:06Z.
Every other service's image/container/start time remains unchanged, including
worker0.9.0/API0.2.0/agent/feed. No core data/policy/device operation.
Python81/1.44s and Chromium69/163.40s pass, including the exact IPFire href; built
package/footer/42 templates/66 routes/readonly API preflight pass. Actual cached
217.61.226.186 link/footer render, Web200/ten anonymous401/assets pass.
Evidence `/tmp/ftd-source-link-20261112`; rollback
`ftd-shun-web:lab-pre-ipfire-links-20261112`. See [IP Context](manual/ip-context.md).

## Previous Web/worker v0.9.0 — local country/ASN/operator for existing IPs

IPFire Location replaces the previous two-IP RDAP experiment as the selected lab
provider. The isolated worker downloads a signed shared database, then enriches
all current/missing public IPs locally in batches. Web reads cached country/ASN/
network name; source/version/attribution appear in details and the footer. No IP
list is sent to IPFire. Daily source update and weekly fallback cache refresh are
configurable; a different verified source generation refreshes active entries
sooner. Missing entries retry after source change/interval, not on every view.
Good source/context survives update/native failures. See [IP Context](manual/ip-context.md).

Web `e0f1efbe5ece...` / `560959a1c775...`, worker `159d343157bb...` /
`444f6cdc6ff2...`, source `7456eaac341b`/0.9.0. Both replaced13:27:15Z;
worker restart verified13:29:55Z. API0.2.0/agent/feed/Caddy/Authelia unchanged.
Original DB/v6/import/three overlays/seven receipts remain; IP-context overlay
selects new separate location-cache.db, preserving the old RDAP cache. Deferred
v7 remains off. No native dependency/internet is added to Web/API/agent.

Real backfill:32425 public IPs processed in65 local batches,29045 ready,3380
absent from the signed source,one special-use skipped. All missing results were
confirmed not_in_dataset, not worker failures. Both former RDAP sample IPs now
have ASN/name/country. Real worker restart repeated neither download nor batches
and preserved the daily schedule. At13:28:42Z integrityok/nine original hashes/
all26 unknowns unchanged,3842 IDLE/no RUNNING. At13:28:48Z no error/zero unresolved
attention, original import32425/32425 complete,32426 observations/Unmanaged1.
No FTD command, new policy/job/consent/control/recovery by this increment.

Focused Python250/61.39s and final core/config/templates106/1.66s pass; Browser/
Node107/174.96s pass. Source checks, final package/build/footer/42 templates/66
routes/actual readonly API preflight, Web200/ten anonymous401/assets/real cache
render and filtered isolation pass. Actual signed database compatibility verified,
including the second sample formerly refused by RDAP. Initial restricted ASGI
run stalled; unrestricted core62/1.09s passes. No new full Python/Rust suite or
live authenticated-browser/device-write acceptance claimed. Evidence
`/tmp/ftd-location-20261112`. Rollback Web `ftd-shun-web:lab-pre-location-20261112`;
old helper retained, no original DB rollback/reset. Team Cymru is an evaluated
alternative; no recurring WHOIS/DNS fallback enabled.

## Previous Web/helpers v0.8.0 — isolated cached IP context

The authorized optional RDAP worker consumes a dedicated query-only observation
UDS and writes its own cache; no internet/core DB/control socket/credential access
is added to Web/API/agent. Cached registration country/network/organization now
appear in lists, IP pages and unblock/addition reviews. Once per global observed
occurrence, persisted before HTTP; no view/restart/age retry or mass old-data
backfill. Exact fixed HTTPS registries/referrals, bounded requests/cache and
contact-field exclusion remain. The networkless feed mounts the existing source
for query-only reads/WAL bookkeeping; its own cache uses rollback journals for
clean stopped-reader compatibility. See [IP Context](manual/ip-context.md).

Web/helper image `26ffcb45c5e6...`, source `f57df396aeba`/0.8.0. Web `b9c3a9bd978a...`
started12:54:25Z; feed `09e1d81a6be3...` at12:53:06Z and worker `786052dc4a6a...`
at12:54:03Z. API0.2.0/agent retain exact images/container/start times, original
DB/v6/three overlays/import/seven receipts. The fourth RDAP overlay adds only
new helper volumes/network and Web's read-only cache; deferred-v7 overlay is off.
Rollback Web `ftd-shun-web:lab-pre-rdap-20261112` (0.7.0); stop worker to stop
outbound work, no original DB rollback/reset.

Initial32,426 baseline: exactly two attempts, one APNIC TH/TOTNET result and one
unavailable referral outside the allowlist. Five actual Web cache reads rendered
the result with still two attempts. The continuous worker is running; old addresses
are not backfilled. At12:54:56Z integrityok/nine fingerprints/all26 unknowns
unchanged,3832 IDLE/no RUNNING. At12:55:02Z no last_error/zero unresolved attention,
original import32425/32425 complete,32426 observations/Unmanaged1. No shun command,
policy/control/consent/recovery mutation by this increment.

Full Python3889 pass/one stale HTML attribute-order assertion, corrected and
covered by final focused159/34.63s; no second clean full run claimed. The final
cache-journal correction received the focused run plus a real Docker UDS/feed/
source-unchanged/closed-cache-readonly probe. Browser/Node106/162.62s, Ruff/compileall/
JS/diff, final package/build/footer/42 templates/66 routes and actual read-only API
preflight pass. Web200/ten anonymous401/served assets/cache render pass. Browser
acceptance is synthetic; no live authenticated-browser/device-write acceptance.
Evidence `/tmp/ftd-rdap-20261112.nnmWxu`; retain the initial cache failure fixture.

## Previous Web v0.7.0 — action dialogs and visible row actions

Unblock/stop-restoring reviews use explicit button consent in a native dialog,
without typing the IP again. Frozen scope/identity/CSRF/key/expiry/gates and
ready/ordered separation remain. Ordinary HTML unblock prepares first; JSON
clients retain structured errors, browsers receive HTML. Lost replies keep the
original body/key for explicit retry. Shuns/Managed rows expose Unblock, Make
managed, Protect and Details; adoption links only prefill IP/device editors.

Web `a2519be248ae...` / `4b96861ec4e9...`, source `5c95f3c5609d`, started11:57:20Z.
Full Python3840 passed plus12 obsolete typed-input/read-only-row assertions,
corrected and final focused277/76.42s pass; no second full run claimed.
Browser105/152.73s, source checks/package/build/footer/41 templates/66 routes/
actual readonly API compatibility pass. Web200/ten anonymous401/assets pass.
At11:57:51Z integrityok/nine fingerprints/all26 unknowns unchanged,3818 IDLE/no
RUNNING. API0.2.0/agent/original DB/v6/three overlays/import/receipts unchanged.
Rollback `ftd-shun-web:lab-pre-action-dialogs-20261112`; evidence
`/tmp/ftd-action-dialogs-20261112.MrUpBt`. No new policy/job/device action.

Background RDAP on the known lab was explicitly authorized. The following0.8.0
increment implements its two-existing-public-IP acceptance, without dataset backfill
or external access from Web/API/agent. See [IP Actions](manual/ip-actions.md)
and [IP Context Plan](manual/ip-context-plan.md).

## Completed pending-handoff crash recovery — source v0.6.0, not deployed

The deferred v7 worker now saves an exact pre-END checkpoint and, after an API
restart, can use the real agent completion journal to atomically finish an
unchanged expired LEASED handoff. Original jobs become awaiting confirmation;
the next causal complete read records presence/absence without another ADD or
creation attribution. Full original visit/prefix/inventory evidence is rechecked,
and retention preserves it. Unknown, active, foreign or missing completion proof,
changed evidence and local failure retain the original fence. Ordinary handoff
still requires a live lease; historical UNVERIFIED/ATTENTION are never released.

No schema, agent/protocol, default selection or live service change. The current
v6 lab and its original import/DB/unknowns remain. General held-epoch recovery,
missing-journal handling and bounded real-device acceptance remain before the
separate fresh-profile cutover. See [Interrupted Pending Handoff](manual/pending-restart-recovery.md).

Clean full Python3849/730.65s and final focused232/83.81s pass, including all103
restart/lookup cases. A separate
fresh-interpreter probe consumes one actual local seqpacket journal reply and
retains original claims/ACKs, moves two jobs to awaiting and refuses local replay.
The 64-claim visit/retention, rollback, changed owner/epoch/inventory, missing/
foreign evidence and cancellation drain are covered. Ruff/compileall/diff pass;
no Rust/browser rerun because no agent/JS/template changes.

Candidate source `fd022bf7556b`, app `37b22683c92f...` / local tag
`ftd-shun-manager:source-0.6.0-pending-restart` passes actual package/build/footer/
39-template checks, both networkless fresh-profile configured preflights,
wrong-profile refusal, unchanged synthetic state and immutable archived-v6
readonly compatibility. Evidence `/tmp/ftd-pending-restart-20261112.3pgwg6`.
At11:09:04Z actual lab integrityok/nine fingerprints/all26 unknowns unchanged,
3809 IDLE/no RUNNING. At11:10:40Z running/no error/zero unresolved attention,
26 reviewed; original import32425/32425 complete,32426 observed/Unmanaged1.
All actual images/containers/start times and seven receipts remain unchanged.

## Previous explicit configured deferred mode — v0.5.0, not deployed

Matched API/high-level Unix client/Rust agent now accept literal default-off
`FTD_SHUN_DEFERRED_CONFIRMATION_ENABLED=true` with grouped version7 and the exact
prepared deferred profile. Old flags or version selection alone refuse. Configured
API uses the exact deferred dispatcher, real strict client, fixed public scope,
ordered workflows and both controls, retaining authentication and legacy-gate
checks. Missing/verified/incomplete storage or changed capabilities never trigger
initialization, conversion or fallback. API status retains its continuous-managed
workflow family and exposes the separate boolean. Both no-execution preflights
report the selected version/capability. An optional, unapplied lab overlay selects
a new `deferred-v7.db`, leaving the original DB/defaults unchanged.

Clean full Python3793/768.42s and focused223/76.41s pass. The real API import
confirmation→actual local seqpacket client→synthetic peer test stages a final
group, exposes AWAITING_CONFIRMATION, consumes the later complete read as
OBSERVED_PRESENT, and replays the original consent without another ADD. No
creation provenance is invented. Negative tests cover explicit flags, scope,
profile/controls, no-init/no-connect/GET and transport drift at lifecycle start.
Rust100+8+4, strict Clippy/locked release/fmt, Ruff/compileall/diff pass. No browser
rerun: no template/JS changes; BFF metadata passes through the tested boolean.

Final source build `c7b297637706`, app image `aaa47fe070ea...`, agent
`c226db65e833...` validate package/build/footer/39 templates, actual configured
CLI checks on both disposable profile layouts, wrong-profile refusal, unchanged
synthetic data, and the immutable actual-v6 archive query-only. The release agent
accepts the matched selector with synthetic credentials/TEST-NET inventory and no
network/listener. Composition validates only selected flag/path fields, not
resolved secrets. Evidence `/tmp/ftd-configured-deferred-20261112.5UWIQu`.

No live deployment/flag/database/profile, import/consent/control/recovery or FTD
command. At10:35:31Z integrityok/nine original fingerprints/all26 unknowns unchanged,
3802 IDLE/no RUNNING. At10:35:36Z running/no error/zero unresolved attention,
original import32425/32425 complete,32426 observations,Unmanaged1. Current
Web0.3.2/API0.2.0/agent retain their exact images/containers/start times, original
DB/all three overlays/v6 selection. General crash/held-epoch recovery and bounded
real-device acceptance remain next before applying the optional fourth overlay.

## Previous deferred profile preparation and pause-aware retries — source-only v0.4.0

The development initializer now accepts explicit `--profile deferred-confirmation`
alongside the default `verified`. It builds a separate new private database with
pending evidence/execution/retry storage before ordered cleanup/promotion and
both operator controls. Exclusive publication, inventory-drift checks, mode0600,
integrity/checkpoint and explicit protection-settings-only transfer remain. Existing
files/symlinks/races/partial failures never become converted or overwritten data.
Output/setup audit identifies the selected profile. Current configured verified
workers refuse this DB; the CLI never enables v7 or contacts a device.

Deferred retry timers and discovery now skip operator-paused targets before
creating extra read demand or attempting admission, with sampled pause counts
and bounded cursors. Both pauses still permit already claimed group settlement,
causal confirmation, manual/periodic reads and Protected-IP unblocking. Tests
prove each kind remains independent and Resume requires a new read, not the
retained pre-Resume absence. Existing claim/admission/uncertainty guards remain.

Clean full Python3764/728.06s, focused206/103.67s and Ruff/compileall/diff pass.
No new UI/JS/agent change, so browser/Rust are not rerun. Candidate image
`d367a403102e...`, source build `c9aa7db3143e`, matches installed package/footer/
build/39 templates. Both profile CLI paths run in networkless disposable tmpfs,
validating exact storage, controls, empty state, audit and refusal to overwrite.
Readonly compatibility with the prior immutable actual-v6 archive passes.

No live schema/profile/configuration, service restart, new import/consent/control/
recovery/device request. At09:51:52Z integrityok/all nine original hashes/all26
unknowns unchanged; normal epoch3792 LEASED, not global idle. At09:51:56Z running/
no error/zero unresolved attention, original import32425/32425 complete,32426
observations,Unmanaged1. Web0.3.2/API0.2.0/agent remain on their prior exact images/
containers/start times, all overlays/original DB/v6 retained. Evidence
`/tmp/ftd-deferred-profile-20261112.IQ4AkE`. Configured matching transport/API,
crash/held-epoch recovery and bounded fresh-store acceptance remain unfinished.

## Clear protection wording — Web v0.3.2 deployed

Protected IPs now leads with automatic unblocking on enabled devices. The short
warning says turning protection off does not block the IP again. Collapsed help
explains check/queue timing, disabled versus deleted entries, running/manual work,
turning off auto-restore and creating a new import if the IP should be maintained
blocked again. Checkbox: **Automatically unblock this IP**. Shared Managed help,
IP notices and operator manuals use the same explanation, with an example and
on/off/delete table. Revision/retirement details remain in technical reference.
Behavior, forms, permissions, queue cancellation and all security checks are unchanged.

Existing focused Python248/45.47s and final browser/Node104/172.63s pass. No new
copy-mirroring tests or full Python/Rust rerun; no Python behavior/JS/agent change
in this increment beyond the product version literal. Ruff/compileall/JS/diff,
all39 templates/66 routes, package/build/footer and readonly actual-API preflight
pass. Web image `6aa4928a4a1e...`, container `3bd44ee1e4d9...`, source build
`2c31c6d962b1`, started09:19:29Z. Only Web was replaced, using all three overlays;
API0.2.0 and agent remain on their exact prior containers/images/start times.
V7 remains source-only. Rollback: `ftd-shun-web:lab-pre-protection-copy-20261112`.

Web200/ten anonymous routes401/assets/template hashes pass. At09:19:50Z integrity
ok, all nine original authority/protection/inventory hashes and26 unknown rows
unchanged,3785 IDLE/no RUNNING. At09:19:54Z running/no error/zero unresolved
attention,26 reviewed history; original import32425/32425 complete. No live policy,
consent/control/recovery or device request was sent. Evidence/screenshots:
`/tmp/ftd-protection-copy-20261112.1emA7G`. Reload existing tabs. Live authenticated
browser/device-write acceptance is not claimed by synthetic UI checks.

## Previous lost pending-terminal response recovery — source-only v0.3.1

One exact local completion-journal query can now recover a lost tracked-v7
END_PENDING response without another SSH session or ADD/END resend. Receipt
publication requires actual executed terminal scope, successful disconnect,
handler/resource drop, guard release and worker-IDLE completion. Read-only
completion remains distinct and refuses mutated sessions. The original client
validates the full binding and ACK scope before the unchanged atomic live-lease
handoff; only the next causal complete read confirms presence/absence.

Focused Python233/46.81s, Rust100+7+4, locked release/Clippy/fmt and Ruff/compileall/
diff checks pass. Clean full Python3739/693.26s passes. Synthetic real-socket
worker tests cover12-address recovery, restart/causal observation, active/foreign
proof refusal and post-recovery DB transaction failure. No ADD is replayed.
No browser rerun: this increment changes no UI/controller/template behavior.
Source build `7a2ee3fd0343`; candidate app image `e4225632b119...`, candidate agent
`aaaf7e590015...`. Installed package/build/footer/all39 templates and networkless
readonly archived-v6 compatibility pass; release agent check-only runs with
synthetic credentials/TEST-NET inventory and networking disabled.

At08:47:10Z lab integrityok, all nine original fingerprints/all26 unknowns
unchanged, epoch3779 IDLE/no RUNNING. At08:47:12Z status running/no error/zero
unresolved attention,26 reviewed history; original import32425/32425 complete,
32426 observed/325pages,Unmanaged1. Both controls remain Active, revisions2/4,
six requests. Web0.2.4/API0.2.0/agent identities/start times and v6 remain unchanged.
Evidence `/tmp/ftd-pending-lookup-20261112.ZmmzuK`. No deployment, live schema,
consent/control/recovery request, import or FTD mutation. Active/missing/evicted/
restarted/malformed proof, lost stage ACK and local persistence failures retain
unknowns/holds. General crash/held-epoch recovery and configured fresh-store
composition/acceptance remain next; this is not live throughput acceptance.

## Previous initial settled-pending consent — source-only v0.3.0

Readonly inspection/new consent can now capture an exact still-maintained
AWAITING_CONFIRMATION target after real original settlement. Strict settled
descriptors bind original claim/ACK/member/session and omit a live lease field;
mixed running/settled fleet scopes work without aliasing purposes. Original ADD
expiry never gets renewed. An intervening observation rejects stale confirmation,
never converts it to ready cleanup. Later promotion/retention revalidate original
proof; current policy/protection/fences and unknown holds remain.

Final focused271/62.98s passes, including strict request-model-to-reservation flow,
mixed fleets, original expired ADD, stale review, foreign/malformed variants,
12-member scope, successor lease, fresh coordinator continuation and retention.
Clean full Python3688/644.99s and browser/JS104/150.12s pass; desktop/mobile
screenshots inspected. Compileall/Ruff/diff and candidate installed package/build/footer/all39
templates pass. Actual0.2.5 image refuses new-variant fixture data;0.3.0 accepts
both new and previous running-consent fixtures. Candidate actual-v6 profile read
uses an exclusive consistent snapshot after a direct readonly live-file check
hit a WAL/checkpoint race. Snapshot integrity/FKs pass, no execution/restore.
Source build `1fa9fb5b673b`, separate candidate image `6a239f767131...`;
evidence `/tmp/ftd-pending-capture-20261111.dgzULM`.
No lab deployment/DDL/consent/import/control/recovery/device operation. Current
Web0.2.4/API0.2.0/agent/v6 DB/import remain. Pending recovery/configured fresh-store
composition and bounded lab acceptance are next; no live speedup is claimed.

## Previous deferred ordered cleanup — source-only v0.2.5

An existing accepted qualifying RUNNING-ADD reservation can now wait across actual
settled-v7 handoff, require its exact first causal complete observation, then
delegate ordinary whole-scope urgent cleanup. IDLE alone does not promote awaiting
jobs. Original claim/session/scope/deadline, current policy/protection/fences and
all unknown holds remain. Deferred observations are labelled, not VERIFIED ADD
or valid deferred REMOVE outcomes. Explicit internal continuous composition is
supported on the exact combined profile; startup does not initialize it.

Focused125/41.51s passes, including real coordinator/synthetic12-address batches,
observed presence/absence, device/fleet scope, restart, lost settlement, expiry,
revocation, rollback and changed current guards. Clean full Python3665/663.63s
and browser/JS103/147.03s pass. Compileall/Ruff/diff pass. Separate image `dadaed3d3b34...`
matches installed package/build/footer/all39 templates. Networkless readonly
checks prove candidate acceptance/actual0.2.4 image refusal on the same synthetic
combined profile, and candidate acceptance of the unchanged actual v6 lab profile.
No deployment, lab DDL, new import/consent/control/recovery or FTD command.
Current Web0.2.4/API0.2.0/agent and original v6 DB/import remain unchanged.
Source build `fcd5e3f4e342`; evidence `/tmp/ftd-deferred-ordered-20261111.5MJ4ky`.
Initial already-awaiting capture, deferred recovery and deliberate configured
fresh-store activation/acceptance remain next; this is not live speedup acceptance.
At18:22:33Z readonly status: coordinator running/no error/zero unresolved
attention,26 reviewed retained, original import32425/32425 complete,32426 observed/
325 pages,Unmanaged1. Actual container IDs/start times match the0.2.4 checkpoint;
no service restart or device command was submitted.

## Unified Unblock review — Web v0.2.4 deployed in lab

One visible Unblock action selects the appropriate existing review before any
consent: complete local READY preflight chooses ordinary removal, WAITING_ADD
chooses waiting for the captured addition/session, BLOCKED shows an explanation
without a token. Invalid advertised preflight fails closed; it never falls back.
Existing confirmations cannot change mode/scope/key or replay unknown writes.
Stop restoring stays separate. Single-device pages omit redundant fleet controls.
Reviews keep consequences, devices and confirmation visible, moving technical
identifiers under a closed disclosure. Explicit old ordered READY pages offer a
new review rather than a misleading red unavailable state.

Full Python **3646/637.56s**, focused **152/36.64s**, browser/JS **102/146.23s**
pass, including state
drift, lost-response original-key replay, disabled/absent targets and readonly
preparation. Responsive screenshots inspected. Candidate package/footer/source
and all39 templates/66 routes pass; actual API readonly preflight READY/one target
validates against the unchanged runtime. Compileall/Ruff/diff pass.

Only Web **5f662db4b804... /b7ee92aab502** replaced at **17:13:11Z**, source
**e48a5a494686**. API0.2.0 **454e6336b0b2... /6b548900c147** and agent
**8d9f196ceea1... /4b2aa4744e96** did not restart. All overlays/original DB/import/
v6/gates remain. Rollback Web: `ftd-shun-web:lab-pre-unified-unblock-20261111`
(compatible0.2.3). Web200/ten anonymous GET/POST routes401/source assets pass.
At17:13:30Z integrityok/nine original fingerprints/all26 unknown rows unchanged,
3600 IDLE/no RUNNING; at17:13:37Z coordinator running/no error/zero unresolved
attention,26 reviewed retained, original import32425/32425 complete,32426
observations/325 pages,Unmanaged1. Controls unchanged Active/importsrev2/
restorationrev4/six requests; seven recovery receipts retained. No new lab job,
consent/control/recovery/device experiment. Reload old tabs. Synthetic UI tests
and actual readonly compatibility do not claim live authenticated browser or
device-write acceptance.
Evidence: `/tmp/ftd-unified-unblock-20261111.qgHlnY`.

## Previous visible IP workspace — Web v0.2.3

Shuns/Unmanaged/Managed lists now offer **Manage IP** instead of long repeated
removal controls. The IP workspace shows device cards and visible **Unblock…**,
**Stop restoring…**, separate ordered/fleet review actions. Existing v2 local
scope includes enabled managed targets even when absent from observations.
Pure shared validation checks full bounded metadata/IP/mode/digest without
creating a review/authority on GET. Actual review preparation still rereads scope.
Unavailable scope stays explicit, never an empty-policy claim. Disabled-device
and readonly controls stay guarded. Short **Confirm unblock** labels retain all
frozen consequences, typed confirmation, CSRF and existing execution gates.

**Block IP…** preloads one address into the existing import editor without
selecting devices or saving a draft. **Protect IP… / Edit protection** opens the
matching prefilled policy editor. Advanced disclosures are styled as controls;
the IP's primary actions require no expansion. See
[Operator Workspace](manual/operator-workspace.md).

Full Python **3628 passed /one pre-collected obsolete URL expectation,649.08s**.
Final focused **173 /50.80s**, explicit eight new integration cases **8 /2.72s**
and final browser/JS **102 /150.78s** pass. No second clean full run claimed.
Desktop/mobile/light/dark visibility, stable focus, no-mutation GET/prefills,
absent-managed/readonly/disabled targets, substituted scope and existing frozen
confirmation checks pass. Compileall/Ruff/diff, configured Web/all39 templates/
package-build-footer and actual local-API read compatibility pass.

Web **0aeccc99347c... /959f1f5edc81** started **16:02:07Z**, product **0.2.3**,
source **a659ca2aa480**. API0.2.0 **454e6336b0b2... /6b548900c147** and agent
**8d9f196ceea1... /4b2aa4744e96** did not restart; all three overlays/original
DB/import/v6/gates remain. No lab shun/job/control/consent/recovery was submitted.
Rollback Web: `ftd-shun-web:lab-pre-ip-workspace-20261111` (compatible0.2.2).
Live Web200/eight anonymous routes401/assets pass. At **16:02:32Z** integrity
ok/nine original fingerprints/all26 unknowns unchanged,3583 IDLE/no RUNNING.
At **16:02:39Z** running/no error/zero unresolved attention,26 reviewed; original
import32,425/32,425 complete,32,426 observations/325 pages,Unmanaged0. Controls
unchanged Active/imports revision2/restoration revision4/six requests; seven
recovery receipts retained. Evidence `/tmp/ftd-ip-workspace-20261111.nHVR54`.
Reload old tabs. Browser integration is synthetic, not live authenticated-device
execution or production acceptance.

## Previous grouped pause controls and current-only Queue — Web v0.2.2

Pause name/state/button now form a compact outlined group instead of stretching
across half the screen. Queue no longer renders completed operations, reviewed
historical unknowns or completed/cancelled imports without attention. Current
work, whole-task progress and unresolved attention remain. Inactive imports with
attention stay visible; history cannot keep the Queue indicator waiting. Separate
Audit history/Saved imports links retain access to existing records. No outcome,
retention, attention validation, authority or execution contract changed.

Full Python **3621 /671.80s**, final focused **91 /4.33s**, final browser/JS
**101 /151.04s** pass. Tests cover button association1920–375px, completion/
cancellation removal, retained/new unknown attention and invalid-review fallback.
Compileall/Ruff/diff, configured non-executing composition, all38 templates and
package/build/footer checks pass. Only CSS, freshness JS, refresh-panel template
and version literal differ from the preceding Web image.

Web **5fd215581cf8... /219bcead8193** started **15:27:12Z**, product **0.2.2**,
source **c00f0cbd7a75**. API0.2.0 **454e6336b0b2... /6b548900c147** and agent
**8d9f196ceea1... /4b2aa4744e96** did not restart. All three overlays/original
DB/import/v6/gates remain; no new device/job/control/consent/recovery request.
Rollback Web: `ftd-shun-web:lab-pre-current-queue-20261111` (compatible0.2.1).
Live Web200/anonymous seven routes401/assets pass. At **15:27:35Z**, integrity
ok/nine original hashes/all26 unknown rows unchanged,3574 IDLE/no RUNNING. At
**15:27:42Z**, running/no error/zero unresolved attention,26 reviewed retained,
original import32,425/32,425 complete,32,426 observations/325 pages,Unmanaged0.
Both pauses unchanged Active/imports revision2/restoration revision4/six requests;
all seven recovery receipts retained. Evidence `/tmp/ftd-queue-ui-20261111.XbXQzR`.
Reload old tabs. Browser acceptance is synthetic, not a live authenticated session.

## Previous compact operator workspace — Web v0.2.1

Search/actions and bounded lists now lead the layout. Reference descriptions use
closed disclosures; real errors, current-block/protection warnings and explicit
review consequences stay visible. Wider, denser tables keep IP/badge groups on
one line and scroll locally on small screens. Managed **Actions** opens/focuses
existing editors without submitting. Protected-IP cards form a responsive grid;
import source and device/metadata settings sit side by side on wide screens.
Status/Queue share the heading row; paging, refresh and execution are unchanged.
See [Operator Workspace](manual/operator-workspace.md).

Full Python **3621 passed /661.72s**, final focused **123 /28.91s**, final
browser/Node **100 /149.23s**. Synthetic desktop/mobile/light/dark layout,
editor preservation, explicit confirmation and existing workflows pass. The
browser helper now waits for completed HTML/deferred controllers rather than
asserting against a partially parsed table. Compileall/Ruff/diff, configured
composition, all38 template compilation and package/source/footer checks pass.

Web **2d364ae45a57... /a7fff523b558** started **13:09:55Z**, product **0.2.1**,
public source ID **b4f8eccc19e8**. API **454e6336b0b2... /6b548900c147** stays
0.2.0; agent **8d9f196ceea1... /4b2aa4744e96** is unchanged. Neither restarted.
All three overlays/original managed DB/import/v6/gates remain. No device fixture,
new consent, recovery, schema, secret/trust/network or authentication change.
Compatible previous Web retained as `ftd-shun-web:lab-pre-compact-ui-20261111`.

Live Web200/anonymous routes401/source-matching assets and footer pass. At
**13:10:22Z** integrity ok/all nine original hashes/all26 unknown rows unchanged,
**3535 IDLE/no RUNNING**. At **13:10:30Z** running/no error/zero unresolved
attention,26 reviewed; original import32,425/32,425 complete, observations32,426
in325 pages, Unmanaged0. Both controls remain Active across rollout: imports
revision2, restoration revision4; six existing requests unchanged. This increment
sent no control mutation. Preserve all seven recovery receipts. Evidence:
`/tmp/ftd-compact-ui-20261111.fcKSDV`. Reload old tabs. Layout acceptance uses
synthetic browser fixtures, not a live authenticated session or production load.

## Previous version 0.2.0, consistent paging and independent pauses

Implemented independent import/automatic-restoration operator pauses with retained
blocks/rules, ongoing monitoring/removal/protection and normal in-flight settlement.
Separate real-actor/revision/idempotency controls never clear recovery fences or
replay unknowns. Resume sets the selected category's fresh-read barrier. Discovery
filters paused categories before LIMIT; paused queued ADDs cannot starve the other
category. Optional exact storage is explicit/quiescent, included in new development
profiles. Old profiles do not auto-upgrade; old writers refuse the new schema.
See [Pause Manual](manual/managed-addition-pauses.md).

Common top/bottom 100-row pagers preserve search, history anchors, policy revisions
and frozen POST review fields. Newest queued items display first after RUNNING
work; FIFO/priority execution is unchanged. IP badges have a separate layout and
interfaces no longer split mid-word. Product version is **0.2.0**; each material
delivery must now bump it, with a separate build-time public source ID in the
footer. See [Versioning](manual/versioning.md).

API **454e6336b0b2... / 6b548900c147**, Web **79a0dcfb1c10... / 714f72fa976a**
started **11:36:47Z**, public source ID **6638b65ca610**; package/build/footer agree.
Agent **8d9f196ceea1... / 4b2aa4744e96** did not restart. All three overlays,
original managed DB/import/v6 selection, feature gates and secret/trust/network
configuration remain. Old API/Web exited0, stopped **3512 IDLE/no RUNNING**.

Rehearsed then explicitly added only the optional control profile, with all 31
original tables preserved during extension and checked private backup
`private-backups/ux-pauses-20261111/before-controls.db`. Old image demonstrably
refuses this schema: retained `lab-pre-operator-controls-20261111` images are
forensic, not safe downgrade targets. The compatible current pair is retained as
`ftd-shun-{api,web}:lab-operator-controls-0.2.0-20261111` for future rollbacks.
Never drop guards or restore stale DB authority to revert this feature.

Four fresh real maintenance-labelled PAUSE/RESUME requests exercised both controls
independently; same-key repeats made no additional change. Both finish **Active,
revision2**. New fresh read **11:37:57Z** is after both resume barriers. At
**11:38:50Z**, coordinator running/no error/zero unresolved attention; 26 reviewed
unknowns remain, original import32,425/32,425 complete, observations32,426 /325
pages, Unmanaged0. Integrity ok/all nine original fingerprints and all26 unknown
rows unchanged. No test shun/import/authority or recovery decision was created.
Normal epoch3514 was active at11:37:56Z, not proof of global idleness.

Full Python **3618 passed / two stale expectations**, updated for new display
order and route; final focused **256 and66 passed**, including the extra NULL-row
profile test added after full collection. Browser/Node **97 passed /156.33s**.
Ruff/compileall/diff, configured non-executing checks and Web200/anonymous401/
asset checks pass. No second clean full run, active-import pause under live write
load or production acceptance is claimed. Private evidence:
`/tmp/ftd-ux-pauses-20261111.hFwoIA`. Reload old tabs.

## Unmanaged observations and policy-aware removal — 2026-11-11

Added authenticated **Unmanaged** (`/unmanaged`) alongside all-observed Shuns
and Managed policy. Selected observations/details have a current **Managed** or
**Unmanaged** badge, based on enabled exact device/IP maintenance, not historical
import origin or inferred creator. Global pauses do not erase maintenance;
retired/off targets can remain observed and unmanaged. Protection is independent.
Both observed lists stay bounded to 100 rows, retain view/page/query during live
updates and keep protection/newest ordering. Universal search remains broader.

Classification validates the supported existing policy profile. Partial/malformed
state returns unavailable instead of an empty managed set. SQL applies the
unmanaged anti-join before LIMIT; count/rows/provenance/maintenance share a read
snapshot. Only selected pairs are hydrated. Old/unfiltered API replies cannot
be labelled Unmanaged. No DDL, authority, device execution or startup repair.

V2 row/IP-detail actions now prepare the existing exact frozen device-removal
review, rather than posting to the unavailable legacy queue route. A maintained
row says **Review stop restoring and remove**; final explicit confirmation and
all role/scope/protection/gate/uncertainty checks remain. Legacy maintained pairs
also use their existing combined review, not ordinary removal. Missing ownership
never implies unmanaged permission. No new mutation/adoption/recovery endpoint.

Full regression **3597 passed in 621.08s**; final focused **119 passed in 14.97s**
also covers the two added-after-collection malformed-policy API/100,000-row writer-
contention tests. Final browser/Node **95 passed in 138.26s**; Ruff/compileall/diff
and configured non-executing preflight pass. No second full-source run is claimed.

API **3974a9f36ad7... / 8c1a1e8d943d**, Web **6e39cda4cef2... / 01a79bad4f26**
deployed at **09:30:10Z** with all three overlays/original DB/v6 selection. Old
API/Web exited 0; stopped **3463 IDLE/no RUNNING**. At **09:31:40Z** successor
**3464 IDLE**, integrity ok, all nine authority/protection/inventory/recovery
fingerprints and 26 unknown rows unchanged. Agent **8d9f196ceea1... / 4b2aa4744e96**
did not restart. No new ADD/REMOVE/import/consent/recovery fixture was submitted.
Rollback pair: `ftd-shun-{api,web}:lab-pre-unmanaged-20261111`, normal drain, never
a stale database restore. Private evidence: `/tmp/ftd-unmanaged-20261111.YSyhXE`.

Live API shows **32,426 observations / 325 pages**; first/last return 100/26 rows
in 0.558/0.235s, and **Unmanaged zero** in 0.236s. Current data is entirely
maintained; no fake unmanaged fixture was introduced. Detail flags/invalid query
refusal, Web health200/anonymous Unmanaged401 and shipped templates/assets checked.
Fresh read **09:30:29Z**, running/no error/zero unresolved attention, 26 reviewed
history. Original import remains complete 32,425/32,425. These bounded reads are
not load/production/FTD-capacity or authenticated-live-browser acceptance.
Rolling 24-hour multi-device correlation/adoption and deferred-v7 remain future
work. See [Shuns and Maintenance](manual/shuns-and-maintenance.md). Reload old tabs.

## Quiet tab loading and less SQLite contention — 2026-11-11

Primary tabs now show an accessible slim loading strip during native navigation,
with reduced-motion support. Short background GET network/timeouts or 502/503/504
failures retain displayed data and retry neutrally in Status, escalating on the
third consecutive failure or the next failure after 30 seconds. Authentication,
action failures, actual device errors and unresolved queue work still warn.
Typed SQLite scheduling attempts one/two are neutral waiting; later attempts
warn. Only the exact matching coordinator error is quieted; timestamps and
device evidence are never fabricated or relabelled.

Empty ordered-removal promotion sweeps no longer acquire `BEGIN IMMEDIATE`.
They validate the complete existing profile/tickets in a read snapshot; actual
candidate work repeats all original writer-transaction checks. A real WAL test
holds another writer while the empty sweep completes without any data change.
This removes one unnecessary contender, not SQLite's single-writer limitation.
No schema, protocol, bounds, authority, timeout, credential or network changes.

Full Python **3582 passed in 649.57s**, focused scheduler/maintenance/application
**117 passed**, final browser/Node **93 passed**; Ruff/compileall/diff and configured
non-executing image preflight pass. API **4ca90a19296d... / 395b756709a7**, Web
**b62bee8874f1... / e29afa27d782** deployed with all three lab overlays and the
original managed DB. Old API/Web exited 0; stopped **3455 IDLE/no RUNNING**, all
nine authority/protection/inventory/recovery fingerprints and 26 original unknowns
unchanged, integrity ok. Agent **8d9f196ceea1... / 4b2aa4744e96** did not restart.
Rollback: `ftd-shun-{api,web}:lab-pre-quiet-loading-20261111`, normal drain, not
a stale DB restore. Existing tabs need one reload.

At **09:01:21Z**, fresh device read **09:01:19Z**, running coordinator/no error,
zero unresolved attention and 26 reviewed historical unknowns. Original import
reports **32,425/32,425 processed** (32,403 verified, 22 already present), zero
outstanding; this completed under the prior runtime, not because of this update.
Three read-only status requests took 1.868/1.732/1.906s during startup device work.
Web health 200/anonymous pages 401 and HTTP asset hashes match source. Pre-update
six-hour diagnostics retained 347 matching SQLite failure/retry/recovery lines.
No new write fixture or contention-induced live experiment; a quiet short sample
after an already-completed import cannot prove contention cured under load.
Final **09:02:56Z** check: settled **3456 IDLE**, no RUNNING jobs, integrity ok,
all nine fingerprints and 26 unknown rows still unchanged. No matching storage/
maintenance/stopped errors appeared in the short post-start log sample; deployed
templates also match source.
See [Operations](manual/operations.md) and [Execution Recovery](manual/execution-recovery.md).

## Queue recovery assistance and epoch-3044 recovery — 2026-11-10

Real FTD prompt timeout during the 13th target read left twelve staged ADDs and
that step unknown: held epoch **3044**, thirteen new UNVERIFIED (26 raw total).
After operator approval, actual API/Web/agent exit 0, actual-copy rehearsal,
fresh review and exclusive checked backup, exact decision
**8dcf8343-c491-43d1-b5a1-01d7ceb493af** at **18:04:24.967Z** recovered only
that session. Schema, eleven original data/outcome/authority tables and six old
receipts unchanged; integrity/FKs/profile valid, all 26 unknowns retained, zero
old jobs replayed. Backup:
`reconciliation-20261110-epoch3044/before-live-reconciliation.db`.
Same agent/API/Web images restarted. Actual successor **3045** settled with
**28 VERIFIED ADDs**, then read-only **3046** settled; fresh read **18:08:59Z**,
last_error null and zero unresolved attention. This is not a fix for the FTD
timeout or SQLite contention; do not reuse this decision for a later failure.

Implemented read-only `/api/v1/queue-recovery`, authenticated `/queue-recovery`
guidance/download and **Queue → Needs attention → Check and resume import**.
Current version is **host-assisted**, not one-click browser recovery. The exact
epoch-bound command invokes the separately approved known-lab helper from a host
terminal; Web/API get no Docker socket or new privilege. It checks lab inventory/
images/epoch, retains evidence, verifies actual clean stops, rehearses a copy,
applies the existing checked offline decision with fresh IDs and restarts the
same services. Failures remain stopped; unsupported state refuses. No automatic
unknown replay or new online fence-release endpoint.

Final focused **114 passed**, helper **12 passed**, browser/Node **91 passed**;
Ruff/compileall/diff pass. Actual archived 13-unknown lab copy passes the new
report and bundled control rehearsal/apply without touching live state. A real
stale epoch-3044 invocation refused before stopping current services. Full Python
regression **3578 passed in 659.43s**; final focused checks separately cover the
last image-pin/stop-timeout hardening added after collection, not a second full run.

API **3713153a0892... / 56b8447c125b**, Web **b65f21e7776d... / e94577e7a389**
are deployed. Old API/Web exited 0, epoch **3053 IDLE/no RUNNING**. Agent remained
running unchanged. Integrity ok, all nine post-recovery authority/protection/
inventory/recovery hashes and 26 unknown rows unchanged. Fresh read **18:23:11Z**,
last_error null, zero unresolved attention, 26 reviewed history. Normal epoch
3054 LEASED, not global idleness. Recovery report 200/read-only, Web 200/anonymous
recovery+download 401 and template/CSS hashes checked. Rollback pair:
`ftd-shun-{api,web}:lab-pre-recovery-assistance-20261110`, normal drain, never
stale DB restoration. Existing tabs need one reload for the Queue link.
No new live failure was induced or full new host-helper live run claimed; its
control was rehearsed on actual archived data. Underlying timeout/SQLite issues
remain; true online browser recovery needs a separate coordinator contract.
See [Check and Resume Import](manual/queue-recovery.md).

## Stable IP action panels — 2026-11-10

Managed-IP retirement/ready-removal/ordered-removal disclosures now have stable
IDs. Unchanged review-preparation regions retain their DOM during live updates,
preserving expanded state, native selectors, drafts and summary/button focus.
Comparison ignores only local disclosure open state; changed options/hidden
fields/capabilities still refresh, and removed actions are not kept. Observed
state, Status and Queue continue updating. No Python/backend, authorization,
schema, policy or agent change; only Web needs deployment.

Affected Python UI suites **119 passed** and browser/Node **90 passed**, including
repeated refresh with unchanged control identity, open panels, draft/focus,
changed target scope and revoked actions, with no admissions. Ruff/compileall/
diff pass. A broader Python run was interrupted after 302 passes, not a full
regression claim; no Python source changed in this UI-only increment.

Web **f8c36b7aeaeb... / 3457285a8c0d** deployed alone. API/agent images and
containers remain **968a8fa02ff2... / 7ba324a61af1** and
**8d9f196ceea1... / 4b2aa4744e96**; no worker restart or dataset operation.
Web health 200, anonymous managed page 401, served JS and all three changed
asset/template hashes match source. All three overlays and current DB/import/
v6 configuration retained. Rollback Web tag:
`ftd-shun-web:lab-pre-stable-ip-editors-20261110`. Existing tabs need one reload.
See [Operations](manual/operations.md#using-ip-actions-while-information-updates).

## Shuns pagination — 2026-11-10

The Shuns page now renders 100 active observations at a time, with previous/
next links, direct page selection and totals. SQL limits rows before object
hydration and import-origin lookup. Count/list/provenance share a read snapshot;
out-of-range positive pages clamp after removals. Protected/newest order remains;
IP search spans all retained state. Live replacements retain page/query and
never append the complete dataset. No schema, policy, agent or execution change.

Final focused Python **38 passed** (including synthetic 100,000-row bounded
selection, concurrent removal, coalesced provenance and API/BFF coverage).
Browser/Node **89 passed**, including 100-row initial/live/navigation bounds.
Ruff/compileall/diff and built-image configured non-executing preflight pass.
The full run recorded **3566 passed / one failure** from the initially missing
continuous-profile GET allowlist entry; final affected coverage including that
failure now has **153 passed**. No second clean full run is claimed. Corrected built
image reads actual **25,466** observations as 100/100/66 rows (first/second/last),
28.2/28.2/18.6 KB in 0.052–0.076s locally, without starting workers.
API `968a8fa02ff2...` / `7ba324a61af1` and Web `b21d4d1d6e79...` /
`4246878c51cd` are deployed. Old API/Web exited 0, stopped epoch 2947 IDLE/no
RUNNING; integrity ok, all nine authority/protection/inventory/recovery hashes
and thirteen original unknowns unchanged. Same agent `8d9f196ceea1...` /
`4b2aa4744e96` remained running; same DB/import/all three overlays/v6 selection.
Live API **25,484** observations return 100/100/84 rows, ~28 KB/full page;
1.206s initial request and 0.054/0.060s subsequent pages. Web 200/anonymous 401
and matching source assets checked. Existing tabs need one reload.
Startup SQLITE_BUSY recovered automatically and original work continued with
VERIFIED jobs; this does not fix storage contention or prove full-device capacity.
Rollback pair: `ftd-shun-{api,web}:lab-pre-shun-pages-20261110`, normal drain,
never a stale DB restore. No agent change, new task or authority/reset/reimport.
See [Operations](manual/operations.md#browsing-long-shuns-lists).

## Deferred product ideas

**Minimal IP context (requested 2026-10-21):** RDAP or equivalent network/
organization context in a compact Web view, with optional ASN/registered-country
data where available, source attribution and freshness. Enrich once per newly
detected occurrence; no periodic/view/restart/cache-expiry refresh while shunned.
Confirmed removal/disappearance followed by redetection permits a new lookup.
Planning only; no provider,
lookup, cache/schema, new egress or activation exists. Core delivery retains
priority. See [the planned constraints](working-version-plan.md#deferred-ip-context--enrichment--requested-2026-10-21).

## Current increment

**Shared SSH idle-budget fix (2026-11-10, agent-only deployed).** The old 15s
SSH inactivity timer can close a valid shared session while the API persists a
group/rechecks roots. Real pinned in-memory SSH reproduces closure after 16s
silence; the fixed visit configuration remains usable. Visit transport now uses
the existing hard visit bound (120s v1–v5/240s v6/v7). Standalone idle remains 15s;
opening/CLI/IPC/step/session/quota/verification bounds unchanged, no keepalive,
reconnect/resend or v7 selection. Rust **97 unit +7 configuration +4 shutdown**
pass, locked release/Clippy/fmt and built-image non-executing configured preflight
pass. Python full **3563**/shared **343**, final wire/session **96** pass.
Agent `8d9f196ceea1...` / `4b2aa4744e96` deployed; API/Web same images/containers.

Earlier epoch-2925 recovery did not cure the cause: old agent failed again in
epoch 2926 after 16 VERIFIED/one new UNVERIFIED. All thirteen unknowns retained.
After actual clean stops, a preliminary recovery rehearsal correctly refused
15 unstarted jobs. Preserved its full copy; existing product obsolescence checks
cancelled exactly those stale never-claimed execution jobs, not standing policy
or unknowns/fence. Fresh post-maintenance copy rehearsal then passed. New exact
decision `b106cc46-8d9f-4704-8644-3bdf671e2262` at **13:35:16.073Z** covers only
epoch 2926. Checked backup:
`reconciliation-20261110-epoch2926-ready/before-live-reconciliation.db`. Schema,
eleven post-maintenance tables and five old receipts unchanged, integrity/FKs/
profile valid, old jobs retried zero. New agent then unchanged API/Web restarted;
no reset/reimport/new consent,
trust/secret/network change or v7 activation. Original SSH failure classifications
are not rewritten. See [SSH Session Idle Budget](manual/ssh-session-idle.md).

Actual post-receipt read **13:36:26Z** preceded new work. Epoch **2927** actually
released at **13:39:53.445Z**, **28 VERIFIED ADDs** (groups 16/12), one exact
pre-write DEFER and real terminal settlement, elapsed **216.921s**. It crossed
the former failing group boundary without a new SSH login. Read-only epoch 2928
also settled. At **13:40:53Z** original task **25,206 VERIFIED/32,425**, ten
reviewed/present, **7,209 outstanding**, ready/no error/zero unresolved attention.
At 13:40:46Z integrity ok, eight original authority/protection/inventory hashes
and all thirteen unknown rows unchanged; six receipts expected, zero pending
schema objects, normal epoch 2929 LEASED. The last unknown now has a separately
VERIFIED new attempt; its original outcome remains unknown. Web 200/anonymous 401
checked. Local scheduling BUSY recovered; contention is not fixed. This is bounded
idle-fix continuation evidence, not speedup/full-list/production/v7 acceptance.

**Deferred retry-child replacement (2026-11-10, source-only).** Original tracked-v7
claim plus exact pre-write DEFER and subsequent cancellation now permits a fresh
child of the original confirmed-absent predecessor. Require original identity/
group/owner/epoch/visit, literal write_sent=false, exact transition audits and
unchanged binding, no ACK/pending membership/unknowns. New causal complete absence
must follow every replaced child; original current root/policy/protection/lease/
freshness/backoff/hourly checks remain at admission and claim. Old jobs/requests
are not replayed, renewed or relabelled. Retention keeps original actual claim
visits even when admission and claim occurred in different visits, and corrupt
replacement proof refuses deletion. No schema/default/configuration change,
deployment/restart, authority/receipt/reset/reimport or test device write.

Focused **62 passed in 14.23s**, including 26 new cases and actual synthetic
worker discovery/confirmation; shared retry/worker/ledger/dispatch/recovery set
**343 passed in 104.69s**. Ruff/compileall/diff pass. Clean full Python regression
**3563 passed in 631.10s**.
No Rust/browser run or live v7 acceptance is claimed. Configured runtime remains
v6; ordered pending/recovery and fresh-store activation are unfinished. See
[Deferred First Confirmation](manual/deferred-confirmation.md).

Earlier read-only lab at **13:08:18Z**: integrity ok, nine post-recovery authority/
protection/inventory/recovery fingerprints unchanged. However, the original v6
import is held at **ATTENTION epoch 2925** after a new SSH shell send failure.
One new UNVERIFIED job `68dbe319-361b-509c-b557-6698ff9961c6` (151.230.131.112)
retains uncertainty; total unknowns twelve, one unresolved. Original task has
**25,162 VERIFIED/32,425**, ten reviewed/present unknowns, one new unverified,
7,252 outstanding and one attention item. Epoch-2921 receipt cannot recover it.

Separate existing extended-v6 reconciliation was rehearsed on an actual private
copy, then applied at **13:20:14.995Z** only after actual API/Web/agent exit 0,
fresh review and exclusive checked backup. Decision
`921ebe04-5283-42be-9d1a-9eab92915739` covers exactly 17 claims of epoch 2925,
16 VERIFIED/one UNVERIFIED; zero old jobs retried. Live schema, eleven original
data tables and four prior receipts are unchanged, all twelve unknowns retained,
integrity/FKs/profile valid. Backup:
`reconciliation-20261110-epoch2925/before-live-reconciliation.db`. Same original
API/agent/Web images/containers restarted, no new deployment or v7 selection.
Actual post-receipt productive-cycle acceptance is being observed; startup/ACKs
are not success. This does not fix the underlying SSH failure or SQLite contention.

**Exact pre-write-DEFER recovery (2026-11-10).** Separate explicit
`--extended-v6 --prewrite-defer` inspection/apply supports 17–64 system ADD
claims with one final exact expired/cancelled pre-write DEFER and otherwise
VERIFIED/NOOP. It preserves every original outcome/request/authority, refuses
ambiguous/missing/acknowledged/foreign proof and records a distinct immutable
full-scope marker before exact same-epoch release. Existing quiescence, fresh
whole-DB review, exclusive checked backup, original-root checks and post-receipt
fresh-read barriers remain. Retention preserves all proof; old API images refuse
the new optional profile. No automatic recovery, old RPC replay or v7 activation.

Final focused recovery/history set **116 passed in 45.42s**; Ruff/compileall/diff
pass. Candidate API `20be29303cc7...` built and exact four source hashes matched;
configured non-executing preflight passed. Rehearsal on a consistent actual lab
copy passed epoch 2921/all 33 claims: 32 VERIFIED/one CANCELLED, zero jobs retried.
All eleven original data tables and prior recovery receipts are unchanged, DB
integrity/profile valid. Clean full Python regression **3537 passed in 614.88s**.

Live apply completed at **11:58:02.571Z**, only after actual API/Web/agent exit 0,
fresh review and exclusive checked backup. Decision
`5d4551f5-609e-45f8-9587-b06d352e9e66` released only epoch 2921 and installed the
distinct optional marker; all eleven original tables and all three prior receipts
were unchanged before restart. API `20be29303cc7...` / `6e9af86250a3` is deployed;
same agent/Web images restarted unchanged, all three overlays retained. Older
API image `lab-pre-prewrite-20261110` is an archive, not a compatible rollback.
Private backup: `prewrite-recovery-20261110-epoch2921/before-prewrite-recovery.db`.

Actual post-receipt read at 11:59:13Z preceded new work. Epoch **2922** released
at 12:02:27.965Z with **24 new VERIFIED ADDs**, actual settled shared session
203.869s. The old deferred job stays CANCELLED; a fresh job for its address is
VERIFIED. At 12:03:32Z original task **25,116 VERIFIED/32,425**, ten reviewed/
present unknowns, **7,299 outstanding**, zero unresolved queue attention; normal
epoch 2923 active/LEASED. At 12:03:03Z integrity ok, eight original authority/
protection/inventory fingerprints and all eleven unknown rows unchanged; receipt
count four is expected. A local scheduling BUSY recovered, but maintenance expiry
also hit contention and status retained a database-lock error. This does **not**
fix SQLite contention or establish speedup/whole-list/production/v7 acceptance.
Web health 200/anonymous 401 checked. No new Rust/browser run. See
[Exact Pre-write-DEFER Recovery](manual/prewrite-epoch-recovery.md).

**Deferred restoration and ready device/fleet cleanup (2026-11-10, source-only).**
Later causal absence after OBSERVED_PRESENT can create a new ordinary managed
attempt, retaining 300-second/three-per-hour bounds and all original root/current
policy/protection/cancellation/device/lease/freshness/uncertainty checks. A retained
later VERIFIED/NOOP/OBSERVED_PRESENT supersedes only strictly earlier known
absence in the exact same standing scope for scheduling; original evidence and
outcomes remain unchanged. Newer absence still uses explicit fresh retry. Ready
cleanup refuses awaiting confirmation before any retirement/admission; after
confirmation, fresh frozen whole-scope consent atomically retires policy and
enqueues shared REMOVE. Ordered inspection reports readable refresh/review
guidance, no token or RUNNING predecessor for pending confirmation.

New synthetic lifecycle **23 passed in 11.94s**; final focused lifecycle/shared
dispatch/discovery/removal/retry/worker/scheduler/Web set **342 passed in 85.16s**.
Browser/Node **88 passed in 147.93s**; Ruff/compileall/diff pass. Clean complete
Python regression **3515 passed in 613.08s**. No Rust change/run, DDL, selector/default/configuration,
authority, deployment/restart or test FTD write. Current configured API/client/
agent still refuse v7. Ordered pending capture/promotion, compatible deferred
recovery, claimed/deferred retry-child replacement and configured fresh-store
lab activation remain unfinished.

Earlier read-only lab at 10:02:21Z (superseded by recovery above): integrity ok, all nine original fingerprints and
eleven unknown rows unchanged, zero pending-schema objects. Original import
**25,092 VERIFIED/32,425**, ten reviewed/present unknowns, 7,323 outstanding.
It is held at **ATTENTION epoch 2921**, not progressing: final shell read/settlement
failed after 32 VERIFIED claims and one exact pre-write DEFER, later CANCELLED
on authorization expiry. No new unknowns, but zero queue attention does not mean
the device fence is healthy. Existing extended recovery refuses this mixed
claimed scope; no receipt, row or guard was changed to fit it. Implement compatible
proof-based recovery next, preserving original task and all outcomes. Same API
`52e05efca40d...`, agent `e8cdc9925a8d...`, Web `b86fac92f284...`; not deployed.

**Continuous deferred scheduling and Queue presentation (2026-11-09, source-only).**
Explicit default-disabled `DeferredContinuousDispatcher` schedules a causal full
read after actual pending handoff, or after confirmed-absence backoff eligibility,
without waiting for periodic refresh or sleeping inside SSH. Bounded rotating
advisory scans retain shared exponential/hourly limits and all original worker
authority/root/protection/cancellation/lease/uncertainty checks. Paused mutations
still allow confirmation reads. Pending settlement cannot satisfy browser demand
or reset freshness. Existing pool/priority/backoffs remain. Queue UI shows neutral
awaiting/observed/absence/retry states, not false success/attention or running
animation. True device errors/unknowns remain prominent; status GET/visual timers
do not create work. Current configured runtime/client/agent still refuse v7.

Focused **190 passed in 66.15s**, browser/Node **88 passed in 114.97s**;
Ruff/compileall/diff pass; clean complete Python regression **3492 passed in
559.54s**. Final new scheduler set **10 passed in 10.69s**. Ten new synthetic
scheduler tests include automatic confirmation/retry, paused restart, causal
refresh-demand handling, millisecond margin and bounded rotating scans without
authority. No Rust change/run, live DDL/deployment, original-import/authority/
unknown/recovery change or test FTD command. Ordered managed/fleet cleanup,
deferred recovery, later disappearance restoration, claimed/deferred retry-child
replacement and deliberate configured fresh-store activation remain before
bounded lab acceptance. See [Deferred First Confirmation](manual/deferred-confirmation.md).

Read-only 19:18:44Z lab: integrity ok, all nine original fingerprints and eleven
unknown rows unchanged, normal epoch 2687 LEASED. At 19:22:18Z original import
**17,583 VERIFIED/32,425**, ten reviewed/present unknowns, 14,832 outstanding;
ready/no error, recovery running, zero unresolved queue attention, null retention
error and zero pending-schema objects. Existing API/agent/Web containers/images
remain unchanged. Earlier numeric BUSY scheduling recovered automatically and
maintenance expiry contention was observed, not eliminated by this increment.

**Explicit deferred worker (2026-11-09, source-only; not configured live mode).**
Default-disabled `DeferredParallelSynchronizer` composes an exact fresh execution
profile with matching strict tracked-v7 transport. Separate deferred queue/session
subclasses admit only v7; ordinary grouped selectors remain v5/v6. One read
identity atomically confirms all bounded prior groups before observation/freshness
publication, then feeds guarded fresh retry and normal discovery. Last-group
END_PENDING commits exact original handoff/release without another read or false
verified/freshness progress; intermediate groups retain strict verification.
Original completion does not release a successor's lease. Priority refresh,
REMOVE and protection flush at command boundaries; stop/pause/cancellation and
caller drain retain real terminal evidence. Lost scope/ACK/settlement or local
handoff failure remains unknown/fenced. Internal waiting/retry metadata is exposed
without new failed jobs, not yet projected into the public UI.

New **31 synthetic tests pass in 13.37s**, including multi-device overlap,
restart/confirmation before publication, atomic multi-group rollback, fresh retries,
successor fencing, NOOP scope, cancellation drain and 64-attempt visits (48 strict
VERIFIED plus 16 awaiting). Final focused shared worker/queue/pending/parallel/
continuous/timing **245 pass in 62.62s**; Ruff/compileall/diff pass. Clean full Python
regression **3482 passed in 575.63s**. No Rust/browser run is claimed. These are
synthetic execution checks, not live FTD throughput/load
acceptance. No lab service/schema, `.env`, authority, original import/recovery or
device commands changed. Configured service/high-level client/agent still refuse
v7. Continuous confirmation/wait scheduling, public UI/configuration, ordered
managed/fleet removal, deferred recovery, later disappearance restoration and
claimed/deferred retry-child replacement remain unfinished. See
[Deferred First Confirmation](manual/deferred-confirmation.md).

Read-only lab 18:53:05Z: integrity ok, all nine original fingerprints and eleven
historical unknown rows unchanged; normal epoch 2679 active/LEASED. At 18:55:20Z
original task **17,324 VERIFIED/32,425**, ten reviewed/present unknowns, 15,091
outstanding; ready/no error, recovery running, zero unresolved queue attention,
retention_error null and zero pending-schema objects. Exact API/agent/Web images/
containers are unchanged and running. No live v7 or throughput acceptance follows.

**Confirmed-absence fresh admission (2026-11-09, source-only; no configured retry loop).**
Internal default-disabled `PendingRetries` admits 1–16 new jobs after exact settled
CONFIRMED_ABSENT predecessors. It retains original outcomes and standing consent,
new attempt/job identities and immutable original-absence/read/visit/audit links.
Full original root/current intent/revision/protection/cancellation/device/lease/
uncertainty/queue checks remain at admission and claim. Backoff 5/10/20/40/60s and
12 retry admissions per device/IP/rolling hour return typed next-eligible UTC
waits, not false failure/attention. Same first-confirmation read may be reused
only with identical full evidence and existing freshness; new reads remain causal.
Only never-claimed cancelled children may be replaced; claimed/deferred, sent or
unknown children retain their holds. Original delegation expiry is not renewed;
a new bounded execution request derives only from still-current standing consent.
Atomic late-failure rollback preserves all earlier outcomes. Retention now keeps
all linked queue/request/audit/visit proof, refusing corrupt bindings before any
deletion while unrelated expired display history still purges.

The explicit fresh-empty execution schema includes this immutable provenance;
older experimental layouts refuse rather than convert. No live schema/profile,
images, `.env`, original import/authority or recovery decision changed. Current
coordinator/configuration/client/grouped queue/agent still refuse this profile/v7.
Matched worker/priority/removal/UI and later disappearance restoration for this
new mode remain unfinished. No speedup or live v7 acceptance is claimed. See
[Deferred First Confirmation](manual/deferred-confirmation.md). Final focused
profile/retry/store/history **144 pass in 19.20s** (36 new retry cases), with
Ruff/compileall/diff pass. Query-only current-source validation of a separate
consistent lab copy passes the exact existing profile and all **four full roots /
32,430 members**, integrity ok, zero local changes and zero pending-schema objects.
This is compatibility evidence, not execution/throughput or live v7 acceptance.
Final read-only 18:25:40Z comparison: integrity ok, all nine original fingerprints
and eleven historical unknown rows unchanged; normal epoch 2671 active/LEASED.
At 18:25:46Z original task **17,050 VERIFIED/32,425**, ten reviewed/present unknowns,
15,365 outstanding; ready/no error, recovery running, zero unresolved attention,
retention_error null and zero pending-schema objects. Exact API/agent/Web images/
containers remain unchanged and running. Clean final full Python regression
**3451 passed in 574.10s**; Ruff/compileall/diff pass. No Rust/browser run or live
v7/throughput acceptance is claimed for this Python-only increment.

**Fresh deferred queue handoff (2026-11-09, source-only; no configured worker activation).**
Internal `PendingExecution` implements exact settled-v7 group handoff into real
AWAITING_CONFIRMATION job/attempt states and releases its original live lease
in the same transaction. A new visit's complete causal read atomically settles
OBSERVED_PRESENT/CONFIRMED_ABSENT, original-identity queue/attempt audits, request
closure and captured import cancellation results. No created occurrence/import
origin, VERIFIED success, unknown replay or new ADD is inferred. Cancellation
keeps confirmed-present policy and retires only exact absent cancelled targets
without attention; protection retirement stays final. Pending/known-absence retry
work remain outstanding, and linked evidence survives retention. SQL guards and
fresh full-profile/binding/lease checks retain fences after any partial failure.
This profile requires explicitly paused/quiescent **empty execution tables**;
even VERIFIED history refuses initialization. No legacy converter or current-DB
replacement. Old writers and current coordinator refuse it; ordered-removal/
recovery combinations and retry/backoff/worker/priority/UI integration remain
unfinished. Current configuration/client/grouped queue/agent still refuse v7.
No live schema, images, `.env`, original import/authority or recovery decision
changed. New **36 tests pass**; final focused set **249 pass in 25.17s**;
Ruff/compileall/diff pass. Clean full regression **3415 passed in 544.57s**.
Final read-only 17:46:29Z lab:
integrity ok, all nine original fingerprints and eleven unknown rows unchanged,
normal epoch 2660 active/LEASED, not global idleness. Exact API/agent/Web images/
containers are unchanged and running. At 17:42:29Z original task **16,643
VERIFIED/32,425**, ten reviewed/present unknowns, 15,772 outstanding; ready,
last_error null, zero unresolved attention and zero pending-schema objects. See
[Deferred First Confirmation](manual/deferred-confirmation.md).

**Durable pending evidence (2026-11-09, source-only; not a completed worker mode).**
New `PendingConfirmations` retains immutable terminal-session, original ordered
attempt/job/claim/ACK membership and first complete observation records. Explicit
paused/quiescent initialization only; no startup/GET DDL, CLI or public route.
Recording validates the actual typed v7 terminal scope, original managed root/
delegation/audit and live lease before/after atomic insertion. Later complete
same-device reads must start strictly after recorded settlement and within
120 seconds of classification; stale/partial/future/overlapping evidence refuses.
Exact snapshot identity/content is retained, first verdict cannot be replaced,
and restart inspection distinguishes awaiting/present/confirmed absent without
claiming original creation. Old RUNNING jobs still fence release; original jobs,
attempts, authority/protection/cancellation waits, occurrence provenance and
progress are unchanged. No retry, automatic unknown reconciliation or new
mutation is authorized. Current high-level client/queue/configuration/agent
still refuse v7. No laboratory schema/runtime/`.env` change, deployment, reset,
reimport or device test command. Final ledger **55 tests pass**; final focused
persistence/transport/protection/cancellation/lease set **270 pass in 70.15s**;
Ruff/compileall/diff pass. Full regression finished **3378 passed plus one obsolete
test expectation** in 516.83s: the old-reader simulation dropped whichever option
was last instead of explicitly omitting the extended profile. Corrected that
simulation, not product admission; corrected compatibility +55 ledger cases
**56 pass in 7.73s**. No second clean full run is claimed. Read-only
16:14:19Z comparison proves integrity ok, all nine original fingerprints and all
eleven unknown rows unchanged. At 16:14:36Z original task **15,793 VERIFIED/32,425**
plus ten reviewed/present unknowns, 16,622 outstanding, zero unresolved attention,
ready/no error and zero new pending-schema objects. Normal epoch 2633 was
active/LEASED, not global idleness. Queue states/release/current-policy fresh retry,
UI/priority/protection/cancellation integration and live acceptance remain next.
See [Deferred First Confirmation](manual/deferred-confirmation.md).

**Deferred-confirmation transport foundation (2026-11-09, implemented, not deployed/activated).**
The separate tracked-v7 `END_PENDING` ends 1–16 exact acknowledged additions
without another Cisco read. Status 06 is not verification/presence/creation;
the low-level Python client returns a distinct settled-pending value only after
exact ordered scope and real terminal settlement. Lost/malformed ACK/receipt/
settlement closes without fallback or resend. Existing versions 1–6 and their
verification are unchanged. Pending writes still block plain END/snapshot/REMOVE;
v6 time/attempt/command/sequence bounds remain, and mutated sessions never gain
read-only lookup recovery. Shared vectors, synthetic Rust consoles and real
Unix-socket peers exercise success, refusal, no extra command and cleanup failure.
Focused initial Python wire set 146 pass; final transport/worker/snapshot/config
set **283 pass in 18.51s**; Rust 95 unit +7 config +4 shutdown
pass, locked release build and all-target Clippy pass. Clean final Python full
suite: **3324 pass in 527.36s**; one obsolete unknown-version=7 expectation was moved
to 8 (v7 now reserved for this transport). No runtime feature is enabled: API
configuration/high-level client/grouped queue and agent configuration still
refuse selecting v7, with agent admission failing before inventory/SSH. No DDL,
old-job release/relabel/replay, current authority, `.env`, service deployment or
test device write. Lab still runs API 52e05efca40d and agent e8cdc9925a8d on v6,
with the same original import. Durable pending ledger, causal confirmation,
known-absence retry, UI and controlled live acceptance remain the next slice;
no speedup or complete cross-session workflow is claimed.
The actual release binary also passed isolated synthetic v6 preflight and refused
v7 with all existing ADD/group gates enabled; neither run bound a socket or used
live inventory/credentials. No source-only build replaced a laboratory image.
Final 15:42:56Z read: integrity ok, all nine original authority/protection/
inventory/recovery fingerprints and all eleven unknown rows unchanged. At
15:44:12Z same task **15,502 VERIFIED/32,425** plus ten reviewed/present unknowns,
16,913 outstanding, zero unresolved attention, no error/recovery running. The
existing coordinator automatically recovered a numeric scheduling BUSY at
15:43:33–38Z; no v7 command/activation or incident decision was submitted.
See [Deferred First Confirmation](manual/deferred-confirmation.md).

**Grouped result-storage resilience (2026-11-09, deployed; bounded observation in progress).**
ACK and ADD-result persistence now use a DB-only callback on fresh local write
transactions. Retry only numeric BUSY after failed pre-write BEGIN or explicit
successful rollback of the still-open original transaction: three attempts,
2s lock waits, 50/150ms backoff, 7s retry-start window. No repeated agent RPC,
claim, new authority, schema/profile/gate/deadline change or automatic unknown
replay. Legacy/global result paths keep their existing transaction behavior.
Both original executor checks and all original binding/result guards re-run.
Commit ambiguity, failed rollback, validation/lease/non-BUSY errors and exhausted
bounds retain ordinary held/unknown handling; earlier VERIFIED results remain.
Real competing-writer tests cover ACK/result and one-session/no-resend behavior;
numeric fault tests cover rolled-back partial writes, unknown commit, lease
expiry, malformed error codes and partial-group uncertainty. Initial focused
60 checks pass; final storage/group/lease/recovery set: **161 pass**; unchanged
legacy/global paths: **127 pass**. Clean final full Python suite: **3285 pass in
527.10s**. Ruff/compileall/diff pass. API-only
`52e05efca40d...` / `7d82c196f5cc` is deployed after the old API actually exited
0 with stopped epoch 2613 IDLE, zero RUNNING, integrity ok and all nine original
authority/protection/inventory/recovery fingerprints plus all eleven unknown
rows unchanged. Compatible rollback: `ftd-shun-api:lab-pre-result-retry-20261109`.
No Web/agent restart, task recreation, receipt reuse or data reset occurred.
At 15:14:52Z original task 15,231 VERIFIED/32,425 plus ten reviewed/present
unknowns, zero unresolved attention, normal startup epoch 2614 active. This
startup alone was not new write settlement. Subsequent retained audit proves
epoch 2614 released at 15:16:32.777Z with 15 VERIFIED additions; epoch 2615
continues the same import after a fresh read. At 15:17:20Z original task
15,246 VERIFIED, no new unknown/attention, integrity ok, original eight authority
fingerprints and all eleven historical unknown rows unchanged. Web health 200/
anonymous 401 pass. Coordinator-local scheduling BUSY recovered normally in
that visit; no new result-storage retry was observed or live lock induced.
Real ACK/result contention acceptance comes from the competing-writer tests,
not an invented live fault. Later epoch 2615 actually released at 15:20:00.384Z
with **33 VERIFIED**, following startup's 15: **48 new verified ADDs** total.
At **15:20:34Z** original task **15,279 VERIFIED/32,425** plus ten reviewed/present
unknowns, 17,136 outstanding, zero unresolved attention; normal epoch 2616 active,
fresh read and no device error. Final 15:20:56Z check: integrity ok, all nine
original authority/protection/inventory/recovery fingerprints and all eleven
unknown rows unchanged. This is bounded healthy continuation, not a throughput
improvement/full-list acceptance or live induced contention test.
See [Local Result Storage Retry](manual/result-storage-retry.md).

**Extended v6 offline recovery (2026-11-09, deployed; original import resumed).**
Post-pause read-only inspection found original epoch 2600 ATTENTION: 26 retained
v6 managed ADD claims, 16 VERIFIED and 10 UNVERIFIED after local SQLite BUSY.
At initial inspection the original task had 14,821 VERIFIED plus ten unresolved,
17,594 outstanding;
raw unknown total 11 includes one previously reviewed historical record. No new
import, replay, state reset or outcome change. Services initially restarted after
the host pause but correctly retained the hold. A new checked private archive is
retained at `private-backups/extended-v6-20261109/source-online.db` in the state
volume; integrity/foreign-key checks pass. Old temporary `/tmp` evidence from the
previous host session is no longer present; do not claim it remains available.

The new code adds explicit `--extended-v6` inspection/apply for 17–64 matching
system ADD claim/result pairs. Default 1–16 limits and all original validation,
offline/fresh-review/backup/whole-scope/unknown preservation remain. An optional
immutable marker profile binds compact exact claim tuples within the existing
16-KiB receipt limit; old writers refuse it. No startup/GET migration/recovery,
Cisco CLI/agent change, new authority, credential/network/auth change or automatic
unknown retry. Synthetic 17/26/64 worker evidence and refusal/rollback tests pass;
focused recovery/lease/batch/claim set: 195 pass; final guard/rollback set: 77
pass. Clean final-source full Python suite: **3263 pass in 500.21s**. Two independent actual-copy
rehearsals passed (final receipt 5931 bytes), retaining all original jobs,
attempts, policy and old receipts; integrity/foreign-key checks pass. Deferred/
nonterminal, missing, manual/REMOVE/FAILED/foreign scope still refuse.

After actual API/Web/agent exit 0 and a fresh checked exclusive backup,
decision `ed150402-84bc-407b-a1b2-23982d625ca0` at **14:30:43.356Z** reconciled
only epoch 2600. All original 26 outcomes, eleven raw unknown jobs, attempts,
requests, policy tables and old receipts are unchanged. The new compact receipt
is 5926 bytes; stopped DB is IDLE epoch 2600, integrity ok. Its private archive is
`private-backups/extended-v6-20261109/before-live-reconciliation.db` in the state
volume. Compatible API `d3005b86a025...` / `c8bb2950bdce` is deployed; unchanged
agent `ea9085b90bf5` and Web `f42288374e68` restarted. Built-image non-executing
checks pass both before and after marker activation. The original API image is
retained as `ftd-shun-api:lab-pre-extended-recovery-20261109` for evidence, **not**
as a compatible rollback writer. Older images must refuse the new marker profile.

The complete fresh read at **14:31:33Z** is strictly after the decision; normal
epoch 2601 started original-policy work without a new hint/import/consent.
Settled epochs **2601/2602 VERIFIED 33/32** new ADDs, with actual release and
one exact pre-write DEFER each: **65 in 405.906s, 9.61/minute** including the
gap. This bounded unpaired observation proves continuation, not a speedup or
full-list/load acceptance. At **14:38:27Z** the original task has **14,886
VERIFIED** and ten reviewed/present unknowns (14,896 processed),
no unresolved queue attention, eight authority/protection/inventory fingerprints
and all eleven original unknown rows unchanged, integrity ok. Later presence
does not prove those unknown ADDs succeeded. Normal epoch 2603 is active/LEASED,
not globally idle. A coordinator-local numeric BUSY retry recovered automatically
in this sample without new uncertainty; it does not prove ACK/result-storage
resilience. Web health 200/anonymous 401 pass.
SQLite contention prevention and durable first confirmation remain follow-ups;
this increment does not automatically retry unknown writes or prevent all holds.
See [Extended Session Recovery](manual/extended-session-recovery.md).

**Bounded multi-group execution (2026-11-04, deployed; two complete lab visits verified).**
Explicit `FTD_SHUN_AGENT_BATCH_SESSION_VERSION=6` selects matching tracked API/
agent sessions: 240s/64 mutation attempts/256 CLI commands/sequence <=130, with
pending groups still <=16. Initial and fully verified/persisted/published group
reads can freeze new queue segments and admit fresh work, bounded to 64 new jobs/
256 checks per session and a 16-job device window. Per-target preflight, complete
original-root/current protection/lease/deadline/uncertainty checks, command-boundary
priority/cancellation and real final settlement remain. V5 stays default and its
frozen cutoff/120s/16-attempt contract is unchanged. No schema, task recreation,
consent renewal, credentials/trust/network or unknown-write retry. Compose agent
grace becomes 300s; API-first explicit drain remains required. Synthetic actual
worker tests run 64 addresses/four groups on one connection, interrupt the second
group for refresh/removal/protection/cancel/stop, and retain earlier verified
results plus later unknowns after a lost ACK. Focused Python 244 pass; final full
suite **3239 pass in 547.83s**; Rust **91 unit +7 configuration +4 shutdown pass**.
Locked release build, Clippy/fmt, compileall/Ruff/diff and both non-executing
configured preflights pass. Three-overlay Compose validation uses tracked example
interpolation without private env-file resolution; only Caddy publishes 443.
See [Multi-group Sessions](manual/multi-group-sessions.md).
At that checkpoint the offline tools refused epochs above 16 claims. The explicit
extended profile above now handles its narrowly proven scope; do not bypass old
tools or assume all crash cases are covered. Cross-session first confirmation
remains unfinished. The first full run had only two obsolete
unknown-version expectations (3237 pass); both were corrected to unknown 7 and
the clean final run above passes. API `c8e66dbd66c6...` / `7d02442055d0`, agent
`e8cdc9925a8d...` / `ea9085b90bf5` now select v6 in the known desk lab. Old API
and agent actually exited 0; stopped epoch 2591 IDLE, zero RUNNING/new unknown,
integrity ok and all nine original fingerprints unchanged. Rollback references
`ftd-shun-{api,agent}:lab-pre-multi-group-20261104` retained; no DDL or data reset.
Private lab `.env` selects 6; tracked example remains default 5/grouped false.
Web `f42288374e68` unchanged, health 200/anonymous 401. Startup at 13:59:12Z:
original task 14,567/32,425 VERIFIED, epoch 2592 active, cycle limit 64, integrity
ok/nine fingerprints unchanged, no new unknown. Startup is not complete v6
write/session acceptance or throughput gain. Retained four pre-change settled
epochs 2576–2579: 41 VERIFIED/290.777s (8.46/minute, includes a short visit),
not an isolated benchmark. Observation continues on the same original import.

Actual released epochs **2593–2594 each VERIFIED 33** addresses on one SSH
session, in groups **16/16/1**, with one exact before-write DEFER each and real
terminal settlement. Total **66 in 402.819s including the gap, 9.83/minute**;
including short startup 2592: 70/446.268s, 9.41/minute. This is a modest bounded
unpaired gain over the earlier 8.46/minute sample, not large-import acceptance.
At **14:07:10Z** original task **14,637/32,425 VERIFIED**, normal epoch 2595 active/
LEASED, ready, integrity ok/nine fingerprints unchanged, no new unknown or
ATTENTION. Raw old UNVERIFIED remains one; unresolved FAILED/UNVERIFIED zero,
reviewed history one, execution recovery running. Status 1.033s. Diagnostics for
the complete visits show ~116–117s agent calls and ~84s local work, including
~47–48s claim processing, ~13–14s group-result persistence and ~9s ACK persistence.
Logs are not proof of mutation/settlement; retained job/result/release evidence
supplies that proof. Next optimize that measured cost without deleting original
root/current eligibility checks, and finish compatible larger-epoch recovery and
durable first-confirmation contracts. No reset/reimport/cleared history/new fixture.

**Policy snapshot-capacity alignment (2026-11-04, deployed and read-checked).**
Bulk admission/refill, retained attempt capture and legacy restoration still
rejected more than 65,536 observed IPs, despite the complete reader's 200,000
entry bound and approved 100,000-pair imports. Candidate code imports the shared
decoder constant at all three boundaries. No truncation, input-cap increase,
schema/protocol/gate/agent change, new consent or device operation. Synthetic
tests exercise admission/discovery/capture at 65,537/95,081/200,000, over-limit
refusal and preserved present/suspended/type/completeness controls. The new
19-test focused set passes; combined dispatch/attempt/refill/restoration/transport
regression: **255 pass in 21.56s**, full suite **3213 pass in 556.07s**.
Compileall/Ruff/diff and configured non-executing preflight pass. API
`f8ab909fdb10...` / container `2f00c613a2c7` is deployed; compatible
rollback `ftd-shun-api:lab-pre-policy-snapshot-cap-20261104` retained. Web/agent
remain unchanged. A separate query-only profile of the original 32,425-member
root still finds full original-root validation dominant (cProfile-instrumented
root 1.022s, three profile validations 0.334s; not throughput or paired timing).
No validation is skipped/cached and no performance improvement is claimed.
Old API exited 0; stopped DB IDLE epoch 2493, zero RUNNING jobs, integrity ok and
all nine original authority/protection/inventory/recovery hashes unchanged.
Web `f42288374e68` / agent `e2d0128319c2` were not replaced. Deployed policy/
capture/restoration/decoder constants all equal 200,000. At 11:45:54Z original
task 13,412/32,425 VERIFIED, normal epoch 2495 active/LEASED, ready, integrity ok,
all nine hashes unchanged, no new unknown/ATTENTION and zero unresolved queue
attention. Fresh read 11:45:30Z; status 0.862s, Web 200/anonymous 401. This is
small-population read/startup acceptance, not live 200,000-IP write/throughput
acceptance. Original task, protected settings, old reviewed unknown and receipts
remain; no reimport/renewed consent or additional lab fixture.
This prevents a future capacity stop, not a measured throughput improvement.

**Quiet reviewed queue history (2026-11-04, deployed and checked).**
The retained reviewed unknown was still counted as an active queue warning.
Candidate status preserves raw outcomes but separates validated unresolved
`attention_counts` and a 20-row `reviewed_history` view from the same read
snapshot. Queue badge/warning use the unresolved projection, with conservative
raw fallback for old/inconsistent metadata; reviewed records remain in a quiet
collapsed history with original unknown outcome/reason and review timestamp.
Real attention moves above long progress/active lists. No DDL, job/attempt/audit
change, new review, replay, lease release or agent/credential/gate change.
Focused queue/reconciliation/API checks: 105 pass; browser 82 pass in 161.75s,
including quiet reviewed history, distinct later unknown warning, preserved
expanded history and no device demand. Compileall/Ruff/diff pass. The first
browser run had one obsolete order assertion after intentionally moving real
attention first; corrected and the complete browser rerun passes. Candidate
API/Web are `7a005907d019...` / `b86fac92f284...`; configured non-executing
preflight passes. A separate candidate read on the actual lab DB reports raw
UNVERIFIED=1, unresolved FAILED/UNVERIFIED=0, reviewed total=1 with the original
UNVERIFIED outcome retained. No device executor or new request started by that
check. Final full Python suite: **3194 pass in 532.53s**, browser 82 pass;
compileall/Ruff/diff pass. Old API/Web exited 0; stopped DB IDLE epoch 2472,
zero RUNNING jobs, unchanged nine original fingerprints, integrity ok. New
API/Web are started using all three overlays; agent unchanged. Final metadata
and auth/asset checks passed: deployed BFF reports raw UNVERIFIED=1 but unresolved
FAILED/UNVERIFIED=0, one reviewed UNVERIFIED history row and no unresolved rows.
Shipped JS matches checked source; new history template is present; Web health
200/anonymous 401. At 11:17:15Z the original task is 13,168/32,425 VERIFIED,
normal epoch 2474 active/LEASED, integrity ok, all nine original fingerprints
unchanged and no new unknown/ATTENTION. API/Web containers `15830248969b` /
`f42288374e68`; agent remains `e2d0128319c2`. No schema, outcome or recovery
decision changed. Reload already-open pages once to load the new browser code.

**Evidence-scoped execution recovery (2026-11-04, deployed; bounded continuation verified).**
Overnight diagnosis: the original import reached 12,582/32,425 VERIFIED before
the local coordinator stopped on SQLite `database is locked`; last complete
read 03:13:16Z. Device epoch 2423 is IDLE, zero RUNNING/new unknown jobs, integrity
ok, and the one already reviewed historical UNVERIFIED remains retained. No
import cancellation, new authority or recovery decision was submitted.
The candidate API now retries only numerically proved SQLITE_BUSY during local
scheduling with capped 5–60s exponential backoff, preserving active device tasks,
demand and all original uncertainty/authority. Non-BUSY failures still stop and
drain. API/BFF/Status/Queue expose automatic retry versus stopped execution and
operator guidance, without a restart/replay endpoint. No DDL/agent/gate/secret/
network change. See [Execution Recovery](manual/execution-recovery.md).
Validation: full Python 3190 pass in 540.08s, focused lifecycle/recovery 244 pass,
final numeric classification checks 10 pass, browser 78 pass (including a real
Chromium retry/stopped/recovered scenario with no submitted demand), compileall/
Ruff/diff pass. Initial overly short synthetic timing assertion was corrected to
measure actual minimum backoff intervals; final focused checks pass. Two stalled
sandbox-only test runs were terminated and rerun with normal local socket/thread
support; no product process was affected. The built API non-executing preflight
passes, with no dispatch/migration.
Old API/Web exited 0; stopped DB integrity ok, IDLE epoch 2423, job counts and all
nine original authority/protection/inventory/recovery fingerprints unchanged.
API `639135b3f440...` / Web `7e10ec88e7b5...` now run; agent container/image remain
unchanged. Rollback references: `ftd-shun-{api,web}:lab-pre-storage-retry-20261104`.
At 10:09:55Z, execution recovery reports running, refresh enabled, new complete
read 10:09:48Z, no error, original task still 12,582/32,425 with 16 rolling queued
members. This startup/read is not yet proof of new verified additions. No fence
recovery decision, task recreation, old-outcome change or new consent occurred.

Post-update epoch 2424 completed read-only, then epoch 2425 settled with 14
VERIFIED ADDs, 14 acknowledgements and one exact pre-write DEFER in 89.583s.
At 10:12:02Z the original task is **12,596/32,425 VERIFIED**, 19,829 outstanding;
normal epoch 2426 active/LEASED, not globally idle. Integrity ok, all nine original
fingerprints unchanged, no new unknown/ATTENTION; the historical reviewed unknown
remains. Web health 200/anonymous 401; shipped JS matches the checked source.
Contention/retry acceptance is synthetic; no live DB lock or outage was induced.
This increment restores resilient scheduling, not large-import throughput or
general automatic unknown-write recovery.

**Quiescent managed-ADD reconciliation (2026-11-03, deployed; bounded lab checks passed).**
A separate offline command reviews the whole held ADD epoch, requires stopped
API/Web/agent, an exclusive checked backup and a fresh whole-DB digest. The new
optional immutable profile retains every original unknown job/attempt/audit,
policy and protection, binding only the exact reviewed unknowns to one epoch
release. Future dispatch needs a complete post-receipt read and current standing
authority; old jobs/delegations are never replayed or renewed. Manual/REMOVE/
failed/foreign/pending/partial evidence refuses. Managed views distinguish a
reviewed historical unknown from an unresolved hold; no creation is inferred.
3170 full Python checks pass, plus 53 final focused and 75 browser checks;
compileall/Ruff/diff pass. Actual-dataset rehearsal preserved all original
outcomes and refused the old verified-only tool. API/Web/agent actually exited
0 before activation; a checked exclusive backup and a fresh whole-DB review
preceded the exact epoch-2060 decision at 18:20:30.926Z. Original nine claims /
one unknown, policy/protection/inventory and older recovery receipts remain.
Zero old jobs replayed or relabelled. The new matching runtime is API
`517de8921634...`, Web `45392bd7edec...`, v5 agent `d972adf099df...`.
Both configured non-executing preflights pass; Web 200/anonymous 401. Post-receipt
fresh reads and original import continuation are confirmed. Epochs 2062–2064
each VERIFIED 14 new ADDs: **42 in 258.069s (9.76/min)** across the three complete
write visits, or 9.28/min including read-only startup. Prior small v4 sample was
8.18/min; this is a bounded unpaired gain, not whole-list/production acceptance.
Actual native v5 sessions use two complete reads rather than four. Timing is
diagnostic; original per-epoch job/terminal/release audit proves progress.

18:26:45Z: original task 7,587/32,425 verified, 24,838 outstanding; one old
reviewed UNVERIFIED remains retained, no new unknowns/ATTENTION, normal epoch
2065 active. Integrity ok, eight original policy/protection/inventory hashes
unchanged; recovery ledger has two retained receipts (old and new). Status
0.729s. Larger batches remain deadline-dependent, not a guarantee of 16.
See the new manual for compatibility/rollback; no old image can write the new
profile. More throughput and cross-session first-confirmation remain follow-up.

Final bounded sample includes **all first five** write epochs 2062–2066:
14 VERIFIED each, **70 in 429.536s (9.78/minute)** including gaps, each with one
exact pre-write deferral rather than a fifteenth success. Latest 18:28:36Z:
**7,615/32,425** verified, 24,810 outstanding, integrity ok, original eight hashes
unchanged, no new unknowns/ATTENTION, status 1.056s, normal epoch 2067 active.
The reviewed pair's distinct new attempt is now VERIFIED from a post-receipt
complete absence read; its original job remains UNVERIFIED with unchanged
cancelled/expired delegation. This verifies the reviewed desired-state path,
not retroactive success or general automatic uncertainty recovery.

**Larger groups and shared terminal snapshot (2026-11-03, now deployed with reconciliation).**
The matching grouped API/agent selects tracked v5 with up to 16 pending addresses,
retaining v4's eight-address low-level contract. VERIFY_END returns exact group
proof plus a full bound snapshot and actual terminal settlement; the final read
now updates observations without an immediately redundant END read. V5 staging
is explicitly capped at 30s with a corresponding shorter admission reserve.
V5 receive-only local-processing wait is 30s, capped by remaining session time;
send/transfer stay 10s and v4's idle wait remains ten. Whole sessions remain
120s / 16 mutation attempts / 64 commands, and keep current
preflight, root, lease, protection, cancellation and priority checks. No schema,
new authority, credential/trust/network or public API change. Synthetic checks
cover full groups, old-version compatibility and lost/invalid terminal evidence.
357 focused Python tests and 99 Rust checks pass; locked release, fmt, Clippy,
compileall/Ruff/diff pass. Full regression: 3150 pass, two stale unknown-version
expectations corrected to version 6 and both pass on rerun; not a second clean
full run. Candidate API `ddae8a1863d2...` / agent `d972adf099df...` are built;
non-executing preflight results are recorded in the development log.

**Historical runtime blocker found before replacement:** the old runtime entered ATTENTION
epoch 2060, retaining one UNVERIFIED ADD after an agent EAGAIN idle receive
failure. An adjacent SQLite lock and local group settlement preceded it; timings
are diagnostic, not proof that the next ADD was never submitted. API stop exited
0 but the stopped DB was not IDLE. Aborted rollout; restarted exact old API
`124fad2d64df...` in its existing container, leaving old agent/Web unchanged.
17:37:25Z: original task 7,545 verified / one unverified, 24,879 outstanding;
integrity ok, all nine authority/protection/inventory/recovery hashes unchanged,
status 0.853s, Web 200/anonymous 401. Its `processed=7546` includes that one
unverified result and is not 7,546 verified addresses. A new private consistent
archive `managed-v2.pre-shared-final-hold-20261103.db` has integrity ok. The
compatible prior image pair is retained as `lab-pre-shared-final-20261103`.
No agent replacement, fence reset, reimport, request renewal or unknown replay.
Next resolve this exact retained case with a tested recovery contract; the
verified-only old recovery cannot release an epoch containing an unknown ADD.
The separate quiescent reconciliation above subsequently resolved the execution
hold while retaining the unknown result; the old verified-only receipt was not
used. V5 live measurements follow; no large-list acceptance is claimed.

Automatic restoration after later disappearance of a VERIFIED managed block is
unchanged. Cross-session first confirmation and retry of an ACKed but absent
first verification are not yet implemented: they need separate retained known-
absence/settlement evidence, not replay of an unknown write. Larger/longer sessions
and removal of per-target preflight are not part of this increment.

**Lower-allocation literal verification (2026-11-03, deployed).** Per-member
assigned-field checks avoid temporary tuples/generators, canonical source fields
avoid intermediate dict merging, and binary manifest scans reuse only bounded
device/class formatting bytes. Every original row/check/byte still participates
before every claim; no result/authority cache or changed input/digest/schema/
protocol/gate/deadline/verification boundary. Future-field/general JSON fallback
is retained. **163 focused Python tests pass**, including independent byte vectors,
scalar assignment corruption and all source/root checks.

Query-only comparison on the actual 32,425-member root: eight alternating pairs
after warmup in one SQLite snapshot, identical complete receipt/summary; median
**0.54397 -> 0.46669s (~14% lower)**. This is root verification wall time, not live import
throughput. A separate disposable 32K complete-claim profile confirmed one full
root check and eight complete profile validations per claim; none is removed by
this change. **3143 full Python tests pass in 511.13s**; compileall/Ruff/diff pass.
Final API image `124fad2d64df...` is built and configured non-executing preflight
passes. Prior compatible API retained as
`ftd-shun-api:lab-pre-literal-allocation-20261103`. Old API exited 0; stopped DB
IDLE epoch 2002, zero RUNNING/unknown work, integrity `ok` and nine original
authority/protection/inventory/recovery hashes unchanged. API-only update is
ready; initial task sample 7,063/32,425. Web/agent images and containers/config
are unchanged; Web health 200/anonymous 401.

Retained audit proves epochs **2004–2006 VERIFIED 10/10/9** with one exact
pre-write deferral each: **29 in 212.758s (8.18/minute)** including gaps. Startup
epoch 2003 separately verified five; all first four visits **34 in 258.344s
(7.90/minute)**. Larger batches are occasional, not a new configured bound.
Compared with the preceding small 7.93/minute write sample this is a modest
observed gain, not a controlled throughput benchmark or whole-list acceptance.
Full-session local claims take 13.610/13.468/12.485s for 11/11/10 attempted claims;
do not compare raw totals without accounting for different batch sizes.

Final 16:27:58Z: **7,092/32,425**, ready, no device error/FAILED/UNVERIFIED/
ATTENTION, integrity `ok` and nine unchanged hashes; normal epoch 2007 active,
not globally idle. Status 0.713s, same Web/agent containers. Next profile remaining
equivalent SQL/full-profile cost, retaining every root and validation boundary.
Private connection-local page-cache tuning showed little gain; no service cache/
memory change was deployed. Large-list execution remains too slow for acceptance.

**Agent CLI phase diagnostics (2026-11-03, deployed).** Agent cycle logs now
separate opening time and fixed `full_read` / `target_read` / `add` / `remove`
command durations/counts. Returned errors and cancelled futures are distinct;
normal envelope return is not semantic success or safe-replay evidence. Existing
tracked owner IDs provide diagnostic correlation without arguments/raw output.
No extra CLI, changed deadline/order/verification, wire/profile/schema/gate,
API/Web code, credentials/trust/network or authority change. **96 Rust checks**
(86 unit / 10 integration), locked release build, fmt and all-target Clippy pass;
**133 Python wire/session compatibility checks** pass. Two pre-existing test-only
unwrap/expect calls were replaced with checked fixture errors. No dependency
change. Built agent `08e5251f765c...` passes non-executing `--check-config`;
old compatible agent retained as `ftd-shun-agent:lab-pre-cli-timing-20261103`.
Agent-only rollout followed API exit 0 / IDLE epoch 1962 / no RUNNING or unknown
work, integrity `ok` and nine unchanged authority/protection/inventory/recovery
hashes. Old agent then exited 0 with joined shutdown before replacement. API
restarted on the same image/container; Web did not restart. Original task, config,
credentials/trust/network and authority were retained, not recreated/renewed.

Actual owner audit binds the new timing records to epochs 1964/1965: **9/9 VERIFIED**,
22 actual CLI commands each (9 target reads, 9 ADDs, 4 complete reads), no command
errors/cancellations and no pending verification at END. One exact no-command
deferral each is not counted as success. Opening **3.536–4.309s**; target reads
**14.711–14.937s**; ADDs **14.177–14.989s**; complete reads **8.706–9.338s**.
Paired API local work **25.046–25.356s**, including **13.016–13.248s** claiming jobs.
These are wall times, not isolated FTD CPU or permission to omit preflight.

Full two-write-epoch range: **18 in 136.248s (7.93/minute)**, still too slow for
large-list acceptance and not a claimed speedup from instrumentation. The initial
epoch 1963 additionally verified one address: all first three epochs **19 in
162.063s (7.03/minute)**. It was not a read-only startup, unlike the previous rollout.
At 15:45:08Z: **6,768/32,425**, ready, no device error/FAILED/UNVERIFIED/ATTENTION,
integrity `ok`, unchanged nine hashes. Active epoch 1967 is ordinary work, not
global idleness. Status 0.819s; Web health 200/anonymous 401. Next profile remaining
local claim/validation work while retaining all original-root/current checks.

**Productive session continuation and atomic status labels (2026-11-03, deployed).**
Successful settled visits with current-epoch terminal progress no longer wait five
seconds solely because the next command was deferred before sending. Empty/error/
held visits retain cooldown/backoff; new sessions still recheck all admission and
priority rules. Worker progress resets on bind; no new session capacity or replay.
Plain device/queue/managed/review/history statuses now share nonwrapping labels,
alongside existing colored badges. Explanations still wrap; wide tables/cleanup
labels scroll locally rather than widening the page. No schema/configuration,
authority, protocol, agent or device-profile changes.

Validation: **120 initial focused** and **77 final focused** Python checks pass;
the complete run had **3126 passed / 2 failures** from old literal HTML cell
assertions. Those assertions now count atomic status spans; both pass in the
final focused set and a separate `--lf` rerun (**2 passed**). No product failure
remains from that run. Final Node/Chromium checks: **75 passed**, including narrow
cells, wrapped descriptions and no page overflow in desktop/mobile light/dark.
Compileall/Ruff/diff and built-image configured non-executing preflight pass.
API/Web images `72d6ba21997c...` / `f00749a88b58...` are deployed after actual
API exit 0, IDLE epoch 1923, zero RUNNING/unknown jobs, integrity `ok` and unchanged
nine authority/protection/inventory/recovery fingerprints. Compatible rollback:
`ftd-shun-{api,web}:lab-pre-productive-continuation-20261103`. Agent/configuration
are unchanged. API ready, Web health 200/anonymous 401; startup epoch 1924 is
read-only, not counted as successful mutation throughput. Original task continues.
Retained audit proves epochs **1925/1926: 9/9 VERIFIED**, with one exact pre-write
deferral each, **18 in 135.529s (7.97/minute)**. The inter-session gap is now
**0.355s**, versus earlier 5.174/5.184s; no skipped settlement/admission check.
This small live sample confirms removal of the artificial pause, not whole-list/
100,000-address capacity or a controlled overall performance benchmark.
At 15:01:14Z: **6,446/32,425**, ready, device error null, no FAILED/UNVERIFIED/
ATTENTION, integrity `ok` and unchanged nine fingerprints. Normal epoch 1927 was
active; do not infer global idleness. Status sample 0.781s; served CSS/JS hashes
match tested assets. Original task and agent container continue unchanged.

**Exact original-root decoding (2026-11-03, deployed).** Per-member assigned
UUID checking now uses the equivalent canonical text predicate without allocating
and formatting UUID objects. Source JSON and binary pair-manifest construction
share each member's freshly parsed IPv4 instead of parsing twice. Every member,
byte, descriptor and receipt still participates in each complete root check;
no authority/result cache, schema, stored digest, protocol, gate or bound change.

Actual 32,425-member complete-root comparison in the built API, five alternating
pairs after warmup in one query-only snapshot, with captured previous verifier:
median **0.63679 -> 0.53923s (~15% lower)**; identical full root/receipt/summary.
This is verification timing, not live import throughput. Initial UUID-only paired
comparison was 0.63635 -> 0.57383s.

Initial focused **186 passed**; final frozen-byte-reference/UUID/root focused
**79 passed**; **3117 full Python tests passed in 519.76s**. Compileall/Ruff/diff
pass. API image `e00a76582543...` is built and configured non-executing preflight
passed. Prior compatible API retained as
`ftd-shun-api:lab-pre-root-decoding-20261103`. Old API actually exited 0; IDLE
epoch 1897, zero RUNNING/unknown jobs, integrity `ok` and nine original hashes
checked before replacement. Web/agent did not restart. No schema/configuration/
authority, new task, consent or fixture change.

After the settled read-only startup epoch 1898, retained terminal/release audit
proves write epochs 1899–1901 each **9 VERIFIED** and one exact pre-write deferral:
**27 in 216.366s (7.49/minute)** including gaps. The startup visit is excluded
from this explicitly write-epoch sample, not hidden as successful work. This
does not establish overall throughput improvement; remote-call time remains
42.06–43.85s versus local 24.74–27.48s in these sessions.
Bounded status at 14:32:18Z: ready, **6,251/32,425**, no device error/FAILED/
UNVERIFIED/ATTENTION, integrity `ok` and unchanged nine fingerprints. Web health
200/anonymous 401; status samples 0.806–1.160s. Original import continues.

The productive-session continuation change above addresses the previously
observed 5.174/5.184s gaps, with a measured 0.355s live replacement boundary.
Fixed CLI phase aggregates are now implemented/measured above. Next target is
remaining local claim/validation overhead. Whole-list/
load/production acceptance remains pending; do not remove guards for speed.

**Equivalent profile SQL and scoped result handoff (2026-11-03, deployed).**
Device-scoped claims/results re-read and validate their already resolved exact
attempt rather than repeating full resolution. Both complete executor/profile
boundaries and base audit validation remain; global/legacy resolution is unchanged.
Per-target commits, partial-failure retention, uncertainty, original-root and
current authority/time/protection checks are unchanged. No cache/schema/profile/
protocol/gate/deadline or authority changes.

Profile SQL factors request existence through the already validated whole member/
manifest/request chain only inside an existing transaction; autocommit retains
the independent join. A conditional pending-job existence query preserves the
same QUEUED/RUNNING requirement without pointless settled-job lookups. Query-only
paired measurements in one actual lab snapshot (eight alternating pairs): target
binding median **0.04021 -> 0.03679s**; attempt binding **0.01397 -> 0.00993s**.
These are isolated SQL measurements, not verified execution throughput.
Paired complete profile validation in the final built image: median
**0.06913 -> 0.06146s** over eight alternating pairs after warmup, one query-only
SQLite snapshot and identical profile results. This is not end-to-end speedup.

**3095 full Python tests passed in 509.07s**, plus **223 focused tests**, including exact-schema data corruption, autocommit
fallback, stale attempt/current delegation rollback and unchanged global path.
Compileall/Ruff/diff and built-image non-executing configured checks pass. API
image `cb8c07f85ede...` replaced only API after actual exit 0, IDLE epoch 1877,
zero RUNNING/unknown jobs, integrity `ok` and unchanged nine original fingerprints.
Prior API is retained as `ftd-shun-api:lab-pre-result-handoff-20261103`; Web/agent
did not restart. No schema/configuration or new task/consent/fixture change.
Retained audit confirms three completed epochs 1878–1880 with **9/9/9 VERIFIED**,
one exact pre-write deferral in each of the latter two: **27 in 212.379s,
7.63/minute**, including gaps. Nine-address result settlement took
**3.130–3.346s**, versus sampled prior **4.17–4.31s**. Claims still cost
13.652–13.979s and ACK persistence 1.904–2.270s. These are small live method/
throughput samples, not a controlled benchmark or whole-list acceptance.

Bounded status at 14:08:05Z: ready, **6,098/32,425**, device error `null`, no
FAILED/UNVERIFIED/ATTENTION, integrity `ok`, unchanged nine original fingerprints.
Status samples 0.692–0.912s, Web health 200/anonymous 401; active work continues.
Remaining original-root/claim/session overhead still needs improvement for
large lists. No increased bounds, skipped root checks or renewed authority.

**Grouped-claim duplicate scans and settlement timing (2026-11-03, deployed).**
Removed two redundant complete profile scans per grouped ADD claim: the scope
hook no longer repeats the executor check immediately preceding it, and its
extra managed-attempt existence check leaves full validation to the base audit
path in the same transaction. Both original executor boundaries, complete event
profile validation, original root hashing and all current eligibility checks
remain. No validation cache, schema, authority, protocol or execution-bound change.
ACK persistence, group settlement and failed-group settlement now have separate
fixed local timing labels rather than sharing `other`; timing is not success.

Validation: **3065 full Python tests passed in 528.86s**, with **63 focused tests**
including rollback after profile corruption before base audit and both executor
boundaries. Compileall, Ruff, diff and built-image non-executing configured checks
pass. API `d5eff09ed228...` replaced the prior API after actual exit 0, IDLE epoch
1856, zero RUNNING/unknown jobs, integrity `ok` and unchanged nine original
authority/protection/inventory/recovery hashes. Web/agent/configuration did not
change; compatible rollback is `ftd-shun-api:lab-pre-claim-scans-20261103`.
Restarted task continued without hint/reimport/new authority. Completed epochs
1857/1858 retained **8+8 VERIFIED in 133.136s (7.21/minute)**, including the gap;
the latter had one exact pre-write deferral. Final bounded status at 13:42:15Z:
ready, **5,915/32,425**, device error `null`, no FAILED/UNVERIFIED/ATTENTION,
integrity `ok`, unchanged nine fingerprints. Web health 200/anonymous 401;
status samples 1.260–2.075s. Ongoing RUNNING work is expected.
New phases measured ACK persistence 1.938–2.130s and group settlement
3.801–3.898s per eight-address session; claims still took 13.737–14.703s.
These method timings and two sessions do not prove a significant throughput
improvement or whole-list acceptance.

Query-only live profiling found complete profile scans around 0.07 seconds each after
module warmup; this small duplicate reduction is not a large-import throughput
solution. Next reduce the remaining measured claim/result-persistence overhead,
preserving original-root/current eligibility, exact outcomes and session bounds.

**Grouped ADD queue/worker integration (2026-11-03, deployed to the desk lab).** The new
default-off shared API/agent gate selects a matching strict tracked-v4
`continuous-managed` worker. Ordinary same-device claims remain serialized;
only the exact live owner/epoch/group's durably acknowledged RUNNING ADDs may
coexist. Original root, current protection/freshness/delegation/cutoff/lease
checks run before every new stage. Old exact-prewrite-deferral claims remain
history rather than current permission. No schema or standing-authority change.

Whole-receipt validation precedes separately committed per-target results and
shared snapshot publication. Partial local failure preserves earlier VERIFIED
results and holds unfinished/unknown work. Flushes cover eight members, stop/
pause, typed deferral/claim expiry, priority refresh/removal, newly protected
pending addresses and END. Whole-import cancellation retains already-applied
blocks and cancels unstarted work. Status distinguishes staging, group reads
and pending verification without advancing successful task progress on ACK.

Validation: **3060 full Python tests passed in 514.94s**, plus **233 final-source
focused checks** after final epoch-history/status-only staging refinements.
**74 Node/Chromium checks**, **92 Rust tests**, release build and static checks
pass. Matching built-image API/agent preflight passes without execution. Pending
ACKs update status without forcing shun-data reload; verified results/full reads
still publish data revisions.

**Lab rollout:** old API/agent both exited 0; exact IDLE epoch 1832, zero
RUNNING/unknown jobs and all authority/protection/recovery fingerprints checked
before replacement. Private `.env` now enables the shared batch gate.
API `c1e2552697f1...`, Web `51dddbe0d7f5...`, agent `cbb6492d90a6...` run with
all three overlays. Compatible rollback tags:
`ftd-shun-{api,web,agent}:lab-pre-batch-20261103`. No schema/reset, new
import/consent, fixture, credentials/trust/network change or refresh hint.

Original import continued automatically. Epoch 1833 used **19 CLI commands for
eight VERIFIED ADDs**, including eight preflights/eight writes and initial/group/
final full reads, rather than 26 commands with separate post-reads. Retained audit
proves epochs 1833–1835 had **8/9/8 VERIFIED**, with one exact pre-write deferral
in each of the latter two: **25 in 207.066s (7.24/minute)** including session gaps.
A later healthy snapshot shows **5,766/32,425**, no unknown/error/ATTENTION,
integrity `ok`, unchanged nine original authority/protection/recovery/inventory
fingerprints, Web health 200/anonymous 401. Status samples 0.770–1.646s.

This is real grouped execution/continuation, not whole-list, live failure/priority,
multi-device or production acceptance. Throughput remains inadequate for large
lists: local work costs roughly **27–30 seconds** in sampled 8/9-write sessions,
including **15–16 seconds in claim calls**. Next profile/factor repeated local
transaction validation without removing root/current eligibility checks,
renewing expired delegation or recreating work. See [Grouped Additions](manual/batch-additions.md).

**Earlier grouped ADD protocol foundation checkpoint (2026-11-03).** The operator
requested batched additions and shared verification. A separate default-off
tracked cycle v4 now stages at most eight acknowledged additions, with a fresh
per-IP preflight and strict ACK, then verifies them through one complete
`show shun`. Pending acknowledgements are explicitly not success. The agent
checks every target's exact expected source-only scope and emits an ordered
receipt plus complete typed snapshot; Python requires both before exposing
`VerifiedAdditionBatch`. Missing/ambiguous/partial evidence aborts without retry.

The existing 16 mutation / 64 command / 120-second session and prompt/step/IPC
bounds remain. Up to 34 v4 steps accommodate verification checkpoints, not more
writes. Reads/removals/END reject unresolved pending additions. V1/v2/v3 semantics
and configured v3 execution remain unchanged. No schema, runtime configuration,
authority, credential, trust or network change; current import is not accelerated
by this foundation alone. Queue integration must retain exact live-epoch pending
claims/audits, flush for interactive priority/stop/defer, persist each verified
result before publishing the shared snapshot and retain uncertainty after failure.
Waiting for the five-minute baseline across sessions is deliberately not enabled.
See [Grouped Additions](manual/batch-additions.md).

Validation: **3031 full Python tests passed in 527.95s**, plus **288 final-source
focused protocol/recovery checks**, including four supplementary tests added
after full-suite collection. **92 Rust tests** (82 unit + 10 integration), locked
release build, Clippy, fmt, compileall, Ruff and diff checks pass. The first
sandboxed Rust run hit socketpair EPERM; the normal authorized local-socket rerun
passed. Synthetic eight-address execution uses eight preflights/eight ADDs and
one shared verification, not eight individual post-reads; this is command-count
evidence, not a measured live speedup.
Read-only lab status still shows the original task progressing: **5,456/32,425**,
device error `null`, API `ready`. No new task, hint, write fixture, restart or
deployment was submitted during this increment; existing runtime continues.

**Exact root hashing, agent phases and restart continuation (2026-11-03).** Root
verification now reuses bounded common-row JSON framing, not validation results
or membership. Every original source byte/member is still hashed and all existing
checks run; no format/schema/authority change. Pure 32,425-row source encoding
median: 0.2468 → 0.1113s, identical hashes. Paired query-only complete verification
of the actual 32,425-pair root: **0.7949 → 0.6246s**, identical root/receipt/summary
(three pairs, same SQLite snapshot, no executor/RPC).

Session timing adds fixed bound-method phase totals/counts for open+initial read,
snapshot, ADD, REMOVE and final read/settlement. Failed/deferred calls remain
diagnostic attempts, not success. Focused suite: **129 passed**; full suite:
**2998 passed in 513.58s**. Compileall/Ruff/diff and built-image non-executing
configured check pass. API `4a328de7b593...` deployed after exit-0/IDLE epoch 1734
drain; original protected/policy/root/recovery fingerprints match. Web/agent stayed
unchanged. Epoch 1735 verified three operations; diagnostics measured open+initial
read 6.677s, ADD calls 15.663s/three, final read/settlement 1.796s.

**Restart-prefix bug exposed during acceptance.** The original selector spent
all 64 checks on already-observed targets after losing its advisory cursor at
restart. The rolling queue emptied with 5,042/32,425 processed, no hold/error, and
then waited for baseline; the 240-second monitor truthfully missed its target.
This is not resumed-throughput acceptance. A fix now filters same-device active
observations in indexed SQL before the bounded candidate scan. These pairs are
already unconditionally ineligible, not new absence evidence. Fresh snapshot,
root/current authority/protection/backoff/uncertainty, cutoff and quotas remain.
Cross-device presence and stale observation/confirmed disappearance regressions,
plus actual continuous startup with 80 present/20 missing targets and no hint,
pass: **169 focused tests**. Full regression: **3003 passed in 500.80s**, with
**170 final-source focused checks** including future source-field fallback.
Final image `01a5c191d81d...` passes configured checks; final guarded full-root
benchmark is 0.8063 → 0.6487s with identical output.

**Final API `01a5c191d81d...` deployed**, after actual exit-0 drain/IDLE epoch
1737 and zero running/unknown work. Compatible prior image is retained as
`ftd-shun-api:lab-pre-observed-prefilter-20261103`; rollback loses the selection
fix, not data compatibility. Web/agent containers/images remain unchanged.
Startup epoch 1738 completed its mandatory read, admitted the bounded queue and
settled; original work then continued **without a refresh hint/new confirmation**.
Read-only sample: **5,042 → 5,065 / 32,425**, **23 VERIFIED in 207.95s
(6.64/minute)**, three completed mutation epochs (1739–1741: 7/8/8 VERIFIED,
each with one separately audited pre-write deferral), zero unknown/error/ATTENTION.
Status **0.624–1.841s**, integrity `ok`. Exact protection/standing-target/request/
manifest/member/recovery fingerprints match. Web health 200/anonymous 401 pass.

The original task remains running. This accepts restart continuation over a large
observed prefix, not completion of the whole list or production/load capacity.
Measured ADD/verification remains about five seconds per written target; next
priority is a reviewed bounded execution/batch improvement preserving per-target
outcomes, interactive priority and uncertainty, not more limit/TTL/root bypasses.

Read-only refill inspection found no zero-VERIFIED session among 17 recent
releases (first window boundary is partial). Thirty-six queued cancellations in a
separate 20-minute observation retain the combined expiry/revocation reason; this
does not independently prove their exact cause. No evidence justifies changing
cutoff/TTL, renewing authority or replaying jobs. Scheduling is unchanged.

**Import hot-path profiling (2026-11-03).** The original 32,425-pair lab task
continued overnight: first read-only observation this increment showed 4,213
VERIFIED members, no device error or unknown jobs. Read-only cProfile on one
consistent actual database snapshot measured 16 queued eligibility checks at
1.084s, mostly repeated full-profile validation; complete original root verification
was separately 1.609s under profiler (not ordinary uninstrumented timing).

Obsolete-delegation checks now share full profile validation at entry/exit of one
caller-owned transaction, retaining each member's binding/current eligibility and
rollback on final failure. Whole-root claim checks remain. Added bounded session
timing diagnostics separating local phases from agent calls without double-counting
lease renewal; no arguments/CLI/secrets or new execution authority are logged.
Final-source focused validation: **152 passed**; full suite: **2978 passed in
565.93s**, compileall/Ruff/diff and built-image non-executing runtime check pass.
Same query-only snapshot, identical 16-member eligibility results: repeated scans
median **1.6505s**, transaction-boundary checks **0.2436s** (three samples).
This is local validation timing, not a whole-import speedup. Pre-update actual
sample: 24 VERIFIED in 281.84s (**5.11/minute**), no new holds/unknown results,
integrity `ok` (full tests ran concurrently, so this is not an isolated benchmark).

**Deployed API only:** `399df3aedb97...`, after actual exit-0 drain, IDLE epoch
1612 and zero running/unknown jobs. Retained compatible rollback image:
`ftd-shun-api:lab-pre-dispatch-timing-20261103`. Web/agent containers and images
are unchanged. Post-update sample: **4,280 → 4,304 / 32,425**, 24 VERIFIED in
**241.98s (5.95/minute)**, four settled epochs, no error/ATTENTION/unknown result,
status **0.639–2.081s**, integrity `ok`. Complete epochs 1613–1615 verified five
addresses each; 1616 verified eight (one further call deferred before writing).
All three Protected IPs, standing targets/requests, original manifests/members
and immutable recovery receipt retain identical fingerprints. Web health 200,
anonymous 401 and public-CA-verified HTTPS auth redirect 302 pass.

Completed session diagnostics show **33–47s agent time** versus **15–23s local
work**, with claim validation accounting for most local time. Agent time includes
IPC/full reads/CLI/verification, not isolated per-command measurements. The original
task remains running. About six verified addresses/minute is still inadequate for
large lists; next isolate agent phases and reduce avoidable session/refill work.
No schema, gates, agent, Web, credentials or network changes. See
[timing diagnostics](manual/continuous-dispatch.md#execution-timing-diagnostics).

**Verified held-epoch recovery (2026-11-02).** A new trusted-host offline tool can
recover only a fully evidenced 1–16-claim VERIFIED/NOOP ATTENTION epoch after
API/Web/agent stop. It uses a whole-DB five-minute review, checked private backup,
atomic optional profile/immutable original-fence receipt and a fresh-read barrier.
No job/authority/protection is changed, no unknown command is retried, and startup
never creates the ledger or recovers. Old code refuses the new profile.
See [the recovery procedure](manual/verified-epoch-recovery.md).

Twenty-three disposable tests and 127 focused lease/dispatch/recovery checks pass;
full suite: **2970 passed in 517.44s**, compileall/Ruff/diff pass. Rehearsal on a
new private copy and built API composition pass without lifecycle/RPC.

**Original lab recovery completed `2026-11-02T19:36:55.272Z`.** API/Web/agent all
actually exited 0 before maintenance. Checked private backup:
`verified-recovery-20261102/before-recovery.db`. Epoch 942 and its three VERIFIED
claims remain in the immutable receipt; original authority, protection and jobs
are unchanged. API `553abe73cab2...` is deployed; Web `161fef4f92f0...` and agent
`6620e6618a0d...` are unchanged images. Both were restarted for the offline window.
The pre-ledger API is saved as `lab-pre-verified-recovery-20261102`; old code must
not be started against the upgraded profile.

**Resolved external outage:** the configured FPR previously did not accept TCP/22 from
either the agent namespace or the Docker host (separate 5-second credential-free
probes both time out). New epochs release on exact pre-command opening failure,
with normal capped backoff and no new ATTENTION/unknown results. A bounded
six-minute read-only observation saw seven settled retry epochs, status responses
0.530–0.856s and unchanged **80/32,425** processed. No fresh read or device write
was obtained, so real import throughput/continued ADD is **not** accepted yet.
Original 86 VERIFIED / 52 CANCELLED jobs, 32,426 enabled targets and three Protected
IPs were retained; integrity `ok`. Web health 200/anonymous 401 passed.

**Automatic reconnect and continued import confirmed.** The operator confirmed
the disconnection was caused by their other lab work and restored access. Without
another restart, recovery decision, refresh hint or import confirmation, the
running service obtained fresh successful reads and resumed original standing
work. A bounded read-only active-write sample advanced **127 → 151 / 32,425**:
24 new VERIFIED results in **260.25s (5.53/minute)**, four settled epochs during
the sample, no new ATTENTION/unknown jobs, integrity `ok`. Complete epochs
964–966 each verified seven operations in one SSH session; 963/967 were partial
sample boundaries. Status took 0.530–2.160s during actual writes; no fetch timeout
occurred in the sample. Connection retry streak returned to zero.

This validates automatic recovery from a **pre-command connectivity outage**,
not replay/recovery of an unknown in-flight mutation or completion of the whole
large import. Existing images/configuration/authority/protection stayed unchanged;
the original task remains running. **Throughput is still inadequate for a large
list**: prioritize profiling and reducing per-operation/between-session overhead
while keeping verification, cancellation and interactive priority. Input capacity
of 100,000 is not real large-import performance acceptance.

### Previous local-expiry checkpoint

**Local claim expiry and lab authorization (2026-11-02).** The operator reaffirmed
controlled shun/dataset experiments on the known desk FPR1010 without per-fixture
approval. Scope announcement, useful failure evidence and verified cleanup remain.

A claim crossing its evidence/delegation deadline now rolls back as the exact
local `ClaimNotSubmitted`, before any job reaches the agent. The worker stops
selecting mutations and obtains actual END/final-read settlement for its previous
verified operations, rather than abandoning that otherwise healthy session.
No deadline extension, skipped root check, false success or unknown-write retry.
Expired leases, generic local errors, failed END and existing ATTENTION still hold.
Focused claim/worker/recovery/drain regressions: **121 passed**. Full Python suite:
**2947 passed in 521.60s**; compileall/Ruff/diff pass. Built-image configured
composition validates without starting a lifecycle or RPC. Deployed only API
`2fb926892ab3...` after exit-0 drain, retaining
`ftd-shun-api:lab-pre-claim-expiry-20261102`. Web/agent images and start times are
unchanged. Post-start comparison with the private archive confirms exact unchanged
fences, protection, targets, manifests/members, attempts and jobs; integrity `ok`.
Status responds in 0.608s while held; CA-verified edge redirect 302 passes.
This is prevention validation, not resumed import or measured write throughput.

Retained timing is consistent with crossing the 120-second evidence boundary:
the last executed group's snapshot began `18:16:26.020Z`, its final VERIFIED job
completed `18:18:24.304Z`, and the prior runtime reported late claim expiry.
That historical message combines several guards, so it alone does not prove which
guard fired. The regression reproduces evidence expiry specifically. The original
32,425-pair import remains held at epoch 942; a new private, non-overwriting
SQLite backup `managed-v2.pre-claim-expiry-20261102.db` retains integrity `ok`,
86 VERIFIED / 52 CANCELLED jobs and that exact ATTENTION fence. No user task,
authority, protected setting or device entry has been deleted or replayed.

### Previous import-usability checkpoint

**Whole-import execution usability (2026-11-02).** Queue now projects complete
original import tasks, including unmaterialized members, instead of presenting
every internal one-address bulk delegation as a request progress bar. Outcomes
remain separate from processed counts; observations are explicitly not creation
proof. Recent finished tasks collapse. The task card provides owner/Admin access
to the existing CSRF-bound whole-import cancellation review, never automatic
cancellation/removal. Pending task work remains visible when its rolling queue is
temporarily empty.

Blocking local per-device SQL reconciliation/discovery/claim/settlement now runs
outside the API loop with sequential await/drain. Discovery publishes detached
status without waiting on its admission lock. Queue status does one complete
bulk-profile validation per read snapshot instead of one per displayed job.
Same-transaction eligibility checks factor redundant full scans while repeating
validation before commit; no cross-transaction authority cache or removed root/
claim/settlement guard. Agent is unchanged: up to 16 verified operations per SSH
session, not one login per IP. A transport hiccup gets a readable retry notice,
not raw browser NetworkError text.

Initial read-only lab diagnosis saw an operator-confirmed 32,425-pair task,
2.759s status and 0.804s complete root verification; the latter still applies
at admission/claim. No live task was cancelled/replaced by this work. Nine new
focused checks, 301 existing dispatch/recovery checks and 112 queue/cancellation/
attempt checks pass. Full Python suite: **2943 passed in 522.21s**; final combined
browser/Node run: **73 passed**. A query-only new-image check on the actual
32,425-pair task produced its complete card in **0.221s** with zero one-address
request bars; this is queue projection timing, not device write throughput.

**Live limitation found while the old runtime continued importing:** device 1
entered retained ATTENTION at epoch 942 after
`Restoration lease or delegation expired during claim.` Its last complete read
was `2026-11-02T18:17:56Z`; retained jobs have 86 VERIFIED / 52 CANCELLED and no
RUNNING/UNVERIFIED at the diagnostic snapshot. Preserve this fence, authority and
receipts. The usability update does not clear old holds or recover uncertainty;
API/Web restart must not be presented as resuming that import. Agent is unchanged.

Deployed API `fe364708324f...` / Web `161fef4f92f0...` after API exit 0, retaining
`ftd-shun-{api,web}:lab-pre-import-tasks-20261102`. Agent `6620e6618a0d...` keeps
its original start time. Post-rollout status took **0.549s** while held and reports
80/32,425 processed, 32,345 outstanding, zero internal-request bars and explicit
device error. This is not active-write throughput acceptance. Exact held-fence
and Protected-IP fingerprints, 86 VERIFIED / 52 CANCELLED jobs and 32,428 retained
targets / 32,426 enabled targets are unchanged; integrity `ok`. Web health 200,
anonymous 401, new asset, private networking and trusted-TLS auth redirect 302 pass.
No live cancellation/reimport/device command/hold release was performed.

### Previous large-input checkpoint

**Large Cisco export import (2026-11-02).** Operator raised input capacity to
100,000 IPv4 addresses. Paste limits are 16 MiB UTF-8 / 100,000 lines/parsed rows;
the complete selected-device product remains capped at 100,000 pairs. Structured
`show shun` rows validate their full layout but extract only the source IP, never
the destination `0.0.0.0` or original interface/traffic qualifiers. Malformed rows
do not fall back to token guessing. The main form has the actual byte counter,
input remains editable without truncation, and size/line/pair errors are specific.
Prepared diagnostics retain a separate 32 MiB header bound and 100-row pagination.

Matching typed large-snapshot API/agent limits are 200,000 entries / 16 MiB data /
32 MiB full CLI output. Framing, digest/completeness checks, fixed commands,
write count, target-output and time budgets are unchanged. No DDL, new authority,
queue expansion, authentication, secret or network changes. API/agent must be
deployed together. Synthetic 95,081-line BFF/API preparation, explicit confirmed
storage with protected exclusion, restart/pruning and no device work pass;
full suite passes **2934 Python tests (521.52s)**, followed by **142 focused tests**
on the final parser/transport changes. **82 Rust tests**, locked release/fmt/strict
all-target Clippy, **67 browser/Node checks**, compileall/Ruff/diff and all
35 packaged templates pass. Built-image parsing and agent configuration-only
preflight pass. Deployed API `94cc9f70d6e5...`, Web `c52b571aa546...` and agent
`6620e6618a0d...`, preserving `ftd-shun-{api,web,agent}:lab-pre-large-import-20261102`.
API-first drain and old agent exit 0 preceded replacement; a complete lab read
finished `2026-11-02T17:48:16Z` with ready/no error/IDLE, six VERIFIED jobs, one
enabled operator rule, unchanged three protected settings and integrity `ok`.
Health 200/anonymous 401, new asset and verified-TLS Authelia redirect 302 pass.
No real blocklist has been submitted or real large-table throughput accepted. See [Imports](manual/imports.md)
and [Large snapshots](manual/large-snapshots.md).

### Previous refresh/status checkpoint

**Requested-refresh/status usability (2026-11-02).** Pending refresh now shows its
own eligibility/wait/read state instead of the unrelated periodic remainder;
header and device-row timing agree. Idle timing returns to the recalculated
periodic deadline only with server metadata, not elapsed-time success. Compact
Status/Queue triggers distinguish idle, waiting, working and paused states, with
independent attention, full accessible counts, reduced motion and fixed height.
Retained completed jobs do not animate. Backend schedule, queue, authority and
transport are unchanged; this is JS/CSS/template presentation only.
Validation: 20 deterministic Node cases plus 47 Chromium cases pass (67 total),
77 focused Python BFF/auth/template cases pass, JS syntax/compileall/Ruff/diff and
all 35 packaged templates pass. Deployed only Web `c97c9240588c...`, retaining
`ftd-shun-web:lab-pre-status-ux-20261102`. API/agent start times/images are unchanged;
health 200, anonymous 401 and trusted-TLS Authelia redirect 302 pass. Read-only
lab checks retain six VERIFIED jobs, one enabled rule, three protected settings
and integrity `ok`, with a successful device read at `2026-11-02T16:15:54Z`.
No Python implementation,
API/agent, schema, environment or device-write changes. See
[Operations](manual/operations.md) for timing and icon meanings.

### Previous restoration-state checkpoint

**Restoration-state usability (2026-11-02).** Managed rule badges now say
**Auto-restore on/off**, not Maintain presence/Stopped. Shuns/Managed shuns explain
observed blocks, recurring restoration and Protected-IP automatic removal as
separate concepts. Policy-only and combined removal actions are named explicitly;
off never means automatic unblock. The managed runtime collapses only quiet,
off/absent rules into page-local history. Still-observed blocks, pending work,
failed/unknown results and incomplete status remain visible. Past verified ADD,
generation and actor references are retained under labelled historical activity.
Same revision-bound 100-rule pagination; no storage filtering/deletion, gate,
authority, dispatch or protocol changes. **2914 full Python tests pass (441.90s)**,
including 22 new presentation cases, alongside 45 Chromium cases,
compileall/Ruff/diff and all 35 packaged templates. Deployed only Web
`cbdb212010e0...`, rollback `ftd-shun-web:lab-pre-restoration-ux-20261102`.
API/agent images/start times are unchanged. Health 200, anonymous 401 and trusted-
TLS Authelia redirect 302 pass. Read-only lab status retains the operator's one
active rule plus two retired fixtures, six VERIFIED jobs, three protected settings
and integrity `ok`. An in-image template-only render against the read-only lab
page preserves all three rows and groups the retired history without submissions.
No device mutations or test authority created by this pass.
See [Managed shuns operator guide](manual/managed-shuns.md#operator-guide-observed-blocks-auto-restoration-and-protection).

### Previous import-usability checkpoint

**Import usability pass (2026-11-02).** Operator-facing pages no longer advertise
internal import generations or legacy implementation choices. Imports now presents
paste / review / confirm steps, Saved drafts and Confirmed imports. Main actions
precede long member tables; readable, colored planned actions replace enum names.
References/digests/revisions remain under Technical details. Pair counts are
explained, input/device controls have responsive spacing, and inactive drafts,
suspension, missing storage and uncertain replies retain explicit safeguards.
Product version remains in the footer. Managed shuns and Queue no longer claim
that ADD/import is unavailable merely because the configured managed runtime
keeps legacy gates off. No admission/execution/authority/storage/authentication or
protocol changes. **2892 full Python tests pass (456.96s)**, together with all
44 Chromium cases, compileall/Ruff/diff and 34 packaged template checks. Deployed Web
`fb2a2a5114c8...` only, with rollback `ftd-shun-web:lab-pre-import-ux-20261102`.
API/agent start times and images are unchanged; private health 200/anonymous 401
and trusted-TLS Authelia redirect 302 pass. Read-only lab checks retain five
VERIFIED jobs, zero enabled targets and all three Protected-IP settings, with a
fresh successful device read at `2026-11-02T14:51:35Z`. No live
import or device mutation was used for this UI pass.
See [Imports — Operator Guide](manual/imports.md).

### Previous session-completion checkpoint

**Bound session completion lookup (2026-11-02).** Configured continuous clients
now select exact BEGIN `18` with the current lease-owner UUID, and local lookup
`19` with a fully echoed device/version/session binding. A bounded 4096-entry
agent-memory journal reserves before SSH, preserves active entries, rejects
retained duplicates and publishes completion only in the original worker-IDLE
postamble after handler/guard/resource drop. Terminal-send loss does not erase
that retained evidence; eviction/restart/missing/active/unsafe state is never safe.
Lookup runs no SSH or guard/cancellation operation and has an absolute <=5s bound.

Only a completed no-mutation session with successful cleanup (or pre-command
opening failure) can support current-live-epoch, no-claim/no-uncertainty release,
with separate `DEVICE_LEASE_READ_RECEIPT_RECOVERED` audit and normal new-session
backoff. Earlier error/data and all jobs/authority/unknown writes remain unchanged.
Old held epochs/startup repair and lost mutation outcomes remain separate work.
No schema/environment/Web/secret/network change; matching API/agent required.
Validation: **2892 full Python tests passed (443.69s)**, 82 Rust tests, strict
Clippy/fmt/locked release, compileall/Ruff/diff and matching image/preflight checks
pass. An initial run hit the existing 100000-pair test bridge's 20s deadline during
competing builds; isolated and full no-build-contention reruns pass without
changing product timeouts. Deployed API `6c1484707809...` and agent
`b3335c280601...`, retaining matching
`ftd-shun-{api,agent}:lab-pre-session-lookup-20261102`. API drained cleanly,
readonly IDLE/no-active-work inspection preceded agent exit 0 and replacement.
With API stopped, real v3 BEGIN `18` / END passed twice: ordinary strict settlement
and deliberately unconsumed terminal record recovered through exact lookup.
Unknown nonce returned unsafe; both complete snapshots empty, zero mutations.
Restored API's fresh read completed at `2026-11-02T13:41:34Z`: ready/no error,
five VERIFIED jobs, zero enabled policy, IDLE, unchanged three protected settings
and integrity `ok`. Web unchanged, health 200/anonymous 401, CA-verified HTML HTTPS
302 to Authelia and private networking pass. No live mutation or network outage;
automatic controller failure recovery remains synthetic, not hard-crash/unknown-
write/multi-device/load/production acceptance.
See [Bound Session Completion](manual/session-completion-lookup.md).

### Previous in-band read-failure checkpoint

**Settled read-only failure recovery (2026-11-02).** BEGIN `17` now has a distinct
exact terminal `04 version failed_read sequence`, issued after successful local
cleanup/handler/resource drop/guard release/worker IDLE only if no ADD/REMOVE step
was attempted. It covers initial, priority and final reads/partial transfers,
not malformed IPC, missing proof or any mutation session (even NOOP/deferral).
The client binds the current read/version/sequence and marks mutation attempts
before send. Worker accepts only its own first open/current bound read. Exact
live-epoch release refuses any claimed/uncertain work, including completed claims,
and atomically audits `DEVICE_LEASE_READ_FAILED` plus release. Old holds/results/
policy remain unchanged. Existing per-device backoff/demand/fresh-read checks are
reused; status distinguishes `agent_read_failed`. No schema/configuration/Web
change or unknown-write replay.

Validation: **2830 full Python tests passed (451.71s)**, 77 Rust tests, locked
release/strict Clippy/fmt, compileall/Ruff/diff and 204 focused recovery/protocol
tests pass. Two terminal-proof/worker-ordering Rust tests passed ten repeated
runs. Matching API/agent images built and non-executing preflights passed on the
existing lab profile. Deployed API `e549c337c7b1...` and agent `d9e9efb3edd0...`,
retaining `ftd-shun-{api,agent}:lab-pre-read-recovery-20261102`. API drained cleanly;
readonly zero-active/uncertain-work inspection preceded clean agent exit 0.
With API stopped, new BEGIN `17` / v3 and END returned empty complete snapshots
and valid terminal settlement, zero mutations. Restored API's successful fresh
read completed at `2026-11-02T12:47:08Z`: ready/no error, five VERIFIED jobs, zero
enabled managed policy, IDLE lease, unchanged three Protected-IP settings and
integrity `ok`. Web image/network boundaries unchanged; health 200, anonymous
401 and CA-verified browser HTTPS 302 to Authelia pass. No device mutation or
induced outage; read-failure acceptance is synthetic, not general unknown-write/
multi-device/load/production acceptance.
See [Settled Read-Only Recovery](manual/read-failure-recovery.md).

### Previous graceful-shutdown checkpoint

**Graceful agent shutdown (2026-11-02).** Explicit SIGTERM/SIGINT request closes
admission/listener and joins every original worker and completion postamble while
Tokio stays live. The same fixed pool now serves capacities 1–10; default 1 remains
one serialized stream, with no application backlog behind an active handler.
Repeated signals do not cancel/replace work, renew bounds, fabricate results or
clear uncertainty. Listener/worker failures drain healthy siblings and fail closed.
The new 180-second agent Compose grace covers existing supported RPC budgets;
operators still explicitly drain API first. No schema, wire, secret/trust/network
change; Cargo.lock adds only signal support dependencies.

Validation: 74 Rust tests, 10 repeated real-signal integration runs, locked
release build/fmt/strict Clippy and 140 Python protocol/recovery tests pass. Base
Compose validates in an isolated temporary tree with non-secret configuration;
real three-file selection validates quietly too. Agent-only lab rollout passed;
checkpoint image was `09c4d1df4772...`, with `lab-pre-shutdown-20261102` retained for
rollback. API was gracefully drained and zero active/uncertain work confirmed
before replacing the old idle agent (which still needed timeout/exit 137).
The new real PID-1 SIGTERM completed in about 93ms with exit 0. Read-only BEGIN
`17` / v3 and END returned complete empty snapshots and valid terminal settlement
both before and after its stop/restart; zero mutation requests.

The unchanged API then completed a fresh successful read at
`2026-11-02T12:09:33Z`. State is ready/no error, five VERIFIED jobs, no active
managed policy, one IDLE lease, three unchanged protected settings/fingerprint
and integrity `ok`. API/Web images and private networking are unchanged. Web
health 200/anonymous 401 and CA-verified browser HTTPS 302 to Authelia pass.
No schema/configuration authority, secret/trust/network change or device mutation.
Real active-FTD interruption/multi-device/load acceptance remains separate;
synthetic admitted-work tests do not resolve unknown remote commands.
See [Graceful Agent Shutdown](manual/agent-shutdown.md).

### Previous pre-command opening recovery checkpoint

**Proven pre-command SSH opening recovery (2026-10-30).** Opt-in BEGIN `17`
keeps strict settlement and binds initial/terminal success to its own opcode.
Only a failed bounded connection/authentication/PTY/shell/prompt opening future,
before any Cisco executor exists, can return exact terminal `03 version 17 00`.
It travels through the existing post-handler/guard-release/worker-IDLE completion.
Configuration/gate/busy rejection, initial-read failure and later errors cannot
produce proof. The client accepts only its exact first response and never falls
back to an older BEGIN. Configured continuous modes explicitly select it;
low-level and legacy defaults stay unchanged.

Only a first opening call in a live exact API epoch can use separately audited
`DEVICE_LEASE_OPEN_FAILED` release. The same no-claim/no-uncertainty checks and
5/10/20/40/60s retry/demand retention apply. Further work needs a new fenced session,
complete initial observation and current authority/protection/cancellation checks.
Old holds, missing proof and unknown ADD/REMOVE stay intact. This does not recover
failures after initial read/command submission or attest remote TCP termination.

Strict normal release now additionally requires recorded terminal settlement in
the current epoch: a local initial/priority processing error cannot release an
unsettled session just because the preceding RPC returned successfully. Local
final-publication failure after valid settlement retains error/data honesty while
allowing the completed lease to release.

Validation: **2766 full Python tests passed (442.17s)** after final hardening,
plus **66 Rust tests**, locked release build, fmt/Clippy `-D warnings`, compileall,
Ruff/diff and quiet Compose checks. Matching images built and non-executing
API/agent preflights passed. Deployed API `024797983f31...` and agent
`bc24c532b862...`, retaining `ftd-shun-{api,agent}:lab-pre-opening-20261030` for
rollback. Drained API and verified zero RUNNING/non-IDLE state before agent stop.
The old idle agent needed the 30-second stop timeout/SIGKILL (exit 137); no active
RPC/job was interrupted. Graceful idle-agent signal handling remains a follow-up.

With API still stopped, new real BEGIN `17` / v3 and END returned complete empty
snapshots and valid terminal settlement, with zero mutation requests. After API
start, a fresh successful read completed at `2026-10-30T18:49:53Z`: ready, no error/
retry/pending scan, five VERIFIED jobs, zero enabled managed policy, IDLE lease,
three unchanged protected settings/fingerprint and integrity `ok`. Web image was
not replaced; health 200, anonymous 401 and edge 302 to Authelia. No schema,
environment/credential/trust/network change, new fixture or device mutation.
Opening failures were exercised synthetically, not induced on the real FPR;
healthy strict transport acceptance is not unknown-write or production acceptance.
See [Automatic Opening Recovery](manual/opening-recovery.md).

### Previous local pre-submission recovery checkpoint

**Automatic recovery before agent submission (2026-10-30).** Local socket
creation/setup/connect failure before the first BEGIN send now has a distinct
typed result. Only the first opening RPC in an exact live device epoch can use
it. Release checks reject unsettled device work/attempts and any mutation claim
under that epoch; `DEVICE_LEASE_NOT_SUBMITTED` and release are audited atomically.
No job/policy result or complete observation changes. The continuous owner retains
manual/policy-scan demand and retries per device after 5/10/20/40/60s, capped at
60s. Status shows retry timing/count, original error and stale previous data;
healthy devices continue. A later successful session performs a new complete
initial read and resets the backoff.

Any attempted send, rejected/missing/malformed response, later error, cancellation,
expired/lost fence or old LEASED/ATTENTION retains its hold. Remote SSH failures
and uncertain ADD/REMOVE recovery remain unimplemented; no blind replay or old
uncertainty release is introduced. No schema/wire/agent/Web/configuration change.
Validation: **26 new recovery tests; 2725 total Python tests passed (454.12s)**,
compileall/Ruff/diff and quiet Compose validation pass. Built/preflighted/deployed
only API, retaining `ftd-shun-api:lab-pre-unsubmitted-20261030` for rollback. Real
startup read completed successfully at `2026-10-30T18:15:02Z`; device ready, no
retry/error/pending scan, five VERIFIED jobs, zero enabled managed targets, IDLE
lease and integrity `ok`. All three Protected-IP settings have the same before/
after fingerprint. Web/agent images remain unchanged; Web health 200, anonymous
access 401 and edge redirects to Authelia (302). No new device test mutation or
induced live failure; failure/recovery acceptance here is synthetic, not remote
SSH or production acceptance.
See [Continuous Dispatch](manual/continuous-dispatch.md#failure-backoff-and-shutdown).

### Previous prompt-first-scan checkpoint

**Prompt scoped scan after managed consent (2026-10-30).** Changed non-replayed
confirmation in the executable managed API now schedules advisory first-scan
demand for its validated selected devices. The one continuous owner coalesces
it and scans before baseline, retaining minimum 60-second read spacing, device
fences/capacity, manual/REMOVE priority, bounded discovery and 300-second ADD
backoff. Reads started before the newest notification (including the millisecond
precision margin) cannot consume it; held leases/failed reads retain demand
without stealing or replay. A fresh mandatory read may satisfy it, and startup's
existing baseline covers process restart. Per-device `policy_scan_pending` is
advisory, never an ADD receipt.

No notification from replay, unchanged/refused confirmation, GET, construction
or policy-only/observation admission. The saved policy receipt still does not
claim a queued command or verified success. No new schema, external route,
selector, credentials, agent/wire or Web asset changes. Validation: **13 new tests**,
**2699 total Python tests passed (439.53s)**, compileall/Ruff/diff and local manual
links pass. API image built; the existing v2 DB passed non-executing preflight.
Deployed only API, leaving Web/agent/configuration/storage in place and retaining
`ftd-shun-api:lab-pre-first-scan-20261030` for code-only rollback. Live device-1
fixture `.254` was independently absent; consent was submitted with 282 seconds
remaining until baseline and no manual demand. `policy_scan_pending` became true;
automatic first read began at `13:53:22Z`, respecting the last read at `13:52:21Z`.
ADD reached VERIFIED at `2026-10-30T13:53:44.526Z`, before the original `13:57:21Z`
baseline. New API logs contain zero refresh-hint POSTs. Original-key replay did
not request another scan. Final v2 retirement/REMOVE was VERIFIED, with an
independent empty agent snapshot and no outstanding scan after replay/cleanup.
Both fixtures remain retired; five total jobs VERIFIED, zero active maintenance,
IDLE device lease, no error and SQLite integrity `ok`. Protected settings are
unchanged. See [Concurrent Standing Admission](manual/bulk-concurrent-admission.md).

### Previous clean-v2 activation checkpoint

**Managed lab activated and one-address lifecycle verified (2026-10-30).** After
the operator repaired reachability, TCP22 from the actual Docker management
network and real strict v3 read/settlement passed. Gracefully drained Web/API;
retained a checked SQLite-safe `state.pre-v2-20261030.db` backup and the unchanged
old `state.db`. Initialized separate `managed-v2.db` with only the three current
Protected-IP settings. Enabled the already validated device-1 ADD profile and
started API/Web/agent using the additional **`compose.managed-lab.yml` overlay**.
Use all three Compose files for future lab operations; `.env`, credentials,
host-key pins, Caddy/Authelia, networks and published ports were not changed.

Bounded trusted-host fixture: device 1 / `fpr1010-lab`, TEST-NET
`198.51.100.253`, new labelled maintenance authority. Full initial snapshot was
empty. Mixed-input review accepted exactly one target, excluded two protected
addresses and diagnosed duplicate/invalid input. Initial ADD was VERIFIED;
independent scoped semantic removal while API/Web were stopped simulated
disappearance without retiring policy. After normal 300-second per-pair backoff,
fresh evidence triggered VERIFIED automatic restoration. Exact v2 device cleanup
then permanently retired maintenance and produced a VERIFIED queued REMOVE.
Original-key replay never re-enabled policy; an independent complete agent read
confirmed final absence. All three queue jobs are VERIFIED, both ADD attempts
retained and generation 1 retired. No unrelated address or existing protection
was modified; no unknown outcome was erased or replayed.

Post-cleanup restart completed a fresh successful baseline at
`2026-10-30T12:54:44Z`: no `.253`, no active managed targets, no new ADD and no
error; the device lease is IDLE. Both old source/backup integrity checks pass and
their logical contents still match. Normal baseline/manual spacing remains
300/60 seconds. The live test used explicit ordinary refresh hints after consent
and after backoff; prompt first-scan scheduling directly from new managed consent
remains a usability follow-up, not verified behavior in this increment.

The executable managed lab profile stays active for ongoing development, with
one device/one serialized stream. Web health is 200, unauthenticated Web UDS
access is 401, external application redirects to Authelia (302), auth portal is
200 and only Caddy publishes a host port. Current authenticated browser use,
multi-device concurrency, large-load/data-plane behavior, automatic uncertainty
recovery, confirmed Emergency Purge and production acceptance remain separate.
See [Fresh Working-Version Lab](manual/fresh-development.md).

### Previous clean-profile implementation checkpoint

**Executable clean-profile managed integration (2026-10-30).** Added
`ftd-shun-dev-init`: complete fresh v2 storage in a separate absent path, private
staging/checkpoint/integrity validation and exclusive mode-0600 publication. It
never overwrites/converts old state or contacts SSH. Optional readonly transfer
copies only validated current Protected-IP settings with a new labelled audit;
no old authority, jobs, observations or receipts. Empty desired execution starts
ready with a fresh-read barrier, not with implicit targets or imported authority.

The explicit `continuous-managed` selector now configures API and BFF for existing
v2 concurrent recurring consent, ready/ordered removal and shared promotion. The
same continuous owner drives bounded discovery/ADD/restoration and protection
cleanup with a real strict settled/large/v3 client and exact supported enabled-
device profile scope. Legacy controllers remain false; legacy remains the default
selector. API startup/check never initializes or repairs storage, adopts policy,
or probes the agent. BFF retains real identity, CSRF, exact frozen consent and
original-key receipts. Legacy write routes remain refused, not fallback controls.

The opt-in `deploy/compose.managed-lab.yml` selects a separate `managed-v2.db` in
the existing state volume, leaving `state.db` intact. It changes API/Web selection
and agent protocol gates only; Caddy/Authelia, secrets and network boundaries stay
unchanged. [Fresh Working-Version Lab](manual/fresh-development.md) provides setup,
cutover, operator usage and non-overwriting rollback.

Deployment preparation: current lab API/Web/agent images retained as
`ftd-shun-{api,web,agent}:lab-pre-v2-20261030`; new images built successfully.
No live cutover, database initialization, inventory/credential/environment change
or device mutation has been performed. Read-only preflight found no unfinished
queue work or enabled old managed policy, but current agent SSH attempts time
out. TCP22 succeeds from the host and fails from a credential-free helper on
`deploy_ftd-management`. Do not activate a fresh executor against this known
unreachable path; repair Docker-to-FTD reachability before live acceptance.

Validation: **28 new tests**, **2686 total Python tests passed (460.97s)**,
**43 browser tests**, **63 Rust tests**, release build, compileall/Ruff/diff,
nonsecret Compose validation and 361 local Markdown links pass. The built Python
3.12 image also initializes a disposable tmpfs profile, passes non-executing
managed API preflight and constructs Web with networking disabled. These cover
actual configured API/BFF and shared worker with synthetic RPCs, not real
device/load acceptance. Supporting details are in the development log.
Next delivery work is live v2 import/adoption/restoration/cleanup acceptance, then
automatic evidence-based recovery and confirmed Emergency Purge. Legacy converter
work remains off the critical path. No tagged release or production claim.

### Previous lab-first policy checkpoint

**Lab-first development policy (2026-10-30, operator clarification).** This is an
unreleased internal project with no production use; the current FPR1010 is the
operator's desk test device. Normal in-scope implementation, validated lab
deployments, explicit fresh-profile initialization and bounded semantic tests no
longer need separate approval ceremonies for every fixture or feature selection.
Announce writes/scope, use fresh test authority, verify outcomes and keep a short
record. Security/runtime correctness, safe defaults and scoped destructive-action
safeguards remain; no arbitrary CLI, credential exposure or false success.

Legacy development-DB conversion and cross-dev-version receipt/key compatibility
are removed from the release critical path. Prefer a clean separate DB/volume,
retain the old test DB privately, keep inventory/credentials and explicitly carry
useful settings rather than old queued work or standing authority. No actual
database reset/archive, profile initialization, device write or service change was
performed in this documentation update. Existing runtime capabilities/gates have
not changed. The migration inspector remains an optional tool, not a delivery gate.

The first operator-designated real GitHub tagged release starts released-data
upgrade/migration/rollback obligations; a footer number or experimental/RC tag
alone does not. No tag was created. Updated AGENTS, architecture, plan and relevant
manuals with explicit precedence over older per-experiment restrictions. Validation
is documentation-only (links/diff); the last code suite remains 2658 passing tests,
not a new run for these prose changes. See
[Lab-First Development](manual/development.md#lab-first-development-policy).

### Previous transition-inspection checkpoint (no longer a release prerequisite)

**Nonempty legacy transition inspection (2026-10-30).** Added a separate trusted-
host CLI/module on exact current base/queue plus all seven legacy managed tables,
optionally the exact draft journal. It opens an existing regular source with
`mode=ro`/`query_only` and one read snapshot, generates schema contracts only in
memory, checks integrity and streams all retained rows in <=100-row batches.
Typed/domain-separated digests bind complete schema/header metadata/sequence,
original requests/results/actors/TTLs/links, attempts, retired policy, observations/
provenance, protection and audit, plus complete public inventory/future scope and
concurrency. Five-minute exact original reinspection rejects state/configuration
drift without rebase; harmless inventory ordering remains equivalent.

Fixed operational blocker codes cover pauses, even expired leases, future cooldown,
unfinished protection import, enabled legacy policy, pending/uncertain/read-
reconciled work, failed/unknown managed attempts, cleanup holds and mismatched
retained identities including disabled IDs. The first candidate source is retired-
only; no policy is retired by inspection. Older missing terminal job evidence is
counted honestly, never reconstructed; FAILED/UNVERIFIED barriers remain.

Output is limited to counts/digests/fixed summaries; no raw IPs, actor/payload text
or pins. Unsupported/partial/v2/incident/extra schemas refuse, never become empty.
No Store source initialization, environment/secret/socket/device access, DDL,
audit, backup, pruning or apply action. Always `migration_available=false`,
`migration_ready=false`, `semantic_conversion_validated=false`, even when
operational preconditions pass. This is not an authority token, source reservation,
remote-quiescence proof or completed archive/original-key conversion.

Validation: **74 new inspection tests**; focused inspection/maintenance/configured-
runtime **151 passed (5.83s)**. Full Python **2658 passed (434.10s)**. Compileall,
Ruff, diff, new-file whitespace and local links in all ten changed/new Markdown
files pass. Browser/Rust not rerun: UI/JavaScript and agent unchanged. No Compose
change or lab/source
inspection, migration, deployment, gate/credential/device change or new fixture
authorization. Actual checked conversion/archive/key exclusion, rollback and
separately scoped acceptance remain. See
[Nonempty Transition Inspection](manual/migration-inspection.md).

### Previous configured observation-runtime checkpoint

**Configured continuous observation runtime (2026-10-30).** Added explicit
`FTD_SHUN_API_RUNTIME=legacy|continuous-observation` process selection, default
legacy. The new mode constructs the existing restricted dispatcher with a real
strict settled/large-read Unix client, configured deadlines/read spacing/retention,
declared agent capacity and empty ADD scope. It requires already prepared exact
fenced storage; missing/legacy/partial state refuses without initialization or
fallback. Non-creating SQLite connections also refuse a file disappearing between
existence checking and opening. Injected owner/client or optional admission capabilities cannot be
combined with configured selection. All v2 admission/promotion/execution
capabilities remain off. Existing admitted REMOVE/Protected-IP removal and the
single maintenance owner retain their normal behavior; this is not no-write mode.

Public inventory now has a bounded 256 KiB regular-file reader, duplicate-address/
control-text checks and a complete immutable public projection. Configured startup
matches every retained DB ID/hostname/IPv4/enabled state/host key, including disabled
IDs; no upsert/deletion or implicit address/trust change. Freeze/recheck all public
fields before lifespan tasks, allowing only semantic reordering/whitespace.
Credential files remain agent-only. No hot reload or inventory migration exists.

`ftd-shun-api --check` validates continuous composition without serving HTTP,
starting lifecycle/maintenance or contacting sockets/devices. Legacy check refuses
before initialization; no secret/host-key/inventory payload is printed. Normal
SQLite/WAL access is not a forensic immutable-file guarantee or a state reservation.

Validation: focused configuration/inventory/continuous tests **135 passed (9.58s)**;
full Python **2584 passed (434.99s)**. Compileall, Ruff, diff, new-file whitespace
and local links in all 12 changed/new Markdown files pass. Browser/Rust were not
rerun: templates/JavaScript and agent are unchanged. No Compose changes or lab deployment,
DB migration, gate/profile/credential/inventory edit or device mutation. Nonempty
legacy conversion, reviewed address/trust changes, broader configured workflows,
automatic recovery and real multi-device/load acceptance remain. See
[Configured Observation Runtime](manual/configured-runtime.md).

### Previous fenced concurrent standing-admission checkpoint

**Fenced concurrent standing admission (2026-10-26).** Added a distinct opt-in
coordinator/private route and independent default-false API/Web concurrent factory
capabilities, requiring existing standing admission and trusted eligible scope.
The original suspended/quiescent route remains unchanged. Exact existing fenced/
dispatch/captured storage is required; no initialization, migration, execution
gate, runtime selector or lab activation. This API still keeps ADD/bulk execution
off with an empty executable scope.

New whole-scope admission may coexist with healthy selected leases and independent
queued/RUNNING jobs. Original manifest/preparation/actor/consent/count, revision/
classification/authority/device/expiry/capacity/reserve and expected desired-
suspension checks remain atomic. Selected device expired/future/attention/unknown
state, accepted-pair pending/failed/unknown/unattributed ADD, unsettled cancellation
or held ordered cleanup refuses everything. Missing held references stay unknown
even outside selected scope. Recheck fences/suspension/clock before commit without
lease mutation, interrupted commands or outcome resolution.

Shared policy/membership/audit stores an exact fenced receipt with historical
actual suspension; old unmarked receipts retain their contract and cross-mode
key reuse conflicts. Same-mode replay never re-enables retired policy. No new
job/hint/resume follows admission. Later shared execution needs a complete read
strictly after concurrent authority, including refusal of equal-millisecond
timestamps; independent existing claims finish unchanged.

Web freezes mode/expected suspension with scope/key, checks both capabilities and
refuses mode drift without fallback/rekey. Existing CSRF/current role/typed count/
recurring consent/post-I/O expiry/paging/focus and unknown-response recovery remain.
Forms/history distinguish active desired policy from suspension without device
success claims. Removed the obsolete disabled proposal placeholder in favor of
the separate consent entry point.

Also corrected cancellation projection validation: completed owned ADD history
legitimately has a digest without a pending job; review/status now stay usable,
while RUNNING waits still require exact job/history binding. No schema, agent/wire,
Compose, credential/inventory or lab database/profile/gate/service/device changed.
Configured executable rollout/nonempty migration, approved retention, recovery and
real multi-device/load acceptance remain. See
[Concurrent Standing Admission](manual/bulk-concurrent-admission.md).

Validation: **2526 Python tests passed (426.82s)**; focused concurrent/confirmation/
preparation/cancellation regression **178 passed (143.37s)**. Added **39 concurrent
cases and four completed-history cancellation cases**. Real Chromium **43 passed
(138.23s)**, including independent concurrent gating/frozen active consent and
historical labels. Compileall, Ruff, JavaScript syntax, diff and document-link/
new-file whitespace checks pass. Synthetic maximum scope and shared-queue claims
are not FTD/transport/load acceptance. Agent/Compose unchanged; Rust not rerun.
No lab rollout/profile/gate change.

### Previous v2 cancellation-surface checkpoint

**Version-2 confirmed-import cancellation API/Web (2026-10-26).** Connected the
existing whole-root coordinator to fixed private review/member-page/cancel/status
routes and frozen Web consent. Current Operator owner or Administrator may revoke
existing uncompleted authority without new admission/execution gates, including
during pause/suspended execution. Exact existing v2/fenced/captured storage is
required; no construction/startup/request initializes or migrates state.

New read-only review pagination verifies the complete original digest/count and
five-minute expiry before returning <=100 accepted members. Web consent is an
immutable subject/CSRF-cookie-bound <=five-minute/five-owner/256-global review;
exact typed accepted count, current role/session and post-I/O expiry precede one
fixed cancellation call. Paging preserves count/key/scope; concurrent changes
conflict without rebasing. Actual current actor is audited; Admin cancellation
authority does not expose another owner's private policy receipt.

One existing transaction preserves adopted/existing/applied policy, retires exact
unsent/failed/unknown grants, cancels owned unsent jobs and captures RUNNING ADDs
for existing shared-result settlement. No interruption, REMOVE, new executor,
work hint, policy resume or uncertainty resolution. Checked original-review
receipts survive optional metadata failure; unknown replies allow same-review/
actual-actor retry or original-status inspection only, never rekey/replay ADD.

Durable cancellation permalinks show initial/current dispositions, pending and
retained attention in <=100-member pages. Passive local updates preserve open
receipt details; missing current counts/attention cannot downgrade the exact
captured profile to a legacy projection. GET never settles/repairs/queries FTD.
No DDL, agent/wire, runtime selector, Compose, inventory/credential or lab database/
profile/gate/service/device changed. Concurrent standing admission, configured
runtime/migration/retention and scoped executable acceptance remain. See
[V2 Cancellation Surface](manual/bulk-cancellation-surface.md).

Validation: **2483 Python tests passed (410.54s)**, including **45 new cancellation
surface cases**; those cases also passed independently **45/45 (69.41s)**. Real
Chromium **42 passed (139.53s)** with two new consent/live-settlement scenarios.
Compileall, Ruff, JavaScript syntax, diff and local-document-link/new-file
whitespace checks pass. Maximum-scope and fenced ADD results used disposable
synthetic SQLite/fake profiles, not SSH/FTD or production/load acceptance. Agent/
Compose unchanged; Rust was not rerun. No lab rollout or new gate activation.

### Previous v2 standing-confirmation checkpoint

**Version-2 suspended standing confirmation and owner receipts (2026-10-26).**
Connected the existing atomic bulk-policy coordinator to strict private API and
frozen Web consent behind independent literal default-false factory capabilities.
The API additionally requires an explicit immutable trusted eligible-profile ID
scope within sealed enabled devices; this attests reviewed profile eligibility,
does not load agent profiles/credentials or enable executable ADD. Construction
and startup revalidate existing exact storage, scope and desired suspension.

The unchanged confirmation contract requires quiescent sessions/leases, no pending/
uncertain work, unpaused new authority, current real Operator/Admin and exact
original scope/revisions/classifications/expiry/capacity. One whole-scope transaction
saves policy, immutable original membership/receipt/actor and audit; busy observers
conflict without interruption or automatic retry. No queue/hint/resume or device
work. Already-managed authority is preserved; protected pairs remain exclusions.

Web preparation explicitly CSRF-freezes the original canonical descriptor/digest,
summary and stable key in a detached actor/cookie-bound five-owner/256-global cache
lasting at most ten minutes. Typed accepted count plus explicit recurring consent
and both capabilities/full eligible scope precede one fixed private submission.
Identity/expiry is rechecked after I/O; pagination/status retain count, consent,
focus and binding. Lost/malformed replies are unknown, with same-review/key retry
only. Old-key replay never re-enables retired policy, and optional later metadata
failure cannot negate a checked policy-only receipt.

Owner receipt references and strict 100-member historical permalinks survive Web
restart and draft expiry/pruning, remain readable with admission disabled/role
loss and never claim current effective policy or verified ADD. Missing/corrupt
evidence is unavailable, not empty success. No schema, runtime selector, agent/wire,
Compose, credential/inventory or lab database/profile/gate/service/device changed.
Concurrent standing admission, confirmed-import cancellation, configured rollout/
migration and scoped executable acceptance remain. See
[V2 Standing Confirmation](manual/bulk-standing-confirmation.md).

Validation: **2438 Python tests passed (349.36s)**; focused confirmation/draft/
continuous/storage regression **228 passed (95.48s)**, including **49 new cases**.
Real Chromium **40 passed (130.97s)** with two new standing-consent/receipt
scenarios. Compileall, Ruff, JavaScript syntax and diff checks pass. Maximum-scope
policy confirmation used disposable synthetic SQLite/fake profiles, not FTD/load
acceptance. Agent/Compose unchanged; Rust was not rerun. No lab rollout.

### Previous v2 preparation Web checkpoint

**Version-2 private preparation Web workspace and exact proposal review
(2026-10-26).** Added a separate narrow-capability Imports workspace with explicit
CSRF/Operator draft creation, owner recovery, canonical report permalinks, 100-row
target/diagnostic pages and draft-only revocation after role loss. Missing journal
is visibly uninitialized and disables creation; malformed/unavailable data is not
an empty healthy workspace. Legacy navigation remains unchanged when the v2
capability is absent; direct v2 requests never use v1 admission/registry fallback.

The BFF independently checks source/device/parser bounds and actual identity,
then validates exact 201 UUID/digest/product/non-authority flags before redirect.
Lost/malformed creation reply is unknown: transient text/metadata/device choices
remain and resubmission on that uncertain form is disabled until explicit owner
recovery/new form, never an automatic retry or guessed latest-draft success.
Reports strictly validate owner/time/lifetime/state/confirmation references,
complete class/source/device totals and bounded pages. Invalid/duplicate/protected
exclusions are conspicuous and metadata escaped; frozen evidence is not fresh FTD
state or automatically reclassified scope.

Current Operators may inspect the exact future v2 managed-policy proposal with
canonical descriptor/digest/manifest and a stable domain-separated operation UUID,
bound to the original preparation/revisions/metadata/exclusions. Pagination/restart
preserves that binding; closed/zero-accepted drafts refuse proposal. This is not
recurring consent or admission: the disabled confirmation control has no form or
submit route. Any authenticated owner can explicitly CSRF-cancel only their
unconfirmed draft, never standing policy/jobs. Checked cancellation remains
historical when follow-up state fails; unknown replies refer only to that root.
Passive metadata updates preserve source, devices, focus and frozen report/review,
without creating/cancelling drafts or hinting device refresh. No schema, agent/
wire, Compose, secret, lab profile/gate/service/device or runtime selector changed.
See [V2 Preparation Web](manual/bulk-preparation-web.md).

Validation: **2389 Python tests passed (298.03s)**; focused draft Web/API/continuous/
ready/ordered regression **221 passed (60.48s)**, including **41 new Python cases**.
Real Chromium **38 passed (126.12s)** with two new workspace/report scenarios.
Compileall, Ruff, JS syntax and diff checks pass. Maximum-scope Web staging and
proposal used disposable SQLite/fake profiles, not live/device acceptance.
Rust was not rerun; no agent/Compose or lab rollout changed. All **316 changed/
new-document local links/anchors** and new-file whitespace checks pass.

### Previous v2 preparation API checkpoint

**Version-2 durable import preparation API (2026-10-26).** Connected separate
strict private create/list/page/proposal/cancel-preparation routes to the compatible
continuous composition, correct bulk classifier and shared queue UTC clock.
Existing exact v2/fenced profile and optional journal are required; no constructor,
startup or request initializes, migrates, repairs, prunes or falls back to legacy
state. Owner-list inspection reports absent journal as explicitly uninitialized.
The narrow capability advertises interface support, not journal readiness or
general managed/ADD permission; all admission/execution gates remain unchanged.

Real Operator/Admin creation accepts up to 1 MiB UTF-8/20000 lines/10000 parsed
rows on ten distinct explicit enabled devices, freezing the complete <=100000-pair
product. Invalid/duplicate diagnostics and protected exclusions remain visible;
raw source/comments are not stored. Full original header/membership verification
in <=100-row chunks precedes runtime reports and cancellation, including a same-
count substitution check. Reports show at most 100 targets/100 diagnostic rows;
proposal performs a read-only complete classified-manifest verification, no policy
root/key reservation, scope rebase or current-success inference.

Owner references survive lost replies/restart. Current roles, not stored roles,
govern creation/proposal; any authenticated owner may inspect/revoke only their own
unconfirmed draft under pause/disabled admission. Confirmed draft revocation refuses
without changing standing policy or jobs. Four-owner/sixteen-global retained-draft
bounds include expired/cancelled records; capacity never evicts reviews or writes
partial scope. No automatic draft retention was added; explicit approved pruning
is still required. Draft operations never wake/hint device work or change managed/
queue/origin/audit state. No schema, UI, agent/wire, Compose, secret, live service/
gate/profile or lab FTD changed. Browser review, independently gated v2 standing
confirmation/admitted-import cancellation and runtime/migration/acceptance remain.
See [V2 Preparation API](manual/bulk-preparation-api.md).

Validation: **2348 Python tests passed (283.49s)**; focused API/continuous/legacy/
format regression **140 passed (24.57s)**, including **49 new cases**. Actual API
maximum-scope staging/pagination and unchanged non-journal state use disposable
synthetic profiles only, not device/load or production acceptance. Compileall,
Ruff and diff checks pass; agent/Compose/UI unchanged, so Rust/Chromium were not
rerun. All **300 changed/new-document local links/anchors** and new-file whitespace
checks pass.

### Previous ordered Web checkpoint

**Frozen ordered Web consent, live local status and waiting revocation
(2026-10-24).** Added a separate collapsed Managed-shuns ordered workflow with
exact one-device/full-fleet inspection and explicit frozen confirmation. Complete
preflight/digest/mode/disposition/predecessor validation precedes preparation;
READY/BLOCKED has no token, scope substitution or ready fallback. Eligible reviews
freeze scope, predecessors, distinct action/digest, original UUID, bounded TTL and
reason in a detached immutable subject/CSRF-cookie-bound five-per-subject/256-total
cache lasting at most ten minutes. Confirmation accepts only CSRF/token/typed IP,
rechecks expiry after metadata I/O and requires independent literal default-off
Web/API admission plus owning promotion capabilities. Only one fixed private
route/body/key and the actual actor can be submitted.

Strict historical 202 receipt checks preserve original requested-at/TTL and do not
infer current progress or success. Unknown/malformed replies retain the original
review/key for explicit retry; optional later metadata failure cannot negate a
checked receipt. A canonical-UUID local-status permalink survives Web restart,
validates complete original owner/scope/predecessor/delegated-job projection, and
reports verification only after every original REMOVE is VERIFIED. Missing or
inconsistent evidence is unavailable, never empty success. GET/passive updates
do not hint device reads, expire/promote work or change policy.

Separate CSRF/typed-IP owner/Admin waiting revocation remains available during
pause and with admission/promotion disabled. Race-to-ADMITTED conflicts, retained
attention survives, and no RUNNING ADD is interrupted or maintenance resumed.
Checked cancellation survives failed follow-up status; an unknown cancellation
reply permits only original-request inspection/retry. Dirty status-page fields,
focus and open sections survive local updates; a real Chromium failure uncovered
the need to reopen details before restoring field focus, now corrected. Frozen
review scope/key/input never changes during metadata refresh. API status adds
bounded owner/predecessor-count metadata; no DDL/agent/wire/Compose/runtime selector
or lab database/gate/service/device was changed. See
[Ordered Web Controls](manual/ordered-removal-web.md).

Validation: **2299 Python tests passed (278.63s)**; focused ordered Web/API/ready/
continuous/reservation/promotion regression **256 passed (48.10s)**, with **60 new
Python cases**. Real Chromium **36 passed (132.40s)**, including two new ordered
scenarios. Compileall, Ruff, JS syntax, diff/new-file whitespace and **313 changed/
new-document local links/anchors** pass. All execution used disposable synthetic
profiles/fake sessions; no live migration, rollout or device acceptance was implied.

### Previous private ordered API checkpoint

**Version-2 private ordered-removal API (2026-10-24).** Added distinct strict
device/fleet reservation routes behind an independent literal default-false API
factory capability. Enablement requires compatible continuous ownership, strict
session settlement and the already complete reservation/promotion profile plus
its separate owning promotion capability. Validate before binding and again at
startup; no constructor, GET or admission migrates optional storage or enables ADD.
Inspection works with admission disabled and no optional ordered tables on an
exact base fenced profile. Ready and ordered capabilities/actions cannot substitute.

Requests freeze original canonical scope, typed sorted RUNNING predecessor
evidence, separate digest, actor, UUID and bounded TTL/reason. One existing
whole-scope transaction retires/reserves or changes nothing. Original-key retry
preserves the historical 202 WAITING_ADD values (with replay marker), expiry and
retired policy, without duplicate work or a new dispatch hint. Current no-store
status separately projects original scope/deadline, predecessor outcomes, retained
attention and delegated REMOVE jobs; verification requires every original job to
be VERIFIED, not merely ADMITTED. Missing retained evidence is unavailable, not
empty success or absent-root 404. GET never promotes/expires/hints work.

Owner/Administrator actor-only waiting cancellation remains available during
pause and with new admission/promotion disabled. It never resumes maintenance,
changes a RUNNING ADD, clears attention or cancels already delegated jobs. No
schema, agent/wire, UI, Compose, live gate/profile or lab service/device changed.
Frozen ordered Web consent/status, configured runtime/inventory and separately
scoped acceptance remain next. See [Private Ordered API](manual/ordered-removal-api.md).

Validation: **2239 Python tests passed (255.23s)**; focused ordered/API/legacy
regression **241 passed (25.67s)**, including **40 new API cases**. Compileall,
Ruff, diff/new-file whitespace and **299 changed/new-document local links/anchors**
pass. No agent, Compose or UI change; Rust/Chromium were not rerun. Synthetic
SQLite/ASGI/fake-session evidence is not lab transport or production acceptance.

### Previous whole-scope promotion checkpoint

**Version-2 whole-scope ordered promotion (2026-10-24).** Added a separate explicit
additive decision profile and default-off local coordinator over the existing
shared queue. It revalidates the entire frozen scope and original ADD evidence,
waits for all captured commands and their session/lease settlement, then commits
one original-key manual REMOVE delegation with immutable complete device/job
references. VERIFIED/NOOP alone is not settlement. Exact bound pre-write deferral
may cancel only captured unsent work; failed/unknown/inconsistent evidence,
unsafe fences or changed scope yields whole-scope ATTENTION without partial REMOVE.
Original ADD outcomes and reservation receipts remain unchanged.

The distinct literal queue capability/fixed scope/private ticket transfers only
this root's reserved target/request slots, preserving the actor's original rate
position and exact millisecond deadline. Late failure rolls back all jobs/links/
decision/audit; concurrent promoters delegate once. A persisted ADMITTING ticket
cannot resume/expire/claim automatically. Claim requires a complete ADMITTED
receipt. Waiting revocation/expiry cannot reinterpret admitted work, and attention
remains visible after revocation. Queue/audit retention holds delegated REMOVE
jobs/requests and original deferral evidence alongside captured ADD references.

An independent default-false `ordered_promotion_enabled` developer factory
capability connects bounded decisions to the existing continuous owner, before
ordinary device dispatch. Lookahead avoids a slow root starving healthy scopes;
no second device executor/task queue or environment selector. Startup checks
existing complete storage read-only; promotion storage rejects non-strict local
settlement rounds. Explicit migration requires pause, desired suspension and
quiescence including no active reservations, preserving old terminal receipts.
No implicit migration/startup/GET initializes it, and nothing was enabled/deployed/migrated
in the lab. Ordered Web/API consent/status, configured runtime/inventory and
scoped real transport/multi-device/load/recovery acceptance remain. See
[Ordered Promotion](manual/bulk-ordered-promotion.md).

Validation: **2199 Python tests passed (246.17s)**; focused promotion/reservation/
continuous/parallel/ready/Store regression **207 passed (33.07s)**, with **36 new
promotion cases**. Compileall, Ruff, diff/whitespace and **280 changed/new-document
local links/anchors** pass. Agent, Compose and UI unchanged in this packet;
Rust/Chromium were not rerun. Synthetic migration/session validation is not live
transport, lab activation or production acceptance.

### Previous durable-reservation checkpoint

**Version-2 durable ordered reservations (2026-10-23).** Added a separate explicit
optional fenced-profile migration and default-false internal whole-scope
reservation coordinator. A distinct STOP_AND_REMOVE_ORDERED digest binds scope,
exact RUNNING ADD predecessors and original evidence/deadlines, cleanup TTL and
reason. One transaction reinspects all scope, permanently retires enabled policy,
reserves every cleanup target and retains one immutable original receipt plus
real-actor audit. Scope/readiness drift, wrong actor/action, shared capacity/rate,
late audit/clock/lease/deadline failure rolls everything back. Replays never renew
authority or recreate work. No REMOVE request/job is created.

Waiting reservations participate in the same 1000-target/2000-request/ten-per-minute
budgets and block independent manual/ready removal and new standing grants.
Automatic protected removal stays independent. Owner/Admin cancellation and the
existing shared expiry transaction release reservations without restoring policy,
changing a RUNNING ADD or rewriting its outcomes. Local read-only status preserves
separate predecessor states; completed ADDs remain waiting because promotion is
not implemented. Roots/members/identity/deadline have immutable/monotonic storage
guards, exact schema recognition, fixed retained limits and no automatic eviction.

Queue and audit retention now validate and hold captured ADD jobs, original linked
requests and claim-audit evidence, even after reservation cancellation/expiry.
Missing/malformed evidence refuses both pruners before any deletion. No fresh read,
age or local revocation resolves uncertainty. Startup, reads and admission never
initialize the optional profile; explicit migration requires pause, suspended
desired policy and settled quiescence. No lab schema/gate, services or device
changed; no ordered HTTP/Web route, promotion/executor, runtime selector or live
acceptance is supplied. See [Ordered Reservations](manual/bulk-ordered-reservations.md).

Validation: **2163 Python tests passed (231.46s)**; focused ordered/preflight/
ready/dispatch/maintenance/Store regression **210 passed (16.82s)**, including
**49 new ordered-reservation cases**. Compileall, Ruff and diff/whitespace checks
pass; changed/new-document local links/anchors are validated. Agent/Compose/UI
unchanged in this packet; Rust/Chromium were not rerun. All migrations/admissions
in tests used disposable synthetic profiles; nothing was deployed or migrated
in the lab.

### Previous ordered-preflight checkpoint

**Version-2 ordered-removal preflight (2026-10-23).** Added a separate local
read-only component on existing exact fenced v2 storage. It classifies the entire
single/fleet union as READY, WAITING_ADD or BLOCKED, retaining missing/disabled
members and explicit pause/pending/uncertainty/fence blockers. One blocked target
blocks the whole fleet; no ready subset is admitted. A waitable predecessor binds
the exact original system RUNNING ADD, current intent/generation/authority/target
revision, original request/deadline/snapshot and unique claim-audit owner/epoch.
Missing, duplicate, malformed or stale-epoch evidence is blocked, never rebuilt.

The separate observational digest binds inspection time, scope, predecessors and
blockers. One readonly transaction remains coherent even when another connection
finishes the ADD during inspection. Reinspection does not settle/cancel/retry work
or promote a ready member. No admission method, durable reservation/barrier, HTTP
route, Web execution, schema/migration, gate/runtime selector or live change is
provided. Existing ready-only digests/confirmation remain unchanged and still
reject RUNNING ADD. Ordered whole-scope admission/promotion is the next packet,
not a completed feature. See [Ordered Preflight](manual/bulk-ordered-preflight.md).

Validation: **2114 Python tests passed (232.57s)** on final code; focused ordered/
ready/lease/settlement regression **159 passed (13.13s)**, including **42 new
ordered-preflight cases**. Compileall, Ruff and tracked/new-file whitespace
checks pass; changed/new-document local links/anchors are checked. Agent, Compose,
templates and JavaScript are unchanged in this packet; Rust/Chromium were not
rerun. No lab configuration, database, service, credentials or device changed.

### Previous frozen-confirmation checkpoint

**Frozen v2 ready-removal Web/API confirmation (2026-10-23).** Completed a packet
of independent default-off factory capabilities, strict fixed v2 device/fleet
admission routes and immutable browser review/confirmation. Both API and Web must
explicitly enable `ready_removal_admission_enabled`; no environment/HTTP/status/
DOM input or legacy cleanup flag enables them. Legacy API enablement refuses
before initialization; compatible existing continuous storage/lifecycle is still
required. No live gate/profile, migration or runtime selector changed.

Managed v2 pages now offer one-device and complete-fleet read-only preparation,
including with execution off. Exact scope/mode/revisions/original authority,
reason/lifetime, subject/cookie, expiry and original UUID/digest are frozen in a
bounded separate cache. Current role/CSRF/typed IP and expiry are checked again,
including after capability-status I/O. Confirmation never switches to v1, shrinks
scope, infers ordered waiting or prepares a replacement key. Disabled devices
remain visible blockers. All existing backend atomicity/uncertainty guards remain.

The API invokes one whole-scope coordinator, returns strict 202 admission/replay
and only then wakes/publishes committed work. BFF validates exact target/retirement
counts, revision, mode, unique original device/job IDs, UTC expiry and explicit
admission-not-verification flags. Lost/malformed replies are unknown, with only
same-review/key retry; optional later status failure cannot negate a checked
receipt. Frozen form fields/token/focus survive metadata updates and mobile layout.
Actual synthetic BFF → API → continuous workers verifies the complete pipeline.

Validation: **2072 Python tests passed (228.74s)**; focused v2/legacy/BFF/queue
regression **183 passed (18.01s)**; real Chromium **34 passed (112.82s)**.
Added 23 Python cases and one browser scenario. Compileall, Ruff, JavaScript syntax,
diff and all **306 changed/new-document local links/anchors** pass. Agent/Compose
unchanged in this packet; their separate suites were not rerun.
No lab database, secrets, images/services or FTD operation
changed. Ordered RUNNING-ADD cleanup, concurrent grant/import intake, configured
runtime/inventory, migration and scoped real-device acceptance remain. See
[Version-2 Removal Confirmation](manual/ready-removal-confirmation.md).

### Previous ready-removal backend checkpoint

**Version-2 ready-scope removal backend (2026-10-23).** Completed three connected
pieces: readonly exact single/fleet scope, default-false atomic ready-only
retirement/shared REMOVE admission and actual continuous-worker integration
coverage. Fleet inspection includes active observations plus enabled managed
targets, missing/disabled devices and cleanup-only unmanaged observations, with
at most ten devices and no silent shrinking. Format/mode, original authority,
managed/protection/target revisions and observed membership are digest-bound.
The explicit continuous API exposes only the readonly scope GET; all removal
POSTs/Web execution controls and deployed defaults stay unavailable/unchanged.

Ready admission rechecks the complete scope under one write lock and rejects
pending jobs, failed/unknown ADD, device uncertainty and unresolved/expired fences.
It does not silently wait for or cancel RUNNING ADD. One transaction retires all
enabled matching policy, queues one whole-scope manual REMOVE request and stores
one immutable actual-actor receipt/audit in existing tables. Late capacity/audit/
clock/lease failure rolls back everything, including in caller-owned transactions.
The existing reserved retirement budget, queue rate/capacity, roles, pause,
deadlines and shared typed/fenced execution remain. No second executor/new DDL.

Admission is not verified removal. Original-key replay is observational after
pruning and cannot recreate jobs, renew TTL, stop newer policy or replay unknown
outcomes. All retained bulk managed-request keys are now reserved against new
ordinary queue authority. A synthetic end-to-end run confirms actual continuous
workers execute newly admitted removals without waiting for baseline polling.
No live database, gates/profile, secrets, images/services or FTD operation changed.
General Web write admission, ordered RUNNING-ADD cleanup, automatic recovery,
configured runtime/inventory and nonempty migration still remain.

Validation: **2049 Python tests passed (227.66s)**; focused queue/journal/API/
legacy/maintenance regression **248 passed (18.51s)**. Added **41 cases** and
corrected an existing synthetic-clock test race, with five additional consecutive
passes. Compileall, Ruff, diff and all **294 changed/new-document local links/
anchors** pass. Agent/browser/Compose unchanged in this packet; their separate
suites were not rerun. See [Version-2 Ready-Scope Removal](manual/bulk-ready-removal.md).

### Previous policy-view checkpoint

**Version-2 policy views and local stop-maintaining (2026-10-23).** Added three
connected pieces to the explicit continuous developer profile: bounded readonly
policy/evidence projection, separate private v2 routes and a dedicated Web page
with frozen policy-only retirement. Pages contain at most 100 retained targets
(200000-key registry capacity); exact selections contain at most 100 pairs.
One readonly SQLite snapshot binds revision, membership and retained evidence;
changed pagination never silently rebases scope. Missing/corrupt state is
unavailable, not empty or interpreted as legacy. No GET creates a database/schema.

The page distinguishes desired policy, observed presence, original authorization,
disabled devices, protection, pending work and retained failed/unknown attempts.
Only VERIFIED ADD contributes a verified application time; NOOP and missing
unknown-job evidence never fabricate service creation. Bulk authority metadata is
loaded once per distinct request, not copied for every displayed target.

Operator/Administrator can review and confirm **Stop maintaining** for one exact
target. Current actor/CSRF/typed-IP checks remain; the frozen version/revision and
original key select the v2 retirement transaction. It records permanent local
revocation and real-actor audit/receipt, not a `no shun` or queue request. RUNNING
work/uncertainty remain intact. Old-key replay cannot retire newer policy; v2
failure never falls back to v1. General v2 ADD/import/combined removal stays
unavailable, all execution gates/profile defaults and deployed legacy behavior
unchanged. No migration, lab database/service or FTD operation changed.

Validation: **2008 Python tests passed (223.42s)**; focused v2/API/BFF/legacy
regression **129 passed (12.64s)**; real Chromium **33 passed (103.03s)**.
Compileall, Ruff, JavaScript syntax, diff and changed/new-document local links/
anchors pass. Added 30 Python cases and one browser scenario; no live acceptance
claimed. Agent/Compose unchanged in this packet; their suites were not rerun.
See [Version-2 Policy Views](manual/bulk-policy-views.md).

### Previous restricted-API checkpoint

**Restricted continuous API/BFF integration (2026-10-23).** Completed a packet of
three connected tasks: explicit developer API lifecycle composition, strict
existing-schema/settings/transport compatibility, and capability-aware Web/BFF
integration with actual end-to-end synthetic tests. The factory accepts a supplied
inactive continuous dispatcher without constructing a serial synchronizer; it
starts/drains that dispatcher and its one maintenance owner through ASGI lifespan.
No environment/CLI/HTTP selector was added; deployed defaults remain legacy.

The initial continuous profile supports observations/history/search, independent
refresh demand, non-executable preview and existing Protected-IP CRUD/automatic
removal. ADD/legacy admission/restoration gates and ADD scope must be off/empty.
Unsupported managed/import/manual mutation workflows are explicitly 503 before
legacy handler dispatch. v2 metadata and capability fields drive honest navigation,
hidden unavailable controls and a Status explanation; backend refusal remains the
enforcement boundary. Protected saves retain real actors and atomic permanent
retirement; this is not a no-write mock mode or the completed managed release.

Preflight checks exact Store/agent ownership, fixed existing inventory/profile,
settlement/capacity, timer/retention agreement, read-spacing floors and completed
legacy-protection migration without importing environment policy. No factory/GET/
first-worker DDL or optional initialization. Startup rechecks drift; schema damage
is unavailable state, not an empty legacy fallback. Default legacy startup refuses
device-fence objects before initialization. No lab DB/profile/gates/credentials,
schema migration, images/services or FTD operation changed.

Validation: **1978 Python tests passed (216.10s)**; focused API/legacy/parallel/
protection regression **146 passed (24.16s)**; real Chromium **32 passed (111.23s)**.
Added **37 Python composition cases** and one browser scenario. Compileall, Ruff,
JavaScript syntax, diff and all **272 changed/new-document local links/anchors**
pass. Agent/Compose unchanged in this packet; their separate suites were not rerun.
No live activation or acceptance occurred. See
[Restricted Continuous API Composition](manual/continuous-api.md) for the supported
surface, limitations and remaining runtime/inventory/migration/write workflows.

### Previous continuous-maintenance checkpoint

**Continuous owning-service maintenance (2026-10-23).** The internal dispatcher
now starts/stops one maintenance task: ordinary expiry every five seconds and
existing queue/history retention every 24 hours (default 366 days, configurable
1..3653). Device workers do not race independent purgers. Synchronous database
calls run off the event loop, with one in flight; shutdown drains that call as
well as device sessions, including repeated stop-caller cancellation.

Existing expiry/result/retention transactions remain authoritative. RUNNING and
uncertain work, captured cleanup/cancellation predecessors, required requests/
links, immutable attempts/receipts and v2 absence barriers remain held. Invalid
held evidence refuses queue pruning and prevents history pruning in that pass.
Expected errors have independent 60-second backoff and visible status; no hidden
repair/replay/resume or schema initialization. Queue/history are separately
committed stages; a later failure never fabricates an all-stage success/rollback.
Unchanged housekeeping does not reload Web content. Unexpected/forced internal
failure stops replacement execution; normal monitoring can survive a reported
maintenance-stage error with all existing write guards intact.

This is internal lifecycle integration, not a deployed runtime selector or a
distributed maintenance leader. No migration, DDL, live gate/profile, image/service,
lab database/secret/inventory or FTD operation changed. API startup remains on the
legacy scheduler. Runtime selection, v2 concurrent admission/cleanup, legacy
migration, automatic evidence-based recovery and real device acceptance remain.
See [Continuous Runtime Maintenance](manual/continuous-maintenance.md).

Validation: **1941 Python tests passed (209.76s)**; focused lifecycle/queue/bulk
evidence regression **165 passed (19.07s)**. Added **20 cases** across maintenance
and controller tests; BFF coverage additionally passes maintenance metadata through
authenticated/no-store status and CSRF-protected demand responses. Compileall,
Ruff, diff and all **264 changed/new-document local links/anchors** pass. Agent, browser assets and Compose are unchanged in
this increment; their separate suites were not rerun. No live activation occurred.

### Previous browser-contract checkpoint

**Continuous browser-status contract (2026-10-23).** The internal continuous
dispatcher now supplies a separate `refresh_status()` projection and owning-loop
`request_activity()` contract, consumed by the existing BFF metadata allowlist and
browser renderer. New explicit `per_device` mode keeps refresh demand available
while other devices are working, shows pending counts/checkpoint waits, renders
independent device deadlines/errors and concurrent mutation phases. The legacy
runtime/rendering path remains unchanged. No arbitrary device is represented as
a single fleet cycle. Fleet confirmation uses the oldest successful enabled-device
observation only when every enabled device has one; partial reads never imply
fleet success. Clock expiry is eligibility, not observation/result evidence.

Data/status revisions follow actual published reads, device results and explicit
committed-state notifications. Repeated demand keeps the original schedule;
generic status GET does not schedule work. Disabled and missing-storage projections
do not create a database. Held failures retain their demand and warnings. Auth,
CSRF, no-store responses and field allowlisting remain in place.

This prepares, but does **not** select the new runtime in API startup: no env
selector, optional schema/migration, gate/profile, image/service or lab/FTD change.
Application lifecycle/retention, v2 concurrent user admission/cleanup, legacy
migration, automatic uncertainty recovery and real transport/FTD acceptance remain.
See [the contract and validation](manual/continuous-dispatch.md#browser-projection-contract).

Validation: **1921 Python tests passed (207.54s)**; focused controller/BFF
regression **39 passed (12.12s)**; real Chromium **31 passed (94.26s)**. Compileall,
Ruff, JavaScript syntax, diff and all **257 changed/new-document local links/
anchors** pass. Seven new controller cases plus the additional BFF mode and
browser scenario cover conservative partial-fleet status, held demand, detached
GET, thread-safe revisions and repeated clicks without timer-fabricated success.
Agent/Compose are unchanged in this increment; their separate suites were not
rerun. No live activation or acceptance was performed.

### Previous local-settlement checkpoint

**Opt-in local cycle settlement (2026-10-22).** Added strict BEGIN `16` with exact
version/device binding and a separate four-byte terminal receipt after successful
bounded disconnect cleanup, resource drop, device/address guard release and pool
IDLE publication. A typed completion object sends the receipt nonblockingly after
handler completion; closed/full peers cannot hold the idle worker. Legacy BEGIN/
END packets/default clients, gates/profiles, mutation/verification and time/count/
snapshot limits remain. No fallback, guessed sleep or repeated ADD.

Strict clients withhold final snapshots until the exact terminal record, within
the original END deadline and <=5 seconds after snapshot completion. Missing or
invalid proof retains the device fence, while earlier typed verified results
remain committed. The internal continuous dispatcher now requires explicit strict
client capability plus settled cycle proof; legacy rounds remain default. This
attests local ordering only: no remote TCP/liveness/capacity guarantee and no
historical uncertainty, attempt, policy or incident latch is cleared/rearmed.

No API/Web/env selector, schema/migration, gate/profile/fixture, secret/inventory,
Compose/network, image/service restart or FTD change. The lab remains on its
existing legacy path. Application/Web/maintenance integration, concurrent v2 user
admission/cleanup, nonempty legacy migration, automatic uncertainty recovery and
real FTD/multi-device/load acceptance remain pending. See
[Local Cycle Settlement](manual/cycle-settlement.md).

Validation: **37 new Python and 6 new Rust cases**, including actual local socket
ordering and 100 immediate same-device handoffs without retry/yield loops.
**1913 Python tests passed (200.86s)**; **63 Rust tests passed** (58 unit plus five
process-isolated configuration tests). Locked release build, Rustfmt and Clippy
across all targets with warnings denied pass. Focused protocol/controller regression:
**179 passed (16.18s)**. Compileall, Ruff, diff and all **254 changed/new-document
local links/anchors** pass. Browser assets and Compose are unchanged; their separate
suites were not rerun. No live acceptance or rollout was performed.

### Previous continuous-dispatch checkpoint

**Continuous internal device dispatch/read demand (2026-10-22).** Added an explicit
default-disabled lifecycle over the existing parallel runner/fenced queue. Healthy
devices can start another bounded session without waiting for a slow device or a
fleet round. Work continues between polls with no global minute-long cooldown;
idle devices do not reconnect merely because another device has pending work.
Global capacity, per-device windows, 16-mutation sessions, fresh-evidence ADD
cutoffs and original authority/results remain unchanged.

Baseline/manual timing and coalesced demand are independent per device. Repeated
requests preserve the first deadline; successful mandatory/in-flight reads can
satisfy demand. Due active-session demand takes a legal checkpoint after current
verification, within existing budgets. Scoped opt-in REMOVE priority preserves
FIFO and all request/fence checks but can join after the ADD cutoff. Removal uses
fresh agent target verification, not stale initial-snapshot absence. Protection
enabled during ADD permanently retires matching authority and gets removal into
the next slot after verified completion. Read-only status is detached local
metadata; countdown expiry is not freshness proof.

Failure/lease contention/exact deferral gets a short rescheduling delay, not a hot
loop or replay permission. Original uncertainty/attention remains held while other
devices proceed. Ordinary/repeatedly cancelled stop drains active RPCs/results;
forced cancellation disables replacement/restart. Startup/restart require fresh
reads; control revision/resume changes prompt fresh policy checks, but generic
work hints alone do not poll idle devices.

No application startup/env/Web/HTTP selector, new DDL, migration, live gate/profile,
fixture, secret/inventory, agent/wire/Compose, image/service or FTD change. The
deployed serial lab remains unchanged. Transport END/guard-release settlement,
automatic evidence-based uncertainty recovery, concurrent v2 user removal/standing
admission, application/Web/retention integration and nonempty legacy rollout remain
pending. This is not live or production acceptance. See
[Continuous Dispatch](manual/continuous-dispatch.md). Added **29 synthetic cases**;
final focused new/legacy scheduler regression: **173 passed (23.29s)**. Full Python
suite: **1876 passed (200.24s)**. Compileall, Ruff, diff and all **239 changed/new-
document local links/anchors** pass. Rust, browser assets and Compose are unchanged;
their separate suites were not rerun. No live migration, image rollout or device
validation was performed.

### Previous parallel-round checkpoint

**Actual fenced parallel device rounds (2026-10-22).** An internal default-disabled
coordinator now runs independent Synchronizer contexts through actual semantic
sessions and the existing shared queue/typed result journal. Sealed device scope,
explicit matching agent capacity, local slots and transactional fences bound
concurrency; a slow FTD does not block healthy devices in other slots. Each device
has separate cycle/error/read/discovery state and a pre-read cutoff. Refill remains
bounded to 64 checks/16 admissions and 16 unfinished jobs per device/session;
existing global queue/journal limits remain. No second executor/global projection.

Caller cancellation drains current RPC/verification/session completion, stops
waiting devices and further mutations/discovery, then releases eligible leases.
Repeated cancellation cannot free a still-running RPC slot. RPC failure retains
the device fence for immutable expiry attention; verified earlier results survive
later read failure, and lost/late ADD replies cannot become guessed success or
replay. Forced internal shutdown refuses further rounds in-process. Read-only
local status is detached and does not claim Web freshness.

This is not yet a service background loop: independent baseline/manual demand,
continuous dispatch/urgent REMOVE scheduling, Web aggregation, transport slot-
settlement proof and automatic uncertainty recovery remain next. No API/env/Web
selector, migration or lab activation. Existing serial service, agent, Compose,
gates/profiles, secrets/inventory and FTD remain unchanged. See
[Parallel Device Rounds](manual/parallel-rounds.md). Validation: **109 focused
cases passed (12.33s)**, including **30 new runtime cases**. Full regression and
static validation: **1847 passed (195.89s)**; compileall, Ruff, diff and all **213
changed/new-document local links/anchors** pass. Rust, browser assets and Compose
are unchanged in this increment; their separate suites were not rerun. No image
rollout, live migration, service or multi-FTD acceptance was performed.

### Previous fenced-lease checkpoint

**Fenced per-device API leases/shared queues (2026-10-22).** Added an explicit
optional profile with sealed 1–10-device scope and 1–10 simultaneous owner limit
(developer default four). Each claim has a canonical nonce, increasing epoch and
live deadline. Token-bound queues reuse the actual existing admission, claim,
typed ADD/REMOVE result, exact deferral, cancellation/protection and audit paths;
wrong-device/old/expired owners cannot publish late results. End-of-transaction
fence checks roll back job/occurrence/journal/audit together.

Expired leases are not stolen: recover only that device's RUNNING jobs as original
UNVERIFIED results and retain the captured lease as immutable ATTENTION, including
read-only expiry. Other devices remain independent. Retention/restart/observation
does not release attention; no rearm/resolution route exists. Status is read-only
and exposes expiry separately. Global-owner guards exclude old executors; offline
quiescence/desired resume also check device leases. Earlier exact profiles retain
their serial behavior. Original standing roots/receipts and global pause/revision/
legacy cooldown metadata are preserved.

This is not a parallel Synchronizer loop or continuous dispatch yet. No startup/
GET migration, activation CLI/env/Web switch, legacy conversion, live schema/
fixture, service restart, agent/Compose/secret change or FTD operation. See
[Fenced Device Leases](manual/device-leases.md). Runtime worker lifecycle, read
timing/interactive priority and quiescence-backed automatic recovery remain next.
Validation: **45 new cases passed (3.54s)**; the earlier new/serial-scheduler
focused run passed **173 cases (13.74s)** before the last two guard cases. Full
suite: **1817 passed (191.80s)**. Compileall/Ruff/diff and all 220 changed/new-
document local links/anchors pass. Agent, browser assets and Compose are unchanged
in this increment; their separate suites were not rerun. No live migration, image
rollout, service or FTD validation was performed.

### Previous agent-concurrency checkpoint

**Bounded agent-side concurrency prerequisite (2026-10-22).** The Rust agent
supports a fixed opt-in 1–10 connection-worker limit, defaulting to the existing
serial inline path. Authenticated connections go only to idle workers; no backlog
behind active handlers, no unbounded per-client threads. Initial IPC time includes
assignment delay; expired assignments are rejected without reading their packet.

Inventory-bounded nonblocking device/address guards span every semantic handler,
including complete cycle verification/final-read/disconnect. Same-device/alias
requests fail closed while other devices can use healthy workers. Panicked guards
remain poisoned in-process; failed workers are not replaced. Fixed protocol,
feature/profile gates, agent-only credentials/pinning and existing timeouts remain.
`--check-config` reports the limit without opening SSH/listener. The tracked example
documents value 1; actual lab settings remain unchanged.

This is **not parallel API scheduling**: the API still has its global lease/
cooldown/serial device loop. No API activation, DB/schema, Compose, secret/inventory,
lab gate/profile, image rollout, service restart or FTD mutation. See
[Agent Connection Concurrency](manual/agent-concurrency.md). Remaining core work
includes independent API leases/workers, continuous dispatch/interactive priority,
uncertainty convergence, concurrent policy/cleanup and compatible migration/Web
enablement.

Validation: **57 Rust tests passed** (52 unit plus 5 process-isolated configuration
tests), including 10 new concurrency/preflight cases. Rustfmt, Clippy with warnings
denied and locked release build pass. Full Python suite: **1772 passed (189.49s)**.
Compileall/Ruff/diff and all 212 changed/new-document local links/anchors pass. Browser
assets and Compose are unchanged; their separate suites were not rerun. No live
simultaneous-device, executable-load or production acceptance was performed.

### Previous bounded-refill checkpoint

**Bounded bulk refill in the existing Synchronizer (2026-10-22).** An internal
default-false bulk capability now composes successful complete initial/priority/
final reads with atomic admission, rather than seeding RUNNING work. Across a
cycle it checks <=64 current policy rows and admits <=16 jobs; a 16-job per-device
unfinished window counts independent mutations too. No unbounded executable list.
Bounded keyset hints reset on revisions/resume barrier; restart rescans retained
evidence, and durable last-admission ordering provides device fairness.

Pending/status/claim use the distinct bulk capability, not the legacy restoration
flag. Missing/partial profiles report managed-controller errors and skip mutations
without initialization, while successful device read timestamps remain visible.
The existing cutoff, session limits/global lease/cooldown remain unchanged.
Queued bulk expiry is CANCELLED, not a fabricated CLI failure. Original unknown/
failed attempts are never replayed; read-only legacy RECONCILED_ABSENT outcomes
remain device-level bulk barriers, with their jobs/requests preserved by retention.

No environment/API/Web activation, optional schema migration, lab configuration/
fixture/credential, agent/RPC/Compose, service restart or FTD change. No production-
readiness claim. See [Bounded Bulk Refill](manual/bulk-refill-controller.md).
Synthetic controller/admission/legacy-scheduler regressions passed **130 cases
(11.10s)**, including 34 new refill cases and actual fake-agent creation/restoration.
Full suite: **1772 passed (191.90s)**. Compileall/Ruff/diff and all 203 changed/
new-document local links/anchors pass. Browser assets, Rust agent and Compose are
unchanged; their separate suites were not rerun. No image rebuild/deployment or
live FTD validation was performed.
Continuous/per-device parallel dispatch, automatic quiescence-backed uncertainty
recovery, concurrent policy/cleanup, nonempty conversion and Web enablement remain
next delivery work.

### Previous queue-admission checkpoint

**Atomic bulk queue admission/shared claim (2026-10-22).** Added an internal
all-or-nothing <=16-pair same-device admission that creates fixed system requests,
jobs, links, QUEUED attempts and audit together under the shared lease. Exact
standing identities/revisions, trusted device capability, complete fresh absence,
original source integrity, protection, history/backoff and shared capacity are
rechecked; duplicates recover immutable historical outcomes without new authority.
Any device-level unknown blocks further bulk ADDs on that device without changing
its original evidence; job creation time is bound to the original delegation.

The existing queue supports a distinct default-false bulk claim capability, keeps
the original cutoff/global cooldown and refuses simultaneous RUNNING commands on
one device. Current authority/evidence and late lease/delegation expiry checks
precede committed claim. Shared typed results, cancellation/protection, exact
pre-write deferral and lease recovery retain their original evidence contracts.

A separately explicit exact-profile upgrade retains all rows/receipts, adds a
fresh-read resume barrier and replaces dispatch guards under pause/quiescence.
It does not resume policy. Earlier profiles keep their suspended/no-dispatch
contract; startup/GET never migrate or repair. No activation CLI/HTTP/env wiring,
runtime controller, lab schema/profile/fixture, image/service restart, agent/RPC,
Compose or FTD change. See [Bulk Queue Admission and Claim](manual/bulk-queue-admission.md).

Validation: **55 new disposable queue tests**; final focused new/legacy restoration
run passed **109 cases (5.16s)**. The previous focused
bulk result/wait/protection suite passed 135 cases (7.94s), before the additional
boundary tests. The first full regression run passed **1736 cases (182.43s)**;
the final full run after the last two guards passed **1738 tests (187.06s)**.
Compileall, Ruff, diff whitespace checks and all 196 changed/new-document local
links/anchors pass. Browser assets, agent and Compose are unchanged; their separate
suites were not rerun. No image rebuild, rollout or live migration/FTD validation.
Continuous dispatch, independent device leases,
automatic reconciliation, concurrent policy admission/cleanup, nonempty conversion
and Web/runtime integration remain pending. No production-readiness claim.

### Previous captured-cancellation checkpoint

**Captured bulk cancellation settlement (2026-10-22).** The separately explicit
wait profile now freezes owned RUNNING predecessors without interrupting them,
retains completed VERIFIED/NOOP application and stops unsent/failed/unknown first
application. Exact owned attempt history binds the five-minute whole-scope review;
independent/unattributable work still conflicts. Owned queued cancellation occurs
only after the immutable root is sealed, with bounded scans instead of a job array.

Shared typed-result/deferral/lease recovery atomically appends immutable settlement
and actual-cancelling-actor audit. Original job/attempt outcomes and initial receipt
remain unchanged. Protection/retirement/newer authority wins without re-enable.
Current 100-row status separates initial states/counts from current settlement/
attention. Pending captures, including incompatible-writer terminal gaps, retain
original jobs/requests and block new authority/migration; GET never repairs them.

The explicit pause/quiescence upgrade preserves original nine member fields and
old scope hashes/receipts, adds nullable job/history bindings and a separate
immutable settlement table, and verifies full original roots/receipts before and
after. Failed DDL/copy/audit rolls back even inside caught outer transactions.
Exact older profiles remain supported without implicit upgrade; older code refuses
the expanded profile. See [Captured Bulk Cancellation](manual/bulk-captured-cancellation.md).

This is backend cancellation/result coordination, **not bulk admission/dispatch**.
The registry remains suspended; no HTTP/feature flag, agent/RPC/Compose, live
schema/profile/fixture, service restart or FTD work changed. Atomic runtime
claim/admission, actual dispatch, automatic reconciliation, nonempty conversion
and Web integration remain pending.

Validation: 31 new wait cases plus existing cancellation regressions passed
**91 tests (61.85s)**, including actual 100000-member preservation upgrade and
original-key/late-page stability with zero executable backlog. Compile/Ruff/diff
pass. Final full suite: **1683 passed (179.51s)**. All 209 changed/new-document
local links/anchors pass. Browser assets, Rust agent and Compose are unchanged;
their separate suites were not rerun. No installed-image rebuild, live migration,
service rollout or FTD validation was performed.

### Previous shared-result journal checkpoint

**Version-2 shared result journal (2026-10-22).** Added an explicit optional
1000000-attempt ledger after bulk cancellation controls, with immutable identity/
terminal outcomes and bounded original-root evidence pages. A default-false
internal pre-send hook captures an already RUNNING exact system ADD in the caller's
transaction, checking complete fresh absence, original authority, lease/deadline,
protection/device/pause, earlier uncertainty and namespace separation. It admits
no job, grants no dispatch authority and has no deployed caller.

Existing shared queue hooks record typed VERIFIED/NOOP/failure/unknown results,
exact pre-write deferral, expired-lease recovery and system status/audit without
rewriting legacy contracts. Later success never re-enables retired/protected
policy. Pending/unknown evidence survives retention; malformed held predecessors
refuse pruning. Terminal journal evidence survives ordinary queue/request pruning.
Bulk retry/dispatch remains unavailable even with the legacy restoration flag.

This is **not** a running bulk dispatcher, automatic reconciliation or captured-
wait cancellation. Running cancellation remains explicitly refused; journal
visibility does not permit interrupt/replay. The registry stays suspended. No
startup/GET migration, new HTTP/env/agent/Compose path, live schema/fixture or
service restart is included. Initialization is explicit under pause/quiescence;
old version-2 code refuses the additive journal profile. See
[Bulk Attempt Result Journal](manual/bulk-attempt-journal.md).

Validation: first 30 journal cases passed (1.33s); the shared bulk/legacy regression
run passed 157 cases (6.00s), then all 40 final journal cases passed (2.56s).
**1652 Python tests passed (162.45s)** in the final full suite. Compileall/Ruff/
diff and 201 changed/new-document local links/anchors pass. Browser assets, Rust
agent and Compose are unchanged; their separate suites were not rerun. No image
rebuild, service rollout, live data/configuration mutation or FTD operation.

### Previous cancellation/work checkpoint

**Version-2 cancellation and rolling-work preparation (2026-10-22).** Added an
explicit optional two-table cancellation extension of the exact suspended bulk
profile. A five-minute state-bound owner/Administrator decision atomically stops
the original import's unexecuted policy, retains adopted/existing targets and
leaves stopped/newer generations untouched. Whole-scope membership, immutable
sealed receipt, linked real-actor audit and revision changes commit together,
including savepoint composition after caught errors. No managed-request slot or
new admission capability is needed. Original-key replay never stops newer policy
or re-enables old policy; 100-row reports survive restart/draft pruning.

Added local progress and at-most-16-pair numerical keyset work portions, with
managed/protection revision checks and protection/device/work/evidence holds.
Observed presence is not verified execution; candidate reads are not reservations,
do not queue commands and do not advance an execution cursor. This prepares
bounded dispatch without creating a 100000-job backlog.

**Execution boundary:** the bulk profile still has no compatible attempt ledger.
Cancellation of a current unapplied member with retained ADD evidence/unfinished
work conflicts instead of inventing completed/unsent outcomes. Full in-flight
settlement, actual dispatch, nonempty conversion and Web/runtime bulk activation
remain pending. Current code recognizes either exact bulk profile; old version-2
code refuses the extension. Initialization is explicit under ordinary pause and
quiescence, never startup/GET/legacy conversion. No lab migration, gate/profile,
agent/protocol, secrets, service restart or FTD fixture is included.

See [Bulk Cancellation and Work Preparation](manual/bulk-cancellation-and-work.md).
Validation: initial focused 159-case storage/protection/cancellation run passed
(78.52s), including actual 100000-pair revocation. After additional strict/replay/
protection/hold coverage, all 59 nonmaximum new-module cases pass (2.97s).
**1612 Python tests passed (157.96s)** in the final full suite, including all
60 new cases. Compileall/Ruff/diff and 194 changed/new-document local links/
anchors pass. Browser assets, Rust agent and Compose are unchanged; their separate
suites were not rerun. No image rebuild, service rollout or live data mutation.

### Previous protection checkpoint

**Version-2 protection revocation integration (2026-10-22).** The existing
Protected-IP coordinator/private routes recognize the exact suspended bulk
profile for protection reads and permanent revocation only. A reviewed save
atomically stops matching maintenance on all devices, including disabled devices
and absent observations, retains original authority and appends linked actual-
editor audit. Every authenticated protection editor keeps their actual roles;
no promotion or extra managed request slot is needed, even at full ledger capacity
or during ordinary suspension. Identity scans use 100-row chunks.

Disable/delete and old import retries never re-enable retired policy. Unknown,
partial/mixed or unsupported optional state still permits an enabled protection
barrier with deferred-retirement audit, but refuses weakening until repair and
reviewed retirement. GET/restart does not repair or retire. Eligible unsent
ordinary ADDs are rejected, RUNNING/unknown evidence is preserved, and independent
coalesced manual removal survives protection weakening. Late failures roll back
policy, target state, revisions, audit and queue changes together.

This is a narrow backend integration, **not bulk runtime activation**. Legacy
managed readers/grants/cleanup/dispatch still refuse version2; no schema, new route,
env gate, agent/protocol or deployment configuration changes. Bulk cancellation,
attempts, rolling dispatch, nonempty conversion and API/Web import integration
remain next. No lab database/configuration, service or FTD fixture is changed.
See [the storage/protection contract](manual/bulk-policy-storage.md#protected-ips-permanent-revocation).

Validation: focused storage/protection regressions **129 passed (32.90s)**,
including 30 new protection cases, current private-route checks with a disabled
agent and the extended actual 100000-pair lifecycle. **1552 Python tests passed
(112.59s)** in the full suite. Compileall/Ruff/diff and 182 changed-document local
links/anchors pass. Browser assets, Rust agent and Compose are unchanged; their
separate suites were not rerun. No service rollout or live data mutation occurred.

### Previous storage checkpoint

**Isolated version-2 SQLite policy storage (2026-10-21).** The new developer
component atomically persists an actual root/real actor, independently retained
classified membership, effective managed grants/adoption and audit for up to
100000 pairs. It retains the existing single device/IP policy/request tables,
not a parallel policy engine. Complete sealing prevents late member insertion;
savepoints roll back the whole change even if an outer caller catches an error
and commits. Already-managed authority and original uncertain evidence are not
replaced. See [Version-2 Bulk Policy Storage](manual/bulk-policy-storage.md).

The exact suspended profile uses a distinct registry name; legacy services refuse
it even below 1000 keys. Explicit initialization permits fresh empty managed state
only, under pause/quiescence; existing lab/legacy/partial/incident state is refused,
not converted or erased. Limits are 200000 retained keys, 400000 request slots
with a positive 200000-slot actual-retirement reserve, 128 roots/1000000 members.
New authority refuses leases/pending/uncertain work and unsupported optional state.
Owner recovery, 100-row historical/current pages, exact-revision policy retirement,
restart/pruned-draft receipts and original-key non-reenable are implemented.

This is **not connected to runtime API/Web, cancellation/protection or dispatch**.
There is no migration CLI/new env gate or live activation. Nonempty development
conversion, version-aware protection/cleanup/cancellation/attempts and bounded
dispatch remain next. The current lab remains unchanged in its legacy profile;
no production rollout is involved and no device work was added by this increment.

Validation: **1522 Python tests pass** (109.34s), including **41 new storage cases**.
The initial storage-only run passed 29 cases (23.46s), including actual 100000-pair
storage/paging/restart/pruning and zero jobs; the final full run includes the
additional strict/capacity/uncertainty/corruption cases. Compileall/Ruff/diff pass.
Installed-image and documentation checks are recorded in the new development-log entry.

Separate installed Python 3.12 validation passed: 100000 persisted pairs and
members, restart/draft pruning, 100-row late pages, one policy retirement and
original-root replay without re-enabling it; zero jobs, integrity/FK checks pass.
The container had no network/lab mounts and used only a synthetic SQLite database.
235 local links/anchors pass. Browser/agent/Compose assets are unchanged; their
separate suites were not rerun. No service rollout or live data mutation occurred.

### Previous format checkpoint

**Large-import intent format foundation (2026-10-21).** A separate pure version-2
descriptor now binds a complete classified manifest of up to 10000 addresses /
ten explicit devices / 100000 pairs. Streaming verification binds exact cells,
adoption/existing/protected-exclusion classifications, counts and original
preparation/operation references without a full JSON target array. The descriptor
stays within 8192 bytes. Duplicate/coerced/partial/unknown/noncanonical data fails;
old unversioned hashes, keys and 1000-pair limits retain their original meaning.

An internal owner-bound preparation read composes this proposal in one SQLite
snapshot with <=100-row scans, full original digest/parity and expiry checks.
It refuses already confirmed/cancelled/expired plans and reports non-executable,
no policy saved/no work admitted. It writes no root, schema, policy, receipt,
audit, hint or job; no API/Web/controller/maintenance caller accepts the format.
See [Large-Import Format and Capacity](manual/bulk-import-capacity.md).

This is **not expanded persisted authority or executable bulk import**. Versioned
root/indexed membership/effective-policy persistence, positive retirement reserve,
attempt/report/cancellation capacity and bounded dispatch still need coordinated
implementation/migration. No lab restart, optional migration, gate/profile/secret
change or FTD fixture is included. Validation details are recorded in the new
development-log entry; the running lab remains the preceding API/Web release.

Validation: **1481 Python tests pass** (85.19s), including **85 new format/journal
cases** (6.66s focused). Compileall/Ruff/diff and 226 local links/anchors pass.
Separate installed Python 3.12 image builds/reverifies a saved 100000-pair proposal
with a 694-byte descriptor and restart stability: no policy schema, jobs or audit
events, no network/lab mounts. The pure maximum-stream test checks <8 MiB peak
traced working memory, not total application/database memory or hardware capacity.
Browser assets, agent, Compose and runtime callers are unchanged; their separate
suites were not rerun. The separately tagged validation image was not deployed;
no running service, live data/configuration or FTD was touched in this increment.

### Previous whole-list read checkpoint

**Whole standing-list selected reads (2026-10-21).** Legacy standing-list Web
preparation now fetches its exact complete selection through a separate strict
read-only private resource, not the whole registry or an API loop over individual
pairs. One SQLite transaction reads at most 1000 selectors in 100-pair policy/
summary chunks, preserving shared revision/time and exact missing membership.
The BFF rejects substituted single/global/page views, indexes selected entries
once and validates every target. Capacity uses global retained keys, including
stopped records outside selection. No new key is charged for an existing stopped
selected target. See [Standing Address Lists](manual/managed-batch-grants.md#bounded-whole-batch-policy-reads).

No capacity, schema, canonical authority, protocol, agent, credentials or gate
change. All-or-nothing legacy consent/admission and final atomic revalidation
remain; the current 1000-key limit is not raised. Larger versioned retained
authority/attempt/report/cancellation capacity and rolling dispatch remain next.
No live migration, import or test mutation is authorized by this increment.
Validation and rollout are recorded in the new development-log entry.

Validation: **1396 Python tests pass** (81.24s), including 30 new batch-selection
cases; focused batch/selection checks **73 pass** (7.28s). Compileall/Ruff/diff
and 173 local links/anchors pass. Built Python 3.12 image prepares 1000 synthetic
pairs without full reads, queued work or state changes, with no network/lab mounts.
Browser assets, agent and Compose are unchanged; separate suites were not rerun.

Paired API/Web deployed to the existing lab with checked private SQLite backup
and previous-image rollback tags. API ready/socket, fresh read 15:20:33Z/no error.
Schema and all twelve retained queue/policy tables match backup exactly; registry
revision 4/suspended, enabled managed 0, 12 VERIFIED/1 NOOP/no pending. Read-only
batch smoke distinguishes global total 1 from two missing selectors. All six
experimental flags/development auth remain false, addition profiles 0 and optional
import tables absent. Anonymous Web401/TLS-verified auth redirect302; agent/Caddy/
Authelia unchanged, API/Web network mode none, sole published loopback443. No new
lab schema, fixture, FTD mutation, provider traffic or feature activation.

### Previous selected-read checkpoint

**Bounded selected-policy reviews (2026-10-21).** Single-pair grant, retirement
and removal Web reviews now fetch only their exact pair through a strict private
read-only POST (maximum 100 selectors). The result distinguishes global totals,
requested/missing pairs and existing selected policy/attempt summaries in one
SQLite read snapshot. BFF refuses substituted whole views/pages, duplicates and
mismatched literal selectors. Global corruption, partial state and revision
conflicts remain explicit; no read authorizes or initializes anything.
See [selected-policy reads](manual/managed-shuns.md#exact-selected-policy-reads-for-single-pair-reviews).

This removes a full-registry dependency before capacity expansion; the 1000-key/
accepted-pair and existing ledger/retirement limits remain unchanged. At this
checkpoint legacy whole/batch reviews were not replaced; the newer whole-batch
increment above preserves complete scope in its own resource. No schema,
protocol, credential, agent or feature-activation change is included. Validation/
deployment details are recorded in the latest development-log entry.

Validation: **1366 Python tests pass** (75.42s), including 35 new selected-read/
BFF cases. Compileall/Ruff/diff pass. Built Python 3.12 image exercises all three
single-pair Web reviews with no whole-registry fetch, changed policy, queued work,
lab mount or network. Browser assets/agent/Compose are unchanged; their separate
suites were not rerun for this read-transport increment.

Paired API/Web deployed to the existing lab with checked SQLite backup and
rollback tags. API ready/socket, fresh read 14:16:31Z/no error. Schema and twelve
retained queue/policy tables match backup: 12 VERIFIED/1 NOOP/no pending, registry
revision 4/suspended, enabled managed 0. Scoped smoke correctly distinguishes
global total 1 from a missing selected pair without creating it. All experimental
flags/development auth remain false, addition profiles 0, optional import tables
absent. Agent unchanged; anonymous Web 401/TLS-verified auth redirect 302 and
only Caddy loopback443 published. No schema/profile/credential/provider activation.

**Managed-import Web workflow (2026-10-21).** Operator navigation now opens
saved preparations, exact classified reports and retained owner receipts at
`/managed-imports`. Separate session/CSRF/age-bound forms authorize recurring
policy with typed accepted pair count and consent, or stop only uncompleted
application with retained/applied/waiting/attention outcomes. Confirmation UUIDv5
is reproducible from the immutable preparation, so Web restart/unknown replies
do not create another operation key. There is no automatic mutation retry or
frozen-form replacement; paging retains count/consent/token. Historical receipts
and current cancellation settlement are explicitly different screens.
See [Managed Import Web](manual/managed-import-web.md).

Both BFF configuration and API status gate new policy, while cancellation stays
available with admission off. Base-only pages report uninitialized optional state
without migrating. Legacy one-time preview remains separately reachable; this is
not the 10,000-IP executable release. Current 1000 accepted-pair/key limits,
separate dispatch/restoration gates, protocols, credentials and schemas are unchanged.

Validation: **1331 Python tests pass** (77.33s), including 26 new Web/API cases;
**30 Chromium cases pass** (101.27s). Compileall/Ruff/diff pass. Built Python 3.12
image assets and 247 local Markdown links/anchors were checked. The
image passed prepare/confirm/cancel/status with temporary SQLite, no network/lab
mounts and zero device jobs. Deployment evidence is in the latest
[development-log entry](development-log.md#2026-10-21--managed-import-web-confirmation-and-cancellation).

Paired API/Web rolled out to the existing lab with checked private SQLite backup
and prior-image rollback tags. API ready/socket, fresh successful read 13:33:10Z,
no error. Schema and all twelve retained queue/policy tables (excluding the active
executor lease) match backup exactly: 12 VERIFIED/1 NOOP, no pending work,
revision 4/suspended, enabled managed 0. Import optional tables remain absent;
all six experimental flags/development auth false, addition profiles 0. Anonymous
Web 401, TLS-verified Caddy auth redirect 302. Agent/Caddy/Authelia unchanged;
only loopback 443 remains published. No optional migration or test mutation.
The new screen is available for inspection but import preparation/confirmation
cannot be enabled merely by opening it; capacity/activation work is still pending.

**Confirmed-import cancellation backend (2026-10-21).** A frozen whole-import
review now cancels only uncompleted initial application. Adopted/existing and
VERIFIED/NOOP-applied targets retain maintenance. Exact unsent generations and
owned queued ADDs retire/cancel atomically, without REMOVE or another policy-ledger
slot. RUNNING ADDs are captured, not interrupted: existing queue result/lease
recovery transactions settle them, preserving uncertainty and protection/newer-
generation priority. Original decision replay returns history, not live progress.
See [Import Cancellation](manual/import-cancellation.md).

Three strict private POSTs provide owner Operator/Administrator review, cancellation
and 100-row current status. Revocation remains available with new admission off.
Two optional tables, one partial index and five guards are explicitly initialized
only; new confirmation requires them, historical confirmation recovery does not.
No startup/GET migration, automatic repair, new executor, device command or Web
integration. Queue pruning retains pending captured evidence and refuses malformed
references. Downgrade to old writers is forbidden while cancellation is pending.

Validation and remaining delivery boundaries are recorded in the latest
[development-log entry](development-log.md#2026-10-21--confirmed-import-cancellation-and-in-flight-settlement).
Full Python suite: **1305 passed** (67.30s), including 45 new cancellation cases;
final cancellation/restoration checks after fail-closed tightening: **99 passed**
(3.79s). Compileall/Ruff/diff pass; 233 changed-document local links/anchors checked.
Current capacity/gates/browser/lab are unchanged; larger compatible authority and
frozen Web integration/rolling dispatch remain next. No live migration or rollout
was performed for this backend-only increment.

**Prepared managed-import confirmation backend (2026-10-21).** Fixed private API
routes now create/read/cancel unconfirmed owner preparations and confirm exact
accepted subsets behind the existing disabled standing-admission gate. One write
transaction commits canonical standing policy, explicit adoption without ADD,
protected/invalid exclusions, immutable independent reports and real-actor audit.
Already-maintained pairs keep original authority; pending/uncertain/cleanup and
revision/observation changes reject the whole scope. Original-key recovery survives
draft pruning, retirement and newer generations without re-enabling policy.
See [Prepared Import Confirmation](manual/managed-import-confirmation.md).

Reports retain draft versus confirmation identity, complete sorted scope and both
streamed checksums; owner pagination returns 100 rows. Confirmed drafts identify
their receipt and cannot be misleadingly cancelled as unconfirmed work. Explicit
two-table/four-trigger report initialization is never called by startup/requests.
Existing canonical authority, 1000-pair/key and 10000-request/attempt limits plus
retirement reserve remain; larger input is never truncated/split. Report retention
is bounded to 128 roots/1,000,000 members. No device work is admitted by confirmation.

Current browser flows are unchanged. Larger compatible authority/attempt capacity,
frozen Web confirmation and rolling execution/
progress remain pending. Validation and deployment boundaries are recorded in the
latest [development-log entry](development-log.md#2026-10-21--prepared-import-confirmation-and-retained-reports).

Validation: **1260 Python tests pass** (65.59s), including 43 new confirmation/
private-API cases; final combined confirmation/preparation suite **70 passed**
(6.03s). Compileall/Ruff/diff pass; 221 local links/anchors checked. A separate
non-root/read-only/no-network Python 3.12 validation image exercises synthetic
prepare/adoption/confirmation, draft pruning, original-key replay and reports
with no queue work or lab mounts. No lab deployment/restart, optional migration,
policy fixture, credential/profile/gate change or FTD request in this increment.
Browser/agent/Compose assets are unchanged; their separate suites were not rerun.

**Bounded Managed tab integration (2026-10-21).** Private read-only policy pages
now return at most 100 keys with page-scoped restoration/queue summaries, explicit
global totals and stable device/IPv4 ordering in one SQLite read transaction.
The authenticated tab uses this resource rather than the legacy full snapshot.
Previous/Next links bind the managed revision; conflicts show an explicit current-
policy link, not silent rebasing or an uninitialized/empty-state claim. Invalid
pages refuse instead of clamping. Current observation/attempt changes still refresh
the same page; displayed-target control selectors stay bounded to that page.
Cleanup panels remain independent. See [Managed Shuns](manual/managed-shuns.md#read-only-managed-shuns-page).

Original full-view review/admission semantics and all 1000-key/10000-request/
10000-attempt bounds remain unchanged. Reads preserve older-generation uncertainty,
verified-only timestamps and actor attribution, refuse orphaned/partial/unsupported
state, initialize no schema and emit no hints, jobs, policy or audit writes.
This removes a read-side prerequisite, not the remaining confirmed-import,
adoption, retained-capacity or rolling-dispatch work. No gate/profile/credential
change or new device fixture is authorized by the update.

Validation: **1217 Python tests pass** (62.96s), including 21 new pagination cases;
**28 Chromium cases pass** (100.59s). Compileall/Ruff/diff pass; 184 local links/
anchors checked. Synthetic full 1000-key reads preserve legacy status parity,
bounded summaries, restart/conflicts, corrupt-state refusal and unchanged data.
Built-image preflight checks 101 synthetic pairs in a read-only/no-network
container with no lab mounts.

Paired API/Web deployed with checked private SQLite backup and matching rollback
tags; agent/Caddy/Authelia unchanged. API ready/socket, fresh read 10:44:43Z/no error,
page reports the existing one retired target/revision 4, anonymous Web 401 and
TLS-verified browser authentication redirect 302. Twelve queue/policy tables and
the complete schema match backup; 12 VERIFIED/1 NOOP/no pending, registry remains
suspended, enabled managed targets 0. All six experimental flags/development auth
false, addition profiles 0, sole listener 127.0.0.1:443. See the latest
[development-log entry](development-log.md#2026-10-21--bounded-managed-policy-pagination)
for exact images and rollback evidence. No live migration or fixture was created.

**Durable bulk-import preparation foundation (2026-10-21).** An explicitly
initialized, non-authoritative SQLite journal freezes up to 10,000 parsed rows/
ten selected devices/100,000 proposed pairs. It retains owner/roles, UTC expiry,
managed/protection revisions, labels, generated line diagnostics and exact proposed
ADD/adoption/already-managed/protected exclusions without pasted source/comments.
Owner recovery lists and 100-row pages survive restart; full-scope digest verification
streams 100-row chunks. Header/member updates are immutable except first draft
cancellation. Four retained drafts per owner/sixteen globally and explicit ten-
minute expiry pruning bound storage without touching independent evidence.
See [Durable Import Preparations](manual/managed-import-preparations.md).

Prepared/expired/cancelled reports and even verified digests always return
`can_execute=false`: no standing authority, origins, queue/audit-success, hint,
credentials, SSH or request renewal. Optional unknown managed state refuses
classification rather than inventing unmanaged state. Existing 1000-key policy/
canonical bounds, gates and current UI flows are unchanged. No startup/GET or
HTTP/Web/worker path initializes or uses the journal. No lab migration/deployment/
restart, policy fixture, gate/profile/credential change or device write occurred.

Validation: **1196 Python tests pass** (61.30s), including 27 new synthetic cases;
the targeted journal suite passes in 3.52s. Compileall/Ruff/diff checks pass.
Coverage includes maximum 100,000-pair scope, paged/streamed reads, restart/owner
separation, exclusions/adoption provenance, source privacy, frozen revisions,
immutable/missing/tampered rows, partial schema refusal, concurrent quotas,
exact expiry/draft pruning and late-insert/outer-transaction rollback. Independent
policy/queue/attempt/origin/audit tables are unchanged. Agent/browser/Compose/runtime
paths untouched; those separate suites were not rerun for this isolated module.

Next: capacity-compatible paged standing policy/attempt ledgers and an atomic
confirmed-import authority/root with exact accepted-scope adoption/exclusions and
durable progress, then bounded rolling dispatch. Confirmed work must outlive
preparation expiry/pruning; never attach jobs to an expiring draft. This is not
10,000-address executable-import, throughput or production acceptance.

**Permanent protection retirement (2026-10-21).** Explicit enabled-protection
saves now permanently retire matching managed targets across missing observations
and disabled devices, preserving intent/generation/original authorization and
real editor roles. One transaction changes protection, bumps managed revision
once, appends linked per-target/root audit and cancels valid unsent ADD/restoration.
RUNNING work, cleanup waits, uncertainty and retained incident decisions survive.
Full managed-request ledgers do not block this fixed protection revocation.
Disabling/deleting never resumes old policy; new explicit consent is required.

Unknown/partial optional state permits strengthening, with deferred retirement
recorded honestly. Persisted enabled protection is the barrier: weakening is
refused until state is readable and matching maintenance is retired atomically.
Startup/GET do not initialize or sweep policy. New forms carry reviewed managed
revision (including Add) and permanent-retirement wording instead of a resume
checkbox. Dirty/stale edits do not rebase silently. Legacy typed compatibility
fields cannot resume policy. SQLite save failures return503/unconfirmed, not success.
See [Protected IPs](manual/protected-ips.md).

Validation: **1169 Python tests pass** (55.91s), **27 Chromium tests pass**;
compileall/Ruff/diff pass. Includes full-ledger retirement, actor/generation
preservation, corruption/repair/restart barrier, old-key non-reenable, newly
authorized policy on disabled entries, late-audit/HTTP rollback and synthetic
end-to-end release/restart/new-consent behavior and honest RUNNING ADD settlement.
Shared schema validation also treats missing retirement/authorization columns as
unknown, blocking ordinary removal rather than inferring an empty policy.
Agent/protocol/Compose unchanged
in this increment. No new schema, optional migration, gate/profile/credential
change, policy fixture or live test mutation. The ordinary lab read recovered
after the operator restored networking: confirmed 08:52:58Z, no error.

API/Web deployed with checked private SQLite backup/paired rollback images;
agent/Caddy/Authelia unchanged. API ready/socket, fresh final read 09:01:43Z with no
error, TLS-verified HTTPS 302. Twelve queue/policy tables match backup exactly;
12 VERIFIED/1 NOOP/no pending, registry 4/suspended, enabled targets 0, seven
retained managed tables/no incident ledgers. All six experimental flags and
development auth remain false. No startup retirement sweep or state migration.

Bulk design inspection is recorded in the working-version plan: keep existing
1000-pair/registry bounds until durable import roots, 100000-pair paged policy
reads, bounded rolling dispatch and retained request/attempt capacity are jointly
implemented. No large-load readiness claim from increasing text limits alone.
This increment closes protection lifecycle as a prerequisite; bulk admission,
adoption/exclusions and parallel execution remain next.

**Per-device credentials foundation (2026-10-21).** Explicit opt-in agent-only
ID/login/password-secret mapping supports different credentials per FTD, covering
every configured stable ID with no shared fallback. Legacy reads/removals and
cycles v1/v2/v3 share the lookup. Password reads are bounded, regular-file-only,
exact-byte and source-buffer-zeroized. `--check-config` validates configuration/
all secret files and exits without SSH, a listener or database access. Public
inventory rejects credential/unknown/duplicate fields and coerced identity/state;
SQLite regression preserves observations/history across same-ID IPv4 changes.
The public inventory host path is configurable in `.env`. DNS/custom ports and
parallel execution remain separate work. See
[Per-Device Credentials](manual/per-device-credentials.md).

The opt-in Compose overlay supplies agent-only read-only mapping/secret mounts
and removes the legacy shared secret. Git/build exclusions cover real files.
Base Compose explicitly retains shared mode. No actual lab credential, inventory,
profile, gate, optional schema or policy authority changed; credential migration
and live per-device authentication need separate approval. Next: durable bulk-
policy capacity, managed adoption/exclusions and permanent whitelist retirement,
then continuous parallel per-device dispatch.

Validation: **1158 Python tests pass** (55.82s), **47 Rust tests pass** (43 unit,
4 process-isolated integration); compileall/Ruff/locked release build/format/
all-target Clippy/diff checks pass. Temporary non-secret Compose validation checks
both modes, matching public paths and no API/Web credential mounts. A non-root,
read-only/no-network container validates two synthetic devices including disabled,
ignoring deliberately invalid shared settings. The new image also checks unchanged
lab shared credentials without SSH. Existing test-only unwraps were replaced with
propagated errors/context to satisfy all-target lint without weaker assertions.

API/agent deployed in the authorized lab; Web/Caddy/Authelia unchanged. Checked
private SQLite backup/prior API-agent images retained. API ready/socket, valid-TLS
auth redirect 302; 12 queue/policy tables exactly match backup, queue 12 VERIFIED/
1 NOOP/no pending, registry 4/suspended, enabled targets 0, seven retained managed
tables/no incident ledgers. All six experimental gates/development auth/agent ADD
remain false; agent remains shared mode. **Environment issue:** old agent already
timed out connecting before deployment (last confirmed 07:35:41Z); new agent has
the same timeout, no post-restart successful snapshot yet. Host TCP/22 works via
`cscotun0`, while the agent network namespace times out; no Docker-subnet overlap.
No routing/firewall/ACL changes or test writes. Restore that path before claiming
live monitoring/credential acceptance.

**Product alignment recorded; documentation only (2026-10-20).** The operator
prioritized a working version and incremental usability over further offline
incident expansion. [Working-Version Plan](working-version-plan.md) records the
agreed managed-only import/adoption, 10,000-IP selected-device scope, stable inventory
IDs/per-device credentials, parallel devices/default 4 concurrency, continuous
dispatch, interactive priority, automatic fresh-evidence recovery, permanent
whitelist retirement, import cancellation and authenticated Emergency Purge.
Separate Managed/Unmanaged tabs and rolling 24-hour cross-device detection/adoption
are required. Contradictory actions require current-state review/reconfirmation.
SMTP relay/digest/whitelist alerts are specified as lower-priority follow-up.

The normative amendment explicitly supersedes conflicting older target decisions,
not current code or live authorization. Existing implementation still has its
documented capacity, serialization/cooldown, adoption, protection and uncertainty
constraints. Per-device execution, safe uncertainty reconciliation, accepted-subset
confirmation, migration/rollback and Purge concurrency contracts require design/
implementation before release. No code/schema/configuration/credentials/gates or
lab state changed, and no services restarted. Documentation links and diff checks
were validated; the previous 1142-test result below is historical, not a new run.
Next: implement the working-version delivery order with scoped validation. Existing
uncertainty/receipts and consumed fixture authorizations remain preserved.

**Whole-scope incident isolation and healthy-policy resume (2026-10-20).** After
administrative acknowledgment, separate offline ISOLATE_INCIDENT can retire all
current enabled policy in an ordinary/single/fleet case and retain immutable
device/IP exclusion latches. Every original fleet member remains covered,
including missing current devices. Original UNVERIFIED/ATTENTION, authority,
queue and evidence remain. New manual ADD/REMOVE, managed cleanup, MAINTAIN and
restoration are blocked for those pairs; claims recheck before dispatch. Protected
automatic removal retains its independent priority. No release/rearm/HTTP exists.

The distinct reviewed `resume-isolated-policy` validates every retained exclusion,
acknowledgment, full scope/latch, exact retired/absent policy and jobs/links before
resuming other enabled healthy policy with a fresh-read barrier. Every independent
ordinary uncertain predecessor needs its own decision; every failed/uncertain
restoration still needs its own abandonment. Normal and restoration-only unrelated
resume remain strict. Separate reviewed two-table migration, checked backups,
five-minute reviews, typed IP/count, original-key replay and atomic audit rollback
apply. Startup/GET never initialize optional state. Original related jobs/requests
remain held beyond retention, including later RECONCILED_ABSENT REMOVE evidence.
See [Incident Isolation](manual/incident-isolation.md).

Validation: **1142 Python tests pass** (58.42s), including29 new isolation/resume
cases; compileall/Ruff/CLI help/diff checks pass. Tests cover205-target full scope,
single cleanup, missing devices, retirement/rearm refusal, independent uncertain
ADDs, protected removal, claim revalidation, immutable/malformed latches, replay,
checked migration and atomic rollback. Agent/protocol/browser assets unchanged.
API/Web deployed in the authorized lab with checked backup/paired rollback
images; agent unchanged. API ready/socket with normal read `2026-10-20T09:06:48Z`,
no error, valid-TLS auth redirect302. Queue12 VERIFIED/1 NOOP, no pending work;
queue/protection/managed/import records match backup. Registry4/suspended, enabled
targets0, seven optional managed tables, no new incident/closure ledger, all six
experimental gates/development auth false and profiles0. No isolation, resume or
new device fixture was activated. Overlapping failed-restoration/
ATTENTION cleanup still blocks because its required restoration abandonment is
not available through a partial scope. That composite decision, archival, Web
handling and live recovery/load/traffic/reboot/production acceptance remain pending.

**Reviewed incident acknowledgment (2026-10-20).** The separate offline
`ftd-shun-incident-maintenance` CLI supports reviewed optional-ledger migration
and ACKNOWLEDGE_UNRESOLVED for ordinary UNVERIFIED ADD/REMOVE and single/fleet
ATTENTION cleanup. It records operator review/reason with immutable evidence,
original-key receipt and audit. Full original fleet membership and all captured
ADD evidence are frozen, including missing current devices; typed IP/count and
five-minute review prevent changed/partial confirmation. Checked backups,
quiescence/both existing pauses and atomic audit rollback apply. Ordinary-only
databases need no managed initialization. Startup/GET never create the ledger.

Attention catalog/detail shows acknowledgment separately with current-case and
retained-receipt counts. Original outcomes/counts, policy, reservations, evidence
holds and resume blockers remain. Acknowledgment keys cannot gain other queue/
policy/restoration/cleanup/abandonment authority; exact replay stays observational
after expiry or later REMOVE reconciliation. Restoration abandonment remains a
separate action. See [Incident Acknowledgments](manual/incident-acknowledgements.md).

Validation: **1113 Python tests pass** (56.27s), including 36 new cases for full
205-target review, original ADD outcomes, stale/typed/actor/key conflicts, expiry,
concurrent replay, checked CLI backups, immutable retention and audit rollback.
Compileall/Ruff/module CLI help/diff checks pass. No browser assets, agent or
wire protocol changed. API/Web deployed to the authorized lab with checked backup
and paired rollback images; agent unchanged. API ready/socket, successful normal
read `2026-10-20T08:48:40Z`, no error, TLS-auth redirect302. Queue12 VERIFIED/1 NOOP,
no pending work; queue/protection/managed/import records match the backup exactly.
Registry4/suspended, enabled targets0, seven optional tables; all experimental
gates/development auth false and profiles0. The optional acknowledgment ledger is
not initialized there; migration and
actual decisions still require scoped approval. Executable uncertainty resolution/
ordinary-fleet isolation, archival and live load/recovery/production acceptance
remain pending. Administrative acknowledgment does not resolve device uncertainty.

**Uncertainty evidence survives retention (2026-10-19).** Automatic queue cleanup
now preserves UNVERIFIED jobs and captured ADD predecessors of single/fleet
WAITING_ADD, ADMITTING and ATTENTION cleanup, including linked requests/batches.
Previously these terminal records could expire and remove evidence needed for
inspection/resume blockers. Malformed held fleet references abort queue pruning
in its transaction. Normal verified/completed history still expires; existing
REMOVE reconciliation remains RECONCILED_ABSENT, not invented VERIFIED.

Offline fleet `attention-case` now exposes each captured ADD separately from the
cleanup REMOVE outcome, with explicit missing/inconsistent/not-captured states.
Full reference validation precedes paging and outcome changes invalidate digests.
History/detail pages explain the evidence-retention exception. No automatic
closure/archive, new schema, migration, device operation or feature activation.
Older already-pruned records cannot be reconstructed; unresolved evidence may
grow beyond the configured window. Ordinary/fleet executable incident decisions
remain next, followed by separately scoped recovery/load/production acceptance.

Validation: **1077 Python tests pass** (53.62s), **27 Chromium tests pass**;
compileall, Ruff and diff checks pass. Includes 29 additional regressions for
367-day retention, original-key replay, audit rollback, full fleet references,
original ADD outcomes and changed-page snapshots. API/Web rebuilt/deployed in
the authorized lab; agent unchanged. Checked private backup and rollback images
retained. API ready/socket with successful read at `2026-10-19T11:41:58Z`, no error;
TLS-verified HTTPS302. Queue remains 11 VERIFIED/1 NOOP, zero pending, registry
revision4/suspended, enabled targets0, seven optional tables/no closure ledger,
all six experimental API gates false, development auth false and profiles0.
Offline unrelated-resume/inspection code is now packaged, not invoked in the lab.

**Separate unrelated-policy resume (2026-10-19).** Offline
`review-resume-unrelated` / `resume-unrelated-policy` can resume other enabled
standing targets after validating every retained restoration abandonment against
its unchanged attempt/job/delegation and permanently retired device/IP policy.
Normal `resume-policy` remains strict. No implicit closure migration, new grant,
outcome reset, retry, HTTP route or device call is added. Ordinary uncertainty,
extra unclosed attempts and waiting/attention single/fleet cleanup still block.
Checked exclusive backup, five-minute state-bound review, fresh-read barrier and
atomic `MANAGED_UNRELATED_POLICY_RESUMED` audit preserve original authority and
all per-pair latches. See [Unrelated Policy Resume](manual/managed-unrelated-resume.md).

41 new synthetic tests cover real local grant/attempt/abandonment/recovery paths,
missing/contradictory evidence, isolation scope, frozen review, backup and rollback.
Full suite: **1048 tests pass** (52.14s); compileall, Ruff, module CLI help and
diff checks pass.
No lab database was accessed, no services deployed/restarted and no gates or
device profiles changed. No schema/agent/protocol change. The closure ledger is
still not initialized in the lab; new activation needs separate approval.
Next: ordinary/fleet incident decisions and separately scoped recovery/bulk/load/
reboot acceptance. This command does not resolve an unknown device outcome.

**Complete read-only incident inspection (2026-10-19).** The offline
`attention-case --case-id kind:UUID` command supplements the catalog's five-device
sample with the entire retained fleet scope, ordered by device ID in 100-target
pages. Original reviewed metadata and current inventory/policy/cache context are
separate; missing current devices remain in scope. Detail digests bind both the
case and retained state, refusing cross-case/catalog reuse or changed snapshots.
Malformed full scope, missing cases and out-of-range pages refuse explicitly.
Ordinary, restoration and single-cleanup cases retain their original evidence and
honest missing-job state. No resolution, retry, migration, audit or FTD call occurs.
See [Attention Inspection](manual/managed-attention.md#inspecting-one-complete-case).

Validation: **1007 Python tests pass** (47.35s), including 26 new detail/CLI
regressions; compileall, Ruff, module CLI help and diff checks pass. Offline-only
source change: no service restart/deployment, lab DB access, gate/profile change
or device mutation. No schema/agent/protocol change. Executable ordinary/fleet
incident handling and safe unrelated-policy resume remain next; this increment
provides complete diagnostic scope, not a new recovery authorization.

**Managed lab lifecycle completed and closed (2026-10-19).** The separately
approved device1/fpr1010-lab / `198.51.100.252` experiment passed reviewed
seven-table initialization, explicit standing consent, VERIFIED initial ADD,
operator-induced disappearance, VERIFIED restoration under the same intent/
generation and atomic retirement/VERIFIED removal. Independent Basic SSH checks
confirmed initial presence, external absence, restored presence and final absence.
Original grant replay returned only its historical receipt without re-enabling
policy. API/Web restart and two scheduled baselines (`10:30:26Z`, `10:38:47Z`)
confirmed no re-add with controller capability still enabled. See the
[runbook](manual/managed-lifecycle-validation.md) for scope and exact evidence.

Window closed by `10:41:21Z`, before the approved `11:09Z` deadline. All six
API admission/execution/controller/cleanup gates are false; agent ADD is again
absent/default-off and addition profiles0. Desired restoration is suspended,
ordinary mutations resumed, API/Web/agent running, normal read successful at
`10:41:03Z` and HTTPS authentication redirect302 with valid TLS. Optional seven
tables and retired generation1 remain, with two VERIFIED attempts and three
VERIFIED fixture jobs; total queue11 VERIFIED/1 NOOP, no pending/uncertain work.
Prior audit and five unrelated policy/import/device tables are preserved. Checked
before/after backups and original receipts remain private on-volume and on-host.
This fixture authorization is consumed; do not re-enable or repeat it implicitly.

Also fixed and deployed root-only socket/state initialization after a real
recursive chown/private-backup startup failure. New initializer exits0 on the lab
without changing private modes/owners or broadening capabilities. Disposable
Docker regression reproduces the old failure and verifies the new command twice;
Compose validates with temporary non-secret examples. **981 Python tests pass**
(47.85s), compileall/Ruff/diff pass. No API/Web/agent binary rebuild was needed.
Next: ordinary/fleet uncertainty handling and safe unrelated-policy resume,
then separately scoped bulk/load/traffic/reboot acceptance. One-device CLI
evidence is not production readiness or permission for general restoration.
Earlier preparation/default-off checkpoints below are historical.

**Managed lab activation approved; preparation only (2026-10-19).** The operator
approved the exact device1 / `198.51.100.252` lifecycle in the
[runbook](manual/managed-lifecycle-validation.md), including the trusted-host
actor, seven-table migration and bounded temporary capability changes. Fresh
read-only preflight passed at `10:02:59Z`; checked private SQLite backup and
matching API/Web/agent rollback images are retained. Awaiting independent Basic
SSH absence/unused-address evidence before setup. No migration, grant, gate/
profile change, service restart or device mutation has occurred; normal monitoring
continues. The earlier pending-approval checkpoint below is historical.

**Integrated managed lifecycle acceptance (2026-10-19).** Seven new scenarios
connect the actual checked offline migration/resume CLIs, browser standing-list
confirmation, private API and shared scheduler through initial creation,
disappearance/restoration, restart, single/fleet retirement/removal and no re-add.
Disposable SQLite, private checked backups, a controlled clock and typed fake
consoles are used; no policy/queue SQL shortcuts or live fixture. Protection
cancels queued restoration and requires reviewed weakening. Disabled-controller
restart holds the original job/deadline. Lost ADD remains UNVERIFIED through
presence/absence/restart and blocks resume; lost REMOVE remains honestly
unverified until later RECONCILED_ABSENT, with policy retired and no fabricated
verified-removal event. Successful windows close with desired suspension and
experimental gates off while ordinary monitoring remains available.

All **980 Python tests pass** (46.30 s), plus compileall/Ruff/diff checks. No
production code/assets/schema/Compose/agent change was required, and no rebuild
or restart is needed for this test/documentation increment. The previous
validated API/Web rollout remains deployed. Browser tests were not repeated
because templates/JS/CSS and Web code did not change.

The [Managed Lifecycle Validation](manual/managed-lifecycle-validation.md)
runbook now defines the proposed device1/fpr1010-lab, `198.51.100.252` experiment:
reviewed optional migration, one standing intent, initial ADD, one operator-induced
external disappearance/restoration, combined final removal and no-readd checks,
then restoration of disabled capability with evidence/schema retained. Read-only
preflight at `2026-10-19T09:40:41Z` found cached fixture absence, no protection/jobs,
no unfinished/uncertain work, no optional schemas/profiles and healthy monitoring.
Scoped activation approval was subsequently received; fresh Basic-session
fixture absence is still required (see the preparation checkpoint above).
No lab policy, configuration, migration, service state or device entry was
changed. Real SSH/restoration/load/reboot/production acceptance remains open.

**Standing address-list workflow (2026-10-19).** Managed shuns now links to a
separate pasted-list form with explicit devices and recurring, not one-time,
consent. Exact-token parsing rejects the whole input on invalid/ambiguous/
unsupported rows, counts duplicates and freezes the complete address/device
product (1–1000 pairs, up to 64 devices). Separate session/CSRF-bound reviews
page by 100 through POST, preserve count/checkbox/draft during status changes
and never request Cisco refresh. Protected/observed/enabled/conflicting members
are not silently omitted or adopted.

The fixed private `maintain-batch` route uses the existing default-off standing
gate and one whole-scope transaction, not repeated single-target admissions.
Profiles, exact revisions/digest, current role/consent, optional schemas,
protection, recovery/cleanup/uncertainty/abandonment and total capacity are
rechecked. One request/all policy/audit commit together or not at all. No queue
job, import provenance, wakeup, schema initialization or policy resume occurs.
Unknown replies retain the original frozen key/body; replay returns the old
receipt without re-enabling retired targets. Receipt is not verified creation.
See [Standing Address Lists](manual/managed-batch-grants.md).

All 973 Python tests pass (43 batch cases), compileall/Ruff/diff pass; real
Chromium passes 26 scenarios (27 tests including the parent). Installed Python
3.12 image smoke verifies policy-only save, retirement/non-reenable replay,
templates and zero queue/import work in a networkless disposable container.
Validated API/Web were deployed to the authorized lab with matching rollback
images and a checked private SQLite-API backup. Agent/Caddy/Authelia unchanged;
all admission/ADD/controller/cleanup gates and profiles remain off, all optional
managed tables remain absent. No live grant, migration, fixture or device write
was submitted. Existing queue remains 8 VERIFIED/1 NOOP, Protected IPs 3, active
shuns 0; schema and 11 non-executor tables match the backup. Anonymous new Web
routes return 401 and verified HTTPS returns the normal 302 authentication
redirect. See the development log for exact artifacts and post-start monitoring.
The first normal post-start snapshot succeeded at `2026-10-19T09:08:43Z` with
no reported error and unchanged retained state; no manual refresh was requested.

Remaining release boundary: separately approved managed migration/lifecycle and
bulk/load/reboot acceptance, ordinary/fleet uncertainty resolution and safe
unrelated-policy resume. The standing workflow is delivered default-off, not
general live ADD/restoration or production readiness. The earlier checkpoints
below retain their own historical delivery state/next steps.

**Offline restoration-incident abandonment batch (2026-10-19).** Implemented
three linked controls: separately reviewed optional closure-ledger migration,
five-minute/original-UUID/typed-IP abandonment of one FAILED/UNVERIFIED restoration
case, and report/runtime retained-decision guards. Base managed initialization
still creates seven tables; startup/GET/inspection never adds the eighth ledger.
Both exact schema versions are recognized; partial/orphan/unknown state refuses.
Migration requires ordinary/desired pauses, no lease/pending work, checked private
SQLite backup and atomic DDL/audit. No history is adopted into decisions.

Abandonment freezes original attempt plus current target intent/generation and
retained state, requires a reason/current maintenance actor and retires enabled
policy atomically with immutable minimal evidence/receipt/audit. Original jobs,
attempts, outcomes/consent and already-retired dates remain unchanged. Same-key
replay returns only the old receipt, including after expiry; mismatched/changed
scope never rekeys/rebases. Overlapping cleanup blocks single-pair closure;
ordinary/fleet cases are not supported. Abandoned pairs reject MAINTAIN and
restoration; closure IDs cannot gain other authority. Attention shows a separate
decision/count without hiding original failures or treating them as verified.
Recovery retains/validates decisions. **No latch reset or resume exception:**
retained failures still block policy resume, including unrelated healthy policy.
See [Incident Abandonment](manual/managed-abandonment.md).

All 930 Python tests pass (38 new abandonment cases), compileall/Ruff/diff pass.
Final-source wheel builds; installed CLI/help and isolated maintenance/attention/
abandonment package checks pass. Structured manuals/plan/agreement updated.
No actual lab migration, closure, new authority/job/device mutation or deployment
performed; env/inventory/secrets and gates unchanged. Runtime guard code and
offline commands must use matching current images before any future authorized
migration. No UI restart is needed for this source/package-only batch.
Next: separately designed ordinary/fleet incident handling and safe unrelated-
policy resume without releasing abandoned pairs, bulk standing consent and a
newly approved live managed lifecycle. Production/restoration acceptance remains pending.

**Read-only offline attention inspection (2026-10-19).** The managed maintenance
CLI now has `attention`: retained ordinary UNVERIFIED ADD/REMOVE, immutable
FAILED/UNVERIFIED restoration and device/fleet ATTENTION cleanup in one report.
Matching restoration queue rows are not double counted. Cases distinguish
retained/pruned/inconsistent related jobs, original versus current generation,
current maintenance/protection/device state and explicitly cached observations
that are not write verification. Pending queue/managed work, recovery pauses and
leases are separate. Fleet output has an exact original count and five-target
sample, or honest inconsistent/unknown scope; no raw payload/error/comment/key.

Pages contain at most 100 cases with a stable order. Later pages require the
same retained-context digest; changed data refuses/restarts instead of silently
skipping cases. The digest is read consistency only, never write confirmation.
Optional absence is explicit/null; partial/unknown/over-capacity schema or orphan
pending system evidence refuses. Reads use SQLite read-only mode, no constructor/
startup migration, backup, audit append, latch resolution, policy change, work
hint, queue/RPC, new authority or gate/profile change. The report scans retained
context and is offline diagnostics, not a new Web polling API.
See [Attention Inspection](manual/managed-attention.md).

All 892 Python tests pass (40 new inspection cases); compileall/Ruff/diff pass.
Final-source wheel builds, its installed entry point/help resolves and all 81
attention/maintenance tests pass against the isolated installed package. No
Web/Rust/protocol/Compose/schema or actual lab state/deployment changed; nothing
needs restarting for this tool. Executable uncertainty resolution/rearm remains
unavailable. The structured manual records the next design: durable exact-case
decisions, first explicit abandonment/retirement without replay, separate later
authorization and whole-fleet/retention/recovery safeguards. Bulk standing consent
and separately approved live migration/lifecycle remain pending.

**Reviewed offline managed migration and policy resume (2026-10-18).** New
`ftd-shun-managed-maintenance` provides read-only `review-initialize` /
`review-resume` and explicitly confirmed `initialize` / `resume-policy`.
Five-minute digests bind schema, retained managed authority, executor/protection
revisions and device/protection state. Checked exclusive 0600 SQLite backups
and concurrent-commit refusal reuse recovery safeguards. Optional DDL now composes
without implicit commits: all seven managed tables/triggers/indexes, metadata
and audit commit together or not at all. Existing/partial schemas are refused,
not repaired/adopted. Initialization requires ordinary recovery pause/no pending
work and leaves empty policy/restoration suspended; startup/GET remain no-init.

Separate policy resume requires reviewed ordinary resume first, services stopped/
RPCs settled, exact schema, enabled authorized targets and no pending/uncertain/
failed/attention work or protected/disabled targets. It preserves intent IDs,
generations, original consent/dates, retired targets, immutable evidence and
queue contents. Only global desired suspension, enabled revision/fresh-read
barrier and maintenance audit change. No replay/rekey/rearm, enqueue, wake,
HTTP route, profile/gate change or device call. Reads starting before the new
millisecond barrier cannot authorize ADD. See [Offline Managed Maintenance](manual/managed-maintenance.md).

All 852 Python tests pass (41 new maintenance cases); compileall, Ruff and diff
checks pass. Final-source wheel builds; installed entry point/help and all 41
new tests against that isolated installed wheel pass. Documentation links pass.
No lab database operation, deployment, migration, resume, fixture or new device
mutation was performed in this increment. Existing lab services/gates are not
changed by shipping this offline-only tool; there is nothing to restart for UI.
Next: reviewed uncertainty resolution and bulk standing consent, then separately
approved lab migration/policy lifecycle. Actual restoration/reboot/load and
production acceptance remain unvalidated.

**Combined cleanup batch: device, fleet, ordered confirmation (2026-10-18).**
Frozen reviews now connect to the existing atomic coordinators behind independent
strict `FTD_SHUN_MANAGED_REMOVAL_ADMISSION_ENABLED=false`. True requires socket
mode/shared cleanup worker. Device admission binds reviewed intent/generation;
fleet admission checks the entire union/CAS once, never per-target commits.
An explicit preparation checkbox freezes ordered mode/digest; ready-only never
silently acquires waiting. All scope members wait behind captured RUNNING ADD,
with no early cleanup; QUEUED independent ADD still conflicts. No HTTP-to-FTD,
schema initialization, live gate/profile change or ADD/restoration enablement.

Single retirement/root/queue/unsent system cancellation remain atomic, including
new late-expiry rollback before commit. Fleet retains whole-scope rollback and
original deadlines. UI validates exact historical receipts, distinguishes
accepted/waiting from verification, preserves key/body/typed IP/choice after
unknown replies and never renews/rekeys/rebases. Both BFF configuration and API
capability must permit submission; new work alone signals the existing worker.
Current role/CSRF/strict scope/TTL/generation and sensitive-age cap are enforced.
See [Combined Managed Cleanup](manual/managed-cleanup.md).

All 811 Python tests pass (60 new admission cases), 24 Chromium scenarios/25
reported tests, compileall/Ruff/JS syntax/diff and 279 relative file links pass.
Networkless/read-only Python 3.12 packaged BFF/device/fleet ordered-barrier and
standing-grant compatibility smokes pass, with synthetic state only. Deployed
only API `78c1a0968df4` / Web `cce7282a7280`; paired
`before-combined-cleanup-20261018t1740z` images and checked 0600 volume/private
`.local/backups/state-before-combined-cleanup-20261018T1740Z.sqlite3` retained.
Full schema/all eleven non-executor tables match backup after normal baseline;
integrity/FK pass, optional schemas absent. Queue eight VERIFIED/one NOOP,
no pending/active shuns and three Protected IPs unchanged. All actual admission/
ADD/cleanup/controller gates remain off, zero profiles; env/inventory/secrets/
agent/Caddy/Authelia unchanged. Anonymous managed/status/review/confirm 401 and
TLS-verified HTTPS 302. Normal v2 cycle at 17:44:47Z: two reads/zero mutations/
8747 ms, next 17:49:47Z/no error. No live seed, control, job, hint or direct RPC.
This is disabled rollout evidence, not live managed cleanup/restoration acceptance.
Next: reviewed migration/policy resume/uncertainty resolution and bulk standing
consent, then a newly scoped live lifecycle. No consumed fixture is reused.

**Frozen single-target standing consent (2026-10-18).** Managed shuns now offers
a separate one-device/IPv4 persistent-policy review. Typed IP plus explicit
recurring-authority acknowledgement, current Operator/Admin and CSRF are
required. Frozen subject/cookie-bound scope/revisions/metadata/digest/UUID
survive explicit retry, not polling reconstruction. Uninitialized preview is
inspectable but cannot become confirmable after migration. Separate strict
`FTD_SHUN_MANAGED_POLICY_ADMISSION_ENABLED=false` controls policy-only MAINTAIN;
requires socket mode, explicit device profile and existing registry/attempt
schemas. No initialization, adoption, resume/rearm, initial ADD/queue insertion
or work hint. Single-pair grant/re-enable is explicit, not old import semantics.

Admission atomically rechecks revisions, device/protection/recovery/cleanup,
pending/running/uncertain work, retained failures and capacity; policy/audit
commit together. Original-key replay after retirement never re-enables it.
Unknown replies retain original review/key/consent, no auto retry/new intention.
Controller/agent/API ADD and migration remain separately off; combined removal
is still unconditional 503. See [Standing Managed Policy](manual/managed-grants.md).
All 751 Python tests pass (45 new cases), 23 Chromium scenarios/24 reported tests,
compileall/Ruff/JS syntax/diff and 268 relative file links pass. Python 3.12
networkless read-only packaged grant/BFF and restoration smokes pass without
live mounts/secrets/device calls. Default-off API/Web rollout checks follow in
the development log: deployed API `5c5c74dfa5fe` / Web `ce7d541859e5`, paired
`before-standing-grant-20261018t1718z` images and checked 0600 volume/private
`.local/backups/state-before-standing-grant-20261018T1718Z.sqlite3` retained.
Full schema/all eleven non-executor tables match backup after normal baseline;
integrity/FK pass. Optional schemas absent, no pending/active shuns, queue eight
VERIFIED/one NOOP and three Protected IPs unchanged. New standing-admission and
all ADD/controller/cleanup gates off, zero profiles; actual env/inventory/secrets
and agent/Caddy/Authelia unchanged. Anonymous grant review/confirm/Managed/status
401, TLS-verified HTTPS 302. Normal v2 cycle at 17:23:02Z: two reads/zero mutations/
8502 ms, next 17:28:02Z/no error. No live grant, seed, hint, job or direct RPC.
Next: reviewed migration/resume/uncertainty
resolution and bulk standing consent, then separately scoped live acceptance.

**Default-off complete-snapshot discovery and shared dispatch (2026-10-18).**
`FTD_SHUN_MANAGED_RESTORATION_ENABLED=false` now controls the independent system
capability. True requires existing API ADD/socket-cycle/large-read controls;
explicit profiles, agent ADD and optional unsuspended standing authority remain
mandatory. No migration/adoption/create/resume/rearm or executable combined
confirmation is added. Initial/priority/final complete successful reads supply
stable UTC proof only after full reconciliation. New work waits behind the
frozen cutoff and persisted >=60s cooldown, with no extra reader or executor.

Bounded to sixteen new jobs/sixty-four checks per sweep, existing 1000 policy
keys/10000 retained attempts and durable least-recent-admission fairness across
devices/restarts. Expected conflicts/capacity/backoff are holds; unexpected
errors stop subsequent mutations while retaining monitoring/final reads and
sanitized status. Managed shuns shows current hold/backoff and collapsed latest
sweep counts, separately from cached absence, pending jobs and verified results.
Reads never manufacture evidence or work. See [Managed Restoration](manual/managed-restoration.md).

All 706 Python tests (29 discovery cases and a new enabled/read-only UI case),
22 Chromium scenarios/23 reported tests, compileall/Ruff/JS syntax/diff and
networkless Python 3.12 packaged lifecycle/BFF smoke pass. Deployed only API
`cbdea24dd521` / Web `a5193eeba8be`; retained paired
`before-managed-discovery-20261018t1700z` images and checked 0600 volume/private
host `.local/backups/state-before-managed-discovery-20261018T1700Z.sqlite3`.
Full schema/all eleven non-executor tables match backup; integrity/FK pass.
Optional schemas absent, queue eight VERIFIED/one NOOP, no pending/active shuns,
three Protected IPs unchanged. ADD/admission/cleanup/controller off, agent ADD
unset/default false, zero profiles. Agent/Caddy/Authelia/env/inventory/secrets
unchanged. Anonymous managed/status 401, TLS-verified HTTPS 302. Normal v2 cycle
at 17:03:28Z: two reads/zero mutations/8580 ms, next 17:08:28Z/no error.
No live fixture, source seed, control submission, hint, new job or direct RPC.
This disabled deployment is not live restoration/reboot/load acceptance.
Next: bulk managed grants and combined execution controls, reviewed migration/
resume/uncertainty resolution, then a newly scoped lab restoration lifecycle.

**Offline system restoration queue lifecycle (2026-10-18).** A separate standing
policy source now creates deterministic snapshot/intent-bound ADD attempts under
the shared lease, without impersonating users or creating import batches. It
reuses jobs/links/FIFO/cutoff/capacity and bounded 900-second system delegations;
there is no discovery loop, runtime dispatch capability, HTTP admission, live
migration or new `.env` enablement. Normal callers keep the separate internal
restoration capability false and optional initialization is explicit/offline only.

Fresh complete UTC absence must postdate policy/latest relevant completed work;
stale/pre-write/partial/failed/present observations cannot authorize restoration.
Claims recheck source linkage, generation/revision, device/protection/cleanup,
suspension, delegation and lease. Duplicate discovery cannot multiply pending
work or coalesce system/manual authority. Initial bounds: 10000 retained attempts,
300-second per-pair gap, three per rolling hour across generations. FAILED/
UNVERIFIED remains attention after queue retention/new generations; no automatic
rearm, new ID or lease recovery clears it. Exact pre-write deferral preserves
the same job/deadline. Only VERIFIED retains actual occurrence provenance; NOOP
does not. Optional Managed shuns reads expose attempts/attention/verified dates
with timezone while the controller-unavailable notice remains truthful.

Retirement, Protected-IP edits/initial legacy protection and composite recovery
now cancel queued system work atomically; RUNNING remains ordered/uncertain.
Offline single/fleet cleanup can supersede only its queued system ADD, not
independent one-time imports. Late admission/audit failures roll back everything.
Ordinary recovery resume never resumes standing enforcement or clears latches.
See [Managed Restoration](manual/managed-restoration.md). Validation and disabled
lab rollout results follow in the log. Runtime discovery/backlog, frozen managed
grant/combined controls, reviewed resume/resolution and a scoped live lifecycle
remain the next integration work; no existing import/history is adopted.

All 676 Python tests (53 new source cases), 22 Chromium scenarios (23 reported
tests), compileall/Ruff/JS syntax/diff and 253 relative file links pass. Built
Python 3.12 networkless synthetic lifecycle/BFF smoke passes with no live mounts.
Deployed API `955caa56f971` / Web `3cef0e149401`; paired rollback images
`before-restoration-source-20261018t1634z` and checked 0600 volume/private host
`.local/backups/state-before-restoration-source-20261018T1636Z.sqlite3` retained.
Schema and all eleven non-executor tables match backup; integrity/FK pass,
optional schemas remain absent, queue eight VERIFIED/one NOOP, no pending or
active shuns. Actual ADD/admission/cleanup-worker off, agent ADD unset/default
false, zero profiles; env/inventory/secrets and agent/Caddy/Authelia unchanged.
Anonymous managed/status/control routes 401, verified HTTPS 302. Normal v2 cycle
at 16:37:31Z: two reads/zero mutations/8623 ms; next baseline 16:42:31Z/no error.
No live source seed, control submission, hint, new job or direct agent RPC.
This is disabled integration evidence, not live managed restoration acceptance.

**Fleet cleanup visibility, revocation and honest queue progress (2026-10-18).**
Optional private GET and Managed shuns now display at most 20 retained fleet
roots, active/attention first, with whole-ledger counts and labelled five-target
scope samples. Captured ADD settlement, barrier state, queue delegation and
linked REMOVE outcomes remain distinct. The progress bar counts settled jobs,
not successful writes; green requires every original target VERIFIED. NOOP,
RECONCILED_ABSENT, cancelled authority and missing/pruned history are not verified
removal. Completed records collapse; read errors/uncertainty stay visible.

Current owner Operator/Administrator or Administrator may cancel a whole waiting
scope through a strict private actor endpoint/CSRF-only BFF form. Promotion wins
→ 409, no ordinary job cancellation. Repeated confirmed cancellation is audit-free;
lost/malformed replies stay uncertain. No ADD cancellation, retirement reversal,
new work, authority renewal or refresh hint. Existing metadata/queue revisions
update regions without navigation or replacing frozen forms. No schema change,
startup initialization or gate enablement; old ready-only ledgers remain readable.
See [Managed Controls](manual/managed-controls.md#fleet-cleanup-status-and-cancellation).
All 623 Python tests, 22 Chromium scenarios (23 reported tests), compileall,
Ruff, JS syntax, diff checks and 244 relative file links pass. Python 3.12
networkless built-package smoke validates the optional view and strict BFF
revocation without live mounts/devices. Deployed API `0e22c10a595d` / Web
`302264c35e6d`, retaining paired `before-fleet-controls-20261018t1552z` images
and checked 0600 volume/private host SQLite backup
`.local/backups/state-before-fleet-controls-20261018T1554Z.sqlite3`.
Schema/all eleven non-executor tables match backup; integrity/FK pass. Optional
schemas remain absent; no pending work, queue eight VERIFIED/one NOOP, zero
active shuns. ADD/admission/cleanup-worker remain off (agent ADD unset/default
false), zero addition profiles. Agent/Caddy/Authelia and env/inventory/secrets
unchanged. Anonymous GET/control paths reject 401; TLS-verified HTTPS redirects
302. Normal post-start v2 cycle at 15:54:42Z: two reads/zero mutations/8586 ms,
next baseline 15:59:42Z/no error. No live control, seed, hint or new job.
See deployment details/limitations in the development log.
Combined admission stays unconditional 503; restoration/system-generation and
uncertainty/rearm integration, reviewed migration and fresh scoped live acceptance
remain prerequisites. The current lab has no optional fleet fixture.

**Explicit ordered fleet cleanup barrier (2026-10-18).** Separate canonical
`ordered_wait=True` mode now captures RUNNING ADDs and atomically retires/reserves
the whole reviewed scope. Default ready-only payloads/replays are unchanged;
QUEUED one-time ADD, disabled devices and existing waits still conflict. No
ready member receives early cleanup. All captured ADDs must settle before one
ordinary full-scope REMOVE request materializes under the original actor/deadline.
UNVERIFIED ADD remains uncertain and is never replayed. Exact known pre-write
deferral may be superseded only atomically with full cleanup; expiry/changed
evidence/failed admission settles EXPIRED or ATTENTION without un-retiring policy.

Reservations share existing pending/active/rate bounds, block new ADD/managed
re-enable and retain predecessor evidence. Owner/Admin cancellation serializes
with promotion, never cancels RUNNING ADD or silently switches to ordinary queue
cancellation. Recovery cancels barriers/reservations and preserves uncertainty/
immutable receipts; original-key replay cannot rearm anything. The existing
default-off shared-worker flag now processes at most eight single/eight fleet
roots before cutoff/fresh snapshots, with one lease/cooldown and no new SSH path.
Normal startup/worker/reads never initialize the optional new barrier table.
See [Ordered cleanup](manual/managed-fleet-removals.md#ordered-cleanup).

This remains offline admission/internal cancellation with no HTTP/BFF execution
or live schema seed; combined confirmation stays unconditional 503. ADD/cleanup
worker gates remain off. Executable fleet controls/visibility and restoration's
system/generation/claim/uncertainty/rearm integration still precede scoped live
validation. Test/package/default-off deployment results follow in the log.

All 597 Python tests and 21 Chromium scenarios (22 reported tests) pass;
compileall/Ruff/JS syntax/diff and 241 relative file links pass. Synthetic tests
cover all-predecessor settlement, original-deadline integrity, cancellation/
promotion races, bounded fairness, slots/rate/retention, corruption/attention,
audit/lease/expiry rollback and shared-worker fresh reads without ADD replay.
Rust/wire unchanged; no live new mutation. Packaged Python 3.12 synthetic two-ADD
barrier/promotion/rollback/replay/recovery/BFF-refusal smoke passes without network
or live mounts. Deployed API/Web `2942cfd22f14` / `b527ecb1bfd0`, retaining paired
images `before-fleet-waits-20261018t1510z` and checked 0600 volume/private ignored
host `.local/backups/state-before-fleet-waits-20261018T1510Z.sqlite3` (0700 dir).
Schema and all eleven non-executor tables match backup, integrity/FK pass, optional
tables remain absent. Queue eight VERIFIED/one NOOP, no pending/active shuns;
ADD/admission/cleanup worker off, zero eligible profiles, actual env/inventory/
secrets and agent/Caddy/Authelia unchanged. Anonymous paths 401/TLS-verified
HTTPS 302. Ordinary v2 cycle at 15:15:29Z: two reads/zero mutations/8651 ms, next
baseline 15:20:29Z/no error. No optional seed/control/new job or forced refresh.
This is not live ordered-cleanup or restoration acceptance.

**Offline atomic fleet retirement/cleanup for ready targets (2026-10-17).**
`ManagedFleetRemovals` now compares the complete frozen scope under one write
lock, retires all enabled desired targets with one policy request and admits
one ordinary whole-scope REMOVE delegation. Observed unmanaged targets are
cleanup-only, never adopted. Policy/jobs/links/retained receipt/audit commit
together or roll back, including late capacity/audit failure and admission
expiry. Disabled devices, any QUEUED/RUNNING ADD or existing waiting cleanup
reject the entire request; fleet ordered waiting remains unimplemented. This
is local admission atomicity, not cross-device transactional execution.

Explicit isolated initialization adds one immutable 10000-key fleet ledger;
normal startup/GET/worker never initializes it. Original-key replay precedes
current scope/pause/limits and cannot retire another generation or recreate work
after cancellation/pruning/restart. Root/derived policy keys cannot cross queue/
import/registry/single-handoff namespaces. Recovery preserves receipt/retirement
while cancelling ordinary queue work; orphan/transitional fleet authority fails
closed. See [Atomic Fleet Removal](manual/managed-fleet-removals.md).

No HTTP/CLI admission route, new gate, schema seed or live operation. Combined
Web confirmation remains unconditional 503. Single-target ordered handoff is
unchanged; runtime fleet waiting, system/generation/claim/uncertainty integration
and scoped live validation remain before executable controls/restoration.
All 550 Python tests and 21 Chromium scenarios (22 reported tests), compileall/
Ruff/diff/JS syntax and 239 relative links pass. Isolated packaged Python 3.12
rollback/admission/pruning/recovery/BFF-refusal smoke passes; final subsecond
rounding test preserves a valid 1-second lifetime without extending its deadline.

Deployed API/Web `d61053998b5b` / `ea732cd8598e`, retaining paired original
rollback images `before-fleet-atomic-20261017t1838z` and checked 0600 volume/
ignored host `.local/backups/state-before-fleet-atomic-20261017T1838Z.sqlite3`
in a 0700 directory. Full schema and all eleven non-executor tables match
backup, integrity/FK pass; all optional managed tables stay absent, queue eight
VERIFIED/one NOOP, no pending/active shuns. Actual ADD/admission/cleanup worker
off/zero profiles, mutation pause false, env/inventory/secrets and agent/Caddy/
Authelia unchanged. Anonymous paths 401/TLS-verified HTTPS 302. Ordinary v2
cycle at 18:41:21Z used two reads/zero mutations/8429 ms; next baseline
18:46:21Z/no error. No managed seed/control/new test job or direct agent/forced
refresh was submitted. This is not runtime fleet execution/live acceptance.

**Frozen fleet-removal scope prerequisite (2026-10-17).** A private observational
scope API and non-executable BFF review now cover one IPv4 across the union of
active local shuns and enabled maintained targets. Missing/disabled devices stay
included; multiple interfaces collapse, retired-and-missing/unrelated targets
are excluded. One read transaction covers desired generations, observations,
device enablement and protection. Empty/over-1000/unknown scopes fail closed,
never truncate or initialize optional tables. No routes, pins or raw authority
payloads are exposed. Fleet/single reviews share the immutable bounded cache;
every target and disabled-device blocker is visible. Versioned scope/action
digests are separate; a caller-owned transactional comparison rejects changed
membership/state rather than silently rebasing. See
[Frozen all-device scope](manual/managed-removal-review.md#frozen-all-device-scope).

This is not atomic multi-target admission: no per-device admission loop, queue
request, retirement, device call or restoration was added. Combined confirmation
still unconditionally returns 503, with no enable switch. Existing ordinary
removal is unchanged; all ADD/cleanup-worker gates remain off and optional lab
tables remain absent. All 509 Python tests and 21 Chromium scenarios (22 reported
tests), compileall/Ruff/JS syntax/diff checks and packaged Python 3.12 synthetic
networkless/read-only smoke pass. No live new mutation.

Deployed API/Web `353554c15e15` / `41a490d14a70`, retaining paired rollback
images `before-fleet-review-20261017t1823z` and checked 0600 volume/ignored host
backup `.local/backups/state-before-fleet-review-20261017T1823Z.sqlite3` in a
0700 directory. Full schema and all eleven non-executor SQLite tables match
backup; integrity/FK checks pass, optional tables absent, queue eight VERIFIED/
one NOOP with no pending/active shuns. ADD/cleanup worker off/zero profiles;
actual env/inventory/secrets and agent/Caddy/Authelia unchanged. Anonymous new
Web paths 401, TLS-verified HTTPS 302. Ordinary v2 read cycle completed at
18:23:29Z, two commands/zero mutations/8466 ms, next baseline 18:28:29Z/no error.
This is not combined/fleet execution or restoration acceptance.

**Protected/managed lifecycle and guarded ordinary removal (2026-10-17).**
Protected cards now report enabled maintenance counts separately from observed
shuns, including missing/disabled-device targets. Disabling enabled protection
or deleting a matching entry requires explicit acknowledgement and current
managed revision in the policy transaction. Dirty forms retain both revisions;
acknowledgement cannot silently acquire a newer scope. Malformed optional state
is unknown/not zero; weakening/manual admission fail closed while monitoring
and strengthening protection remain available. Actual actor roles are unchanged.
Queued ADD cancellation/audit stay atomic; RUNNING ADD/waiting cleanup survive.

Legacy ordinary device/fleet removal now refuses enabled managed policy within
its scope, including maintained-but-missing devices outside observed targets.
The queue repeats this under its write lock; a scope label is not an exemption.
MAINTAIN cannot race over queued/running removal. Protected automatic removal
still has priority without retiring desired intent. Offline combined admission
still works by retiring before queue delegation in one transaction. These are
admission barriers, not system-source/generation/claim integration; combined
Web confirmation remains 503, no controller/schema initialization or ADD/worker
enablement. See [Protected IPs](manual/protected-ips.md#managed-maintenance-acknowledgement)
and [queue guard](manual/operation-queue.md#managed-policy-admission-guard).

All 488 Python tests and 20 Chromium scenarios (21 reported tests) pass, including
stale acknowledgement retention/reset, mobile layout, concurrency, unchanged
running/waiting work, late audit rollback and malformed-state isolation.
Compileall/Ruff/JS syntax/diff checks and 224 relative links pass; Rust and binary
protocol unchanged. Packaged Python 3.12 actual multipart BFF/API acknowledgement,
fleet guard and optional-corruption isolation smoke pass in a networkless/
read-only synthetic container. No live new mutation.

Deployed API/Web `17eed6be119d` / `026c40c1517b`, retaining paired images
`before-managed-protection-20261017t1555z` and checked volume/ignored host backup
`.local/backups/state-before-managed-protection-20261017T155504Z.sqlite3`
(0600/private 0700). Schema and ten stable tables match backup, integrity/FK
pass; three Protected IPs report known zero maintained targets without creating
optional tables. Eight VERIFIED/one NOOP, no pending/active shuns; ADD and cleanup
worker off/zero profiles, actual env/inventory/secrets unchanged. Agent/Caddy/
Authelia unchanged, anonymous Web 401/TLS-verified 302. Ordinary v2 cycle at
15:57:55Z used two reads/zero mutations in 8649 ms, next baseline 16:02:55Z/no
error. This is not executable combined/fleet or restoration acceptance.

**Managed revocation controls, no device admission (2026-10-17).** Implemented
a separate frozen policy-only stop-maintaining review/confirmation and strict
private RETIRE endpoint. Current Operator/Administrator, CSRF/session binding,
exact IP, immutable UUID/digest and atomic global-revision/audit checks are
required; missing/protected/disabled-device targets remain revocable during
recovery pause. Receipts/retries describe the original generation, never current
device success or a newer intent. Separate owner/Admin waiting-cleanup cancel
is serialized with promotion, idempotent and keeps RUNNING ADD/retirement intact.
Unknown replies are not success; no refresh/work signal, new job or device call.
No schema/gate/initialization or live policy migration. Combined removal remains
unconditional 503; creation/re-enable/resume/controller unavailable. See
[Managed Controls](manual/managed-controls.md). Synthetic validation and the
default-off lab deployment result are recorded below/in the development log.

All 465 Python tests and 19 Chromium scenarios (20 reported tests) pass;
compileall/Ruff/JS syntax/diff and 221 relative links pass. Transport review
caught/corrected multipart versus URL-encoded cancellation before release;
the browser now asserts Content-Type/CSRF. Packaged Python 3.12 isolated BFF/API
retirement/cancel/combined-refusal smoke passes with no live mounts or network.

Deployed only API/Web (`87a3a20c9abb` / `8142c72f110b`), retaining paired images
`before-managed-controls-20261017t1523z` and checked 0600 volume/ignored host
backup `.local/backups/state-before-managed-controls-20261017T152446Z.sqlite3`.
Schema and ten stable tables match backup exactly, integrity/FK pass, no managed
tables or lab control submission. Queue remains eight VERIFIED/one NOOP, no
pending/active shuns. ADD/worker off, zero eligible profiles, actual config/
inventory/secrets unchanged. Agent/Caddy/Authelia unchanged; anonymous new Web
paths 401 and TLS-verified HTTPS 302. Persisted cooldown was respected, then
ordinary v2 cycle completed 15:27:31Z with two reads/zero mutations in 8493 ms,
next baseline 15:32:31Z/no error. No live managed-write acceptance or new fixture.

**Composite recovery safety and default-off cleanup worker (2026-10-17).**
Implemented a checked-backup offline CLI that atomically cancels old queued
work/delegations/waits, preserves running uncertainty and suspends desired
restoration plus ordinary mutation admission/claims. The additive executor
pause survives restart; monitoring stays available. Reviewed ordinary resume
never resurrects work or enables desired restoration. Web status warnings are
visible without moving content. Optional cleanup promotion now shares the
existing lease/cooldown, runs once before the cycle cutoff (at most 16 waits)
and requires fresh device observations before ordinary removal. The independent
worker flag defaults off; no optional schema initialization or admission route.
Unexpected advancement errors skip cycle mutations, not monitoring. All ADD/
restoration gates remain off, frozen confirmation still always rejects 503.
See [Offline Recovery](manual/recovery.md) and
[Managed Removal Handoffs](manual/managed-removal-handoffs.md).

Synthetic validation covers private verified/no-overwrite backups, concurrent
commit refusal, atomic audit rollback, old-schema migration, pause/restart,
ordinary resume, protected discovery suppression and shared-worker behavior.
All 440 Python tests and 18 Chromium scenarios (19 reported tests) pass,
including closed-menu recovery/worker warnings and stable desktop/mobile layout.
Compileall, Ruff, JS syntax, relative links and diff checks pass. Packaged Python
3.12 CLI/API/template smoke passed with disposable SQLite in a networkless/
read-only container; Rust/wire unchanged.

Deployed only API/Web (`c301d62eeb9f` / `466f4e540846`) under standing lab
authorization. Retained paired images `before-recovery-20261017t1505z` and
checked 0600 volume/ignored host backup
`.local/backups/state-before-recovery-20261017T150139Z.sqlite3`. The only schema
change is default-zero mutation pause metadata; no recovery command, managed
schema seed, policy/job admission, gate or actual environment/inventory change.
All ten stable tables match backup; integrity/FK checks pass, queue eight
VERIFIED/one NOOP with zero pending/active shuns. All ADD gates and cleanup worker
remain off, zero eligible profiles, no managed tables. Ordinary v2 cycle at
15:02:33Z used two reads/zero mutations in 8601 ms; next baseline 15:07:33Z and
no errors. Anonymous Web paths remain 401; TLS-verified HTTPS redirects 302.
Agent/Caddy/Authelia unchanged. This is not a live restore or managed write test.

**Preparatory managed-removal review and read-only cleanup visibility (2026-10-17).**
Operators/Administrators can select one retained managed target and prepare an
immutable session/cookie-bound review. Confirmation is unconditionally 503:
no admission call, policy/job/audit change or device action, even with a forged
enablement flag. Optional private GET and authenticated view distinguish absent
schema/unavailable state, waiting/attention and actual linked queue outcomes;
active/attention are prioritized and settled rows collapsed. Opening/reviewing
never initializes tables. Pure canonical intent is shared without Web importing
the coordinator. All 424 Python tests and 18 Chromium scenarios (19 reported
tests) pass; compileall/Ruff/JS syntax/diff/link checks pass. See
[Managed Removal Review](manual/managed-removal-review.md).

Deployed only API/Web to the authorized lab after preserving paired images
`before-managed-review-20261017t143643z` and a checked 0600 SQLite backup on the
volume/ignored host path. Packaged Python 3.12 isolated review/refusal/footer
smoke passed. No managed/handoff tables exist after deployed GETs; stable device,
policy, queue/request/origin/state/events match backup exactly. Eight VERIFIED/
one NOOP, zero active shuns, policy three entries/revision 3 and disabled ADD/
zero eligible devices are preserved. Integrity/foreign keys pass. Agent/Caddy/
Authelia IDs unchanged; normal v2 cycle at 14:40:16Z used two reads, zero mutations,
11494 ms, next baseline 14:45:16Z/no error. Anonymous new Web paths are 401 and
TLS-verified HTTPS returns 302 to auth.lab.test. No live identity spoofing, seed,
configuration change, admission or forced refresh. Reload browser tabs once;
authenticated visual checks and executable managed integration remain pending.

**Offline managed removal handoff coordinator (2026-10-17).** Implemented
single-target reviewed RETIRE_AND_REMOVE: atomic retirement and ordinary removal
or durable WAITING_ADD, without cancelling/overlapping a running ADD. Immutable
composite authority, original deadline, concurrent/idempotent replay, bounded
leased settlement, known pre-write deferral, uncertainty preservation and
attention/cancellation are covered. Optional waiting reservations share normal
capacity/request/rate limits and protect predecessor retention; old keys cannot
requeue after history pruning or retire a new generation. All 409 Python tests
pass, including 25 new coordinator cases, plus compileall/Ruff/diff/link checks.
No HTTP/UI/scheduler hook, normal-startup schema initialization, restoration,
live migration, job/policy admission or deployment. All ADD gates remain off.
Next: frozen controls and visible waiting/attention, worker wake/expiry, fleet/
protection handling and composite recovery before live integration. See
[Managed Removal Handoffs](manual/managed-removal-handoffs.md).

**Caller-owned queue admission foundation (2026-10-17).** Added a savepoint-
protected `apply_enqueue()` hook, with ordinary admission using the same path.
Synthetic tests compose managed retirement and removal in one transaction:
failures roll back both policy/queue effects, and acceptance logs cannot be
emitted by the hook before outer commit. Idempotency, coalescing, permissions,
TTL/capacity checks and opposite ADD/REMOVE conflicts remain unchanged.
This is not a runtime managed coordinator or RUNNING-ADD cleanup handoff;
managed UI remains read-only and all ADD gates stay off. No schema/configuration/
protocol change, live policy/job, device operation or deployment. All 384 Python
tests pass, plus compileall/Ruff/diff and documentation-link checks. Browser/
agent code is unchanged and those suites were not rerun for this increment.
See [transaction composition](manual/operation-queue.md#caller-owned-admission-transactions).

**Versioning convention documented (2026-10-17).** The
[Versioning manual](manual/versioning.md) records the manual single-source
package/footer number, release increments and pre-1.0 compatibility, separate
agent/protocol identifiers, and release verification/rollback evidence. Git/
development-build identity is a future proposal, not implemented automation.
No version bump, runtime change or deployment was performed.

**Product version footer and read-only managed visibility (2026-10-17).** Every
server-rendered page displays v0.1.0 in a normal-flow footer; package build and
Jinja share `ftd_shun_manager.__version__` as their only source. Added a Managed
shuns tab for all authenticated users and optional private GET resource. Reads
never initialize/migrate/adopt policy or submit jobs. Missing registry is
explicitly uninitialized; partial/malformed state is unavailable, not fabricated
empty. Normal fleet monitoring remains available when optional managed state
is invalid. Cheap availability/initialization/revision metadata drives dynamic
updates alongside normal observation/protection revisions.

The view separates desired/stopped state, local presence, protection/device
blocking and original authorization; restoration is explicitly unavailable and
Last verified restoration is Not recorded. No forms/write/resume controls,
managed confirmation, controller, gate enablement or schema change. All 365
Python tests and 17 Chromium scenarios (18 reported tests) pass, plus compileall,
Ruff, JavaScript syntax and diff checks. The packaged Python 3.12 isolated smoke
confirms version/footer alignment and no managed migration. See
[Managed Shuns](manual/managed-shuns.md#read-only-managed-shuns-page).

API/Web are deployed to the approved lab with prior paired images and a fresh
checked SQLite-safe backup retained. Agent/Caddy/Authelia IDs are unchanged.
Optional managed GET reports uninitialized/read-only/controller unavailable;
no managed tables were created. Admission/execution remain false, eligible zero,
eight VERIFIED/one NOOP and policy three entries/revision 3 preserved. Preflight
already found zero active shuns, unlike the earlier 61-row observation; no cause
is inferred and no assistant deletion/restoration was submitted. Stable observed
state, jobs/requests/origins and policy match the backup after rollout; integrity
and foreign-key checks pass. The ordinary v2 cycle succeeded at 12:50:20Z with
two reads/zero mutations/8448 ms, next baseline 12:55:20Z/no error. Anonymous new
page/status remain 401 and HTTPS redirects to Authelia (302) with TLS verification.
No real configuration/inventory/.env or policy/job changed. Reload browser tabs;
authenticated live visuals and managed write/restore validation remain pending.

**Offline managed-policy registry foundation (2026-10-17).** Implemented
explicit maintained-mode canonicalization, durable desired targets, immutable
request/authorization ledger, optimistic revisions and atomic actor audit.
Retirement works for missing/disabled/protected targets; old-key replay cannot
reactivate it, and explicit re-enable creates a new intent UUID/generation.
Legacy one-time keys/history are not adopted. Existing observed shuns require a
separate adoption flow; duplicate enabled intent records actor NOOP without
changing its original authorization or fabricating creation provenance.

Initial bounds are 1000 total target keys including retired tombstones and
10000 retained request keys, with a 1000-slot retirement reserve. No eviction or
silent truncation; current history pruning does not erase policy/authorization.
Caller-owned transaction/savepoint supports future atomic removal composition;
queue cancellation/running-ADD handoff is not implemented. The consistent view
separates desired state, local observation and protection. Explicit initialization
creates three empty additive tables with restoration suspended; ordinary API/
Store startup does not initialize or use them. No routes, UI, settings, queue
discovery, device operations or live migration/deployment changed. All 357 Python
tests pass, including 27 new registry cases; compileall, Ruff, relative-file link
and diff checks pass. No Web/agent code changed, so browser/Rust suites were not
rerun. [Managed Shuns](manual/managed-shuns.md) documents the integration boundary
and remaining work. ADD remains off; current UI still has no managed workflow.

**Managed-shun restoration requirement (2026-10-17).** Recorded the operator's
change from one-time-only imports to explicit durable desired-present policy
for future service-managed additions. After a new complete successful snapshot
confirms absence, managed targets should restore through the shared bounded
queue; service removal retires the exact desired scope so it cannot reappear.
Protected IPs override maintenance. Failed/stale/partial reads never imply
absence; uncertain ADD must latch attention rather than be retried under a new
ID. Desired authorization is separate from the old 15-minute manual delegation;
legacy imports/history/SSH-observed entries are not silently adopted.

This is a design-only increment, **not implemented or enabled**. Updated the
normative amendment, working agreement, plan and relevant manuals with durable
policy/observed/provenance separation, removal/running-ADD handoff, missing-target
UI, protection-resumption warnings, retention/restore suspension and staged
acceptance. See [Managed Shuns](manual/managed-shuns.md). Current code/review
still implements one-time imports. No schema, code, settings, deployment,
queue/policy admission, device read or mutation changed. Documentation link/diff
checks are recorded in the development log; runtime suites were not rerun.

**Authenticated frozen import review (2026-10-17).** Operators/Administrators
can prepare an exact candidate set separately from read-only preview, inspect
all targets/exclusions/metadata and type the pair count before private queue
admission. CSRF and current trusted identity/role are required for both POSTs;
no browser actor/target/policy/digest is authoritative. Bounded process-local
reviews bind subject/cookie, expire within ten minutes and keep the original
UUID/canonical body on explicit retry. Unknown replies retain uncertainty;
no automatic replay/reclassification, renewed queued authority or re-add.
Status/Queue poll without replacing or GETting the frozen POST view. Intake
and execution/agent/profile gates remain independent and default-off; the lab
is not enabled and no new device test work is authorized.

Corrected the misleading execution-disabled wait reason: new ADD has no stored
placeholder; eligible queued legacy placeholders are hidden only in display.
Real budget deferral/errors and history are retained. No schema/agent/protocol
or Compose change. All 330 Python tests and 16 Chromium scenarios (17 reported
tests) pass, plus compileall, Ruff, JavaScript syntax and diff checks. Packaged
Python 3.12 isolated ASGI review/admission/replay smoke also passes with synthetic
state and no lab mounts/network/secrets. See [Browser Import Review](manual/import-review.md).

API/Web are deployed under standing lab authority, with a checked mode-0600
SQLite backup and prior paired images retained. Agent/Caddy/Authelia IDs are
unchanged. Admission/execution remain false, eligible devices zero; all 61 active
rows, stable timestamps/occurrences, eight VERIFIED/one NOOP jobs and three policy
entries/revision 3 are preserved against backup. No unfinished work or new test
admission; integrity/foreign-key checks pass. The normal v2 read-only cycle
succeeded at 2026-10-17T11:26:44Z, two reads/zero mutations/8049 ms, next baseline
11:31:44Z/no error. Anonymous new POST routes/pages/status return 401;
HTTPS preview redirects to Authelia (302) with TLS verification. No inventory,
.env, secret, policy, schema or new device-write change. Reload browser tabs;
authenticated live review/submission and the remaining broader live gates
are not established by these synthetic/anonymous checks.

**One-address service experiment completed (2026-10-16).** Under separate scoped
approval, TEST-NET 198.51.100.251 on device 1/fpr1010-lab completed queued v3
creation VERIFIED (17:05:24.909Z), already-present NOOP (17:07:06.477Z) and scoped
removal VERIFIED (17:08:25.948Z). The operator independently observed absence,
the exact source-only management row, then absence. Same-key replay before and
after cleanup returned the original parent without new jobs/re-add; origin
count stayed one through NOOP and its inactive history survives cleanup/restart.
Creation cycle: five commands/15490 ms; NOOP: three commands/11276 ms. Exact
removal cycle metrics were not captured before agent recreation; DB/agent result
and final/operator observations confirm cleanup without inventing those metrics.

All requests used the declared approved private maintenance actor, not direct
agent RPC or forged Web identity. .env stayed untouched; only device 1's profile
was temporary. Both API gates and agent ADD are restored off, eligible count
zero, original inventory/.env bytes match pre-test checksums, private override
disarmed and ordinary base configuration restored. The first normal v2 cycle
succeeded at 17:11:13Z (two reads, zero mutations, 8997 ms). Original 61 active
rows, all unrelated state/old jobs and three policy entries/revision 3 are
unchanged; total queue eight VERIFIED/one NOOP, unfinished zero. SQLite integrity
and private anonymous/TLS auth checks pass. Backup and previous image tags are
retained. Web/Caddy/Authelia and binaries are unchanged; no application code or
schema changed during validation. See [recorded evidence](manual/single-address-service-validation.md#recorded-service-result--2026-10-16).

This closes only the approved one-fixture CLI lifecycle and small-read v3 check.
Its authorization is consumed; general ADD, 7,307-address import, traffic/fleet
scope/large-load/live-failure/priority and production remain unapproved. Fresh
model/version/role were not queried; the account matches the earlier reported
Basic profile. Authenticated browser visuals/submission are not established by
private API testing. Follow-up: eligible QUEUED ADD still carries the historical
staging wait reason until claimed; fix that misleading presentation before
exposing executable import UI. Capture/export operating logs before recreation.

**One-address service-test preparation (2026-10-16).** Added a structured
[proposed runbook](manual/single-address-service-validation.md) covering fresh
Basic-account preflight and separate scoped approval, temporary gates/profile,
one queued creation, same-key retry, distinct already-present no-op, authenticated
device-scoped cleanup, no-readd check and restoration. No code, live configuration,
deployment, queue admission, refresh hint, independent agent request or device
write changed. Corrected stale readiness-manual statements about unimplemented
ADD/admission/worker; older direct-CLI/log observations remain historical.
Read-only preflight at 16:54:07Z found device 1/fpr1010-lab enabled, TEST-NET
198.51.100.251 locally absent/not protected, zero unfinished work, both API
gates off and SQLite quick_check ok. Device ready/no error; last normal success
16:52:34Z. Fresh SSH absence, address-unused/model/role confirmation and explicit
scoped enablement/mutation approval remain pending. No live ADD evidence yet.

**Independently gated queued ADD execution (2026-10-16).** Integrated ADD into
the existing leased scheduler behind `FTD_SHUN_IMPORT_EXECUTION_ENABLED=false`.
True requires socket agent mode, cycles and large reads, plus explicit enabled
inventory profiles per eligible device. The agent's own gate remains separate.
The API always supplies an exact device set: eligible devices select v3 only,
others keep ordinary v1/v2 reads/removals and hold ADD. Missing gate/profile does
not accelerate cycles or dispatch ADD. No executable BFF import or default
enablement, new schema, agent binary or wire format is introduced.

Eligible jobs share FIFO/cutoff, one fleet lease and cooldown, a combined
16-operation budget, priority checkpoints and final-read reserves. Recheck
policy/device/captured authorization on every claim. Expire unstarted actors
within long cycles before another valid coalesced request can create origin on
their behalf. Typed verified creation commits origin immediately; no-op does
not assign it, unknown replies/shutdown do not replay, and a failed final read
does not revoke a preceding verified result. UI metadata distinguishes held
versus eligible jobs and displays **Adding and verifying** with common progress.
Private intake wakes the worker only for new eligible work; replay/held-only
admission does not request extra cycles. Intake can be stopped independently.

All 320 Python tests and 15 Chromium scenarios (16 reported tests) pass,
covering real local socket worker conversations, mixed budgets/cutoff, priority,
expiry/coalesced actors, shutdown/recovery and unknown/no-replay behavior.
Compileall, Ruff and diff checks pass. API/Web were rebuilt/deployed with a fresh
checked SQLite-safe backup and prior paired images retained. Agent/Caddy/
Authelia are unchanged; no schema, real inventory/.env edit or test work.
Both API gates/client ADD selector are false and eligible device count is zero.
All 61 active rows, one protected match, six VERIFIED jobs, three policy entries/
revision 3, ordering and stable dates/occurrences are preserved; quick_check is
ok and foreign_key_check has no errors. The ordinary post-start v2 cycle finished
at 16:42:18Z with two reads, zero mutations and 8003 ms; no device error and
next baseline 16:47:18Z. Private anonymous pages/status remain 401; TLS-verified
HTTPS preview redirects to Authelia (302). Packaged Python 3.12 ASGI/schema
safe-default smoke also passed offline without lab mounts/network/secrets.
See [Import Execution](manual/import-execution.md) for gates, bounds,
failure/recovery, deployment and rollback. Live automated ADD, traffic/creation
scope and full-population reads remain unvalidated; real lab flags/inventory
remain unchanged and no new test mutation/import is authorized by deployment.

**Staged import admission/provenance (2026-10-16).** Added default-off private
`POST /api/v1/imports`, strict typed/canonical confirmation, explicit UUID
idempotency, enabled-device/policy/role/capacity checks and atomic opposite
ADD/REMOVE rejection. Concurrent same-action intentions share a job without
losing actor attribution. Existing 1000-job/2000-request/10-per-minute limits
and at-most-15-minute authorization remain; preview capacity does not expand
them. No executable BFF submission, ADD worker dispatch, v3 scheduler selection,
new refresh hint or live addition is introduced. Held ADD does not accelerate
background cycles; it is visible/cancellable and expires normally.

Additive schema adds immutable action/dispatch markers, manual-import batches,
per-occurrence origins and backfilled occurrence IDs without changing existing
dates. Legacy-safe triggers prevent ADD-as-REMOVE claims and origin inheritance
on external reappearance; nine-column old removal request inserts remain valid.
Verified-add completion hooks atomically attribute only a new occurrence;
no-op, uncertainty, later snapshots and retries cannot claim creation or replay
work. Queue retention does not erase active provenance. API/UI exposes a blue
badge, one representative batch plus exact count, escaped details and local
verified time; all coalesced origins remain stored. Full canonical lists are
not multiplied per displayed job/actor/row.

All 297 Python tests pass, including migration/restart/rollback guards, concurrent
admission, whole-batch conflicts/limits, policy edits, expiry/lease loss, ordinary
REMOVE-only scheduling, nested API serialization, 1000-target metadata reads,
retention and escaped attribution. Fifteen Chromium scenarios pass (16 reported
tests), including held/cancellable ADD and provenance clearing on reappearance.
Compileall, Ruff and diff checks pass. Agent/Rust/protocol files are unchanged;
live ADD, traffic/creation-scope and real large-load evidence remain pending.
See [Import Admission](manual/import-admission.md) for structured migration,
backup, rollback and remaining execution gates. API/Web were built/deployed to
the lab with both new capabilities off. A checked SQLite-safe private backup
and prior paired images are retained; agent/Caddy/Authelia IDs are unchanged.
Migration preserves all six legacy jobs and stable first-seen/appearance dates;
61 active records, one protected match, three policy entries/revision 3 and
correct ordering remain. All occurrences are backfilled, batch/origin tables
are empty, quick_check is ok and foreign_key_check has no errors. A normal v2
cycle completed at 12:55:30Z with two reads, zero mutations and 8254 ms; next
baseline is five minutes later, no device error. Anonymous Web/status returns
401; HTTPS preview redirects to Authelia (302) with TLS verification. No real
inventory/.env edit, new job/policy, direct agent read or refresh hint was made.
Inventory contents were not re-read during deployment checks; false admission,
execution and ordinary-client ADD selectors were verified independently.

**Gated agent/transport ADD (2026-10-16).** Implemented typed cycle v3 ADD
behind `FTD_SHUN_AGENT_ADDITIONS_ENABLED=false`, both existing cycle/large-read
gates and explicit per-device `addition_profile`. Missing gate/profile rejects
before secret access/SSH. Only the reviewed laboratory profile is recognized;
there is no client-supplied CLI/context/interface, standalone ADD RPC or silent
v1/v2 upgrade. Fresh preflight yields no-op for existing targets, otherwise
exact acknowledgement plus fresh source-only post-read is required. ADD/REMOVE
share 16 attempts, 64 commands, time/final-snapshot reserves and no-replay rules;
entry capacity is checked before an absent-target write. v3 uses complete
manifest/chunk/end snapshots with version binding. Agent logs add sanitized
per-ADD results and combined counts. No schema, queue admission, provenance,
API write route or UI change: ordinary scheduler clients remain v1/v2, even if
the new agent environment flag is true. No live ADD was submitted/enabled.
Deployment/validation evidence is recorded below and in the development log.
All 275 Python and 38 Rust tests pass, including shared v3 vectors, real local
SeqPacket conversations, lost/malformed responses, full 20,000-entry v3 streams,
gate-before-SSH and fake-console budget/verification cases. Release build,
Clippy, fmt, compileall, Ruff and diff checks pass. Paired API/agent images were
built and deployed under standing lab authorization, with ADD false/absent and
no real inventory profile. The API's explicit addition selector is false;
61 active records/correct sorting, three policy entries/revision 3 and six
VERIFIED results remain; quick_check is ok. A private SQLite-safe backup and
preceding paired images are retained. Web/Caddy/Authelia IDs are unchanged.
No new queue admission, policy edit, refresh hint, direct agent read or test
device write was submitted; no real `.env`/inventory edit or schema migration.
The first post-upgrade v2 cycle succeeded at 2026-10-16T12:14:44Z with two full
reads, zero mutations and 8156 ms; next baseline is five minutes later. Anonymous
pages/status remain 401 and HTTPS Import preview redirects to Authelia (302)
with TLS verification. This confirms old-mode compatibility only, not live ADD.

**Recorded direct-CLI duplicate behavior (2026-10-16).** Operator transcript
shows initially absent `198.51.100.251`, creation, one repeated add with identical
`single_vf`/successful acknowledgement, one identical source-only `management`
row after each, and scoped cleanup returning to absence. Stored a normalized
TEST-NET fixture and a test-only Rust regression: acknowledgement grammar
cannot distinguish creation, so an already-present target must remain no-op
without a write/provenance claim. Model/version/role use the previously reported
profile, not a fresh read. Hidden counter/age behavior, actual traffic blocking,
large-load reads and service-executed ADD remain unverified. No runtime path,
protocol, schema, policy/queue or deployment changed.
All 242 Python and 34 Rust tests pass; locked release build, Clippy, fmt,
compileall, Ruff and diff checks pass. No rollout is needed for the fixture
and test-only regression.

**Preceding offline ADD contract preparation (2026-10-16).** Added an explicitly review-
draft [addition contract](manual/addition-contract.md) and a Rust `cfg(test)`-
only evidence model. It requires exact target/context-bound acknowledgement
plus fresh source-only post-read; pre-existing shuns are no-op without writes
or import ownership. Missing/unknown/oversized/control-bearing evidence,
unexpected scope/target and more-specific fields cannot establish creation.
The draft proposes cycle v3/typed ADD, combined mutation budgets and explicit
agent-owned creation profiles; it does not implement or enable that protocol.
At that checkpoint Python/Rust boundary regressions kept ADD/v3 rejected; the
new gated implementation above supersedes that restriction. All 242 Python and 33
Rust tests pass; release build, Clippy, fmt, compileall, Ruff and diff checks
pass. No runtime path, schema, queue admission or settings changed, and no
rollout is needed. The operator approved running one direct-CLI duplicate test
and was given preflight/add/read/re-add/read/scoped-cleanup/read steps for the
previous TEST-NET fixture; the subsequent result is recorded above. No assistant-issued
device mutation or refresh hint was submitted. Remaining creation-scope/traffic,
large-population reads and subsequent runtime/admission/provenance work remain.

**Active shun ordering (2026-10-16).** Active list/detail reads prioritize exact
Protected IP membership (enabled or disabled), then newest current-appearance
observation, with numeric IP/hostname/interface ties. The API adds
`active_since_at` from existing `last_changed_at`; Web shows **Observed since**
in browser local time with timezone. Reappearance moves up without changing
lifetime first detection; ordinary polling does not reorder rows. Search/history
ordering and automatic-removal eligibility are unchanged. No schema, agent,
protocol or environment change. All 237 Python tests pass, covering policy edits, tie
ordering, both observation paths, reappearance, complete 20,000-row ordering
and API/BFF rendering. Fourteen Chromium scenarios pass (15 reported browser
tests), including local-time rendering of current appearance rather than
lifetime first detection. Compileall, Ruff and diff checks pass.
Live read-only inspection found 61 active records and successful cycle v2 reads
with no error (8072 ms, two commands, zero removals). This is small-population
evidence only, not multi-chunk FTD capacity or an ADD release gate.
Following the operator's standing authorization for validated lab deployments,
API/Web were rebuilt/recreated; agent/Caddy/Authelia IDs are unchanged. The
deployed API returns all 61 active records, one protected match, the new field
and correct protected-first/current-appearance order. Three policy entries,
revision 3 and six VERIFIED results remain; SQLite quick_check is ok. A private
SQLite-safe backup and preceding API/Web image tags are retained. Anonymous
pages/status return 401 and HTTPS redirects to Authelia with TLS verification.
Reload browser tabs for the updated templates; authenticated visual inspection
remains an operator task. No new queue admission, policy edit or refresh hint
was submitted.
The first normal post-restart v2 cycle succeeded at 2026-10-16T10:26:58Z:
two full reads, zero removals, 8191 ms and no error; the next baseline was
scheduled five minutes later.

**Lab deployment authorization (2026-10-16).** The operator allows deployment
of validated, in-scope changes to the current non-production lab without a
separate release confirmation. Recorded in AGENTS.md and the deployment manual;
announce impact and retain validation/rollback records. Production rollout,
new test device writes/imports, destructive data operations and bypassing
feature-specific security/lab gates are not covered.

**Bounded large-snapshot extension (2026-10-16).** Implemented default-off
`FTD_SHUN_LARGE_SNAPSHOTS_ENABLED` in API/agent, read opcode 07 and cycle v2
snapshots. Validated manifest, ordered 32 KiB chunks and mandatory SHA-256 end
precede strict typed decoding and reconciliation. Bounds are 20,000 entries,
2 MiB binary data and 4 MiB full-snapshot CLI output; login/target/write reads,
legacy/v1 limits, prompt/step/session/cooldown budgets and no-replay behavior
remain. A new-mode request to an old/disabled agent fails without fallback;
explicit legacy API selection remains supported. No ADD/import or schema
change. All 230 Python and 26 Rust tests pass, including real local socket
streams and incomplete-snapshot state retention; release/static checks passed.
After explicit approval, API/agent were upgraded and the new flag enabled in
the ignored lab `.env`. A live v2 cycle completed two full reads in one session
in 8282 ms with zero removal steps and no error. Six existing VERIFIED results,
three policy entries/revision 3 and SQLite integrity were preserved. A private
SQLite-safe backup and prior paired images are retained. Web/Caddy/Authelia were
not recreated; anonymous rejection and TLS redirect remain intact. This is
small-read compatibility evidence only. Large FTD load/paging, removal/priority
v2 live checks and production readiness remain pending.

**Addition readiness and large-snapshot blocker (2026-10-16).** A 7,307-entry
`management` snapshot needs 109608 legacy binary bytes/109612 cycle bytes,
exceeding the 64 KiB packet cap; matching CLI output also exceeds its separate
64 KiB cap. Local preview capacity does not establish writable/observable fleet
capacity. Legacy fail-closed limits are unchanged; the gated extension above
is a separate read path, not live large-population acceptance. A staged lab manual
prepares one explicitly approved Basic-account fixture before ADD design.
The operator subsequently confirmed an initially absent `198.51.100.251` was
successfully added under the reported Basic login and observed on `management`;
scoped removal then returned the target to an observed absent state. This
completes the one-address direct CLI lifecycle. Subsequent visible duplicate
behavior is recorded above; hidden-state semantics, data-plane blocking,
fleet creation scope and automated ADD remain unverified.
Large-snapshot scaling is a prerequisite to large additions, not a
new opcode. All 189 Python tests passed, including synthetic legacy/cycle
packet boundaries; compileall, Ruff and diff checks passed.
Corrected the old lab policy procedure to use Protected IPs, not the obsolete
environment list. No runtime deployment or assistant-executed device mutation
is part of this readiness increment; the single direct CLI fixture was created
by the operator and is not an application import.

**Colour-coded preview outcomes (2026-10-16).** Row and full-list count badges
now distinguish Ready (green), Invalid/Unsupported (red), Ambiguous/Protected
(amber), Already shunned (blue) and Duplicate (grey). Refused rows also have
red/amber background and leading-border cues; text labels/reasons remain
visible in both themes. This is presentation only, not addition success or a
change to parsing, eligibility, counts, pagination, API or worker behavior.
All 186 Python tests and fourteen Chromium scenarios passed (15 reported browser
tests), including all seven colours in light/dark themes and retained no-write
behavior. Deployed only Web after explicit approval; API, agent, Caddy and
Authelia container IDs are unchanged. New status styles return 200, anonymous
preview GET/POST/status remain 401 and HTTPS redirects to Authelia with TLS
verification. Reload browser tabs; authenticated live visual inspection remains
an operator task. No new operation, policy edit or refresh hint was submitted.

**Large-list preview fix (2026-10-15).** Removed the textarea character limit
that silently truncated pastes and conflicted with server UTF-8 validation.
Preview now accepts 1 MiB, 20,000 lines, 10,000 rows, 64 selected devices and
100,000 expanded pairs; the encoded body cap is 3 MiB + 16 KiB. A live byte
counter uses native form CRLF line endings and preserves over-limit input for
correction. Bounded decoded-text errors render the form rather than a JSON-only
page. Full-list parsing/classification precedes 100-row result pagination;
page changes re-parse current input without storing source. The supplied
149,376-byte list parses fully as 7,307 unique candidates (not executed).
179 Python tests and fourteen Chromium scenarios passed (15 reported browser
tests). API/Web were deployed after explicit approval. The updated Web parser
accepts all 7,307 supplied addresses; a deployed typed synthetic preview also
returns all 7,307 with can_execute=false and zero audit change. Six VERIFIED
outcomes, three policy entries and revision 3 remain intact; quick_check is ok.
Anonymous preview GET/POST remain 401 and HTTPS redirects normally to Authelia.
No ADD/queue admission or schema change. Reload tabs and paste the original
full source again: content truncated by the old field cannot be recovered by
the update. Authenticated live UI inspection remains an operator task.

**Protected IP state visibility (2026-10-15).** Enabled entries use green badges
and disabled entries use red badges, both with explicit text. Disabled addresses
still locally observed in shun get red warnings in Protected IPs, active rows,
search and detail. A separate read-only disabled-IP status list preserves this
distinction without making disabled addresses eligible for automatic removal.
No schema, agent, queue, policy or authentication behavior changed. All 177
Python tests and thirteen Chromium scenarios passed (14 reported browser tests),
covering the state combinations and live transitions. API/Web were deployed
after explicit approval; three existing policy entries (two enabled, one
disabled), revision 3 and six VERIFIED results were retained. Disabled display
metadata matches SQLite, quick_check is ok, anonymous pages/status remain 401
and HTTPS redirects to Authelia with TLS verification. Reload browser tabs;
authenticated live colour/warning inspection remains an operator task.

**Non-executable blocklist import preview (2026-10-15).** Authenticated users
can paste bounded text, explicitly select enabled devices and inspect exact
IPv4 candidates, duplicate source references, protected/already-shunned rows,
invalid/unsupported/ambiguous lines and expanded candidate pair counts. Raw
text stays in Web/browser memory; API receives typed canonical IPs/device IDs
for one SQLite classification snapshot. There is no queue admission, batch
storage, ADD opcode, creation-interface claim or extra refresh hint. Additions
and executable imports remain unavailable. 169 Python tests and twelve Chromium
scenarios passed (13 reported browser tests). Following explicit approval,
API/Web were rebuilt/recreated. A deployed typed preview read returned
preview_only=true/can_execute=false with no audit change; all six pre-existing
VERIFIED outcomes, both protected addresses and policy revision 3 remain intact.
SQLite quick_check is ok and a cycle succeeded without error. Anonymous GET/POST
preview routes return 401; HTTPS redirects to Authelia with TLS verification.
Reload tabs; authenticated live UI retest remains pending. See the
[preview manual](manual/import-preview.md).

**Shared Protected IP management (2026-10-15).** Every authenticated user may
add/edit/enable/disable/delete protected addresses, including Viewer/Operator
and users without a mapped application group. Only service admission through
Authelia is required, not an Administrator group. CSRF, typed deletion,
optimistic revisions, actual actor/role audit and queued policy execution remain.
Blank identities are rejected. Manual shun-removal roles and cross-user queue
cancellation are intentionally unchanged. 131 Python tests and eleven Chromium
scenarios passed (12 reported browser tests). Following explicit approval,
API/Web were rebuilt/recreated; SQLite quick_check is ok, both protected
addresses/policy revision 1 and all four prior VERIFIED results remain, and a
cycle succeeded without error. Anonymous pages/status return 401 and HTTPS
redirects to Authelia with TLS verification. No schema, agent, group-file or
environment change was made. Reload tabs; authenticated live retest is pending.

**Expanded paginated history and stable refresh layout (2026-10-15).**
History now displays 100 events per page with totals, Previous/Next, Page/Go and
Latest events controls. Event-ID anchors keep new arrivals from displacing older
pages; retention expiry is explicit. Routine refresh text stays inside Status,
the toolbar keeps a stable height, and critical alerts remain visible in an
out-of-flow tray. 123 Python tests and eleven Chromium scenarios passed (12
reported browser tests). No schema, configuration or agent change is needed.
Following explicit approval, API/Web were rebuilt/recreated while the agent,
Caddy and Authelia stayed unchanged. The deployed endpoint returns 51 retained
events on page 1 of 1, size 100; invalid pages return 422 and expired anchors 410.
SQLite quick_check is ok, both protected addresses and two original import
events remain, all four prior VERIFIED outcomes are retained, and a cycle
succeeded without error. Anonymous routes return 401; HTTPS History redirects
to Authelia with TLS verification. Reload existing tabs for the new assets;
authenticated live UI retest remains pending.

**Compact work surface and SQLite-managed Protected IPs (2026-10-15).**
Status and Queue disclosures replace the always-expanded operational panels;
critical stale/error/unknown warnings remain visible. Protected IPs and History
have separate pages. All authenticated users can add/edit/enable/disable/delete exact
addresses with names/comments, observed shun counts and last verified automatic
removal. Policy changes use optimistic revisions and append-only actor audit.
SQLite owns policy; a durable once-only legacy import replaces environment
management and prevents deleted/disabled entries returning on restart. Changes
cancel unstarted policy work atomically, preserve independent manual intentions,
and are rechecked before every claim. RUNNING commands are not interrupted.
See the [policy manual](manual/protected-ips.md) for migration and rollback.
115 Python tests and ten real Chromium scenarios passed (11 reported browser
tests including the parent). Following explicit approval, API/Web were upgraded
after an offline SQLite-safe backup and old-image tagging. Both prior protected
addresses match the imported SQLite entries, two import events and the durable
marker exist, quick_check is ok, all four previously VERIFIED results remain,
and a post-upgrade cycle succeeded. The obsolete setting was removed from the
ignored `.env`; agent/Authelia/Caddy were not recreated. Anonymous page/status
routes return 401 and HTTPS redirects to Authelia with TLS verification. No new
device operation was submitted; authenticated live UI retest remains pending.

**Agent-enabled polling, reconciliation, and trusted-IP policy lab implementation.** The repository provides the secured management-plane skeleton, local state, UI workflows, deployment layout, manuals, and an isolated privileged agent. V1 deliberately uses one shared FTD service identity inside that isolated agent; reader/writer separation and one-time key bootstrap are deferred hardening options. The service remains unsuitable for production until it completes the expanded FTD lab validation.

The [Development Plan](development-plan.md) records the approved next direction:
implemented revision-based freshness and a transitional durable multi-user
removal queue. A leased executor shares refresh and removal scheduling, with a
persisted fleet-wide minimum interval and one removal per device per cycle
in default mode.
Default agent mode still opens separate sessions per RPC. An experimental,
default-off single-session removal protocol now implements bounded batching
and priority refresh checkpoints. It requires live lab validation; no
addition/import operation is implemented.

On 2026-10-15, the operator approved deployment and experimental enablement in
the existing non-production lab. Agent/API/Web were rebuilt and recreated
together, the four queue tables were added, and two live read-only cycles
succeeded. Each used two full snapshots in one SSH session (about eight
seconds); no removal was queued or performed. The local ignored `.env` enables
the feature, while the tracked default remains false. The operator subsequently
reported successful queued UI removals, and private API inspection confirmed
two VERIFIED results with no active work or device error. Independent direct
FTD observation, same-session multi-item evidence, and mid-batch priority
validation remain pending. The operator explicitly waived
a backup for this development migration; no data volume was reset.

The subsequent queue-display refinement is deployed to API/Web with explicit
operator approval: active work only, separate visible failed/unverified
outcomes, and collapsed recent completed results. Independent 100/20/20 limits
and total counts prevent a growing history from flooding the working queue.
Both verified lab results remain stored; no record was deleted or requeued.

Request progress bars are implemented and deployed to API/Web with explicit
approval. They use each request's actual linked jobs across devices/cycles,
separate processed from verified outcomes, and show indeterminate running
commands. The status response includes at most 20 active request summaries
with their total count. No creation/import capability or device work was added.

## Delivered

| Area | Status | Notes |
| --- | --- | --- |
| Architecture and security design | Complete | Defines the trust boundaries, device model, state model, and fixed agent protocol. |
| Web/BFF | Prior authenticated removal live validated; revised UI deployed to lab, interactive retest pending | Server-rendered search, Protected-IP markers, history/events, and timezone labels are preserved. Refresh now uses process/cycle/data revisions, a single sequential browser request loop, coalesced active-sweep hints, per-device freshness, error backoff, and dynamic state updates preserving search, confirmation input/focus, scroll, and expanded history. Local browser regression scenarios cover slow responses, multiple tabs, repeated errors, network recovery, API restart, and failed POST/retry. Deployed assets include queue/priority controls; anonymous page/status requests return 401 and HTTPS redirects to Authelia. |
| Internal API | Complete for first increment | Unix-socket-only FastAPI service with state, history, bounded local IP-history search, an immediate scheduler-state refresh-hint response, and semantic removal endpoints. Its agent-client timeout exceeds the configured agent operation timeout. |
| Local state and audit trail | Snapshot reconciliation, trusted-policy audit, and configurable retention implemented | SQLite WAL atomically reconciles complete successful device snapshots and retains append-only detection, reappearance, disappearance, manual-removal, and trusted-IP policy events within a configurable 366-day default retention window. |
| Durable operation queue | Deployed/migrated in lab; operator reports successful UI removals | Removal admission returns 202 with a durable parent ID. Transactional coalescing/idempotency preserve multiple actors; ownership-checked cancellation, short authorization expiry, queue bounds, leases, persisted cooldown, uncertain-outcome recovery, queue progress, and matching JSON audit logs are implemented. Four additive tables exist and SQLite quick_check returned ok; inspection confirmed two VERIFIED results and no active work. Active, attention, and completed lists are now independently bounded; completed results collapse by default without deleting history. |
| Experimental session cycles | Enabled in approved lab; two read-only cycles passed, batch writes/priority pending | `FTD_SHUN_AGENT_CYCLES_ENABLED=false` remains the tracked default. Versioned BEGIN/SNAPSHOT/REMOVE/END frames reuse one SSH session per device cycle; hard limits are 16 removal steps, 64 CLI commands, a 120-second work window, and one priority read. Pre-write deferral is explicit; failed responses never fall back or replay. Startup and one manual hint completed with two commands/zero removals each; the next immediate hint was rate-limited. |
| Device inventory | Complete for first increment | Static JSON validates numeric IDs, hostnames, management addresses, pinned host keys, and interface allowlists. |
| Agent boundary | Typed snapshot and removal live-lab validated | Rust agent verifies pinned server host keys, authenticates the FTD `Basic` account with a protected password secret, uses a prompt-driven PTY shell, performs only source-defined `LIST_SHUNS` and `REMOVE_SHUN`, parses strictly, verifies writes, and emits sanitized structured diagnostics for rejected operations to a bounded Docker log channel. |
| Synchronizer and freshness | Revision/coalescing, queue, and experimental cycle tests passed; prior agent/API/SQLite lab validation retained | Cycle/data revisions report partial and failed sweeps. One leased executor dispatches reads, queued manual removals, and trusted-policy removals. Pending work schedules the next eligible cycle; persisted cooldown prevents restart bypass. Opt-in session cycles coalesce interactive hints at verified checkpoints and publish full snapshots before cycle completion. |
| Authentication edge | Header-order repair implemented; end-to-end interactive retest pending | Caddy and Authelia ForwardAuth use protected read-only configuration mounts. A literal-order Caddy `route` removes browser-supplied identity headers before ForwardAuth copies authenticated values to Web/BFF. Authelia runs as the owner of the protected local user file, while a one-shot networkless initializer with only `CHOWN` prepares its SQLite volume. Non-secret templates are explicitly enabled; the in-image healthcheck metadata writer is disabled to preserve the main process's read-only root filesystem and no-Linux-capability boundary. The local file backend disables self-service password mutations. LDAP(S) remains a future migration. |
| Workstation browser lab | Authenticated UI and manual removal live validated | A separate Compose overlay provides Caddy Internal CA for local `.test` names and preserves Authelia ForwardAuth without requiring internal DNS. The authenticated browser path reached the API and completed an agent-verified removal; the new search and freshness copy require a browser retest after deployment. |
| Container layout | Complete for first increment | Only Caddy TCP/443 is published; Web and API use private Unix sockets. The one-shot socket-volume initializer is capability-minimal and prepares ownership/mode for socket and SQLite state volumes before handing them to their service identities. |
| Manuals | Complete for first increment | Development, deployment, and operations manuals are present. |
| Protected IP administration | Shared authenticated access implemented, tested and deployed to approved lab | SQLite policy, all-authenticated-user CSRF-protected editor, bounded fields/count, revision conflicts, one-time legacy import, actual actor/role audit and atomic unstarted-policy cancellation. No new agent operation or ongoing environment policy control. Authenticated live retest pending. |
| Blocklist import preview | Implemented, tested and deployed to approved lab | Bounded paste parser, explicit enabled-device selection, protected/current/duplicate/refused outcomes, source references and local pair counts. Preview only: no persisted batch, agent capability or queued addition. Authenticated live retest pending. |

## Explicit limitations

- The operator reports successful queued UI removals and private API counts confirm two VERIFIED outcomes. Direct FTD post-operation observation, same-session multi-item evidence, cancellation/concurrency, and priority reads during mutation still need live validation. Default throughput remains one removal per device per cycle; the local opt-in mode uses bounded batches and still requires the remaining [cycle laboratory checks](manual/agent-cycle-protocol.md#migration-and-laboratory-validation). Restore/downgrade must suspend old queued work using the [queue manual](manual/operation-queue.md#backup-restore-and-rollback); never run an older immediate-write API beside the executor.
- Queued authorization is checked from captured roles and expires within 15 minutes; live directory revocation is not queried during execution. Lost/rejected responses remain UNVERIFIED and are not automatically replayed. A later absence is RECONCILED_ABSENT, not verified actor-attributed removal.

- A non-empty typed snapshot has been collected through the isolated agent and reconciled into SQLite against the live FPR1010. The five-minute recurring baseline still needs elapsed-time validation. The browser freshness state is only as current as the most recent successful sweep.
- A non-production FPR1010 / FTD 7.6.6 lab has validated the observed `show shun` line shape, empty-output case, agent host-key/password/PTY connection, interface-qualified removal, and post-write verification. The successful request used the typed client from the API container; Web/BFF, HTTP API authorization, Caddy, SQLite audit-event creation, and direct post-operation CLI observation still require validation. Production writes are not approved.
- Egress restriction to configured FTD TCP/22 targets and the matching FTD SSH source ACL are mandatory deployment controls, but are environment-specific host/network configuration rather than Compose-enforced policy.
- The original Fedora/`cscotun0` test host could not route its `ftd-management` bridge (`172.18.0.0/16`) to FTD TCP/22. Every deployment host must independently provide and review narrow agent-to-FTD TCP/22 egress and a matching FTD SSH source restriction.
- `GET_SHUN` and the threat-detection counter operations remain intentionally rejected until their distinct typed result formats are designed and tested.
- FTD supplies broad `Basic` and `Config` CLI roles rather than a per-command authorization model. The FPR1010 / FTD 7.6.6 lab fixture confirms that `Basic` permits the product's `show shun` and interface-qualified removal; no `Config` account is needed for that supported profile.
- The agent's bounded Docker log is the required local operational channel. Host collection/forwarding to a chosen external JSON log platform, metrics, alerting integration, and production backup automation remain environment-specific and are not implemented by this stack.
- The full local Caddy/Authelia/Web/API path has exercised an agent-verified removal against the live FTD lab. It does not replace a direct post-operation FTD observation, recurring-baseline validation, production TLS, or LDAP(S) validation.
- The trusted-IP automatic-removal policy is disabled by default and must be tested with a dedicated non-production address before it is enabled for any office or other trusted egress address. The current local lab SQLite policy contains the two exact addresses migrated from the former environment configuration; an earlier startup snapshot recorded one agent-verified policy removal. Direct FTD confirmation and a live fail-closed policy test remain required. The policy applies to every enabled device by design.

## Recent validation

Latest preview increment: 169 Python tests passed; twelve Chromium scenarios
passed (13 reported tests). Checks cover comments/lists/free-text ambiguity,
malformed/unsupported forms without substring extraction, duplicate references,
max-length hostile tokens, UTF-8/row/line/body/target-pair bounds, chunked requests,
CSRF/escaping, typed-only API forwarding, enabled devices and no queue/audit side
effects. Browser preview covers all outcomes and retains text/result/focus through
metadata updates without extra parses, hints or execution. Compileall, Ruff,
Node syntax and diff checks passed. Rust/protocol are unchanged.

Previous shared-policy increment: 131 Python tests passed; eleven Chromium
scenarios passed (12 reported tests). BFF/API tests cover Viewer, Operator,
Administrator and unmapped authenticated users; blank/anonymous identities,
forged form identity, missing/invalid CSRF, stale edits and unconfirmed deletion
remain rejected. Audit preserves actual roles. Browser CRUD now uses Operator,
not Administrator. Existing manual-removal/cancellation authorization checks
still pass. Compileall, Ruff, Node syntax and diff checks passed; Rust unchanged.

Previous history/layout increment: 123 Python tests passed; eleven Chromium
scenarios passed (12 reported tests). New checks cover page bounds, tie ordering,
anchored insertion/retention behavior, consistent count/row snapshots, auth and
the unchanged legacy history API. Real browser assertions check 100/100/51 rows,
newest events, stable older-page URLs, no disclosure, and unchanged content
coordinates across refreshing/error/ready/network-failure states at desktop and
mobile widths. Compileall, Ruff, Node syntax and diff checks passed; Rust is
unchanged and was not rebuilt/retested for this increment.

Previous policy/UI increment: 115 Python tests passed; ten real Chromium scenarios
passed (11 reported tests). Coverage includes once-only/empty/invalid migration,
restart after deletion, concurrent administrators, admin/CSRF enforcement,
audit/log correlation, policy-only search, transactional policy cancellation,
and disabling the next item while a fake session command is running. Browser
checks cover native keyboard/mobile menus, visible closed-menu warnings,
progress spacing, per-IP drafts retaining original revisions, CRUD/escaping,
and separate History updates. Compileall, Ruff, Node syntax and diff checks
passed. Rust and the fixed agent protocol are unchanged.

Previous display increment: 104 Python tests passed; real Chromium passed seven
scenarios (eight reported tests including the parent). Rust is unchanged from
the prior 20-test pass. Queue tests cover bounded groups and consistent status
during concurrent completion; browser tests cover collapsed results, visible
errors, counts/limits, transitions, preserved disclosure state, and request
progress. Tests distinguish actual job totals from cycle caps, uncertain
outcomes from success, and stable indicators from metadata-only phase changes.
Compileall, Ruff, Node syntax, Rust format/Clippy, release build, and diff checks
passed. Session tests use fake consoles and synthetic Unix transport, not live
FTD. Subsequent approved deployment validated two live read-only cycles, private
API/Web health and queue migration, HTTPS authentication redirection, and refresh
cooldown. Full live batch-write/priority validation remains pending.

The foundation increment was checked with:

- `python3 -m compileall -q src tests`
- `python3 -m pytest -q` — 22 tests passed
- `python3 -m ruff check .`
- `cargo build --release --locked --manifest-path agent/Cargo.toml`
- `cargo test --locked --manifest-path agent/Cargo.toml` — 10 tests passed
- `docker build -f agent/Dockerfile -t ftd-shun-agent:local-verify .` — successful; image user is `10002:10001`
- `docker compose --env-file .env -f deploy/compose.yml up -d --build socket-init agent api` — successful with local ignored configuration; the API opened its SQLite/WAL database and Unix socket, and the agent socket is `10002:10001`, mode `0660`
- `git diff --check`
- `docker compose --env-file .env -f deploy/compose.yml config` with local ignored configuration
- `cargo fmt --manifest-path agent/Cargo.toml`; `cargo clippy --locked --manifest-path agent/Cargo.toml -- -D warnings`; `cargo test --locked --manifest-path agent/Cargo.toml` — 10 passed
- `python3 -m compileall -q src tests`; `python3 -m pytest -q` — 29 passed; `python3 -m ruff check .`; `git diff --check`
- `docker compose --env-file .env -f deploy/compose.yml config --quiet` and the merged local-browser overlay configuration — successful
- Rebuilt/recreated local API and Web/BFF with an empty trusted-IP policy; private API status reported `trusted_auto_remove_ip_count: 0` and the normal startup snapshot completed without error.
- The policy-status additions passed `python3 -m compileall -q src tests`, `python3 -m pytest -q` (31 passed), `python3 -m ruff check .`, and `git diff --check`.
- Rebuilt/recreated local API and Web/BFF after the explicit operator approval. The private API reported a successful refresh, 366-day retention with no error, and a trusted-policy request followed by one verified removal; active local state was empty afterward.

## Next work, in order

Current working-version sequence after the 2026-10-30 lab-first clarification:

1. **Delivered:** explicit separate fresh-v2 setup and configured executable managed
   runtime; old test state archived unchanged, inventory/credentials preserved and
   only useful Protected-IP settings transferred. No legacy converter is required.
2. **Lab validated:** one-address managed creation/restoration/retirement/cleanup
   and automatic post-consent first scan, with real typed verified outcomes and
   retained receipts. Complete current authenticated browser/bounded batch,
   adoption/cancellation, refresh-priority and protection-retirement acceptance.
   Use new labelled requests; no repeated per-fixture approval is needed here.
3. **In progress:** automatic recovery. Local pre-BEGIN failures and exact proved
   pre-command SSH opening failures now retry with evidence-preserving release/
   backoff. Settled read-only initial/priority/final failures now have their own
   exact no-mutation completion and live-epoch release. Missing terminal proof,
   hard crashes and lost mutation replies still need executable reconciliation.
   Current-live-epoch lost read receipts additionally use exact lease-bound agent
   completion lookup; missing/restarted/active evidence and old holds stay held.
4. Finish that uncertainty recovery and confirmed Emergency Purge, verify restart/
   timeout behavior, then validate concurrency and measured larger loads as the
   relevant test targets become available. Do not infer multiple-device/throughput
   acceptance from one desk device or erase uncertainty to make a test pass.
   Graceful agent SIGTERM/SIGINT handling is implemented with joined drain and
   180-second agent grace; current lab acceptance is recorded above. Continue
   draining API and inspecting retained evidence before agent replacement.
5. Refine usability/status and the approved unmanaged correlation flow, finish
   installation/backup/rollback manuals and the tested capability/limitation list,
   then prepare the first explicitly requested real GitHub tagged release.
   Separate bounded Unmanaged browsing/current maintenance badges and policy-aware
   row/detail removal reviews are delivered; rolling 24-hour correlation remains.

The existing components/tests are substantial, but the full executable working
version is not yet delivered. Email and occurrence-scoped RDAP remain deferred.
The latest [Lab-First Development](manual/development.md#lab-first-development-policy)
and [Working-Version Plan](working-version-plan.md) supersede the historical
per-experiment approval/migration backlog below.

### Historical legacy acceptance backlog

The separately approved one-fixture service lifecycle is complete. Frozen BFF
confirmation and the eligible-ADD reason fix are implemented with gates off.
The new restoration requirement now takes precedence for development. The
isolated registry/authorization/revision/retention foundation, preparatory
visibility/reviews, offline atomic retirement/removal handoff, composite
recovery controls and default-off shared-worker integration are implemented.
Policy-only retirement/wait cancellation, frozen fleet scope/comparison and
offline ready/ordered atomic fleet admission are now implemented. Bounded fleet
status and owner/Admin waiting revocation are available. The offline standing
system queue source, claim/generation/protection/revocation/uncertainty hooks are
now tested and bounded default-off complete-snapshot discovery/shared dispatch
is connected. Single-target standing consent has default-off admission. Next:
bulk managed grants and reviewed resume/resolution
with uncertainty/rearm and anti-churn controls. Do not enable it by deriving
policy from historical imports or by renewing old user jobs. Resolve controller
anti-churn defaults and any expansion beyond initial registry bounds before live
migration. Follow the
[managed-shun implementation sequence](manual/managed-shuns.md#implementation-sequence-and-acceptance).
Authenticated browser review can be checked read-only; separately agree any
further narrow submit/restore/cleanup experiment. Additional
live mutations require fresh scoped authority; traffic/fleet/load/failure/priority
checks remain before general imports. The staged admission flag is not the
execution gate. Real 7,307-entry imports remain blocked by
1000 pending-job capacity and bounded authorization as well as live read evidence.

Before enabling any large import, resolve and lab validate the independent
64 KiB CLI-output/snapshot-packet capacity blocker. Follow the staged
[addition readiness procedure](manual/addition-lab-validation.md) to collect
Basic creation/scope evidence without applying the pasted list. This does not
replace the removal/session checks below or authorize an automatic FTD write.

0. Retest compact menus, separate History and shared authenticated Protected IP CRUD
   in an authenticated lab browser. Use only a dedicated non-production address
   for policy execution checks; configuration changes apply fleet-wide.
   Exercise Import preview with a local paste only; Ready is not a write or
   validated creation scope. The ADD protocol and live addition gate remain next
   only after the documented removal/session laboratory checks.
1. Retest the newly deployed UI in an authenticated browser, including a real baseline interval and per-device failures. Automated Python/Chromium scenarios pass; HTTPS redirects and private unauthenticated rejection were rechecked after deployment.
2. Complete live queued-removal validation: 202 admission, duplicate users, cancellation, persisted cooldown, lease loss, expired authorization, queue bounds, audit attribution, and recovery without replay. The additive migration is deployed; SQLite integrity and empty-queue status passed. The operator waived a backup for this dev migration only, not future shared/production updates.
3. Lab validate the implemented opt-in session-cycle protocol: one SSH login per device cycle, multiple verified removals, priority checkpoints, budgets, disconnects, and no legacy fallback. Only then consider default enablement. Separately design/lab validate narrow addition before paste/preview/import; preserve manual provenance and never automatically re-add removed imports. Follow the [Development Plan](development-plan.md).
4. Complete the [FTD laboratory validation](manual/ftd-lab-validation.md), including direct post-operation observation, baseline behavior, queue load/concurrency, trusted-policy failures, host-key mismatch, private-socket checks, and snapshot rejection. Production writes remain unapproved.
5. Add structured external logging, metrics, backup automation, and operator alerts; validate TLS, Authelia local users, LDAP(S), and the complete non-production deployment.

## Record-keeping rule

This file is a required part of delivery. Update it whenever a material implementation, security, deployment, schema, authentication, protocol, or operational state changes. Append the corresponding dated entry to [`development-log.md`](development-log.md).

