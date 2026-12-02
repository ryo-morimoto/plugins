#!/usr/bin/env python3
"""Binary LLM judge (unvalidated in the lite profile). Usage: llm_judge.py <prompt.md> <out_dir> [expect=yes|no]."""
import json, subprocess, sys, pathlib
prompt = pathlib.Path(sys.argv[1]).read_text()
out = pathlib.Path(sys.argv[2]); expect = (sys.argv[3] if len(sys.argv) > 3 else "yes").lower()
reply = json.loads((out / "transcript.json").read_text()).get("result", "")
q = prompt + "\n\n<reply>\n" + reply + "\n</reply>\n\nAnswer with exactly YES or NO."
ans = subprocess.run(["claude", "-p", q], capture_output=True, text=True).stdout.strip().upper()
said_yes = ans.startswith("YES")
print(json.dumps({"pass": said_yes == (expect == "yes"), "why": f"judge={ans[:20]}, expected={expect}"}))
