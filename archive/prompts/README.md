# Prompt Index / 任務總索引

> **Archived / 已封存（2026-12-30）.** These prompts are kept for reference and are no longer maintained. 以下 Prompt 僅保留參考，不再維護。

[Project README](../../README.md) · [繁體中文](../../README.zh-TW.md) · [通用模板](template.md) · [安全與驗收規則](../../AGENTS.md)

**Each task prompt is exactly one standalone Markdown file.** This index contains only selection guidance, never the full long prompt. 每個任務一份 Markdown；索引只導覽，不重複長指令。

## Choose by remaining capacity / 依剩餘額度選擇

| Scope | Suitable for | Browse |
| --- | --- | --- |
| Low | Little capacity/time, small isolated improvements / 小額度、局部可驗收改善 | [2 ready-to-copy prompts](low/README.md) |
| Medium | Several measured iterations / 中等工作量、多輪比較與實測 | [2 ready-to-copy prompts](medium/README.md) |
| Heavy | Substantial spare capacity, independent jobs / 大量剩餘額度、多工探索與驗收 | [4 ready-to-copy prompts](heavy/README.md) |

## Quick selection / 快速找任務

| Prompt | When to choose | Verified deliverable |
| --- | --- | --- |
| [L01 Test coverage](low/test-coverage.md) | A codebase already has a test runner | Reproducible regression tests |
| [L02 Documentation verification](low/doc-verification.md) | A repo has docs/examples that can be checked | Corrected examples/links and actual checks |
| [M01 Benchmark optimization](medium/benchmark-optimization.md) | A known baseline and reproducible benchmark exist | Measured improvement with no regression |
| [M02 Skill evolution](medium/skill-evolution.md) | A skill has replayable tasks and held-out checks | Validated candidate skill or unchanged baseline |
| [H01 Viral project discovery](heavy/viral-projects.md) | Public discovery is authorized, isolated workspace ready | Source-backed shortlist and safe verified prototypes |
| [H02 Historical replay](heavy/historical-replay.md) | Authorized replay corpus and comparable evaluations | Proven candidate configuration or baseline retained |
| [H03 Game simulation](heavy/game-simulation.md) | A deterministic, locally testable game exists | Balance evidence and validated changes, not a fun claim |
| [H04 Cross-platform integration](heavy/cross-platform-integration.md) | Supported adapters and test environments are known | Verified adapter improvements per platform |

**Hard reserve / 硬性保留額度：all tiers must leave ≥10% of each applicable quota window unused.** Stop dispatch early enough to save checkpoints; if the remaining quota cannot be verified, stop. 全部等級都保留至少 10%，不能用完；不確定剩多少就停止。

Use the actual available quota, time and costs rather than assuming each category consumes a fixed number of tokens. Choose the smallest task that delivers measurable value. Read the selected file in full, fill its variables, enforce its stopping and validation rules; do not execute all prompts just because this index exists.

## Adding a prompt / 新增

1. Create exactly one `.md` for the complete task inside its level folder; use a unique descriptive slug.
2. Make its purpose, inputs, scope, acceptance gate, stop/retry/checkpoint rules and expected artifact explicit.
3. Add one entry to its level index and one row above; link rather than copy the full text.
4. Verify links and ensure IDs remain unique. Do not add an untested task as a proven result.
