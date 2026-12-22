"""Durable one-shot intentions with independently gated ADD execution."""

from __future__ import annotations

import hmac
import json
import sqlite3
from datetime import UTC, datetime, timedelta
from ipaddress import IPv4Address
from uuid import uuid4

from .agent_protocol import AdditionResult, _valid_interface
from .import_intent import canonical_import
from .managed_safety import (
    captured_fleet_predecessors,
    fleet_target_held,
    fleet_waits_present,
    require_fleet_queue_key,
    require_ordinary_removal,
)
from .safety import mutations_suspended
from .store import Store

ACTIVE = ("QUEUED", "RUNNING", "AWAITING_CONFIRMATION")


class QueueConflict(ValueError):
    pass


class ClaimNotSubmitted(QueueConflict):
    """A late pre-send eligibility failure; the claim transaction rolls back.

    Only the claim boundary raises this, before returning a job to an executor.
    It proves nothing about earlier RPCs or an expired executor lease.
    """


class QueueFull(ValueError):
    pass


def stamp(value: datetime) -> str:
    return value.isoformat(timespec="milliseconds").replace("+00:00", "Z")


def _system_enabled(db, attempt, legacy, bulk):
    if attempt is None:
        return True
    from .bulk_attempts import present as bulk_present
    from .bulk_dispatch import present as dispatch_present

    return bulk and dispatch_present(db) if bulk_present(db) else legacy


