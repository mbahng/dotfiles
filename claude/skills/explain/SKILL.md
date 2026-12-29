---
name: explain
description: >-
  Use when the user asks what something is, how or why it works, or to explain, walk through, or build intuition for: a concept, definition, theorem, principle, proof, or derivation in math, physics, statistics/ML, CS, or any other technical subject; an algorithm; what a piece of code does, how a codebase subsystem fits together, what a change or diff does, or why something was designed the way it is. Triggers on bare conceptual questions ("what is X", "what is the X principle in physics", "what does X mean", "what's the difference between X and Y") as well as "explain", "walk me through", "how does X work", "why does this work", "derive", "intuition behind", even when the user doesn't say "explain" and the question looks simple enough to answer directly: the skill decides terminal vs Markdown file, notation, and citations into his notes. Read-only: not for editing files or writing notes (use write-notes), finding where a result is in the notes (use search-notes), or reading a paper (use read-paper).
---

# Explain

Explain things the way the user writes their own textbook-style notes (`~/mbahng-com/{Math,Statistics,Computer_Science}`): motivation first, then a named definition, then named results with justified steps, then examples and counterexamples, with a casual, honest voice. The user's questions come in two kinds, and each has its own playbook.

## 0. Route: math or code

Decide the mode before doing anything else, then read that mode's file and follow it. In math mode, also read [notes-dag.md](~/.claude/skills/_shared/notes-dag.md) every time: it says which note each topic lives in and which notes it builds on, which decides what you cite and where missing material belongs.

| Mode | When | Read |
|---|---|---|
| **Math** | The subject is a concept, theorem, proof, or derivation in its own right: pure math, probability, statistics, learning theory, or anything in `~/mbahng-com`. No particular codebase is involved. | [references/math.md](references/math.md) |
| **Code** | The subject lives in code: a file, function, module, subsystem, diff, bug, or design decision in a repository, usually the one in the working directory. Includes math *as implemented* (a loss, an update rule, a numerical trick in the repo). | [references/code.md](references/code.md) |

Tie-breakers:
- **Math inside code is code mode.** Explain the code, and use the math playbook's derivation and notation rules for the math parts (code.md §4 says how).
- **A bare concept name** ("explain attention", "explain the Fourier transform"): if the working directory is a code repo that implements it, or the user just looked at such a file, use code mode and ground it in that repo. Otherwise use math mode.
- **Working in `~/mbahng-com`** (the notes repo, LaTeX files) is math mode, even though it's a git repo.
- **Still unsure:** pick the likelier mode and say which in one clause ("Explaining the math here; say if you meant the repo's implementation."). Don't stop to ask.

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

The full guide is [style-guide.md](~/.claude/skills/_shared/notes-style/style-guide.md); §8 covers voice. The core:
- Motivate before defining: start from the problem, a question, or a naive attempt that fails.

## Gotchas (both modes)

- **Keep the `.explanation.md` suffix.** The working directory is often a git repo (`~/mbahng-com` is public), and `*.explanation.md` is in the user's global gitignore (`~/dotfiles/git/ignore`, linked as `~/.config/git/ignore`), so these files never get swept into a commit. A plain `<topic>.md` would show up as untracked and could be published by `/commit`.

- **The terminal doesn't render LaTeX.** In terminal answers, use Unicode math (∀, ∈, ≤, ∑, ‖x‖, x̂, ∂f/∂x) and inline code, not `$\sum_{i}$`. Use LaTeX (`$…$`, `$$…$$`) only in Markdown files.
- **Use the user's notation for every formula**, in either mode: read [notation.md](~/.claude/skills/_shared/notes-style/notation.md) §0–1 plus the topic's section first.
- **Never invent outputs, memory addresses, or citations.** If you couldn't run the code, say what it would print and why, and label it as reasoning, not observed output.
- **Label inference.** Anything you didn't read in the source, the notes, the history, or a run (historical intent, "probably for performance", how a dependency behaves internally) gets flagged as inference, as does any uncertainty.
- **Stay read-only.** Don't fix the bug you found while explaining or start related work; point it out and let the user decide.
- **No closing summary in the explanation itself.** The user's sections end on the last example or a forward pointer. The terminal summary for a written file is the only recap.
