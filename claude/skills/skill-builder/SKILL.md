---
name: skill-builder
description: >-
  Create a new skill or revise, audit, or fix an existing one in Muchang's setup (global skills in ~/dotfiles/claude/skills, or a repo's .claude/skills such as ~/mbahng-com), following the Agent Skills spec and best practices: grounded content, a description that triggers reliably, progressive disclosure, gotchas, and agent-friendly scripts, then validate it and trigger-test it. Use when the user asks to make, add, build, write, rename, improve, or audit a skill, turn a workflow from the conversation into a skill, or fix a skill that doesn't trigger or misbehaves.
---

# Skill builder

Every skill in this setup follows the Agent Skills spec ([references/spec.md](references/spec.md)) and the authoring practices in [references/best-practices.md](references/best-practices.md). This skill is the procedure for creating or changing one and proving it works.

Progress:
- [ ] 1. Decide whether it should be a skill, and where it lives
- [ ] 2. Gather real material
- [ ] 3. Write the description
- [ ] 4. Write the body (and any scripts or references)
- [ ] 5. Validate
- [ ] 6. Trigger-test
- [ ] 7. Register and commit

## 1. Scope and location

- **Is it a skill?** A skill is a reusable procedure Claude would get wrong or do inconsistently without it. A one-off preference or fact belongs in `ME.md`, `LESSONS.md`, a repo's `CLAUDE.md`, or memory instead. If an existing skill nearly covers it, extend that skill rather than adding a competitor: overlapping skills compete for the same prompts.
- **Scope it like a function:** one coherent unit of work that composes with the others (see the skill list in `~/dotfiles/CLAUDE.md`). Too narrow and several skills load for one task; too broad and it triggers imprecisely.
- **Where it lives:**

  | Used in | Location | Committed via |
  |---|---|---|
  | Any repo | `~/dotfiles/claude/skills/<name>/` (symlinked as `~/.claude/skills`) | `/commit` in `~/dotfiles` (routes to `main`) |
  | One repo only | `<repo>/.claude/skills/<name>/` (e.g. `~/mbahng-com/.claude/skills/`) | that repo's commit flow (`~/mbahng-com`: pull --rebase, then push) |

  Never put skills in `~/dotfiles/claude/skills/synced/` or `.trash/` (Claude Code manages both; account-skill sync is turned off in `settings.json`). Shared reference material used by several skills goes in `~/dotfiles/claude/skills/_shared/` and is linked with an absolute `~/.claude/skills/_shared/...` path.

## 2. Gather real material

Write from specifics, never from general knowledge: generic skills ("handle errors appropriately") add nothing.
- **From this conversation:** the steps that worked, every correction the user made, the formats in and out, and the project facts he supplied.
- **From artifacts:** the repo's `CLAUDE.md` and docs, the scripts and configs involved, `git log -p` of past fixes, `LESSONS.md` entries, and real failure cases.
- **Probe the environment** for anything the skill will assert (paths exist, tools are installed, commands work), and run the commands you'll put in it. Don't write a fact into a skill you haven't checked.

## 3. The description

It carries the whole burden of triggering: it's the only part loaded before activation. Read [references/best-practices.md](references/best-practices.md) §"Descriptions" before writing one.
- What the skill does, then `Use when …` with the user's intents and phrasings, including indirect ones ("even if he doesn't say X").
- Boundaries with the neighboring skills (`Not for … (use explain)`), since overlap is where triggering fails.
- 1–1024 characters; written as a YAML block scalar (`description: >-` then the text indented on the next line), so colons and quotes in it can't break the YAML.
- Refer to the user as "the user" or Muchang, with he/him.

## 4. The body

- **Only what Claude lacks:** project conventions, exact commands and paths, non-obvious edge cases. Cut anything it would do right anyway ("would Claude get this wrong without this line?").
- **Procedures over answers:** teach how to approach the class of task, with one concrete example.
- **Defaults, not menus:** pick one tool or approach; mention an alternative only as an escape hatch.
- **Calibrate control:** freedom (with the reason) where approaches vary; exact commands where operations are fragile or destructive.
- **A `## Gotchas` section** with concrete, environment-specific traps, kept in `SKILL.md` where they're read before the situation arises. Corrections from the user go here.
- **Patterns as needed:** a checklist for multi-step work, a validation loop (do, check, fix, repeat), plan-validate-execute for destructive or batch operations, an output template for fixed formats.
- **Progressive disclosure:** `SKILL.md` under 500 lines and ~5000 tokens. Move detail into `references/` or `assets/` one level deep, and say *when* to read each file ("read `references/x.md` if …"), not just that it exists. Link files inside the skill with relative paths.
- **House style:** follow `~/dotfiles/claude/CLAUDE.md` (no hard-wrapping, 2-space indents), and for math, `notation.md` and `style.md`.
- **Scripts** (`scripts/`): only when Claude would otherwise rewrite the same logic each run. Non-interactive, `--help` with examples, clear errors that say what to do, structured output on stdout and diagnostics on stderr, meaningful exit codes, `--dry-run` for anything destructive. Python scripts declare dependencies inline (PEP 723) and run with `uv run`. Details in [references/best-practices.md](references/best-practices.md) §"Scripts". Add a test file when the script has logic worth protecting.

