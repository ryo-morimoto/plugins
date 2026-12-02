"""Checks of check_doc.py that need no browser or npm (closure, metadata, J gates)."""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts/check_doc.py"
spec = importlib.util.spec_from_file_location("check_doc", SCRIPT)
check_doc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_doc)


class Closure(unittest.TestCase):
    def test_open_items_fail(self):
        md = "状態：下書き／確定日：-\n\n本文は TBD"
        self.assertEqual(len(check_doc.check_closure(md, None)), 3)

    def test_declared_open_item_passes(self):
        md = "状態：下書き"
        ledger = {"open_items": [{"text": "状態：下書き", "close_when": "4 人が合意した日に確定へ"}]}
        self.assertEqual(check_doc.check_closure(md, ledger), [])

    def test_code_and_link_titles_ignored(self):
        md = "```\nTODO\n```\n[TODO の一覧](https://example.com)"
        self.assertEqual(check_doc.check_closure(md, None), [])


class Metadata(unittest.TestCase):
    def test_first_line_passes(self):
        self.assertEqual(check_doc.check_metadata("状態：確定／見直し：2026-12-15\n\n本文"), [])

    def test_scattered_fails(self):
        problems = check_doc.check_metadata("# 題\n\n見直し：2026-12-15")
        self.assertEqual(len(problems), 1)


class MetadataGaps(unittest.TestCase):
    """Misses seen in the 2026-12-02 hook eval."""

    def test_review_date_with_suffix(self):
        self.assertEqual(len(check_doc.check_metadata("# 題\n\n見直し日: 2027-03-01")), 1)

    def test_list_item(self):
        self.assertEqual(len(check_doc.check_metadata("# 題\n\n- 見直し日: 2027-03-01")), 1)

    def test_front_matter_keys(self):
        md = "---\ntitle: 題\nstatus: draft\nreview_date: 2027-03-01\n---\n# 題"
        self.assertEqual(len(check_doc.check_metadata(md)), 2)

    def test_body_table_label_without_colon_passes(self):
        self.assertEqual(check_doc.check_metadata("状態：確定\n\n| 対象 | 本番 |\n|---|---|"), [])


class MetadataInCode(unittest.TestCase):
    def test_fenced_example_ignored(self):
        md = "状態：確定\n\n```yaml\n状態: 確定\n```"
        self.assertEqual(check_doc.check_metadata(md), [])


class TextlintCount(unittest.TestCase):
    def wrap(self, body):
        return "=== textlint ===\n" + body + "\n=== yomiyasu_lint ===\n見直し候補: 0件"

    def test_findings(self):
        self.assertEqual(check_doc.textlint_count(self.wrap("a.md: line 1 ...\n\n✖ 2 problems\ntextlint_exit=1")), 2)

    def test_clean_run(self):
        self.assertEqual(check_doc.textlint_count(self.wrap("textlint_exit=0")), 0)

    def test_failed_start(self):
        self.assertIsNone(check_doc.textlint_count(self.wrap("Error: Cannot find module\ntextlint_exit=2")))


class Gates(unittest.TestCase):
    def ledger(self, source):
        return {
            "questions": [{"id": "q1", "q": "誰がリードか", "answer": "A", "needs": ["f1"]}],
            "facts": [{"id": "f1", "quote": "A がリード", "supported": True}],
            "mechanisms": [{"id": "m1", "quote": "記録する", "kind": "record", "source": source}],
        }

    def rep(self):
        return {"_located": [{"top": 10, "unit": "u1", "tag": "p", "occurrences": 1}],
                "page_height_px": 800, "visible_chars": 100}

    def test_sourced_mechanism_passes(self):
        j = check_doc.score_j(self.ledger("開発フロー"), self.rep())
        self.assertEqual(j["verdict"], "pass")

    def test_unsourced_mechanism_fails_n_gate(self):
        j = check_doc.score_j(self.ledger(None), self.rep())
        self.assertFalse(j["gates"]["N=0"])
        self.assertEqual(j["verdict"], "fail")


if __name__ == "__main__":
    unittest.main()
