# Study mode

For learning a topic that isn't in the notes, over an extended back-and-forth: "teach me the principle of least action". A paper is a study source too (§6): reading it is learning its topic, with the paper as the text. The user will ask many follow-ups across one or more sessions, so the explanation lives in one file whose header holds the state of the session: where the topic belongs in his notes, what he already has, what's missing, and how far you've got. Follow math.md for everything else (rigor, citing, notation, checking, the 2-sentence terminal rule).

## 1. Map the prerequisites (delegated)

The map is a big read with a small answer, so give it to a subagent and keep the conversation in the main session. First work out the topic's **rigorous formulation** (math.md §Rigor): it decides the minimal structure and therefore the home note. For least action: the action is a functional on a Banach space of paths, and stationarity means its Fréchet derivative vanishes, so the home is in Functional_Analysis or later, not Multivariate_Analysis.

Spawn the `prerequisite-mapper` agent with the topic and that formulation, nothing else: its definition already tells it to read notes.md and knowledge-dag.md and what to return (the `Best place:` line, cited prerequisites in DAG order, missing ones, proposed dependencies, unsure). Don't send it the style guide or this conversation. **Verify before using it:** re-grep every label it returns (one `ng` per label) and check its placement against the DAG yourself. Fix or drop anything that doesn't check out.

## 2. Open the file

Write `<kebab-topic>.explanation.md` in the session's primary working directory (SKILL.md §1) from [template-study.md](../assets/template-study.md): the header (home, prerequisites, missing, roadmap), then a first section that answers the question he actually asked, not the whole roadmap.

- **Roadmap:** 4–10 items in learning order: missing prerequisites first, then the topic's definitions and results. It's a plan, not a promise; he decides what to ask next.
- **Terminal reply:** the path and at most 2 sentences: where the topic lives in his notes and what it needs that he doesn't have yet.

## 3. Each follow-up

- Append a section headed by the follow-up (shortened), continuing the box numbering (math.md §0).
- **Introduce a missing prerequisite before its first use,** as its own short section, and tick it on the roadmap. Never use machinery that's neither in the notes nor introduced in the file.
- Tick roadmap items as they're covered; add one when a follow-up opens a thread the roadmap didn't have. Don't cover items he hasn't asked about.
- Hand non-trivial derivations to `proof-checker` (math.md §2).

## 4. Resuming in a later session

When the file already exists, read its header and last section, then continue from his question. He may point at it, or only refer back ("that paper", "the least action stuff"); then find it before asking, since earlier sessions ran in other directories:
```bash
find ~ -maxdepth 4 -name '*.explanation.md' -not -path '*/Library/*' -not -path '*/node_modules/*' -not -path '*/.Trash/*' -print0 | xargs -0 ls -t | head -20   # newest first
```
Match by name and by the Paper block or title; ask only when nothing matches or several do. Don't re-run the map; **re-grep the header's labels before citing them** (one `ng` each), since he edits and relabels the notes between sessions, and fix the header if any moved.

## 5. Switching from clarify mid-topic

If a clarify answer turns into a study session, run §1, then insert the header at the top of the existing file, keeping the sections already written. Tick roadmap items they already cover.

## 6. A paper as the source

When the user shares a paper (a PDF, an arXiv link or ID, a paper a repo implements) or asks what one does or whether it's relevant, run this mode with the paper as the source.

- **Get it.** A PDF he names or one in his paper library (`find ~/mbahng-com/Research -iname '*<author or keyword>*'`): read it with the Read tool, using `pages` for long ones; if formulas come out garbled, try `pdftotext -layout` (on the Mac via Homebrew, not on `arch`). An arXiv ID or link: fetch the abstract page for metadata and the PDF or HTML for content. A repo: find the citation in its README or docs. Note the version (arXiv v1 vs camera-ready can differ).
- **Paper block first.** Name the file `paper-<short-title>.explanation.md` and put a **Paper** block above the study header (template-study.md): the citation, then a few sentences each on the **problem** (the question, and why existing approaches fall short), the **contribution** (the method, result, or insight, in one line), the **setting** (model, assumptions, data), and **relevance** (to the project in the working directory, or which of his notes it extends). This is the context a later session, or a citation of the paper, needs.
- **Always place it in his notes, even for "is it relevant?".** Run §1 on the paper's setting every time, so the file always says where the paper's material would naturally pop out in his notes (the `Best place:` line), which of his boxes it builds on (cited prerequisites), and the **gaps** he'd need to fill first: the definitions and results it relies on that aren't in his notes, each with its own `Best place:`. A relevance question stops after the Paper block and this placement, with a verdict; it skips the roadmap.
- **Otherwise continue as a study session.** The roadmap is the paper's new definitions and results in the order it builds them, gaps first. Restate each in his notation, with a short table mapping the paper's symbols to his where they differ.
- **Show where each result pops out.** Every section that introduces one of the paper's definitions or results starts with an **In your notes** line: the `Best place:` it would take (knowledge-dag.md §"Placing a new box") and the boxes of his it follows from, cited. A result that needs a gap filled says which gap. The point is that he sees the paper as an extension of his own notes, not a separate text.
- **Separate checked from claimed.** Derivations you checked (and sent to `proof-checker`) are marked checked; results resting on an appendix you didn't verify, or on experiments, are marked as the paper's claims.

## Gotchas

- **The header is the only state that survives.** Context gets compacted and sessions end; anything that matters for continuing (a decision about notation, a prerequisite he said he knows from elsewhere) goes in the header, not just the conversation.
- **Don't front-load.** The roadmap tempts you to teach the next item unprompted. Answer the question asked; he drives.
- **Into the notes is a different skill.** If he wants the material in his notes, that's `write-notes` in `~/mbahng-com`, at the header's `Best place:`. Don't write there from here.
- **Never invent a paper's results, equations, or citations.** Quote its theorem and equation numbers so he can check them; if text extraction garbled a formula, say so rather than guess.
- **Judge experimental claims briefly:** the baselines, datasets, and whether the comparison is fair (tuning budgets, seeds, error bars).
