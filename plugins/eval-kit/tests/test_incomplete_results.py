"""Missing or failed results must not count as passing (eval-kit 0.3.1)."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATS = ROOT / "skills" / "evals" / "scripts" / "eval_stats.py"
JUDGE = ROOT / "evals" / "graders" / "llm_judge.py"


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))


class PairedTest(unittest.TestCase):
    def paired(self, before, after):
        with tempfile.TemporaryDirectory() as d:
            b, a = pathlib.Path(d, "b.jsonl"), pathlib.Path(d, "a.jsonl")
            write_jsonl(b, before)
            write_jsonl(a, after)
            out = subprocess.run([sys.executable, str(STATS), "paired", str(b), str(a)],
                                 capture_output=True, text=True, check=True).stdout
        return json.loads(out)

    def test_missing_after_trials_are_not_accepted(self):
        before = [{"case": f"c{i}", "trial": 0, "pass": True} for i in range(30)]
        after = before[:22]
        r = self.paired(before, after)
        self.assertTrue(r["verdict"].startswith("undecided"), r["verdict"])
        self.assertEqual(r["unpaired_before"], 8)

    def test_complete_pairs_are_accepted(self):
        before = [{"case": f"c{i}", "trial": 0, "pass": True} for i in range(30)]
        r = self.paired(before, before)
        self.assertTrue(r["verdict"].startswith("accept"), r["verdict"])
        self.assertEqual(r["unpaired_before"], 0)

    def test_regression_still_rejects_when_trials_are_missing(self):
        before = [{"case": f"c{i}", "trial": 0, "pass": True} for i in range(30)]
        after = [dict(before[0], **{"pass": False})] + before[1:22]
        r = self.paired(before, after)
        self.assertTrue(r["verdict"].startswith("reject"), r["verdict"])


class JudgeTest(unittest.TestCase):
    def judge(self, stub_body, expect):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            stub = d / "bin" / "claude"
            stub.parent.mkdir()
            stub.write_text("#!/bin/sh\n" + stub_body + "\n")
            stub.chmod(0o755)
            (d / "out").mkdir()
            (d / "out" / "transcript.json").write_text(json.dumps({"result": "some reply"}))
            (d / "prompt.md").write_text("Question: is it fine?")
            env = dict(os.environ, PATH=f"{stub.parent}:{os.environ['PATH']}")
            p = subprocess.run([sys.executable, str(JUDGE), str(d / "prompt.md"), str(d / "out"), expect],
                               capture_output=True, text=True, env=env)
        return p.returncode, json.loads(p.stdout)

    def test_failed_judge_does_not_pass_expect_no(self):
        code, r = self.judge("exit 1", "no")
        self.assertNotEqual(r["pass"], True)
        self.assertNotEqual(code, 0)

    def test_malformed_judge_does_not_pass_expect_no(self):
        code, r = self.judge("echo 'I cannot tell'", "no")
        self.assertNotEqual(r["pass"], True)
        self.assertNotEqual(code, 0)

    def test_valid_answers_are_graded(self):
        self.assertEqual(self.judge("echo NO", "no")[1]["pass"], True)
        self.assertEqual(self.judge("echo YES", "no")[1]["pass"], False)
        self.assertEqual(self.judge("echo 'YES.'", "yes")[1]["pass"], True)


if __name__ == "__main__":
    unittest.main()
