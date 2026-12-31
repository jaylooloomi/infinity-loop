---
name: optimize
description: Find the lowest-cost feasible option among supplied alternatives under a World Formula rule. Use for /optimize and --from-seed.
---

# /optimize

Read `docs/forecast.md` in the World Formula checkout. Use its Seed handoff when requested. Identify the named rule, binary goal, baseline, feasible options, cost units, budget and hard constraints. Ask for missing costs or constraints. Never represent an uncontrollable predictor as a controllable action.

Exclude infeasible options and explain exclusions. Create a temporary request following the documented schema. Run `python3 skills/predict/scripts/forecast.py optimize CARD REQUEST`. Report all options, costs, predictions, feasible set and cheapest match. Mention ties, the unchanged baseline and remaining budget. If best is null, state no supplied option qualifies. Do not invent a solution.

This is finite search under a model. Describe confounding, scope and sensitivity. Without intervention evidence, present only a conditional comparison. Never execute the action, spend money or publish records. Suggest an independent test or /seed question.
