"""Dependency-free catalogue checks.

Run from the repository root:  python3 -m unittest discover -s tests
"""

import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
PROMPTS = sorted((ROOT / "prompts").glob("*/*.md"))
MARKDOWN = sorted(ROOT.glob("*.md")) + PROMPTS

LINK = re.compile(r"\]\(([^)\s]+)\)")
# Placeholder detectors. Slots are bracket tokens ([CODE]) or CAPS variables
# (YOUR_TOPIC); the bracket patterns are deliberately narrow so that [[wikilinks]],
# checklists, comma-separated lists such as [a, b], and link labels stay legal.
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z0-9 _/.,:-]*\](?!\()")
CAPS_VARIABLE = re.compile(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b")
LOWERCASE_SLOT = re.compile(r"(?<!\[)\[[a-z][a-z0-9 _-]{1,30}\](?!\]|\()")
FILL_IN = re.compile(r"\b(?:insert your|replace this with|fill in your|your (?:topic|name|prompt) (?:here|goes|below))\b")
MACHINE_PATH = re.compile(r"file://|(?<![\w.])/(?:Users|home)/")
MODES = {"Audit", "Review", "Plan", "Ideate", "Archive", "Handoff", "Knowledge", "Design", "Debug", "Implement", "Docs", "Write"}
INPUT_TOKENS = {"Paste", "Repo", "Chat"}
# Catalogue modes that change files (or produce text) versus those that only read.
MODE_PREFIX = {"Implement": "Implement", "Docs": "Implement", "Debug": "Implement", "Write": "Write"}
TABLE_PROMPT_ROW = re.compile(r"^\| \[[^\]]+\]\((prompts/[^)]+)\)")
CATEGORY_BULLET = re.compile(r"^- \[([^\]]+)\]\(#([^)]+)\) \((\d+) prompts?\)")


def read(path):
    return path.read_text(encoding="utf-8").split("\n")


def slug(heading):
    """GitHub-style heading anchor: lowercase, drop punctuation, spaces to hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def local_links(path):
    for target in LINK.findall("\n".join(read(path))):
        if not target.startswith(("http://", "https://", "mailto:")):
            yield target


def catalogue_rows():
    """Yield (path, mode, input) for every catalogue table row in the README."""
    cells = re.compile(r"^\| \[[^\]]+\]\((prompts/[^)]+)\) \| [^|]+ \| ([^|]+) \| ([^|]+) \|$")
    for line in read(README):
        match = cells.match(line)
        if match:
            yield match.group(1), match.group(2).strip(), match.group(3).strip()


def prompt_fences(path):
    """Yield the body of each ```text fence in a prompt file."""
    opener, body = None, None
    for line in read(path):
        fence = re.match(r"^(`{3,})text$", line)
        if opener is None:
            if fence:
                opener, body = fence.group(1), []
        elif line == opener:
            yield "\n".join(body)
            opener, body = None, None
        else:
            body.append(line)


def catalogue_sections():
    """Map each README '### Category' heading to the prompt links in its table."""
    sections, current = {}, None
    for line in read(README):
        if line.startswith("### "):
            current = line[4:].strip()
            sections[current] = []
        match = TABLE_PROMPT_ROW.match(line)
        if match and current is not None:
            sections[current].append(match.group(1))
    # Only headings holding catalogue rows; other ### sections are prose.
    return {heading: rows for heading, rows in sections.items() if rows}


class CatalogueTest(unittest.TestCase):
    def test_table_links_every_prompt_file_exactly_once(self):
        rows = [row for links in catalogue_sections().values() for row in links]
        duplicates = sorted(r for r, n in Counter(rows).items() if n > 1)
        self.assertEqual(duplicates, [])
        expected = {p.relative_to(ROOT).as_posix() for p in PROMPTS}
        self.assertEqual(set(rows), expected)
        self.assertEqual(len(rows), len(PROMPTS))

    def test_readme_links_only_existing_prompt_files(self):
        linked = {t for t in local_links(README) if t.startswith("prompts/")}
        expected = {p.relative_to(ROOT).as_posix() for p in PROMPTS}
        self.assertEqual(linked, expected)

    def test_readme_total_count_matches_files(self):
        match = re.search(r"library of (\d+) reusable prompts", "\n".join(read(README)))
        self.assertIsNotNone(match)
        self.assertEqual(int(match.group(1)), len(PROMPTS))

    def test_category_counts_match_tables_and_directories(self):
        sections = catalogue_sections()
        bullets = {}
        for line in read(README):
            match = CATEGORY_BULLET.match(line)
            if match:
                bullets[match.group(2)] = int(match.group(3))
        self.assertEqual(set(bullets), {slug(h) for h in sections})
        for heading, rows in sections.items():
            with self.subTest(category=heading):
                dirs = {Path(r).parent.name for r in rows}
                self.assertEqual(len(dirs), 1)
                files = list((ROOT / "prompts" / dirs.pop()).glob("*.md"))
                self.assertEqual(len(rows), len(files))
                self.assertEqual(bullets[slug(heading)], len(rows))

    def test_prompt_fences_are_balanced_and_text(self):
        for path in PROMPTS:
            with self.subTest(prompt=path.name):
                # Fences may use more than three backticks to wrap nested fences.
                # Inside a fence, only a bare fence of the same length closes it.
                opener, openers = None, 0
                for line in read(path):
                    fence = re.match(r"^(`{3,})(.*)$", line)
                    if opener is None:
                        if fence:
                            self.assertEqual(fence.group(2), "text", "prompt fences must be text")
                            opener, openers = fence.group(1), openers + 1
                    elif line == opener:
                        opener = None
                self.assertIsNone(opener, "unclosed code fence")
                self.assertGreater(openers, 0)

    def test_each_prompt_section_contains_a_text_fence(self):
        for path in PROMPTS:
            with self.subTest(prompt=path.name):
                lines = read(path)
                self.assertTrue(lines[0].startswith("# "), "file must start with a title")
                self.assertTrue(any(re.match(r"^## Prompt(\s|$)", l) for l in lines), "no ## Prompt section")
                for i, line in enumerate(lines):
                    if not re.match(r"^## Prompt(\s|$)", line):
                        continue
                    end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
                    self.assertTrue(any(re.match(r"^`{3,}text$", l) for l in lines[i + 1:end]))

    def test_prompts_contain_no_placeholders(self):
        # Prompts must paste-and-run: context goes in the conversation, never in
        # bracket slots or CAPS variables.
        for path in PROMPTS:
            text = "\n".join(read(path))
            with self.subTest(prompt=path.name):
                for pattern in (PLACEHOLDER, CAPS_VARIABLE, LOWERCASE_SLOT, FILL_IN):
                    self.assertEqual(pattern.findall(text), [], pattern.pattern)

    def test_catalogue_rows_declare_a_known_mode_and_input(self):
        rows = list(catalogue_rows())
        self.assertEqual(len(rows), len(PROMPTS))
        for path, mode, needed in rows:
            with self.subTest(prompt=path):
                self.assertIn(mode, MODES)
                for token in needed.split(" or "):
                    self.assertIn(token.strip(), INPUT_TOKENS)

    def test_prompt_files_state_their_catalogue_mode(self):
        modes = {path: mode for path, mode, _ in catalogue_rows()}
        for path in PROMPTS:
            intro = read(path)[2]
            prefix = MODE_PREFIX.get(modes[path.relative_to(ROOT).as_posix()], "Read-only")
            with self.subTest(prompt=path.name):
                self.assertTrue(intro.startswith(prefix), f"intro should open with {prefix!r}: {intro!r}")

    def test_each_prompt_ends_with_one_adaptation_note(self):
        # Variables are gone, so the catch-all line is where a reader learns what
        # to add to the conversation.
        for path in PROMPTS:
            with self.subTest(prompt=path.name):
                self.assertEqual(sum(l.startswith("Notes:") for l in read(path)), 1)

    def test_input_convention_is_stated_consistently(self):
        # One phrasing, and a prompt that asks for pasted material must point at
        # the spot below itself rather than inventing a second convention.
        for path in PROMPTS:
            intro = read(path)[2]
            with self.subTest(prompt=path.name):
                self.assertNotIn("below the prompt", "\n".join(read(path)))
                if re.search(r"\b(Paste|Describe)\b", intro):
                    self.assertTrue(
                        any("below this prompt" in body for body in prompt_fences(path)),
                        "a prompt that asks for input must point below itself",
                    )

    def test_relative_markdown_links_resolve(self):
        for path in MARKDOWN:
            for target in local_links(path):
                if target.startswith("#"):
                    continue
                with self.subTest(source=path.name, target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_internal_anchors_resolve(self):
        def anchors(path):
            return {slug(l[1:].strip().lstrip("#").strip()) for l in read(path) if re.match(r"^#+ ", l)}

        for path in MARKDOWN:
            for target in local_links(path):
                file_part, _, anchor = target.partition("#")
                if not anchor or (file_part and not file_part.endswith(".md")):
                    continue
                dest = path if file_part == "" else path.parent / file_part
                with self.subTest(source=path.name, target=target):
                    self.assertTrue(dest.exists())
                    self.assertIn(anchor, anchors(dest))

    def test_no_machine_specific_absolute_paths(self):
        for path in MARKDOWN:
            text = "\n".join(read(path))
            with self.subTest(source=path.name):
                self.assertNotRegex(text, MACHINE_PATH)


if __name__ == "__main__":
    unittest.main()
