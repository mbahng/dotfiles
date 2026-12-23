---
name: commit
description: Commit all uncommitted changes in the dotfiles repo, routing cross-platform changes to main and OS-specific changes to the current OS branch (arch or mac), then rebase every other branch onto main and push everything to origin. Use when the user asks to commit their changes in ~/dotfiles, or invokes /commit there.
---

# Commit dotfiles changes across main and OS branches

This repo keeps shared config on `main` and OS-specific config on long-lived branches (`arch`, `mac`, plus older ones like `ubuntu`, `windows`, `dcc`) that sit on top of `main`. This skill builds on the user's global commit skill at `claude/skills/commit/SKILL.md` in this repo (also `~/.claude/skills/commit/SKILL.md`). Read that first. Everything in it still applies: group by purpose, split files by hunk, write informative messages, never change file contents, get approval before committing, and verify at the end. This file adds where each commit goes and what happens to the other branches.

**Push automatically.** Once the user approves the plan, commit, cherry-pick, rebase, and push without asking again. This overrides the global skill's "don't push unless asked". The plan approval covers the force-pushes of rebased branches too.

## 1. Preflight

```bash
uname -s                       # Darwin → mac; Linux + /etc/arch-release → arch
git branch --show-current
git status                     # make sure no rebase, merge, or cherry-pick is in progress
git fetch origin               # updates remote-tracking refs only
```

- **OS branch:** `mac` on macOS, `arch` on Arch Linux. For any other OS, stop and ask.
- **Current branch:** it should be the OS branch. If it isn't (for example the user is on `main`, or on the wrong OS's branch), stop and ask which branch they meant.
- **`main`:** if local `main` is behind `origin/main`, fast-forward it (`git branch -f main origin/main`, which is only safe when strictly behind; check with `git merge-base --is-ancestor main origin/main`). If they have diverged, stop and ask.
- **Rebase targets:** every branch except `main` and the OS branch, both local and remote-only (`git branch -a`). For each one, note how many commits it is ahead of and behind `main`.
- **Record starting shas** for `main`, the OS branch, and every rebase target. They go in the plan, so any branch can be restored with `git branch -f <branch> <sha>`.

## 2. Sort each change as shared or OS-specific

After grouping by purpose as the global skill describes, tag each group **[main]** or **[arch]/[mac]**. Sort at the hunk level: a shared file can still contain OS-only lines.

- **[main], used on both systems:** `shell/zsh`, `shell/tmux`, `shell/bash`, `editor/nvim`, `editor/vim`, `lazygit`, `conda`, `claude/`, `.agents/`, `README.md`, `.gitignore` entries that apply everywhere, and `bin/` scripts that work on both.
- **[arch]:** `qtile/`, `picom/`, `nitrogen/`, X11/Wayland, pacman/yay, systemd, and Linux-only paths or tools.
- **[mac]:** `yabai/`, `skhd/`, `hammerspoon/`, `sketchybar/`, `ubersicht/`, Homebrew paths (`/opt/homebrew`), `pbcopy`/`open`/macOS-only tools, and macOS-only aliases such as `python3`/`pip3` shims.
- **Decide by content, not by directory**, when a change could go either way: does this line make sense on the other OS? For example, a zsh alias that calls `pacman` is [arch] even though `.zshrc` is shared.
- **Files missing from `main`:** if a change is to a file that exists only on the OS branch (check with `git cat-file -e main:<path>`), a [main] commit has to add the whole file to main. Point that out in the plan instead of quietly moving it.
- **Unsure:** tag the group `[?]` and ask in the plan.

## 3. Plan and approval

Show the global skill's plan (full messages, files, hunks, files left out), split into sections:

1. **Commits for `main`**, in order.
2. **Commits for `<os-branch>`**, in order.
3. **Rebases onto the new `main`:** the OS branch first, then each other branch with its ahead/behind counts. Warn about branches far behind `main` (like `ubuntu` or `windows`), because they will probably hit conflicts.
4. **Pushes:** `main` (fast-forward) and a `--force-with-lease` push for the OS branch and every other branch that rebases cleanly.
5. **Starting shas** for recovery.

Stop and wait for approval. Don't stage, commit, cherry-pick, rebase, or push anything before the user approves. After approval, run every step through the push without stopping again, unless something below says to stop.

## 4. Execute

Work from the OS-branch checkout. Use temporary worktrees for other branches so the user's working tree, including any files left uncommitted, is never switched away. Put worktrees in a scratch or temp directory outside the repo.

**a. Commit on the OS branch.** Run `git reset -q`. Commit all [main] groups first, then the [arch]/[mac] groups, staging as the global skill describes. Note the shas of the [main] commits (call them S1…Sn).

**b. Move the shared commits to main.**

```bash
git worktree add <tmp>/main main
git -C <tmp>/main cherry-pick S1 ... Sn
git worktree remove <tmp>/main
```

If a cherry-pick conflicts (usually because the shared file has OS-branch-only context), run `git -C <tmp>/main cherry-pick --abort`, remove the worktree, and stop. Report which commit failed and ask the user whether to resolve it together or keep that change on the OS branch. Never resolve conflicts without the user.

**c. Rebase the OS branch onto main.**

```bash
git rebase --autostash main
```

Git drops S1…Sn here because they are already on `main`. `--autostash` puts back any uncommitted files the user chose to leave out. On conflict, run `git rebase --abort` and stop to report.

**d. Rebase every other branch onto main**, one at a time:

```bash
git branch <b> origin/<b>                # only if no local branch exists yet
git worktree add <tmp>/<b> <b>
git -C <tmp>/<b> rebase main
git worktree remove <tmp>/<b>
```

- If the local `<b>` is strictly behind `origin/<b>`, fast-forward it first (`git branch -f <b> origin/<b>`). If they have diverged, skip that branch and report it.
- On conflict, run `git -C <tmp>/<b> rebase --abort`, remove the worktree, note that the branch failed, and **continue with the remaining branches**. Don't try to resolve the conflict.

**e. Push.** Push only after the verify checks in step 5 pass (each rebased branch has `main` as an ancestor, no stray worktrees):

```bash
git push origin main
git push --force-with-lease origin <os-branch> <b1> <b2> ...   # only branches that rebased cleanly
```

- Never force-push `main`. If the plain push of `main` is rejected (someone pushed in the meantime), stop and report instead of forcing it.
- Don't push branches that were skipped or whose rebase failed. Their remote stays as it was.
- If a `--force-with-lease` push is rejected, the remote moved since the fetch. Don't retry with `--force`. Report that branch and keep pushing the others.

## 5. Verify and report

Run these before the push in step 4e, then once more after it:

```bash
git status --short                                     # only the files deliberately left out
git log --oneline --graph main <os-branch> <targets…> -n 40
git merge-base --is-ancestor main <b> && echo ok       # for each rebased branch
git worktree list                                      # no temporary worktrees left behind
git status -sb                                         # after pushing: OS branch matches origin
```

Report:
- the commits added to `main` and to the OS branch
- which branches were rebased, and which were skipped or failed and why (with the conflicting files)
- the starting shas, for recovery
- which branches were pushed, and any push that was rejected or skipped and why
