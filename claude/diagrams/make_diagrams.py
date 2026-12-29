# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib"]
# ///
"""Render the delegation diagrams for the skills and agents into this directory.

Usage: uv run claude/diagrams/make_diagrams.py [name ...] [--out DIR]
  names: explain, write-notes, audit-notes, search-notes, debug, commit, remote,
         learn-from-correction, skill-builder, init-session, proof-checker,
         prerequisite-mapper, code-verifier, implement, improve, clean-notes,
         fresh-build, check-sweep-spec, launch-sweep, watch-sweeps,
         clean-runs, dry-run (default: all)

Each diagram is hand-laid-out on a 14 x 10.4 grid. Edit the node coordinates in its function after changing a skill, then rerun and look at the PNG.
"""
import sys
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parent
# Project diagrams belong to their project. mbahng-com's default into its checkout here;
# ripe's skills live on arch, so its diagrams need --out (then copy them to ripe/.claude/diagrams/).
MBAHNG_COM = Path.home() / 'mbahng-com' / '.claude' / 'diagrams'
HOME_DIR = {'write-notes': MBAHNG_COM, 'audit-notes': MBAHNG_COM, 'clean-notes': MBAHNG_COM, 'fresh-build': MBAHNG_COM}
RIPE = {'check-sweep-spec', 'launch-sweep', 'watch-sweeps', 'clean-runs', 'dry-run'}
KINDS = {  # fill, edge, linestyle
  'skill': ('#dbe8f7', '#2f5d8a', '-'),
  'step': ('#eef3fa', '#2f5d8a', '-'),
  'agent': ('#fde7d4', '#b35c1e', '-'),
  'other': ('#dcf0e0', '#2e7d45', '-'),
  'script': ('#ece4f5', '#6a4a8c', '-'),
  'you': ('#fff4cc', '#9a7400', '-'),
  'shared': ('#ececec', '#555555', '-'),
}
LEGEND = [('main-session file or step', 'step'), ('subagent (fresh context)', 'agent'), ('another skill', 'other'), ('script', 'script'), ('your decision', 'you'), ('shared reference files', 'shared')]
EDGE = {'route': ('#444444', '-'), 'read': ('#777777', '--'), 'hand': ('#2e7d45', ':')}


class Diagram:
  def __init__(self, title, subtitle):
    self.fig, self.ax = plt.subplots(figsize=(14, 10.4), dpi=170)
    self.ax.set_xlim(0, 14); self.ax.set_ylim(-0.75, 10.4); self.ax.axis('off')
    self.ax.text(7, 10.2, title, ha='center', fontsize=17, weight='bold', color='#222')
    self.ax.text(7, 9.82, subtitle, ha='center', fontsize=10, color='#555')
    self.n = {}

  def node(self, key, x, y, title, sub='', kind='step', w=3.1, h=0.95):
    f, e, ls = KINDS[kind]
    self.ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle='round,pad=0.04,rounding_size=0.12', fc=f, ec=e, lw=1.6, ls=ls))
    lines = sub.split('\n') if sub else []
    off = 0.1 * len(lines)
    self.ax.text(x, y + off, title, ha='center', va='center', fontsize=11.2, weight='bold', color=e)
    for i, line in enumerate(lines):
      self.ax.text(x, y + off - 0.24 * (i + 1) - 0.02, line, ha='center', va='center', fontsize=8.4, color='#333')
    self.n[key] = (x, y, w, h)

  Anchor = str | tuple[float, float]  # 'b' 't' 'l' 'r' side of a node, or an explicit (x, y)

  def _pt(self, key: str, side: 'Diagram.Anchor'):
    x, y, w, h = self.n[key]
    if isinstance(side, tuple): return side
    return {'b': (x, y - h/2), 't': (x, y + h/2), 'l': (x - w/2, y), 'r': (x + w/2, y)}[side]

  def edge(self, a: str, b: str, label: str = '', kind: str = 'route', sa: 'Diagram.Anchor' = 'b', sb: 'Diagram.Anchor' = 't', rad=0.0, lx=0.0, ly=0.0):
    c, ls = EDGE[kind]
    pa, pb = self._pt(a, sa), self._pt(b, sb)
    self.ax.add_patch(FancyArrowPatch(pa, pb, arrowstyle='-|>', mutation_scale=14, lw=1.4, color=c, linestyle=ls, connectionstyle=f'arc3,rad={rad}', shrinkA=2, shrinkB=2))
    if label: self.ax.text((pa[0] + pb[0])/2 + lx, (pa[1] + pb[1])/2 + ly, label, fontsize=8.3, ha='center', va='center', color=c, bbox=dict(fc='white', ec='none', pad=1.2))

  def elbow(self, pts, label, lx, ly, kind='read'):
    c, ls = EDGE[kind]
    xs, ys = zip(*pts)
    self.ax.plot(xs[:-1], ys[:-1], ls=ls, lw=1.4, color=c)
    self.ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle='-|>', mutation_scale=14, lw=1.4, color=c, linestyle=ls, shrinkB=2))
    if label: self.ax.text(lx, ly, label, fontsize=8.3, color=c, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.2))

  def shared(self, files='notation.md  ·  style.md  ·  notes.md  ·  knowledge-dag.md (+ Placing a new box)', title='~/.claude/skills/_shared/'):
    self.node('shared', 7, 0.85, title, files, 'shared', w=8.8, h=0.95)

  def save(self, name):
    ax = self.ax
    for i, (t, k) in enumerate(LEGEND):
      x = 0.15 + (i % 4) * 3.5; y = -0.3 if i < 4 else -0.62
      f, e, ls = KINDS[k]
      ax.add_patch(FancyBboxPatch((x, y - 0.1), 0.32, 0.2, boxstyle='round,pad=0.02', fc=f, ec=e, lw=1.2, ls=ls))
      ax.text(x + 0.45, y, t, fontsize=8.4, va='center')
    ax.text(13.85, -0.62, 'solid: routes/spawns · dashed: reads · dotted: hands off', fontsize=8, va='center', ha='right', color='#555')
    out = Path(OUT_OVERRIDE) if OUT_OVERRIDE else HOME_DIR.get(name, OUT)
    out.mkdir(parents=True, exist_ok=True)
    self.fig.savefig(out / f'{name}.png', bbox_inches='tight', facecolor='white')
    plt.close(self.fig)
    print(out / f'{name}.png')


