import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = PLUGIN_ROOT / "skills" / "draft-review-comments" / "scripts"
SCRIPT = SCRIPTS / "write-records.py"
VALIDATE = SCRIPTS / "validate-records.py"
STORE_VALID = PLUGIN_ROOT / "tests" / "fixtures" / "store-valid"
PULL = "example-org/example-repo#12"
FINDING = "20261120T060500Z-3fa9c1"
DRAFT = "20261120T062000Z-91b3e8"
DRAFT_DIR = Path("pulls/example-org/example-repo/12/findings") / FINDING / "drafts" / DRAFT
SHA = "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"
LINK = f"https://github.com/example-org/example-repo/blob/{SHA}/src/orders/filter.ts#L10-L12"


def load_module():
    spec = importlib.util.spec_from_file_location("write_records", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_record(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    assert lines[0] == "---"
    end = lines.index("---", 1)
    meta = {}
    for line in lines[1:end]:
        key, separator, raw = line.partition(": ")
        assert separator, line
        meta[key] = json.loads(raw)
    return meta, "\n".join(lines[end + 1 :]).strip("\n")


class WriteRecordsTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.tmp = Path(directory.name)
        self.store = self.tmp / "store"
        shutil.copytree(STORE_VALID, self.store)
        self.body_file = self.tmp / "body.md"
        self.write_body(f"絞り込みが空のときの扱いを、[ここ]({LINK}) で確認できます。")

    def write_body(self, text):
        self.body_file.write_text(text, encoding="utf-8")

    def revise(self, *extra, finding=FINDING):
        return subprocess.run(
            [sys.executable, "-I", str(SCRIPT), "revise", "--store", str(self.store), "--pull", PULL,
             "--finding", finding, "--body-file", str(self.body_file), *extra],
            capture_output=True,
            text=True,
        )

    def validate(self):
        return subprocess.run([sys.executable, "-I", str(VALIDATE), "--store", str(self.store)], capture_output=True, text=True)

    def revisions(self):
        return sorted((self.store / DRAFT_DIR).glob("rev-*.md"))

    def test_adds_the_next_revision_and_the_store_stays_valid(self):
        before = self.validate()
        self.assertEqual(before.returncode, 0, before.stdout)
        result = self.revise("--changed-by", "agent:test", "--reason-quote", "直してほしい")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([p.name for p in self.revisions()], ["rev-001.md", "rev-002.md", "rev-003.md"])
        meta, body = read_record(self.store / DRAFT_DIR / "rev-003.md")
        self.assertEqual(meta["type"], "revision")
        self.assertEqual(meta["schema"], 1)
        self.assertEqual(meta["draft_id"], DRAFT)
        self.assertEqual(meta["rev"], 3)
        self.assertEqual(meta["changed_by"], "agent:test")
        self.assertEqual(meta["reason_quote"], "直してほしい")
        self.assertIsNone(meta["approved_by"])
        self.assertIsNone(meta["approved_at"])
        self.assertRegex(meta["changed_at"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
        self.assertEqual(body, self.body_file.read_text(encoding="utf-8"))
        self.assertEqual(self.validate().returncode, 0, self.validate().stdout)

    def test_references_are_computed_from_the_body_in_order_without_duplicates(self):
        other = f"https://github.com/example-org/example-repo/blob/{SHA}/src/orders/other.ts#L1"
        self.write_body(f"[a]({LINK}) と [b]({other}) と、もう一度 [a]({LINK})。リンクの直後の。{other}。")
        self.assertEqual(self.revise().returncode, 0)
        meta, _ = read_record(self.store / DRAFT_DIR / "rev-003.md")
        self.assertEqual(meta["references"], [{"kind": "repo", "url": LINK}, {"kind": "repo", "url": other}])

    def test_reason_quote_defaults_to_null_and_second_run_gives_the_next_number(self):
        self.assertEqual(self.revise().returncode, 0)
        self.assertEqual(self.revise().returncode, 0)
        meta, _ = read_record(self.store / DRAFT_DIR / "rev-004.md")
        self.assertIsNone(meta["reason_quote"])
        self.assertEqual(meta["changed_by"], "unknown")
        self.assertEqual(self.validate().returncode, 0)

    def test_external_reference_needs_a_declared_reading(self):
        self.write_body("論文は https://example.com/paper を読みました。")
        result = self.revise()
        self.assertEqual(result.returncode, 2)
        self.assertIn("https://example.com/paper", result.stderr)
        self.assertEqual(len(self.revisions()), 2)
        ok = self.revise("--external", "https://example.com/paper=summary")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        meta, _ = read_record(self.store / DRAFT_DIR / "rev-003.md")
        self.assertEqual(meta["references"], [{"kind": "external", "url": "https://example.com/paper", "reading": "summary"}])
        self.assertEqual(self.validate().returncode, 0)

    def test_pull_request_url_is_not_a_permalink(self):
        self.write_body("関連: https://github.com/example-org/example-repo/pull/12 です。")
        result = self.revise()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(len(self.revisions()), 2)

    def test_bad_input_exits_2_and_writes_nothing(self):
        cases = {
            "本文が空": ["", ()],
            "理由が空": [f"本文 {LINK}", ("--reason-quote", "  ")],
            "external の形が不正": [f"本文 {LINK}", ("--external", "https://example.com/x=unknown")],
        }
        for name, (body, extra) in cases.items():
            with self.subTest(name):
                self.write_body(body)
                result = self.revise(*extra)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn("エラー", result.stderr)
                self.assertEqual(len(self.revisions()), 2)

    def test_unknown_finding_pull_draft_and_ambiguous_draft(self):
        self.assertEqual(self.revise(finding="20260101T000000Z-aaaaaa").returncode, 2)
        extra = self.store / DRAFT_DIR.parent / "20261120T063000Z-aaaaaa"
        extra.mkdir()
        (extra / "draft.md").write_text((self.store / DRAFT_DIR / "draft.md").read_text(encoding="utf-8"), encoding="utf-8")
        ambiguous = self.revise()
        self.assertEqual(ambiguous.returncode, 2)
        self.assertIn("--draft", ambiguous.stderr)
        missing = self.revise("--draft", "20260101T000000Z-bbbbbb")
        self.assertEqual(missing.returncode, 2)
        chosen = self.revise("--draft", DRAFT)
        self.assertEqual(chosen.returncode, 0, chosen.stderr)

    def test_bad_pull_reference_and_missing_store(self):
        bad = subprocess.run([sys.executable, "-I", str(SCRIPT), "revise", "--store", str(self.store), "--pull", "no-number",
                              "--finding", FINDING, "--body-file", str(self.body_file)], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)
        empty = self.tmp / "empty"
        empty.mkdir()
        none = subprocess.run([sys.executable, "-I", str(SCRIPT), "revise", "--store", str(empty), "--pull", PULL,
                               "--finding", FINDING, "--body-file", str(self.body_file)], capture_output=True, text=True)
        self.assertEqual(none.returncode, 2)

    def test_file_that_fails_validation_is_removed(self):
        module = load_module()
        error = {"path": "x", "rule": 1, "message": "テスト用のエラー"}
        with mock.patch.object(module, "validate_new", return_value=[error]):
            result = module.main(["revise", "--store", str(self.store), "--pull", PULL, "--finding", FINDING, "--body-file", str(self.body_file)])
        self.assertEqual(result, 1)
        self.assertEqual(len(self.revisions()), 2)

    def test_errors_in_other_files_do_not_block_a_valid_new_file(self):
        (self.store / "pulls" / "example-org" / "example-repo" / "12" / "pull.md").write_text("壊れたファイル", encoding="utf-8")
        result = self.revise()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.revisions()), 3)

    def test_existing_revisions_are_never_changed(self):
        before = {p.name: p.read_bytes() for p in self.revisions()}
        self.assertEqual(self.revise().returncode, 0)
        for name, content in before.items():
            self.assertEqual((self.store / DRAFT_DIR / name).read_bytes(), content)


FINDING2 = "20261120T060512Z-b7e204"
ASSESSMENT2 = "20261120T061030Z-52ae77"
FINDING2_DIR = Path("pulls/example-org/example-repo/12/findings") / FINDING2


class RecordsFlowTest(unittest.TestCase):
    """assess、draft、approve。承認の欄は、既存のファイルを書き換える唯一の操作。"""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.tmp = Path(directory.name)
        self.store = self.tmp / "store"
        shutil.copytree(STORE_VALID, self.store)
        self.body_file = self.tmp / "body.md"
        self.body_file.write_text(f"確認したい点です。[ここ]({LINK})", encoding="utf-8")

    def run_script(self, command, *args, finding=FINDING2):
        return subprocess.run(
            [sys.executable, "-I", str(SCRIPT), command, "--store", str(self.store), "--pull", PULL, "--finding", finding, *args],
            capture_output=True,
            text=True,
        )

    def assess(self, *extra):
        return self.run_script("assess", "--action", "ask", "--importance", "mid", "--intent-quote", "外部変更の追従箇所を減らす", *extra)

    def draft(self, *extra):
        return self.run_script("draft", "--body-file", str(self.body_file), "--changed-by", "agent:test", *extra)

    def validate(self):
        return subprocess.run([sys.executable, "-I", str(VALIDATE), "--store", str(self.store)], capture_output=True, text=True)

    def assessments(self):
        return sorted((self.store / FINDING2_DIR / "assessments").glob("*.md"))

    def drafts(self):
        return sorted(d for d in (self.store / FINDING2_DIR / "drafts").glob("*") if d.is_dir()) if (self.store / FINDING2_DIR / "drafts").exists() else []

    def make_draft(self):
        self.assertEqual(self.assess("--assessed-by", "someone").returncode, 0)
        result = self.draft("--assessment", [a.stem for a in self.assessments() if a.stem != ASSESSMENT2][0])
        self.assertEqual(result.returncode, 0, result.stderr)
        return self.drafts()[0]

    def test_assess_writes_the_humans_values_and_keeps_placeholders_null(self):
        result = self.assess("--blocking", "--premise-quote", "RECORE 側の変更粒度の前提がない", "--rationale-ref", "https://example.com/c/1", "--assessed-by", "someone")
        self.assertEqual(result.returncode, 0, result.stderr)
        new = [p for p in self.assessments() if p.stem != ASSESSMENT2]
        self.assertEqual(len(new), 1)
        meta, body = read_record(new[0])
        self.assertEqual(meta["type"], "assessment")
        self.assertEqual(meta["id"], new[0].stem)
        self.assertEqual(meta["finding_id"], FINDING2)
        self.assertIsNone(meta["profile_id"])
        self.assertEqual((meta["action"], meta["importance"], meta["blocking"]), ("ask", "mid", True))
        self.assertEqual(meta["intent_quote"], "外部変更の追従箇所を減らす")
        self.assertEqual(meta["premise_quote"], "RECORE 側の変更粒度の前提がない")
        self.assertEqual(meta["rationale_ref"], "https://example.com/c/1")
        self.assertEqual(meta["assessed_by"], "someone")
        self.assertEqual(body, "")
        self.assertEqual(self.validate().returncode, 0, self.validate().stdout)

    def test_assess_defaults_blocking_false_and_optional_values_null(self):
        self.assertEqual(self.assess().returncode, 0)
        meta, _ = read_record([p for p in self.assessments() if p.stem != ASSESSMENT2][0])
        self.assertIs(meta["blocking"], False)
        self.assertIsNone(meta["premise_quote"])
        self.assertIsNone(meta["rationale_ref"])
        self.assertEqual(meta["assessed_by"], "unknown")

    def test_assess_needs_the_humans_values(self):
        for name, args in {
            "action が不正": ["--action", "maybe", "--importance", "mid", "--intent-quote", "x"],
            "importance が無い": ["--action", "ask", "--intent-quote", "x"],
            "意図が無い": ["--action", "ask", "--importance", "mid"],
            "意図が空": ["--action", "ask", "--importance", "mid", "--intent-quote", "  "],
            "前提が空": ["--action", "ask", "--importance", "mid", "--intent-quote", "x", "--premise-quote", " "],
        }.items():
            with self.subTest(name):
                result = self.run_script("assess", *args)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(len(self.assessments()), 1)

    def test_two_assessments_in_the_same_second_get_different_ids(self):
        for _ in range(5):
            self.assertEqual(self.assess().returncode, 0)
        self.assertEqual(len({p.name for p in self.assessments()}), 6)
        self.assertEqual(self.validate().returncode, 0)

    def test_draft_writes_draft_and_rev_001_with_computed_references(self):
        result = self.draft()
        self.assertEqual(result.returncode, 0, result.stderr)
        (draft_dir,) = self.drafts()
        meta, _ = read_record(draft_dir / "draft.md")
        self.assertEqual((meta["type"], meta["id"], meta["assessment_id"], meta["withdrawn_at"]), ("draft", draft_dir.name, ASSESSMENT2, None))
        rev, body = read_record(draft_dir / "rev-001.md")
        self.assertEqual((rev["rev"], rev["draft_id"], rev["changed_by"], rev["reason_quote"]), (1, draft_dir.name, "agent:test", None))
        self.assertEqual(rev["references"], [{"kind": "repo", "url": LINK}])
        self.assertEqual((rev["approved_by"], rev["approved_at"]), (None, None))
        self.assertEqual(body, self.body_file.read_text(encoding="utf-8"))
        self.assertEqual(self.validate().returncode, 0, self.validate().stdout)

    def test_draft_needs_one_assessment_to_be_chosen(self):
        self.assertEqual(self.assess().returncode, 0)
        ambiguous = self.draft()
        self.assertEqual(ambiguous.returncode, 2)
        self.assertIn("--assessment", ambiguous.stderr)
        self.assertEqual(self.drafts(), [])
        self.assertEqual(self.draft("--assessment", "20260101T000000Z-aaaaaa").returncode, 2)
        self.assertEqual(self.drafts(), [])

    def test_draft_failing_validation_leaves_nothing_behind(self):
        module = load_module()
        error = {"path": "x", "rule": 1, "message": "テスト用のエラー"}
        with mock.patch.object(module, "validate_new", return_value=[error]):
            code = module.main(["draft", "--store", str(self.store), "--pull", PULL, "--finding", FINDING2, "--body-file", str(self.body_file)])
        self.assertEqual(code, 1)
        self.assertFalse((self.store / FINDING2_DIR / "drafts").exists())

    def test_approve_writes_both_fields_once_and_leaves_everything_else_alone(self):
        draft_dir = self.make_draft()
        self.body_file.write_text("approved_by: null と書いた本文です。\napproved_at: null\n", encoding="utf-8")
        self.assertEqual(self.run_script("revise", "--body-file", str(self.body_file), finding=FINDING2).returncode, 0)
        before = (draft_dir / "rev-002.md").read_text(encoding="utf-8")
        result = self.run_script("approve", "--approved-by", "someone")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = (draft_dir / "rev-002.md").read_text(encoding="utf-8")
        meta, body = read_record(draft_dir / "rev-002.md")
        self.assertEqual(meta["approved_by"], "someone")
        self.assertRegex(meta["approved_at"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
        self.assertEqual(body, "approved_by: null と書いた本文です。\napproved_at: null")
        changed = [(a, b) for a, b in zip(before.split("\n"), after.split("\n")) if a != b]
        self.assertEqual(len(changed), 2)
        self.assertTrue(all(a.startswith(("approved_by: null", "approved_at: null")) for a, _ in changed))
        self.assertIsNone(read_record(draft_dir / "rev-001.md")[0]["approved_by"])
        self.assertEqual(self.validate().returncode, 0, self.validate().stdout)

    def test_approve_cannot_be_written_twice(self):
        draft_dir = self.make_draft()
        self.assertEqual(self.run_script("approve", "--approved-by", "someone").returncode, 0)
        before = (draft_dir / "rev-001.md").read_bytes()
        again = self.run_script("approve", "--approved-by", "other")
        self.assertEqual(again.returncode, 2)
        self.assertIn("すでに承認", again.stderr)
        self.assertEqual((draft_dir / "rev-001.md").read_bytes(), before)

    def test_approve_defaults_to_the_latest_revision_and_accepts_an_explicit_one(self):
        draft_dir = self.make_draft()
        self.assertEqual(self.run_script("revise", "--body-file", str(self.body_file)).returncode, 0)
        explicit = self.run_script("approve", "--approved-by", "someone", "--rev", "1")
        self.assertEqual(explicit.returncode, 0, explicit.stderr)
        self.assertIn("最新は版 2", explicit.stdout)
        self.assertIsNone(read_record(draft_dir / "rev-002.md")[0]["approved_by"])
        latest = self.run_script("approve", "--approved-by", "someone")
        self.assertEqual(latest.returncode, 0, latest.stderr)
        self.assertEqual(read_record(draft_dir / "rev-002.md")[0]["approved_by"], "someone")

    def test_approve_bad_input_exits_2_and_changes_nothing(self):
        draft_dir = self.make_draft()
        before = (draft_dir / "rev-001.md").read_bytes()
        for name, args in {"承認者が空": ["--approved-by", " "], "版が無い": ["--approved-by", "x", "--rev", "9"], "版が 0": ["--approved-by", "x", "--rev", "0"]}.items():
            with self.subTest(name):
                self.assertEqual(self.run_script("approve", *args).returncode, 2)
                self.assertEqual((draft_dir / "rev-001.md").read_bytes(), before)
        self.assertEqual(self.run_script("approve", "--approved-by", "x", finding="20260101T000000Z-aaaaaa").returncode, 2)

    def test_approve_failing_validation_restores_the_file(self):
        draft_dir = self.make_draft()
        before = (draft_dir / "rev-001.md").read_bytes()
        module = load_module()
        error = {"path": "x", "rule": 1, "message": "テスト用のエラー"}
        with mock.patch.object(module, "validate_new", return_value=[error]):
            code = module.main(["approve", "--store", str(self.store), "--pull", PULL, "--finding", FINDING2, "--approved-by", "someone"])
        self.assertEqual(code, 1)
        self.assertEqual((draft_dir / "rev-001.md").read_bytes(), before)
        self.assertFalse(list(draft_dir.glob("*.tmp")))

    def test_whole_flow_from_assessment_to_approval_passes_validation(self):
        self.assertEqual(self.assess("--blocking").returncode, 0)
        new = [p.stem for p in self.assessments() if p.stem != ASSESSMENT2][0]
        self.assertEqual(self.draft("--assessment", new).returncode, 0)
        self.assertEqual(self.run_script("revise", "--body-file", str(self.body_file), "--reason-quote", "直してほしい").returncode, 0)
        self.assertEqual(self.run_script("approve", "--approved-by", "someone").returncode, 0)
        done = self.validate()
        self.assertEqual(done.returncode, 0, done.stdout)


if __name__ == "__main__":
    unittest.main()
