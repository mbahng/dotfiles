---
name: search-notes
description: >-
  Find the definitions, theorems, and derivations in the user's personal notes (~/mbahng-com) that are relevant to what he's working on, from any repository. Use when the user asks "is this in my notes?", "where in my notes do I define/prove X?", "what do my notes say about X", "find the theorem I need for this", "what results from my notes apply here", "remind me of the derivation of X", or wants the math behind the current project mapped to his notes. Use it even for a quick lookup of one definition or theorem, since it reports the exact label and every note that covers it. Also use proactively inside other tasks when a result from the notes would justify or explain a step (cite it instead of re-deriving).
---

# Search notes

The user's notes at `~/mbahng-com` are his personal Wikipedia: every subject learned at the highest rigor once, with full derivations. When he works in any repo, the math he needs is usually already there. This skill finds it and points him to the exact box, so he can recall the derivation in his own words and notation.

## Layout of the notes

- Each note is `<Subject>/<Note>/paper.tex`, with sections in `<Subject>/<Note>/sec/*.tex`. Subjects with real content: `Math`, `Statistics` (including ML), `Computer_Science`, and smaller ones (`Economics`, `Physics`, …).
- Boxes are `\begin{definition}[Title]`, `\begin{theorem}[Title]` (also `lemma`, `corollary`, `proposition`), `\begin{example}[Title]`, each followed by `\label{def:…}`, `\label{thm:…}`, `\label{ex:…}` on the next line. Labels are mostly kebab-case derived from the title.
- Section structure is `\section`/`\subsection`/`\subsubsection`, so the headings around a box tell you its context.
- There are ~4,700 named definition/theorem boxes; grep over all of them is instant, so no index is needed.

## 1. Work out what to look for

- **Start from the DAG.** Read [notes-dag.md](~/.claude/skills/_shared/notes-dag.md) every time: it says which note is the home of each subject and which notes build on which. Work out the **citing note**: the note the user is in or writing (`~/mbahng-com/<Subject>/<Note>`), the note a project's math belongs to, or, for a standalone question, the note where the topic lives. Its ancestors are where citable results are; search those first, then everything else.
- **A direct question** ("do my notes have Hoeffding?"): the search terms are the name, its synonyms, and the key objects (`Hoeffding`, `concentration`, `subgaussian`, `bounded random variables`).
- **The current project** ("what from my notes is relevant here?"): read the project's entrypoints and the files the user is working in, and list the mathematical ingredients: models, losses, estimators, optimizers, inequalities, decompositions, algorithms, data structures. Read `README`/docs or the paper the repo implements if there is one. Turn each ingredient into search terms. Keep the list focused on what the code actually uses.
- Think in the notes' vocabulary: they name results by their usual name or by the claim in Title Case ("Closed Subsets of Compact Sets are Compact"), and use the user's notation (see `~/.claude/skills/_shared/notes-style/notation.md`).

## 2. Search

Run from anywhere; all paths are absolute.

```bash
ng() { grep -rn --include='*.tex' --exclude-dir=node_modules "$@" ~/mbahng-com; }   # not g: the user's zsh aliases g to git
# named boxes whose title matches (case-insensitive), with file:line
ng -iE '\\begin\{(definition|theorem|lemma|corollary|proposition|example)\}\[[^]]*(hoeffding|concentration)[^]]*\]'
# labels matching
ng 'label{\(def\|thm\|ex\):[^}]*hoeffding'
# section headings, for where a topic is developed
ng -E '\\(sub)*section\{[^}]*[Cc]oncentration'
# fallback: the term anywhere in the text (noisier)
ng -li 'subgaussian'
```

- Try synonyms and both spellings (`Kullback-Leibler`/`KL divergence`, `ELBO`/`evidence lower bound`, `nondecreasing` won't appear: the notes say `increasing`). Hyphenation varies too (the notes write `subgaussian`, not `sub-Gaussian`), so try with and without hyphens.
- **Classify every hit by the DAG:** citable (earlier in the citing note, or in one of its ancestors) or forward (a later or non-ancestor note). Recommend only citable hits for use in a note; a result found only forward is effectively missing for that note. If the citing note really needs it, say so explicitly and propose the dependency with its reason (notes-dag.md); the user decides whether to add it.
- When a hit looks right, **read the box and its surroundings** (`sed -n '<line-5>,<line+40>p' <file>`) to confirm it's the same result under the same hypotheses, not a look-alike. Note the setting (finite vs general measure space, ℝⁿ vs Hilbert space, iid vs dependent).

## 3. Report

Concise, grouped by topic, most relevant first; within a topic, order hits along notes-dag.md, most fundamental note first. For each result:

```
- <Box title>: <Subject>/<Note>/sec/<file>.tex:<line> (<label>) [citable | forward from <citing note>]. <Why it's relevant>; used in `<code file>:<line>` <for what>.
```

When the same concept is defined in more than one note, recommend the most general one at its minimal structure, in the earliest note (the define-once rule in [notes-dag.md](~/.claude/skills/_shared/notes-dag.md)), and point out the restatements in later notes, since the user wants each thing defined once.

Drop the bracket when there's no citing note (a question from outside the notes with no note to cite from), but still order by the DAG.

- Name, `file:line`, label, and one line on why it's relevant (which part of the project or question it matches). For project-wide searches, map each result to the code location that uses it.
- **Mismatches matter:** if the notes' version has stronger hypotheses than the project satisfies (e.g. the notes prove it for bounded variables, the code applies it to sub-Gaussian ones), say so.
- **Gaps matter too:** list ingredients the project uses that are *not* in the notes, briefly ("not in your notes: Bernstein's inequality"). These are candidates for future notes; don't write them unless asked (in `~/mbahng-com`, `write-notes` does that).
- Don't restate or re-derive what the notes contain; the point is to send the user to his own derivation. If he asks for the derivation, read it from the notes and present it in his notation (see `explain`).
- For a long project-wide map, write it to `~/explanations/notes-map-<project>.md` and reply with the path and the top few results.

## Gotchas

- **Cite exactly what's there.** Copy the label and title from the file; never guess a label from the name.
- **The same result can live in several notes. Grep every note for a definition before citing it, not just the note you're working in.** Banach Space has a labeled home in `Math/Multivariate_Analysis/sec/intro.tex` (`def:banach-space`) and an unlabeled restatement in Functional_Analysis. I cited the restatement because I only grepped Functional_Analysis. (a basic version in an introductory note and a sharper one in a specialized note). List each in DAG order, and say which one has the fuller derivation or the more general setting, and which is citable from the citing note; per notation.md §0, the newer, more polished notes are usually the better reference.
- **Notes vary in polish.** Older notes may have rough or incomplete proofs (an empty proof, "Trivial."). If the box you're citing has one, say so, so the user doesn't go looking for a derivation that isn't written.
- **Transcribed textbook exercises** (Rudin, Munkres, Durrett, Folland) live alongside the user's own text; prefer the user's own boxes over exercise statements when both match.
- **Some notes exist only as a compiled PDF, with no `.tex` source.** `Physics/Physics.pdf` (2021) holds the user's classical mechanics notes and has no `Physics/Classical_Mechanics/` folder, so grepping `.tex` files and listing note folders missed them, and I wrongly said he had none. Before saying a topic isn't in the notes, also run `find ~/mbahng-com -maxdepth 2 -name '*.pdf' -not -path '*/node_modules/*'` and check those PDFs' tables of contents (`pdftotext -l 5 <pdf> -`).
- **If `~/mbahng-com` doesn't exist** on this machine (e.g. a remote host), say so and stop; don't search elsewhere.