def explain():
  d = Diagram('explain', 'clarify a known topic, study a new one or a paper, or explain code')
  d.node('sk', 7, 8.9, 'explain  (SKILL.md)', 'route: math or code', 'skill', w=3.4)
  d.node('math', 4.5, 7.45, 'references/math.md', 'shared math rules: rigor, citing, checking', w=3.5)
  d.node('code', 10.5, 7.45, 'references/code.md', 'module graph → chronological walk', w=3.5)
  d.node('clar', 2.4, 5.65, 'clarify.md', 'box already in notes · 1-3 greps inline', w=3.2)
  d.node('study', 6.6, 5.65, 'study.md', 'new topic or a paper\nheader + roadmap file', w=3.2, h=1.05)
  d.node('expl', 10.5, 5.65, 'Explore agent', 'big code investigations only', 'agent', w=3.2)
  d.node('pc', 2.9, 3.4, 'proof-checker', 'path + lines + claim, no reasoning', 'agent', w=3.3)
  d.node('pm', 7.1, 3.4, 'prerequisite-mapper', 'read-only · returns cited prerequisites', 'agent', w=3.3)
  d.node('wn', 11.2, 3.4, 'write-notes skill', 'when you want it in your notes', 'other', w=3.1)
  d.shared('notation.md  ·  style.md  ·  notes.md  ·  knowledge-dag.md  ·  code-structure.md (code mode)')
  d.edge('sk', 'math', 'math'); d.edge('sk', 'code', 'code')
  d.edge('math', 'clar', 'facet of a known topic', lx=-0.35); d.edge('math', 'study', 'teach me / paper', lx=0.4)
  d.edge('code', 'expl', 'many files', lx=0.55)
  d.edge('clar', 'study', 'switch mid-topic', kind='read', sa='r', sb='l', ly=0.22)
  d.edge('clar', 'pc', 'non-trivial derivation', lx=-0.55); d.edge('study', 'pc')
  d.edge('study', 'pm', 'once, at start', lx=0.6)
  d.edge('study', 'wn', 'hand off\n(you run it)', kind='hand', sa='r', sb='l', lx=0.1)
  d.edge('pm', 'shared', kind='read'); d.edge('pc', 'shared', kind='read', rad=0.15)
  d.elbow([(2.75, 7.45), (0.35, 7.45), (0.35, 0.85), (2.6, 0.85)], 'reads\nevery\ntime', 0.35, 4.5)
  d.elbow([(12.25, 7.45), (13.65, 7.45), (13.65, 0.85), (11.4, 0.85)], 'notation,\nstyle', 13.65, 4.5)
  d.save('explain')


def write_notes():
  d = Diagram('write-notes', 'draft new material into ~/mbahng-com in your style')
  d.node('sk', 7, 8.9, 'write-notes  (SKILL.md)', 'project skill in ~/mbahng-com', 'skill', w=3.6)
  d.node('loc', 2.3, 7.2, '1. Locate and read', 'target section, preamble,\nDAG ancestors, git status', w=3.4, h=1.15)
  d.node('link', 7, 7.2, "2. Link, don't redefine", 'search every note (notes.md),\nplace by "Placing a new box"', w=3.6, h=1.15)
  d.node('wr', 11.7, 7.2, '3. Write', 'motivation → boxes → proofs\noutline first if ≥ a subsection', w=3.4, h=1.15)
  d.node('you', 2.6, 5.2, 'you decide', 'ancestor-note edits, new DAG\nedges, a long section\'s outline', 'you', w=3.6, h=1.15)
  d.node('ver', 11.7, 5.2, '4. Verify', 'check proofs → lint → build → diff', w=3.4)
  d.node('cn', 2.3, 3.1, 'clean-notes skill', 'for problems in\nyour existing text', 'other', w=2.9, h=1.15)
  d.node('lint', 5.9, 3.1, 'clean_notes.py check', 'labels, links,\nforward-links', 'script', w=2.9, h=1.15)
  d.node('build', 9.0, 3.1, 'build_notes.py', 'skips a note under\nyour -pvc build', 'script', w=2.9, h=1.15)
  d.node('pc', 12.3, 3.1, 'proof-checker', 'each new proof · label or\nline range + claim only', 'agent', w=2.9, h=1.15)
  d.shared()
  d.node('src', 2.3, 8.9, '0. Find the source', '"that paper": newest *.explanation.md,\nreuse its study header', w=3.8, h=1.15)
  d.edge('sk', 'src', sa='l', sb='r'); d.edge('src', 'loc'); d.edge('loc', 'link', sa='r', sb='l'); d.edge('link', 'wr', sa='r', sb='l')
  d.edge('link', 'you', 'proposes', kind='hand', sa=(6.2, 6.62), sb=(3.4, 5.78), lx=0.2, ly=0.15)
  d.edge('wr', 'you', 'outline first', kind='hand', sa=(10.6, 6.62), sb=(4.4, 5.5), rad=0.12, lx=0.6, ly=-0.05)
  d.edge('wr', 'ver')
  d.edge('ver', 'lint', '2', sa=(10.9, 4.72), sb='t', ly=0.15); d.edge('ver', 'build', '3', sa=(11.3, 4.72), sb='t', lx=0.15, ly=0.1)
  d.edge('ver', 'pc', '1', sa=(12.3, 4.72), sb='t', lx=0.2)
  d.edge('pc', 'shared', kind='read', sa='b', sb=(11.4, 1.1), rad=-0.15)
  d.edge('lint', 'cn', 'findings in\nyour text', kind='hand', sa='l', sb='r', ly=0.0)
  d.elbow([(0.6, 7.2), (0.35, 7.2), (0.35, 0.85), (2.6, 0.85)], 'reads\nevery\ntime', 0.35, 2.0)
  d.save('write-notes')


def audit_notes():
  d = Diagram('audit-notes', 'review a note as a referee · never edits, never builds')
  d.node('sk', 7, 8.9, 'audit-notes  (SKILL.md)', 'project skill in ~/mbahng-com', 'skill', w=3.6)
  d.node('sur', 3.2, 7.2, 'Survey  (whole note)', 'inventory, maturity map,\nstructure, then math check', w=3.6, h=1.15)
  d.node('aud', 10.8, 7.2, 'Audit  (named part)', 'math check only, every step', w=3.6)
  d.node('inv', 2.2, 5.2, 'clean_notes.py check', 'forward-links vs the DAG', 'script', w=3.0)
  d.node('mc', 7, 5.2, 'Math check  (§3)', 'definitions, results, proofs,\nexamples · severity table', w=3.4, h=1.15)
  d.node('sn', 12.0, 5.2, 'search-notes skill', 'missing result: is it\nin an ancestor note?', 'other', w=3.0, h=1.15)
  d.node('pc', 4.2, 3.1, 'proof-checker', 'large scope: one per section\nor group of long proofs', 'agent', w=3.4, h=1.15)
  d.node('rep', 11.6, 3.1, 'report', 'audit-<note>.explanation.md\n→ next steps per skill', w=3.3, h=1.15)
  d.shared()
  d.edge('sk', 'sur', 'whole note', lx=-0.4); d.edge('sk', 'aud', 'box / section', lx=0.45)
  d.edge('sur', 'inv', 'inventory', lx=-0.5); d.edge('sur', 'mc', lx=0.3); d.edge('aud', 'mc')
  d.edge('mc', 'sn', 'routes', kind='hand', sa='r', sb='l', ly=0.2)
  d.edge('mc', 'pc', 'splits (large scope)', sa=(6.0, 4.62), sb=(3.8, 3.68), lx=-0.35, ly=0.12)
  d.edge('pc', 'mc', 'reads §3 checklist', kind='read', sa=(4.8, 3.68), sb=(7.0, 4.62), lx=0.95, ly=-0.12)
  d.edge('mc', 'rep', 'findings', sa=(8.0, 4.62), sb='t', lx=0.4, ly=0.12)
  d.elbow([(1.4, 6.62), (0.35, 6.62), (0.35, 0.85), (2.6, 0.85)], 'reads\nevery\ntime', 0.35, 2.4)
  d.edge('pc', 'shared', kind='read', rad=0.1)
  d.save('audit-notes')


