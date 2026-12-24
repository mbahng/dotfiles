# Authoring practices (condensed)

Sources: agentskills.io guides on best practices, optimizing descriptions, evaluating skills, and using scripts.

## Content

- **Ground it in real expertise.** Extract from a task done in conversation (steps that worked, the user's corrections, formats, project facts) or from project artifacts (docs, runbooks, configs, `git log -p` of fixes, issue threads, failure cases). Never from generic "best practices".
- **Refine by running it.** Execute the skill on real tasks and read the traces, not just the outputs. Wasted steps usually mean an instruction is too vague, doesn't apply to the task, or offers too many options without a default.
- **Spend context on what Claude lacks.** For each line: would Claude get this wrong without it? If not, cut it. If the skill adds nothing over Claude's default behavior, it shouldn't exist.
- **Moderate detail.** Concise steps plus one working example beat exhaustive coverage; leave most edge cases to judgment.
- **Explain why** for flexible guidance; reasoning beats "ALWAYS/NEVER". Be prescriptive only where operations are fragile or a sequence must be exact.

## Patterns

- **Gotchas:** environment-specific facts that defy reasonable assumptions, written as corrections ("`users` uses soft deletes: add `WHERE deleted_at IS NULL`"). Highest-value content; keep in `SKILL.md`. Every user correction is a candidate.
- **Output template** when the format is fixed (inline if short, in `assets/` if long or conditional).
- **Checklist** (`- [ ]`) for multi-step workflows with dependencies.
- **Validation loop:** do the work, run a validator (script, checklist, or reference), fix, repeat until it passes.
- **Plan-validate-execute** for destructive or batch work: write a structured plan, validate it against the source of truth, then execute.
- **Bundle a script** when traces show Claude rewriting the same logic on every run.

## Descriptions

- Imperative and intent-focused: "Use when the user wants to …", in terms of what the user is trying to achieve, not the skill's internals.
- Pushy: list the contexts where it applies, including ones where the user doesn't name the domain.
- Precise at the edges: state what it's *not* for and which neighboring skill handles that.
- A few sentences; hard limit 1024 characters.
- Claude only consults skills for tasks it can't trivially do itself, so very simple requests may not trigger anything regardless of wording.

## Trigger tests

- ~20 queries: 8–10 should trigger, 8–10 shouldn't. For a narrow skill with few neighbors, 8–10 total is enough.
- **Should-trigger:** vary phrasing (formal, casual, typos), explicitness (names the domain vs. only describes the need), detail (terse vs. file paths and backstory), and complexity (the task buried inside a larger one). The most useful ones are where the connection isn't obvious from the words.
- **Should-not-trigger:** near-misses that share keywords with the skill but need something else (usually a neighboring skill). Obviously irrelevant queries test nothing.
- Realism: file paths, personal context, specific names, casual language.
- Nondeterminism: a query passes if its trigger rate over 3 runs is above 0.5 (below, for should-not).
- **Don't overfit:** fix the category a failing query represents, not its exact words. When optimizing seriously, hold out ~40% of the queries as a validation set, use only the train failures to guide edits, and pick the iteration with the best validation score. Confirm at the end with a few fresh queries.

## Output-quality evals (for skills whose output matters enough)

- Store cases in `evals/evals.json` in the skill: `prompt`, `expected_output`, optional `files`, and `assertions` added after the first run.
- Run each case with the skill and without it (or with the previous version, snapshotted first), each in a fresh context (a fresh subagent per run), recording tokens and duration.
- Assertions must be specific and checkable ("the chart has labeled axes"), not vague ("good output") or brittle (exact phrases). Grade with evidence; use scripts for mechanical checks.
- Drop assertions that pass in both configurations; investigate ones that fail in both; study ones that pass only with the skill. High variance across runs means ambiguous instructions.
- Iterate: feed failed assertions, human feedback, and transcripts to an LLM with the current `SKILL.md`; generalize, keep the skill lean, explain the why. Stop when feedback is empty or improvement stalls.

## Scripts

- One-off tools: `uvx tool@version …` (pin versions); move complex commands into a tested script.
- Self-contained Python: PEP 723 inline dependencies (`# /// script` … `# ///`), run with `uv run scripts/x.py`.
- Reference scripts by relative path from the skill root, and list them in `SKILL.md`.
- **Agent-friendly interface:** never prompt (flags, env vars, or stdin only); `--help` with a description, flags, and examples; errors that say what was wrong, what was expected, and what to try; structured output (JSON/CSV) on stdout, diagnostics on stderr; distinct documented exit codes; idempotent where possible; `--dry-run` and explicit `--force`/`--confirm` for destructive actions; bounded output size (summaries by default, `--offset`/`--output` for more).
