# Burn Token to Build

**Spend spare AI capacity on verified, reusable results — not endless chat.**

[繁體中文](README.zh-TW.md) · [Architecture](docs/architecture.md) · [Agent-Reach discovery](docs/agent-reach.md) · [Roadmap](docs/todo.md) · [Prompt index](archive/prompts/README.md) · [Prompt template](archive/prompts/template.md)

Burn Token to Build is an agent-first playbook for turning available model capacity into useful work while the owner is away. Define a bounded goal once, let agents execute independently, and return a tested artifact rather than a stream of intermediate reports.

## Core values

- **Outcomes over consumption.** Use tokens only when they produce measurable value. Idle capacity is an opportunity, not an obligation to consume it. **Always leave at least 10% of each applicable quota window unused**; stop early enough to checkpoint. Unknown or unreliable remaining allowance means stop.
- **Autonomy within a contract.** The owner sets the goal, repository, permissions, acceptance criteria and ceilings. The runner chooses reversible implementation steps and asks only for a necessary decision.
- **Evidence before success.** A build, a deterministic check and an independent review are different things. Report what actually ran and what could not be verified.
- **Cross-platform by design.** Work on Windows, macOS or Linux through an adapter capable of the required operation. Use local-only or hosted execution according to the owner's policy; no provider lock-in.
- **Compounding assets.** Deliver code, tests, benchmark data, reusable skills or reproducible research that improves future work.

## Core functions (planned)

1. Budget-aware task classification and scheduling (time, usage, cost, permissions).
2. Isolated agent workspaces, concurrent tasks with non-overlapping file ownership, checkpoints and safe retries.
3. Optional discovery through Agent-Reach: recent public projects, verified source evidence, license screening and small independently implemented or compatible-license prototypes.
4. Independent validation and acceptance gates; reproducible artifacts and a compact completion summary.
5. Cross-platform capability detection and adapters to local coding agents and sandboxed execution.

**Status:** documentation and prompt library only. No scheduler, platform adapter, Agent-Reach installation, crawling, autonomous runner, benchmark or execution gate has been implemented or tested here. Example prompts are instructions for an existing agent, not executable software.

## Research

Raw earlier research and conversation logs go in [`research/raw/`](research/raw/README.md). Read its rules before adding files.

## Prompt library

> **Archived (2026-12-30).** The 8 prompts (L01–L02, M01–M02, H01–H04), the template and their indexes moved unchanged to [`archive/prompts/`](archive/prompts/README.md). They are kept for reference and are no longer maintained.

Every ready-to-copy prompt lives in its own Markdown file. Use the [master prompt index](archive/prompts/README.md) to select by scope, outcome and prerequisites. The [Low](archive/prompts/low/README.md), [Medium](archive/prompts/medium/README.md) and [Heavy](archive/prompts/heavy/README.md) indexes link straight to the full prompt; no need to load every file.

## Quick start

1. Read [AGENTS.md](AGENTS.md) and [the architecture](docs/architecture.md).
2. Choose a prompt from an appropriate scope below or fill the [template](archive/prompts/template.md).
3. Provide an explicit repository/workspace, maximum wall time, allowed tools, usage/cost ceiling, success criteria and the test entry point. A missing permission stays denied.
4. Ask your coding agent to execute in an isolated workspace. It must establish a baseline, keep checkpoints, and preserve independent acceptance tests.
5. Inspect the final artifact and evidence. Any release, external write, account access or paid service is a separate decision unless expressly authorized. No routine human review of interim reports is required.

| Relative scope | Choose when | Ready-to-copy examples |
| --- | --- | --- |
| Low | Small bounded improvement | [Test coverage](archive/prompts/low/test-coverage.md), [Documentation checks](archive/prompts/low/doc-verification.md) |
| Medium | Measured multi-step work | [Benchmark optimization](archive/prompts/medium/benchmark-optimization.md), [Skill evolution](archive/prompts/medium/skill-evolution.md) |
| Heavy | Multiple parallel candidates or expensive validation | [Viral project discovery + prototypes](archive/prompts/heavy/viral-projects.md), [Historical replay](archive/prompts/heavy/historical-replay.md), [Game simulation](archive/prompts/heavy/game-simulation.md), [Cross-platform integration](archive/prompts/heavy/cross-platform-integration.md) |

Low/medium/heavy express relative scope, not measured token quotas, guaranteed costs or expected duration. Larger is not intrinsically better.

## What counts as finished?

A final package contains the changed files or research, exact revisions, tests and commands with observed results, scope/budget consumption if available, unresolved limits, and a checkpoint. Failed gates produce a blocked or partial result, not a success label. No guaranteed return on tokens, real market performance, or game fun is inferred from simulations.

## Safety and attribution

No external posts, deployments, paid API access, secrets, account sign-ins or execution of untrusted code by default. Keep network and filesystem permissions least-privilege, review all dependency sources and pin revisions, and obey provider terms. Discovery does not authorize copying or executing a project. Unknown or incompatible license means no source/asset reuse. See [Agent-Reach](docs/agent-reach.md) and [sources](docs/sources.md).

This repository is currently a private documentation project. No project-wide redistribution license is assigned here. Third-party licenses apply to their respective work.
