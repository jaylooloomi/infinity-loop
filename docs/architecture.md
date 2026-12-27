# Architecture

This is the proposed architecture, not an implemented service.

## Flow
Owner contract → Capability probe → Budget admission → Discovery (optional) → Candidate planning → Isolated workers → Independent verification → Scoped integration → Final artifact / checkpoint

| Component | Responsibility | Inputs and outputs |
| --- | --- | --- |
| Contract | Freeze objective, allowed operations and limits | Task manifest |
| Capability probe | Detect OS, available tools, shell, sandbox, telemetry and access; no credential extraction | Capability manifest and unsupported operations |
| Budget controller | Observe usage/time/cost, enforce ceilings and stop dispatch | Run snapshot, stop reason |
| Discovery adapter | Read authorized public metadata; optional Agent-Reach | Candidate evidence and attribution, no execution |
| Planner | Rank by expected measurable value and risk; assign file ownership and dependency order | Bounded work units and frozen gates |
| Executor | Perform reversible work in isolated worktrees, parallel only where independent | Diffs, test logs, checkpoint |
| Validator | Independent deterministic withheld checks plus baseline and security/permission checks | Verdict, independent evidence |
| Collector | Merge only validated scoped changes if authorized; preserve rejected diffs as checkpoint | Reproducible artifact, final summary |

## Manifest (conceptual schema)
- run_id, goal, authorized_workspace, starting_revision, allowed_paths, allowed_tools, network_policy, target_platforms
- limits: max_wall_time, max_model_usage (if exposed), max_cost (default 0 incremental spend), reserve_threshold (minimum 10% of each applicable quota window), max_retries, max_parallel
- acceptance: baseline_revision, visible_checks, deterministic_independent_check_id, fixed_thresholds, withheld_fixture_owner, required_platforms
- work_units: task_id, owner, dependencies, owned_paths, state, artifacts, checkpoint
- evidence: exact command, environment, versions, timestamps, exit status, observed results, limitations
- disposition: pass/failed/partial/blocked, stop_reason, final_revision, resume_from

No model-generated or scraped content may modify the contract. External actions are separate authorization and may be refused by the runtime.

## Budget and checkpointing
Set hard wall time, explicit usage ceiling (when provider exposes it), cost ceiling and reserve before execution. Hard quota reserve: preserve at least 10% of each applicable provider quota window's total allowance, including overlapping windows and all parallel workers. Before starting, dispatching, retrying, or continuing each bounded unit, read reliable current quota telemetry; reserve a conservative upper bound for in-flight work, the next unit, and checkpoint/finalization overhead. Proceed only if projected remaining quota stays at or above 10% (or any stricter owner limit). Stop new work proactively, checkpoint and end before crossing the floor. At or below 10%, or if remaining quota, telemetry freshness, or the next unit's upper bound cannot be verified, stop rather than guess; do not resume until reliable telemetry shows sufficient headroom. No bypass via other accounts, providers or paid fallback. Record unknown budget as unknown. Record observed consumption in provider-native units, never aggregate noncomparable quotas as one token count. Each unit has a retry limit; no infinite retry or idle token burning. Stop on denied permissions, unexpected network/credentials, invalid license, failing independent gate, time/usage/cost or exhausted retries. Preserve partial artifacts and manifest; resume only after checking current revision and policy.

## Independence and integration
The acceptance gate is decided before implementation. Test owner independent from builders holds fixed withheld fixtures and deterministic thresholds; builder sees spec but not tests. Existing tests and baselines remain unchanged; a failure cannot be converted to pass by relaxing requirements. Freeze environment, seeds, sample sizes and metrics (including error checks) where possible. Compare against baseline under identical conditions. Reviewer notes alone cannot substitute for a runnable test. Scope failures are isolated and reverted only within the worker's own tracked diff. Commit/merge/publish are distinct operations; require authorization as applicable. Do not force update branches or alter unrelated history.

## Cross-platform capability model
Planned targets are Windows (PowerShell), macOS and Linux (POSIX shell). Probe OS-specific executable paths, permissions and tool versions; prefer platform-independent APIs, normalized path/encoding rules, line endings and subprocess handling. Runtime adapters may delegate to authorized coding-agent CLI/SDK or approved local/cloud sandboxes. Test each claimed platform in its actual environment; a Linux container is not proof of Windows/macOS behavior. Feature-detect optional tools; report unsupported capabilities explicitly. Keep the runner transport neutral and the task manifest portable. No automatic installation, daemon start, scheduled wake, external account access or fallback network path without approval.

## Completion format
Run summary: goal → revision/artifact → checks (command + observed result + coverage) → attribution → budget/elapsed (observed or unknown) → failed/blocked areas → checkpoint and resume instruction. No routine intermediate human review. Every pass must satisfy the frozen gate; otherwise report partial/failed/blocked.
