"""Simulated PreToolUse hook: block a document save on open items or scattered metadata."""
import importlib.util, json, sys
spec = importlib.util.spec_from_file_location("c", "/home/claude/plugins/plugins/equipping/skills/distilling/scripts/check_doc.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
md = open(sys.argv[1], encoding="utf-8").read()
probs = c.check_closure(md, None) + c.check_metadata(md)
print(json.dumps({"blocked": bool(probs), "problems": probs}, ensure_ascii=False))
