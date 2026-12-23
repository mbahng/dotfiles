---
name: init-session
description: Use at the start of a session working anywhere in ~/dotfiles (or one of its subdirectories) to get oriented before making changes. Covers what the repo is, how it's laid out, and conventions to follow. Trigger on phrases like "what's in this repo", "get me up to speed", starting a fresh session in this repo, or before editing dotfiles for the first time in a conversation.
---

# dotfiles repo overview

`~/dotfiles` is mbahng's personal Arch Linux + qtile configuration repo: plain config files plus a README pointing to a GitHub Wiki for setup guides and troubleshooting notes. There is no build system and no tests — changes take effect by symlinking a file into its real location (see README for the pattern, e.g. `ln -s ~/dotfiles/conda/condarc ~/.condarc`) and, for shell/WM configs, reloading or restarting the relevant program.

## Layout

| Dir | Contents |
|---|---|
| `bin/` | Personal utility scripts (`lap`, `vimtex`, `vstex`, `cs`, `vpn`, `desk`, `kakaotalk`, `wechat`, `run`, `template`) — likely symlinked onto `$PATH` |
| `qtile/` | qtile window manager config: `config.py` (main config), `autostart.sh`, `mouse_sens.sh`, `quit_spokenly.sh`, `glossary.py`, `commands.md`. Ignore `__pycache__/` and `.mypy_cache/` |
| `shell/` | `zsh/.zshrc`, `bash/.bashrc`/`.bash_profile`/`.bash_logout`, `tmux/.tmux.conf` |
| `editor/` | `nvim/` (Lua config under `lua/`, `init.lua`, `after/`, `ftplugin/`, lazy.nvim-managed plugins per `lazy-lock.json`, has its own README) and `vim/.vimrc` |
| `terminal_emulator/` | `kitty/kitty.conf`, `alacritty/alacritty.yml` + `.toml` |
| `lazygit/config.yml`, `picom/picom.conf`, `nitrogen/` (`nitrogen.cfg`, `bg-saved.cfg`), `zathura/zathurarc` | Single-app configs |
| `conda/` | `condarc` plus several exported environment YAMLs (`ember.yml`, `blade.yml`, `pca.yml`, `protopnext.yml`, `pytorch-base.yml`) |
| `agents/` | Harness-agnostic coding-agent config, symlinked into each harness: `AGENTS.md` (→ `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`; formatting preferences — no 80-col hard-wrapping, 2-space indent unless a file already uses something else) `claude/settings.json` (Claude Code only, → `~/.claude/settings.json`), and `skills/` (→ `~/.claude/skills`, `~/.agents/skills`; this skill, plus `skills/synced/` which mirrors Anthropic's bundled skills like `pdf`, `pptx`, `xlsx`, `docx`, `skill-creator`, `morning`, `google-workspace`, `import-memory` — don't hand-edit `synced/`, it's managed externally) |
| `.claude/` | Claude Code local settings (`settings.local.json`) for the dotfiles repo itself |

## Conventions

- Config files are edited in place in the repo, not in their symlinked destination — always resolve `~/.whatever` back to its source under `~/dotfiles/` before editing.
- qtile config changes generally need a qtile restart/reload to take effect; shell configs need a new shell or `source`.
- Treat `__pycache__/`, `.mypy_cache/`, and other generated/cache dirs under e.g. `qtile/` as noise, not content.
- Follow `agents/AGENTS.md` formatting rules repo-wide when editing code/config/LaTeX: no fixed-column hard-wrapping, 2-space indent by default (match existing file style when it differs).
