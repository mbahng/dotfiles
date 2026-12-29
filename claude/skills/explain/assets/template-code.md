# <Repo or subsystem>

<!--
Layout for a codebase or subsystem walkthrough (code.md). Delete these comments. Sections run in the order the program executes. Cite `path/to/file.py:42` for every claim about the code. Listings are real code, trimmed with `…`, never paraphrased. Math: $…$ inline, $$…$$ display, in the user's notation. Footnotes: [^1].
-->

<1–2 paragraphs: what this code does, the question this answers, and the concrete run followed throughout (the config file).>

## Module graph

```
┌──────────────────────────── Trainer ────────────────────────────┐
│                                                                 │
│  Dataset ──batch {x, y}──▶ Model ──logits (B,K)──▶ Loss         │
│     │                        ▲                       │          │
│     └──────── y ─────────────┼──────────────────────▶│          │
│                              │                  scalar loss     │
│                         step()│                      ▼          │
│                              └───────────────── Optimizer       │
└────────────────────────────────┬────────────────────────────────┘
                                 │ metrics dict
                                 ▼
                            Metrics ──▶ Logger ──▶ saved/<run>/
```

| Module | Entry | Reads config |
|---|---|---|
| Dataset | `init_dataset` (`src/dataset/__init__.py:<line>`) | `run.dataset` |
| … | … | … |

<Where the code departs from the README's diagram, if it has one. Omit if it doesn't.>

## 0. Running it

```bash
<exact command>
```

<The config file followed throughout, and the handful of keys that matter.>

## 1. <Stage, e.g. Loading the config> (`path/to/file.py`)

**Contract.** <input> → <output>, with types and shapes. Reads `<config.keys>`:
```yaml
<the real lines from the config file>
```

**Code** (`path/to/file.py:40-58`)
```python
<real lines, trimmed with …>
```
1. In line 42, …

**Details.**
- <specific> → <consequence> (`file:line`)

## 2. <Next stage, e.g. Building the model>

<Same shape. When the stage computes a math function, put the math first:>

> **Definition 3 (<Name>).** Let … Then
> $$ <formula in the user's notation> $$

<Derivation with justified steps, shapes under terms; cite his notes for the underlying concept.>

**Code that computes it** (`path:lines`)
```python
<real lines>
```

| Symbol | Code | Shape | Where |
|---|---|---|---|
| $W$ | `self.fc.weight` | `(K, d)` | `src/model/mlp.py:<line>` |

<Where the code departs from the formula, and why.>

## N. What lands on disk

```
saved/<run>/
  cfg.yml
  0000/  …
```

<How to resume or rerun.>

## Details to keep track of

| Detail | Consequence | Where |
|---|---|---|
| <e.g. loss reduces by sum> | <lr range valid only at this batch size> | `src/loss/loss.py:<line>` |

## Why it's built this way

<Only if asked or if a design choice is the point. Recorded reasons first, each with its source; then inference, labeled as such.>

[^1]: <Aside, caveat, version dependence, or source.>
