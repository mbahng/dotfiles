---
name: learn-from-correction
description: >-
  Use whenever the user corrects something you said or did, or you discover that an earlier claim, step, or change of yours was wrong. Triggers on pushback like "that's wrong", "no,", "that's not right", "you missed", "you forgot", "isn't it actually…?", "are you sure?", "that doesn't work", "check again", "that's not what I asked", "X shouldn't …", "this should be …", "fix this" after pointing out a defect (also in existing text you kept or touched while editing), or a correction stated without comment (the user just gives the right value, symbol, or fact). Also use when the user tells you a skill, config, or instruction of his says or does the wrong thing ("the X skill should…", "remember that"), and when you catch your own mistake mid-task. After fixing the mistake, record a lesson so the same mistake doesn't happen again in future sessions.
---

# Learn from a correction

A correction is evidence of a blind spot. Fixing the instance helps this conversation; recording the lesson helps every future one. Do both, quickly, without derailing the user's actual work.

## 1. Fix it first

- **Check that the user is right** before agreeing. Re-read the source, re-derive the step, or re-run the code. If the user is mistaken, show why; don't record anything. If it's genuinely ambiguous, say what each reading implies.
- **Fix the instance:** give the corrected answer, or redo the edit. Acknowledge in one clause ("Right, I conflated X and Y."), no extended apology.
- **Look for the same mistake elsewhere** in what you've produced this session (other equations in the file, other call sites, other branches) and fix those too. Say what else you fixed.

## 2. Find the root cause

Ask why the mistake happened, not just what it was. Typical causes:
- **Didn't check:** stated something from memory instead of reading the file, the notes, the docs, or running the code.
- **Wrong default:** used a convention, notation, tool, or API from elsewhere instead of the user's or the repo's (e.g. `𝒜` for a σ-algebra instead of `Σ`, GNU `sed` flags on macOS).
- **Missed context:** ignored something the user said earlier, a file's existing style, or a constraint in `CLAUDE.md` or a skill.
- **Overgeneralized:** applied a rule outside the setting where it holds (dropped a hypothesis, assumed finite-dimensional, assumed a single-threaded path).
- **Skill gap:** a skill's instructions were missing, ambiguous, or wrong for this case.
- **One-off slip:** a typo, arithmetic slip, or misread number with no pattern behind it.

## 3. Decide whether it's worth recording

Record a lesson when the mistake could plausibly recur: a wrong default, a missed check, a misunderstood preference, a skill gap, a fact about the user's setup or notes or repo that you got wrong.

**Don't record** one-off slips with no generalizable rule, or anything already covered by an existing rule you simply failed to follow. In the second case, make the existing rule more prominent or more specific instead of adding a duplicate (e.g. move it up, bold it, add the concrete example that tripped you).

## 4. Write the lesson as a check

A good lesson is a rule future-you can act on at the moment the mistake would happen. Write it as:

```
- **<Imperative rule, specific enough to check>.** <Why, in one clause: what went wrong.> <Optional: a minimal wrong → right example.>
```

Examples:
- **Before using `sed -i` on macOS, write `sed -i ''`.** BSD sed treats the next argument as the backup suffix.
- **Cite the notes' label exactly as written; grep for it rather than guessing kebab-case.** Some labels are snake_case (`def:<words_with_underscores>`).
- **When a theorem in the notes assumes σ-finiteness, keep that hypothesis in the explanation.** Tonelli was applied to a non-σ-finite measure.

Avoid: narratives ("Earlier I made a mistake when…"), vague advice ("be more careful with notation"), and rules so narrow they'll never fire again.

## 5. Put it where it will be read

Pick the most specific place that will be loaded when the same situation comes up again. Global skills and references live in `~/dotfiles/claude/` (resolve `~/.claude/...` symlinks to their source before editing); the notes-only skills (`write-notes`, `clean-notes`, `audit-notes`) live in `~/mbahng-com/.claude/skills/`.

