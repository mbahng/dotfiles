---
name: commit
description: >-
  Commit all current uncommitted changes in a git repository as a series of commits grouped by purpose, not by the order the edits were made, each with a message that explains what was done, then push once the user approves the plan. Use when the user asks to commit their changes, commit everything, "commit all of this", clean up their working tree into commits, or invokes /commit.
---

# Commit all changes, grouped by purpose

Turn every uncommitted change in the repository (staged, unstaged, and untracked) into a series of commits, then push them. Group changes by **what they are for**, not by when they were made or which file they are in. Every commit gets a message that tells a future reader what changed and why.

## Principles

- **Only the current repo.** Commit and push in the repository that contains the working directory (`git rev-parse --show-toplevel`), and nowhere else. Never `cd` into, commit in, or push another repository, even if this session edited files there or the user's changes mention one; submodules are left alone too. If changes elsewhere look like they need committing, say so at the end and let the user run `/commit` from that repo.
- **One purpose per commit.** A commit is one logical change: a feature, a fix, a refactor, a config tweak, a docs update. Changes that serve the same purpose go together even when they are spread across many files.
- **Split files when needed.** One file can hold changes for different purposes. Split it by hunk and put each hunk in the commit it belongs to. A file is not one unit.
- **Not chronological.** The order the user made the edits doesn't matter. Order the commits so each one makes sense on its own: put foundations first (a helper, a dependency, a renamed function) and the changes that use them after.
- **Informative messages.** The message says what was done and, when it isn't obvious, why. "Update config.py" or "misc changes" is never enough.
- **Never change file contents.** This skill only stages and commits. It never edits, reverts, formats, or deletes the user's files. After the last commit, the working tree must match what it was at the start.

## Repo-specific commit skills

Before anything else, check the repo root (`git rev-parse --show-toplevel`) for a repo-level commit skill at `.claude/skills/commit/SKILL.md`. If one exists, read it and follow it. It builds on this skill, and wherever the two conflict (branch routing, pushing, message style), the repo skill wins.

## Workflow

### 1. Survey

```bash
git status --short
git diff HEAD --stat
git diff HEAD          # all tracked changes, staged + unstaged
git log --oneline -15  # existing message style
```

Read every untracked file that is going to be committed, or at least enough of it to know what it is for. If the diff is large, read it file by file instead of all at once.

If anything is already staged, treat it as a hint that the user wanted those changes together, not as a rule.

### 2. Flag files that shouldn't be committed

Don't commit these. List them for the user at the end:
- Likely secrets: `.env*`, credentials, tokens, private keys, `*.local.json` settings that hold personal or machine-specific data.
- Generated or cache output that should be in `.gitignore`: `__pycache__/`, `.mypy_cache/`, `node_modules/`, build artifacts, editor swap files, large binaries, and macOS `.DS_Store` files.

If a gitignore entry is clearly missing, suggest adding one. Don't add it unless the user asks.

### 3. Plan the groups

Sort every remaining change, down to the hunk, into purpose groups. For each group, decide:
- a short label for its purpose
- the files, and the specific hunks for files that are split
- where it goes in the commit order

Good groups look like "add tmux pane-navigation keybindings", "fix qtile autostart race with picom", "switch kitty font to JetBrains Mono". Bad groups look like "changes to config.py" or "Tuesday's edits".

Rules of thumb:
- A refactor and a behavior change in the same area are two commits: refactor first, then the behavior change.
- Formatting- or whitespace-only changes get their own commit, kept apart from real changes.
- A new file and the edits that wire it in (imports, config entries, keybindings) go in the same commit.
- Don't make tiny commits for their own sake. If a set of small changes really shares one purpose, keep it as one commit.

Show the plan to the user as a numbered list of commits in order. For each one, give the full proposed commit message and its files (mark split files "(partial)" and say which hunks go where). Include the list of files being left out. **Stop and wait for the user to approve.** Don't stage or commit anything until they do. Approving the plan also authorizes the push in step 7, so don't ask again before pushing. If they ask for changes (regroup, reorder, reword, leave something out), revise the plan and show it again. Wait for approval again unless the changes were trivial wording edits.

### 4. Stage and commit each group in order

Only after approval: run `git reset -q` first (this unstages only and leaves files alone) so staging starts from a clean index.

**Whole files:** `git add -- <paths>` (this also handles untracked files and deletions).

**Part of a file:** interactive `git add -p` isn't available, so build a patch and apply it to the index:

```bash
git diff -- path/to/file > full.patch          # write patches to a temp/scratch dir, not the repo
# copy it to group.patch, keeping the file header plus only the hunks for this group
git apply --cached --recount group.patch
git diff --cached -- path/to/file   # check that exactly the intended hunks are staged
```

For an untracked file that needs splitting, run `git add -N <file>` first so it appears in `git diff`.

If one hunk mixes two purposes and can't be cleanly split by lines, put it in the group it mostly serves and mention that in the final summary. Don't edit the working tree to force a split.

Before each commit, check `git diff --cached --stat` against the plan for that group. Then commit, passing the message through a heredoc so the formatting survives:

```bash
git commit -F - <<'EOF'
Subject line here

Body here.
EOF
```

### 5. Commit message format

- **Subject:** imperative mood ("Add", "Fix", "Remove", "Refactor"), about 50–72 characters, no trailing period. Say what changed in concrete terms: name the program, feature, or behavior.
- **Body**, which can be left out for truly self-explanatory changes: what was done and why, plus anything non-obvious (a tradeoff, a workaround, what the old behavior was). Write each paragraph as one unwrapped line. Bullet points are fine when listing several related edits.
- **Match the repo's style.** If `git log` shows a convention such as `feat:`/`fix:` prefixes, a `scope: message` format, or lowercase subjects, follow it.
- Base the message on the actual diff. Don't describe things that aren't in the commit, and don't guess at motives the diff doesn't support.

Examples:

```
Add vim-style pane navigation to tmux

Bind prefix + h/j/k/l to select-pane so moving between panes matches the nvim window bindings.
```

```
Fix qtile autostart launching picom before the compositor config is linked
```

### 6. Verify and report

```bash
git status --short     # should be empty apart from the files deliberately skipped
git log --oneline <start-sha>..HEAD
```

Note the starting `HEAD` sha in step 1 so this range can be shown. If `git status` still lists changes you didn't mean to leave out, a hunk was missed. Commit it in the group it belongs to, or ask the user.

Report:
- the commits made: subject plus a one-line summary of each
- any files deliberately left uncommitted, and why
- any mixed hunks that were put into a single group
- the result of the push (step 7)

### 7. Push

The user's approval of the plan covers pushing, so push right after verifying, without asking again:

```bash
git push               # current branch to its upstream
```

- If the push is rejected because the remote is ahead, run `git pull --rebase` and push again. If the rebase conflicts, stop and ask.
- If the branch has no upstream, or the repo skill or `CLAUDE.md` gives different push rules (which remote, which branch, pull first), follow those. If it's unclear where the branch should go, ask.
- Never force-push unless the repo skill says to.
- Don't push if the user said not to, or approved only the commits.

## Gotchas

- **`git add -p` and other interactive flags don't work here;** stage hunks by building a patch and `git apply --cached --recount` (step 4).
- **An untracked file only shows up in `git diff` after `git add -N`;** you need that before splitting it by hunk.
- **Write patches to the scratchpad, never the repo,** or they end up in the next commit.
- **A pre-commit hook may reformat files.** If the working tree differs from the start after committing, report it instead of committing the hook's changes silently.