def search_notes():
  d = Diagram('search-notes', 'find where your notes already cover what you are working on')
  d.node('sk', 7, 8.9, 'search-notes  (SKILL.md)', 'global skill', 'skill', w=3.4)
  d.node('dq', 3.2, 7.2, '1a. A direct question', '"do my notes have Hoeffding?"\nname, synonyms, key objects', w=3.6, h=1.15)
  d.node('pj', 10.8, 7.2, '1b. The current project', 'read its entry points, list the\nmath it uses, one term per item', w=3.6, h=1.15)
  d.node('au', 2.2, 5.2, 'audit-notes skill', 'missing result: is it\nin an ancestor note?', 'other', w=3.0, h=1.15)
  d.node('se', 7, 5.2, '2. Search and classify', 'a few terms: inline (notes.md recipe)\ncitable or forward, by the DAG', w=3.7, h=1.15)
  d.node('pm', 11.8, 5.2, 'prerequisite-mapper', 'term list + uses + citing note\nreturns cited hits, gaps', 'agent', w=3.3, h=1.15)
  d.node('rep', 3.0, 3.1, '3. Report', 'grouped by topic, DAG order,\nmismatches and gaps', w=3.3, h=1.15)
  d.node('file', 7.2, 3.1, 'notes-map-<project>', '.explanation.md, for a\nlong project-wide map', w=3.3, h=1.15)
  d.node('you', 11.3, 3.1, 'you decide', 'a needed result lives only\nforward: add a DAG edge?', 'you', w=3.3, h=1.15)
  d.shared()
  d.edge('sk', 'dq', 'a question', lx=-0.4); d.edge('sk', 'pj', 'a project', lx=0.4)
  d.edge('dq', 'se', sa='b', sb=(6.3, 5.78)); d.edge('pj', 'se', sa='b', sb=(7.7, 5.78))
  d.edge('au', 'se', 'routes', kind='hand', sa='r', sb='l', ly=0.2)
  d.edge('pj', 'pm', '> ~5 terms', sa=(11.8, 6.62), sb='t', lx=0.65)
  d.edge('pm', 'se', 'labels re-grepped', sa='l', sb='r', ly=0.2)
  d.elbow([(13.45, 5.2), (13.75, 5.2), (13.75, 0.85), (11.4, 0.85)], '', 0, 0)
  d.edge('se', 'rep', sa=(6.0, 4.62), sb='t', rad=0.1)
  d.edge('rep', 'file', 'if long', sa='r', sb='l', ly=0.2)
  d.edge('se', 'you', 'proposes', kind='hand', sa=(8.0, 4.62), sb='t', rad=-0.1, lx=0.45)
  d.elbow([(1.4, 7.2), (0.35, 7.2), (0.35, 0.85), (2.6, 0.85)], 'reads\nevery\ntime', 0.35, 2.0)
  d.save('search-notes')


def debug():
  d = Diagram('debug', 'find a failure\'s root cause with evidence, fix it there, prove it with a test')
  d.node('sk', 7, 8.9, 'debug  (SKILL.md)', 'global skill', 'skill', w=3.4)
  d.node('rp', 2.3, 7.2, '1. Reproduce', 'exact command and error,\nsee it fail yourself', w=3.3, h=1.15)
  d.node('sh', 7, 7.2, '2. Shrink', 'a failing test or a tiny\ninput that still fails', w=3.3, h=1.15)
  d.node('lo', 11.7, 7.2, '3. Localize', 'git bisect, binary-search\nthe pipeline\'s state', w=3.3, h=1.15)
  d.node('rm', 2.3, 5.1, 'remote skill', 'GPU-only or cluster\nfailures (no CUDA here)', 'other', w=3.3, h=1.15)
  d.node('rc', 7, 5.1, '4. Root cause', 'a falsifiable claim, confirmed\nby flipping only that thing', w=3.5, h=1.15)
  d.node('ex', 11.7, 5.1, 'Explore agent', 'large repo: read-only trace,\nreturns the call path', 'agent', w=3.3, h=1.15)
  d.node('fx', 2.6, 3.0, '5. Fix and prove', 'smallest change, test passes,\nsame bug elsewhere?', w=3.5, h=1.15)
  d.node('rep', 7, 3.0, '6. Report', 'symptom, cause file:line,\nfix, test, skipped stages', w=3.3, h=1.15)
  d.node('you', 11.4, 3.0, 'you decide', 'destructive or slow steps;\na cause outside the scope', 'you', w=3.3, h=1.15)
  d.edge('sk', 'rp'); d.edge('rp', 'sh', sa='r', sb='l'); d.edge('sh', 'lo', sa='r', sb='l')
  d.edge('rp', 'rm', 'only remotely', lx=0.7)
  d.edge('lo', 'ex', 'many modules', lx=0.7)
  d.edge('lo', 'rc', sa=(10.6, 6.62), sb=(7.8, 5.68))
  d.edge('rc', 'fx', sa=(6.0, 4.52), sb='t')
  d.edge('fx', 'rep', sa='r', sb='l')
  d.edge('rc', 'you', 'asks / reports', kind='hand', sa=(8.0, 4.52), sb='t', lx=0.6)
  d.save('debug')


def commit():
  d = Diagram('commit', 'commit every change as commits grouped by purpose, then push once you approve the plan')
  d.node('sk', 7, 8.9, 'commit  (SKILL.md)', 'global skill', 'skill', w=3.4)
  d.node('rs', 2.3, 7.2, 'repo commit skill', 'if .claude/skills/commit exists\n(dotfiles: main vs OS branch)', 'other', w=3.4, h=1.15)
  d.node('sv', 7, 7.2, '1. Survey', 'status, full diff,\nthe log\'s message style', w=3.2, h=1.15)
  d.node('fl', 11.7, 7.2, '2. Flag', 'secrets, caches, binaries\nleft out and listed', w=3.2, h=1.15)
  d.node('pl', 7, 5.1, '3. Plan the groups', 'one purpose per commit,\nsplit files by hunk', w=3.4, h=1.15)
  d.node('you', 11.7, 5.1, 'you approve', 'the numbered plan with every\nmessage; covers the push', 'you', w=3.4, h=1.15)
  d.node('st', 2.6, 3.0, '4–5. Stage and commit', 'patch per group, git apply\n--cached; never edits files', w=3.6, h=1.15)
  d.node('vf', 7, 3.0, '6. Verify', 'tree unchanged,\nnothing missed', w=3.0, h=1.15)
  d.node('ps', 11.4, 3.0, '7. Push', 'pull --rebase if behind,\nnever force', w=3.2, h=1.15)
  d.edge('sk', 'sv'); d.edge('sk', 'rs', 'follow it first', sa=(6.0, 8.42), sb='t', lx=-0.3)
  d.edge('sv', 'fl', sa='r', sb='l'); d.edge('fl', 'pl', sa=(10.6, 6.62), sb=(7.8, 5.68))
  d.edge('pl', 'you', 'shows plan', kind='hand', sa='r', sb='l', ly=0.2)
  d.edge('pl', 'st', 'once approved', sa=(6.0, 4.52), sb='t', lx=-0.5)
  d.edge('st', 'vf', sa='r', sb='l'); d.edge('vf', 'ps', sa='r', sb='l')
  d.save('commit')


