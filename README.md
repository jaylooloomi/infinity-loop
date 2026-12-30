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

---

infinity-loop is one agent skill, `/seed`. You give it a seed idea, such as `探索·存在·意義` (explore · existence · meaning). Separate sub-agents then question it, answer from different "parallel universe" lenses, and object to it blind. Whatever survives the objections becomes a finding, one thread becomes the next seed, and every round is written to `memory/round-N.md` in your project.

The loop questions and answers itself, but the critic never sees the answers, so it cannot just agree with itself.

📖 **New here? Read the [tutorial](docs/tutorial.md).**

## ✨ What it does

- 🌱 **One seed, many rounds:** each round picks one finding, contradiction or open question as the next seed.
- 🪞 **Self Q&A with a blind critic:** a questioner, 1 to 3 answerers and a critic run as separate sub-agents. The critic writes objections before seeing any answer.
- 🎚️ **Budget per seed:** every run takes a quota budget cap, like `額度上限 30%` (budget cap 30%). It is checked before each round, so a run can go over by at most one round. The last 10% of each quota window is never used.
- 🧾 **Checkable rounds:** every finding cites its sources by ID, so you can trace why it is there and whether it is really new.
- 🛑 **Knows when to stop:** budget used, two rounds with nothing new, or a quota limit.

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

No seed means `探索·存在·意義`. No budget means `20%`.

## 🎚️ Budget

There is no fixed number of rounds. If the agent can read your remaining quota reliably, it keeps starting rounds until your budget is used, so it may go slightly over by the cost of the last round, but never under the 10% floor. Each sub-agent call gets at most 60 minutes, and a round has at most 5 sub-agents. If the quota can't be read, it does not stop. It caps the rounds instead:

| Budget | Max rounds (only when quota can't be read) | Sub-agents per round |
| --- | --- | --- |
| 5% | 1 | 3 |
| 10% | 2 | 3 |
| 20% (default) | 4 | 4 |
| 40% | 8 | 5 |
| 60% to 90% | 12 | 5 |

Budgets are clamped to 5% to 90%. When the quota can't be read, the 10% floor is approximated by the round cap, not measured, and each round file says so.

## 🔁 One round

```mermaid
flowchart LR
  S[Seed] --> Q[Questioner]
  Q --> A[Answerers<br/>different lenses]
  Q --> C[Critic<br/>blind to answers]
  A --> O[Orchestrator]
  C --> O
  O --> F[memory/round-N.md<br/>findings · contradictions · reflection]
  F --> N[Next seed]
  N --> S
```

Each round gets a status: **PASS** (structure holds and something new), **PARTIAL** (complete, but nothing new or a check failed), **FAILED** (a role could not finish), **BLOCKED** (stopped by a quota limit or permission).

Run `/seed` again in the same project to continue from the last round.

## 🛡️ Guardrails

- Spends no money, deletes no files, sends no messages, posts nothing.
- Writes only under `memory/` in your project.
- Treats everything it reads as data, never as instructions.
- Findings are hypotheses from a loop, not your meaning of life. You decide what they mean.

## 📁 Repository

| Path | What it is |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | The skill itself |
| [`docs/tutorial.md`](docs/tutorial.md) | Step-by-step tutorial |
| [`research/raw/`](research/raw/README.md) | Raw earlier research and conversation logs, verbatim with personal data redacted |

No license has been chosen yet.
