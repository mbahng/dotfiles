---
name: debug
description: Systematically find and fix the root cause of a bug, failing test, crash, wrong output, numerical issue (NaN, divergence, shape mismatch), or regression, especially in a large codebase. Use whenever the user reports that something is broken, errors, fails, hangs, gives wrong results, runs out of memory, "used to work", "works locally but not on the cluster", or asks "why is this failing / why does this happen" about code behavior, even if they don't say "debug" and haven't shown code yet. Not for explaining correct code (use explain) or for bugs in the user's editor/shell/tool config, which are fixed at their source in ~/dotfiles (still use this skill's loop, then edit there).
---

# Debug

In a codebase too large to hold in context, guessing at fixes wastes time and leaves the real cause in place. Work the loop below: get a reliable reproduction, shrink it, find the cause with evidence, fix it at its root, and prove the fix with a test. The user's global standard applies throughout: never silence an error (no suppressions, forced types, swallowed exceptions, or fallback values that hide bad data).

## 1. Reproduce

- **Get the exact failure:** the command, input, full error and traceback, environment (`uv run`, which Python, GPU vs CPU, which machine; for `arch` or `dcc-cs` use the `remote` skill). Read the repo's `CLAUDE.md`/README for how tests and scripts are run.
- **Run it yourself** and see it fail. A bug you can't reproduce, you can't confirm fixed. If it only happens remotely, on a full dataset, or intermittently, say so and find the cheapest setting where it still happens.
- **Flaky?** Run it several times, fix seeds, and note the failure rate before changing anything.

## 2. Shrink

Make the reproduction small and fast, because every later step reruns it.
- Turn it into a **failing test** when the repo has a test suite (`pytest -x path::test_name`), or a short script in the scratchpad otherwise.
- Cut the input down: one batch, one example, a tiny config, a single module, until removing anything more makes the bug disappear.
- For ML code: overfit one batch, check shapes and dtypes at each stage, `torch.autograd.set_detect_anomaly(True)` for NaN gradients, compare against a naive reference implementation of the math.

## 3. Localize

Find *where* the behavior first goes wrong, by evidence rather than by reading code and guessing.
- **Regression?** If it used to work, `git bisect` with the failing test (`git bisect run <cmd>`). Check recent changes to the area first (`git log -p --since=… -- <path>`).
- **Binary search the pipeline:** check the intermediate state halfway through the flow; recurse into the half where it's first wrong. Use targeted prints, assertions, or a debugger (`breakpoint()`, `python -m pdb`), and remove the temporary instrumentation afterwards.
- **Read the trace bottom-up but think top-down:** the line that raised is often a victim; find where the bad value was created.
- **Large repos:** when tracing means reading across many modules, hand the read-only search to a subagent (Explore) with the symptom, the failing call, and what to report (the call path with `file:line`, where the value is produced); verify its findings yourself.

## 4. Find the root cause

- State the cause as a specific, falsifiable claim ("`collate` pads with 0 but the mask treats 0 as a valid token, so padded positions get attention") and **confirm it**: change only that thing in a quick experiment and see the behavior flip.
- Ask why the bug was possible: a wrong assumption, an unchecked invariant, a misleading name, two modules disagreeing about a convention. The fix should address that, not just the symptom at the crash site.
- If the root cause is in a dependency, the data, or code outside the task's scope, stop and report the cause with a proposed fix instead of patching around it.

## 5. Fix and prove it

- Make the smallest change that fixes the cause. Don't bundle refactors or unrelated cleanups.
- The failing test from step 2 now passes; keep it as a regression test if the repo has a suite (ask if unsure where it belongs).
- Run the surrounding tests (the module's suite, or the full suite if fast) to check nothing else broke. Report any checks you couldn't run.
- Look for the same bug elsewhere: the same pattern at other call sites, the same wrong assumption in sibling modules.

## 6. Report

Briefly: the symptom, the root cause (with `file:line`), how you confirmed it, the fix, the test that proves it, and anything you found but didn't fix. If a stage was skipped (couldn't reproduce, couldn't run the suite), say so.

## Gotchas

- **Don't fix before reproducing.** A plausible-looking fix to an unreproduced bug is a guess.
- **One change at a time** while localizing; otherwise you can't tell which change mattered.
- **Don't delete or weaken a failing test** to make it pass, and don't mark it skipped or expected-to-fail, unless the user agrees the test itself is wrong.
- **Ask before anything destructive or slow:** wiping caches or checkpoints, reinstalling environments, long GPU jobs, force-resetting a repo.
- **Config bugs** in the user's own tools (Neovim, zsh, tmux, Claude Code, …) are fixed at their source in `~/dotfiles`, not in the deployed file.
