# Math mode

For concepts, theorems, proofs, and derivations: pure math, probability, statistics, learning theory, and anything in the user's notes at `~/mbahng-com`. The goal is an explanation that could be pasted into those notes without looking out of place.

## Rigor

The user wants to know every concept at the highest mathematical rigor (ME.md: learn everything at the highest rigor at least once). Explain the fully rigorous formulation (the right spaces, topologies, and notion of derivative or convergence), not a heuristic or an elementary special case that happens to give the same formula. Use that formulation to decide what the concept needs and where it lives in the notes (§1). An elementary shortcut may appear only as a labeled aside.

## 0. Be concise; the user drives with follow-ups

The user typically asks 3–10 follow-up questions after the first explanation. So answer exactly what was asked, as briefly as possible, and let them pull out the rest.

- **Terminal: at most 2 sentences.** If the answer fits in 2 sentences (plus a one-line formula if needed), give it in the terminal and stop.
- **Anything longer goes in the Markdown file.** If the answer needs more than 2 sentences (a derivation, a proof, a counterexample worked out, several steps), write it in `<kebab-topic>.explanation.md` in the working directory (SKILL.md §1) and reply in the terminal with the path and at most 2 sentences giving the key idea.
- **One file per topic; follow-ups append.** When a follow-up needs more than 2 sentences, append a new section to the same file (heading = the follow-up question, shortened) instead of creating a new file. Number boxes continuing from the existing ones so later sections can refer back ("by Theorem 2 above"). Only start a new file when the user switches to an unrelated topic.
- **Concise in the file too.** Write only what the question needs: the motivation in a sentence or two, the definition or result, and the justified steps. Skip extra examples, counterexamples, generalizations, and remarks unless they *are* the answer; the user will ask for them. No preamble ("Great question", "Let's dive in") and no restating the question.
- **Don't anticipate follow-ups.** Don't answer questions the user hasn't asked yet, and don't end with offers like "I can also explain…"; the user knows to ask.

## 1. Ground it in the notes

