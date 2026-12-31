---
name: init
description: >-
  Orient in the repository the session is in before making changes: read its CLAUDE.md and README, check the git state, check that it has the standard `.claude/` folders (skills, agents, README, LESSONS, docs), map the layout and entrypoints, find how it is built, run and tested, and report a short overview. Use when starting a session in a repo, on a first edit there, or when asked "what's in this repo", "get me up to speed", "orient yourself", "how is this organized", "I just opened this repo", or `/init`, including when the repo has no CLAUDE.md yet. This replaces Claude Code's built-in `/init` and does everything it does (writes the CLAUDE.md) plus the checks below. Works in any repository, including ~/dotfiles and ~/mbahng-com.
---

# Orient in the current repository

The goal is that the session making the edit knows the repo's structure, conventions and traps before the first change. Do the reading in the main session: an agent would be oriented in its own context while this one stays blind. Read only, except for steps 3 and 7, which create a missing `.claude/` scaffold and the root `CLAUDE.md` pointers.

## 1. Find the repo

`git rev-parse --show-toplevel` from the working directory. If it isn't a git repo, treat the working directory as the root and skip the git steps. If the task names a subdirectory or another repo, orient in that one.

## 2. Read the repo's own guidance first

- Every `CLAUDE.md` from the root down to the directory you will edit (these are the instructions that override defaults), plus anything they `@`-import.
- Other agents' instruction files if present (`AGENTS.md`, `.cursor/rules/`, `.cursorrules`, `.github/copilot-instructions.md`): fold anything useful into the `CLAUDE.md` of step 7 rather than leaving it only there.
- `README*`, and `CONTRIBUTING*` or `docs/` if the README points there.
- `.claude/skills/` and `.claude/agents/` in the repo: list their names and one-line descriptions, since these are the repo's own workflows (for example a commit or build skill) and should be used instead of improvising.

If a `CLAUDE.md` already describes the layout, trust it as the starting point and only verify the parts you will touch.

## 3. Check the repo's `.claude/` scaffold

Every repo of Muchang's keeps its Claude-specific material in one place, `<repo>/.claude/`, so the root stays uncluttered and everything is versioned with the code:

| Path | What it holds |
|---|---|
| `CLAUDE.md` (repo root) | Lean instructions every session needs. It imports `.claude/LESSONS.md` with `@.claude/LESSONS.md` and links to `.claude/README.md` and `.claude/docs/`. |
| `.claude/skills/` | The repo's own skills, one folder each with a `SKILL.md`. |
| `.claude/agents/` | The repo's own subagent definitions. |
| `.claude/README.md` | Documentation of the skills and agents: what each does, why it is a skill or an agent, and its delegation diagram from `.claude/diagrams/`. Also the index of `.claude/docs/`. |
| `.claude/diagrams/` | The diagrams the README embeds, with the script that draws them. |
| `.claude/LESSONS.md` | Everything the repo's sessions must watch out for, which applies to this repo only: traps and gotchas found while orienting (generated files, public repo, files other processes write), and rules learned from corrections (kept by `learn-from-correction`). Global habits stay in `~/dotfiles/claude/LESSONS.md`. |
| `.claude/docs/` | Detailed write-ups too long for `CLAUDE.md`: how a subsystem was implemented and why, findings, design decisions. Not loaded automatically; `.claude/README.md` lists each file with a one-line summary so it can be found and kept current. |

Check which of these exist (`ls -a .claude`) and the repo's root `CLAUDE.md` for the two links. Then:

- **Repo Muchang owns** (his own remote and he is the main committer; `git shortlog -sn` if unsure): create what is missing, with minimal content. `skills/` and `agents/` with a `.gitkeep`; `README.md` with a heading, empty Skills, Agents and Docs sections; `LESSONS.md` with the one-line header "Rules learned from corrections in this repo, kept by `learn-from-correction`."; `docs/` with nothing yet. The root `CLAUDE.md` is written or completed in step 7, once the layout and commands are known. Don't commit; list what you created in the report.
- **Shared repo, or one you don't know:** report what is missing and ask before creating anything.
- **Skip this step** when the repo is `~/dotfiles/claude` itself (the global config; its documentation is `claude/README.md` and its docs are in `claude/diagrams/`), and when the directory isn't a repo.
- **Existing material wins.** If the repo already documents skills somewhere else (a `docs/` folder, a top-level README section), say so and ask before adding a parallel copy under `.claude/`.
- When the session adds or changes a skill, agent or doc in this repo, update `.claude/README.md` (and its diagram) in the same change.

**Drift check (when the scaffold already exists).** The README is a snapshot and goes stale. Compare it with the disk, and report the differences without fixing them (Muchang decides):

- Skills in `.claude/skills/*/` and agents in `.claude/agents/*` that the README never mentions.
- README entries, doc links or diagram images that point to files that no longer exist.
- Files in `.claude/docs/` missing from the README's docs index.
- A diagram PNG older than the script that draws it (`stat` the mtimes), or a skill whose `SKILL.md` is newer than its README entry's last commit (`git log -1 --format=%cd -- <path>` on each).

