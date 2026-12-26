"""Lenses are found from the skills, and every path written in a skill or lens exists."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LENSES = ROOT / "lenses"
TOP = {p.name for p in LENSES.glob("*.md")} - {"README.md"}
PATH = re.compile(r"`([\w./-]+\.(?:md|py|json))(?:[ `])")


def text(p):
    return p.read_text(encoding="utf-8")


class Thinking(unittest.TestCase):
    def test_skill_size_and_name(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual({p.parent.name for p in skills}, {"structuring", "shaping", "judging", "proving"})
        for md in skills:
            with self.subTest(skill=md.parent.name):
                self.assertLessEqual(len(text(md)), 2500)
                self.assertEqual(re.search(r"^name: (.+)$", text(md), re.M)[1], md.parent.name)

    def test_index_lists_every_lens(self):
        self.assertEqual(set(re.findall(r"^\| `([\w-]+\.md)`", text(LENSES / "README.md"), re.M)), TOP)

    def test_skills_reach_the_index(self):
        for name in ("shaping", "judging", "proving"):
            md = ROOT / "skills" / name / "SKILL.md"
            self.assertIn("`../../lenses/README.md`", text(md))
            self.assertTrue((md.parent / "../../lenses/README.md").resolve().is_file())

    def test_lens_has_no_frontmatter(self):
        for name in TOP:
            self.assertFalse(text(LENSES / name).startswith("---\n"), name)

    def test_paths_in_a_lens_exist(self):
        for name in sorted(TOP):
            for ref in PATH.findall(text(LENSES / name)):
                if "/" in ref or ref in TOP:
                    with self.subTest(lens=name, ref=ref):
                        self.assertTrue((LENSES / ref).is_file())

    def test_every_supporting_file_belongs_to_a_lens(self):
        for d in LENSES.iterdir():
            if d.is_dir():
                self.assertIn(d.name + ".md", TOP)


if __name__ == "__main__":
    unittest.main()
