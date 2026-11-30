"""Free checks: the checker's self-test, its settings, the hook, and the size limit."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
SKILL = PLUGIN / "skills" / "shaping-linear-work"
LINT = SKILL / "scripts" / "lint_linear.py"
HOOK = PLUGIN / "hooks" / "scripts" / "check_linear_write.py"
EXPECTED = {"R1": 3, "R2": 1, "R3": 1, "N1": 1, "N2": 1, "N3": 1, "N4": 1, "N5": 1, "N6": 1, "N7": 1,
            "P1": 1, "P2": 3, "B1": 1, "B2": 1, "B3": 1, "S1": 2, "S2": 1, "S3": 1,
            "I1": 1, "I2": 1, "I3": 1, "U1": 1}


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        # A private HOME and working directory keep the machine's own settings out.
        self.env = {k: v for k, v in os.environ.items() if k != "SHAPING_LINEAR_CONFIG"}
        self.env.update(HOME=str(self.tmp), PYTHONDONTWRITEBYTECODE="1", CLAUDE_PLUGIN_ROOT=str(PLUGIN))

    def run_script(self, script, *args, stdin=""):
        return subprocess.run([sys.executable, str(script), *map(str, args)], input=stdin, capture_output=True,
                              text=True, encoding="utf-8", env=self.env, cwd=self.tmp)

    def codes(self, directory):
        out = self.run_script(LINT, directory).stdout
        return Counter(re.findall(r"^  \[([A-Z]\d)\]", out, re.M))

    def draft(self, name, text):
        path = self.tmp / "draft" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return self.tmp / "draft"


class Checker(Case):
    def test_selftest_reports_every_planted_defect(self):
        self.assertEqual(self.codes(SKILL / "scripts" / "selftest"), Counter(EXPECTED))

    def test_nothing_checked_never_passes(self):
        (self.tmp / "empty").mkdir()
        self.assertEqual(self.run_script(LINT, self.tmp / "missing").returncode, 2)
        self.assertEqual(self.run_script(LINT, self.tmp / "empty").returncode, 1)
        self.assertEqual(self.run_script(LINT).returncode, 2)

    def test_clean_input_passes(self):
        d = self.draft("names.json", json.dumps([{"level": "issue", "name": "検索の応答時間を測る"}], ensure_ascii=False))
        self.assertEqual(self.run_script(LINT, d).returncode, 0)

    def test_workspace_settings_add_hosts_and_standards(self):
        d = self.draft("docs/memo.md", "ISO 9001 の話。[社内](<https://docs.wiki.example.com/a>)\n")
        self.assertEqual(self.codes(d), Counter({"S1": 2}))
        config = self.tmp / "settings.json"
        config.write_text(json.dumps({"internal_hosts": ["wiki.example.com"], "standards": ["ISO 9001"]}), encoding="utf-8")
        self.env["SHAPING_LINEAR_CONFIG"] = str(config)
        self.assertEqual(self.codes(d), Counter({"S3": 1}))

    def test_lookalike_host_is_not_internal(self):
        d = self.draft("docs/memo.md", "[x](<https://linear.app.example.org/a>)\n")
        self.assertEqual(self.codes(d), Counter({"S1": 2}))


class Hook(Case):
    def save(self, tool, **tool_input):
        event = json.dumps({"tool_name": tool, "tool_input": tool_input}, ensure_ascii=False)
        return self.run_script(HOOK, stdin=event).returncode

    def test_bad_name_is_blocked(self):
        self.assertEqual(self.save("mcp__linear__save_milestone", name="性能の改善 フェーズ2。"), 2)

    def test_issue_without_brief_is_blocked(self):
        self.assertEqual(self.save("mcp__linear__save_issue", title="応答時間を測る", description="## やること\n測る。"), 2)

    def test_status_change_passes(self):
        self.assertEqual(self.save("mcp__linear__save_issue", id="ENG-1", state="Done"), 0)


class Size(unittest.TestCase):
    def test_skill_fits_the_limit(self):
        self.assertLessEqual(len((SKILL / "SKILL.md").read_text(encoding="utf-8")), 2000)


if __name__ == "__main__":
    unittest.main()
