---
name: read-paper
description: >-
  Read a research paper (PDF, arXiv link or ID, or a paper a repo implements) with the user: summarize its problem, contributions, setup and main results in his notation, map its background to the definitions and theorems already in his notes, separate what's new to him from what he knows, and check the key derivations. Use when the user says "read this paper", "summarize this paper", "what does this paper do", "walk me through this paper", "is this paper relevant", shares an arXiv link or PDF of a paper, or asks how a paper relates to his notes or project. Not for explaining a single concept with no paper (use explain).
---

# Read a paper

Reading a paper well means figuring out what it assumes (usually already in his notes), what's genuinely new, and whether the new parts hold up, then presenting the new parts in his notation so they could later go into the notes.

## 1. Get the paper

- **Check his paper library first:** `~/mbahng-com/Research/<subject>/<year><firstauthor>_<slug>/` holds the PDF and a short `.md` (an Obsidian-style `[[...pdf]]` link plus `#tags`). Search with `find ~/mbahng-com/Research -iname '*<author or keyword>*'`. If the paper is there, read that PDF.
- **arXiv ID or link:** fetch the abstract page for metadata and the PDF (or the HTML version) for content. **Local PDF:** read it directly with the Read tool (use its `pages` range for long PDFs); if formulas come out garbled, try `pdftotext -layout` (installed on the Mac via Homebrew, not on `arch`). **A repo that implements a paper:** find the citation in the README or docs, then fetch it.
- Note the title, authors, venue and year, and the version (arXiv v1 vs camera-ready can differ).

## 2. First pass: what is it?

Read the abstract, introduction, contributions list, figures, and conclusion. Answer, in at most a few sentences each:
- **Problem:** what question or task, and why existing approaches fall short.
- **Contribution:** the method, result, or insight claimed, in one line.
- **Setting:** the model, assumptions, and data (e.g. iid samples from P on X × Y, a bounded loss, a convex hypothesis class).

If the user only asked "is this relevant?", stop here with a verdict tied to his project or interests.

## 3. Map the background to the notes

- **Place the paper in [notes-dag.md](~/.claude/skills/_shared/notes-dag.md) first.** Read it every time and decide which note the paper extends (its home note). That note's ancestors are the background the paper may lean on; everything else it needs is either new to him or a dependency the notes don't have yet.
- List the prerequisites the paper relies on: definitions, inequalities, theorems, standard models and algorithms.
- For each, run the `search-notes` procedure and cite the box (`name`, `file:line`, label), ordered along the DAG and marked citable or forward from the home note. Note hypothesis mismatches (the paper uses a version under weaker assumptions than the notes prove).
- List prerequisites **not in his notes** separately; these are what he'll need to learn or add.
- **Name where it would go in the notes,** one home per new definition or result (the define-once rule in [notes-dag.md](~/.claude/skills/_shared/notes-dag.md)): the minimal structure it needs and the earliest note with that structure whose ancestors contain every cited prerequisite. Material that only restates something already in the notes gets a citation, not a new home. That placement fits without forward references. If no listed note works because a prerequisite sits outside every candidate's ancestors, propose the missing dependency (the edge and why it's needed) for the user to decide.

## 4. The new parts, in his notation

- Restate the paper's main definitions and results using the user's notation ([notation.md](~/.claude/skills/_shared/notes-style/notation.md) §0–1 plus the topic's section; usually §5 measure and probability and §7 statistics and ML). Keep a short table mapping the paper's symbols to his where they differ.
- Follow his style ([style-guide.md](~/.claude/skills/_shared/notes-style/style-guide.md)): motivate each new definition from the problem, name results, justify steps.
- **Check the key derivations** (the main theorem's proof sketch, the core update rule or estimator) step by step. Flag gaps, unstated assumptions, and steps that rely on an appendix you didn't verify. Distinguish "I checked this" from "the paper claims this".
- Calibrate depth to his level in the subject (the "What I know" table in `ME.md`).

## 5. Output

- Short answers in the terminal; anything longer in `~/explanations/paper-<short-title>.md`, laid out as: citation → problem → contribution → setting → background from your notes (with citations, in DAG order) → not in your notes → where it would go (home note, and any proposed dependency) → new definitions and results (in his notation) → derivation check → open questions / limitations. Reply with the path and 2–3 sentences: the contribution, how much of it builds on what he knows, and the most important caveat.
- Follow-up questions append to the same file, as in `explain`'s math mode.
- **Into the notes:** if he wants the new material in his notes, that's `write-notes`, run in `~/mbahng-com`, into the note named in §3 per notes-dag.md (`Research/` is the paper library, not notes). Don't write to the notes from this skill, and don't add the paper to the library unless he asks. If he does: create `Research/<subject>/<year><firstauthor>_<slug>/` with the PDF and a `.md` holding `[[<dir>.pdf]]` and `#tags`, like the existing entries. Then, only for `statistics`, `quantum_computing` or `blockchain`, regenerate the index with `cd ~/mbahng-com/Research && python3 index` (it uses relative paths, so it must run from `Research/`); other subjects have no index to regenerate.

## Gotchas

- **Never invent results, equations, or citations.** Quote the paper's theorem numbers and equation numbers so he can check them; if text extraction garbled a formula, say so rather than guessing.
- **Experimental claims:** note the baselines, datasets, and whether the comparison is fair (tuning budgets, seeds, error bars), briefly.
