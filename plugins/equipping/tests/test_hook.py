"""The PreToolUse hook on Linear document saves, run as Claude Code runs it (JSON on stdin)."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK = ROOT / "hooks" / "scripts" / "check_doc_write.py"
RUNS = ROOT / "evals" / "runs"


def run(tool_input, tool="mcp__linear__save_document"):
    p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"tool_name": tool, "tool_input": tool_input}),
                       capture_output=True, text=True)
    return p.returncode, p.stderr


class Hook(unittest.TestCase):
    def test_open_item_blocks_with_actionable_message(self):
        code, err = run({"content": "状態：確定\n\n議事録の置き場所: 未定"})
        self.assertEqual(code, 2)
        self.assertIn("take it out of the document", err)
        self.assertIn("Do not reword", err)

    def test_scattered_metadata_blocks(self):
        code, err = run({"content": "# 題\n\n見直し日: 2027-03-01"})
        self.assertEqual(code, 2)
        self.assertIn("first line", err)

    def test_patch_fragment_checked(self):
        code, _ = run({"id": "d1", "patch": [{"old_string": "a", "new_string": "ロールバック手順: TBD"}]})
        self.assertEqual(code, 2)

    def test_clean_document_passes(self):
        code, _ = run({"content": "状態：確定／見直し：2027-03-01\n\n# 題\n\n本文。"})
        self.assertEqual(code, 0)

    def test_unreadable_input_passes(self):
        p = subprocess.run([sys.executable, str(HOOK)], input="not json", capture_output=True, text=True)
        self.assertEqual(p.returncode, 0)

    def test_eval_answers(self):
        """Documents from the eval: v1 slipped past by rewording into front matter; v2 answers are closed."""
        blocked = RUNS / "2026-12-02-skill-vs-hook" / "answers" / "A-hook.md"
        closed = RUNS / "2026-12-02-hook-v2" / "answers" / "B-hook2.md"
        self.assertEqual(run({"content": blocked.read_text(encoding="utf-8")})[0], 2)
        self.assertEqual(run({"content": closed.read_text(encoding="utf-8")})[0], 0)


if __name__ == "__main__":
    unittest.main()