def remote():
  d = Diagram('remote', 'run commands and move files on arch and the Duke CS cluster, non-interactively')
  d.node('db', 2.6, 8.9, 'debug skill', 'GPU-only failures', 'other', w=3.0)
  d.node('sk', 7, 8.9, 'remote  (SKILL.md)', 'global skill', 'skill', w=3.4)
  d.node('run', 2.3, 7.0, '1. Run commands', 'command ssh -T BatchMode\nbash -lc, batched per call', w=3.4, h=1.15)
  d.node('mv', 7, 7.0, '2. Move files', 'rsync to dcc-cs,\nscp to arch (no rsync)', w=3.2, h=1.15)
  d.node('lg', 11.7, 7.0, '3. Long-running work', 'dcc-cs: sbatch, never login\narch: detached tmux + log', w=3.5, h=1.15)
  d.node('you', 4.6, 4.8, 'you approve', 'rm, kill, scancel, push,\nGPU or long sbatch jobs', 'you', w=3.4, h=1.15)
  d.node('it', 9.4, 4.8, 'you run it', 'interactive or 2FA:\n! ssh arch, tmux attach', 'you', w=3.4, h=1.15)
  d.node('fail', 12.3, 3.0, 'on failure', 'diagnose once, tell you\nthe fix, no retry loop', w=2.9, h=1.15)
  d.shared('arch (Tailscale, NVIDIA)  ·  dcc-cs (SLURM login)  ·  dcc-cs-01 / -02 (a specific login node, for tmux)', title='~/.ssh/config hosts (not in dotfiles)')
  d.edge('db', 'sk', 'uses', kind='hand', sa='r', sb='l', ly=0.2)
  d.edge('sk', 'run', sa=(6.0, 8.42), sb='t'); d.edge('sk', 'mv'); d.edge('sk', 'lg', sa=(8.0, 8.42), sb='t')
  d.edge('run', 'you', 'destructive', kind='hand', sa=(3.0, 6.42), sb=(3.6, 5.38), lx=-0.75)
  d.edge('lg', 'you', 'big jobs', kind='hand', sa=(10.6, 6.42), sb=(5.6, 5.38), lx=0.3, ly=0.15)
  d.edge('lg', 'it', 'attach yourself', kind='hand', sa=(11.5, 6.42), sb=(10.2, 5.38), lx=0.85)
  d.edge('lg', 'fail', sa=(12.9, 6.42), sb='t')
  d.edge('run', 'shared', kind='read', sa=(1.4, 6.42), sb=(2.6, 1.33))
  d.save('remote')


def learn_from_correction():
  d = Diagram('learn-from-correction', 'fix the mistake, then record the lesson where it will be read; ends with one line: Recorded: <rule> → <file>')
  d.node('tr', 2.6, 8.9, 'a correction', 'you push back, or a validator,\ntest, or review agent catches it', 'you', w=3.6, h=1.15)
  d.node('sk', 8.6, 8.9, 'learn-from-correction', 'global skill', 'skill', w=3.6)
  d.node('fx', 2.3, 7.0, '1. Fix it first', 'check you\'re right, fix it,\nsame mistake elsewhere?', w=3.4, h=1.15)
  d.node('rc', 7, 7.0, '2. Root cause', 'didn\'t check, wrong default,\nmissed context, skill gap', w=3.4, h=1.15)
  d.node('wr', 11.7, 7.0, '3. Worth recording?', 'could it plausibly recur?', w=3.2)
  d.node('no', 6.2, 5.0, 'no new rule', 'one-off slip: nothing\nalready covered: sharpen it', w=3.4, h=1.15)
  d.node('ck', 11.2, 5.0, '4. Write it as a check', 'imperative rule + why,\nmerged into a close one', w=3.6, h=1.15)
  d.node('t1', 2.0, 2.9, 'a skill\'s Gotchas', 'or _shared/notation.md,\nstyle.md', 'shared', w=2.9, h=1.15)
  d.node('t2', 5.4, 2.9, 'LESSONS.md', 'general habits,\nloaded every session', 'shared', w=2.9, h=1.15)
  d.node('t3', 8.8, 2.9, 'the repo', 'a check script, its skill,\nor its CLAUDE.md', 'shared', w=2.9, h=1.15)
  d.node('t4', 12.2, 2.9, 'ME.md', 'facts about you,\nloaded every session', 'shared', w=2.9, h=1.15)
  d.edge('tr', 'sk', sa='r', sb='l'); d.edge('sk', 'fx', sa=(7.4, 8.32), sb='t')
  d.edge('fx', 'rc', sa='r', sb='l'); d.edge('rc', 'wr', sa='r', sb='l')
  d.edge('wr', 'no', 'no', sa=(10.6, 6.7), sb=(7.0, 5.58), lx=0.2, ly=0.15)
  d.edge('wr', 'ck', 'yes', sa=(11.7, 6.7), sb=(11.7, 5.58), lx=0.35)
  for k, x in [('t1', 2.0), ('t2', 5.4), ('t3', 8.8), ('t4', 12.2)]:
    d.edge('ck', k, sa=(11.2 - 1.5 + (x - 2.0) * 0.3, 4.42), sb='t')
  d.save('learn-from-correction')


def skill_builder():
  d = Diagram('skill-builder', 'create or revise a skill, then prove it works: validate, trigger-test, register')
  d.node('sk', 7, 8.9, 'skill-builder  (SKILL.md)', 'global skill', 'skill', w=3.6)
  d.node('sc', 2.3, 7.0, '1. Scope and location', 'is it a skill at all?\nglobal or one repo?', w=3.4, h=1.15)
  d.node('ga', 7, 7.0, '2. Gather real material', 'this conversation, the repo,\nprobe every fact it asserts', w=3.6, h=1.15)
  d.node('wr', 11.7, 7.0, '3–4. Write', 'description first, body,\nGotchas, scripts if needed', w=3.3, h=1.15)
  d.node('rg', 2.3, 4.9, '7. Register', 'init-session\'s list or the\nrepo\'s CLAUDE.md', w=3.3, h=1.15)
  d.node('tt', 7, 4.9, '6. trigger_test.py', '10–20 real queries: did the\nright skill load?', 'script', w=3.5, h=1.15)
  d.node('va', 11.7, 4.9, '5. validate_skill.py', 'spec, links, length,\nGotchas; rerun until clean', 'script', w=3.3, h=1.15)
  d.node('cp', 7, 2.8, 'fresh claude -p sessions', 'one per query, real installed\nskills, no file writes', 'agent', w=3.7, h=1.15)
  d.node('refs', 7, 0.85, 'skill-builder/references/', 'spec.md  ·  best-practices.md  (descriptions, scripts, trigger tests)', 'shared', w=8.8, h=0.95)
  d.edge('sk', 'sc', sa=(6.0, 8.42), sb='t'); d.edge('sc', 'ga', sa='r', sb='l'); d.edge('ga', 'wr', sa='r', sb='l')
  d.edge('wr', 'va'); d.edge('va', 'tt', sa='l', sb='r')
  d.edge('tt', 'wr', 'failures: fix the\ncategory, rerun', sa=(8.2, 5.48), sb=(10.6, 6.42), rad=-0.25, lx=-0.2, ly=0.25)
  d.edge('tt', 'cp', 'spawns', lx=0.5)
  d.edge('tt', 'rg', sa='l', sb='r')
  d.elbow([(0.6, 7.0), (0.35, 7.0), (0.35, 0.85), (2.6, 0.85)], 'reads', 0.35, 2.8)
  d.save('skill-builder')


