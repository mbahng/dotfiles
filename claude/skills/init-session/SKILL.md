---
name: init-session
description: >-
  Use when starting a session or a first edit anywhere in ~/dotfiles (or one of its subdirectories) to get oriented before making changes. Covers what the repo is, the main + per-OS branch model, how it's laid out, and conventions to follow. Trigger on phrases like "what's in this repo", "get me up to speed", starting a fresh session in this repo, or before editing dotfiles for the first time in a conversation.
---

# dotfiles repo overview

`~/dotfiles` is Muchang's personal configuration repo for two machines, a Mac and an Arch Linux box: plain config files plus a README pointing to a GitHub Wiki for setup notes. The repo is public on GitHub. There is no build system and no tests: changes take effect by symlinking a file into its real location (patterns in the README, e.g. `ln -sfn ~/dotfiles/claude/CLAUDE.md ~/.claude/CLAUDE.md`) and reloading or restarting the program.

## Branches

- **`main`** holds config shared by both machines.
- **`mac`** and **`arch`** are long-lived OS branches that sit on top of `main`, with one commit per program for OS-specific config. Older OS branches (`ubuntu`, `windows`, `dcc`) exist on origin and are kept rebased but not actively used.
- Check the current branch first (`git branch --show-current`): it should match the OS (`uname -s`: Darwin → `mac`, Linux → `arch`). The files you see depend on it.
- Commits go through the repo-level commit skill (`.claude/skills/commit/`), which routes shared changes to `main`, folds OS-specific ones into the right program commit, rebases every branch, and pushes.

## Layout

**Shared (`main`)**

