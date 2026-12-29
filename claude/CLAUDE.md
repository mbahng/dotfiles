# Global instructions

Shared across all repositories. Repository-specific guidance belongs in each repository's own `CLAUDE.md`.

@~/dotfiles/claude/ME.md

# Standards

- Before planning changes or creating, editing, moving, or deleting files, identify the affected directories and read the applicable `CLAUDE.md` files from the repository root through each target directory. Recheck guidance when the scope expands or those instructions change.
- Inspect the relevant entrypoints, dependencies, and existing conventions before editing.
- When a skill calls for delegation, use a fresh subagent with only the necessary context and request concise findings. The main session owns user decisions and verification.
- Fix errors and warnings at their root cause, wherever that code lives. Do not silence, bypass, or work around them with suppressions, disabled rules, forced types, swallowed errors, or fallback values that hide bad data. If the real fix exceeds the task, report the cause and a proposed fix instead of patching over it.
- Verify changes with the checks appropriate to the affected files and behavior. Report checks that could not be completed.
- Edit configuration at its repository source. Inspect the active symlink and its target before changing deployment paths or moving a configuration.
- Reload affected services gracefully when required to apply an authorized change.

# Formatting preferences

When editing LaTeX files, Python files, or any code files:

- Never hard-wrap lines at 80 characters (or any fixed column). A paragraph or statement should stay on a single line regardless of length; let the editor/terminal soft-wrap it.
- Indent with 2 spaces by default. If the file already uses a different indent width (e.g. 4 spaces, tabs), match the existing style instead.

# Math notation and writing style

My notation and writing style are documented in `~/dotfiles/claude/skills/_shared/`. Read them whenever the task involves math or my notes, even outside a skill:

- `notation.md`: the exact symbols I use, by subject (§0–1 always, then the topic's section), how to render them in Markdown and the terminal (§9), and the LaTeX source conventions for my notes (§10).
- `style.md`: how I structure and voice explanations (motivation before definitions, named results, justified steps, examples and counterexamples).

Which of my notes builds on which is in `~/dotfiles/claude/skills/_shared/knowledge-dag.md`. Read it before citing, linking, or placing material across notes: a note may cite only its ancestors, never forward. Its §"Placing a new box" is the procedure for where a missing result belongs. How to find, read, and cite a box in my notes is in `~/dotfiles/claude/skills/_shared/notes.md`.

How I lay out ML code (config, dataset, model, loss, optimizer, `Trainer` subclass, factories) is in `~/dotfiles/claude/skills/_shared/code-structure.md`. Read it before implementing, improving, or explaining code in one of my ML repos.

# Corrections

Whenever the user corrects you, or you notice an earlier claim or change of yours was wrong, use the `learn-from-correction` skill after fixing it, so the lesson is recorded. This includes mistakes surfaced by your own checks (a validator, a test, a review subagent, a re-read) while you're busy with something else: fixing them quietly records nothing.

@~/dotfiles/claude/LESSONS.md
