# Study mode

For learning a topic that isn't in the notes, over an extended back-and-forth: "teach me the principle of least action". The user will ask many follow-ups across one or more sessions, so the explanation lives in one file whose header holds the state of the session: where the topic belongs in his notes, what he already has, what's missing, and how far you've got. Follow math.md for everything else (rigor, citing, notation, checking, the 2-sentence terminal rule).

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

When the file already exists (he points at it, or it's in the working directory under the topic's name): read the header and the last section, then continue from his question. Don't re-run the map; **re-grep the header's labels before citing them** (one `ng` each), since he edits and relabels the notes between sessions, and fix the header if any moved.

## 5. Switching from clarify mid-topic

If a clarify answer turns into a study session, run §1, then insert the header at the top of the existing file, keeping the sections already written. Tick roadmap items they already cover.

## Gotchas

- **The header is the only state that survives.** Context gets compacted and sessions end; anything that matters for continuing (a decision about notation, a prerequisite he said he knows from elsewhere) goes in the header, not just the conversation.
- **Don't front-load.** The roadmap tempts you to teach the next item unprompted. Answer the question asked; he drives.
- **Into the notes is a different skill.** If he wants the material in his notes, that's `write-notes` in `~/mbahng-com`, at the header's `Best place:`. Don't write there from here.
