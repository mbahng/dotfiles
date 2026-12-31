Rules learned from corrections in this repo, kept by `learn-from-correction`.

## Traps

- **`@` imports in `claude/CLAUDE.md` must be absolute** (`@~/dotfiles/claude/ME.md`). A relative `@ME.md` resolves against `~/.claude/` when the file is loaded through the symlink, and silently imports nothing.
- **Claude Code writes to `settings.json`** (via `/config`) and may replace the `~/.claude/settings.json` symlink with a plain file. If `ls -la ~/.claude/settings.json` isn't a link, copy the changes into `claude/settings.json` and relink.
- **claude.ai skill sync is off** (`"syncClaudeAiSkills": false` in `claude/settings.json`), so Anthropic's example skills (`docx`, `pdf`, `pptx`, …) no longer land in `claude/skills/synced/`; Claude Code moves any leftovers to `claude/skills/.trash/`. Both folders are gitignored; don't edit them, and don't remove that setting unless the user wants those skills back.
- **Tracked junk on `main`:** `editor/.DS_Store` and `editor/nvim/nvim.log` are committed, and `.DS_Store` isn't in `.gitignore`. Don't commit more of them.
- **The repo is public.** `~/.ssh/config`, keys and anything machine-private stay out of it (`.ssh/` is gitignored for that reason).
- **macOS has BSD tools:** `sed -i ''`, no GNU-only flags.
