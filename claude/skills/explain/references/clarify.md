# Clarify mode

For a question about one facet of a topic the user has already written up: why a hypothesis is needed, why a proof step holds, how two notions differ, what a definition says. Example: "why do we need the finite measure assumption in the Vitali convergence theorem?" He wrote the box; he's asking about a corner of it. Follow math.md for everything else (rigor, citing, notation, checking).

## 1. Read his version first

- Find the box with notes.md §"Finding a box" and read it whole: every part, the proof, and the section's standing assumptions. Grounding here is 1–3 greps, done inline; no subagent, no prerequisite map.
- **Answer about the notes' statement, not the textbook one.** His version may differ in setting or hypotheses (a finite measure space throughout, uniform integrability defined one particular way, tightness folded into a hypothesis). Name the box you're answering about.
- Pin down exactly which hypothesis, step, or contrast the question is about before writing.

## 2. Answer

The terminal rule from math.md §0 applies: at most 2 sentences, with the citation, or a short section in the topic's file. The usual shapes:

| Question | Answer |
|---|---|
| Why is hypothesis H needed? | A counterexample that satisfies every other hypothesis and breaks the conclusion, checked both ways, then the one-sentence moral ("So we *need* μ(X) < +∞."). Say what replaces H in the general setting if the notes have it. |
| Why does this step hold? | The justification, citing the result it uses, with its hypotheses checked at that point. If the notes' step is wrong or skipped, say so (math.md §1). |
| What's the difference between X and Y? | The implication that holds, cited, and a counterexample for the one that fails. |
| What does X mean? | Cite the definition, then one example that shows what it rules in or out. |

## 3. When to switch

Switch to study mode (study.md §5) when a follow-up shows he's building a topic up rather than asking about a corner of one, or when the answer needs more than one or two prerequisites that aren't in the notes.

## Gotchas

- **Don't re-explain the box.** He wrote it; restate only the part the question is about.
- **Don't start a roadmap or a prerequisite table.** That's study mode's overhead, and a clarification doesn't need it.
