"""Each SKILL.md stays within 2,000 characters and its frontmatter name matches its directory."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Skills(unittest.TestCase):
    def test_size_and_name(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(skills)
        for md in skills:
            text = md.read_text(encoding="utf-8")
            with self.subTest(skill=md.parent.name):
                self.assertLessEqual(len(text), 2000)
                m = re.search(r"^name: (.+)$", text, re.M)
                self.assertEqual(m.group(1).strip(), md.parent.name)


if __name__ == "__main__":
    unittest.main()
