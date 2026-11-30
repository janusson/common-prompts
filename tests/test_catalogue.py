"""Dependency-free catalogue checks. Run: python3 -m unittest discover -s tests"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
PROMPTS = sorted((ROOT / "prompts").glob("*/*.md"))
MARKDOWN = sorted(ROOT.glob("*.md")) + PROMPTS

LINK = re.compile(r"\]\(([^)\s]+)\)")


def local_targets(path):
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        yield target.split("#")[0]


class CatalogueTest(unittest.TestCase):
    def test_readme_links_exactly_the_prompt_files(self):
        listed = {t for t in local_targets(README) if t.startswith("prompts/")}
        expected = {p.relative_to(ROOT).as_posix() for p in PROMPTS}
        self.assertEqual(listed, expected)

    def test_readme_prompt_count_matches_files(self):
        match = re.search(r"library of (\d+) reusable prompts", README.read_text(encoding="utf-8"))
        self.assertIsNotNone(match)
        self.assertEqual(int(match.group(1)), len(PROMPTS))

    def test_each_prompt_has_title_prompt_section_and_text_fence(self):
        for path in PROMPTS:
            with self.subTest(prompt=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertRegex(text, r"(?m)^# \S")
                self.assertRegex(text, r"(?m)^## Prompt")
                self.assertRegex(text, r"(?m)^```text$")

    def test_relative_markdown_links_resolve(self):
        for path in MARKDOWN:
            for target in local_targets(path):
                with self.subTest(source=path.name, target=target):
                    self.assertTrue((path.parent / target).exists())

    def test_no_machine_specific_absolute_paths(self):
        for path in MARKDOWN:
            text = path.read_text(encoding="utf-8")
            with self.subTest(source=path.name):
                self.assertNotIn("file://", text)
                self.assertNotRegex(text, r"(?<![\w.])/(Users|home)/")


if __name__ == "__main__":
    unittest.main()
