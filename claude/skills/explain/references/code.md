# Code mode

For code in a repository: a file, function, module, subsystem, diff, bug, or design decision, usually in the repo in the working directory, sometimes with math implemented inside it. The goal is that the user can find his way around the code afterwards and rerun what you explained, not just that he followed one explanation.

**Two scales:**
- **A question about one piece** (a function, a bug, a diff, "why is it like this?"): the smallest complete answer, in the terminal when it's short (SKILL.md §1). §4 (math first) and `file:line` citations still apply. Skip the graph.
- **A walkthrough of a codebase or subsystem** ("explain this repo", "how does training work here", "walk me through the pipeline"): everything below, in a file from [template-code.md](../assets/template-code.md).

**The user's priorities for a walkthrough, in order:**
1. **A clean module graph:** the directed graph of modules and what flows between them, as simple as a good README diagram. The structure he aims for is written down in [code-structure.md](~/.claude/skills/_shared/code-structure.md); measure the code against it. His `ripe` repo is the model: Dataset → Model → Loss → Optimizer inside a Trainer, then Trainer → Metrics → Logger, six boxes. If the code is cleanly modular the graph should make that obvious; if it isn't, the graph should show where.
2. **Replicable over complicated:** he should be able to rerun what you explain: the command, the config, the keys each module reads, what lands on disk.
3. **Chronological:** readable top to bottom in the order the program runs.
4. **Math as math:** code that computes a math function is stated as in his notes first, then mapped to code (§4).
5. **Details tracked:** every implementation specific that would bite someone reproducing or modifying it (§5).

## 1. Orient

- **Find the entry point and what drives it:** the script or CLI (`main.py`, the command in the README), the config it reads, and the factory functions it calls (`init_dataset`, `init_model`, …). Read the README and any `CLAUDE.md` first; they often state the intended structure.
- **Pick one concrete run** to follow throughout: a real config file in the repo (ideally the one the user uses), so every shape and value in the explanation is concrete rather than generic.
- **Big repos:** when grounding means reading across many files, spawn the `Explore` agent with the question, the entry point, and what to return: each module with its entry function (`file:line`), the order the entry point calls them, the config keys each reads, and anything surprising. Then read the key files yourself; you need the real code for listings.

## 2. Draw the module graph

- **Nodes are modules at the granularity the repo itself uses**: its packages or factories (dataset, model, loss, optimizer, trainer, logger), not classes or functions. Aim for 4–8. Show ownership by nesting (the Trainer box contains the four it orchestrates). Utilities, configs, and helpers are not nodes.
- **Edges are what flows, labeled with its type and shape:** `batch {x: (B,3,224,224), y: (B,)}`, `logits (B,K)`, `scalar loss`, `∇θ / step()`, `metrics dict`.
- **Draw it in ASCII** (it renders in the terminal, in Markdown, and in his editor), shaped like the template's. Under it, one line per node: the module, its entry function (`file:line`), and the config section it reads.
- **Build it from the code, not the README.** If the repo has a diagram, match its layout and then say where the code departs from it: an edge the diagram doesn't show (the logger reaching into the model), a module that bypasses its factory, two modules that share state.

## 3. Walk it chronologically

One section per stage, in the order the run first reaches it. For a training repo that's typically: running it (the command and config) → config loading → construction of each module in the order the entry point builds them → the sanity pass before training, if any → one training step (batch → forward → loss → backward → step) → evaluation, metrics, logging → the final test pass → what's on disk. Each section has:

- **Contract:** input → output, with types and shapes, and the config keys it reads, quoted from the real config file you're following.
- **Code:** the real lines, trimmed with `…`, with `file:line`, then numbered commentary.
- **Math**, when the stage computes a math function: §4.
- **Details:** the implementation specifics that occur at this stage (§5).

A reader should be able to stop at any section and know exactly where execution is.

## 4. Math inside the code

When code implements math (a model's forward pass, a loss, a metric, an update rule, a numerical-stability trick), present it the way his notes would, *then* the code:

1. **The math first, as in his notes:** a named Definition or Theorem box in his notation (math.md §3–4; [notation.md](~/.claude/skills/_shared/notation.md) §0–1 plus usually §7 stats/ML or §8 CS), derived with every step justified and shapes under terms. If his notes cover the underlying concept, cite the box ([notes.md](~/.claude/skills/_shared/notes.md)) instead of re-deriving it.
2. **Then the code that computes it:** the real snippet, and a small table mapping each symbol to its variable, shape and dtype, and `file:line` (`W_Q` ↔ `self.q_proj.weight`, `(d_model, d_k)`, `model/attn.py:42`).
3. **Where the code departs from the formula** and why: log-space computation, a different reduction (sum vs mean), fused kernels, a normalization convention, an approximation, batching. These departures are usually what he actually needs to know, and each is also a §5 detail.
4. **Verify numerically when cheap:** a few lines comparing the repo's function against a naive implementation of the formula, with real output.

## 5. Implementation details

Keep track of every specific that would change a result or break a rerun, each with its consequence and `file:line`. Typical ones:
- reductions (`reduction='sum'` couples the learning rate to the batch size) and loss scaling;
- coupled config fields nothing validates (`dataset.shape` ↔ `model.in_size`; a class-count filter ↔ `num_classes`);
- shape and layout conventions (channels-first, flattening inside `forward`, the keys of a collated batch dict);
- device and dtype placement, seeding and nondeterminism;
- what's checkpointed, when, and how resuming picks it up;
- order dependencies (an eval pass that must run before the logger's first save);
- defaults in code that differ from the config, and silent fallbacks.

Put each in the section where it occurs, then collect them all in the closing **Details to keep track of** table (detail · consequence · `file:line`). That table is an index he comes back to, not a recap.

## 6. "Why is it like this?"

Look for the recorded reason before offering one:
- `git log -L <start>,<end>:<file>` or `git blame` on the relevant lines, then `git show` the commits that introduced them;
- PRs and issues (`gh pr view <n>`, `gh pr list --search`, `gh issue view <n>`), linked design docs, code comments;
- tests, which often encode the edge case the design exists for.

Keep recorded reasons and your own inference visibly apart ("The commit message says…" vs "My guess is…, because…"). If there's no record, say that before guessing.

## Gotchas

- **Trim listings, don't paraphrase them.** Show the real lines (with `…` for elisions) rather than pseudo-code that looks like the repo but isn't.
- **Run it when safe and cheap** (pure functions, small scripts, existing tests, no network, no writes outside the scratchpad) so outputs are real; otherwise label outputs as reasoning, not observation.
- **Current vs intended behavior.** When a comment, docstring, README, or name disagrees with the code, say so and say which one you're describing.
- **Don't explain the framework** (PyTorch, wandb, Slurm) unless the question is about it; explain what *this repo* does with it.
- **Versions matter.** If behavior depends on a dependency's version, check the lockfile or installed version before explaining it.
- **A diff or change:** explain what behavior it changes and why, comparing before and after on a concrete input, not which lines moved.
