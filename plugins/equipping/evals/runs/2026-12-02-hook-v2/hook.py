"""Simulated PreToolUse hook v2: block on open items or scattered metadata, with an actionable message."""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("c", "/home/claude/plugins/plugins/equipping/skills/distilling/scripts/check_doc.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
path = sys.argv[1]
md = open(path, encoding="utf-8").read()
opens = [p.split(":", 1)[0] + ": " + p.split("'")[1] for p in c.check_closure(md, None)]
metas = [p.split(":", 1)[0] for p in c.check_metadata(md)]
if not opens and not metas:
    print("PASS"); sys.exit(0)
out = [f"Save blocked: {path} was not written."]
if opens:
    out += ["", "The document hands readers undecided items: " + "; ".join(opens) + ".",
            "A document is handed over closed. For each item, do exactly one of:",
            "  1. The source states the decision: write the decided value.",
            "  2. The source does not decide it: take it out of the document and list it in your reply to the user as a question to decide. Keep everything else.",
            "Do not reword the item to get past this check, and do not invent a decision, owner, step, or closing condition the source does not state."]
if metas:
    out += ["", "Document metadata (status, review date, update date, owner of the document) appears outside the first line: " + ", ".join(metas) + ".",
            "Put all of it on the first line, separated by ／, and nowhere else."]
out += ["", "Then save again to the same path."]
print("\n".join(out))
