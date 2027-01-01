"""entrust.py を、使い捨ての git リポジトリで動かす。"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills/entrusting-changes"
SCRIPT = SKILL / "scripts/entrust.py"
LINE = {
    "title": "t", "summary": "s",
    "events": [
        {"id": "lost", "tier": "A", "what": "消える", "paths": ["src/del.py"]},
        {"id": "wrong", "tier": "B", "what": "黙って間違う", "paths": ["src/calc/**"]},
        {"id": "down", "tier": "C", "what": "落ちる", "paths": ["src/**"]},
        {"id": "looks", "tier": "D", "what": "</script>見た目", "paths": ["**/*.md"]},
    ],
}
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "PYTHONUTF8": "1",
       **{f"GIT_{w}_{k}": v for w in ("AUTHOR", "COMMITTER") for k, v in (("NAME", "t"), ("EMAIL", "t@example.com"))}}


class Line(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.run_("git", "init", "-q", "-b", "main")
        self.commit("最初", {"README.md": "a"})

    def run_(self, *args):
        return subprocess.run(args, cwd=self.dir, env=ENV, capture_output=True, text=True, encoding="utf-8")

    def line(self, *args):
        return self.run_(sys.executable, str(SCRIPT), *args)

    def commit(self, message, files):
        for name, text in files.items():
            path = self.dir / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.run_("git", "add", "-A")
        self.assertEqual(self.run_("git", "commit", "-qm", message).returncode, 0)

    def install(self, line=LINE):
        self.commit("線を置く", {".agents/entrusting.json": json.dumps(line, ensure_ascii=False)})

    def routes(self, rng="HEAD^..HEAD"):
        r = self.line("check", rng)
        return r.returncode, r.stdout.splitlines()[-1]

    def test_heaviest_event_decides(self):
        self.install()
        for files, want in (
            ({"src/a/b.py": "1"}, (0, "あなたに聞く 0 / 別の確認を通す 0 / そのまま通す 1")),
            ({"src/calc/tax.py": "1", "src/x.py": "1"}, (0, "あなたに聞く 0 / 別の確認を通す 1 / そのまま通す 0")),
            ({"src/del.py": "1", "docs/日本 語.md": "1"}, (1, "あなたに聞く 1 / 別の確認を通す 0 / そのまま通す 0")),
            ({"top.md": "1"}, (0, "あなたに聞く 0 / 別の確認を通す 0 / そのまま通す 1")),
        ):
            with self.subTest(files=list(files)):
                self.commit("変更", files)
                self.assertEqual(self.routes(), want)

    def test_unknown_place_goes_to_the_person(self):
        self.install()
        self.commit("変更", {"other.bin": "1"})
        self.assertEqual(self.routes()[0], 1)

    def test_deleting_a_guarded_file_counts(self):
        self.install()
        self.commit("足す", {"src/del.py": "1"})
        (self.dir / "src/del.py").unlink()
        self.commit("消す", {})
        self.assertEqual(self.routes()[0], 1)

    def test_a_change_cannot_loosen_its_own_line(self):
        self.install()
        loose = json.loads(json.dumps(LINE))
        loose["events"][0]["tier"] = "D"
        self.commit("ゆるめる", {".agents/entrusting.json": json.dumps(loose), "src/del.py": "1"})
        self.assertEqual(self.routes()[0], 1)
        self.commit("次の変更", {"src/del.py": "2"})
        self.assertEqual(self.routes()[0], 0)

    def test_line_in_the_repository_wins_over_a_draft(self):
        self.install()
        self.commit("変更", {"src/del.py": "1"})
        draft = json.loads(json.dumps(LINE))
        draft["events"][0]["tier"] = "D"
        with tempfile.TemporaryDirectory() as other:
            path = Path(other) / "draft.json"
            path.write_text(json.dumps(draft), encoding="utf-8")
            self.assertEqual(self.line("check", "HEAD^..HEAD", "--line", str(path)).returncode, 1)

    def test_event_closed_by_machine_goes_to_another_reader(self):
        closed = json.loads(json.dumps(LINE))
        closed["events"][0]["closed"] = True
        self.install(closed)
        self.commit("変更", {"src/del.py": "1"})
        self.assertEqual(self.routes(), (0, "あなたに聞く 0 / 別の確認を通す 1 / そのまま通す 0"))

    def test_event_that_matches_nothing_is_reported(self):
        self.install()
        self.commit("変更", {"src/x.py": "1"})
        self.assertIn("「消える」に当たる変更が 1 件も無い", self.line("check", "HEAD^..HEAD").stdout)

    def test_broken_or_missing_line_stops(self):
        self.assertEqual(self.line("check", "HEAD").returncode, 2)
        self.install({"events": [{"id": "x", "tier": "Z", "what": "w", "paths": []}]})
        self.commit("変更", {"src/x.py": "1"})
        self.assertEqual(self.line("check", "HEAD^..HEAD").returncode, 2)

    def test_brief_lists_only_what_needs_care(self):
        self.install()
        out = self.line("brief").stdout
        self.assertIn("- 消える", out)
        self.assertIn("- 黙って間違う", out)
        self.assertNotIn("- 落ちる", out)

    def test_board_holds_the_data_and_loads_nothing(self):
        self.install()
        self.commit("変更 </script>", {"src/calc/tax.py": "1"})
        self.assertEqual(self.line("board", "HEAD^..HEAD", "board.html").returncode, 0)
        html = (self.dir / "board.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("</script>"), 1)
        self.assertNotIn("/*DATA*/null", html)
        self.assertIsNone(re.search(r"https?://", html))
        data = json.loads(re.search(r"^const DATA = (.*);$", html, re.M)[1])
        self.assertEqual(data["cs"][0]["e"], ["wrong", "down"])

    def test_example_in_the_reference_is_a_valid_line(self):
        text = (SKILL / "references/line.md").read_text(encoding="utf-8")
        self.install(json.loads(re.search(r"```json\n(.*?)\n```", text, re.S)[1]))
        self.assertEqual(self.line("brief").returncode, 0)

    # 取り込む直前 ------------------------------------------------------------

    def write(self, name, text):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def land(self, command, cwd=None):
        event = json.dumps({"cwd": str(cwd or self.dir), "tool_name": "Bash", "tool_input": {"command": command}})
        r = subprocess.run([sys.executable, str(SCRIPT), "hook-land"], input=event, cwd=self.dir, env=ENV, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        if not r.stdout:
            return None, ""
        out = json.loads(r.stdout)["hookSpecificOutput"]
        return out["permissionDecision"], out["permissionDecisionReason"]

    def read_by_another(self, reason):
        key = re.search(r"passed ([0-9a-f]{16}) ", reason)[1]
        self.assertEqual(self.line("passed", key, "--by", "reader", "--note", "n").returncode, 0)

    def test_silent_without_a_line_or_outside_git(self):
        self.write("src/del.py", "1")
        self.assertEqual(self.land("git add -A && git commit -m x"), (None, ""))
        with tempfile.TemporaryDirectory() as other:
            self.assertEqual(self.land("git commit -am x", other), (None, ""))

    def test_reader_first_then_the_person(self):
        self.install()
        self.write("src/calc/tax.py", "1")
        self.run_("git", "add", "-A")
        decision, reason = self.land("git commit -m x")
        self.assertEqual(decision, "deny")
        self.assertIn("- 黙って間違う", reason)
        self.read_by_another(reason)
        self.assertEqual(self.land("git commit -m x"), (None, ""))
        self.write("src/calc/tax.py", "2")  # 読んだ後に変えたら、読み直し
        self.run_("git", "add", "-A")
        self.assertEqual(self.land("git commit -m x")[0], "deny")

        self.write("src/del.py", "1")
        self.run_("git", "add", "-A")
        self.read_by_another(self.land("git commit -m x")[1])
        decision, reason = self.land("git commit -m x")
        self.assertEqual(decision, "ask")
        self.assertIn("- 消える", reason)

    def test_light_changes_pass_silently(self):
        self.install()
        self.write("src/x.py", "1")
        for command in ("git add -A && git commit -m x", "git status", "git log | head", "echo git commit"):
            self.assertEqual(self.land(command), (None, ""), command)

    def test_sees_what_the_same_command_is_about_to_add(self):
        self.install()
        self.write("src/del.py", "1")
        self.write("note.md", "1")
        self.assertEqual(self.land("git commit -m x")[0], None)  # 何も add していない
        for command in ("git add -A && git commit -m x", "git add src/del.py; git commit -m x", "cd src && git add . && git commit -m x", f"git -C {self.dir} add . && git commit -m x"):
            self.assertEqual(self.land(command)[0], "deny", command)
        self.assertEqual(self.land("git add note.md && git commit -m x"), (None, ""))

    def test_other_branches_are_free_until_they_land(self):
        self.install()
        self.write("src/calc/tax.py", "1")
        self.assertEqual(self.land("git switch -c work && git add -A && git commit -m x"), (None, ""))
        self.run_("git", "switch", "-qc", "work")
        self.commit("変更", {})
        self.run_("git", "switch", "-q", "main")
        decision, reason = self.land("git merge --no-ff -m 'm' work")
        self.assertEqual(decision, "deny")
        self.read_by_another(reason)
        self.assertEqual(self.land("git merge work"), (None, ""))
        self.assertEqual(self.land("git merge --abort"), (None, ""))

    def test_a_branch_cannot_bring_a_looser_line(self):
        self.install()
        self.run_("git", "switch", "-qc", "work")
        loose = json.loads(json.dumps(LINE))
        loose["events"] = [{**e, "tier": "D"} for e in loose["events"]]
        self.commit("ゆるめる", {".agents/entrusting.json": json.dumps(loose)})
        self.commit("消す処理", {"src/del.py": "1"})
        self.run_("git", "switch", "-q", "main")
        self.assertEqual(self.land("git merge work")[0], "deny")

    def test_first_line_is_shown_to_the_person(self):
        self.write(".agents/entrusting.json", json.dumps(LINE))
        self.assertEqual(self.land("git add -A && git commit -m x")[0], "ask")

    def test_push_is_the_gate_when_the_line_says_so(self):
        with tempfile.TemporaryDirectory() as remote:
            self.run_("git", "init", "-q", "--bare", "-b", "main", remote)
            self.install({**LINE, "gate": "push"})
            self.run_("git", "remote", "add", "origin", remote)
            self.assertEqual(self.run_("git", "push", "-qu", "origin", "main").returncode, 0)
            self.write("src/del.py", "1")
            self.assertEqual(self.land("git add -A && git commit -m x"), (None, ""))
            self.run_("git", "switch", "-qc", "work")
            self.commit("変更", {})
            self.assertEqual(self.land("git push -u origin work")[0], "deny")
            self.assertEqual(self.land("git push --dry-run"), (None, ""))

    def test_pull_request_lands_on_the_default_branch(self):
        with tempfile.TemporaryDirectory() as remote:
            self.run_("git", "init", "-q", "--bare", "-b", "main", remote)
            self.install()
            self.run_("git", "remote", "add", "origin", remote)
            self.run_("git", "push", "-qu", "origin", "main")
            self.run_("git", "switch", "-qc", "work")
            self.commit("変更", {"src/calc/tax.py": "1"})
            self.assertEqual(self.land("git push -u origin work"), (None, ""))
            self.assertEqual(self.land("gh pr merge --squash")[0], "deny")
            self.assertEqual(self.land("git push origin HEAD:main")[0], "deny")
            self.assertEqual(self.land("gh pr merge 12 --squash")[0], "ask")  # ほかの PR の中身は見られない

    def test_start_gives_the_instruction_only_where_a_line_is(self):
        start = lambda: subprocess.run([sys.executable, str(SCRIPT), "hook-start"], input=json.dumps({"cwd": str(self.dir)}), env=ENV, capture_output=True, text=True, encoding="utf-8").stdout
        self.assertEqual(start(), "")
        self.install()
        self.assertIn("- 消える", start())

    # 預けた後 ----------------------------------------------------------------

    def test_record_says_when_to_widen_and_when_to_take_back(self):
        agreed = {**LINE, "agreed": "2020-01-01"}
        self.install(agreed)
        self.commit("1", {"src/calc/a.py": "1"})
        self.assertIn("1 件、後で見つかった間違い 0 件、失敗率は高くて 95%", self.line("record", "HEAD").stdout)
        for n in range(24):
            self.run_("git", "commit", "-q", "--allow-empty", "-m", "空")
            self.commit(str(n), {"src/calc/a.py": f"x{n}"})
        out = self.line("record", "HEAD").stdout
        self.assertIn("25 件、後で見つかった間違い 0 件、失敗率は高くて 11%\n   → 広げる案を出せる", out)
        missed = {**agreed, "misses": [{"date": "2021-01-01", "event": "wrong", "note": "n"}]}
        self.write(".agents/entrusting.json", json.dumps(missed))
        self.assertIn("間違い 1 件、失敗率は高くて 18%\n   → 戻す", self.line("record", "HEAD").stdout)
        moved = {**missed, "moves": [{"date": "2999-01-01", "event": "wrong", "from": "B", "to": "A", "why": "w"}]}
        self.write(".agents/entrusting.json", json.dumps(moved))
        self.assertIn("B  黙って間違う\n   0 件", self.line("record", "HEAD").stdout)
        self.assertEqual(self.line("record", "HEAD", "--line", "/dev/null").returncode, 2)


if __name__ == "__main__":
    unittest.main()
