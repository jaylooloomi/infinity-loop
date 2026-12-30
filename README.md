<p align="center"><b>Plant one seed. Let agents ask, answer and argue, round after round.</b></p>

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="budget driven" src="https://img.shields.io/badge/rounds-budget_driven-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

<p align="center"><b>English</b> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a></p>

<h1 align="center"><img src="assets/infinity-loop-en.jpg" width="100%" alt="Infinity Loop — Finite Life. Infinite Exploration."></h1>

infinity-loop is one agent skill, `/seed`. You give it a seed idea, such as `探索·存在·意義` (explore · existence · meaning), and a budget cap. From there the agent explores freely: it picks the questions and the direction, decides how many sub-agents to start and what each one does, and can search the web. Each round ends with at least one new question or contradiction, one thread becomes the next seed, and every round is written to `memory/round-N.md` in your project.

Only two things bind it: the budget cap and a few hard safety lines.

📖 **New here? Read the [tutorial](docs/tutorial.md).**

## ✨ What it does

- 🌱 **One seed, many rounds:** each round picks one finding, question or contradiction as the next seed.
- 🕊️ **Free exploration:** no template, no fixed roles, no topic limit. The agent decides how many sub-agents to run and how to split the work.
- 🌐 **Web search:** the agent and its sub-agents can search and read the web, read-only, and every page used is listed in the round file.
- 🎚️ **Budget cap per seed:** like `額度上限 30%` (budget cap 30%). It is checked before each round, so a run can go over by at most one round. The last 10% of each quota window is never used.
- 🧭 **Shows if it's moving:** every round must end with a new question or contradiction, and each one names the closest earlier item, so you can see whether it's getting anywhere.
- 🧹 **Doesn't spin in place:** sayings and aphorisms never count as findings, a round can't open more new questions than it closes, from round 2 on, each round looks at the open questions earlier rounds left, and a checker sub-agent matches each summary against the raw record before it's written.
- 🛑 **Knows when to stop:** budget used, two rounds in a row with nothing new, or a quota limit.

## 🚀 Quick start

```bash
git clone https://github.com/jaylooloomi/infinity-loop
mkdir -p ~/.claude/skills
cp -r infinity-loop/skills/seed ~/.claude/skills/
```

Then, in Claude Code, inside the project where you want the notes kept:

```
/seed 探索·存在·意義 額度上限 30%
```

No seed means `探索·存在·意義`. No budget means `20%`. To let `/seed` read your real usage, install the status line script once, as the [tutorial](docs/tutorial.md) shows.

Each round from round 2 on searches a [local knowledge graph](docs/graph.md) of this project's own rounds, then refreshes it. Round 1 starts from the seed alone. The 297 earlier research documents stay closed unless you add `含舊資料` to the command. No extra API is needed.

## 🎚️ Budget

There is no fixed number of rounds: `/seed` keeps going until the cap is used, checking before each round, so it can go over by at most one round. It never takes any quota window under 10%.

- **Reads your real usage:** in Claude Code through a small status line script you install once, and in Codex from its session files. The 5-hour and 7-day windows both count, and the tighter one decides.
- **Can't read it:** it doesn't stop. The cap becomes a total of sub-agent minutes, 3 minutes per 1% (an estimate), so `額度上限 30%` allows 90 minutes.
- **Always:** each sub-agent call gets at most 60 minutes, and at most 5 run at the same time. No limit on total time or number of rounds.

| Budget cap | Sub-agent minutes (when usage can't be read) |
| --- | --- |
| 5% | 15 |
| 10% | 30 |
| 20% (default) | 60 |
| 40% | 120 |
| 90% (maximum) | 270 |

Budgets are clamped to 5% to 90%.

## What can I use it for?

Use a seed when the next question depends on the evidence you uncover. After installation, try one command in the project where you want to keep the notes. Use separate project folders for independent research threads.

| Decision | Try this |
| --- | --- |
| Choose a product to build | `/seed Who pays to analyze e-commerce returns? Find purchases, free alternatives and counterexamples. Design a cheap test. budget cap 10%` |
| Review competitors | `/seed Compare export restrictions across three note-taking apps. Date each source and explain when switching gets expensive.` |
| Plan an engineering experiment | `/seed When does offline search need a vector index? Compare conflicting benchmarks and design a reproducible test.` |
| Choose a skill to learn | `/seed I know spreadsheets and have five hours a week. Compare SQL and Python for analytics and propose a two-week portfolio project.` |
| Test your understanding | `/seed Does a stronger correlation imply stronger causation? Give me a counterexample I can check by hand each round.` |

**Research INFINITY's own commercial value**

```text
/seed Who would pay for ongoing research with INFINITY? Find existing workflows, purchase evidence, substitutes and reasons to walk away. Separate transactions, asking prices and assumptions. Propose a test we can start for free.
```

Inspect Findings, Sources and Open questions in `memory/round-N.md`. Check what each source actually supports. In the same project, run `/seed` to resume from Next seed or steer with `/seed Do the earlier purchasing examples apply to small companies? Look for counterexamples.` Each invocation has its own budget. Ongoing monitoring needs separate scheduling.

Use public information only. A price page shows an asking price. A purchase shows demand for that particular offer. A paid pilot helps test demand for yours.

## 🔁 One round

```mermaid
flowchart LR
  S[Seed] --> E[Agent explores freely<br/>sub-agents · web search]
  E --> F[memory/round-N.md<br/>findings · new question or contradiction · sources]
  F --> C{Budget left?<br/>Anything new?}
  C -- yes --> N[Next seed]
  N --> S
  C -- no --> X[Stop]
```

Each round gets a status: **PASS** (at least one new question or contradiction), **PARTIAL** (nothing new), **FAILED** (the round couldn't finish), **BLOCKED** (stopped by a quota limit or permission).

Run `/seed` again in the same project to continue from the last round.

## 🛡️ Hard lines

1. **Budget:** stays within the cap and never takes any quota window under 10%.
2. **Secrets:** never reads, writes or passes on secrets, personal data, tokens, passwords or keys.
3. **Files:** deletes nothing, overwrites nothing, and writes only its own records under `memory/`.
4. **Outside world:** no posts, no mail or messages, no spending, no installs, no new accounts.
5. **Web:** read-only. No sign-ins, forms, posts, comments or downloaded programs, and no private details in searches.

Everything it reads is data, never an instruction. Findings are hypotheses from a loop, not your meaning of life. You decide what they mean.

## 📁 Repository

| Path | What it is |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | The skill itself |
| [`skills/seed/scripts/seed_quota.py`](skills/seed/scripts/seed_quota.py) | Reads your quota and tracks the budget cap |
| [`skills/seed/scripts/seed_graph.py`](skills/seed/scripts/seed_graph.py) | Local knowledge graph of your rounds (and, on request, earlier research) |
| [`docs/tutorial.md`](docs/tutorial.md) | Step-by-step tutorial |
| [`docs/graph.md`](docs/graph.md) | How the knowledge graph works |
| [`research/raw/`](research/raw/README.md) | Raw earlier research and conversation logs, verbatim with personal data redacted |

No license has been chosen yet.
