#!/usr/bin/env python3
"""Checks that the hand-written skill agrees with the generated index.

    python3 -m unittest discover -s tests
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "martin-fowler"
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)(?: \(([^)]*)\))?")


def load_index() -> dict:
    return json.loads((SKILL / "index.json").read_text(encoding="utf-8"))


class SkillTest(unittest.TestCase):
    def test_frontmatter_names_the_skill_and_says_when_to_use_it(self) -> None:
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        self.assertIsNotNone(match, "SKILL.md must open with name and description frontmatter")
        self.assertEqual(match.group(1), "martin-fowler")
        self.assertTrue(match.group(2).startswith("Use when"), "front-load when to use it")
        self.assertLessEqual(len(match.group(2)), 1024)

    def test_every_principle_links_to_an_indexed_page(self) -> None:
        index = load_index()
        known = {i["url"] for i in index["items"]} | {r["url"] for r in index["refactorings"]}
        text = (SKILL / "reference" / "first-principles.md").read_text(encoding="utf-8")
        links = LINK.findall(text)
        self.assertGreater(len(links), 20)
        missing = [url for _, url, _ in links if url not in known]
        self.assertEqual(missing, [], "links in first-principles.md that are not in the index")

    def test_principles_credit_the_authors_the_index_records(self) -> None:
        items = {i["url"]: i for i in load_index()["items"]}
        text = (SKILL / "reference" / "first-principles.md").read_text(encoding="utf-8")
        for title, url, credit in LINK.findall(text):
            authors = items.get(url, {}).get("authors") or []
            guests = [a for a in authors if a != "Martin Fowler"]
            with self.subTest(title=title):
                for guest in guests:
                    self.assertIn(guest, credit, f"{title} is by {', '.join(authors)}: credit them")
                if credit:
                    for name in re.split(r",| and ", credit.removeprefix("by ").removeprefix("with ")):
                        self.assertIn(name.strip(), authors, f"{title}: {name.strip()} is not a recorded author")


if __name__ == "__main__":
    unittest.main(verbosity=2)
