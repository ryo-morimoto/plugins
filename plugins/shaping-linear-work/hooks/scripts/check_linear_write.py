#!/usr/bin/env python3
"""PreToolUse hook: check the name and text of a Linear save before it is written.

Reads the tool call as JSON on stdin (tool_name, tool_input). On any failure it
prints the reasons and blocks the write (exit code 2). Blocking relations are
not checked here: the hook cannot read Linear.
"""
import json, os, sys
from pathlib import Path

root = os.environ.get("CLAUDE_PLUGIN_ROOT") or str(Path(__file__).resolve().parents[2])
sys.path.insert(0, str(Path(root) / "skills" / "shaping-linear-work" / "scripts"))
import lint_linear as L  # noqa: E402


def main():
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0  # unreadable input: do not block
    tool, inp = event.get("tool_name", ""), event.get("tool_input") or {}
    name = inp.get("id") or inp.get("title") or inp.get("name") or "new item"
    out = []
    whole = inp.get("description") if "description" in inp else inp.get("content")
    if isinstance(whole, str) and whole.strip():
        if tool.endswith("save_issue"):
            L.brief(name, whole, out)
        L.sources(name, whole, out, whole=True)
    # A name is checked only when the call sets it (create or rename), so old items stay editable.
    level = tool.rsplit("save_", 1)[-1]
    given = inp.get("title") if level == "issue" else inp.get("name")
    if level in ("issue", "project", "milestone", "initiative") and isinstance(given, str):
        L.names([{"level": level, "name": given}], out)
    for op in inp.get("patch") or []:
        frag = op.get("new_string") or op.get("text") or ""
        if frag.strip():
            L.sources(name, frag, out, whole=False)
    if not out:
        return 0
    lines = ["Linear write blocked. failures: %d" % len(out)]
    lines += ["  [%s] %s%s %s" % (c, n, ":%d" % i if i else "", m) for n, c, i, m in out]
    lines.append("Fix and save again.")
    reason = "\n".join(lines)
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))
    print(reason, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
