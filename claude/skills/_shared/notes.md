# Reading and citing the notes

How the user's notes at `~/mbahng-com` are laid out, how to find a box in them, how to cite it, and the traps in reading them. Every skill or agent that looks things up in the notes reads this; which notes may cite which is in [knowledge-dag.md](knowledge-dag.md).

If `~/mbahng-com` doesn't exist on this machine (e.g. a remote host), say so and stop; don't search elsewhere.

## Layout

- Each note is `<Subject>/<Note>/paper.tex`, with sections in `<Subject>/<Note>/sec/*.tex`. Subjects with real content: `Math`, `Statistics` (including ML), `Computer_Science`, and smaller ones (`Economics`, `Physics`, …).
- **Order within a note** is the `\include{sec/...}` order in its `paper.tex`, then line order within each file. This is what "earlier" means for citing and placing.
- Boxes are `\begin{definition}[Title]`, `\begin{theorem}[Title]` (also `lemma`, `corollary`, `proposition`), `\begin{example}[Title]`, each followed by `\label{def:…}`, `\label{thm:…}`, `\label{ex:…}` on the next line. Labels are mostly kebab-case derived from the title.
- Section structure is `\section`/`\subsection`/`\subsubsection`, so the headings around a box tell you its context.
- There are ~4,700 named definition/theorem boxes; grep over all of them is instant, so no index is needed.

## Finding a box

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

- Think in the notes' vocabulary: they name results by their usual name or by the claim in Title Case ("Closed Subsets of Compact Sets are Compact"), in the user's notation ([notation.md](notation.md)).
- Try synonyms and both spellings (`Kullback-Leibler`/`KL divergence`, `ELBO`/`evidence lower bound`; `nondecreasing` won't appear: the notes say `increasing`). Hyphenation varies too (the notes write `subgaussian`, not `sub-Gaussian`), so try with and without hyphens.
- When a hit looks right, **read the box and its surroundings** (`sed -n '<line-5>,<line+40>p' <file>`) to confirm it's the same result under the same hypotheses, not a look-alike. Note the setting (finite vs general measure space, ℝⁿ vs Hilbert space, iid vs dependent).

## Citing a box

```
<Box title> (<Subject>/<Note>/sec/<file>.tex:<line>, <label>)
```

Copy every part from the grep result at the time you cite it; never guess a label from the name. Mark it citable or forward relative to the citing note per [knowledge-dag.md](knowledge-dag.md) when there is a citing note.

## Gotchas

- **The same result can live in several notes. Grep every note before citing, not just the note you're working in.** Banach space has a labeled home in Multivariate_Analysis and an unlabeled restatement in Functional_Analysis; I cited the restatement because I only grepped Functional_Analysis. List every copy in DAG order, and say which has the fuller derivation or the more general setting and which is citable from the citing note; per notation.md §0, the newer, more polished notes are usually the better reference.
- **Before saying the notes lack a result, or that a box "only goes one way", open it and read every part and its proof.** I said Absolute Continuity of the Integral only gives integrable ⟹ ε-δ and that the converse needed Sierpiński's theorem; part 2 of that same box proves the converse in three lines.
- **Some notes exist only as a compiled PDF, with no `.tex` source.** `Physics/Physics.pdf` (2021) holds the user's classical mechanics notes and has no `Physics/Classical_Mechanics/` folder, so grepping `.tex` files missed them and I wrongly said he had none. Before saying a topic isn't in the notes, also run `find ~/mbahng-com -maxdepth 2 -name '*.pdf' -not -path '*/node_modules/*'` and check those PDFs' tables of contents (`pdftotext -l 5 <pdf> -`).
- **Notes vary in polish.** Older notes may have rough or incomplete proofs (an empty proof, "Trivial."). If a box you cite has one, say so, so the user doesn't go looking for a derivation that isn't written.
- **Transcribed textbook exercises** (Rudin, Munkres, Durrett, Folland) live alongside the user's own text; prefer the user's own boxes over exercise statements when both match, and don't copy their notation.
