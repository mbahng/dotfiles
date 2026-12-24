# Code mode

For code: a file, function, module, subsystem, diff, bug, or design decision in a repository, usually a large one the user is actively working in, sometimes with math implemented inside it. The goal is that the user can find their way around the code afterwards, not just that they followed one explanation.

## 1. Scope and orient

- **Scope it first.** Pin down what the user wants to understand (one function? a whole request path? why a design choice was made?) and what they already know. Pick the few concepts the answer needs and leave the rest out.
- **Read the repo's own guidance** before the code: `CLAUDE.md`, README, `docs/`, architecture notes, and the comments at the top of the relevant modules.
- **Find the entrypoint** for the behavior in question (CLI command, API handler, training script, `main`, test that exercises it) and start from there rather than from the deepest helper.
- **Big investigations:** when grounding means reading across many files or a long history, hand the read-only research to a subagent (Explore) with the question, the scope, and what to report (owning modules, the call path with `file:line`, anything surprising). Then write the explanation yourself from its findings. For a single file or function, just read it directly.

## 2. Trace the behavior

- **Follow one concrete path** from input, through the decisions that matter (branches, config flags, dispatch, caching), to the observable output. Pick a realistic input, ideally the user's actual case.
- **Name the owners.** Say which module owns each part and how the parts talk to each other (calls, events, shared state, files on disk). Cite `file:line` for every claim about the code.
- **Run it when safe and cheap** (pure functions, small scripts, existing tests, no network, no writes outside the scratchpad), or build a minimal reproduction, so you can show real output. Running an existing test that covers the path is often the cheapest way to show real behavior.
- **For a diff or change:** explain what behavior it changes and why, not which lines moved. Compare before and after on a concrete input.
- **Current vs intended behavior.** When a comment, docstring, doc, or name disagrees with what the code does, say so and say which one you're describing.

## 3. "Why is it like this?"

Look for the recorded reason before offering one:
- `git log -L <start>,<end>:<file>` or `git blame` on the relevant lines, then `git show` the commits that introduced them;
- PRs and issues (`gh pr view <n>`, `gh pr list --search`, `gh issue view <n>`), linked design docs, ADRs, code comments;
- tests, which often encode the edge case the design exists for.

Keep recorded reasons and your own inference visibly apart ("The commit message says…" vs "My guess is…, because…"). If there's no record, say that before guessing.

## 4. Math inside the code

When the code implements math (a loss, an estimator, an update rule, a numerical-stability trick):
1. **State the math first**, in the user's notation: read [notation.md](../../_shared/notes-style/notation.md) §0–1 plus the topic's section (usually §7 stats/ML or §8 CS). Derive it with the math-mode rules ([math.md](math.md) §2 and §4.3): every step justified, shapes under terms.
2. **Map symbols to code** with a small table: symbol, variable name, shape/dtype, `file:line`. E.g. `W_Q` ↔ `self.q_proj.weight`, `(d_model, d_k)`, `model/attn.py:42`.
3. **Point out where the code departs from the textbook formula** and why: log-space computation, fused kernels, a different normalization convention, an approximation, batching. These departures are usually what the user actually needs to understand.
4. **Verify numerically when cheap:** a few lines comparing the repo's function against a naive implementation of the formula, with real output.
5. If the user's notes cover the underlying concept, link them (`(see Computer_Science/…/sec/….tex)`) instead of re-deriving the background.

## 5. Structure

Read [style-guide.md](../../_shared/notes-style/style-guide.md) §6 ("Programming / systems") and §7 before writing a file-length explanation. The shape:

1. **Motivation:** what problem this code solves, or what would go wrong without it.
2. **Overview diagram** for anything spanning more than two components: a small ASCII diagram of the components and what passes between them (works in both the terminal and Markdown).
3. **Walk the path** one component at a time, adding one concept per step rather than presenting the whole flow at once. Real code listings (trimmed, with `file:line`), real output, numbered commentary after each listing.
4. **Design decisions and tradeoffs:** the "why" from §3, and the alternatives that were rejected if recorded.
5. **Common trap:** the bug or misreading this code invites, if there is one.
6. **"Really just" reduction:** what the whole thing amounts to in one sentence ("So the scheduler is really just a priority queue keyed on deadline.").

## 6. Gotchas

- **Trim listings, don't paraphrase them.** Show the real lines (with `…` for elisions) rather than rewritten pseudo-code that looks like the repo but isn't.
- **Don't explain the framework** (PyTorch, React, Django) unless the user's question is about it; focus on what *this repo* does with it.
- **Versions matter.** If behavior depends on a dependency's version, check the lockfile or installed version before explaining it.
- **Stay read-only,** even if you spot a bug: point it out with `file:line` and let the user decide.
