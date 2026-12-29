---
name: implement
description: >-
  Implement something new in the current codebase (a model, loss, trainer, dataset, metric, sampler, or algorithm), from the user's own description or from references (a paper, his notes, another codebase), shaped to his modular structure and verified before he trusts it. Use when the user asks to implement, add, build, code up, write, port, reproduce, or bring over something, or asks how a new model or method should be wired into the repo, even if he doesn't say "implement" ("can we get a VAE working here", "add the TesNet loss", "reproduce the NICE results"). Not for making existing code faster or better on a metric (use improve), not for fixing a failure (use debug), not for explaining code (use explain); and when the repo has a narrower skill for the job (a porting or backbone skill), use that instead.
---

# Implement

The main session implements, because it holds the repo's context; agents check the work. The target is always the same shape: [code-structure.md](~/.claude/skills/_shared/code-structure.md) (config + dataset + model + loss + optimizer + a `Trainer` subclass, registered in the factories). Read it, and the repo's `CLAUDE.md` and README, before designing anything.

Progress:
- [ ] 0. Check for a narrower repo skill
- [ ] 1. Pin the spec
- [ ] 2. Read the repo's shape
- [ ] 3. Design, and show it when it's big
- [ ] 4. Implement in dependency order
- [ ] 5. Verify
- [ ] 6. Report

## 0. A narrower repo skill wins

Check the repo's `.claude/skills/` first. If one covers this job (a skill for porting a model family, say, or for adding a trunk), follow it; it knows that repo's traps. This skill is for everything those don't cover.

## 1. Pin the spec, from wherever it comes

Write the spec down as math before any code: a named definition per component, in the user's notation ([notation.md](~/.claude/skills/_shared/notation.md) §0–1 and §7), the way `explain`'s code mode states math before code. Where it comes from decides how to get it:

| Source | How to pin it |
|---|---|
| **His description** | Restate it as a spec and confirm anything ambiguous before building. |
| **A paper** | Transcribe the exact equations and algorithm, quoting equation and algorithm numbers, plus the hyperparameters the results used (often in an appendix). A paper is a study source for `explain` if he wants it walked through first. |
| **His notes** | Cite the boxes with `search-notes`; use their definitions and symbols. |
| **Another codebase** | Read it (spawn `Explore` when it's large), and record its arithmetic exactly, quirks included: epsilons, the reduction, sign conventions, which of two declared defaults actually applies. |

**Reference code often declares a default twice** (a CLI flag and a function signature) **and the two disagree.** Record which path each copied number came from: protopnext's ProtoTree declares `depth` as both 9 and 11, and `orthogonality_coef` as both 1.0 and 0.0.

## 2. Read the repo's shape

Find the entry point, the factories (`init_model`, `init_loss`, `Trainer.__new__`, …), and the **nearest sibling**: the existing family most like the new one. Copy its structure rather than inventing one; a new generative model starts from the VAE or GAN trainer, a new classifier from the supervised one.

## 3. Design, and show it when it's big

List what changes: new files, new config keys (with comments), the registrations, and any existing file that must change and why. **For a new family or anything touching more than one existing file, show this plan and wait for his go-ahead**; a single loss term or a small helper can go straight to step 4.

## 4. Implement in dependency order

Config, then dataset (if new), model, loss, trainer, then the registrations, each copied in shape from the sibling:
- **Model:** nested classes for parts, flatten and reshape inside `forward` from `input_shape`, `forward` returns what the loss needs, `sample(n)` for generative models, and a docstring with the math and its source.
- **Loss:** a class in `src/loss/`, one term per function for multi-term objectives, signs as written in the source, coefficients applied by the trainer, and the reduction stated.
- **Trainer:** the `_metrics` template, `train`/`val`/`test` in the shared shape, the `Stage` enum with an `EVAL` member, and family-specific procedure (EMA, critic steps) with its hyperparameters read from `run.*`.
- **Coupled config fields** get an assert in the trainer's `__init__`.

Don't refactor existing code while implementing. If the existing structure gets in the way, say so in the report.

## 5. Verify

1. **Each non-trivial component goes to `code-verifier`**: the target, the spec from step 1 as what it should compute, and level `run`. Never send your reasoning for why it works. When a reference implementation exists, ask for equivalence against it on one seeded input at float tolerance, and for the check to be **re-run with the deviation reintroduced, to confirm it fails**. A check that can't fail proves nothing.
2. **End to end:** the repo's `dry-run` skill if it has one; otherwise a run of a few batches on a tiny subsample, with wandb off and output written outside `saved/`, showing that the loss decreases.
3. Verify each of its findings yourself before acting on it, and fix the confirmed ones.

## 6. Report

Briefly: the files created and changed, the new config keys, the registrations, what `code-verifier` checked and found, every deviation from the reference with its reason, and anything not verified (a GPU-only path, a full-length run). Don't commit unless asked.

## Gotchas

- **Port components, not orchestration.** A reference's training-schedule classes don't map onto one `Trainer` built from one config; rebuild the schedule as the trainer's `Stage` enum and `run.*` keys, and port only the maths.
- **Reductions decide the learning rate.** A reference lr tuned under `mean` is wrong by a factor of the batch size under this repo's `sum`-reduced losses. Check before copying a number.
- **Sign conventions flip between codebases.** `ripe` applies loss coefficients with the opposite sign to protopnext's `coefs` dict. Check a ported term's sign by evaluating the total loss both ways on one batch, not by reading the code.
- **YAML `1e-3` is a string.** Write `1.0e-3` in new configs, and cast at the consumer.
- **A new family needs a `Stage` enum with `EVAL`** where `main.py` calls `trainer.train(stage=trainer.Stage.EVAL)`; without it, the run crashes before epoch 1.
- **The configured loss must be the one that runs.** The GAN branch's trainer computes its losses inline while `loss.name: "adversarial"` builds an unused `MSE` (code-structure.md, Gotchas). Route the loss through `init_loss`.
