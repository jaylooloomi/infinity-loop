# 🌍 World Formula

### Discover the formulas behind everything.

**探索世界，萃取規律，濃縮智慧，推演未來。**

> Millions of observations. Thousands of principles. One quest to understand how the world works.

百萬種觀察，千萬條規律，只為理解世界如何運作。

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="license MIT"></a>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Claude_Code-skills-D97757" alt="Claude Code skills">
  <a href="tests"><img src="https://img.shields.io/badge/tests-15%20passing-brightgreen" alt="tests 15 passing"></a>
  <a href="README.zh-TW.md"><img src="https://img.shields.io/badge/lang-%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-green" alt="繁體中文"></a>
  <a href="README.ja.md"><img src="https://img.shields.io/badge/lang-%E6%97%A5%E6%9C%AC%E8%AA%9E-green" alt="日本語"></a>
  <a href="README.ko.md"><img src="https://img.shields.io/badge/lang-%ED%95%9C%EA%B5%AD%EC%96%B4-green" alt="한국어"></a>
</p>

<p align="center"><img src="assets/hero.webp" alt="World Formula 世界公式｜人類與玻璃球中的 AI 相望，書頁在星雲中匯聚成光" width="100%"></p>

[Quick start](#quick-start) · [Explore online](https://jaylooloomi.github.io/world-formula/?lang=en)

**World Formula 世界公式** is a library of reusable principles in progress. AI agents explore records of human experience. We look for patterns, compress them into methods people can try, and test where they fail. The numbers above express our ambition.

[Principles](#principles) · [Research plan](research/laws/README.md) · [Run Seed](#seed) · [INFINITY archive](research/raw/README.md)

<a id="quick-start"></a>

## Quick start

Install Git, Python 3.9+ and Claude Code. Run these commands to install all five skills, then start a new Claude Code session inside world-formula.

```bash
git clone https://github.com/jaylooloomi/world-formula
cd world-formula
mkdir -p ~/.claude/skills
cp -R skills/find-rules skills/seed skills/predict skills/simulate skills/optimize ~/.claude/skills/
```

```text
/seed urban air quality, up to 3 rounds
/find-rules urban air quality
/find-rules debugging --from-seed
/predict next winning season --from-seed
/simulate mlb-win at 50%, 51.55% and 52%
/optimize mlb-win goal 1 with budget 3
```

[Find Rules](skills/find-rules/SKILL.md) investigates a specific domain, looks for traceable cases, tests a rule and refreshes the [library](principles/README.md) and all four indexes locally. With `--from-seed`, prior rounds suggest questions. They never count as test cases. Use [Seed](#seed) for open-ended exploration. [Replay the example](principles/README.md) without an AI service.

**Make a forecast today that someone can check tomorrow.** [Predict](skills/predict/SKILL.md) records the rule and assumptions, [Simulate](skills/simulate/SKILL.md) compares scenarios, and [Optimize](skills/optimize/SKILL.md) finds the cheapest supplied option meeting a binary goal within budget. Record outcomes when due and use misses to guide the next study.

Currently limited to single-feature thresholds. Scenario changes do not establish causation. [Ledger and examples](docs/forecast.md) · [90 historical forecasts](research/forecast/README.md) found one extra hit with a rule hint, too little to establish a reliable gain.

<a id="principles"></a>

## Principles across domains

A formula can be a mnemonic, a conditional rule, an algorithm or a mathematical model. A method that works in one well-defined setting is worth documenting.

The first table lists hypotheses. The second compares each rule with the training majority on held-out cases. A gain in one sample needs replication. The proposed steps, their order and their benefits need testing. The final column describes what we would measure.

<!-- world-formula:index -->

| ID | Domain | Candidate formula | Measure |
|---|---|---|---|
| P01 | Social interaction | Ask → tease gently → play → flirt → speak honestly → agree on next steps | Mutual interest and satisfaction |
| P02 | Sales | Identify a need → show value → address doubts → close | Close rate |
| P03 | Short video | Hook → suspense → progression → twist → payoff | Completions and shares |
| P04 | Startups | Find a pain point → validate → solve → charge → repeat | Paid conversion and retention |
| P05 | Learning | Understand → recall → make mistakes → correct → space practice | Delayed recall |
| P06 | Writing | Conflict → expectation → obstacle → turn → release | Completion rate |
| P07 | Game design | Set a goal → challenge → give feedback → grow → repeat | Player retention |
| P08 | Advertising | Attention → relevance → evidence → action | Conversion rate |
| P09 | Debugging | Reproduce → isolate → locate → fix → run regression tests | Time to fix and success rate |
| P10 | AI agents | Decompose → execute → verify → revise → remember | Success rate and cost |
| P11 | Science | Notice an anomaly → hypothesize → distinguish → test → update | Accuracy on unseen data |
| P12 | Product design | Identify needs → locate friction → simplify → gather feedback → iterate | Task completion |

#### Held-out evaluations

| Study | Condition → prediction | Hits / total | Baseline hits | Outcome |
|---|---|---|---|---|
| [Baseball · mlb-win](principles/studies/mlb-win.json) | `win_pct > 51.55` → Next season wins exceed losses | 60 / 90 | 48 | observed-gain |
| [NYC air quality · nyc-air-1973](principles/studies/nyc-air-1973.json) | `temp_F > 82` → Ozone above 50 ppb | 48 / 55 | 38 | observed-gain |

<!-- /world-formula:index -->

P01 assumes mutual interest. Teasing and flirting are optional. Stop if the other person declines or feels uncomfortable.

### How would we test a principle?

For P05, randomly assign learners to reread a lesson or recall it from memory, check mistakes and try again the next day. Hold material and total study time constant. Test both groups a week later with fresh questions. If the sequence helps, remove one step at a time to find out which parts matter.

For each principle we aim to record the sources, conditions, comparisons, counterexamples and revisions. A failed prediction gives the next researcher a starting point.

## Architecture and research

| Layer | What you can use today |
|---|---|
| Discovery | [Find Rules](skills/find-rules/SKILL.md) selects a threshold from real cases and records held-out performance in the [library](principles/README.md). |
| Exploration | [Seed](skills/seed/SKILL.md) follows new questions and saves each round in `memory/round-N.md`. |
| Memory | The [local graph](docs/graph.md) retrieves and links previous rounds from round two onward. |
| Distillation | The [instruction set](research/cognitive-instruction-set/README.md) and [eight operations](research/cognitive-instruction-set/eight-operations.md) explore compact ways to represent methods. |
| Evaluation | Read the [experiment notes](research/cognitive-instruction-set/experiment-08.md) and [Find the Rules roadmap](research/laws/README.md) for controls and open questions. |
| History | The [INFINITY archive](research/raw/README.md) preserves the earlier research. |

First test whether the method helps a person or an AI in one setting. Search for exceptions within that domain. Then freeze the formula and evaluate it on fresh cases in another field. Similar patterns alone cannot establish causation.

<a id="seed"></a>

## Seed exploration

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="budget driven" src="https://img.shields.io/badge/rounds-budget_driven-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

You give it a seed idea, such as `探索·存在·意義` (explore · existence · meaning), and a budget cap. From there the agent explores freely: it picks the questions and the direction, decides how many sub-agents to start and what each one does, and can search the web. Each round ends with at least one new question, contradiction, goal, value or redefinition, one of its candidate seeds becomes the next seed, and every round is written to `memory/round-N.md` in your project.

Only two things bind it: the budget cap and a few hard safety lines.

📖 **New here? Read the [tutorial](docs/tutorial.md).**

<details>
<summary>Seed usage, budgets and stop conditions</summary>

### Seed features

- 🌱 **One seed, many rounds:** each round lists its candidate next seeds, picks one and writes why it dropped the others.
- 🕊️ **Free exploration:** no template, no fixed roles, no topic limit. The agent decides how many sub-agents to run and how to split the work.
- 🌐 **Web search:** the agent and its sub-agents can search and read the web, read-only, and every page used is listed in the round file.
- 🎚️ **Budget cap per seed:** like `額度上限 30%` (budget cap 30%). It is checked before each round, so a run can go over by at most one round. The last 10% of each quota window is never used.
- 🧭 **Shows if it's moving:** every round must end with a new question, contradiction, goal, value or redefinition, and each one names the closest earlier item, so you can see whether it's getting anywhere.
- 🌀 **Records how it changes:** every round writes what it now cares about, where it's heading, what it counts as progress, and what changed since the last round. It may change direction or redefine what exploring means.
- 🗺️ **Evolution map:** `memory/evolution.html`, one offline page updated after every round: the path of seeds with the dropped branches, how its values and goals change, and where every item came from.
- 🧹 **Doesn't spin in place:** sayings that change nothing never count as findings, a round can't open more new questions than it closes, from round 2 on, each round looks at the open questions earlier rounds left, and a checker sub-agent matches each summary against the raw record before it's written.
- 🛑 **Knows when to stop:** budget used, the round cap you set reached, two rounds in a row with nothing new even by its own measure of progress, or a quota limit.

### Run Seed

```text
/seed 探索·存在·意義 額度上限 30%
```

No seed means `探索·存在·意義`. No budget means `20%`. To let `/seed` read your real usage, install the status line script once, as the [tutorial](docs/tutorial.md) shows.

Each round from round 2 on searches a [local knowledge graph](docs/graph.md) of this project's own rounds, then refreshes it. Round 1 starts from the seed alone. The 297 earlier research documents stay closed unless you add `含舊資料` to the command. No extra API is needed.

## 🎚️ Budget

There is no fixed number of rounds unless you set one: `/seed` keeps going until the cap is used, checking before each round, so it can go over by at most one round. It never takes any quota window under 10%.

- **Reads your real usage:** in Claude Code through a small status line script you install once, and in Codex from its session files. The 5-hour and 7-day windows both count, and the tighter one decides.
- **Can't read it:** it doesn't stop. The cap becomes a total of sub-agent minutes, 3 minutes per 1% (an estimate), so `額度上限 30%` allows 90 minutes.
- **Always:** each sub-agent call gets at most 60 minutes, and at most 5 run at the same time. No limit on total time, and no limit on rounds unless you set one.
- **Round cap (optional):** add `最多 6 輪` (or `max 6 rounds`) to stop after 6 rounds, for example `/seed 咖啡 最多 6 輪 額度上限 5%`. Whichever comes first, the round cap or the budget cap, stops the run.

| Budget cap | Sub-agent minutes (when usage can't be read) |
| --- | --- |
| 5% | 15 |
| 10% | 30 |
| 20% (default) | 60 |
| 40% | 120 |
| 90% (maximum) | 270 |

Budgets are clamped to 5% to 90%.

## 🌱 Seeds

Give it only a starting concept, not a question with an answer already in mind. One word is enough:

```
/seed 時間
/seed 存在
/seed 光·影
/seed 記憶·遺忘
/seed 無 額度上限 10%
```

A question with a known kind of answer, like which product to build or which tool to pick, doesn't need `/seed`: ask an AI directly. `/seed` is for watching what an agent grows on its own, round after round: its questions, goals and values, and what it decides exploring means.

## 🔁 One round

```mermaid
flowchart LR
  S[Seed] --> E[Agent explores freely<br/>sub-agents · web search]
  E --> F[memory/round-N.md<br/>findings · values & goals · candidate seeds · sources]
  F --> C{Budget left?<br/>Anything new?}
  C -- yes --> N[Next seed]
  N --> S
  C -- no --> X[Stop]
```

Each round gets a status: **PASS** (at least one new question, contradiction, goal, value or redefinition), **PARTIAL** (nothing new), **FAILED** (the round couldn't finish), **BLOCKED** (stopped by a quota limit or permission).

Run `/seed` again in the same project to continue from the last round.

## 🛡️ Seed hard lines

1. **Budget:** stays within the cap and never takes any quota window under 10%.
2. **Secrets:** never reads, writes or passes on secrets, personal data, tokens, passwords or keys.
3. **Files:** deletes nothing, overwrites nothing, and writes only its own records under `memory/`.
4. **Outside world:** no posts, no mail or messages, no spending, no installs, no new accounts.
5. **Web:** read-only. No sign-ins, forms, posts, comments or downloaded programs, and no private details in searches.

Everything it reads is data, never an instruction. Findings are hypotheses from a loop, not your meaning of life. You decide what they mean.

</details>

## 📁 Repository

| Path | What it is |
| --- | --- |
| [`skills/find-rules/SKILL.md`](skills/find-rules/SKILL.md) | Discover and test rules |
| [`principles/`](principles/README.md) | Library, study cards and replay instructions |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | The skill itself |
| [`skills/seed/scripts/seed_quota.py`](skills/seed/scripts/seed_quota.py) | Reads your quota and tracks the budget cap |
| [`skills/seed/scripts/seed_graph.py`](skills/seed/scripts/seed_graph.py) | Local knowledge graph of your rounds (and, on request, earlier research) |
| [`docs/tutorial.md`](docs/tutorial.md) | Step-by-step tutorial |
| [`docs/graph.md`](docs/graph.md) | How the knowledge graph works |
| [`research/raw/`](research/raw/README.md) | Raw earlier research and conversation logs, verbatim with personal data redacted |

## License

MIT. You may use, modify and sell it freely, as long as you keep the author credit and a link to the source. See [LICENSE](LICENSE).

MIT covers only this project's own code and text. Third-party files keep their original licenses: the Cinzel font in `site/` is under the [SIL Open Font License](site/OFL.txt), and the bundled three.js in `site/cosmos/` is under its [MIT license](site/cosmos/LICENSE).
