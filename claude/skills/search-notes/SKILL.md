---
name: search-notes
description: >-
  Find the definitions, theorems, and derivations in the user's personal notes (~/mbahng-com) that are relevant to what he's working on, from any repository. Use when the user asks "is this in my notes?", "where in my notes do I define/prove X?", "what do my notes say about X", "find the theorem I need for this", "what results from my notes apply here", "remind me of the derivation of X", or wants the math behind the current project mapped to his notes. Use it even for a quick lookup of one definition or theorem, since it reports the exact label and every note that covers it. Also use proactively inside other tasks when a result from the notes would justify or explain a step (cite it instead of re-deriving).
---

# Search notes

The user's notes at `~/mbahng-com` are his personal Wikipedia: every subject learned at the highest rigor once, with full derivations. When he works in any repo, the math he needs is usually already there. This skill finds it and points him to the exact box, so he can recall the derivation in his own words and notation.

Read [notes.md](~/.claude/skills/_shared/notes.md) first, every time: the notes' layout, the grep recipe, the citation format, and the traps in reading them. This skill is the procedure on top of it: what to search for, how to classify the hits, and how to report.

## 1. Work out what to look for

- **Start from the DAG.** Read [knowledge-dag.md](~/.claude/skills/_shared/knowledge-dag.md) every time: it says which note is the home of each subject and which notes build on which. Work out the **citing note**: the note the user is in or writing (`~/mbahng-com/<Subject>/<Note>`), the note a project's math belongs to, or, for a standalone question, the note where the topic lives. Its ancestors are where citable results are; search those first, then everything else.
- **A direct question** ("do my notes have Hoeffding?"): the search terms are the name, its synonyms, and the key objects (`Hoeffding`, `concentration`, `subgaussian`, `bounded random variables`).
- **The current project** ("what from my notes is relevant here?"): read the project's entrypoints and the files the user is working in, and list the mathematical ingredients: models, losses, estimators, optimizers, inequalities, decompositions, algorithms, data structures. Read `README`/docs or the paper the repo implements if there is one. Turn each ingredient into search terms. Keep the list focused on what the code actually uses.

## 2. Search: inline or delegated

**A single lookup or a few terms: inline.** Use the recipe in [notes.md](~/.claude/skills/_shared/notes.md) §"Finding a box" for every term, with its synonyms and spellings, and read each promising box in full. It's a few greps, cheaper than a handoff, and the user's next question is usually about the box itself, which then needs to be in context anyway.

**A project-wide map or a long list of terms (more than about five): delegate.** Spawn the `prerequisite-mapper` agent with the term list, each term's use (`file:line` and how the code applies it), and the citing note; nothing else, since its definition covers how to search and what to return. That keeps dozens of greps out of the conversation. **Verify before reporting:** re-grep every label it returns (one `ng` each) and check its citable/forward marks against the DAG. Mapping each result to the code that uses it stays your job; the agent sees only the terms.

- **Classify every hit by the DAG:** citable (earlier in the citing note, or in one of its ancestors) or forward (a later or non-ancestor note). Recommend only citable hits for use in a note; a result found only forward is effectively missing for that note. If the citing note really needs it, say so explicitly and propose the dependency with its reason (knowledge-dag.md); the user decides whether to add it.

## 3. Report

Concise, grouped by topic, most relevant first; within a topic, order hits along knowledge-dag.md, most fundamental note first. For each result:

```
- <Box title>: <Subject>/<Note>/sec/<file>.tex:<line> (<label>) [citable | forward from <citing note>]. <Why it's relevant>; used in `<code file>:<line>` <for what>.
```

When the same concept is defined in more than one note, recommend the most general one at its minimal structure, in the earliest note (the define-once rule in [knowledge-dag.md](~/.claude/skills/_shared/knowledge-dag.md)), and point out the restatements in later notes, since the user wants each thing defined once.

Drop the bracket when there's no citing note (a question from outside the notes with no note to cite from), but still order by the DAG.

- Name, `file:line`, label, and one line on why it's relevant (which part of the project or question it matches). For project-wide searches, map each result to the code location that uses it.
- **Mismatches matter:** if the notes' version has stronger hypotheses than the project satisfies (e.g. the notes prove it for bounded variables, the code applies it to sub-Gaussian ones), say so.
- **Gaps matter too:** list ingredients the project uses that are *not* in the notes, briefly ("not in your notes: Bernstein's inequality"). These are candidates for future notes; don't write them unless asked (in `~/mbahng-com`, `write-notes` does that).
- Don't restate or re-derive what the notes contain; the point is to send the user to his own derivation. If he asks for the derivation, read it from the notes and present it in his notation (see `explain`).
- For a long project-wide map, write it to `notes-map-<project>.explanation.md` in the session's primary working directory (the directory Claude Code was started in; the suffix is globally gitignored) and reply with the path and the top few results.

## Gotchas

- **Reading traps live in notes.md.** The same result in several notes, PDF-only notes, rough proofs, transcribed exercises, and reading every part of a box before saying it lacks something are all in [notes.md](~/.claude/skills/_shared/notes.md) §Gotchas; they apply on every search.
- **Cite exactly what's there.** Copy the label and title from the file; never guess a label from the name.
