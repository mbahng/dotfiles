#!/usr/bin/env python3
"""Check which skill Claude invokes for each query, using the real installed skills.

Usage:
  python3 scripts/trigger_test.py QUERIES.json [--runs N] [--workers N] [--model ID] [--timeout SEC]

QUERIES.json is a list of objects:
  {"query": "user prompt", "expect": ["skill-name"], "cwd": "~/mbahng-com"}
  - "expect": skills that count as correct; use ["none"] for queries that should trigger no skill
  - "cwd" (optional, default: a neutral scratch dir): where `claude -p` runs, so project skills under <cwd>/.claude/skills load

Each run is a real `claude -p` session, run without saving a transcript and with file-writing tools denied. It's stopped as soon as a Skill tool call appears, after --max-tools other tool calls, or at --timeout.
Prints one JSON object per query to stdout and a PASS/FAIL table plus totals to stderr.
Exit codes: 0 = all queries passed, 1 = some failed, 2 = bad input.
"""
import argparse, json, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor


def one_run(query, cwd, model, timeout, max_tools):
  env = {k: v for k, v in os.environ.items() if k != 'CLAUDECODE'}
  # No saved transcripts and no file writes: test sessions must not leave traces in ~/.claude/projects or edit the user's files.
  cmd = ['claude', '-p', query, '--output-format', 'stream-json', '--verbose', '--no-session-persistence', '--permission-mode', 'manual', '--disallowedTools', 'Write', 'Edit', 'NotebookEdit'] + (['--model', model] if model else [])
  p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=env, text=True)
  if p.stdout is None:
    raise RuntimeError('claude -p started without a stdout pipe')
  got, tools, t0 = None, [], time.time()
  try:
    for line in p.stdout:
      if time.time() - t0 > timeout:
        break
      try:
        ev = json.loads(line)
      except json.JSONDecodeError:
        continue
      if ev.get('type') == 'assistant':
        for c in ev['message'].get('content', []):
          if c.get('type') == 'tool_use':
            tools.append(c['name'])
            if c['name'] == 'Skill':
              got = c['input'].get('skill', '').split(':')[-1]
              break
        if got or len(tools) >= max_tools:
          break
      elif ev.get('type') == 'result':
        break
  finally:
    p.kill()
    p.wait()
  return got or 'none', tools


def main():
  ap = argparse.ArgumentParser(description='Check which installed skill Claude invokes for each query.', epilog='Example: python3 scripts/trigger_test.py queries.json --runs 3', formatter_class=argparse.RawDescriptionHelpFormatter)
  ap.add_argument('queries', help='JSON file: [{"query": ..., "expect": [...], "cwd": ...}, ...]')
  ap.add_argument('--runs', type=int, default=1, help='runs per query; a query passes if over half its runs pick an expected skill (default 1)')
  ap.add_argument('--workers', type=int, default=5, help='parallel claude sessions (default 5)')
  ap.add_argument('--model', default=None, help='model ID to test with (default: claude -p default); use the one this session runs on')
  ap.add_argument('--timeout', type=int, default=150, help='seconds per run (default 150)')
  ap.add_argument('--max-tools', type=int, default=4, help='stop a run after this many non-Skill tool calls (default 4)')
  a = ap.parse_args()
  try:
    cases = json.load(open(a.queries))
    assert isinstance(cases, list) and all('query' in c and isinstance(c.get('expect'), list) for c in cases)
  except (OSError, json.JSONDecodeError, AssertionError) as e:
    print(f'Error: {a.queries} must be a JSON list of {{"query": str, "expect": [str], "cwd"?: str}} ({e or "bad shape"})', file=sys.stderr)
    sys.exit(2)
  neutral = tempfile.mkdtemp(prefix='trigger-test-')
  jobs = [(i, c) for i, c in enumerate(cases) for _ in range(a.runs)]

  def work(job):
    i, c = job
    cwd = os.path.expanduser(c.get('cwd', neutral))
    return i, one_run(c['query'], cwd, a.model, a.timeout, a.max_tools)

  picks = {i: [] for i in range(len(cases))}
  with ThreadPoolExecutor(a.workers) as ex:
    for i, (got, tools) in ex.map(work, jobs):
      picks[i].append({'skill': got, 'tools': tools})

  n_pass = 0
  for i, c in enumerate(cases):
    hits = sum(p['skill'] in c['expect'] for p in picks[i])
    ok = hits > len(picks[i]) / 2
    n_pass += ok
    print(json.dumps({'query': c['query'], 'cwd': c.get('cwd', 'neutral'), 'expect': c['expect'], 'picked': [p['skill'] for p in picks[i]], 'pass': ok}))
    print(f"{'PASS' if ok else 'FAIL'} {hits}/{len(picks[i])} expect={'/'.join(c['expect'])} picked={','.join(p['skill'] for p in picks[i])} | {c['query'][:70]}", file=sys.stderr)
  print(f'{n_pass}/{len(cases)} queries passed', file=sys.stderr)
  sys.exit(0 if n_pass == len(cases) else 1)


if __name__ == '__main__':
  main()