def init_session():
  d = Diagram('init-session', 'load the dotfiles repo\'s structure into the main session before the first edit there')
  d.node('tr', 2.6, 8.9, 'first edit in ~/dotfiles', 'or "get me up to speed"', w=3.4)
  d.node('sk', 8.6, 8.9, 'init-session  (SKILL.md)', 'global skill', 'skill', w=3.6)
  d.node('b', 2.0, 6.9, 'Branches', 'main + mac / arch,\none commit per program', w=2.9, h=1.15)
  d.node('l', 5.4, 6.9, 'Layout', 'where each program\'s\nconfig lives', w=2.9, h=1.15)
  d.node('c', 8.8, 6.9, 'claude/', 'what\'s linked into\n~/.claude, and how', w=2.9, h=1.15)
  d.node('g', 12.2, 6.9, 'Gotchas', 'absolute @ imports,\nBSD sed, public repo', w=2.9, h=1.15)
  d.node('ms', 7, 4.8, 'the main session, oriented', 'edits config at its source\nin ~/dotfiles, not deployed copies', w=4.0, h=1.15)
  d.node('cm', 3.5, 2.7, 'dotfiles commit skill', 'routes each change to main\nor the OS branch', 'other', w=3.6, h=1.15)
  d.node('rm', 10.5, 2.7, 'remote skill', 'config on arch: edit its\n~/dotfiles (arch branch)', 'other', w=3.6, h=1.15)
  d.edge('tr', 'sk', sa='r', sb='l')
  for k, x in [('b', 2.0), ('l', 5.4), ('c', 8.8), ('g', 12.2)]:
    d.edge('sk', k, sa=(8.6 + (x - 7.1) * 0.25, 8.47), sb='t')
    d.edge(k, 'ms', sa='b', sb=(7 + (x - 7.1) * 0.3, 5.38))
  d.edge('ms', 'cm', '/commit', kind='hand', sa=(5.6, 4.22), sb='t', lx=-0.4)
  d.edge('ms', 'rm', 'on arch', kind='hand', sa=(8.4, 4.22), sb='t', lx=0.4)
  d.save('init-session')


def proof_checker():
  d = Diagram('proof-checker', 'agent: adversarially check one proof, read-only (Read, Grep, Glob, Bash for grep / sed -n)')
  d.node('ex', 2.4, 8.9, 'explain', 'a non-trivial derivation\nin the .explanation.md', 'other', w=3.3, h=1.15)
  d.node('wn', 7, 8.9, 'write-notes', 'every new proof,\nbefore lint and build', 'other', w=3.3, h=1.15)
  d.node('au', 11.6, 8.9, 'audit-notes', 'large scope: one per\nsection or long proofs', 'other', w=3.3, h=1.15)
  d.node('pc', 7, 6.9, 'proof-checker  (agent)', 'gets: location + claim,\nnever why it should hold', 'agent', w=3.8, h=1.15)
  d.node('rd', 2.4, 4.9, '1. Read the setting', 'the target in full, preamble,\nstanding assumptions', w=3.4, h=1.15)
  d.node('op', 7, 4.9, '2. Open every cited box', 'its exact hypotheses,\nin whichever note it lives', w=3.6, h=1.15)
  d.node('ck', 11.6, 4.9, '3. Check every step', 're-derive, justify interchanges,\ncounterexamples at the edges', w=3.6, h=1.15)
  d.node('out', 7, 2.9, 'report', 'verdict · findings by severity\n· unsure · coverage', w=3.6, h=1.15)
  d.node('vf', 11.6, 2.9, 'the caller', 'verifies each finding,\nfixes the confirmed ones', w=3.4, h=1.15)
  d.shared('_shared/: notation.md · notes.md · knowledge-dag.md   +   ~/mbahng-com audit-notes §3 checklist and severity table', title='reads every time')
  for k in ('ex', 'wn', 'au'): d.edge(k, 'pc', sa='b', sb=(7 + ({'ex': -1, 'wn': 0, 'au': 1}[k]) * 1.2, 7.48))
  d.edge('pc', 'rd', sa=(6.0, 6.32), sb='t'); d.edge('rd', 'op', sa='r', sb='l'); d.edge('op', 'ck', sa='r', sb='l')
  d.edge('ck', 'out', sa=(10.4, 4.32), sb=(7.9, 3.48)); d.edge('out', 'vf', sa='r', sb='l')
  d.elbow([(0.7, 4.9), (0.35, 4.9), (0.35, 0.85), (2.6, 0.85)], 'reads', 0.35, 2.6)
  d.save('proof-checker')


def prerequisite_mapper():
  d = Diagram('prerequisite-mapper', 'agent: search the notes from a fresh context and return exact citations, read-only')
  d.node('ex', 3.2, 8.9, 'explain (study mode)', 'a topic + its rigorous\nformulation, once per topic', 'other', w=3.6, h=1.15)
  d.node('sn', 10.8, 8.9, 'search-notes', 'a term list + each use\n+ the citing note', 'other', w=3.6, h=1.15)
  d.node('pm', 7, 6.9, 'prerequisite-mapper  (agent)', 'dozens of greps in,\na short table out', 'agent', w=4.0, h=1.15)
  d.node('ls', 2.4, 4.9, '1. List prerequisites', 'topic only: what its statement\nand proofs use', w=3.5, h=1.15)
  d.node('fd', 7, 4.9, '2. Find each', 'every note + PDFs,\nread each box in full', w=3.3, h=1.15)
  d.node('pl', 11.6, 4.9, '3. Place', 'Best place for the topic\nand for each gap', w=3.3, h=1.15)
  d.node('out', 7, 2.9, 'report', 'Best place · found (citable /\nforward) · missing · unsure', w=3.8, h=1.15)
  d.node('vf', 11.6, 2.9, 'the caller', 're-greps every label\nbefore using it', w=3.3, h=1.15)
  d.shared('notes.md (layout, grep recipe, citation format)  ·  knowledge-dag.md (+ Placing a new box)')
  d.edge('ex', 'pm', sa='b', sb=(6.0, 7.48)); d.edge('sn', 'pm', sa='b', sb=(8.0, 7.48))
  d.edge('pm', 'ls', sa=(6.0, 6.32), sb='t'); d.edge('ls', 'fd', sa='r', sb='l'); d.edge('fd', 'pl', sa='r', sb='l')
  d.edge('pl', 'out', sa=(10.4, 4.32), sb=(7.9, 3.48)); d.edge('out', 'vf', sa='r', sb='l')
  d.elbow([(0.65, 4.9), (0.35, 4.9), (0.35, 0.85), (2.6, 0.85)], 'reads', 0.35, 2.6)
  d.save('prerequisite-mapper')


def code_verifier():
  d = Diagram('code-verifier', 'agent: predict each step, then run or trace it, and report bugs; the main session implements')
  d.node('ms', 3.2, 8.9, 'the main session', 'after writing non-trivial code\n(a forward pass, a loss, a metric)', w=3.8, h=1.15)
  d.node('hk', 11.0, 8.9, 'temp-only-writes.py', 'frontmatter hook: Write only\ninside its mktemp -d dir', 'script', w=3.6, h=1.15)
  d.node('cv', 7, 6.9, 'code-verifier  (agent)', 'gets: target, spec, level\n(read | run), never the reasoning', 'agent', w=3.9, h=1.15)
  d.node('pr', 2.4, 4.9, '1. Predict each step', 'shape, range, invariant,\na reference, before looking', w=3.5, h=1.15)
  d.node('rn', 7, 4.9, '2. Run in $d, or trace', 'tiny input, real code;\nconfigs tested as copies', w=3.5, h=1.15)
  d.node('ra', 11.6, 4.9, '3. Rate', 'expected · great ·\nweird · terrible', w=3.2, h=1.15)
  d.node('db', 7, 2.9, 'debug skill', 'terrible step → root cause,\nstopping before the fix', 'other', w=3.4, h=1.15)
  d.node('dr', 2.4, 2.9, 'dry-run skill', 'if the repo has one:\na config end to end', 'other', w=3.0, h=1.15)
  d.node('out', 11.6, 2.9, 'report', 'verdict · step log · findings\n· regression check · coverage', w=3.6, h=1.15)
  d.edge('ms', 'cv', sa='b', sb=(6.2, 7.48)); d.edge('hk', 'cv', 'guards', kind='read', sa='b', sb=(7.8, 7.48), lx=0.4)
  d.edge('cv', 'pr', sa=(6.0, 6.32), sb='t'); d.edge('pr', 'rn', sa='r', sb='l'); d.edge('rn', 'ra', sa='r', sb='l')
  d.edge('rn', 'dr', 'config?', sa=(6.0, 4.32), sb=(3.2, 3.48), lx=-0.3, ly=0.15); d.edge('ra', 'out')
  d.edge('ra', 'db', 'terrible', sa=(10.4, 4.32), sb=(7.8, 3.48), lx=0.3, ly=0.15)
  d.save('code-verifier')


