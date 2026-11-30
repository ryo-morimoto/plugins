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


if __name__ == "__main__":
    unittest.main()
