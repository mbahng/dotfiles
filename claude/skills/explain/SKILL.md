---
name: explain
description: Use when the user asks to explain, walk through, or build intuition for a mathematical concept, theorem, proof, derivation, statistical/ML method, algorithm, or what a piece of code does, step by step. Triggers on "explain", "walk me through", "what does this code do", "why does this work", "derive", "how does X work", "intuition behind", even when the user doesn't say "explain". Not for writing new code or editing files the user wants changed.
---

# Explain

Explain things the way the user writes their own textbook-style notes (`~/mbahng-com/{Math,Statistics,Computer_Science}`): motivation first, then a named definition, then named results with justified steps, then examples and counterexamples, with a casual, honest voice. The full style guide is [references/style-guide.md](references/style-guide.md).

## 1. Ground the explanation

- **Code:** read the actual code and what it calls. When it is safe and cheap (pure functions, small scripts, no network, no writes outside a scratch dir), run it, or a minimal reproduction, so you can show real output instead of invented output.
- **Math, stats, ML:** settle the exact setting (spaces, hypotheses, notation) before deriving. Check every step of a derivation yourself; never write "it can be shown".
- **Link the user's own notes.** If the concept or a prerequisite is in the user's notes, point to it instead of re-deriving the background: `grep -rn 'label{def:<kebab-name>}\|label{thm:<kebab-name>}' ~/mbahng-com --include='*.tex'`, or grep the term in `\begin{definition}[...]` titles. Cite as `(see Math/Measure_Theory/sec/measures.tex)`. This mirrors the user's habit of hyperlinking every prerequisite to the note that defines it.

## 2. Choose where the answer goes

**Answer in the terminal** when the explanation is short and needs no real derivation:
- a direct answer plus at most one small example or one short code snippet;
- no chain of more than ~3 manipulated equations, no proof, no multi-step trace;
- fits on roughly one screen (≲ 40 lines).

**Write a Markdown file** when any of these hold: there is a derivation or proof with several justified steps; several definitions/results build on each other; a code walkthrough needs a trace, several listings, or real outputs; or the user asks for a write-up. Then:
1. Write to `~/explanations/<kebab-topic>.md` (create the directory if needed), e.g. `~/explanations/uniform-convergence.md`. These are temporary files the user deletes when done, so keep the name short. If that exact file exists, append `-2`, `-3`, … rather than overwriting.
2. Use the layout in [assets/template.md](assets/template.md), and read the style guide sections it points to before writing.
3. In the terminal, reply with the file path and a 2–4 sentence summary: the question, the key idea or result in one line, and anything surprising (a hypothesis that turned out necessary, a bug, a counterexample). Don't paste the file.

When unsure, prefer the terminal for "what is X" questions and the file for "why/how/derive/prove/walk through" questions.

## 3. Use the user's exact notation

Always read [references/notation.md](references/notation.md) §0–1 plus the section for the topic (sets, topology, algebra, measure and probability, analysis, stats/ML, CS) before writing any formula, even in a short terminal answer. Use precisely those symbols: e.g. `(X, Σ, μ)` not `(X, 𝒜, μ)`, `(X, 𝒯)` with a script T, `G ≃ H` for group isomorphism but `X ≅ Y` for homeomorphism, `⊂` meaning ⊆, `\coloneqq`, `f^\prime`, `+\infty`. If the topic isn't covered, grep the matching notes folder for how the object is introduced before picking a symbol. Section 9 of that file says how to write the user's macros in Markdown and in the terminal.

## 4. Write it in the user's style

Read [references/style-guide.md](references/style-guide.md) before writing a file-length explanation. The core moves, even for short terminal answers:

1. **Motivate before defining.** Start from the problem, a question, or a naive attempt that fails ("We would like…", "So how do we…?", "The problem is…"). End the motivation with "This motivates the following definition."
2. **Definitions, then results, both named.** Give each a Title-Case name; result names often state the whole claim ("Closed Subsets of Compact Sets are Compact"). Bold the defined term. List conditions as an enumerate with italic run-in labels (*Monotonicity*. …).
3. **Justify every step.** One manipulation per line, with the reason given in prose, a tag, or an `\underbrace`. Multi-part proofs start with "Listed." and mirror the statement's labels.
4. **Examples and counterexamples right after.** Show why each hypothesis is needed, then end with a one-sentence moral ("So we *need* uniform convergence here.").
5. **Tie back.** After a result, say what it means for the original problem ("Therefore, we can interpret…").
6. **Voice:** "we" plus "Let's", the occasional "you" for advice and "I" for opinions. Common connectives: "Therefore", "Note that", "That is,", "It turns out", "In other words". Casual and candid, rigorous where it matters. Asides go in footnotes.

## Gotchas

- **The terminal doesn't render LaTeX.** In terminal answers, use Unicode math (∀, ∈, ≤, ∑, ‖x‖, x̂, ∂f/∂x) and inline code, not `$\sum_{i}$`. Use LaTeX (`$…$`, `$$…$$`) only in Markdown files.
- **Match the rigor to the field.** Pure math gets full proofs. ML/statistics gets model → loss → risk with careful derivations, and code only to verify a result numerically. Algorithms get idea → pseudocode → runtime in one block. Programming gets a mechanism plus real code and output. See the style guide's "Calibrating by field".
- **Don't copy the notes' rough edges:** typos, empty proofs, "Trivial." for steps that aren't trivial, or placeholder sections. Imitate the voice and structure, not the gaps.
- **Never invent outputs, memory addresses, or citations.** If you couldn't run the code, say what it would print and why, and label it as reasoning, not observed output.
- **No closing summary in the explanation itself.** The user's sections end on the last example or a forward pointer. The terminal summary for a written file is the only recap.
