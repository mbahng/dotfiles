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

## Measuring and comparing

- **When comparing two code paths, construct both arms from one seeded initialisation and assert they agree where the flag is a no-op.** Anything random that is not under test will otherwise be read as the effect: a ProtoTree A/B over `log_probabilities` built the tree once per arm, so the leaves drew different random parameters, and the arms' soft logits and argmax "disagreed". Reseeding identically showed the real discrepancy was a clean factor of e on the path probabilities — a different and much more specific bug. A difference that is large, everywhere, and in no clear pattern is usually the harness, not the code.

- **A harness that exits 0 has not proved it ran the thing you are measuring — check the work it did, not just its status.** Peak-memory dry runs of every ProtoPNet-family config returned a number and exit 0 while never entering the joint phase, because the harness forced `push_every: 1` and that trainer spends a push epoch *instead of* a training epoch. The measurements understated peak VRAM by 4.7x (1.5 GB against 7.0 GB). The tell was in the output all along: 13-20 s per config against 288 s for a classifier, and 3 epochs against 120. Before trusting a measurement, assert the cheap invariant that says the path ran — epoch count, wall time against a sibling, or the phase name in the log.

- **A search's best-so-far is a function of its budget, so compare best-of-N against best-of-N, and never score the gap against a noise floor measured at a different N.** A 5-trial Bayes sweep was called 4.6-8.0 points worse than its control and "5-8x the noise floor"; the control had run 13-16 trials, and the floor invoked was the spread between two *finished* sweeps' best trials, i.e. the variance of best-of-many. Recomputed at matched budget the gap was 2.4-6.3 points against a best-of-5 replicate spread of 2.0 -- 1.2-2.2x, suggestive rather than conclusive. Before quoting a gap between two searches, get the trial count on both sides and truncate the mature one; if the losing trials were pruned off disk, the run tracker still has them.

- **When two measurements of "the same quantity" disagree, suspect the instrument before the environment.** Recorded per-backbone VRAM peaks attributed to an A5000 read 7.4-8.6 GB for VGG where a local run measured 12.0 GB, which looked like a 24 GB card behaving differently from a 16 GB one. Measuring `max_memory_allocated`, `max_memory_reserved` and nvidia-smi's per-process figure in one process reproduced *both* numbers on one card: live tensors 7.41/8.04/8.66 GB against the allocator pool plus CUDA context at 12.8-13.3 GB. Neither number was wrong and no A5000 was involved. Name the instrument beside any memory figure you record.

## Recording findings

- **Before writing a causal explanation into a durable record — a `CLAUDE.md`, a results table, a commit message — run the one check that could refute it.** An explanation that confirms a risk you flagged earlier feels already-verified and is the most dangerous kind: a low sweep score was attributed to the undersized `--trialtime` predicted at launch, but counting epoch directories showed six of seven trials ran the full schedule, so the trunk was simply weak. State the measurement, or mark the explanation as untested.

## Git

- **To drop one commit from the middle of a branch while moving it, keep the original upstream: `git rebase --onto <new> <old-base> <branch>` and skip that commit, never `--onto <new> <the-commit>`.** The second form replays only the commits *after* it, so `--onto main-next 2a3232d transformer` would have silently dropped the `gpt2` commit sitting below the logger fix. Check `git log <new>..<branch>` afterwards.
- **In a rebase, `--ours` is the branch being rebased onto (usually origin) and `--theirs` is the local commit being replayed**, the reverse of a merge. Conflict advice that said "take origin's version with `--theirs`" had it backwards.

## Skills

- **Invoke `explain` for any conceptual question in a technical subject, even a one-line "what is X".** I answered "what is the principle of least variation in physics?" inline, skipping explain's rules on output (a terminal reply of at most 2 sentences, with the derivation in an `.explanation.md` file).
