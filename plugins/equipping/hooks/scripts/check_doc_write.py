#!/usr/bin/env python3
"""PreToolUse hook: block a Linear document save that hands readers undecided items or scattered metadata.

Reads the tool call as JSON on stdin (tool_name, tool_input). On failure it prints an actionable
reason and blocks the write (exit code 2). A patch is checked for undecided items only, because a
fragment cannot tell where the first line is.

The message says what to do and what not to do: in an eval (evals/runs/2026-12-02-*), a message
that only named the failure made agents reword items past the check and invent closing conditions;
this wording made them remove the items and ask the user instead.
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

root = Path(os.environ.get("CLAUDE_PLUGIN_ROOT") or Path(__file__).resolve().parents[2])
spec = importlib.util.spec_from_file_location("check_doc", root / "scripts" / "check_doc.py")
check_doc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_doc)

CLOSE = [
    "A document is handed over closed. For each item, do exactly one of:",
    "  1. The source states the decision: write the decided value.",
    "  2. The source does not decide it: take it out of the document and list it in your reply to the user"
    " as a question to decide. Keep everything else.",
    "Do not reword the item to get past this check, and do not invent a decision, owner, step,"
    " or closing condition the source does not state.",
]
META = ["Put all of it on the first line, separated by ／, and nowhere else."]


def reason_for(whole, fragments):
    opens, metas = [], []
    if whole:
        opens += check_doc.check_closure(whole, None)
        metas += check_doc.check_metadata(whole)
    for frag in fragments:
        opens += check_doc.check_closure(frag, None)
    if not opens and not metas:
        return None
    out = ["Linear document save blocked."]
    if opens:
        items = [p.split(":", 1)[0] + ": " + p.split("'")[1] for p in opens]
        out += ["", "The document hands readers undecided items: " + "; ".join(items) + ".", *CLOSE]
    if metas:
        out += ["", "Document metadata (status, review date, update date, owner) appears outside the first line: "
                + ", ".join(p.split(":", 1)[0] for p in metas) + ".", *META]
    out += ["", "Then save again."]
    return "\n".join(out)


def main():
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0  # unreadable input: do not block
    inp = event.get("tool_input") or {}
    whole = inp.get("content") if isinstance(inp.get("content"), str) else ""
    frags = [op.get("new_string") or op.get("text") or "" for op in inp.get("patch") or []]
    reason = reason_for(whole, [f for f in frags if f.strip()])
    if not reason:
        return 0
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))
    print(reason, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
