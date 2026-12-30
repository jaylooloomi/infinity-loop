# Tutorial: your first /seed run

**English** · [繁體中文](tutorial.zh-TW.md) · [日本語](tutorial.ja.md) · [한국어](tutorial.ko.md) · [Back to README](../README.md)

This walks you from install to reading your first rounds. The skill's full rules are in [`skills/seed/SKILL.md`](../skills/seed/SKILL.md); this page follows them.

## 1. Install the skill

**Claude Code, for all your projects:**

```bash
git clone https://github.com/jaylooloomi/infinity-loop
mkdir -p ~/.claude/skills
cp -r infinity-loop/skills/seed ~/.claude/skills/
```

**Claude Code, for one project only:** copy the folder into that project instead.

```bash
mkdir -p .claude/skills
cp -r /path/to/infinity-loop/skills/seed .claude/skills/
```

Restart Claude Code or open a new session, then type `/` and look for `seed`.

**Other agents:** give the agent the contents of `SKILL.md` as its instructions. It works best with a tool for starting sub-agents. Without one, the skill runs the roles one after another and marks each round `roles: single-agent`, because the critic is then not truly blind.

## 2. Run it the first time

Open the project where you want the notes kept. The skill writes into that project's `memory/` folder, never into this repository.

```
/seed
```

With nothing after it, the seed is `探索·存在·意義` and the budget is `20%`. A few other ways to start:

```
/seed 30%
/seed 探索·存在·意義 額度 30%
/seed what makes work feel worth doing budget 10%
```

The budget is the last word, if it is a percentage, together with its label (`額度`, `budget`, `quota=`). Both are removed, and everything else is the seed.

## 3. Set the budget

The budget is the share of your quota window that this run may use, from 5% to 90%. Anything above 90% is treated as 90%, because the last 10% of each window is always left unused.

**When the agent can read your remaining quota reliably (telemetry mode):** it notes how much is left at the start, then before each round checks that the round fits both your budget and the 10% floor. If it doesn't fit, the run stops with reason `budget`.

**When it can't (converted mode):** the run does not stop. The budget turns into hard limits from this table, using the largest row that does not exceed your budget:

| Budget | Max rounds | Sub-agents per round | Max time per round |
| --- | --- | --- | --- |
| 5% | 1 | 3 | 15 min |
| 10% | 2 | 3 | 20 min |
| 20% (default) | 3 | 4 | 30 min |
| 40% | 4 | 5 | 45 min |
| 60% to 90% | 5 | 5 | 60 min |

Telemetry mode uses the same row for sub-agents and time per round, with up to 5 rounds.

So `額度 30%` in converted mode uses the 20% row: 3 rounds, 4 sub-agents, 30 minutes each. In this mode the 10% floor is estimated from the limits, not measured. In either mode, if the platform reports a usage limit or a round runs over its time, the run stops as `BLOCKED`.

Whatever the budget, a run never goes past 5 rounds, 5 sub-agents per round or 60 minutes per round.

## 4. What happens in a round

Sub-agents per round include the questioner and the critic, so a row with 4 sub-agents has 2 answerers.

1. **Questioner** writes 3 to 5 questions. From round 2 on, each cites the earlier item it grows from.
2. **Answerers** each take a different lens, like a parallel universe where another assumption holds, and answer every question.
3. **Critic** sees only the questions and writes the strongest objections a good answer must survive. It never sees the answers.
4. **Orchestrator** checks answers against objections, keeps what survives as findings, notes contradictions, writes a reflection and picks the next seed.

## 5. Read memory/round-N.md

Each round is one file. The header is the checkpoint:

```markdown
# Round 2: 意義是否需要被記住

status: PASS
budget: requested 30% · mode converted · left at start unknown · left now unknown
roles: sub-agents
limits: round 2 of 3 · 4 sub-agents · max 30 min per round
time: 2026-12-30 22:40 to 23:05
next: 被遺忘的善行還算不算有意義
```

Then the body. Every item has an ID like `R2-F1` (round 2, finding 1), so you can follow the trail:

```markdown
## Findings
- R2-F1 意義可能不靠被記住，而靠當下改變了誰 · cites R2-A1.2, R2-O2.1, R1-C1 · closest earlier: R1-F2, differs because R1-F2 只談個人感受

## Contradictions
- R2-C1 R2-F1 vs R1-F3: …
```

How to read it quickly:

- **Findings** are what survived the objections. Check the `closest earlier` part to see why each one counts as new.
- **Contradictions** are usually the most useful part. They name both sides by ID.
- **Next seed** says what the next round will chase, and why.

## 6. What the status means

| Status | Meaning |
| --- | --- |
| **PASS** | Every structural check holds and the round has at least one new finding. |
| **PARTIAL** | The file is complete, but a check failed or nothing new turned up. |
| **FAILED** | A role could not finish after its retry (or with no retries left), or a required section is missing. The run stops. |
| **BLOCKED** | Quota, time or permission stopped the run before the round finished. The run stops. |

The checks are about structure, not truth: questions cite earlier items, findings cite an answer, an objection and a source, contradictions name both sides, new findings name their closest earlier finding, and a next seed or stop reason is written. Nobody can check a meaning of life, but anyone can check whether a claim came from somewhere.

## 7. Continue later

Run `/seed` again in the same project. The skill reads every `memory/round-*.md`, starts from the highest round, and uses the seed under `## Next seed` in that file. (The header `next` line may say why the last run stopped.) Type a new seed to steer instead:

```
/seed 被遺忘的善行 額度 10%
```

Round numbers keep counting. The budget, the limits and the count of rounds with nothing new start fresh each time you run it.

## 8. When it stops

Before each new round, and right away when a round ends FAILED or BLOCKED, it checks and stops with one of these reasons written in the last file's `next` line:

- `blocked`: a quota limit, the time limit or a permission stopped a round;
- `failed`: a round ended FAILED;
- `budget`: the next round would not fit the budget or the 10% floor, or, in converted mode, the table's round limit is reached;
- `no new findings`: two rounds in a row in this run found nothing new;
- `max rounds`: 5 rounds in this run.

If more than one holds, it writes the first one in this list.

Then it sends you a short summary: rounds run, their statuses, the findings that moved most, the contradiction worth carrying, and how to continue.

## 9. What it will not do

It spends no money, deletes no files, sends no messages, posts nothing, and writes only under `memory/`. It does not browse the web unless your command asks it to. Its findings are a loop's hypotheses, not your answer. If a seed comes from real distress, it stops the loop and responds to you directly instead.
