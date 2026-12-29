---
name: improve
description: >-
  Improve existing code on a metric the user names (speed, peak memory, throughput, accuracy, loss, numerical stability) through a measured loop: agree the metric and what must not change, take a baseline, try one change at a time, keep only what beats the noise, and verify behavior is preserved. Use when the user asks to speed up, optimize, make faster, cut memory, fix a bottleneck, get a better number out of, or improve some code on a metric, or asks why something is slow and wants it fixed, even if he doesn't say "improve" ("the dataloader is the bottleneck", "can we get this under 12 GB"). Not for hyperparameter search (ripe: launch-sweep), not for a failure or wrong output (use debug), not for new functionality (use implement).
---

# Improve

Most claimed improvements are noise, or they quietly change what the code computes. This skill exists to prevent both: the metric and its guardrails are fixed before any change, every change is measured the same way, and nothing is kept unless it beats the run-to-run spread and leaves behavior intact. The main session makes the changes; `code-verifier` checks them. Changes must keep the structure in [code-structure.md](~/.claude/skills/_shared/code-structure.md).

Progress:
- [ ] 1. Agree the contract
- [ ] 2. Baseline and profile
- [ ] 3. One change at a time
- [ ] 4. Verify what was kept
- [ ] 5. Report

## 1. Agree the contract, before touching code

Settle these with the user and wait for agreement; they decide everything after:
- **The metric:** the exact command that measures it, the number it reads, and which direction is better ("epoch time from `python main.py --cfg … --profile`, lower").
- **Guardrails, meaning what must not change.** For speed and memory work: outputs identical on a fixed seeded input (or within a stated tolerance if he accepts one), same results, same config interface. For accuracy work: the evaluation split stays untouched and the comparison uses the same data and seed. Always: existing checks and tests still pass.
- **Budget and machine:** how many attempts or how long, and where measurements run (this Mac has no CUDA; GPU numbers come from `arch` or the cluster through `remote`).
- **A revertible start.** The working tree should be committed or stashed, so each attempt can be undone without touching his work. If it has uncommitted changes, ask first.

## 2. Baseline and profile

- **Measure the baseline at least 3 times** and record the mean and spread. Without a spread, no later difference means anything.
- **Find where the metric is actually spent before choosing what to change:** the repo's profiler (`ripe`: `main.py --profile`), `torch.profiler`, `cProfile`, `torch.cuda.max_memory_allocated`. Don't optimize from a guess.

## 3. One change at a time

For each attempt: one hypothesis ("tree_forward is kernel-launch-bound, so batching the branch calls cuts epoch time"), the smallest change that tests it, then the measurement exactly as in the baseline.
- **Keep it** only if the improvement clearly exceeds the noise (more than about twice the spread) **and** every guardrail holds.
- **Otherwise revert it** (`git checkout -- <files>`, only the files you changed) and record why.
- Keep a running table: attempt, change, metric (mean ± spread), guardrails, kept or reverted.

## 4. Verify what was kept

- **Behavior:** send each kept change to `code-verifier`, with the target, the guardrail as the spec ("outputs identical to commit `<base>` on a seeded tiny input"), and level `run`. For a speed or memory change, it compares old and new outputs; for an accuracy change, it checks the change computes what was intended and nothing else.
- **The claim:** recheck the raw measurements yourself before reporting: recompute the means and spreads from the logged numbers rather than trusting the running table, and confirm the comparison used the same data, seed, and machine.

## 5. Report

The attempt table, the final metric against the baseline with both spreads, the guardrail results, what `code-verifier` found, and the attempts that failed and why (those are worth as much as the wins). Don't commit unless asked.

## Gotchas

- **A single run proves nothing.** On `ripe`, run-to-run spread is about a point of accuracy (CLAUDE.md), so a 0.3-point gain from one run is noise.
- **Never tune on the test set.** Choosing changes by test accuracy turns the test set into a validation set, and the final number stops meaning anything. Improve on val; look at test once, at the end.
- **Time GPU code correctly:** warm up first, call `torch.cuda.synchronize()` before reading the clock, and don't compare an epoch that fills a data cache with one that reads from it.
- **Precision changes are behavior changes.** TF32, AMP, `cudnn.benchmark` and fused kernels change numerics. They can be legitimate wins, but only if the guardrail allows a tolerance and he agreed to it.
- **Changing the batch size changes what the learning rate means** under `ripe`'s `sum`-reduced losses, so a "faster with a bigger batch" change is also a training-dynamics change. Treat it as one.
- **A bottleneck can move.** After a kept change, profile again before the next attempt instead of reusing the first profile.
