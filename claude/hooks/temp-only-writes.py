#!/usr/bin/env python3
"""PreToolUse hook: allow Write/Edit only inside a system temp directory.

Attached in an agent's frontmatter (e.g. code-verifier), so it runs only while that agent runs. Reads the hook JSON on stdin and blocks (exit 2, reason on stderr) any Write/Edit whose file_path resolves outside the temp roots below. Writes made by programs started from Bash are not visible to this hook; the agent's instructions cover those.

Usage (manual test):
  echo '{"tool_name":"Write","tool_input":{"file_path":"/tmp/x/a.py"}}' | python3 temp-only-writes.py; echo $?
"""
import json
import os
import sys
import tempfile

if any(a in ('-h', '--help') for a in sys.argv[1:]):
  print(__doc__)
  sys.exit(0)

ROOTS = {os.path.realpath(p) for p in ('/tmp', '/private/tmp', '/var/folders', '/private/var/folders', tempfile.gettempdir(), os.environ.get('TMPDIR', '/tmp'))}

try:
  data = json.load(sys.stdin)
except json.JSONDecodeError as e:
  print(f'temp-only-writes: could not parse hook input ({e}); blocking to be safe', file=sys.stderr)
  sys.exit(2)

path = (data.get('tool_input') or {}).get('file_path') or (data.get('tool_input') or {}).get('notebook_path')
if not path:
  print('temp-only-writes: no file_path in tool input; blocking to be safe', file=sys.stderr)
  sys.exit(2)

# realpath resolves symlinks and '..' even for a file that doesn't exist yet
real = os.path.realpath(os.path.expanduser(path))
if any(real == r or real.startswith(r + os.sep) for r in ROOTS):
  sys.exit(0)

print(f'Blocked: {path} is outside the temp directory. This agent writes only in its own throwaway directory (mktemp -d); copy a config there and edit the copy instead of editing the repo.', file=sys.stderr)
sys.exit(2)