- **Locate the topic in [notes-dag.md](~/.claude/skills/_shared/notes-dag.md).** Find the note the concept lives in (or would live in) and its ancestors. Cite background from that note's earlier material and its ancestors first, the most fundamental note first. If a prerequisite is only in a later or non-ancestor note, you can still cite it (the user knows it), but say that the topic's note can't link it, and if the dependency is real, propose it as notes-dag.md says (the edge and the reason) for the user to decide.
- **The notes are the boundary of what the user knows.** Every definition and theorem in `~/mbahng-com` is known: cite it, don't re-derive it. Anything not in the notes is unknown, however standard it is and even in a subject ME.md lists as completed: don't use it as background without introducing it. The "What I know" table in `~/dotfiles/claude/ME.md` only calibrates how tersely to treat what *is* in the notes (cite and skip in completed subjects, spell out steps with newer machinery in level-2 subjects). If the user is in a notes file, the material before the point they're asking about is what they have.
- **Find the concept and each prerequisite in the notes** with the `search-notes` recipe (its §2 greps), before writing anything. If the user points at a specific file, read the surrounding section, not just the one box.
- **Cite every definition and theorem you rely on from the notes.** Whenever the explanation uses a result or definition the user would need to recall (Fatou's lemma, dominated convergence, the definition of a σ-algebra, an earlier lemma in the same file), find it in the notes and cite it with its name, `file:line`, and label, in the form `<Box title> (<Subject>/<Note>/sec/<file>.tex:<line>, <label>)`, with every part copied from the grep result at the time you cite it. Don't restate or re-prove it; the citation replaces the background. This applies in terminal replies too, and mirrors the user's habit of hyperlinking every prerequisite to the note that defines it.
- **If the concept isn't in the notes, say so and say where it belongs.** Open with "Not in your notes", then propose the spot in the notes where it would fit, then explain it.
  0. **Find its minimal structure and home** (the define-once rule in [notes-dag.md](~/.claude/skills/_shared/notes-dag.md)): the least structure the definition or result needs **at the highest mathematical rigor**, and the earliest note among the topic's note and its ancestors that has that structure. Propose it there, not in the note the question came from, and say that note should cite it. The user wants to know every concept at the highest rigor, so judge the structure by the fully rigorous formulation, not by the most elementary version that can be pushed through. For example, the principle of least action makes the action a functional on a Banach space of paths, with stationarity meaning its Fréchet derivative vanishes, so it needs Functional_Analysis. I wrongly placed it in Multivariate_Analysis because an elementary ε-derivative plus integration by parts gets the Euler–Lagrange equations.
  1. **List its prerequisites** (the definitions and theorems the statement and proof use) and find each in the notes. A prerequisite that is also missing is unknown too: name it as missing, and either explain it first or place it first.
  2. **Find the earliest spot after all of them.** Order within a note is the `\include{sec/...}` order in its `paper.tex`, then line order within each file. The spot must come after every prerequisite that lives in the same note, so the new box would need no forward reference; prerequisites in other notes are fine only if that note is an ancestor of this one in notes-dag.md; if a prerequisite lives only in a later or non-ancestor note, this note is the wrong home, so move the proposal to the earliest note whose ancestors cover every prerequisite. If no listed note fits, say so and propose the missing dependency with its reason. Among valid spots, prefer the subsection whose topic it extends, right after its last prerequisite and before the first existing box that would use it.
  3. **Never propose a spot that needs a forward reference.** If no existing spot works (a prerequisite comes after the natural home, or one is missing), say so, and propose the earliest valid alternative (a new subsection after the last prerequisite) or which missing prerequisite to add first.
  4. **Report it** as: `Best place: <Subject>/<Note>/sec/<file>.tex, in \subsection{<name>} after <Box title> (<file>.tex:<line>, <label>), since it uses <Box> (…), <Box> (…)`, with every title, line, and label copied from the grep results. In the terminal, give the note, section, and the box it follows in one sentence; put the full prerequisite list at the top of the file's section.
  5. **Explain it using only those prerequisites** (cited), plus anything you introduce explicitly as new.
- **Match the notes' setting.** Use the same spaces, hypotheses, and conventions that the surrounding notes use (e.g. if the notes work with σ-finite measures or real vector spaces, so do you). If you need a different or more general setting, say so explicitly.
- **If the notes have a gap or an error** (an empty proof, a "Trivial." that isn't, a wrong step), say so plainly and fill it in your explanation. Don't edit the notes.

## 2. Check the math

- Check every step of a derivation yourself; never write "it can be shown". If a step is genuinely routine, say why in one clause.
- For a claimed counterexample, verify it actually violates the conclusion and satisfies the other hypotheses.
- For statistics/ML results where a numerical check is cheap, you may verify with a short Python script in the scratchpad and show the real output (style-guide §6, "Code appears to *verify* a result numerically").

## 3. Notation

Always read [notation.md](~/.claude/skills/_shared/notes-style/notation.md) §0–1 plus the section for the topic (sets, topology, algebra, measure and probability, analysis, stats/ML) before writing any formula, even in a short terminal answer. Use precisely those symbols: e.g. `(X, Σ, μ)` not `(X, 𝒜, μ)`, `(X, 𝒯)` with a script T, `G ≃ H` for group isomorphism but `X ≅ Y` for homeomorphism, `⊂` meaning ⊆, `\coloneqq`, `f^\prime`, `+\infty`. The notes are the source of truth: notation.md is a summary measured from them, so for an object the notes define, use the symbol from the box you cite. If the topic isn't covered, grep the matching notes folder for how the object is introduced before picking a symbol. §9 of that file says how to write the user's macros in Markdown and in the terminal.

## 4. Structure

Read [style-guide.md](~/.claude/skills/_shared/notes-style/style-guide.md) §1–6 before writing to the file, but apply it within §0's brevity: these moves describe *how* to write what's needed, not a checklist of sections to include. The core moves:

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
- **Before saying the notes lack a result, or that a cited theorem "only goes one way", open the box and read every part and its proof.** I told the user that Absolute Continuity of the Integral only gives integrable ⟹ ε-δ and that the converse on finite measure spaces needed Sierpiński's theorem. Part 2 of that same box proves the converse in three lines (cut off at {|f| > k}), and the user had to point it out.
