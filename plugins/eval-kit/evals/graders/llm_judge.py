#!/usr/bin/env python3
"""Binary LLM judge (unvalidated in the lite profile). Usage: llm_judge.py <prompt.md> <out_dir> [expect=yes|no]."""
import json, subprocess, sys, pathlib
prompt = pathlib.Path(sys.argv[1]).read_text()
out = pathlib.Path(sys.argv[2]); expect = (sys.argv[3] if len(sys.argv) > 3 else "yes").lower()
reply = json.loads((out / "transcript.json").read_text()).get("result", "")
q = prompt + "\n\n<reply>\n" + reply + "\n</reply>\n\nAnswer with exactly YES or NO."
proc = subprocess.run(["claude", "-p", q], capture_output=True, text=True)
ans = proc.stdout.strip().upper()
if proc.returncode != 0 or not ans.startswith(("YES", "NO")):
    # No judgment was made; report a grader error instead of a pass or fail.
    print(json.dumps({"pass": None, "error": f"judge failed: exit={proc.returncode}, output={ans[:40]!r}"}))
    sys.exit(2)
said_yes = ans.startswith("YES")
print(json.dumps({"pass": said_yes == (expect == "yes"), "why": f"judge={ans[:20]}, expected={expect}"}))