| The mistake was about… | Write the lesson to |
|---|---|
| Something a skill covers (it happened while a skill was active, or a skill *should* have prevented it) | That skill's `Gotchas` section, or the reference file for that topic (e.g. notation or notes-style slip → `claude/skills/_shared/notation.md` or `style.md`, which every notes skill reads). Edit the existing rule if one is close. |
| A general habit, preference, or tool behavior, not tied to one skill or repo | `~/dotfiles/claude/LESSONS.md`, under the matching heading (create the heading if needed). This file is imported by `CLAUDE.md`, so it's loaded every session. |
| A fact about one specific repo (its architecture, conventions, commands, gotchas) | The repo itself, by the sub-table below. |
| The user themselves (their background, how they want answers) | `~/dotfiles/claude/ME.md` (imported by `CLAUDE.md`, so loaded every session). |

**Repo facts go in the repo, not in auto-memory.** Auto-memory is keyed on the directory the session was launched from, not on the repo (`~/mbahng-com` already has 13 separate memory dirs, one per subdirectory), and it is local to one machine and unversioned, so a lesson saved there is invisible from a sibling directory, from the other machine, and to anyone else. Work down this list and take the first row that fits:

| The repo fact is… | Write it to |
|---|---|
| An invariant the code could enforce (a coupled config field, a wrong key, a sign convention a test can pin) | An assertion, a clear error, or a check script, so the mistake can't recur silently. That's a code change beyond the correction, so propose it; if the user agrees, the check is the lesson and no note is needed. |
| A procedure a project skill covers (launching, staging, cleanup, …) | That skill's `Gotchas` section, in `<repo>/.claude/skills/<skill>/SKILL.md`. Skills load only when their task comes up, so this is where most of a large repo's gotchas belong. |
| Local to one part of the codebase | A nested `CLAUDE.md` in that subdirectory (e.g. `src/model/CLAUDE.md`), which loads only when Claude works there. Create it if needed. |
| A trap or gotcha about this repo (generated or tracked-build files, a public repo, files another process writes, known-rough areas), or a rule about how to work in it that isn't a fact about its code and doesn't belong to one skill (a measuring habit, a workflow trap, a check to run before a kind of edit) | `<repo>/.claude/LESSONS.md`, under the matching heading (`## Traps` for gotchas), in the same format as the global file. The root `CLAUDE.md` imports it with `@.claude/LESSONS.md` (`init` sets that up); if the file is missing, create it and add the import. Repo-specific rules never go in `~/dotfiles/claude/LESSONS.md`. |
| Something every session in the repo needs (environment, cardinal rules, commands) | The repo's root `CLAUDE.md`, under the matching heading. Keep it lean: it costs context in every session. Traps and gotchas are not this row; they go in `.claude/LESSONS.md` above, so don't add a Traps section to `CLAUDE.md`. |
| A finding or result, not a rule (an experiment's outcome, a corrected conclusion) | Not a lesson. Put it in the repo's docs (e.g. `.claude/docs/findings.md`, listed in `.claude/README.md`) with at most a one-line pointer from `CLAUDE.md`. |
| Personal, machine-specific, or provisional | Auto-memory, as a `feedback` memory, saved from the session whose working directory is the repo root (not a subdirectory). |

Write committed files directly only in repos the user owns (his own remote, and he's the only or main committer, e.g. `ripe`, `mbahng-com`, `dotfiles`; check `git shortlog -sn` if unsure). In a shared repo, propose the edit and ask first; if he declines, fall back to auto-memory.

Before writing, read the target and check for an existing rule that already covers this. Merge into it rather than adding a near-duplicate. Keep each `LESSONS.md` short: if it grows past ~50 rules, propose moving clusters of rules into the skill they belong to.

## 6. Report in one line

After the corrected answer, add one line so the user can veto or adjust:

> Recorded: "<rule>" → `claude/skills/explain/references/math.md` (Gotchas).

Or, if nothing was recorded: no line at all. Don't commit; the user commits their dotfiles with `/commit`.

## Gotchas

- **`/commit` in `~/dotfiles` is the repo-level skill** (`~/dotfiles/.claude/skills/commit/`, branch routing), separate from the global `claude/skills/commit/`. A lesson about committing dotfiles goes in the repo-level one.
- **Don't let this hijack the conversation.** The user's question comes first; the lesson is one edit and one line, not a retrospective.
- **Don't record a lesson the user hasn't confirmed is a mistake** when it's really a preference you guessed at. If the correction is "I'd prefer X", that's still worth recording, but phrase it as the user's preference.
- **Several corrections in one session** may share one root cause. Look back at earlier lessons from this session and merge rather than adding one per instance.
