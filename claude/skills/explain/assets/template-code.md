# <Topic>

<!--
Layout for a written code explanation. Delete these comments. Keep only the sections the topic needs. Cite `path/to/file.py:42` for every claim about the code. Listings are real code, trimmed with `…`, never paraphrased. Math: $…$ inline, $$…$$ display, in the user's notation. Footnotes: [^1].
-->

<Opening prose, 1–3 paragraphs: what this code is for, what would go wrong without it, and the question this answers. Name the user's actual case (the input, command, or bug they asked about). If the user's notes cover the underlying concept, point to them.>

## Overview

```
 <entrypoint>  ──(request / batch / event)──▶  <component A>  ──▶  <component B>
                                                    │
                                                    ▼
                                              <state / output>
```

<One sentence per box: which module owns it (`path/`), and what it hands to the next.>

## Walking the path

<!-- One subsection per component, in the order the data flows. Add one concept per step. -->

### 1. <Component A> (`path/to/a.py`)

**Code** (`path/to/a.py:40-58`)
```python
def handle(req):
  …
  batch = collate(req.items)   # groups items by length to cut padding
  return model(batch)
```

1. In line 42, … 
2. …

**Output** (real run, or labeled as reasoning if not run)
```
>>> handle(example)
…
```

### 2. <Component B> (`path/to/b.py`)

…

<!-- Math inside the code: state the formula in the user's notation, derive it with justified steps, then map symbols to code. -->

## The math

$$ <formula> $$

| Symbol | Code | Shape | Where |
|---|---|---|---|
| $W_Q$ | `self.q_proj.weight` | `(d_model, d_k)` | `model/attn.py:42` |

<Where the code departs from the formula and why: log-space, fusion, a different normalization, an approximation.>

## Why it's built this way

<Recorded reasons first, each with its source (commit sha, PR number, doc). Then inference, labeled as such. Rejected alternatives if recorded.>

## Common trap

<The bug or misreading this code invites: what happens, why, and the correct mental model. Omit if there isn't one.>

<"Really just" reduction in one sentence. No summary section.>

[^1]: <Aside, caveat, version dependence, or source.>