def implement():
  d = Diagram('implement', 'build something new into the repo, from your description or from references, in your structure')
  d.node('sk', 7, 8.9, 'implement  (SKILL.md)', 'global skill', 'skill', w=3.4)
  d.node('rs', 2.3, 8.9, 'a narrower repo skill', 'e.g. porting a model\nfamily, adding a trunk', 'other', w=3.4, h=1.15)
  d.node('ps', 2.3, 7.0, '1. Pin the spec', 'as math first; the source\ndecides how to get it', w=3.4, h=1.15)
  d.node('rd', 7, 7.0, '2. Read the repo\'s shape', 'entry point, factories,\nthe nearest sibling family', w=3.6, h=1.15)
  d.node('ds', 11.7, 7.0, '3. Design', 'files, config keys,\nregistrations', w=3.2, h=1.15)
  d.node('sn', 2.1, 4.9, 'search-notes skill', 'from your notes:\ncite the boxes', 'other', w=2.9, h=1.15)
  d.node('ex', 5.3, 4.9, 'Explore agent', 'from another codebase:\nits exact arithmetic', 'agent', w=3.0, h=1.15)
  d.node('im', 8.9, 4.9, '4. Implement', 'config → data → model →\nloss → trainer → registry', w=3.2, h=1.15)
  d.node('you', 12.4, 4.9, 'you approve', 'the design, for a\nnew family', 'you', w=2.6, h=1.15)
  d.node('cv', 2.6, 2.8, 'code-verifier', 'each component vs the spec;\nequivalence check must fail\nwhen the deviation returns', 'agent', w=3.6, h=1.3)
  d.node('dr', 7, 2.8, 'dry-run skill', 'or a few batches on a\ntiny subsample, wandb off', 'other', w=3.2, h=1.15)
  d.node('rep', 11.4, 2.8, '6. Report', 'files, keys, deviations\nfrom the reference, gaps', w=3.2, h=1.15)
  d.shared('code-structure.md (the target shape)  ·  notation.md  ·  notes.md')
  d.edge('sk', 'rs', 'if one covers it', kind='hand', sa='l', sb='r', ly=0.2)
  d.edge('sk', 'ps', sa=(6.0, 8.42), sb='t'); d.edge('ps', 'rd', sa='r', sb='l'); d.edge('rd', 'ds', sa='r', sb='l')
  d.edge('ps', 'sn', 'notes', sa=(2.1, 6.42), sb='t', lx=-0.35); d.edge('ps', 'ex', 'codebase', sa=(3.0, 6.42), sb=(4.8, 5.48), lx=0.55)
  d.edge('ds', 'you', 'big', kind='hand', sa=(12.4, 6.42), sb='t', lx=0.3)
  d.edge('ds', 'im', sa=(11.0, 6.42), sb=(9.4, 5.48))
  d.edge('im', 'cv', 'each component', sa=(8.0, 4.32), sb=(3.4, 3.45), lx=-0.2, ly=0.18)
  d.edge('im', 'dr', 'end to end', sa=(8.9, 4.32), sb=(7.6, 3.38), lx=0.55)
  d.edge('dr', 'rep', sa='r', sb='l')
  d.elbow([(0.6, 7.0), (0.25, 7.0), (0.25, 0.85), (2.6, 0.85)], 'reads', 0.25, 1.9)
  d.save('implement')


def improve():
  d = Diagram('improve', 'make existing code better on a metric you name, keeping only changes that beat the noise')
  d.node('sk', 7, 8.9, 'improve  (SKILL.md)', 'global skill', 'skill', w=3.4)
  d.node('ct', 2.3, 7.0, '1. Agree the contract', 'metric + its command,\nguardrails, budget', w=3.4, h=1.15)
  d.node('you', 7, 7.0, 'you agree', 'what must not change;\na clean tree to revert to', 'you', w=3.4, h=1.15)
  d.node('bl', 11.7, 7.0, '2. Baseline and profile', '≥ 3 runs, mean ± spread;\nprofile, don\'t guess', w=3.6, h=1.15)
  d.node('lp', 7, 4.9, '3. One change at a time', 'keep if > 2× spread and\nguardrails hold; else revert', w=3.8, h=1.15)
  d.node('rm', 11.7, 4.9, 'remote skill', 'GPU numbers from\narch or the cluster', 'other', w=3.0, h=1.15)
  d.node('cv', 2.6, 2.8, 'code-verifier', 'each kept change:\noutputs unchanged vs base', 'agent', w=3.4, h=1.15)
  d.node('cs', 7, 2.8, '4. Recheck the claim', 'recompute means and\nspreads from raw numbers', w=3.4, h=1.15)
  d.node('rep', 11.4, 2.8, '5. Report', 'attempt table, final vs\nbaseline, failed tries', w=3.2, h=1.15)
  d.shared('code-structure.md: changes keep the structure', title='~/.claude/skills/_shared/')
  d.edge('sk', 'ct', sa=(6.0, 8.42), sb='t')
  d.edge('ct', 'you', 'proposes', kind='hand', sa='r', sb='l', ly=0.2)
  d.edge('you', 'bl', 'agreed', sa='r', sb='l', ly=0.2)
  d.edge('bl', 'lp', sa=(10.6, 6.42), sb=(7.9, 5.48))
  d.edge('lp', 'rm', 'GPU runs', kind='hand', sa='r', sb='l', ly=0.2)
  d.edge('lp', 'cv', 'kept', sa=(6.0, 4.32), sb=(3.4, 3.38), lx=-0.2, ly=0.15)
  d.edge('lp', 'cs', sa='b', sb='t')
  d.edge('cs', 'rep', sa='r', sb='l')
  d.elbow([(0.6, 7.0), (0.35, 7.0), (0.35, 0.85), (2.6, 0.85)], 'reads', 0.35, 1.9)
  d.save('improve')


