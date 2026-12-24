---
name: remote
description: >-
  Run commands on, copy files to or from, or debug things on the user's other machines over SSH, mainly his Arch Linux desktop (`arch`) and the Duke CS cluster (`dcc-cs`, SLURM). Use when the user says "ssh into arch", "on my arch machine", "on the cluster", "on dcc", "run this on dcc-cs", "submit a job", "check my jobs / squeue", "copy this to arch", "sync results back", or asks about the state of a remote machine (GPU usage, disk, a running process, a config there). When code fails on a remote machine, use debug for the investigation and this skill for running commands there.
---

# Remote machines over SSH

Claude runs every command non-interactively through the Bash tool, so SSH has to work without a password, a 2FA prompt, or a TTY. Host details (address, user, options) live in `~/.ssh/config`, which isn't in the dotfiles repo; read it with `ssh -G <host>` when you need them, and refer to hosts by alias.

## Hosts

| Alias | Machine | Notes |
|---|---|---|
| `arch` | The user's Arch Linux desktop, reached over Tailscale (`mbarch` in `tailscale status`) | Same user setup as the Mac: `~/dotfiles` on the `arch` branch, qtile, zsh, Neovim, uv, tmux. Has an NVIDIA GPU (`nvidia-smi`). Key auth from the Mac is set up. |
| `dcc-cs` | Duke CS cluster login node (`login.cs.duke.edu`, load-balanced across `compsci-login-01/02`) | SLURM (`sbatch`, `srun`, `squeue`, `sinfo`); main partitions `compsci` and `compsci-gpu`. Shared `/home` is small and nearly full; put data, checkpoints and environments in the project scratch space `/usr/project/xtmp/$USER`. |
| `dcc-cs-01`, `dcc-cs-02` | A specific CS login node (`compsci-login-01/02`) | The user keeps `tmux` sessions on a particular login node, and `dcc-cs` assigns a node at random. To reach an existing session or process, find which node it's on (`tmux ls` on each) and use that node's alias; start new long-lived sessions on a named node too, and tell the user which. |

## 1. Run commands

Always this form:

```bash
command ssh -T -o BatchMode=yes -o ConnectTimeout=10 <host> 'bash -lc "<command>"'
```

- `command ssh` skips the user's zsh alias `ssh='ssh -t'`, and `-T` overrides `RequestTTY yes` in the config. Without both, SSH tries to allocate a TTY and warns or hangs.
- `BatchMode=yes` makes auth failures fail fast instead of waiting for a password prompt Claude can't answer.
- `bash -lc` gives a login shell. On `dcc-cs` that sets the user's `PATH` (`~/.neovim/bin` etc.); on `arch` it doesn't add `~/.local/bin` or `~/dotfiles/bin` (those come from `.zshrc`), so call tools there by full path or use `zsh -ic`. Escape `$` that should expand remotely (`\$HOME`).
- For anything multi-line, send a heredoc instead of nesting quotes:
  ```bash
  command ssh -T -o BatchMode=yes <host> bash -l <<'EOF'
  cd /usr/project/xtmp/$USER/proj
  git status --short
  EOF
  ```
- Batch related commands into one SSH call; each connection to `dcc-cs` costs a second or two.

## 2. Move files

- `rsync -az --info=progress2 <src> <host>:<dst>` (and the reverse) for directories, with `dcc-cs`. It needs rsync on both ends, and `arch` doesn't have it (see Gotchas): use `scp -r` there, or ask the user before installing it (`sudo pacman -S rsync`). Add `--dry-run` first when the destination already has files, and never use `--delete` without the user's go-ahead.
- `scp <host>:<path> <local>` is fine for a single small file.
- Respect `.gitignore`-style excludes for code (`--exclude .git --exclude __pycache__ --exclude .venv`), and don't sync large data into `dcc-cs` home.

## 3. Long-running work

- **`dcc-cs`: never run heavy compute on the login node.** Submit with `sbatch` (write the script to scratch, show it to the user before submitting a job that requests GPUs or long time limits), or use `srun --pty` only when the user is driving interactively. Check with `squeue -u $USER`, `sacct -j <id> --format=JobID,State,Elapsed,MaxRSS`, and the job's output file. `sinfo -s` shows current partition load.
- **`arch`:** start long jobs in a detached tmux session so they survive the SSH call: `mkdir -p ~/logs && tmux new -d -s <name> '<command> 2>&1 | tee ~/logs/<name>.log'`. Check with `tmux ls` and the log file.
- Tell the user how to attach themselves (`! ssh arch` then `tmux attach -t <name>`), since Claude can't hold an interactive session.

## 4. Interactive sessions are the user's

Claude can't type passwords or Duo codes, or drive an interactive shell. When the user needs one, suggest they run it with the `!` prefix:
- `! ssh arch`, `! ssh dcc-cs`, or `! ssh dcc-cs-01` / `! ssh dcc-cs-02` to reattach to a tmux session on that node (`tmux attach -t <name>`)
- `! remote <user>@<host>`: the Mac's `remote` script (`~/dotfiles/bin/remote`, mac branch, on PATH via `~/.local/bin`) reverse-forwards port 2489 for `lemonade` clipboard sharing with remote Neovim. lemonade isn't installed on the Mac right now (`~/.local/bin/lemonade` is a dangling symlink), so clipboard forwarding won't work until it's reinstalled; say so if the user relies on it.

## When it fails

Diagnose once, report, and stop; don't retry in a loop.

| Symptom | Likely cause | What to tell the user |
|---|---|---|
| `Permission denied (publickey,password)` on `arch` | The Mac's key was removed from `arch`'s `~/.ssh/authorized_keys`, or a new machine is connecting | Run `! ssh-copy-id arch` once from that machine (asks for the Arch password). |
| `Permission denied` on `dcc-cs` | The Mac's key isn't accepted there (removed, or a new machine), or Duke wants 2FA | Run `! ssh-copy-id dcc-cs` once; if it's a 2FA prompt, the user has to run the command interactively. |
| Timeout or `No route to host` on `arch` | Desktop asleep/off or Tailscale down | Check `tailscale status` locally: is `mbarch` listed and not offline? |
| `command not found` remotely | Non-login shell, or tool not installed there | Retry with `bash -lc`; if still missing, say so rather than installing anything. |

## Gotchas and rules

- **A bare `ssh host cmd` hangs or warns about the TTY:** the zsh alias `ssh='ssh -t'` and `RequestTTY yes` in the config both force one. Always `command ssh -T`.
- **`dcc-cs` lands on a random login node,** so a tmux session you started earlier may be on the other one; use `dcc-cs-01`/`-02`.
- **`arch` has no `rsync` and no `hostname`** (use `uname -n`); **`dcc-cs` has no `uv`** on the login PATH.
- **Remote commands are real.** Ask before anything destructive or hard to undo: `rm`, overwriting files, `rsync --delete`, killing processes, `scancel`, `git push`/`reset` in a remote repo, package installs or system changes (`pacman`, `sudo`).
- **The cluster is shared.** Don't hog login nodes, don't submit large job arrays or long GPU requests without confirming, and clean up scratch files you created.
- **Config on `arch` lives in its `~/dotfiles` (branch `arch`).** Fix it at the source there, following `init-session`, not in the deployed file. Shared config belongs on `main`; mention that it then needs committing (`/commit` from either machine) so both machines get it.
- **Don't print secrets** from remote machines (tokens in env vars, `~/.ssh`, credential files), and don't copy them to the Mac.
