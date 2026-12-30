<p align="center"><img src="assets/logo.svg" width="200" alt="infinity-loop logo"></p>

<h1 align="center">infinity-loop</h1>

<p align="center"><b>Plant one seed. Let agents ask, answer and argue, round after round.</b></p>

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="max 5 rounds" src="https://img.shields.io/badge/max-5_rounds-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

<p align="center"><b>English</b> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a></p>

---

infinity-loop is one agent skill, `/seed`. You give it a seed idea, such as `探索·存在·意義` (explore · existence · meaning). Separate sub-agents then question it, answer from different "parallel universe" lenses, and object to it blind. Whatever survives the objections becomes a finding, one thread becomes the next seed, and every round is written to `memory/round-N.md` in your project.

The loop questions and answers itself, but the critic never sees the answers, so it cannot just agree with itself.

📖 **New here? Read the [tutorial](docs/tutorial.md).**

## ✨ What it does

- 🌱 **One seed, many rounds:** each round picks one finding, contradiction or open question as the next seed.
- 🪞 **Self Q&A with a blind critic:** a questioner, 1 to 3 answerers and a critic run as separate sub-agents. The critic writes objections before seeing any answer.
- 🎚️ **Budget per seed:** every run takes a quota budget, like `額度 30%`. The last 10% of each quota window is never used.
- 🧾 **Checkable rounds:** every finding cites its sources by ID, so you can trace why it is there and whether it is really new.
- 🛑 **Knows when to stop:** budget used, two rounds with nothing new, 5 rounds, or a quota or time limit.

## 🚀 Quick start

```bash
git clone https://github.com/jaylooloomi/infinity-loop
mkdir -p ~/.claude/skills
cp -r infinity-loop/skills/seed ~/.claude/skills/
```

Then, in Claude Code, inside the project where you want the notes kept:

```
/seed 探索·存在·意義 額度 30%
```

No seed means `探索·存在·意義`. No budget means `20%`.

## 🎚️ Budget

If the agent can read your remaining quota reliably, it spends up to your budget and stops before the window drops under 10%. If it can't, it does not stop. It converts the budget into hard limits instead:

| Budget | Max rounds | Sub-agents per round | Max time per round |
| --- | --- | --- | --- |
| 5% | 1 | 3 | 15 min |
| 10% | 2 | 3 | 20 min |
| 20% (default) | 3 | 4 | 30 min |
| 40% | 4 | 5 | 45 min |
| 60% to 90% | 5 | 5 | 60 min |

Budgets are clamped to 5% to 90%. In converted mode the 10% floor is approximated by these limits, not measured, and each round file says so.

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

Each round gets a status: **PASS** (structure holds and something new), **PARTIAL** (complete, but nothing new or a check failed), **FAILED** (a role could not finish), **BLOCKED** (stopped by quota, time or permission).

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
| [`archive/prompts/`](archive/prompts/README.md) | Archived prompts from the earlier Burn Token to Build design, kept for reference |
| [`AGENTS.md`](AGENTS.md), [`docs/architecture.md`](docs/architecture.md) | Earlier Burn Token to Build contract and design notes, not used by `/seed` |

No license has been chosen yet.
