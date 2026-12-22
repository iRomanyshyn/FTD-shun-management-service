"""Restricted existing-profile API composition; never a storage migration."""

import re

from .agent_client import UnixAgentClient
from .bulk_policy import _state
from .continuous_dispatch import ContinuousDispatcher
from .deferred_dispatch import DeferredContinuousDispatcher
from .operation_queue import QueueConflict
from .protected_policy import ProtectedPolicy


class ContinuousApiRuntime:
    """Restricted existing-profile API, not general v2 write-workflow activation."""

    def __init__(self, settings, store, dispatcher, agent=None, *, ready_removal_admission_enabled=False,
                 ordered_removal_admission_enabled=False, bulk_policy_admission_enabled=False,
                 bulk_policy_device_ids=frozenset(), bulk_policy_concurrent_enabled=False):
        expected_dispatcher = DeferredContinuousDispatcher if settings.deferred_confirmation_enabled else ContinuousDispatcher
        if type(dispatcher) is not expected_dispatcher:
            raise ValueError('An explicit continuous dispatcher is required.')
        self.settings, self.store, self.dispatcher = settings, store, dispatcher
        if type(ready_removal_admission_enabled) is not bool:
            raise ValueError('Ready removal admission capability must be a literal boolean.')
        self.ready_removal_admission_enabled = ready_removal_admission_enabled
        self.ordered_removal_admission_enabled = ordered_removal_admission_enabled
        self.bulk_policy_admission_enabled = bulk_policy_admission_enabled
        self.bulk_policy_device_ids = bulk_policy_device_ids
        self.bulk_policy_concurrent_enabled = bulk_policy_concurrent_enabled
        self._started = False
        self._runtime_selection = settings.api_runtime
        self.managed_execution = settings.api_runtime == 'continuous-managed'
        self._inventory_snapshot = None
        self._inventory_path = settings.device_inventory_path
        self._validate(agent)
        if getattr(dispatcher, '_api_application_bound', False):
            raise QueueConflict('This dispatcher is already bound to an API application.')
        dispatcher._api_application_bound = True
        self.policy = ProtectedPolicy(store, initialize_queue=False)
        self.queue = dispatcher.runner.queue
        from .bulk_cancellations import BulkCancellations
        from .bulk_ordered_waits import BulkOrderedWaits
        from .bulk_policy import BulkPolicies
        from .bulk_policy_views import BulkPolicyViews
        from .bulk_removals import BulkRemovals, BulkRemovalScopes

        self.policy_views = BulkPolicyViews(store)
        self.policy_revocation = BulkPolicies(store, clock=self.queue._now)
        self.import_cancellations = BulkCancellations(store, clock=self.queue._now)
        self.removal_scopes = BulkRemovalScopes(store)
        self.ready_removals = BulkRemovals(store, self.queue)
        self.ordered_removals = BulkOrderedWaits(store, self.queue)
        from .import_unblock_worker import ImportUnblockWorker
        from .import_unblocks import ImportUnblocks
        self.import_unblocks = ImportUnblocks(store,self.queue)
        if not settings.import_unblocks_enabled:
            from .import_unblocks import present as unblocks_present
            with self.import_unblocks.views._snapshot() as db:
                if unblocks_present(db) and db.execute("SELECT 1 FROM managed_import_unblocks WHERE state='ACTIVE' LIMIT 1").fetchone():
                    raise QueueConflict('Active import cleanup requires its enabled execution profile.')
        if settings.import_unblocks_enabled:
            worker=ImportUnblockWorker(store,self.queue);worker.require_storage()
            dispatcher.import_unblock_worker=worker
        # Legacy routes are explicitly refused before handler dispatch.
        self.managed_removals = None

    def _validate(self, agent=None):
        if (type(self.bulk_policy_concurrent_enabled) is not bool
                or (self.bulk_policy_concurrent_enabled and self.bulk_policy_admission_enabled is not True)):
            raise ValueError('Concurrent policy admission needs its separate literal capability and standing admission.')
        if type(self.ready_removal_admission_enabled) is not bool:
            raise ValueError('Ready removal admission capability must be a literal boolean.')
        if type(self.ordered_removal_admission_enabled) is not bool:
            raise ValueError('Ordered removal admission capability must be a literal boolean.')
        if (type(self.bulk_policy_admission_enabled) is not bool or type(self.bulk_policy_device_ids) is not frozenset
                or len(self.bulk_policy_device_ids) > 10
                or any(type(device) is not int or not 1 <= device <= 65535 for device in self.bulk_policy_device_ids)
                or bool(self.bulk_policy_device_ids) != self.bulk_policy_admission_enabled):
            raise ValueError('Bulk policy admission needs a literal capability and separate exact trusted profile scope.')
        settings, service = self.settings, self.dispatcher
        runner, config = service.runner, service.runner.configuration
        expected_dispatcher = DeferredContinuousDispatcher if settings.deferred_confirmation_enabled else ContinuousDispatcher
        if type(service) is not expected_dispatcher:
            raise ValueError('Deferred/verified dispatcher selection changed after composition.')
        if settings.api_runtime != self._runtime_selection:
            raise ValueError('Continuous runtime selection changed after composition.')
        if (runner.store is not self.store or settings.database_path != self.store.path
                or (agent is not None and agent is not runner.agent)):
            raise ValueError('API, dispatcher, agent and database must share the exact existing composition.')
        if (settings.agent_mode != 'socket' or settings.agent_cycles_enabled is not True
                or settings.large_snapshots_enabled is not True or not runner.enabled
                or settings.development_auth is not False
                or runner.settled_cycles_required is not True):
            raise ValueError('Continuous API requires socket/cycles/large reads and an already loaded fixed inventory.')
        if (type(settings.poll_interval_seconds) is not int or not 60 <= settings.poll_interval_seconds <= 86400
                or type(settings.interactive_refresh_min_interval_seconds) is not int
                or settings.interactive_refresh_min_interval_seconds < 60):
            raise ValueError('Continuous API retains the baseline/manual read-spacing floors.')
        gates = (settings.import_admission_enabled, settings.import_execution_enabled,
                 settings.managed_policy_admission_enabled, settings.managed_removal_admission_enabled,
                 settings.managed_restoration_enabled, settings.managed_removal_worker_enabled)
        if any(value is not False for value in gates):
            raise ValueError('Continuous profiles cannot enable legacy admission or managed controllers.')
        expected_ids = self.bulk_policy_device_ids if self.managed_execution else frozenset()
        if (config['bulk_dispatch_enabled'] is not self.managed_execution
                or config['import_execution_enabled'] is not self.managed_execution
                or config['batch_additions_enabled'] is not settings.batch_additions_enabled
                or config['addition_device_ids'] != expected_ids):
            raise ValueError('Continuous ADD scope/execution must match the selected configured profile.')
        if self.managed_execution and (
                type(runner.agent) is not UnixAgentClient or settings.device_inventory_path is None
                or not expected_ids or service.ordered_promotion_enabled is not True
                or any(value is not True for value in (self.ready_removal_admission_enabled,
                    self.ordered_removal_admission_enabled, self.bulk_policy_admission_enabled, self.bulk_policy_concurrent_enabled))):
            raise ValueError('Configured managed execution requires the real strict client and complete v2 capabilities.')
        if (config['operation_timeout_seconds'] != settings.agent_timeout_seconds + 5
                or config['poll_interval_seconds'] != settings.poll_interval_seconds
                or config['interactive_min_interval_seconds'] != settings.interactive_refresh_min_interval_seconds
                or service.maintenance.history_retention_days != settings.history_retention_days):
            raise ValueError('Continuous controller deadlines, read spacing and retention must match API settings.')
        if isinstance(runner.agent, UnixAgentClient) and (
                runner.agent.socket_path != settings.agent_socket or runner.agent.timeout_seconds != settings.agent_timeout_seconds + 5
                or runner.agent.large_snapshots is not True or runner.agent.settled_cycles is not True
                or runner.agent.batch_additions is not settings.batch_additions_enabled
                or runner.agent.batch_session_version != settings.batch_session_version
                or runner.agent.deferred_confirmation is not settings.deferred_confirmation_enabled
                or runner.agent.additions_enabled is not self.managed_execution or runner.agent.addition_device_ids != expected_ids):
            raise ValueError('Continuous API requires a matching strict large-read transport and exact selected ADD scope.')
        if (settings.api_runtime in {'continuous-observation', 'continuous-managed'}
                and (runner.agent.recoverable_cycles is not True or runner.agent.tracked_cycles is not True)):
            raise ValueError('Configured continuous runtime requires explicit tracked recoverable strict sessions.')
        if (service._task is not None or runner._round is not None or runner._service_active
                or runner._broken or service.maintenance.status()['running'] or service.maintenance.status()['broken']):
            raise QueueConflict('API must exclusively own an inactive, unbroken continuous lifecycle.')
        if not self.store.path.is_file():
            raise QueueConflict('Continuous API requires existing storage; nothing was initialized.')
        _profile, devices = runner._configured_devices()  # Exact optional profile/scope/settlement/capacity; no migration.
        if settings.device_inventory_path != self._inventory_path:
            raise QueueConflict('Continuous inventory path changed after composition.')
        if self._inventory_path is not None:
            from .configured_runtime import checked_inventory

            self._inventory_snapshot = checked_inventory(self.store, self._inventory_path, self._inventory_snapshot)
            self.store.configure_interfaces(self._inventory_snapshot)
            if self.managed_execution and (expected_ids != frozenset(device.id for device in devices)
                    or any(entry.device.enabled and entry.device.addition_profile is None for entry in self._inventory_snapshot)):
                raise ValueError('Managed execution requires explicit profiles for its entire enabled device scope.')
        if self.bulk_policy_admission_enabled:
            if not self.bulk_policy_device_ids.issubset({device.id for device in devices}):
                raise ValueError('Trusted policy profiles must belong to enabled sealed device scope.')
            with self.store._connection() as db:
                db.execute('BEGIN')
                if not self.bulk_policy_concurrent_enabled and _state(db)['restoration_suspended'] != 1:
                    raise QueueConflict('Policy-only admission requires already suspended desired execution.')
        if self.ordered_removal_admission_enabled:
            if service.ordered_promotion_enabled is not True:
                raise ValueError('Ordered API admission requires the separate owning promotion capability.')
            service.ordered_promoter.require_storage()  # Existing exact storage; never migrate.
        with self.store._connection() as db:
            db.execute('BEGIN')
            marker = db.execute('SELECT legacy_imported FROM protected_policy WHERE id=1').fetchone()
            if marker is None or marker[0] != 1:
                raise QueueConflict('Existing Protected IP migration must already be complete; startup will not import environment policy.')
            if settings.deferred_confirmation_enabled:
                from .managed_addition_controls import read as read_controls
                from .pending_execution import PendingExecution

                PendingExecution._profile(db)
                if not read_controls(db)['available']:
                    raise QueueConflict('Configured deferred execution requires both prepared operator controls.')
            # Exercise actual base read contracts without ALTER/backfill/DDL.
            db.execute('SELECT occurrence_id,last_changed_at FROM shun_state LIMIT 0')
            db.execute('SELECT batch_id,job_id,occurrence_id,verified_at FROM shun_import_origins LIMIT 0')
        self.managed_metadata()

    def managed_metadata(self):
        """Version-aware metadata; never pretend v2 is a missing legacy registry."""
        with self.store._connection() as db:
            db.execute('BEGIN')
            state = _state(db)
            if state is None:
                raise QueueConflict('Existing version-2 policy is required.')
            from .managed_addition_controls import read as read_controls
            return {'managed_policy_available': True, 'managed_policy_initialized': True,
                    'managed_policy_revision': state['revision'], 'managed_policy_format': 2,
                    'managed_addition_controls': read_controls(db),
                    'managed_execution_suspended': bool(state['restoration_suspended'])}

    def supports(self, method, path):
        if method == 'GET':
            return bool(path in {'/api/v1/status', '/api/v1/shuns', '/api/v1/shuns-page', '/api/v1/queue-recovery', '/api/v1/import-devices',
                                 '/api/v1/history', '/api/v1/history-page', '/api/v1/search', '/api/v1/protected-ips',
                                 '/api/v2/managed-shuns/page'}
                        or re.fullmatch(r'/api/v1/(?:shuns|history)/[^/]+', path)
                        or re.fullmatch(r'/api/v2/managed-removal-scope/[^/]+', path)
                        or re.fullmatch(r'/api/v2/managed-ordered-removal-scope/[^/]+', path)
                        or re.fullmatch(r'/api/v2/managed-ordered-removals/[0-9a-f-]{36}', path)
                        or re.fullmatch(r'/api/v2/managed-imports/[0-9a-f-]{36}/ownership', path)
                        or path == '/api/v2/managed-import-labels'
                        or path.startswith('/api/v2/import-unblocks'))
        if method == 'POST':
            return bool((self.settings.import_unblocks_enabled and path.startswith('/api/v2/import-unblocks')) or path in {'/api/v2/managed-additions/control', '/api/v1/refresh-hint', '/api/v1/import-preview',
                                 '/api/v2/managed-shuns/selection', '/api/v2/managed-shuns/retire',
                                 '/api/v2/managed-imports/prepare', '/api/v2/managed-imports/preparations',
                                 '/api/v2/managed-imports/preparation', '/api/v2/managed-imports/proposal',
                                 '/api/v2/managed-imports/cancel-preparation',
                                 '/api/v2/managed-imports/receipts', '/api/v2/managed-imports/receipt'}
                        or path in {'/api/v2/managed-imports/cancellation-review', '/api/v2/managed-imports/cancellation-targets',
                                    '/api/v2/managed-imports/cancel', '/api/v2/managed-imports/cancellation'}
                        or (self.bulk_policy_admission_enabled is True and path == '/api/v2/managed-imports/confirm')
                        or (self.bulk_policy_concurrent_enabled is True and path == '/api/v2/managed-imports/confirm-concurrent')
                        or (self.ready_removal_admission_enabled is True and path in {
                            '/api/v2/managed-removals/device', '/api/v2/managed-removals/fleet'})
                        or (self.ordered_removal_admission_enabled is True and path in {
                            '/api/v2/managed-ordered-removals/device', '/api/v2/managed-ordered-removals/fleet'})
                        or re.fullmatch(r'/api/v2/managed-ordered-removals/[0-9a-f-]{36}/cancel', path)
                        or re.fullmatch(r'/api/v1/protected-ips/[^/]+/(?:add|edit|delete)', path))
        return False

    async def start(self):
        if self._started:
            raise QueueConflict('This API lifecycle is already running.')
        self._validate()
        await self.dispatcher.start()
        self._started = True

    async def stop(self):
        try:
            await self.dispatcher.stop()
        finally:
            self._started = False

    def status(self, *, queue_status=None):
        self.managed_metadata()  # Drift is unavailable state, never a legacy/empty fallback.
        base=self.dispatcher.refresh_status(queue_status=queue_status)
        if self.settings.import_unblocks_enabled:base['queue']=self.import_unblocks.grouped_queue(base['queue'])
        return {**base,
                'runtime_mode': 'continuous-managed' if self.managed_execution else 'continuous-observation',
                'deferred_confirmation_enabled': self.settings.deferred_confirmation_enabled,
                'bulk_execution_enabled': self.managed_execution,
                'import_unblocks_available': self.settings.import_unblocks_enabled,
                'import_unblocks': self.import_unblocks.status() if self.settings.import_unblocks_enabled else {'tasks':[],'available':False},
                'manual_mutations_available': False, 'managed_workflows_available': False,
                'managed_policy_view_available': True, 'managed_policy_retirement_available': True,
                'ready_removal_review_available': True,
                'ready_removal_admission_enabled': self.ready_removal_admission_enabled,
                'ordered_removal_review_available': True,
                'bulk_import_preparation_available': True,
                'bulk_policy_admission_enabled': self.bulk_policy_admission_enabled,
                'bulk_policy_concurrent_enabled': self.bulk_policy_concurrent_enabled,
                'bulk_policy_admission_device_ids': sorted(self.bulk_policy_device_ids),
                'bulk_policy_receipts_available': True,
                'bulk_import_cancellation_available': True,
                'ordered_removal_admission_enabled': self.ordered_removal_admission_enabled,
                'ordered_removal_promotion_enabled': self.dispatcher.ordered_promotion_enabled is True}

    def request_activity(self):
        self.dispatcher.request_activity()
        return self.status()

    def note_state_change(self):
        self.dispatcher.note_state_change()
