#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml>=6"]
# ///
"""Validate skill directories against the Agent Skills spec (agentskills.io/specification) plus this setup's conventions.

Usage:
  uv run scripts/validate_skill.py SKILL_DIR [SKILL_DIR ...]
  uv run scripts/validate_skill.py --all          # every skill of the user's (global, dotfiles repo, mbahng-com), skipping synced/

Prints one JSON object per skill to stdout ({"skill", "errors", "warnings"}) and a summary to stderr.
Exit codes: 0 = no errors (warnings allowed), 1 = at least one error, 2 = bad arguments.
"""
import argparse, ast, json, os, re, sys
from pathlib import Path

try:
  import yaml
except ImportError:
  sys.exit("Error: pyyaml is missing. Run with `uv run scripts/validate_skill.py ...` so the inline dependency is installed.")

HOME = Path.home()
ALL_ROOTS = [HOME / 'dotfiles/claude/skills', HOME / 'dotfiles/.claude/skills', HOME / 'mbahng-com/.claude/skills']
ALLOWED = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
NAME_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
LINK_RE = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')
SHARED = HOME / 'dotfiles/claude/skills/_shared'
NOTES = HOME / 'mbahng-com'
NOTE_PATH_RE = re.compile(r'\b([A-Z][A-Za-z_]+/[A-Za-z_]+/sec/[A-Za-z_]+\.tex)(:\d+)?')
LABEL_RE = re.compile(r'\b(?:[a-z]+-)?((?:def|thm|ex|fig|tab|alg|code|qst|heur):[a-z0-9][a-z0-9_-]*[a-z0-9])')
_labels = None


def note_labels():
  """Every \\label{...} in the user's notes (empty if the notes aren't on this machine)."""
  global _labels
  if _labels is None:
    _labels = set()
    if NOTES.is_dir():
      for t in NOTES.rglob('*.tex'):
        if 'node_modules' not in t.parts:
          _labels |= set(re.findall(r'\\label\{([^}]+)\}', t.read_text(errors='replace')))
  return _labels


def hardcoded_note_refs(md: Path):
  """Warnings for references into the notes that will go stale: real .tex paths (with or without a line) and real labels."""
  out = []
  for i, line in enumerate(md.read_text(errors='replace').splitlines(), 1):
    for m in NOTE_PATH_RE.finditer(line):
      if (NOTES / m.group(1)).exists():
        out.append(f'{md.name}:{i} hardcodes a note path `{m.group(0)}`; use a placeholder like <Subject>/<Note>/sec/<file>.tex:<line> and look it up at run time')
    for m in LABEL_RE.finditer(line):
      if m.group(1) in note_labels():
        out.append(f'{md.name}:{i} hardcodes the real label `{m.group(0)}`; use a placeholder like thm:<label>')
  return out


