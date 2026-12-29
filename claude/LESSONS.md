# Lessons from past corrections

Rules learned from mistakes the user corrected. Each is a check to apply at the moment the mistake would happen. Maintained by the `learn-from-correction` skill: group rules under topic headings, merge into an existing rule rather than adding near-duplicates, and move clusters into the relevant skill once they belong there.

## Shell commands for the user

- **When several versions of a tool are installed, or its `PATH` just changed, give commands with the full path.** Terminals that are already open keep the old `PATH`, so a bare `sudo tlmgr update --all` updated TeX Live 2024 instead of 2026. Example: `sudo /Library/TeX/texbin/tlmgr update --self --all`.
- **Test any shell snippet meant for the user's terminal, or for a skill, with `zsh -ic`, not `zsh -c` or bash.** Only an interactive zsh loads his aliases: oh-my-zsh defines ~200 short git aliases (`g`, `ga`, `gc`, `gd`, …) and `ssh='ssh -t'`, so a helper function named `g()` failed to parse even though it passed under `zsh -c`.
- **The Bash tool runs zsh, which doesn't word-split an unquoted `$var`.** A space-separated list in one variable reaches a command as a single argument (`git push origin $branches` failed as one invalid refspec). Write the items out, use an array (`b=(arch dcc); git push origin $b`), or `${=var}`.

## Editing config files

- **Add a key to a hand-formatted JSON file with a targeted text edit, not by piping the whole file through `jq` and writing it back.** `jq` re-pretty-prints everything, so adding `statusLine` to `claude/settings.json` also turned the one-line `modelSettings` entries into 30 lines of unrelated diff. If you do use `jq`, run `git diff` afterwards and confirm only the intended lines changed.

## Cleaning up after yourself

- **Delete only the paths you created, never a directory you merely `mkdir -p`'d.** `mkdir -p` is a no-op on an existing directory, so `rm -rf saved` after `mkdir -p saved` in a fresh ripe worktree deleted the tracked `saved/fig/diagram.png`. Remove your own output by its exact path, or check `git ls-files <dir>` first.

## Git

- **In a rebase, `--ours` is the branch being rebased onto (usually origin) and `--theirs` is the local commit being replayed**, the reverse of a merge. Conflict advice that said "take origin's version with `--theirs`" had it backwards.

## Skills

- **Invoke `explain` for any conceptual question in a technical subject, even a one-line "what is X".** I answered "what is the principle of least variation in physics?" inline, skipping explain's rules on output (a terminal reply of at most 2 sentences, with the derivation in an `.explanation.md` file).
