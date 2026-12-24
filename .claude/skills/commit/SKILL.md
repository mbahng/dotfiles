---
name: commit
description: >-
  Commit all uncommitted changes in the dotfiles repo, routing cross-platform changes to main and folding OS-specific changes into one commit per program on the current OS branch (arch or mac), then rebase every other branch onto main and push everything to origin. Use when the user asks to commit their changes in ~/dotfiles, or invokes /commit there.
---

# Commit dotfiles changes across main and OS branches

This repo keeps shared config on `main` and OS-specific config on long-lived branches (`arch`, `mac`, plus older ones like `ubuntu`, `windows`, `dcc`) that sit on top of `main`. This skill builds on the user's global commit skill at `claude/skills/commit/SKILL.md` in this repo (also `~/.claude/skills/commit/SKILL.md`). Read that first. Everything in it still applies: group by purpose, split files by hunk, write informative messages, never change file contents, get approval before committing, and verify at the end. This file adds where each commit goes and what happens to the other branches.

**Push automatically.** Once the user approves the plan, commit, cherry-pick, rebase, and push without asking again. The global skill also pushes on approval; here the plan approval covers the force-pushes of rebased branches too.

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

- **[main], used on both systems:** `shell/zsh`, `shell/tmux`, `shell/bash`, `editor/nvim`, `editor/vim`, `lazygit`, `conda`, `claude/`, `.claude/`, `README.md`, `.gitignore` entries that apply everywhere, and nothing under `bin/`: it exists only on the OS branches, so a script that works on both has to be added to `main` as a new file (see "Files missing from `main`" below).
- **[arch]:** `qtile/`, `picom/`, `nitrogen/`, X11/Wayland, pacman/yay, systemd, and Linux-only paths or tools.
- **[mac]:** `yabai/`, `skhd/`, `hammerspoon/`, Homebrew paths (`/opt/homebrew`), `pbcopy`/`open`/macOS-only tools, and macOS-only aliases such as `python3`/`pip3` shims.
- **Decide by content, not by directory**, when a change could go either way: does this line make sense on the other OS? For example, a zsh alias that calls `pacman` is [arch] even though `.zshrc` is shared.
- **Files missing from `main`:** if a change is to a file that exists only on the OS branch (check with `git cat-file -e main:<path>`), a [main] commit has to add the whole file to main. Point that out in the plan instead of quietly moving it.
- **Unsure:** tag the group `[?]` and ask in the plan.

## 2b. OS branches keep one commit per program

This overrides the global skill's purpose-based grouping, **for OS-branch commits only** (`[main]` commits still follow the global skill). The goal is to keep the number of commits past `main` small and stable, and to make each one a complete answer to "what does this branch customize about program X?".

- Every commit past `main` on an OS branch covers one program or area: on `arch`: `qtile, picom, nitrogen`, `bin: custom scripts`, `zsh`, `zathura`; on `mac`: `yabai and skhd`, `hammerspoon`, `bin: custom scripts`, `zsh`. List them with `git log --format='%h %s' main..<os-branch>` and `git show --stat <sha>`.
- **Group OS-specific changes by program, not by purpose.** All new qtile changes (a bug fix, a new widget, a keybinding) go together, and they go *into the existing qtile commit*. Don't add new commits next to it.
- **Fold, don't append.** For each program group, find the existing OS-branch commit for that program. Its new content is that commit's changes plus the new hunks, and its message gets updated too.
- **New program:** if no commit exists for the program yet, add one new commit for it. Its subject is the program name or names, in the same short style.
- **Commit message for a program commit:** keep the short subject (the program names). The body is a bullet list of what the branch customizes for that program, one bullet per feature or fix, with the *why* when it isn't obvious. When folding, add or rewrite bullets for the new changes and keep the existing ones. The body should always describe the commit's whole current content, not just the latest edit.
- A `[main]` change never goes into a program commit, even when it touches the same program.

In the plan, show OS-branch changes as "fold into `<sha> <subject>`" or "new program commit", and give the full updated message for each.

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

**a. Commit on the OS branch.** Run `git reset -q`. Commit all [main] groups first, staging as the global skill describes, and note their shas (call them S1…Sn). Then make one temporary commit per OS-specific program group (each staged as its own group), and note which existing program commit each one folds into, or that it's a new program commit.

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

**c2. Fold the program groups into their program commits.** Rebuild the OS branch on a detached worktree at `main`, in the branch's existing commit order. Keep the stash or uncommitted files in the user's checkout untouched.

```bash
OLD=$(git rev-parse <os-branch>)
git worktree add --detach <tmp>/re main
# for each existing program commit P, in order:
git -C <tmp>/re cherry-pick -n P <temporary commits that fold into P...>
git -C <tmp>/re commit -F <updated message for P>
# then append new program commits, if any
NEW=$(git -C <tmp>/re rev-parse HEAD)
git diff --quiet $OLD $NEW && echo identical              # tree must match exactly
git worktree remove <tmp>/re
git reset --keep $NEW                                     # in the user's OS-branch checkout
```

If the trees differ, or a cherry-pick conflicts, abort, leave the OS branch at `$OLD` (the temporary commits on top are fine), and stop to report. A fold that conflicts usually means the new hunk depends on a commit that comes later. Ask whether to move the group or keep it as a separate commit.

**d. Rebase every other branch onto main**, one at a time:

```bash
git branch <b> origin/<b>                # only if no local branch exists yet
git worktree add <tmp>/<b> <b>
git -C <tmp>/<b> rebase main
git worktree remove <tmp>/<b>
```

- If the local `<b>` is strictly behind `origin/<b>`, fast-forward it first (`git branch -f <b> origin/<b>`). If they have diverged, skip that branch and report it.
- On conflict, run `git -C <tmp>/<b> rebase --abort`, remove the worktree, note that the branch failed, and **continue with the remaining branches**. Don't try to resolve the conflict.

**e. Push.** First check that each rebased branch has `main` as an ancestor (`git merge-base --is-ancestor main <b>`) and that `git worktree list` shows no temporary worktrees. Then:

```bash
git push origin main
git push --force-with-lease origin <os-branch> <b1> <b2> ...   # only branches that rebased cleanly
```

- Never force-push `main`. If the plain push of `main` is rejected (someone pushed in the meantime), stop and report instead of forcing it.
- Don't push branches that were skipped or whose rebase failed. Their remote stays as it was.
- If a `--force-with-lease` push is rejected, the remote moved since the fetch. Don't retry with `--force`. Report that branch and keep pushing the others.

## 5. Verify and report

After pushing:

```bash
git status --short                                     # only the files deliberately left out
git log --oneline --graph main <os-branch> <targets…> -n 40
git merge-base --is-ancestor main <b> && echo ok       # for each rebased branch
git worktree list                                      # no temporary worktrees left behind
git status -sb                                         # after pushing: OS branch matches origin
```

Report:
- the commits added to `main`, and for the OS branch, which program commits were updated (old → new sha) and which were created
- which branches were rebased, and which were skipped or failed and why (with the conflicting files)
- the starting shas, for recovery
- which branches were pushed, and any push that was rejected or skipped and why

## Gotchas

- **Rebasing rewrites every OS branch's SHAs.** Record the starting SHAs before step 4; they're the only easy way back (`git branch -f <b> <sha>`).
- **Never switch the user's checkout** to `main` or another branch; use worktrees in the scratchpad, and make sure `git worktree list` is clean at the end.
- **`~/.ssh/config` is not in this repo** and must never be added; the repo is public.
- **A rejected `--force-with-lease` means the remote moved.** Don't retry with `--force`; fetch, look at what changed, and report.