## 5. Validate

```bash
uv run ~/.claude/skills/skill-builder/scripts/validate_skill.py <skill-dir>
uv run ~/.claude/skills/skill-builder/scripts/validate_skill.py --all    # every skill of the user's
```

It checks the spec (frontmatter fields, name rules and directory match, description length, line count), that every linked file exists and is at most one level deep, scripts have `--help` and no prompts, and that there's a Gotchas section. Fix every error and every warning you can't justify, then rerun until clean.

## 6. Trigger-test

Write ~10–20 realistic queries (scale with how much the skill overlaps others) in a JSON file in the scratchpad, read [references/best-practices.md](references/best-practices.md) §"Trigger tests" for how to pick them, then run:

```bash
python3 ~/.claude/skills/skill-builder/scripts/trigger_test.py queries.json --runs 1
```

It runs each query through `claude -p` with the real installed skills (from the query's `cwd`, so project skills load) and reports which skill was invoked. For failures, change the description to cover the *category* the query represents, not its exact words, rerun the failures 3 times, and recheck the neighboring skills' queries so the fix didn't steal their prompts. Each run is a real Claude session: keep the set small and stop runs early (the script does).

## 7. Register and commit

- Add the skill to the `claude/` skills row of `~/dotfiles/CLAUDE.md` (global skills), or to the repo's `CLAUDE.md` skills section (project skills).
- If another skill or `CLAUDE.md` should point to it, add that pointer.
- Report: the skill's location, what it does, validation result, trigger results. Commit only when asked.

## Gotchas

- **Never hardcode references into the user's notes** (a theorem's file, line number, or label, or which notes contain a result). They change as he edits and relabels the notes. Show the format with placeholders (`<Subject>/<Note>/sec/<file>.tex:<line>`, `thm:<label>`) and have the skill look the real value up at run time. The validator warns on these.
- **Take every other example from the real data, and grep for it before writing it down.** Examples get copied verbatim: a guessed spelling (`sub-gaussian`; the notes write `subgaussian`) slipped into `search-notes`.
- **Unquoted descriptions with `: ` are invalid YAML.** Claude Code tolerates them but spec parsers don't; always use the `>-` block scalar.
- **Simple one-step requests may not trigger any skill,** because Claude handles them directly; that's fine unless the skill adds something the direct answer misses (citation format, a safety check), in which case say so in the description.
- **"It needs a judgment" doesn't make something a skill; ask whether the judgment needs the user or the conversation.** An agent can settle what the code settles and return the rest as unresolved for the main session to bring to the user. I called check-sweep-spec a skill because "an agent would have to decide the warnings without me", missing that its warnings are settled by reading code, and that a checker that didn't write the spec adds independence.
- **A query that picks no skill is a trigger gap until shown otherwise, including when it's underspecified.** "Add the derivation from *that paper* to my notes" loaded nothing 3/3 and I called it a test artifact, since a fresh session can't know which paper; but the skill is what knows where to look (earlier `*.explanation.md` files), and a session without it just asks. If the skill can resolve the ambiguity, say so in the description ("even when it's unclear what 'that' refers to") and put the lookup in the body.
- **Trigger-test sessions are real sessions.** Without `--no-session-persistence` they save transcripts to `~/.claude/projects/` (and show up in `/resume` for that repo), and a run that acts on a prompt like "remember that" can write memory or edit files. `trigger_test.py` disables persistence and denies file-writing tools; keep it that way, and keep queries from naming real destructive actions.
- **Project skills load only from that repo's working directory.** Test them with `cwd` set to the repo.
- **Editing a skill takes effect in new sessions;** the current session's skill list updates when the file changes, but a skill already loaded in context keeps its old text until reloaded.
