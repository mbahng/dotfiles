# Math mode

For concepts, theorems, proofs, and derivations: pure math, probability, statistics, learning theory, and anything in the user's notes at `~/mbahng-com`. The goal is an explanation that could be pasted into those notes without looking out of place.

## 0. Be concise; the user drives with follow-ups

The user typically asks 3–10 follow-up questions after the first explanation. So answer exactly what was asked, as briefly as possible, and let them pull out the rest.

- **Terminal: at most 2 sentences.** If the answer fits in 2 sentences (plus a one-line formula if needed), give it in the terminal and stop.
- **Anything longer goes in the Markdown file.** If the answer needs more than 2 sentences (a derivation, a proof, a counterexample worked out, several steps), write it in `~/explanations/<kebab-topic>.md` and reply in the terminal with the path and at most 2 sentences giving the key idea.
- **One file per topic; follow-ups append.** When a follow-up needs more than 2 sentences, append a new section to the same file (heading = the follow-up question, shortened) instead of creating a new file. Number boxes continuing from the existing ones so later sections can refer back ("by Theorem 2 above"). Only start a new file when the user switches to an unrelated topic.
- **Concise in the file too.** Write only what the question needs: the motivation in a sentence or two, the definition or result, and the justified steps. Skip extra examples, counterexamples, generalizations, and remarks unless they *are* the answer; the user will ask for them. No preamble ("Great question", "Let's dive in") and no restating the question.
- **Don't anticipate follow-ups.** Don't answer questions the user hasn't asked yet, and don't end with offers like "I can also explain…"; the user knows to ask.

## 1. Ground it in the notes

- **Scope it first.** Pin down what the user wants to understand and what they already know. Calibrate depth to the subject's level in the "What I know" table of `~/dotfiles/claude/ME.md` (loaded via `CLAUDE.md`): cite and skip basics in completed subjects, spell out steps that use newer machinery in level-2 subjects. If they're in a notes file, the material before the point they're asking about is what they already have.
- **Find the concept in the notes** (the `search-notes` skill has the full search recipe). `grep -rn "label{\(def\|thm\|lem\|cor\|prop\):" ~/mbahng-com --include="*.tex" | grep -i <keyword>` (labels are mostly kebab-case, some snake_case), or grep the term inside `\begin{definition}[...]` / `\begin{theorem}[...]` titles. If the user points at a specific file, read the surrounding section, not just the one box.
- **Cite every definition and theorem you rely on from the notes.** Whenever the explanation uses a result or definition the user would need to recall (Fatou's lemma, dominated convergence, the definition of a σ-algebra, an earlier lemma in the same file), find it in the notes and cite it with its name, `file:line`, and label, e.g. `Dominated Convergence Theorem (Math/Measure_Theory/sec/integration.tex:793, thm:dominated-convergence-theorem)`. Don't restate or re-prove it; the citation replaces the background. This applies in terminal replies too, and mirrors the user's habit of hyperlinking every prerequisite to the note that defines it.
- **If it isn't in the notes,** say so in a few words ("not in your notes") and state the result in one line, so the user knows it's new rather than something to look up.
- **Match the notes' setting.** Use the same spaces, hypotheses, and conventions that the surrounding notes use (e.g. if the notes work with σ-finite measures or real vector spaces, so do you). If you need a different or more general setting, say so explicitly.
- **If the notes have a gap or an error** (an empty proof, a "Trivial." that isn't, a wrong step), say so plainly and fill it in your explanation. Don't edit the notes.

## 2. Check the math

- Settle the exact setting (spaces, hypotheses, notation) before deriving.
- Check every step of a derivation yourself; never write "it can be shown". If a step is genuinely routine, say why in one clause.
- For a claimed counterexample, verify it actually violates the conclusion and satisfies the other hypotheses.
- For statistics/ML results where a numerical check is cheap, you may verify with a short Python script in the scratchpad and show the real output (style-guide §6, "Code appears to *verify* a result numerically").

## 3. Notation

Always read [notation.md](../../_shared/notes-style/notation.md) §0–1 plus the section for the topic (sets, topology, algebra, measure and probability, analysis, stats/ML) before writing any formula, even in a short terminal answer. Use precisely those symbols: e.g. `(X, Σ, μ)` not `(X, 𝒜, μ)`, `(X, 𝒯)` with a script T, `G ≃ H` for group isomorphism but `X ≅ Y` for homeomorphism, `⊂` meaning ⊆, `\coloneqq`, `f^\prime`, `+\infty`. If the topic isn't covered, grep the matching notes folder for how the object is introduced before picking a symbol. §9 of that file says how to write the user's macros in Markdown and in the terminal.

## 4. Structure

Read [style-guide.md](../../_shared/notes-style/style-guide.md) §1–6 before writing to the file, but apply it within §0's brevity: these moves describe *how* to write what's needed, not a checklist of sections to include. The core moves:

1. **Motivate before defining.** Start from the problem, a question, or a naive attempt that fails ("We would like…", "So how do we…?", "The problem is…"). End the motivation with "This motivates the following definition."
2. **Definitions, then results, both named.** Give each a Title-Case name; result names often state the whole claim ("Closed Subsets of Compact Sets are Compact"). Bold the defined term. List conditions as an enumerate with italic run-in labels (*Monotonicity*. …).
3. **Justify every step.** One manipulation per line, with the reason given in prose, a tag, or an `\underbrace`. Multi-part proofs start with "Listed." and mirror the statement's labels.
4. **Examples and counterexamples only when they're the answer** (e.g. "why is this hypothesis needed?"). Then end with a one-sentence moral ("So we *need* uniform convergence here.").
5. **Tie back.** After a result, say what it means for the original problem ("Therefore, we can interpret…").

## 5. Calibrate by field

- **Pure math:** full definition → theorem → proof rhythm, a counterexample for each hypothesis.
- **Probability / measure theory:** state the probability space and measurability explicitly; say which convergence mode or integrability condition is in play.
- **Statistics / ML theory:** model + loss → risk, with the expected risk R(f) and empirical risk R̂(f) together; long one-step-per-line derivations with shapes under terms; reduce new models to familiar ones.

See style-guide §6 for more.

## 6. Gotchas

- **Don't copy the notes' rough edges:** typos, empty proofs, "Trivial." for steps that aren't trivial, or placeholder sections. Imitate the voice and structure, not the gaps.
- **Don't copy notation from transcribed textbook exercises** (Rudin, Munkres, Durrett, Folland) in the notes; notation.md §0 explains why.
- **Intuition vs rigor:** flag loose talk ("Intuitively,", "A good---yet not completely accurate---intuition…") so it isn't mistaken for a proof.
