# claude/

Global Claude Code configuration, symlinked into `~/.claude` on both machines (the `ln -sfn` lines are in the repo's top-level `README.md`), so it loads in every session in every project.

| Path | Linked as | What it is |
|---|---|---|
| `CLAUDE.md` | `~/.claude/CLAUDE.md` | Global instructions; imports `ME.md` and `LESSONS.md` |
| `ME.md` | (imported) | Who I am, what I know at which level, how I want answers |
| `LESSONS.md` | (imported) | Rules learned from corrections, kept by the `learn-from-correction` skill |
| `settings.json` | `~/.claude/settings.json` | Permissions, hooks, status line; OS-agnostic |
| `statusline.sh` | `~/.claude/statusline.sh` | The status line |
| `skills/` | `~/.claude/skills` | Global skills, plus `_shared/` reference files |
| `agents/` | `~/.claude/agents` | Subagent definitions |
| `diagrams/` | (not linked) | Delegation diagrams, shown under their skills below; drawn by `make_diagrams.py` |
| `hooks/` | (not linked) | Hook scripts referenced by absolute path, e.g. the temp-only write guard in `code-verifier`'s frontmatter |

A **skill** is a procedure that triggers on my intent and runs in the main session, where it sees the conversation and can stop to ask me. An **agent** runs in a fresh context and reports back once; each one here is justified by independence (it didn't write what it checks), isolation (a big read with a small answer), or restriction (it can't edit what it judges). The main session implements; agents look for problems.

In the diagrams, blue boxes run in the main session, orange are subagents, green is another skill, purple a script, yellow a decision left to me; solid arrows route or spawn, dashed arrows read, dotted arrows hand off to me.

## Shared References

In `~/dotfiles/claude/skills/_shared/`, read by the math skills, `proof-checker`, `prerequisite-mapper`, and (for `code-structure.md`) the building skills. Not skills themselves: no `SKILL.md`, never triggered.

- `notation.md`: my symbols by subject, plus the LaTeX conventions of my notes.
- `style.md`: how I structure and voice explanations.
- `notes.md`: how my notes are laid out, how to find a box, how to cite it, and the traps in reading them.
- `knowledge-dag.md`: which note may cite which, and §"Placing a new box", the procedure for where a missing result belongs.
- `code-structure.md`: how I lay out ML code (config, dataset, model, loss, optimizer, a `Trainer` subclass, registered in factories), measured from `ripe`'s branches; read by `implement`, `improve`, and `explain`'s code mode.

## Global Skills and Agents

In `~/dotfiles/claude/` (skills in `skills/`, agents in `agents/`), available in every repo.

### Initializing

#### `init` *(skill)*

1. *Procedure.* Orients the session in whatever repository it is in before an edit: reads the repo's `CLAUDE.md` files and README, checks that the repo has the standard `.claude/` scaffold (`skills/`, `agents/`, `README.md` with diagrams, `LESSONS.md` imported by the root `CLAUDE.md`, `docs/`) and creates what is missing in repos I own, reports drift between that README and the disk and fixes `.gitignore` for `.claude/settings.local.json`, checks the git state, branch model and work in flight (worktrees, stashes, running builds or jobs), maps the layout and entrypoints, finds the build, run and test commands, lists the repo's own skills, and reports a short overview.
2. *Repository details.* None are built in; they come from the repo. `~/dotfiles` keeps its own overview in `~/dotfiles/CLAUDE.md` (branch model, layout, the `claude/` symlinks, gotchas such as absolute `@` imports and `/config` replacing the `settings.json` symlink), which the skill reads like any other repo's.
3. *Why a skill.* Its whole job is to load the repo's structure into the main session, which is the session about to make the edit.
4. *Why not an agent.* An agent would be oriented in its own context, while the session doing the edit stays unoriented.

<p align="center"><img src="diagrams/init.png" width="546" alt="init delegation diagram"></p>

### Explaining Concepts

#### `search-notes` *(skill)*

1. *Procedure.* Finds where my notes cover something: works out the citing note and search terms, greps for each term, classifies every hit as citable or forward by the knowledge DAG, and reports each box with its file, line, label, and why it's relevant.
2. *Repository details.* It reads `_shared/notes.md` (grep recipe, citation format) and `_shared/knowledge-dag.md` every time. More than about five terms, or a project-wide map, goes to `prerequisite-mapper`, whose labels are re-grepped before reporting; a long map is written to `notes-map-<project>.explanation.md`.
3. *Why a skill.* A single lookup is a few greps, and my next question is usually about the box itself, so its content belongs in the main session.
4. *Why not an agent.* An agent would add a handoff and a re-check without saving any context. Only the large searches, where the grep output would outweigh the answer, go to `prerequisite-mapper`.

<p align="center"><img src="diagrams/search-notes.png" width="546" alt="search-notes delegation diagram"></p>

#### `explain` *(skill)*

1. *Procedure.* Explains a concept, a paper, or a codebase in my notation, citing my notes. It routes first to math or code mode, and math to clarify (the topic's box is already in my notes) or study (a new topic or a paper, over many follow-ups), then answers in the terminal or in a `<topic>.explanation.md` file.
2. *Repository details.* Math mode allows at most 2 sentences in the terminal and puts the rest in the file, using the templates in `assets/`; the `.explanation.md` suffix is globally gitignored by `~/dotfiles/git/ignore`, so these files never get committed. Study mode maps prerequisites through `prerequisite-mapper`, non-trivial derivations go to `proof-checker`, and code mode sends searches of a big repo to `Explore`.
3. *Why a skill.* It's a conversation that builds on what we just discussed over many follow-ups.
4. *Why not an agent.* An agent can neither take follow-ups nor see what I already asked. Only its isolable steps go to agents: prerequisite mapping, derivation checks, and codebase search.

<p align="center"><img src="diagrams/explain.png" width="546" alt="explain delegation diagram"></p>

### Building

#### `implement` *(skill)*

1. *Procedure.* Builds something new into the repo (a model, loss, trainer, dataset, or algorithm): pins the spec as math, reads the repo's shape and nearest sibling, shows a design for anything big, implements in dependency order, verifies, and reports deviations from the reference.
2. *Repository details.* The target shape is `_shared/code-structure.md` (config, dataset, model, loss, optimizer, a `Trainer` subclass, registered in the factories), and a narrower repo skill takes precedence. References come in through `search-notes` and `Explore`, each non-trivial component goes to `code-verifier` at level `run`, and the gotchas cover `ripe`'s `sum`-reduced losses, flipped sign conventions against protopnext, and YAML reading `1e-3` as a string.
3. *Why a skill.* Implementing needs the repo's context and my go-ahead on the design, and code edits are the main session's job.
4. *Why not an agent.* An agent would build without that context and couldn't stop to ask. Independence matters for checking, so that part goes to `code-verifier`.

<p align="center"><img src="diagrams/implement.png" width="546" alt="implement delegation diagram"></p>

#### `improve` *(skill)*

1. *Procedure.* Improves existing code on a metric I name (speed, memory, accuracy) through a measured loop: agree the metric and guardrails, baseline at least 3 times and profile, try one change at a time, keep only changes beating about twice the run-to-run spread, and verify what was kept.
2. *Repository details.* The Mac has no CUDA, so GPU numbers come from `arch` or the cluster through `remote`, and `ripe`'s profiler is `main.py --profile`. Kept changes go to `code-verifier` with the guardrail as the spec; changes are tuned on val, never test, and batch-size changes count as training-dynamics changes under `ripe`'s `sum`-reduced losses.
3. *Why a skill.* The metric and what must not change are agreed with me before any edit, and the edits are the main session's job.
4. *Why not an agent.* An agent could neither stop to agree them nor be trusted to edit unsupervised.

<p align="center"><img src="diagrams/improve.png" width="546" alt="improve delegation diagram"></p>

### Verifying and Fixing Things

#### `proof-checker` *(agent)*

1. *Procedure.* Adversarially checks one proof or derivation, given only its location and claim: reads the target, its setting, and every cited result, re-derives each step, hunts for counterexamples at the edges, and returns a verdict with findings ordered by severity.
2. *Repository details.* It opens cited boxes across all my notes rather than trusting memory of the theorem, uses §3 "Math check" of `~/mbahng-com/.claude/skills/audit-notes/SKILL.md` as its checklist and severity table, and checks forward references against `knowledge-dag.md`. Read-only, with Bash limited to greps, `pdftotext`, and small numeric checks; never a build.
3. *Why an agent.* A proof checked by the session that wrote it is anchored on the writer's reasoning, and a fresh context isn't.
4. *Why not a skill.* As a skill it would run in exactly the session that wrote the proof.

<p align="center"><img src="diagrams/proof-checker.png" width="546" alt="proof-checker delegation diagram"></p>

#### `learn-from-correction` *(skill)*

1. *Procedure.* After I correct a mistake: confirms I'm right, fixes the instance and the same mistake elsewhere, finds the root cause, and, if it could recur, writes a lesson as a checkable rule in the most specific place that will be read, reported in one line.
2. *Repository details.* General habits go to `~/dotfiles/claude/LESSONS.md`, repo-specific rules to that repo's `.claude/LESSONS.md`, facts about me to `ME.md`, skill-specific ones to that skill's Gotchas, and repo facts into the repo itself rather than auto-memory. A lesson about committing dotfiles goes in the repo-level `~/dotfiles/.claude/skills/commit/`, and nothing is committed.
3. *Why a skill.* The correction and what led to it exist only in this conversation.
4. *Why not an agent.* An agent with fresh context would never see them.

<p align="center"><img src="diagrams/learn-from-correction.png" width="546" alt="learn-from-correction delegation diagram"></p>

#### `code-verifier` *(agent)*

1. *Procedure.* Predicts each step of a piece of code, then traces it by hand (level `read`) or runs it on a tiny input (level `run`), rating each step expected, great, weird, or terrible, and reports bugs and weird behavior with proposed fixes and regression checks.
2. *Repository details.* A hook (`hooks/temp-only-writes.py`) limits its Write tool to its own temp directory, where it also tests configs as copies. A terrible step goes to the `debug` skill up to the root cause but not the fix, and a config smoke test goes to the repo's `dry-run` skill if it has one.
3. *Why an agent.* It didn't write the code, its harness output would flood the main session, and its Write tool can be locked down.
4. *Why not a skill.* As a skill it would be checking code in the session that wrote it.

<p align="center"><img src="diagrams/code-verifier.png" width="546" alt="code-verifier delegation diagram"></p>

#### `debug` *(skill)*

1. *Procedure.* Finds the root cause of a failure: reproduce it, shrink it to a failing test or script, localize where it first goes wrong, confirm the cause with an experiment, fix it at the root, and prove the fix.
2. *Repository details.* Python runs through `uv run`, and CUDA-only bugs are reproduced on `arch` or a `dcc-cs` GPU node through `remote`, since the Mac has none. Bugs in my editor or tool config are fixed at their source in `~/dotfiles`, and the read-only search across a big repo goes to `Explore`.
3. *Why a skill.* Debugging needs my error, my environment, and my answers along the way, and it ends with a fix.
4. *Why not an agent.* An agent can neither ask me questions mid-run nor make the fix, which is the main session's job.

<p align="center"><img src="diagrams/debug.png" width="546" alt="debug delegation diagram"></p>

### Utilities

#### `prerequisite-mapper` *(agent)*

1. *Procedure.* Searches my notes and returns exact citations, for a new topic (where it belongs, prerequisites I have, ones missing, dependencies the DAG lacks) or for a list of terms (where each is covered, best box first).
2. *Repository details.* It reads `_shared/notes.md` and `_shared/knowledge-dag.md` every time and places missing results by §"Placing a new box". It's called by `explain`'s study mode and by `search-notes` for large lookups, and its labels are re-grepped by the caller before use. Read-only.
3. *Why an agent.* Dozens of greps reduce to a short citation table.
4. *Why not a skill.* As a skill, all that search output would flood a long study session or project map.

<p align="center"><img src="diagrams/prerequisite-mapper.png" width="546" alt="prerequisite-mapper delegation diagram"></p>

#### `skill-builder` *(skill)*

1. *Procedure.* Creates, revises, or audits a skill: decides whether it should be a skill and where it lives, gathers real material, writes the description and body, validates it, trigger-tests it, and registers it.
2. *Repository details.* Global skills go in `~/dotfiles/claude/skills/`, project skills in `<repo>/.claude/skills/`, and shared references in `_shared/`. `scripts/validate_skill.py` checks the spec and links, `scripts/trigger_test.py` runs queries through `claude -p` with persistence off and file-writing tools denied, and new global skills are added to the skills row of `~/dotfiles/CLAUDE.md`.
3. *Why a skill.* A skill is built from this conversation's corrections and the workflow that worked.
4. *Why not an agent.* An agent with fresh context would have neither. Its trigger tests already run as separate `claude -p` processes, which gives independence where it matters.

<p align="center"><img src="diagrams/skill-builder.png" width="546" alt="skill-builder delegation diagram"></p>

#### `commit` *(skill)*

1. *Procedure.* Groups every uncommitted change into commits by purpose, splitting files by hunk, shows the plan with full messages, and after my approval commits and pushes without changing any file contents.
2. *Repository details.* A repo-level `.claude/skills/commit/SKILL.md` takes precedence where one exists. `~/dotfiles/.claude/skills/commit` is the dotfiles variant: it routes shared changes to `main`, folds OS-specific ones into one commit per program on `mac` or `arch`, rebases every other branch onto `main`, and force-pushes them with `--force-with-lease`.
3. *Why a skill.* It stops for my approval, and it needs to know why the changes were made to write the messages.
4. *Why not an agent.* An agent couldn't stop for approval, and with fresh context it wouldn't know why the changes were made.

<p align="center"><img src="diagrams/commit.png" width="546" alt="commit delegation diagram"></p>

#### `remote` *(skill)*

1. *Procedure.* Runs commands on, copies files to and from, and runs long jobs on my other machines over SSH, and diagnoses connection failures once before reporting.
2. *Repository details.* Hosts are `arch` (my desktop over Tailscale) and `dcc-cs` (SLURM; `dcc-cs-01`/`-02` for a specific login node with my tmux sessions). Every command uses `command ssh -T -o BatchMode=yes` to skip my `ssh='ssh -t'` alias; `arch` has no `rsync`, heavy work on `dcc-cs` goes through `sbatch`, and data lives in `/usr/project/xtmp/$USER` rather than the small home.
3. *Why a skill.* Its commands have real effects on my machines (killing a process, submitting a job) that I watch and approve.
4. *Why not an agent.* An agent can't stop to ask before one.

<p align="center"><img src="diagrams/remote.png" width="546" alt="remote delegation diagram"></p>

## Project Skills and Agents

Skills and agents that belong to one repository live in that repository and are documented there, with their diagrams:

- `~/mbahng-com/.claude/README.md`: the notes skills (`write-notes`, `audit-notes`, `clean-notes`, `fresh-build`).
- `~/Research/ripe/.claude/README.md`: the sweep skills (`launch-sweep`, `watch-sweeps`, `clean-runs`, `dry-run`) and the `check-sweep-spec` agent, which live on the `prototype` branch.
