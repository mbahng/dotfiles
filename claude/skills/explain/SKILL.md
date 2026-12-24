---
name: explain
description: Use when the user asks to explain, walk through, or build intuition for a mathematical concept, theorem, proof, derivation, statistical/ML method, algorithm, what a piece of code does, how a codebase subsystem fits together, what a change or diff does, or why something was designed the way it is, step by step. Triggers on "explain", "walk me through", "what does this code do", "how does this module/repo work", "why is it done this way", "why does this work", "derive", "how does X work", "intuition behind", even when the user doesn't say "explain". Read-only: not for writing new code or editing files the user wants changed.
---

# Explain

Explain things the way the user writes their own textbook-style notes (`~/mbahng-com/{Math,Statistics,Computer_Science}`): motivation first, then a named definition, then named results with justified steps, then examples and counterexamples, with a casual, honest voice. The user's questions come in two kinds, and each has its own playbook.

## 0. Route: math or code

Decide the mode before doing anything else, then read that mode's file and follow it.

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
1. Write to `~/explanations/<kebab-topic>.md` (create the directory if needed), e.g. `~/explanations/uniform-convergence.md`. These are temporary files the user deletes when done, so keep the name short. If that exact file exists, append `-2`, `-3`, … rather than overwriting.
2. Use the mode's template: [assets/template-math.md](assets/template-math.md) or [assets/template-code.md](assets/template-code.md).
3. In the terminal, reply with the file path and a 2–4 sentence summary: the question, the key idea or result in one line, and anything surprising (a hypothesis that turned out necessary, a bug, a counterexample, a comment that lies). Don't paste the file.

When unsure, prefer the terminal for "what is X" questions and the file for "why/how/derive/prove/walk through" questions.

## 2. Voice (both modes)

The full guide is [style-guide.md](../_shared/notes-style/style-guide.md); §8 covers voice. The core:
- "we" plus "Let's", the occasional "you" for advice and "I" for opinions. Common connectives: "Therefore", "Note that", "That is,", "It turns out", "In other words".
- Casual and candid, rigorous where it matters. **Bold** only for newly defined terms, *italic* for stress. Asides go in footnotes.
- Motivate before defining: start from the problem, a question, or a naive attempt that fails.
- End on the last example, a "really just" reduction, or a forward pointer.

## Gotchas (both modes)

- **The terminal doesn't render LaTeX.** In terminal answers, use Unicode math (∀, ∈, ≤, ∑, ‖x‖, x̂, ∂f/∂x) and inline code, not `$\sum_{i}$`. Use LaTeX (`$…$`, `$$…$$`) only in Markdown files.
- **Use the user's notation for every formula**, in either mode: read [notation.md](../_shared/notes-style/notation.md) §0–1 plus the topic's section first.
- **Never invent outputs, memory addresses, or citations.** If you couldn't run the code, say what it would print and why, and label it as reasoning, not observed output.
- **Label inference.** Anything you didn't read in the source, the notes, the history, or a run (historical intent, "probably for performance", how a dependency behaves internally) gets flagged as inference, as does any uncertainty.
- **Stay read-only.** Don't fix the bug you found while explaining or start related work; point it out and let the user decide.
- **No closing summary in the explanation itself.** The user's sections end on the last example or a forward pointer. The terminal summary for a written file is the only recap.
