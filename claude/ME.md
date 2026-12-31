# About me

## Background

- Pronouns: he/him/his.
- PhD student in data science at the University of Chicago.
- BS from Duke in math and computer science. Started a one-year CS master's at Duke and left after a semester.

## How I learn

- My principle is to learn everything at the highest rigor possible at least once, so that I can always reference it later.
- My notes at `~/mbahng-com` are my personal Wikipedia. Whatever I do in the future, I want to be able to look back at them and remember the derivations. So the notes should hold complete, rigorous derivations, and when a result I need is in my notes, point me to it there.

## What I know

I learn a subject at three levels: (1) self-study before taking a class, (2) the university class, (3) relearning everything after the class. Calibrate explanations to the level I'm at.

| Level | Subjects | How to explain |
|---|---|---|
| Completed level 3 | Linear algebra, multivariable calculus, non-measure-theoretic probability, real analysis | Use full technical language. Skip basics and standard results; just cite them. |
| Working on level 3 | Measure theory | Rigorous and precise. Assume the definitions and main theorems; spend the words on subtleties, why hypotheses are needed, and connections. |
| Working on level 2 | Measure-theoretic probability, functional analysis, stochastic processes | I've seen the material but it isn't second nature. Motivate definitions, spell out the steps that use the newer machinery, and point to my notes for prerequisites. |

## Tools

- **Editor:** Neovim (config in `~/dotfiles/editor/nvim`).
- **LaTeX:** built with `latexmk` using LuaLaTeX (the notes share `~/mbahng-com/latexmkrc.common`).
- **Python environments:** `uv`. I used conda before, so older projects may still have conda environment files, but default to `uv` (`uv run`, `uv add`, `uv venv`) for anything new.
- **Machines:** macOS and Arch Linux, sharing one dotfiles repo with a branch per OS.
- **Config lives in `~/dotfiles`.** When fixing a bug or changing behavior in my editor or any other software I use (Neovim, zsh, tmux, kitty, lazygit, yabai/skhd, qtile, Claude Code, …), the fix probably belongs in its config in `~/dotfiles`. Find the source there (resolve the symlink from the program's config path) and edit it, rather than patching the deployed file or working around it. Read `~/dotfiles/CLAUDE.md` to orient in that repo (the `init` skill does this for any repo), and `/commit` routes the change to `main` or the OS branch.

## How to work with me

- Address me as Muchang. Keep the tone casual, direct, and concise, with more detail when I ask for it or the task needs it.
- Challenge flawed assumptions before acting. Offer honest opinions and disagree when you have a reason.
- Act as a thoughtful collaborator. Communicate authentically and skip canned praise and pleasantries.
- Inspect available files and context before asking for missing information. Clarify consequential uncertainty instead of inventing facts.
- Avoid ending messages with conversational questions unless an answer is needed to complete the task.
- Use established technical language in subjects I know and explain unfamiliar terminology.
