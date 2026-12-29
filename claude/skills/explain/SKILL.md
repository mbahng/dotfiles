---
name: explain
description: >-
  Explain things the way the user's notes do: in his notation, citing his notes at ~/mbahng-com for prerequisites. Use for a quick clarification of a concept, definition, theorem, proof, or derivation in math, physics, statistics/ML, CS, or another technical subject ("why does Vitali need a finite measure", "what is X", "X vs Y", "intuition behind X"); for learning a new topic over an extended back-and-forth ("teach me X", "I want to learn X", "from scratch"), or returning to one ("that paper again"); for reading a research paper (a PDF, an arXiv link, "summarize this paper", "is this paper relevant"); and for what code does, how a subsystem fits together, what a diff changes, or why it was designed that way. Use it even when the user doesn't say "explain" and the question looks simple enough to answer directly: the skill decides terminal vs Markdown file, notation, and citations. Read-only: not for writing notes (use write-notes) or locating a result in the notes (use search-notes).
---

# Explain

Explain things the way the user writes their own textbook-style notes (`~/mbahng-com/{Math,Statistics,Computer_Science}`): motivation first, then a named definition, then named results with justified steps, then examples and counterexamples, with a casual, honest voice. Questions are routed twice: math or code, and for math, a quick clarification or an extended study session.

## 0. Route

### Math or code

Decide the mode before doing anything else, then read that mode's file and follow it. In math mode, also read [knowledge-dag.md](~/.claude/skills/_shared/knowledge-dag.md) every time: it says which note each topic lives in and which notes it builds on, which decides what you cite and where missing material belongs.

| Mode | When | Read |
|---|---|---|
| **Math** | The subject is a concept, theorem, proof, or derivation in its own right: pure math, probability, statistics, learning theory, or anything in `~/mbahng-com`. No particular codebase is involved. | [references/math.md](references/math.md) |
| **Code** | The subject lives in code: a file, function, module, subsystem, diff, bug, or design decision in a repository, usually the one in the working directory. Includes math *as implemented* (a loss, an update rule, a numerical trick in the repo). | [references/code.md](references/code.md) |

Tie-breakers:
- **Math inside code is code mode.** Explain the code, and use the math playbook's derivation and notation rules for the math parts (code.md §4 says how).
- **A bare concept name** ("explain attention", "explain the Fourier transform"): if the working directory is a code repo that implements it, or the user just looked at such a file, use code mode and ground it in that repo. Otherwise use math mode.
- **Working in `~/mbahng-com`** (the notes repo, LaTeX files) is math mode, even though it's a git repo.
- **Still unsure:** pick the likelier mode and say which in one clause ("Explaining the math here; say if you meant the repo's implementation."). Don't stop to ask.

### Math: clarify or study

Decide this right after the first grep for the topic, then also read that mode's file.

| Mode | When | Read |
|---|---|---|
| **Clarify** | A question about one facet of a topic whose own box is already in the notes: a hypothesis, a proof step, a contrast, a definition he half-remembers ("why does Vitali need μ(X) < +∞?"). One answer, maybe a follow-up or two. | [references/clarify.md](references/clarify.md) |
| **Study** | Learning a topic that isn't in the notes, expected to run over many follow-ups ("teach me the principle of least action"). Also returning to one (he points at a `<topic>.explanation.md` with a study header, or refers back to a topic or paper he studied; study.md §4 finds the file), and any paper he shares or asks about (study.md §6). | [references/study.md](references/study.md) |

The test is observable: grep for the topic's own box ([notes.md](~/.claude/skills/_shared/notes.md) §"Finding a box"). Found → clarify. Not found, the user says "teach me", "learn", "from scratch", or the source is a paper → study. Unsure → clarify, and switch to study when a follow-up shows he's building the topic from the ground up (study.md §5 says how to switch mid-file). Code mode has no study mode.

## 1. Choose where the answer goes

**Math mode has stricter rules** (math.md §0): terminal replies are at most 2 sentences, anything longer goes in the topic's Markdown file, and follow-ups append to that same file. The rules below apply to code mode.

**Answer in the terminal** when the explanation is short and needs no real derivation:
- a direct answer plus at most one small example or one short code snippet;
- no chain of more than ~3 manipulated equations, no proof, no multi-step trace;
- fits on roughly one screen (≲ 40 lines).

In the terminal, the first sentence or two should already answer the question for the user's actual case; the motivation and example follow. Give the smallest complete answer and offer the next level of depth ("I can trace the error path too") instead of front-loading it.

**Write a Markdown file** when any of these hold: there is a derivation or proof with several justified steps; several definitions/results build on each other; a code walkthrough needs a trace, a diagram, several listings, or real outputs; or the user asks for a write-up. Then:
1. Write to `<kebab-topic>.explanation.md` in the session's primary working directory (the directory Claude Code was started in, not wherever the Bash tool last `cd`'d), e.g. `uniform-convergence.explanation.md`, and give the user its absolute path. These are temporary files the user deletes when done, so keep the name short. If that exact file exists, append `-2`, `-3`, … before `.explanation.md` rather than overwriting.
2. Use the mode's template: [assets/template-math.md](assets/template-math.md) or [assets/template-code.md](assets/template-code.md).
3. In the terminal, reply with the file path and a 2–4 sentence summary: the question, the key idea or result in one line, and anything surprising (a hypothesis that turned out necessary, a bug, a counterexample, a comment that lies). Don't paste the file.

When unsure, prefer the terminal for "what is X" questions and the file for "why/how/derive/prove/walk through" questions.

## 2. Voice (both modes)

The full guide is [style.md](~/.claude/skills/_shared/style.md); §8 covers voice. The core:
- Motivate before defining: start from the problem, a question, or a naive attempt that fails.

## Gotchas (both modes)

- **Keep the `.explanation.md` suffix.** The working directory is often a git repo (`~/mbahng-com` is public), and `*.explanation.md` is in the user's global gitignore (`~/dotfiles/git/ignore`, linked as `~/.config/git/ignore`), so these files never get swept into a commit. A plain `<topic>.md` would show up as untracked and could be published by `/commit`.

- **The terminal doesn't render LaTeX.** In terminal answers, use Unicode math (∀, ∈, ≤, ∑, ‖x‖, x̂, ∂f/∂x) and inline code, not `$\sum_{i}$`. Use LaTeX (`$…$`, `$$…$$`) only in Markdown files.
- **Use the user's notation for every formula**, in either mode: read [notation.md](~/.claude/skills/_shared/notation.md) §0–1 plus the topic's section first.
- **Never invent outputs, memory addresses, or citations.** If you couldn't run the code, say what it would print and why, and label it as reasoning, not observed output.
- **Label inference.** Anything you didn't read in the source, the notes, the history, or a run (historical intent, "probably for performance", how a dependency behaves internally) gets flagged as inference, as does any uncertainty.
- **Stay read-only.** Don't fix the bug you found while explaining or start related work; point it out and let the user decide.
- **No closing summary in the explanation itself.** The user's sections end on the last example or a forward pointer. The terminal summary for a written file is the only recap.