| Path | Contents |
|---|---|
| `shell/` | `zsh/.zshrc`, `bash/` (`.bashrc`, `.bash_profile`, `.bash_logout`), `tmux/.tmux.conf`. OS-specific zsh lines live in the OS branch's `zsh` commit. |
| `editor/` | `nvim/` (Lua config: `init.lua`, `lua/`, `after/`, `ftplugin/`, lazy.nvim plugins pinned in `lazy-lock.json`, own README) and `vim/.vimrc` |
| `terminal_emulator/` | `kitty/kitty.conf`, `alacritty/alacritty.toml` (+ legacy `.yml`) |
| `lazygit/config.yml` | lazygit config |
| `git/ignore` | Global gitignore, linked as `~/.config/git/ignore` (git's default excludes path; `core.excludesfile` is unset). Ignores `*.explanation.md` from the `explain` skill. |
| `conda/` | `condarc` plus exported environment YAMLs. Legacy: Python environments are now managed with `uv`. |
| `claude/` | Global Claude Code config, symlinked into `~/.claude` (see below) |
| `.claude/skills/commit/` | Repo-level commit skill for this repo's branch routing |
| `README.md`, `.gitignore` | Symlink commands; ignores (`claude/skills/synced/`, `claude/skills/.trash/`, `opencode/`, …) |

**`mac` only**

| Path | Contents |
|---|---|
| `yabai/yabairc`, `skhd/skhdrc` | Tiling window manager and its hotkey daemon |
| `hammerspoon/init.lua` | Hammerspoon automation |
| `bin/` | Mac scripts (`remote`) |

**`arch` only**

| Path | Contents |
|---|---|
| `qtile/` | qtile window manager: `config.py`, `autostart.sh`, `mouse_sens.sh`, `quit_spokenly.sh`, `glossary.py`, `commands.md`. Ignore `__pycache__/`, `.mypy_cache/`. |
| `picom/`, `nitrogen/`, `zathura/` | Compositor, wallpaper, PDF viewer |
| `bin/` | Linux scripts (`lap`, `vimtex`, `vstex`, `cs`, `vpn`, `desk`, `kakaotalk`, `wechat`, `run`, `template`) |

## `claude/`: global Claude Code config

Everything here is symlinked into `~/.claude` on both machines and loads in every Claude Code session, in every project.

| Path | Link | Contents |
|---|---|---|
| `CLAUDE.md` | `~/.claude/CLAUDE.md` | Global instructions: imports `ME.md` and `LESSONS.md` (absolute `@~/dotfiles/claude/...` paths, so they resolve through the symlink), standards, formatting rules, pointers to the notation/style references and the `learn-from-correction` skill |
| `ME.md` | (imported) | Who Muchang is, what he knows at which level, tools, and how he wants answers |
| `LESSONS.md` | (imported) | Rules learned from past corrections, maintained by `learn-from-correction` |
| `settings.json` | `~/.claude/settings.json` | Shared by both OSes; the sound hooks branch on `uname` (`afplay` on macOS, `paplay` on Linux). Keep it OS-agnostic rather than forking it per branch. |
| `skills/` | `~/.claude/skills` | Global skills: `explain` (also reads papers, as study mode), `search-notes`, `implement`, `improve`, `debug`, `remote`, `commit`, `learn-from-correction`, `skill-builder` (creates and audits skills; validator and trigger test in its `scripts/`), `init-session`. `skills/_shared/` holds `notation.md` and `style.md` (the user's notation and style for any math, in any repo), `notes.md` (how to find and cite a box in his notes), `code-structure.md` (how he lays out ML code) and `knowledge-dag.md` (which notes may cite which, and where a missing result belongs); it has no `SKILL.md`, so it isn't a skill. The notes-only skills (`write-notes`, `clean-notes`, `audit-notes`) live in the notes repo at `~/mbahng-com/.claude/skills/`.  |
| `agents/` | `~/.claude/agents` | Subagent definitions: `proof-checker` (adversarial proof check), `prerequisite-mapper` (maps a new topic's prerequisites in the notes), both read-only, and `code-verifier` (predict-then-run checks of code; its frontmatter hook limits Write to a temp directory). |
| `hooks/` | (not linked) | Hook scripts referenced by absolute path from agent frontmatter or `settings.json`, e.g. `temp-only-writes.py`. |
| `statusline.sh` | `~/.claude/statusline.sh` | The status line script, referenced from `settings.json`. |
| `README.md`, `diagrams/` | (not linked) | Skills-vs-agents rationale and one delegation diagram per global skill and agent; regenerate the PNGs with `uv run claude/diagrams/make_diagrams.py` after changing one of them. |

## Conventions

- Window-manager config needs a reload (`yabai --restart-service`, `skhd --restart-service`, Hammerspoon reload, or qtile restart); shell config needs a new shell or `source`.
- Treat `__pycache__/`, `.mypy_cache/`, and other generated or cache dirs as noise.

## Gotchas

- **`@` imports in `claude/CLAUDE.md` must be absolute** (`@~/dotfiles/claude/ME.md`). A relative `@ME.md` resolves against `~/.claude/` when the file is loaded through the symlink, and silently imports nothing.
- **Claude Code writes to `settings.json`** (via `/config`) and may replace the `~/.claude/settings.json` symlink with a plain file. If `ls -la ~/.claude/settings.json` isn't a link, copy the changes into `claude/settings.json` and relink.
- **claude.ai skill sync is off** (`"syncClaudeAiSkills": false` in `claude/settings.json`), so Anthropic's example skills (`docx`, `pdf`, `pptx`, …) no longer land in `claude/skills/synced/`; Claude Code moves any leftovers to `claude/skills/.trash/`. Both folders are gitignored; don't edit them, and don't remove that setting unless the user wants those skills back.
- **Tracked junk on `main`:** `editor/.DS_Store` and `editor/nvim/nvim.log` are committed, and `.DS_Store` isn't in `.gitignore`. Don't commit more of them.
- **The repo is public.** `~/.ssh/config`, keys and anything machine-private stay out of it (`.ssh/` is gitignored for that reason).
- **macOS has BSD tools:** `sed -i ''`, no GNU-only flags.
