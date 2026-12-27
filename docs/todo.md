# Roadmap

All items below are pending unless noted otherwise. A documentation release is not an implementation release.

## Phase 0 — documentation (complete)
- [x] English and Traditional Chinese README, scope taxonomy and agent contract.
- [x] Architecture and optional Agent-Reach boundary, source attribution.
- [x] Copyable prompts and generic task template.

## Phase 1 — smallest local runner (not started)
- [ ] Machine-readable manifest with validated permissions, budget and stop thresholds.
- [ ] Versioned checkpoint schema and deterministic resume tests; fixtures only, no provider secrets.
- [ ] Capability probe for Linux, macOS, Windows; supported vs unavailable output.
- [ ] Isolated local work-unit execution and scoped rollback; no network or external actions by default.
- [ ] Independent withheld test fixture harness and separate integration gate.
- [ ] Test that time/budget/permission denial stops dispatch and retains partial results.
- [ ] Test hard 10% quota reserve across overlapping provider windows, parallel in-flight units, retry and checkpoint costs; deny work on unknown/stale telemetry or unbounded consumption. Verify 10% is never crossed in deterministic fixtures.

## Phase 2 — orchestration (not started)
- [ ] Task dependencies, separate worktree/file ownership, concurrency limit, bounded retries.
- [ ] Optional provider capability adapters and usage telemetry; stop when hard ceiling cannot be enforced.
- [ ] Final artifact collector with exact revisions and verified/unverified checks.
- [ ] Verify native platforms individually; no fake OS badges.

## Phase 3 — optional discovery (not started)
- [ ] Explicitly approved read-only Agent-Reach adapter; inspect/pin upstream and transitive dependencies.
- [ ] Authorized synthetic/offline test fixtures for evidence timestamps, rank/dedup, missing access, and license gates.
- [ ] Validate no secret/network leakage and no external posting.
- [ ] Discovery-only dry run, then narrowly scoped approved prototypes with independent acceptance.

## Phase 4 — owner-approved evaluation (not started)
- [ ] Compare useful output and actual budget against manual workflows with held-out tasks.
- [ ] Review failure modes and stop policies before any scheduled autonomous consumption.
- [ ] Select project-wide license and public release only if owner authorizes.