**`.gitignore` hygiene.** `.claude/` is tracked except for machine-local files. Check `git check-ignore -v .claude/settings.local.json`; if it is not ignored, add `.claude/settings.local.json` to the repo's `.gitignore` (repos he owns; otherwise report it). If `.claude/` as a whole is ignored, report it, since then the skills, README and lessons would not be versioned. Anything in `.claude/` already tracked that holds permissions or secrets (`git ls-files .claude | grep -i local`) is reported, not removed.

## 4. Check the git state

- `git branch --show-current`, `git status --short`, `git log --oneline -10`.
- Branch model: `git branch -a` if branches look purposeful (long-lived per-OS or per-environment branches, release branches). Check that the current branch is the one the repo's guidance says to be on.
- Uncommitted changes you didn't make are the user's; note them and leave them alone.
- **Work in flight**, so you don't collide with it:
  - `git worktree list` and `git stash list`: other checkouts and parked changes of the same repo.
  - Processes tied to the repo: `pgrep -fa` for the repo's build or run tools (`latexmk`, `nvim`, a trainer, a sweep launcher), and `lsof -a -d cwd -p <pid>` to see which directory each runs in. A running build or sweep in the folder you are about to edit is a conflict to report, not to resolve by killing it.
  - Locks and run state the repo keeps (`*.lock`, `.git/index.lock`, a sweep or run-tracker directory named in its `CLAUDE.md`).
  - Report what is in flight and which paths it touches; never stop a process you didn't start.

## 5. Map the layout and entrypoints

- `ls` the root and each top-level directory one level down; don't dump the whole tree.
- Identify the manifest and entrypoints for the language: `pyproject.toml`, `package.json`, `Cargo.toml`, `Makefile`, `latexmkrc`, `init.lua`, `main.py`, and so on.
- Note generated, vendored or cache directories (`node_modules/`, `__pycache__/`, build output, tracked PDFs) so you don't read or edit them.
- Check `.gitignore` for what is deliberately untracked.

## 6. Find how it is built, run and checked

From the manifest, README and CI config (`.github/workflows/`): the install, build, test, lint and run commands, and which of them are cheap enough to run for verification. For ML repos, read `~/.claude/skills/_shared/code-structure.md` and compare the repo against it. For repos with math or notes, read the relevant `_shared/` references named in the global `CLAUDE.md`. If a command is a long job or touches shared resources (GPU, cluster, a user's running build), say so instead of running it.

## 7. Write the root `CLAUDE.md` pointers

In a repo Muchang owns (ask first in a shared one), make the root `CLAUDE.md` the map of where everything is. If the repo has none, create it; if it has one, add only what is missing and leave existing text alone. Keep it short, since it loads in every session, and point to detail instead of copying it. Traps, gotchas and rules learned from mistakes don't go here; they belong in `.claude/LESSONS.md`, so if an existing `CLAUDE.md` has a Traps or Gotchas section, move it there (text unchanged, under a `## Traps` heading) and leave only the import:

- **What the repo is:** one or two sentences.
- **Layout:** the few directories that matter, one line each (from step 5), marking generated or untracked ones and anything that constrains edits (public repo, symlinked config).
- **Commands:** install, build, run, test, from step 6; only ones you saw in the manifest, README or CI.
- **Claude material:** `@.claude/LESSONS.md` (imported), then links, not imports, to `.claude/README.md` (skills, agents, diagrams), `.claude/docs/` (detailed write-ups, indexed in that README) and the repo's skills by name.

## 8. Report

Give Muchang a short overview, not a transcript of what you read:

- What the repo is, in one or two sentences.
- Branch and working-tree state.
- Layout: the few directories that matter for the task.
- How to build, run and verify.
- Work in flight (worktrees, stashes, running builds or jobs) and where it overlaps with the task.
- Drift between `.claude/README.md` and the disk, and any `.gitignore` fix made or needed.
- The repo's own skills and conventions that apply, and any `.claude/` scaffold or `CLAUDE.md` content you created or found missing.
- Gotchas you found: generated files, public repo, symlinked config, files other processes write. Record the durable ones in `.claude/LESSONS.md` under `## Traps`, not in `CLAUDE.md`.

End by saying what you have not verified. Skip anything the task doesn't need.

## Gotchas

- **Config repos deploy through symlinks.** If the repo holds config for a program (as `~/dotfiles` does), the live file is a symlink or a copy elsewhere; resolve it (`readlink -f`) and edit the repo source.
- **Don't re-derive what a `CLAUDE.md` states.** Orientation is reading and verifying, not rediscovering; a long exploration of a repo that documents itself wastes the session.
- **Nested `CLAUDE.md` files load only when you read files in their directory.** Reread guidance when the work moves into a new subdirectory.