def clean_notes():
  d = Diagram('clean-notes', 'fix labels, links, and indentation in the notes from a lint script; judgment calls stay with you')
  d.node('sk', 7, 8.9, 'clean-notes  (SKILL.md)', 'project skill in ~/mbahng-com', 'skill', w=3.6)
  d.node('sc', 2.3, 7.0, '1. Scope', 'the note you name, or the\ncurrent directory\'s note', w=3.4, h=1.15)
  d.node('ck', 7, 7.0, '2. Check', 'counts by finding kind;\nthe DAG bounds link repairs', w=3.4, h=1.15)
  d.node('nm', 11.7, 7.0, '3. Name what has no title', 'names → 2–5 words on\nwhat each box or figure says', w=3.6, h=1.15)
  d.node('you', 2.3, 4.9, 'reported to you', 'unfinished proofs, forward\nlinks, files not included', 'you', w=3.4, h=1.15)
  d.node('hd', 7, 4.9, '5. Edit the rest by hand', 'broken refs, vague links,\nhardcoded numbers, …', w=3.6, h=1.15)
  d.node('fx', 11.7, 4.9, '4. Fix', 'dry run → read the log →\n--apply; read every relink', w=3.4, h=1.15)
  d.node('scr', 11.7, 8.9, 'clean_notes.py', 'check · names · fix', 'script', w=3.0)
  d.node('vf', 7, 2.8, '6. Verify', 'check again, build_notes.py,\nno ?? left in the log', w=3.4, h=1.15)
  d.node('fb', 11.7, 2.8, 'fresh-build skill', 'nearly everything undefined:\ncorrupt build state', 'other', w=3.4, h=1.15)
  d.shared('notation.md §10 (the standards)  ·  knowledge-dag.md (which links are allowed)')
  d.edge('sk', 'sc', sa=(6.0, 8.42), sb='t'); d.edge('sc', 'ck', sa='r', sb='l'); d.edge('ck', 'nm', sa='r', sb='l')
  d.edge('nm', 'fx'); d.edge('fx', 'hd', sa='l', sb='r'); d.edge('hd', 'you', 'report only', kind='hand', sa='l', sb='r', ly=0.2)
  d.edge('scr', 'ck', 'runs', kind='read', sa=(10.6, 8.42), sb=(7.8, 7.58), lx=0.3, ly=0.15)
  d.edge('hd', 'vf'); d.edge('vf', 'fb', 'all ??', kind='hand', sa='r', sb='l', ly=0.2)
  d.elbow([(0.6, 7.0), (0.25, 7.0), (0.25, 0.85), (2.6, 0.85)], 'reads', 0.25, 1.9)
  d.save('clean-notes')


def fresh_build():
  d = Diagram('fresh-build', 'rebuild one note from scratch when its compile state has gone bad')
  d.node('tr', 2.6, 8.9, 'a broken compile', '?? everywhere, \\BOOKMARK errors,\nstale .aux after a pull', 'you', w=3.6, h=1.15)
  d.node('sk', 8.6, 8.9, 'fresh-build  (SKILL.md)', 'project skill in ~/mbahng-com', 'skill', w=3.6)
  d.node('dg', 2.3, 7.0, '1. Diagnose', 'paper.log: corrupt state,\nor a real broken label?', w=3.4, h=1.15)
  d.node('st', 7, 7.0, '2. Stop the -pvc', 'your VimTeX latexmk,\nin that folder only', w=3.2, h=1.15)
  d.node('dl', 11.7, 7.0, '3. Delete build state', '.aux, .out, .fdb_latexmk, …\n(no-match-safe globs)', w=3.6, h=1.15)
  d.node('cn', 2.3, 4.9, 'clean-notes skill', 'a real broken label:\nfix the link, not the build', 'other', w=3.4, h=1.15)
  d.node('vf', 7, 4.9, '5. Verify', 'no ! lines, no undefined,\nno "Rerun" left in the log', w=3.4, h=1.15)
  d.node('bd', 11.7, 4.9, '4. build_notes.py', 'one clean build\nof that note', 'script', w=3.2, h=1.15)
  d.node('rep', 7, 2.8, '6. Report', 'what was stale,\nwhat was rebuilt', w=3.2, h=1.15)
  d.node('you', 11.7, 2.8, 'you restart', 'your -pvc compile\nin that folder', 'you', w=3.2, h=1.15)
  d.edge('tr', 'sk', sa='r', sb='l'); d.edge('sk', 'dg', sa=(7.4, 8.32), sb='t')
  d.edge('dg', 'st', 'corrupt', sa='r', sb='l', ly=0.2); d.edge('st', 'dl', sa='r', sb='l')
  d.edge('dg', 'cn', 'real label', kind='hand', lx=0.6)
  d.edge('dl', 'bd'); d.edge('bd', 'vf', sa='l', sb='r'); d.edge('vf', 'rep')
  d.edge('rep', 'you', kind='hand', sa='r', sb='l')
  d.save('fresh-build')


def check_sweep_spec():
  d = Diagram('check-sweep-spec', 'ripe agent: check sweep specs against their base configs before launch, from a fresh context; read-only')
  d.node('ls', 3.2, 8.9, 'launch-sweep', 'step 1: the whole manifest', 'other', w=3.6)
  d.node('ab', 10.8, 8.9, 'the main session', 'a spec it just wrote', w=3.6)
  d.node('cs', 7, 6.9, 'check-sweep-spec  (agent)', 'gets: spec paths or a manifest,\nnever why they should be right', 'agent', w=4.0, h=1.15)
  d.node('sc', 2.4, 4.9, '1. check_sweep_spec.py', 'errors get a\nproposed fix', 'script', w=3.6, h=1.15)
  d.node('wn', 7, 4.9, '2. Classify each warning', 'read the consumer: legitimate,\na bug, or unresolved', w=3.8, h=1.15)
  d.node('mc', 11.6, 4.9, '3–4. By hand', '--trialtime from the slowest,\nmemory, sentinels, coupling', w=3.6, h=1.15)
  d.node('out', 7, 2.8, 'report', 'verdict per spec · fixes as diffs\n· warnings with evidence', w=3.9, h=1.15)
  d.node('ms', 11.6, 2.8, 'the main session', 'applies fixes; takes\nunresolved ones to you', w=3.4, h=1.15)
  d.edge('ls', 'cs', sa='b', sb=(6.2, 7.48)); d.edge('ab', 'cs', sa='b', sb=(7.8, 7.48))
  d.edge('cs', 'sc', sa=(6.0, 6.32), sb='t'); d.edge('sc', 'wn', sa='r', sb='l'); d.edge('wn', 'mc', sa='r', sb='l')
  d.edge('mc', 'out', sa=(10.4, 4.32), sb=(8.0, 3.38)); d.edge('out', 'ms', sa='r', sb='l')
  d.save('check-sweep-spec')


def launch_sweep():
  d = Diagram('launch-sweep', 'ripe: launch a batch of sweeps on dcc-cs, one tmux session and one allocation each')
  d.node('cs', 2.3, 8.9, 'check-sweep-spec agent', 'the whole manifest, fresh', 'agent', w=3.6)
  d.node('sk', 7, 8.9, 'launch-sweep  (SKILL.md)', 'project skill in ripe', 'skill', w=3.6)
  d.node('sc', 11.7, 8.9, 'scripts', 'launch_sweeps.sh · start_agents.sh\n· sweep_status.sh', 'script', w=3.8, h=1.15)
  d.node('s1', 2.3, 7.0, '1. Validate', 'apply its fixes; unresolved\nwarnings go to you', w=3.4, h=1.15)
  d.node('s2', 7, 7.0, '2–3. Clear and measure', 'stale tmux sessions,\nthe xtmp quota', w=3.6, h=1.15)
  d.node('s4', 11.7, 7.0, '4. Commit, push, pull once', 'one central pull,\nnever inside the panes', w=3.8, h=1.15)
  d.node('s7', 2.3, 4.9, '7. Verify', 'RUNNING at 16 CPU / 64 G;\npanes show Created sweep', w=3.4, h=1.15)
  d.node('s6', 7, 4.9, '6. Wait, then start agents', 'readiness from squeue,\nnot from the prompt', w=3.8, h=1.15)
  d.node('s5', 11.7, 4.9, '5. Launch allocations', 'srun --mem=64G,\nwalltime + 1 h', w=3.4, h=1.15)
  d.node('rm', 4.6, 2.8, 'remote skill', 'every command on dcc-cs', 'other', w=3.2)
  d.node('you', 9.4, 2.8, 'you approve', 'the batch and its\nGPU hours', 'you', w=3.0, h=1.15)
  d.edge('sk', 's1', sa=(6.0, 8.42), sb='t'); d.edge('s1', 'cs', 'spawns', sa='t', sb='b', lx=0.45)
  d.edge('s1', 's2', sa='r', sb='l'); d.edge('s2', 's4', sa='r', sb='l'); d.edge('s4', 's5')
  d.edge('s5', 's6', sa='l', sb='r'); d.edge('s6', 's7', sa='l', sb='r')
  d.edge('sc', 's4', 'drives', kind='read', lx=0.45)
  d.edge('s6', 'rm', 'over ssh', kind='hand', sa=(6.0, 4.32), sb=(5.0, 3.28), lx=-0.5)
  d.edge('s5', 'you', 'GPU hours', kind='hand', sa=(10.8, 4.32), sb=(9.8, 3.38), lx=0.6)
  d.save('launch-sweep')