def check(skill: Path):
  errors, warnings = [], []
  md = skill / 'SKILL.md'
  if not md.is_file():
    return {'skill': str(skill), 'errors': ['SKILL.md is missing'], 'warnings': []}
  text = md.read_text()
  m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.S)
  if not m:
    return {'skill': str(skill), 'errors': ['SKILL.md must start with YAML frontmatter between --- lines'], 'warnings': []}
  try:
    fm = yaml.safe_load(m.group(1)) or {}
  except yaml.YAMLError as e:
    return {'skill': str(skill), 'errors': [f'frontmatter is not valid YAML: {e}'], 'warnings': []}
  body = m.group(2)

  for k in sorted(set(fm) - ALLOWED):
    errors.append(f'unknown frontmatter field "{k}" (allowed: {", ".join(sorted(ALLOWED))})')

  name = fm.get('name')
  if not isinstance(name, str) or not name:
    errors.append('"name" is required')
  else:
    if len(name) > 64:
      errors.append(f'"name" is {len(name)} characters; max 64')
    if not NAME_RE.match(name):
      errors.append(f'"name" "{name}" must be lowercase letters, digits and single hyphens, not starting or ending with a hyphen')
    if name != skill.name:
      errors.append(f'"name" "{name}" must match the directory name "{skill.name}"')

  desc = fm.get('description')
  if not isinstance(desc, str) or not desc.strip():
    errors.append('"description" is required and must be non-empty')
  else:
    if len(desc) > 1024:
      errors.append(f'"description" is {len(desc)} characters; max 1024')
    if not re.search(r'\buse (this skill )?(when|whenever|for|to)\b', desc, re.I):
      warnings.append('"description" should say when to use the skill ("Use when ...")')

  comp = fm.get('compatibility')
  if comp is not None and (not isinstance(comp, str) or not 1 <= len(comp) <= 500):
    errors.append('"compatibility" must be a 1-500 character string')
  meta = fm.get('metadata')
  if meta is not None and (not isinstance(meta, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in meta.items())):
    errors.append('"metadata" must map string keys to string values (quote numbers: version: "1.0")')
  tools = fm.get('allowed-tools')
  if tools is not None and not isinstance(tools, str):
    errors.append('"allowed-tools" must be a space-separated string')

  lines = text.count('\n') + 1
  if lines > 500:
    errors.append(f'SKILL.md has {lines} lines; keep it under 500 and move detail into references/')
  tokens = len(body) // 4
  if tokens > 5000:
    warnings.append(f'body is ~{tokens} tokens; recommended under 5000')

  for target in LINK_RE.findall(body):
    if re.match(r'^(https?:|mailto:|#)', target):
      continue
    path = target.split('#')[0]
    p = Path(os.path.expanduser(path)) if path.startswith('~') else (skill / path)
    if not p.exists():
      errors.append(f'link target does not exist: {target}')
      continue
    rp = p.resolve()
    if skill.resolve() in rp.parents:
      depth = len(rp.relative_to(skill.resolve()).parts)
      if depth > 2:
        warnings.append(f'reference is nested {depth - 1} levels deep: {target}; keep references one level from SKILL.md')
    elif SHARED.resolve() not in rp.parents and not path.startswith('~'):
      warnings.append(f'reference leaves the skill directory: {target}; use a relative path inside the skill, or an absolute ~/ path for shared files')

  scripts = skill / 'scripts'
  if scripts.is_dir():
    for s in sorted(scripts.iterdir()):
      if s.suffix == '.py' and not s.name.startswith('test_'):
        src = s.read_text(errors='replace')
        if 'argparse' not in src and '--help' not in src:
          warnings.append(f'{s.relative_to(skill)} has no --help (agents learn a script\'s interface from it)')
        try:
          prompts = any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'input' for n in ast.walk(ast.parse(src)))
        except SyntaxError as e:
          errors.append(f'{s.relative_to(skill)} does not parse: {e}')
          prompts = False
        if prompts:
          warnings.append(f'{s.relative_to(skill)} calls input(); scripts must not prompt interactively')

  for md in sorted(skill.rglob('*.md')):
    warnings += hardcoded_note_refs(md)

  if not re.search(r'^#+\s*Gotchas', body, re.M | re.I):
    warnings.append('no "Gotchas" section; it is usually the highest-value part of a skill')

  return {'skill': str(skill), 'errors': errors, 'warnings': warnings}


def main():
  ap = argparse.ArgumentParser(description='Validate skill directories against the Agent Skills spec.', epilog='Example: uv run scripts/validate_skill.py ~/dotfiles/claude/skills/explain')
  ap.add_argument('skills', nargs='*', type=Path, help='skill directories (each containing SKILL.md)')
  ap.add_argument('--all', action='store_true', help='validate every skill under ' + ', '.join(str(r).replace(str(HOME), '~') for r in ALL_ROOTS))
  a = ap.parse_args()
  dirs = list(a.skills)
  if a.all:
    dirs += [d for r in ALL_ROOTS if r.is_dir() for d in sorted(r.iterdir()) if d.is_dir() and d.name not in ('synced', '_shared') and not d.name.startswith('.')]
  if not dirs:
    ap.print_usage(sys.stderr)
    print('Error: give at least one SKILL_DIR, or --all.', file=sys.stderr)
    sys.exit(2)
  results = [check(d.expanduser()) for d in dirs]
  if a.all and SHARED.is_dir():
    results.append({'skill': str(SHARED), 'errors': [], 'warnings': [w for md in sorted(SHARED.rglob('*.md')) for w in hardcoded_note_refs(md)]})
  for r in results:
    print(json.dumps(r))
  n_err = sum(len(r['errors']) for r in results)
  n_warn = sum(len(r['warnings']) for r in results)
  for r in results:
    for e in r['errors']:
      print(f'ERROR {Path(r["skill"]).name}: {e}', file=sys.stderr)
    for w in r['warnings']:
      print(f'warn  {Path(r["skill"]).name}: {w}', file=sys.stderr)
  print(f'{len(results)} skills, {n_err} errors, {n_warn} warnings', file=sys.stderr)
  sys.exit(1 if n_err else 0)


if __name__ == '__main__':
  main()