class OperationQueue:
    def __init__(self, store: Store) -> None:
        self.store = store

    def _now(self) -> datetime:
        return datetime.now(UTC)

    def initialize(self) -> None:
        with self.store._connection() as db:
            db.executescript("""
                BEGIN IMMEDIATE;
                CREATE TABLE IF NOT EXISTS operation_requests (
                  id TEXT PRIMARY KEY,
                  actor_subject TEXT NOT NULL,
                  actor_display_name TEXT NOT NULL,
                  actor_roles_json TEXT NOT NULL,
                  source TEXT NOT NULL CHECK(source IN ('manual', 'trusted_policy')),
                  payload_json TEXT NOT NULL,
                  requested_at TEXT NOT NULL,
                  expires_at TEXT NOT NULL,
                  state TEXT NOT NULL CHECK(state IN ('ACTIVE', 'CANCELLED', 'EXPIRED')),
                  UNIQUE(actor_subject, id)
                );
                CREATE TABLE IF NOT EXISTS operation_jobs (
                  seq INTEGER PRIMARY KEY AUTOINCREMENT,
                  id TEXT NOT NULL UNIQUE,
                  device_id INTEGER NOT NULL REFERENCES devices(id),
                  ip BLOB NOT NULL,
                  state TEXT NOT NULL CHECK(state IN
                    ('QUEUED','RUNNING','VERIFIED','NOOP','FAILED','UNVERIFIED',
                     'RECONCILED_ABSENT','CANCELLED')),
                  requested_at TEXT NOT NULL,
                  started_at TEXT,
                  completed_at TEXT,
                  reason TEXT
                );
                CREATE UNIQUE INDEX IF NOT EXISTS idx_operation_active_target
                  ON operation_jobs(device_id,ip) WHERE state IN ('QUEUED','RUNNING');
                CREATE TABLE IF NOT EXISTS operation_links (
                  request_id TEXT NOT NULL REFERENCES operation_requests(id) ON DELETE CASCADE,
                  job_id TEXT NOT NULL REFERENCES operation_jobs(id) ON DELETE CASCADE,
                  PRIMARY KEY(request_id,job_id)
                );
                CREATE TABLE IF NOT EXISTS operation_executor (
                  id INTEGER PRIMARY KEY CHECK(id=1),
                  owner TEXT,
                  lease_until TEXT,
                  next_eligible_at TEXT,
                  revision INTEGER NOT NULL DEFAULT 0
                );
                CREATE INDEX IF NOT EXISTS idx_operation_links_job ON operation_links(job_id,request_id);
                CREATE INDEX IF NOT EXISTS idx_operation_jobs_state ON operation_jobs(state,device_id,seq);
                CREATE INDEX IF NOT EXISTS idx_operation_request_rate ON operation_requests(actor_subject,requested_at);
                CREATE INDEX IF NOT EXISTS idx_operation_request_expiry ON operation_requests(state,expires_at);
                INSERT OR IGNORE INTO operation_executor(id) VALUES (1);
                COMMIT;
            """)
            db.execute("BEGIN IMMEDIATE")
            columns = {row["name"] for row in db.execute("PRAGMA table_info(operation_jobs)")}
            executor_columns = {row["name"] for row in db.execute("PRAGMA table_info(operation_executor)")}
            if "mutations_suspended" not in executor_columns:
                db.execute("ALTER TABLE operation_executor ADD COLUMN mutations_suspended INTEGER NOT NULL DEFAULT 0 CHECK(mutations_suspended IN (0,1))")
            if "action" not in columns:
                db.execute("ALTER TABLE operation_jobs ADD COLUMN action TEXT NOT NULL DEFAULT 'REMOVE' CHECK(action IN ('REMOVE','ADD'))")
            if "dispatch_kind" not in columns:
                db.execute("ALTER TABLE operation_jobs ADD COLUMN dispatch_kind TEXT CHECK(dispatch_kind IN ('REMOVE','ADD'))")
            # An older executor must not claim an ADD row as a removal. Requests
            # retain their nine-column layout for older removal admissions.
            db.execute("""CREATE TRIGGER IF NOT EXISTS guard_add_claim BEFORE UPDATE OF state ON operation_jobs
                WHEN NEW.action='ADD' AND NEW.state='RUNNING' AND OLD.state!='RUNNING'
                  AND NEW.dispatch_kind IS NOT 'ADD'
                BEGIN SELECT RAISE(ABORT,'ADD requires an explicit addition claimant'); END""")
            db.execute("""CREATE TRIGGER IF NOT EXISTS guard_add_requeue BEFORE UPDATE ON operation_jobs
                WHEN NEW.action='ADD' AND NEW.state='QUEUED' AND NEW.dispatch_kind IS NOT NULL
                BEGIN SELECT RAISE(ABORT,'ADD requeue must clear dispatch kind'); END""")
            db.execute("""CREATE TRIGGER IF NOT EXISTS immutable_operation_action BEFORE UPDATE OF action ON operation_jobs
                WHEN NEW.action!=OLD.action BEGIN SELECT RAISE(ABORT,'operation action is immutable'); END""")

    @staticmethod
    def _bump(db) -> None:
        db.execute("UPDATE operation_executor SET revision=revision+1 WHERE id=1")

    def mutations_suspended(self) -> bool:
        with self.store._connection() as db:
            return mutations_suspended(db)

    @staticmethod
    def _handoffs_present(db) -> bool:
        # Optional explicit/offline schema, never created by queue/API startup.
        return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='managed_removal_handoffs'").fetchone() is not None

    def _pending_count(self, db) -> int:
        from .bulk_ordered_waits import held_targets

        count = db.execute("SELECT COUNT(*) FROM operation_jobs WHERE state IN ('QUEUED','RUNNING','AWAITING_CONFIRMATION')").fetchone()[0]
        count += held_targets(db)
        if self._handoffs_present(db):
            count += db.execute("SELECT COUNT(*) FROM managed_removal_handoffs WHERE state='WAITING_ADD'").fetchone()[0]
        if fleet_waits_present(db):
            count += db.execute("SELECT COALESCE(SUM(target_count),0) FROM managed_fleet_waits WHERE state='WAITING_ADD'").fetchone()[0]
        return count

    def _active_request_count(self, db) -> int:
        from .bulk_ordered_waits import held_count

        count = db.execute("""SELECT COUNT(DISTINCT r.id) FROM operation_requests r
            JOIN operation_links l ON l.request_id=r.id JOIN operation_jobs j ON j.id=l.job_id
            WHERE r.state='ACTIVE' AND j.state IN ('QUEUED','RUNNING')""").fetchone()[0]
        count += held_count(db)
        if self._handoffs_present(db):
            count += db.execute("SELECT COUNT(*) FROM managed_removal_handoffs WHERE state='WAITING_ADD'").fetchone()[0]
        if fleet_waits_present(db):
            count += db.execute("SELECT COUNT(*) FROM managed_fleet_waits WHERE state='WAITING_ADD'").fetchone()[0]
        return count

    def _recent_request_count(self, db, subject, current, exclude_request_id=None) -> int:
        from .bulk_ordered_waits import held_count

        cutoff = stamp(current - timedelta(minutes=1))
        from .import_unblocks import present as unblocks_present
        extra = " AND NOT EXISTS(SELECT 1 FROM managed_import_unblock_members m WHERE m.child_id=operation_requests.id)" if unblocks_present(db) else ""
        count = db.execute("SELECT COUNT(*) FROM operation_requests WHERE actor_subject=? AND requested_at>=?" + extra,
                           (subject, cutoff)).fetchone()[0]
        if unblocks_present(db):
            count += db.execute("SELECT COUNT(*) FROM managed_import_unblocks u JOIN managed_shun_requests r ON r.id=u.id WHERE r.actor_subject=? AND u.requested_at>=?", (subject,cutoff)).fetchone()[0]
        count += held_count(db, subject=subject, cutoff=cutoff, exclude=exclude_request_id)
        if self._handoffs_present(db):
            count += db.execute("""SELECT COUNT(*) FROM managed_removal_handoffs h
                WHERE actor_subject=? AND requested_at>=? AND (? IS NULL OR id!=?)
                AND NOT EXISTS(SELECT 1 FROM operation_requests r WHERE r.id=h.id)""",
                (subject, cutoff, exclude_request_id, exclude_request_id)).fetchone()[0]
        if fleet_waits_present(db):
            count += db.execute("""SELECT COUNT(*) FROM managed_fleet_waits w JOIN managed_fleet_removals r ON r.id=w.id
                WHERE r.actor_subject=? AND r.requested_at>=? AND (? IS NULL OR r.id!=?)
                AND NOT EXISTS(SELECT 1 FROM operation_requests q WHERE q.id=r.id)""",
                (subject, cutoff, exclude_request_id, exclude_request_id)).fetchone()[0]
        return count

    def _event(self, db, event: str, request, job, details: dict | None = None) -> None:
        from .managed_restoration import SOURCE, attempt_for_job

        imported = db.execute("SELECT 1 FROM manual_import_batches WHERE id=?", (request["id"],)).fetchone()
        self.store._insert_event(
            db, event, job["device_id"], IPv4Address(job["ip"]), None,
            request["actor_subject"], request["actor_display_name"],
            tuple(json.loads(request["actor_roles_json"])), request["id"],
            {"operation_id": job["id"], "source": SOURCE if attempt_for_job(db, job["id"]) else "manual_import" if imported else request["source"],
             "action": dict(job).get("action", "REMOVE"), **(details or {})},
            stamp(self._now()),
        )

    def enqueue(
        self, request_id: str, targets: list[tuple[int, IPv4Address]], subject: str,
        display_name: str, roles: tuple[str, ...], ttl_seconds: int = 900,
        source: str = "manual",
        scope: str = "device",
        *, batch_label: str = "", batch_reason: str = "", policy_revision: int | None = None,
        confirmation_digest: str | None = None,
    ) -> dict:
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            result, logs = self.apply_enqueue(
                db, request_id, targets, subject, display_name, roles, ttl_seconds, source, scope,
                batch_label=batch_label, batch_reason=batch_reason, policy_revision=policy_revision,
                confirmation_digest=confirmation_digest,
            )
        # This wrapper owns the transaction: never report acceptance before commit.
        for entry in logs:
            print(json.dumps(entry), flush=True)
        return result

    def apply_enqueue(
        self, db: sqlite3.Connection, request_id: str, targets: list[tuple[int, IPv4Address]],
        subject: str, display_name: str, roles: tuple[str, ...], ttl_seconds: int = 900,
        source: str = "manual", scope: str = "device",
        *, batch_label: str = "", batch_reason: str = "", policy_revision: int | None = None,
        confirmation_digest: str | None = None, bulk_removal_enabled: bool = False,
        bulk_ordered_removal_enabled: bool = False, import_unblock_enabled: bool = False,
    ) -> tuple[dict, list[dict]]:
        """Trusted composition hook; caller owns transaction, commit and accepted logs.

        The returned log records must only be emitted after the outer commit.
        A savepoint prevents partial admission even when the caller catches an
        error. This does not retire policy, cancel ADD or resolve RUNNING work.
        No API/gate/claim authorization is granted by supplying a connection.
        """
        if not db.in_transaction:
            raise ValueError("Queue admission requires a caller-owned transaction.")
        if type(import_unblock_enabled) is not bool or (import_unblock_enabled and (source != "manual" or scope != "managed_v2_import_unblock")):
            raise ValueError("Exact literal import-unblock delegation capability required.")
        if type(bulk_removal_enabled) is not bool:
            raise ValueError('Bulk ready-removal composition capability must be boolean.')
        if type(bulk_ordered_removal_enabled) is not bool or (bulk_removal_enabled and bulk_ordered_removal_enabled):
            raise ValueError('Distinct literal ready/ordered queue capabilities are required.')
        db.execute("SAVEPOINT queue_admission")
        try:
            result = self._apply_enqueue(
                db, request_id, targets, subject, display_name, roles, ttl_seconds, source, scope,
                batch_label, batch_reason, policy_revision, confirmation_digest, bulk_removal_enabled, bulk_ordered_removal_enabled, import_unblock_enabled,
            )
        except Exception:
            db.execute("ROLLBACK TO queue_admission")
            db.execute("RELEASE queue_admission")
            raise
        db.execute("RELEASE queue_admission")
        return result

    def _apply_enqueue(
        self, db, request_id, targets, subject, display_name, roles, ttl_seconds,
        source, scope, batch_label, batch_reason, policy_revision, confirmation_digest, bulk_removal_enabled, bulk_ordered_removal_enabled, import_unblock_enabled,
    ) -> tuple[dict, list[dict]]:
        if bulk_removal_enabled and (source != 'manual' or scope != 'managed_v2_ready_removal'):
            raise ValueError('The v2 ready-removal capability requires its fixed manual semantic scope.')
        if source not in {"manual", "trusted_policy", "manual_import"} or not 1 <= ttl_seconds <= 900:
            raise ValueError("invalid queue request")
        if source in {"manual", "manual_import"} and not {"Operator", "Administrator"}.intersection(roles):
            raise PermissionError("operator role required")
        if not 1 <= len(request_id) <= 128 or not 1 <= len(targets) <= 1000:
            raise ValueError("invalid operation ID or target count")
        action = "ADD" if source == "manual_import" else "REMOVE"
        if action == "ADD":
            if not subject.strip():
                raise PermissionError("authenticated import actor required")
            if scope != "import":
                raise ValueError("Explicit import scope is required.")
            targets, payload, digest = canonical_import(targets, policy_revision, batch_label, batch_reason)
            if not isinstance(confirmation_digest, str) or not hmac.compare_digest(digest, confirmation_digest):
                raise ValueError("Import confirmation does not match the canonical targets and metadata.")
        else:
            targets = sorted(set(targets), key=lambda target: (target[0], int(target[1])))
            payload = json.dumps({"scope": scope, "targets": [(device, str(ip)) for device, ip in targets]})
        current = self._now()
        ordered = None
        if bulk_ordered_removal_enabled:
            from .bulk_ordered_promotion import queue_scope

            ordered = queue_scope(db, request_id, targets, subject, source, scope, current)
        if import_unblock_enabled:
            from .import_unblock_worker import ticket
            ticket(db, request_id, targets, subject, display_name, roles, current)
        logs = []
        old = db.execute("SELECT * FROM operation_requests WHERE id=?", (request_id,)).fetchone()
        if old:
            if old["actor_subject"] != subject or old["payload_json"] != payload or old["source"] != (
                "manual" if action == "ADD" else source
            ):
                raise QueueConflict("idempotency key was already used for another request")
            return {"operation_id": request_id, "status": "accepted", "replayed": True}, []
        if mutations_suspended(db):
            raise QueueConflict("Device mutations are suspended for recovery; no new work was admitted.")
        if action == 'REMOVE' and any(self.store.read_only_pair(db, device, ip.packed) for device, ip in targets):
            raise QueueConflict("This block is on a read-only interface. No removal was queued.")
        from .managed_restoration import attempt_for_job, key_reserved

        if key_reserved(db, request_id) and ordered is None:
            raise QueueConflict("Restoration keys cannot acquire another operation's authority.")
        require_fleet_queue_key(db, request_id, targets, subject, source, scope)
        if self._handoffs_present(db):
            handoff = db.execute("SELECT * FROM managed_removal_handoffs WHERE id=?", (request_id,)).fetchone()
            if handoff is not None and (
                handoff["state"] != "ADMITTING" or handoff["actor_subject"] != subject
                or source != "manual" or scope != "managed_device_removal"
                or targets != [(handoff["device_id"], IPv4Address(handoff["ip"]))]
            ):
                raise QueueConflict("Managed-removal key is reserved for its exact cleanup handoff.")
        if source in {"manual", "manual_import"}:
            from .import_unblocks import pair_held as import_pair_held
            if action == 'ADD' and any(import_pair_held(db, device, ip) for device, ip in targets):
                raise QueueConflict("Import cleanup reserves this pair.")
            from .bulk_ordered_waits import pair_held

            if ordered is None and any(pair_held(db, device, ip) for device, ip in targets):
                raise QueueConflict('Ordered cleanup reserved this pair; independent manual work conflicts.')
        if source == "manual":
            # Combined admission retires policy under this very write lock
            # before it delegates removal. A scope label is not a bypass.
            if bulk_removal_enabled:
                from .bulk_removals import require_ready_queue_scope

                require_ready_queue_scope(db, targets, scope)
            elif ordered is None and not import_unblock_enabled:
                require_ordinary_removal(db, targets, fleet=scope == "all")
        if source in {"manual", "manual_import"}:
            from .incident_isolations import require_manual_scope

            require_manual_scope(db, targets, fleet=scope == "all")
        if action == "ADD":
            if db.execute("SELECT revision FROM protected_policy WHERE id=1").fetchone()[0] != policy_revision:
                raise QueueConflict("Protected IPs changed; review the import again.")
            if any(db.execute("SELECT 1 FROM (SELECT ? AS target) WHERE env_protected_ip(target) OR EXISTS(SELECT 1 FROM protected_ips WHERE ip=target AND enabled=1)", (ip.packed,)).fetchone()
                   for _, ip in targets):
                raise QueueConflict("Import contains an enabled Protected IP; no targets were queued.")
        active_requests = self._active_request_count(db) - (1 if ordered is not None else 0)
        if active_requests >= 2000:
            raise QueueFull("operation queue is full")
        if source in {"manual", "manual_import"} and ordered is None and not import_unblock_enabled:
            recent = self._recent_request_count(db, subject, current, request_id)
            if recent >= 10:
                raise QueueFull("at most 10 operation submissions per minute per user")
        db.execute("""INSERT INTO operation_requests VALUES (?,?,?,?,?,?,?,?,?)""", (
            request_id, subject, display_name, json.dumps(roles), "manual" if action == "ADD" else source, payload,
            ordered['requested_at'] if ordered is not None else stamp(current),
            ordered['expires_at'] if ordered is not None else stamp(current + timedelta(seconds=ttl_seconds)), "ACTIVE",
        ))
        if action == "ADD":
            db.execute("INSERT INTO manual_import_batches VALUES (?,'manual_import',?,?,?,?,?)", (
                request_id, subject, display_name, json.dumps(roles), payload, stamp(current),
            ))
        request = db.execute("SELECT * FROM operation_requests WHERE id=?", (request_id,)).fetchone()
        for device_id, ip in targets:
            if action == "ADD" and fleet_target_held(db, device_id, ip):
                raise QueueConflict("Reviewed fleet cleanup is waiting; no new ADD was admitted.")
            if action == "ADD" and self._handoffs_present(db) and db.execute(
                "SELECT 1 FROM managed_removal_handoffs WHERE device_id=? AND ip=? AND state='WAITING_ADD'",
                (device_id, ip.packed),
            ).fetchone():
                raise QueueConflict("Reviewed managed cleanup is waiting; no new ADD was admitted.")
            device = db.execute("SELECT enabled FROM devices WHERE id=?", (device_id,)).fetchone()
            if device is None or not device["enabled"]:
                raise ValueError("unknown or disabled target device")
            job = db.execute("""SELECT * FROM operation_jobs WHERE device_id=? AND ip=?
                AND state IN ('QUEUED','RUNNING','AWAITING_CONFIRMATION')""", (device_id, ip.packed)).fetchone()
            coalesced = job is not None
            if job is not None and attempt_for_job(db, job["id"]):
                raise QueueConflict("System restoration cannot coalesce with independent one-time work.")
            if job is not None and job["action"] != action:
                raise QueueConflict("Opposite ADD/REMOVE work already exists for this device/IP; no targets were queued.")
            if job is None:
                pending = self._pending_count(db) - (ordered['target_count'] if ordered is not None else 0)
                if pending >= 1000:
                    raise QueueFull("operation queue is full")
                job_id = str(uuid4())
                db.execute("""INSERT INTO operation_jobs(id,device_id,ip,state,requested_at,action,reason)
                    VALUES (?,?,?,'QUEUED',?,?,?)""", (job_id, device_id, ip.packed, stamp(current), action,
                        None))
                job = db.execute("SELECT * FROM operation_jobs WHERE id=?", (job_id,)).fetchone()
            db.execute("INSERT INTO operation_links VALUES (?,?)", (request_id, job["id"]))
            self._event(db, "SHUN_OPERATION_QUEUED", request, job, {"coalesced": coalesced})
            self._event(db, "SHUN_ADD_REQUESTED" if action == "ADD" else
                        "SHUN_TRUSTED_AUTO_REMOVE_REQUESTED" if source == "trusted_policy"
                        else "SHUN_REMOVE_REQUESTED", request, job, {"queued": True})
            logs.append({"event": "queue.request.accepted", "request_id": request_id,
                         "operation_id": job["id"], "device_id": device_id, "ip": str(ip),
                         "actor_subject": subject, "source": source, "coalesced": coalesced})
        self._bump(db)
        return {"operation_id": request_id, "status": "accepted", "replayed": False}, logs

    def replay(self, request_id: str, subject: str, scope: str, ip: IPv4Address,
               device_id: int | None = None) -> dict | None:
        with self.store._connection() as db:
            row = db.execute("SELECT * FROM operation_requests WHERE id=?", (request_id,)).fetchone()
        if row is None:
            return None
        payload = json.loads(row["payload_json"])
        if row["actor_subject"] != subject or payload["scope"] != scope or any(
            address != str(ip) or (device_id is not None and device != device_id)
            for device, address in payload["targets"]
        ):
            raise QueueConflict("idempotency key was already used for another request")
        return {"operation_id": request_id, "status": "accepted", "replayed": True}

    def has_pending(self, device_id: int | None = None, *, addition_device_ids: frozenset[int] = frozenset(),
                    managed_restoration_enabled: bool = False, bulk_dispatch_enabled: bool = False) -> bool:
        from .managed_restoration import attempt_for_job

        with self.store._connection() as db:
            if mutations_suspended(db):
                return False
            if not addition_device_ids:
                return db.execute("""SELECT 1 FROM operation_jobs WHERE state='QUEUED'
                    AND action='REMOVE' AND (? IS NULL OR device_id=?) LIMIT 1""", (device_id, device_id)).fetchone() is not None
            from .managed_addition_controls import paused_for
            return any(row["action"] == "REMOVE" or (row["device_id"] in addition_device_ids and not paused_for(db, row)
                       and _system_enabled(db, attempt_for_job(db, row['id']), managed_restoration_enabled, bulk_dispatch_enabled))
                       for row in db.execute("""SELECT id,action,device_id,ip FROM operation_jobs
                           WHERE state='QUEUED' AND (? IS NULL OR device_id=?)""", (device_id, device_id)))

    def has_target(self, device_id: int, ip: IPv4Address) -> bool:
        with self.store._connection() as db:
            return db.execute("""SELECT 1 FROM operation_jobs WHERE device_id=? AND ip=?
                AND state IN ('QUEUED','RUNNING','AWAITING_CONFIRMATION')""", (device_id, ip.packed)).fetchone() is not None

    def expire_requests(self) -> None:
        from .bulk_ordered_waits import expire as expire_ordered

        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            changed = self._expire_authorizations(db)
            changed += expire_ordered(db, self.store, self._now())
            jobs = db.execute("""SELECT j.* FROM operation_jobs j JOIN devices d ON d.id=j.device_id
                WHERE j.state='QUEUED' AND (d.enabled=0 OR NOT EXISTS (
                  SELECT 1 FROM operation_links l JOIN operation_requests r ON r.id=l.request_id
                  WHERE l.job_id=j.id AND r.state='ACTIVE' AND r.expires_at>?))""",
                (stamp(self._now()),),
            ).fetchall()
            for job in jobs:
                from .bulk_dispatch import present as dispatch_present
                from .managed_restoration import attempt_for_job

                unsent_bulk = dispatch_present(db) and attempt_for_job(db, job['id']) is not None
                self._finish(db, job, 'CANCELLED' if unsent_bulk else 'FAILED',
                             "target disabled or all requesting authorizations expired/cancelled"
                             + ('; no write was sent' if unsent_bulk else ''))
            if changed:
                self._bump(db)

    def _expire_authorizations(self, db) -> int:
        return db.execute("""UPDATE operation_requests SET state='EXPIRED'
            WHERE state='ACTIVE' AND expires_at<=? AND NOT EXISTS (
              SELECT 1 FROM operation_links l JOIN operation_jobs j ON j.id=l.job_id
              WHERE l.request_id=operation_requests.id AND j.state='RUNNING')""",
            (stamp(self._now()),),
        ).rowcount

    def cancel_obsolete_policy(self) -> None:
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            self._cancel_obsolete_policy(db)

    def _cancel_obsolete_policy(self, db) -> None:
        from .managed_restoration import cancel_obsolete

        cancel_obsolete(db, self)
        for job in db.execute("""SELECT j.* FROM operation_jobs j LEFT JOIN protected_ips p ON p.ip=j.ip
            WHERE j.action='ADD' AND j.state='QUEUED' AND (p.enabled=1 OR env_protected_ip(j.ip))""").fetchall():
            self._finish(db, job, "FAILED", "Protected IP enabled before addition; no write was sent")
        rows = db.execute("""SELECT r.*,j.id AS job_id,j.device_id,j.ip
            FROM operation_requests r JOIN operation_links l ON l.request_id=r.id
            JOIN operation_jobs j ON j.id=l.job_id
            WHERE r.source='trusted_policy' AND r.state='ACTIVE' AND j.state='QUEUED' AND j.action='REMOVE'
              AND NOT (env_protected_ip(j.ip) OR EXISTS (SELECT 1 FROM protected_ips p WHERE p.ip=j.ip AND p.enabled=1))""").fetchall()
        for request in rows:
            job = {"id": request["job_id"], "device_id": request["device_id"], "ip": request["ip"]}
            db.execute("UPDATE operation_requests SET state='CANCELLED' WHERE id=?", (request["id"],))
            self._event(db, "SHUN_OPERATION_CANCELLED", request, job, {"reason": "trusted-IP policy changed"})
            remaining = db.execute("""SELECT 1 FROM operation_links l JOIN operation_requests r
                ON r.id=l.request_id WHERE l.job_id=? AND r.state='ACTIVE' AND r.expires_at>?""",
                (job["id"], stamp(self._now())),
            ).fetchone()
            if not remaining:
                db.execute("UPDATE operation_jobs SET state='CANCELLED',completed_at=? WHERE id=?",
                           (stamp(self._now()), job["id"]))
            self._bump(db)

    def delay(self) -> float:
        with self.store._connection() as db:
            row = db.execute("SELECT * FROM operation_executor WHERE id=1").fetchone()
        deadlines = [datetime.fromisoformat(value) for value in
                     (row["lease_until"], row["next_eligible_at"]) if value]
        return max([0.0, *((value - self._now()).total_seconds() for value in deadlines)])

    def claim_cycle(self, owner: str, lease_seconds: int) -> bool:
        from .device_leases import present as device_leases_present

        current = self._now()
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            if device_leases_present(db):
                raise QueueConflict('Global cycles cannot execute on device lease storage.')
            executor = db.execute("SELECT * FROM operation_executor WHERE id=1").fetchone()
            if any(value and datetime.fromisoformat(value) > current for value in
                   (executor["lease_until"], executor["next_eligible_at"])):
                return False
            # A previous worker may have sent a command before it died. Never replay it.
            abandoned = db.execute("SELECT * FROM operation_jobs WHERE state='RUNNING'").fetchall()
            for job in abandoned:
                self._finish(db, job, "UNVERIFIED", "executor lease expired; device outcome is unknown")
            db.execute("""UPDATE operation_executor SET owner=?,lease_until=?,revision=revision+1
                WHERE id=1""", (owner, stamp(current + timedelta(seconds=lease_seconds))))
        if abandoned:
            print(json.dumps({"event": "queue.executor.recovered", "unverified_count": len(abandoned)}), flush=True)
        return True

    def renew(self, owner: str, lease_seconds: int) -> None:
        with self.store._connection() as db:
            changed = db.execute("""UPDATE operation_executor SET lease_until=?
                WHERE id=1 AND owner=? AND lease_until>=?""", (
                stamp(self._now() + timedelta(seconds=lease_seconds)), owner, stamp(self._now()),
            )).rowcount
            if not changed:
                raise QueueConflict("executor lease lost")

    def finish_cycle(self, owner: str, interval_seconds: int) -> None:
        with self.store._connection() as db:
            changed = db.execute("""UPDATE operation_executor SET owner=NULL,lease_until=NULL,
                next_eligible_at=?,revision=revision+1 WHERE id=1 AND owner=?""", (
                stamp(self._now() + timedelta(seconds=max(60, interval_seconds))), owner,
            )).rowcount
            if not changed:
                raise QueueConflict("executor lease lost")

    def cutoff(self) -> int:
        with self.store._connection() as db:
            return db.execute("SELECT COALESCE(MAX(seq),0) FROM operation_jobs").fetchone()[0]

    def _executor(self, db, owner, device_id):
        """One selector shared by claim/result/evidence; scoped queues override it."""
        from .device_leases import present as device_leases_present

        if device_leases_present(db):
            raise QueueConflict('A fenced device queue is required on device lease storage.')
        return db.execute('SELECT * FROM operation_executor WHERE id=1').fetchone()

    def claim_removal(self, device_id: int, owner: str, cutoff: int) -> dict | None:
        return self._claim_mutation(device_id, owner, cutoff, "REMOVE")

    def _removal_priority(self):
        return False  # Legacy/global claims retain FIFO and the original cutoff.

    def _claim_running_scope(self, db, device_id, owner, action):
        """Default same-device exclusion; only a fenced pending-group queue extends it."""
        from .bulk_dispatch import present

        blocked = present(db) and db.execute(
            "SELECT 1 FROM operation_jobs WHERE device_id=? AND state='RUNNING'", (device_id,)).fetchone()
        return not blocked, action

    def _record_attempt_result(self, db, job, attempt, state, timestamp, reason=None):
        # Global/legacy callers keep independent full attempt resolution. Only
        # the device-scoped queue with full profile/executor boundaries hands
        # off its already resolved exact row.
        from .managed_restoration import record_result

        record_result(db, self.store, job, state, timestamp, reason)

    def claim_next_mutation(self, device_id: int, owner: str, cutoff: int, *, additions_enabled: bool = False,
                            managed_restoration_enabled: bool = False, bulk_dispatch_enabled: bool = False) -> dict | None:
        """One atomic FIFO claim; the leased scheduler supplies device capability."""
        return self._claim_mutation(device_id, owner, cutoff, None if additions_enabled else "REMOVE",
                                    managed_restoration_enabled=managed_restoration_enabled, bulk_dispatch_enabled=bulk_dispatch_enabled)

    def claim_addition(self, device_id: int, owner: str, cutoff: int, *, execution_enabled: bool = False,
                       managed_restoration_enabled: bool = False, bulk_dispatch_enabled: bool = False) -> dict | None:
        """Explicit ADD-only domain hook; defaults disabled."""
        if not execution_enabled:
            return None
        return self._claim_mutation(device_id, owner, cutoff, "ADD", managed_restoration_enabled=managed_restoration_enabled,
                                    bulk_dispatch_enabled=bulk_dispatch_enabled)

    def _claim_mutation(self, device_id: int, owner: str, cutoff: int, action: str | None, *, managed_restoration_enabled=False,
                        bulk_dispatch_enabled=False) -> dict | None:
        from .bulk_dispatch import authority_valid as bulk_authority_valid
        from .bulk_dispatch import present as bulk_dispatch_present
        from .managed_restoration import ACTOR, attempt_for_job, validate_binding

        if type(managed_restoration_enabled) is not bool or type(bulk_dispatch_enabled) is not bool:
            raise ValueError("Restoration capability must be boolean.")
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            if mutations_suspended(db):
                return None  # Keep ordinary read cycles available while paused.
            self._cancel_obsolete_policy(db)
            # Long cycles can outlast a request. Expire unstarted requesters
            # before each claim, not just at sweep start: an expired coalesced
            # actor must not inherit origin from another actor's valid work.
            if self._expire_authorizations(db):
                self._bump(db)
            executor = self._executor(db, owner, device_id)
            if executor["owner"] != owner or not executor["lease_until"] or executor["lease_until"] < stamp(self._now()):
                raise QueueConflict("executor lease lost")
            permitted, action = self._claim_running_scope(db, device_id, owner, action)
            if not permitted:
                return None  # Never overlap command/verification on the same device.
            priority = self._removal_priority()
            from .import_unblocks import present as unblocks_present
            cleanup_order="CASE WHEN EXISTS(SELECT 1 FROM managed_import_unblock_members m WHERE m.job_id=operation_jobs.id) THEN 1 ELSE 0 END," if unblocks_present(db) else ""
            jobs = db.execute("""SELECT * FROM operation_jobs
                WHERE device_id=? AND state='QUEUED' AND (? IS NULL OR action=?) AND (seq<=? OR (action='REMOVE' AND ?) OR EXISTS (
                    SELECT 1 FROM operation_links l JOIN operation_requests r ON r.id=l.request_id
                    WHERE l.job_id=operation_jobs.id AND r.source='trusted_policy' AND r.state='ACTIVE'
                        AND operation_jobs.action='REMOVE'))
                ORDER BY CASE WHEN ? AND action='REMOVE' THEN 0 ELSE 1 END,""" + cleanup_order + "seq",
                (device_id, action, action, cutoff, priority, priority)).fetchall()
            for job in jobs:
                job_action = job["action"]
                if job_action == 'REMOVE' and self.store.read_only_pair(db, device_id, job["ip"]):
                    self._finish(db, job, 'CANCELLED', 'Read-only interface observed before dispatch')
                    continue
                from .managed_addition_controls import paused_for
                if job_action == 'ADD' and paused_for(db, job):
                    continue  # Scheduling pause: no retirement, resend or removal hold.
                restoration = attempt_for_job(db, job["id"])
                if restoration:
                    validate_binding(db, restoration, job)
                    bulk = bulk_dispatch_present(db)
                    if not (bulk_dispatch_enabled if bulk else managed_restoration_enabled):
                        continue
                    if bulk:
                        if not bulk_authority_valid(db, restoration, self._now()):
                            self._finish(db, job, 'CANCELLED', 'Bulk authority/evidence changed before claim')
                            continue
                        from .bulk_policy import BulkPolicies

                        root = db.execute('SELECT actor_subject FROM managed_shun_requests WHERE id=?',
                                          (restoration['authorization_request_id'],)).fetchone()
                        BulkPolicies(self.store)._root(db, restoration['authorization_request_id'], root[0])
                requests = db.execute("""SELECT r.* FROM operation_requests r
                    JOIN operation_links l ON l.request_id=r.id
                    WHERE l.job_id=? AND r.state='ACTIVE' AND r.expires_at>?
                      AND (EXISTS(SELECT 1 FROM manual_import_batches b WHERE b.id=r.id)=?
                          OR (r.id=? AND r.actor_subject=? AND r.source='trusted_policy'))""",
                    (job["id"], stamp(self._now()), int(job_action == "ADD"), restoration["id"] if restoration else None, ACTOR),
                ).fetchall()
                from .bulk_ordered_promotion import require_claim as require_ordered_claim
                from .import_unblock_worker import require_claim as require_import_claim
                for request in requests:
                    require_ordered_claim(db, request, job)
                    require_import_claim(db, request, job, self._now())
                from .incident_isolations import pair_isolated

                if pair_isolated(db, device_id, IPv4Address(job["ip"])) and not (
                        job_action == "REMOVE" and any(request["source"] == "trusted_policy" for request in requests)):
                    self._finish(db, job, "CANCELLED", "Incident scope is isolated; manual work is blocked")
                    continue
                device = db.execute("SELECT enabled FROM devices WHERE id=?", (device_id,)).fetchone()
                if device is None or not device["enabled"]:
                    self._finish(db, job, "FAILED", "target device is disabled")
                    continue
                valid = any(request["source"] == "trusted_policy" or
                            {"Operator", "Administrator"}.intersection(json.loads(request["actor_roles_json"]))
                            for request in requests)
                if not valid:
                    self._finish(db, job, "FAILED", "all requesting authorizations expired or were cancelled")
                    continue
                db.execute("UPDATE operation_jobs SET state='RUNNING',started_at=?,dispatch_kind=? WHERE id=?",
                           (stamp(self._now()), job_action, job["id"]))
                if restoration:
                    self._record_attempt_result(db, job, restoration, "RUNNING", stamp(self._now()))
                for request in requests:
                    self._event(db, "SHUN_OPERATION_RUNNING", request, job)
                self._bump(db)
                if restoration:
                    if executor["lease_until"] <= stamp(self._now()):
                        raise QueueConflict("Executor lease expired during claim; device fence retained.")
                    if (not any(request["expires_at"] > stamp(self._now()) for request in requests)
                            or (bulk and not bulk_authority_valid(db, restoration, self._now()))):
                        # Raising exits this transaction without committing RUNNING,
                        # attempt transitions or audit events. The caller may finish
                        # its existing session, but must not send/retry this job.
                        raise ClaimNotSubmitted("Claim eligibility expired before submission; fresh evidence required.")
                self._executor(db, owner, device_id)
                # Consent may expire while claim/audit SQL is being committed.
                # Refuse before submission; this transaction rolls back RUNNING.
                for request in requests:
                    try:
                        require_import_claim(db, request, job, self._now())
                    except QueueConflict as error:
                        raise ClaimNotSubmitted('Import cleanup eligibility changed before submission.') from error
                return {**dict(job), "state": "RUNNING", "dispatch_kind": job_action}
        return None

    def _finish(self, db, job, state: str, reason: str | None = None, *, restoration_attempt=None) -> None:
        from .managed_restoration import record_result

        current = stamp(self._now())
        db.execute("UPDATE operation_jobs SET state=?,completed_at=?,reason=? WHERE id=?",
                   (state, current, reason, job["id"]))
        from .import_unblocks import claimed_cancelled_request
        requests = db.execute("""SELECT r.* FROM operation_requests r
            JOIN operation_links l ON l.request_id=r.id WHERE l.job_id=? AND (r.state!='CANCELLED' OR """+claimed_cancelled_request(db)+')',
            (job["id"],),
        ).fetchall()
        for request in requests:
            self._event(db, f"SHUN_OPERATION_{state}", request, job, {"reason": reason})
            if state in {"FAILED", "UNVERIFIED"}:
                self._event(db, "SHUN_ADD_FAILED" if job["action"] == "ADD" else
                            "SHUN_TRUSTED_AUTO_REMOVE_FAILED" if request["source"] == "trusted_policy"
                            else "SHUN_REMOVE_FAILED", request, job, {"reason": reason, "outcome": state})
        if restoration_attempt is None:
            record_result(db, self.store, job, state, current, reason)
        else:
            self._record_attempt_result(db, job, restoration_attempt, state, current, reason)
        self._bump(db)

    def defer_removal(self, job_id: str, owner: str) -> None:
        """Only call after the agent's exact deferred-before-write response."""
        self._defer_mutation(job_id, owner, "REMOVE")

    def defer_addition(self, job_id: str, owner: str) -> None:
        """Never use for missing/uncertain responses; only exact pre-write deferral."""
        self._defer_mutation(job_id, owner, "ADD")

    def _defer_mutation(self, job_id: str, owner: str, action: str) -> None:
        from .managed_restoration import record_result

        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            job = db.execute("SELECT * FROM operation_jobs WHERE id=?", (job_id,)).fetchone()
            executor = self._executor(db, owner, job['device_id'] if job else None)
            if job is None or job["action"] != action or job["state"] != "RUNNING" or executor["owner"] != owner:
                raise QueueConflict("operation ownership lost")
            db.execute("""UPDATE operation_jobs SET state='QUEUED',started_at=NULL,dispatch_kind=NULL,
                reason='Deferred before write: session budget exhausted' WHERE id=?""", (job_id,))
            record_result(db, self.store, job, "QUEUED", stamp(self._now()), "Exact pre-write deferral")
            requests = db.execute("""SELECT r.* FROM operation_requests r JOIN operation_links l
                ON l.request_id=r.id WHERE l.job_id=? AND r.state='ACTIVE'""", (job_id,)).fetchall()
            for request in requests:
                self._event(db, "SHUN_OPERATION_DEFERRED", request, job, {"write_sent": False})
            self._bump(db)
            self._executor(db, owner, job['device_id'])
        print(json.dumps({"event": "queue.addition.deferred" if action == "ADD" else "queue.removal.deferred", "operation_id": job_id,
                          "device_id": job["device_id"], "ip": str(IPv4Address(job["ip"])),
                          "write_sent": False}), flush=True)

    def reconcile_unknown(self, device_id: int, present: set[IPv4Address]) -> None:
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            jobs = db.execute("SELECT * FROM operation_jobs WHERE device_id=? AND action='REMOVE' AND state='UNVERIFIED'",
                              (device_id,)).fetchall()
            for job in jobs:
                if IPv4Address(job["ip"]) not in present:
                    self._finish(db, job, "RECONCILED_ABSENT", "snapshot confirms absence; original write was not verified")

    def finish_removal(self, job_id: str, owner: str, state: str, reason: str | None = None) -> None:
        if state not in {"VERIFIED", "NOOP", "FAILED", "UNVERIFIED"}:
            raise ValueError("invalid removal result")
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            job = db.execute("SELECT * FROM operation_jobs WHERE id=?", (job_id,)).fetchone()
            executor = self._executor(db, owner, job['device_id'] if job else None)
            if job is None or job["action"] != "REMOVE" or job["state"] != "RUNNING" or executor["owner"] != owner:
                raise QueueConflict("operation ownership lost")
            if state in {"VERIFIED", "NOOP"}:
                interfaces = db.execute("""SELECT interface FROM shun_state
                    WHERE device_id=? AND ip=? AND active=1""", (job["device_id"], job["ip"])).fetchall()
                if state == "VERIFIED":
                    db.execute("""UPDATE shun_state SET active=0,last_changed_at=?
                        WHERE device_id=? AND ip=? AND active=1""",
                        (stamp(self._now()), job["device_id"], job["ip"]),
                    )
                from .import_unblocks import claimed_cancelled_request
                requests = db.execute("""SELECT r.* FROM operation_requests r
                    JOIN operation_links l ON l.request_id=r.id WHERE l.job_id=? AND (r.state='ACTIVE' OR """+claimed_cancelled_request(db)+')',
                    (job_id,),
                ).fetchall()
                for request in requests:
                    policy = request["source"] == "trusted_policy"
                    event = ("SHUN_TRUSTED_AUTO_REMOVED" if policy else "SHUN_REMOVED_BY_UI") if state == "VERIFIED" else (
                        "SHUN_TRUSTED_AUTO_REMOVE_NOOP" if policy else "SHUN_REMOVE_NOOP"
                    )
                    for interface in interfaces or [None]:
                        self.store._insert_event(
                            db, event, job["device_id"], IPv4Address(job["ip"]),
                            interface["interface"] if interface else None,
                            request["actor_subject"], request["actor_display_name"],
                            tuple(json.loads(request["actor_roles_json"])), request["id"],
                            {"operation_id": job_id, "verified": state == "VERIFIED"}, stamp(self._now()),
                        )
            self._finish(db, job, state, reason)

            self._executor(db, owner, job['device_id'])
            environment_requests = [row['id'] for row in db.execute('''SELECT r.id FROM operation_requests r
                JOIN operation_links l ON l.request_id=r.id WHERE l.job_id=?
                AND r.actor_subject='system:environment-ip-policy' ''', (job_id,))]
        if environment_requests:
            print(json.dumps({'event': 'environment_protection.unblock_result',
                'device_id': job['device_id'], 'ip': str(IPv4Address(job['ip'])),
                'operation_id': job_id, 'request_ids': environment_requests,
                'outcome': state, 'reason': reason}), flush=True)

    def _commit_addition(self, write):
        with self.store._connection() as db:
            db.execute('BEGIN IMMEDIATE')
            return write(db)

    def finish_addition(self, job_id: str, owner: str, result: AdditionResult | str, *, reason: str | None = None) -> str:
        """Commit an exact worker result; return persisted state, not assumed success."""
        from .managed_restoration import SOURCE, attempt_for_job

        interface = None
        if isinstance(result, AdditionResult):
            if type(result.created) is not bool or (not result.created and result.interface is not None):
                raise ValueError("invalid addition result")
            if result.created and (not isinstance(result.interface, str) or not _valid_interface(result.interface)):
                raise ValueError("verified addition requires a safe observed interface")
            state = "VERIFIED" if result.created else "NOOP"
            interface = result.interface
        elif isinstance(result, str) and result in {"FAILED", "UNVERIFIED"}:
            state = result
        else:
            raise ValueError("invalid addition result")
        def persist(db, state=state, reason=reason):
            job = db.execute("SELECT * FROM operation_jobs WHERE id=?", (job_id,)).fetchone()
            executor = self._executor(db, owner, job['device_id'] if job else None)
            current = stamp(self._now())
            if (job is None or job["action"] != "ADD" or job["state"] != "RUNNING"
                    or executor["owner"] != owner or not executor["lease_until"] or executor["lease_until"] < current):
                raise QueueConflict("addition ownership or executor lease lost")
            requests = db.execute("""SELECT r.* FROM operation_requests r JOIN operation_links l ON l.request_id=r.id
                JOIN manual_import_batches b ON b.id=r.id WHERE l.job_id=? AND r.state='ACTIVE'""", (job_id,)).fetchall()
            restoration = attempt_for_job(db, job_id)
            source = SOURCE if restoration else "manual_import"
            if state == "VERIFIED":
                if db.execute("SELECT 1 FROM shun_state WHERE device_id=? AND ip=? AND active=1",
                              (job["device_id"], job["ip"])).fetchone():
                    state, reason = "UNVERIFIED", "local active occurrence conflicts with verified add; origin not assigned"
                else:
                    occurrence = str(uuid4())
                    db.execute("""INSERT INTO shun_state
                        (device_id,ip,interface,active,first_seen_at,last_seen_at,last_changed_at,occurrence_id)
                        VALUES (?,?,?,1,?,?,?,?) ON CONFLICT(device_id,ip,interface) DO UPDATE SET
                        active=1,last_seen_at=excluded.last_seen_at,last_changed_at=excluded.last_changed_at,
                        occurrence_id=excluded.occurrence_id""", (
                            job["device_id"], job["ip"], interface, current, current, current, occurrence))
                    for request in requests:
                        db.execute("INSERT INTO shun_import_origins VALUES (?,?,?,?,?,?,?)", (
                            request["id"], job_id, job["device_id"], job["ip"], interface, occurrence, current))
                        self.store._insert_event(db, "SHUN_ADDED_BY_IMPORT", job["device_id"], IPv4Address(job["ip"]),
                            interface, request["actor_subject"], request["actor_display_name"],
                            tuple(json.loads(request["actor_roles_json"])), request["id"],
                            {"operation_id": job_id, "batch_id": request["id"], "source": "manual_import",
                             "occurrence_id": occurrence, "verified": True}, current)
            if state == "NOOP":
                for request in requests:
                    self._event(db, "SHUN_ADD_NOOP", request, job, {"created": False})
            self._finish(db, job, state, reason, restoration_attempt=restoration)
            self._executor(db, owner, job['device_id'])
            return state, source, job
        state, source, job = self._commit_addition(persist)
        print(json.dumps({"event": "queue.addition.completed", "operation_id": job_id,
                          "source": source, "state": state, "device_id": job["device_id"],
                          "ip": str(IPv4Address(job["ip"])), "interface": interface if state == "VERIFIED" else None}), flush=True)
        return state

    def cancel(self, request_id: str, subject: str, administrator: bool,
               display_name: str | None = None, roles: tuple[str, ...] = ()) -> None:
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            request = db.execute("SELECT * FROM operation_requests WHERE id=?", (request_id,)).fetchone()
            if request is None or request["source"] != "manual" or (request["actor_subject"] != subject and not administrator):
                raise PermissionError("operation cancellation is not permitted")
            jobs = db.execute("""SELECT j.* FROM operation_jobs j JOIN operation_links l
                ON l.job_id=j.id WHERE l.request_id=?""", (request_id,)).fetchall()
            if request["state"] == "CANCELLED":
                return
            if any(job["state"] in {"RUNNING", "AWAITING_CONFIRMATION"} for job in jobs):
                raise QueueConflict("operation is already running; cancellation was not applied")
            if not any(job["state"] == "QUEUED" for job in jobs):
                raise QueueConflict("operation is already completed")
            db.execute("UPDATE operation_requests SET state='CANCELLED' WHERE id=?", (request_id,))
            for job in jobs:
                if job["state"] != "QUEUED":
                    continue
                actor = {**dict(request), "actor_subject": subject,
                         "actor_display_name": display_name or subject,
                         "actor_roles_json": json.dumps(roles)}
                self._event(db, "SHUN_OPERATION_CANCELLED", actor, job,
                            {"requested_by": request["actor_subject"]})
                other = db.execute("""SELECT 1 FROM operation_links l JOIN operation_requests r
                    ON r.id=l.request_id WHERE l.job_id=? AND r.state='ACTIVE' AND r.expires_at>?""",
                    (job["id"], stamp(self._now())),
                ).fetchone()
                if not other and job["state"] == "QUEUED":
                    db.execute("UPDATE operation_jobs SET state='CANCELLED',completed_at=? WHERE id=?",
                               (stamp(self._now()), job["id"]))
            self._bump(db)
        print(json.dumps({"event": "queue.request.cancelled", "request_id": request_id,
                          "actor_subject": subject}), flush=True)

    def status(self, *, addition_device_ids: frozenset[int] = frozenset(), managed_restoration_enabled: bool = False,
               bulk_dispatch_enabled: bool = False) -> dict:
        from .managed_restoration import SOURCE, attempt_for_job, present

        with self.store._connection() as db:
            # Counts and independently selected groups must describe one snapshot.
            db.execute("BEGIN")
            executor = db.execute("SELECT revision,next_eligible_at,mutations_suspended FROM operation_executor WHERE id=1").fetchone()
            from .bulk_attempts import present as bulk_present
            from .bulk_policy import _state

            bulk = bulk_present(db)
            if bulk:
                _state(db)  # One complete validation for this read-only SQLite snapshot.
            counts = {row["state"]: row["n"] for row in db.execute(
                "SELECT state,COUNT(*) AS n FROM operation_jobs GROUP BY state"
            )}
            from .device_reconciliation import present as reconciliation_present
            from .device_reconciliation import unresolved

            # _state above validates every original job/attempt/receipt binding.
            # Keep raw outcomes intact; only reviewed history leaves attention.
            reviewed = bulk and reconciliation_present(db)
            attention_filter = unresolved(db, 'j.id') if reviewed else '1'
            reviewed_count = db.execute('SELECT COUNT(*) FROM managed_bulk_reconciled_jobs').fetchone()[0] if reviewed else 0
            attention_counts = {'FAILED': counts.get('FAILED', 0),
                                'UNVERIFIED': counts.get('UNVERIFIED', 0) - reviewed_count}
            base = "SELECT j.*,d.hostname FROM operation_jobs j JOIN devices d ON d.id=j.device_id "
            rows = db.execute(base + """WHERE j.state IN ('QUEUED','RUNNING','AWAITING_CONFIRMATION')
                ORDER BY CASE WHEN j.state='RUNNING' THEN 0 ELSE 1 END,j.seq DESC LIMIT 100""").fetchall()
            rows += db.execute(base + f"""WHERE j.state IN ('FAILED','UNVERIFIED') AND {attention_filter}
                ORDER BY j.completed_at DESC,j.seq DESC LIMIT 20""").fetchall()
            rows += db.execute(base + """WHERE j.state IN ('VERIFIED','NOOP','CANCELLED','RECONCILED_ABSENT','OBSERVED_PRESENT','CONFIRMED_ABSENT')
                ORDER BY j.completed_at DESC,j.seq DESC LIMIT 20""").fetchall()
            review_rows = db.execute("""SELECT j.*,d.hostname,r.recovered_at AS reviewed_at,r.id AS review_id
                FROM managed_bulk_reconciled_jobs m JOIN operation_jobs j ON j.id=m.job_id
                JOIN devices d ON d.id=j.device_id JOIN managed_bulk_device_recovery r ON r.id=m.recovery_id
                ORDER BY r.recovered_at DESC,j.seq DESC LIMIT 20""").fetchall() if reviewed else []
            review_ids = {row['id'] for row in review_rows}
            jobs, reviewed_jobs = [], []
            target_counts = {}
            for row in rows + review_rows:
                restoration = (db.execute('SELECT * FROM managed_bulk_attempts WHERE job_id=?', (row['id'],)).fetchone()
                               if bulk else attempt_for_job(db, row["id"]))
                query = """SELECT r.id,r.actor_subject,r.actor_display_name,r.source,r.state,r.expires_at
                    FROM operation_requests r JOIN operation_links l ON l.request_id=r.id WHERE l.job_id=?"""
                live = db.execute(query + " AND r.state='ACTIVE' AND r.expires_at>? LIMIT 2000",
                                  (row["id"], stamp(self._now()))).fetchall() if row["state"] in ACTIVE else []
                recent = db.execute(query + " ORDER BY r.requested_at DESC,r.id LIMIT 20", (row["id"],)).fetchall()
                live_ids = {request["id"] for request in live}
                selected = live + [request for request in recent if request["id"] not in live_ids]
                request_count = db.execute("SELECT COUNT(*) FROM operation_links WHERE job_id=?", (row["id"],)).fetchone()[0]
                request_views = []
                for request in selected:
                    view = dict(request)
                    if row["action"] == "ADD":
                        view["source"] = SOURCE if restoration else "manual_import"
                    # Do not materialize a 1000-target canonical payload for
                    # every shared job/actor. Count immutable linked targets
                    # once per displayed request within this read snapshot.
                    if request["id"] not in target_counts:
                        target_counts[request["id"]] = db.execute(
                            "SELECT COUNT(*) FROM operation_links WHERE request_id=?",
                            (request["id"],),
                        ).fetchone()[0]
                    view["target_count"] = target_counts[request["id"]]
                    request_views.append(view)
                reason = row["reason"]
                if (row["action"] == "ADD" and row["state"] == "QUEUED"
                        and row["device_id"] in addition_device_ids and reason == "ADD execution is not enabled"):
                    reason = None  # Legacy placeholder, not a real deferral/error.
                view = {**dict(row), "ip": str(IPv4Address(row["ip"])), "reason": reason,
                        "execution_enabled": _system_enabled(db, restoration, managed_restoration_enabled, bulk_dispatch_enabled)
                        and (row["action"] == "REMOVE" or row["device_id"] in addition_device_ids),
                        "request_count": request_count, "requests": request_views}
                (reviewed_jobs if row['id'] in review_ids else jobs).append(view)
            progress_filter = """FROM operation_requests r JOIN operation_links l ON l.request_id=r.id
                JOIN operation_jobs j ON j.id=l.job_id
                WHERE r.state='ACTIVE' AND j.state IN ('QUEUED','RUNNING')"""
            if bulk:
                progress_filter += ' AND NOT EXISTS(SELECT 1 FROM managed_bulk_attempts a WHERE a.id=r.id)'
            progress_count = db.execute("SELECT COUNT(DISTINCT r.id) " + progress_filter).fetchone()[0]
            system_case = "WHEN EXISTS(SELECT 1 FROM managed_restoration_attempts a WHERE a.id=r.id) THEN 'managed_shun_policy'" if present(db) else ""
            if bulk:
                system_case = "WHEN EXISTS(SELECT 1 FROM managed_bulk_attempts a WHERE a.id=r.id) THEN 'managed_shun_policy'"
            progress_requests = db.execute(f"""SELECT DISTINCT r.id,r.actor_subject,r.actor_display_name,
                CASE {system_case} WHEN EXISTS(SELECT 1 FROM manual_import_batches b WHERE b.id=r.id)
                THEN 'manual_import' ELSE r.source END AS source,r.requested_at """ + progress_filter + " ORDER BY r.requested_at,r.id LIMIT 20").fetchall()
            request_progress = []
            for request in progress_requests:
                outcomes = {row["state"]: row["n"] for row in db.execute("""SELECT j.state,COUNT(*) AS n
                    FROM operation_links l JOIN operation_jobs j ON j.id=l.job_id
                    WHERE l.request_id=? GROUP BY j.state""", (request["id"],))}
                total = sum(outcomes.values())
                processed = total - sum(outcomes.get(state, 0) for state in ACTIVE)
                view = dict(request)
                request_progress.append({**view, "total": total, "processed": processed,
                                         "counts": outcomes})
            from .import_progress import import_progress

            imports = import_progress(db) if bulk else None
        return {"revision": executor["revision"], "next_eligible_at": executor["next_eligible_at"],
                "mutations_suspended": bool(executor["mutations_suspended"]),
                "counts": counts, "items": jobs,
                "attention_counts": attention_counts,
                "reviewed_history": {"total": reviewed_count, "items": reviewed_jobs, "limit": 20},
                "display_limits": {"active": 100, "attention": 20, "completed": 20},
                "add_execution_enabled": bool(addition_device_ids),
                "imports": imports,
                "progress": {"requests": request_progress, "total_requests": progress_count, "limit": 20}}

    def prune_completed(self, retention_days: int) -> None:
        cutoff = stamp(self._now() - timedelta(days=retention_days))
        with self.store._connection() as db:
            db.execute("BEGIN IMMEDIATE")
            from .import_unblocks import present as unblocks_present
            preserve = " AND NOT EXISTS(SELECT 1 FROM managed_import_unblock_members m WHERE m.job_id=operation_jobs.id OR json_extract(m.predecessor_json,'$.job_id')=operation_jobs.id)" if unblocks_present(db) else ""
            from .bulk_attempts import present as bulk_present
            from .bulk_attempts import validate_held_jobs
            from .bulk_dispatch import present as dispatch_present
            from .bulk_ordered_promotion import present as promotion_present
            from .bulk_ordered_waits import present as ordered_present
            from .bulk_ordered_waits import validate_held_predecessors
            from .bulk_policy import _state as bulk_state
            from .bulk_waits import present as bulk_waits_present
            from .bulk_waits import validate_pending as validate_bulk_waits
            from .import_cancellations import present as cancellations_present
            from .import_cancellations import retained_job_ids as cancellation_job_ids
            from .incident_isolations import present as isolations_present
            from .incident_isolations import retained_job_ids

            if bulk_present(db):
                validate_held_jobs(db)
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_bulk_attempts a
                    WHERE a.job_id=operation_jobs.id AND a.state IN ('QUEUED','RUNNING','UNVERIFIED'))"""
            from .pending_confirmation import present as pending_present
            from .pending_retries import present as retries_present
            from .pending_retries import validate_retained_jobs
            from .prewrite_recovery import present as prewrite_present

            if pending_present(db):
                from .pending_restart import RETAINED_CLAIMS

                bulk_state(db)
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_bulk_pending_members m
                    WHERE m.job_id=operation_jobs.id)"""
                preserve += ' AND NOT EXISTS (SELECT 1 FROM (' + RETAINED_CLAIMS + ') h WHERE h.job_id=operation_jobs.id)'
                from .pending_offline import present as offline_pending_present
                if offline_pending_present(db):
                    preserve += """ AND NOT EXISTS(SELECT 1 FROM managed_bulk_pending_classifications c,
                        json_each(c.receipt_json,'$.claims') b WHERE json_extract(b.value,'$[0]')=operation_jobs.id)"""
            if retries_present(db):
                validate_retained_jobs(db)
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_bulk_pending_retries r
                    JOIN managed_bulk_attempts a ON a.id=r.attempt_id WHERE a.job_id=operation_jobs.id)"""
            if prewrite_present(db):
                bulk_state(db)
                preserve += """ AND NOT EXISTS(SELECT 1 FROM managed_bulk_prewrite_recovery p
                    WHERE p.job_id=operation_jobs.id)"""
            if ordered_present(db):
                validate_held_predecessors(db)
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_bulk_ordered_members m
                    WHERE m.job_id=operation_jobs.id)"""
            if promotion_present(db):
                bulk_state(db)
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_bulk_ordered_promotions p,
                    json_each(p.result_json,'$.jobs') j WHERE p.state='ADMITTED'
                    AND json_extract(j.value,'$.job_id')=operation_jobs.id)"""
            if dispatch_present(db):
                bulk_state(db)
                # Absence is observational, not proof the original RPC has stopped.
                preserve += " AND state!='RECONCILED_ABSENT'"
            if bulk_waits_present(db):
                validate_bulk_waits(db)
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_bulk_cancellation_members m
                    WHERE m.job_id=operation_jobs.id AND m.state='WAITING_OUTCOME' AND NOT EXISTS (
                        SELECT 1 FROM managed_bulk_wait_results r WHERE r.import_id=m.import_id
                            AND r.device_id=m.device_id AND r.ip=m.ip))"""
            if cancellations_present(db):
                cancellation_job_ids(db)  # Missing/malformed predecessors refuse pruning.
                preserve += """ AND NOT EXISTS (SELECT 1 FROM import_cancellation_targets c
                    WHERE c.job_id=operation_jobs.id AND c.state='WAITING_OUTCOME')"""
            if isolations_present(db):
                retained_job_ids(db)  # Validate every held reference before any deletion.
                preserve += """ AND NOT EXISTS (SELECT 1 FROM incident_isolations i,
                    json_each(i.evidence_json,'$.jobs') j WHERE json_extract(j.value,'$.id')=operation_jobs.id)"""
            if self._handoffs_present(db):
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_removal_handoffs h
                    WHERE h.predecessor_id=operation_jobs.id AND h.state IN ('WAITING_ADD','ADMITTING','ATTENTION'))"""
            if fleet_waits_present(db):
                for row in db.execute("""SELECT predecessors_json,target_count FROM managed_fleet_waits
                        WHERE state IN ('WAITING_ADD','ADMITTING','ATTENTION')"""):
                    captured_fleet_predecessors(row["predecessors_json"], row["target_count"])
                preserve += """ AND NOT EXISTS (SELECT 1 FROM managed_fleet_waits w,
                    json_each(CASE WHEN w.state IN ('WAITING_ADD','ADMITTING','ATTENTION')
                        THEN w.predecessors_json ELSE '[]' END) p
                    WHERE w.state IN ('WAITING_ADD','ADMITTING','ATTENTION')
                    AND json_extract(p.value,'$.job_id')=operation_jobs.id)"""
            deleted = db.execute("""DELETE FROM operation_jobs
                WHERE state NOT IN ('QUEUED','RUNNING','UNVERIFIED') AND completed_at<?""" + preserve, (cutoff,)).rowcount
            db.execute("""DELETE FROM operation_requests WHERE requested_at<?
                AND NOT EXISTS(SELECT 1 FROM operation_links WHERE request_id=operation_requests.id)""", (cutoff,))
            batches_deleted = db.execute("""DELETE FROM manual_import_batches WHERE requested_at<?
                AND NOT EXISTS(SELECT 1 FROM shun_import_origins o WHERE o.batch_id=manual_import_batches.id)
                AND NOT EXISTS(SELECT 1 FROM operation_requests r WHERE r.id=manual_import_batches.id)""", (cutoff,)).rowcount
            if deleted or batches_deleted:
                self._bump(db)
                self.store._insert_event(
                    db, "HISTORY_RETENTION_PURGED", None, None, None,
                    "system:retention-policy", "History retention policy", (), None,
                    {"operation_jobs_deleted": deleted, "import_batches_deleted": batches_deleted, "cutoff": cutoff}, stamp(self._now()),
                )
