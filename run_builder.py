#!/usr/bin/env python3
"""Run Claude Code (headless) on BUILD_BRIEF.md for the AI secret diary entry.

Reads the brief, passes it as the prompt to `claude -p --output-format json`
with cwd=WORKDIR, stdin DEVNULL, timeout 3600s, and writes the JSON result
to claude-session-ai-secret-diary.json. Prints EXIT / SESSION_ID / RESULT_HEAD.
Do NOT pass --dangerously-skip-permissions: ~/.claude/settings.json already
has permissions.allow + permissionMode acceptEdits.
"""
import json
import subprocess
import sys
from pathlib import Path

WORKDIR = Path("/home/hatch/workspace/projects/makefun-entries/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc")
CLAUDE = "/home/hatch/workspace/tools/claude-code/node_modules/.bin/claude"
BRIEF = WORKDIR / "BUILD_BRIEF.md"
OUT = WORKDIR / "claude-session-ai-secret-diary.json"

brief_text = BRIEF.read_text(encoding="utf-8")

proc = subprocess.run(
    [CLAUDE, "-p", "--output-format", "json", brief_text],
    cwd=str(WORKDIR),
    stdin=subprocess.DEVNULL,
    capture_output=True,
    text=True,
    timeout=3600,
)

print("EXIT:", proc.returncode)
if proc.stdout:
    OUT.write_text(proc.stdout, encoding="utf-8")
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        data = None
    if isinstance(data, dict):
        print("SESSION_ID:", data.get("session_id"))
        result = data.get("result") or ""
        print("RESULT_HEAD:", result[:3000])
    else:
        print("SESSION_ID: (unparsed output)")
        print("RESULT_HEAD:", proc.stdout[:3000])
else:
    print("SESSION_ID: (no stdout)")
if proc.stderr:
    print("STDERR_TAIL:", proc.stderr[-2000:])
sys.exit(proc.returncode)
