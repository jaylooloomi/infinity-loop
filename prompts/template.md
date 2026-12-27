# Copyable bounded-task prompt

Copy the text below into an authorized coding agent. Replace each bracketed value before execution.

> Work independently on [GOAL] within [REPO, EXACT START REVISION, ISOLATED WORKSPACE]. Allowed files/tools/network: [ALLOWLIST]. Forbidden actions: external communication, deployment, paid API, credential retrieval, non-approved sign-in or untrusted-code execution. Time ceiling: [DURATION]. Model usage ceiling/reserve: [UNITS / THRESHOLD / PROVIDER]. Maximum incremental cost: [AMOUNT, default 0]. Parallel workers: [COUNT]. Retry limit: [COUNT, default 2]. Target platforms: [PLATFORMS].
>
> First verify capability, revision, source/license and budget. Capture baseline and freeze acceptance [REQUIRED CHECKS, METRIC, THRESHOLD, SAMPLE/SEED]. Assign an independent test owner to retain deterministic withheld fixtures; builders cannot access or modify those checks or lower criteria. No implementation if scope, rights or objective verification are unresolved. Plan non-overlapping work units, save checkpoints, and only touch approved paths. Before dispatch/retry, verify ceilings; stop on quota/time/cost/permission or an unsafe failure. If quota is unknown, use only an expressly bounded fallback or stop.
>
> Execute reversible changes. Run the actual entry point and tests, capture exact commands and real results; use a separate validation gate. Failed gate means failed/partial/blocked, not success. Revert only your own scoped changes if necessary. Never change baseline or tests to manufacture passes. Integrate only where explicitly permitted. Do not publish. Return one final artifact/commit or research package, baseline vs candidate evidence, provenance/license notes, observed budget/elapsed or unknown, unresolved limitations and a resume checkpoint. Don't make me read routine progress reports; ask only when a genuine necessary decision or permission blocks safe progress.

See [AGENTS.md](../AGENTS.md).