def watch_sweeps():
  d = Diagram('watch-sweeps', 'ripe: check on, diagnose, and stop running sweeps; every command runs on dcc-cs-01 through remote')
  d.node('sk', 7, 8.9, 'watch-sweeps  (SKILL.md)', 'project skill in ripe', 'skill', w=3.6)
  d.node('st', 2.3, 7.0, 'sweep_status.sh', 'read-only table; sweep ids\nand job ids read off disk', 'script', w=3.6, h=1.15)
  d.node('rd', 7, 7.0, 'Read it', 'JOB GONE + live session\n= a finished batch', w=3.4, h=1.15)
  d.node('dg', 11.7, 7.0, 'Diagnose', 'symptom → cause table\n(loss stuck at ln K)', w=3.4, h=1.15)
  d.node('rs', 2.3, 4.9, 'Results', 'best trial and metric,\nfrom files on disk', w=3.2, h=1.15)
  d.node('you', 7, 4.9, 'you confirm', 'before any agent\nis killed', 'you', w=3.0, h=1.15)
  d.node('sp', 11.7, 4.9, 'Stop an agent', 'kill its process group;\nconfirm on nvidia-smi', w=3.6, h=1.15)
  d.edge('sk', 'st', sa=(6.0, 8.42), sb='t'); d.edge('st', 'rd', sa='r', sb='l'); d.edge('rd', 'dg', sa='r', sb='l')
  d.edge('st', 'rs', 'which trial won', lx=0.8)
  d.edge('dg', 'sp', 'stuck or orphaned', lx=0.9)
  d.edge('sp', 'you', 'asks', kind='hand', sa='l', sb='r', ly=0.2)
  d.save('watch-sweeps')


def clean_runs():
  d = Diagram('clean-runs', 'ripe: prune sweep output to reclaim disk; the plan is read and approved before anything is deleted')
  d.node('sk', 7, 8.9, 'clean-runs  (SKILL.md)', 'project skill in ripe', 'skill', w=3.6)
  d.node('s1', 2.3, 7.0, '1. Nothing running', 'squeue -u mb625; the script\nrefuses --execute otherwise', w=3.8, h=1.15)
  d.node('s2', 7, 7.0, '2. Record the start', 'quota -s before,\nso the gain is measured', w=3.4, h=1.15)
  d.node('s3', 11.7, 7.0, '3. Plan to a file', 'what gets deleted and\nwhat gets thinned', w=3.4, h=1.15)
  d.node('s6', 2.3, 4.9, '6. Execute, re-measure', '--execute,\nthen quota again', w=3.6, h=1.15)
  d.node('you', 7, 4.9, 'you approve', 'totals and rules;\nirreversible, no trash', 'you', w=3.4, h=1.15)
  d.node('s4', 11.7, 4.9, '4. Read the plan', 'kept: best-val epoch, test\nepoch, staged checkpoints?', w=3.8, h=1.15)
  d.node('rep', 2.3, 2.8, 'report', 'space reclaimed,\nbefore vs after', w=3.0, h=1.15)
  d.edge('sk', 's1', sa=(6.0, 8.42), sb='t'); d.edge('s1', 's2', sa='r', sb='l'); d.edge('s2', 's3', sa='r', sb='l')
  d.edge('s3', 's4'); d.edge('s4', 'you', '5. shows totals', kind='hand', sa='l', sb='r', ly=0.2)
  d.edge('you', 's6', 'go-ahead', sa='l', sb='r', ly=0.2); d.edge('s6', 'rep')
  d.save('clean-runs')


def dry_run():
  d = Diagram('dry-run', 'ripe: smoke-test a config on mbarch\'s GPU in 20–40 s before it costs a cluster allocation')
  d.node('ur', 2.6, 8.9, 'you', '"just run it here"', 'you', w=3.0)
  d.node('sk', 7, 8.9, 'dry-run  (SKILL.md)', 'project skill in ripe', 'skill', w=3.4)
  d.node('cv', 11.4, 8.9, 'code-verifier', 'end-to-end check of a config', 'agent', w=3.4)
  d.node('rn', 7, 7.0, 'scripts/dry_run.py', '--cfg  ·  --spec (the trial)\n·  --fit 32 64 128', 'script', w=3.8, h=1.15)
  d.node('ch', 2.3, 4.9, 'What it changes', '2% subsample, --epochs;\nno checkpoints, wandb, abandon', w=3.8, h=1.15)
  d.node('oc', 7, 4.9, 'Outcome', 'exit 0: trained + val metric;\nexit 1: the last 25 lines', w=3.6, h=1.15)
  d.node('mm', 11.7, 4.9, 'Peak VRAM', 'mbarch 16 GB vs\nthe A5000\'s 24 GB; --fit', w=3.2, h=1.15)
  d.node('you', 11.7, 2.8, 'you decide', 'the cluster batch size,\nfrom the measurement', 'you', w=3.4, h=1.15)
  d.edge('ur', 'sk', sa='r', sb='l'); d.edge('cv', 'sk', 'calls', kind='hand', sa='l', sb='r', ly=0.2)
  d.edge('sk', 'rn'); d.edge('rn', 'ch', sa=(5.6, 6.42), sb=(3.2, 5.48)); d.edge('rn', 'oc'); d.edge('rn', 'mm', sa=(8.4, 6.42), sb=(10.8, 5.48))
  d.edge('mm', 'you', kind='hand')
  d.save('dry-run')


ALL = {'explain': explain, 'write-notes': write_notes, 'audit-notes': audit_notes, 'search-notes': search_notes, 'debug': debug, 'commit': commit, 'remote': remote, 'learn-from-correction': learn_from_correction, 'skill-builder': skill_builder, 'init-session': init_session, 'proof-checker': proof_checker, 'prerequisite-mapper': prerequisite_mapper, 'code-verifier': code_verifier, 'implement': implement, 'improve': improve, 'clean-notes': clean_notes, 'fresh-build': fresh_build, 'check-sweep-spec': check_sweep_spec, 'launch-sweep': launch_sweep, 'watch-sweeps': watch_sweeps, 'clean-runs': clean_runs, 'dry-run': dry_run}
OUT_OVERRIDE = None
if __name__ == '__main__':
  args = sys.argv[1:]
  if any(a in ('-h', '--help') for a in args):
    print(__doc__); sys.exit(0)
  if '--out' in args:
    i = args.index('--out'); OUT_OVERRIDE = args[i + 1]; del args[i:i + 2]
  names = args or list(ALL)
  bad = [n for n in names if n not in ALL]
  if bad:
    sys.exit(f'unknown diagram(s): {", ".join(bad)}; choose from {", ".join(ALL)}')
  missing = [n for n in names if n in RIPE and not OUT_OVERRIDE]
  if missing:
    sys.exit(f'{", ".join(missing)} belong to ripe: pass --out DIR, then copy the PNGs to ripe/.claude/diagrams/')
  for n in names: ALL[n]()
