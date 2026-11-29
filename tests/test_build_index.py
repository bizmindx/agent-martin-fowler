#!/usr/bin/env python3
"""Tests for scripts/build_index.py. No network: a fake fetcher serves fixtures.

    python3 -m unittest discover -s tests
"""

from __future__ import annotations

import http.client
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_index", REPO / "scripts" / "build_index.py")
bi = importlib.util.module_from_spec(spec)
sys.modules["build_index"] = bi
spec.loader.exec_module(bi)

MASTER = """<html><body><nav><a href = '/tags'>tags</a></nav><main>
<h1>Index of All Content</h1>
<div class = 'title-list'>
<p><a href = '/bliki/TechnicalDebt.html'>Technical Debt</a></p>
<p><a href = '/articles/practical-test-pyramid.html'>The Practical Test Pyramid</a></p>
<p><a href = '/ieeeSoftware/whoNeedsArchitect.pdf'>Who Needs an Architect?</a></p>
<p><a href = 'https://www.youtube.com/watch?v=x'>A Talk</a></p>
<p><a href = '/bliki/TechnicalDebt.html'>Technical Debt</a></p>
</div>
<div class = 'footer'><a href = '/aboutMe.html'>About</a></div>
</main></body></html>"""

BLIKI_PAGE = """<html><nav><a href = '/tags/agile.html'>agile</a></nav><main><article>
<h1>Technical Debt</h1>
<p class = 'date'>21 May 2019</p>
<div class = 'frontMatter'><div class = 'author'>
<p class = 'name'><a href = '/' rel = 'author'>Martin Fowler</a></p></div>
<div class = 'tags'>
<p class = 'tag-link'><a href = /tags/technical%20debt.html>technical debt</a></p>
<p class = 'tag-link'><a href = /tags/programming%20style.html>programming style</a></p>
</div></div>
<p>Body.</p>
<div class = 'card'><p class = 'credits'>by Someone Else</p><p class = 'date'>29 May 2019</p>
<p class = 'tags'><span class = 'tag-link'><a href = /tags/productivity.html>productivity</a></span></p>
<address><a rel = 'author' href = '/x'>Not An Author</a></address></div>
</article></main></html>"""

ARTICLE_PAGE = """<html><main><article><h1>The Practical Test Pyramid</h1>
<section class = 'frontMatter'><p class = 'abstract'><i>Abstract.</i></p>
<p class = 'date'>26 February 2018</p><hr style = 'clear: both'></hr>
<div class = 'front-grid'><div class = 'author-list'><div class = 'author'>
<div class = 'photo'><img src = 'ham.jpg'></img></div>
<address class = 'name'><a href = 'http://www.hamvocke.com' rel = 'author'>Ham Vocke</a></address>
</div></div>
<div class = 'tags'><p class = 'tag-link'><a href = /tags/testing.html>testing</a></p></div>
</div></section>
<p>Body.</p></article></main></html>"""

# A co-author without a homepage has a plain name, not a rel='author' link.
CO_AUTHORED_PAGE = """<html><main><h1>The Elephant in the Architecture</h1>
<section class = 'frontMatter'><p class = 'date'>02 March 2020</p>
<div class = 'front-grid'><div class = 'author-list'>
<div class = 'author'><div class = 'photo'><img alt = 'Photo of Ian Cartwright'></img></div>
<address class = 'name'>Ian Cartwright</address>
<div class = 'bio'><p>Ian Cartwright is a Director.</p></div></div>
<div class = 'author'><address class = 'name'><a href = '/' rel = 'author'>Martin Fowler</a></address></div>
</div>
<div class = 'tags'><p class = 'tag-link'><a href = /tags/enterprise%20architecture.html>enterprise architecture</a></p></div>
</div></section><p>Body.</p></main></html>"""

CATALOG ="""<html><main><div class = 'entry-list'><div class = 'hidden'>
<div class = 'entry' data-books = 'refactoring2,refactoring' data-tags = 'basic,rename' id = 'changeFunctionDeclaration'><a href = '/catalog/changeFunctionDeclaration.html'>
<div class = 'entry-top'><h2 class = 'name'>Change Function Declaration</h2>
<p>Add Parameter • Change Signature • Rename Method</p></div></a></div>
<div class = 'entry' data-books = 'refactoring2' data-tags = 'encapsulation' id = 'substituteAlgorithm'><a href = '/catalog/substituteAlgorithm.html'>
<div class = 'entry-top'><h2 class = 'name'>Substitute Algorithm</h2><p></p></div></a></div>
</div>
<div class = 'entry' data-books = 'refactoring2' data-tags = 'encapsulation' id = 'substituteAlgorithm'><a href = '/catalog/substituteAlgorithm.html'>
<div class = 'entry-top'><h2 class = 'name'>Substitute Algorithm</h2><p></p></div></a></div>
</div></main></html>"""


class FakeFetcher:
    def __init__(self, pages: dict[str, str]) -> None:
        self.pages = pages
        self.calls: list[str] = []

    def get(self, url: str) -> str:
        self.calls.append(url)
        if url not in self.pages:
            raise bi.BuildError(f"fetching {url} failed: 404")
        return self.pages[url]


PAGES = {
    bi.MASTER_INDEX: MASTER,
    "https://martinfowler.com/bliki/TechnicalDebt.html": BLIKI_PAGE,
    "https://martinfowler.com/articles/practical-test-pyramid.html": ARTICLE_PAGE,
    bi.CATALOG: CATALOG,
}


class ParserTest(unittest.TestCase):
    def test_master_index_lists_each_item_once_with_its_kind(self) -> None:
        items = bi.parse_master(MASTER)
        self.assertEqual(
            [(i.title, i.kind) for i in items],
            [("Technical Debt", "bliki"), ("The Practical Test Pyramid", "articles"),
             ("Who Needs an Architect?", "ieeeSoftware"), ("A Talk", "external")],
        )
        self.assertEqual(items[0].url, "https://martinfowler.com/bliki/TechnicalDebt.html")

    def test_master_index_without_items_is_an_error(self) -> None:
        with self.assertRaises(bi.BuildError):
            bi.parse_master("<main><p>nothing here</p></main>")

    def test_page_gives_its_own_date_tags_and_authors_not_the_cards(self) -> None:
        self.assertEqual(
            bi.parse_page(BLIKI_PAGE),
            ("2019-05-21", ["technical debt", "programming style"], ["Martin Fowler"]),
        )

    def test_guest_article_names_its_author(self) -> None:
        self.assertEqual(bi.parse_page(ARTICLE_PAGE), ("2018-02-26", ["testing"], ["Ham Vocke"]))

    def test_co_author_without_a_homepage_is_named(self) -> None:
        self.assertEqual(
            bi.parse_page(CO_AUTHORED_PAGE),
            ("2020-03-02", ["enterprise architecture"], ["Ian Cartwright", "Martin Fowler"]),
        )

    def test_catalog_entries_have_name_aliases_tags_and_books_once_each(self) -> None:
        entries = bi.parse_catalog(CATALOG)
        self.assertEqual([e.name for e in entries], ["Change Function Declaration", "Substitute Algorithm"])
        self.assertEqual(entries[0].aliases, ["Add Parameter", "Change Signature", "Rename Method"])
        self.assertEqual(entries[0].tags, ["basic", "rename"])
        self.assertEqual(entries[0].books, ["refactoring2", "refactoring"])
        self.assertEqual(entries[0].url, "https://refactoring.com/catalog/changeFunctionDeclaration.html")
        self.assertEqual(entries[1].aliases, [])

    def test_dates(self) -> None:
        cases = {"21 May 2019": "2019-05-21", " 3  January 2005 ": "2005-01-03", "May 2019": "2019-05",
                 "updated recently": None, None: None}
        for text, want in cases.items():
            with self.subTest(text=text):
                self.assertEqual(bi.iso_date(text), want)

    def test_only_internal_html_pages_are_fetched(self) -> None:
        cases = {
            "https://martinfowler.com/bliki/TechnicalDebt.html": True,
            "https://martinfowler.com/articles/workflowsOfRefactoring/": True,
            "https://martinfowler.com/articles/microservice-testing": True,
            "https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf": False,
            "https://martinfowler.com/videos.html#y2014": False,
            "https://www.youtube.com/watch?v=x": False,
        }
        for url, want in cases.items():
            with self.subTest(url=url):
                self.assertEqual(bi.needs_fetch(bi.Item(url=url, title="t", kind=bi.kind_of(url))), want)


class BuildTest(unittest.TestCase):
    def setUp(self) -> None:
        self.out = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        shutil.rmtree(self.out)

    def build(self, fetcher: FakeFetcher, refresh_all: bool = False, limit: int | None = None) -> tuple[int, int]:
        return bi.build(self.out, fetcher, refresh_all, limit)

    def items(self) -> dict[str, dict]:
        return {i["title"]: i for i in json.loads((self.out / "index.json").read_text())["items"]}

    def files(self) -> dict[str, bytes]:
        return {p.name: p.read_bytes() for p in self.out.rglob("*") if p.is_file()}

    def test_build_writes_the_index_and_both_pages(self) -> None:
        total, requested = self.build(FakeFetcher(PAGES))
        self.assertEqual((total, requested), (4, 2))
        items = self.items()
        self.assertEqual(items["The Practical Test Pyramid"]["authors"], ["Ham Vocke"])
        self.assertEqual(items["Who Needs an Architect?"]["date"], None)
        self.assertEqual(len(json.loads((self.out / "index.json").read_text())["refactorings"]), 2)

        index = (self.out / "reference" / "index.md").read_text()
        self.assertIn(
            "- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)"
            " — by Ham Vocke — 2018-02-26 — testing", index)
        self.assertIn(
            "- [Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html)"
            " — 2019-05-21 — technical debt, programming style", index)
        # A PDF is never read, so its authors are unknown, not "Fowler alone".
        self.assertIn(
            "- [Who Needs an Architect?](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf)"
            " — authors not recorded", index)
        self.assertIn("## Elsewhere (talks, interviews, videos) (1)", index)
        catalog = (self.out / "reference" / "catalog.md").read_text()
        self.assertIn("| [Change Function Declaration](https://refactoring.com/catalog/changeFunctionDeclaration.html)"
                      " | Add Parameter, Change Signature, Rename Method | basic, rename |", catalog)

    def test_a_later_run_with_nothing_new_fetches_and_changes_nothing(self) -> None:
        with mock.patch.object(bi, "today", return_value="2026-11-29"):
            self.build(FakeFetcher(PAGES))
        first = self.files()
        fetcher = FakeFetcher(PAGES)
        with mock.patch.object(bi, "today", return_value="2026-12-06"):
            _, requested = self.build(fetcher)
        self.assertEqual(requested, 0)
        self.assertEqual(fetcher.calls, [bi.MASTER_INDEX, bi.CATALOG])
        self.assertEqual(first, self.files())

    def test_refresh_all_fetches_every_page_again(self) -> None:
        self.build(FakeFetcher(PAGES))
        _, requested = self.build(FakeFetcher(PAGES), refresh_all=True)
        self.assertEqual(requested, 2)

    def test_refresh_all_keeps_what_it_could_not_read_again(self) -> None:
        self.build(FakeFetcher(PAGES))
        pages = dict(PAGES)
        del pages["https://martinfowler.com/articles/practical-test-pyramid.html"]
        self.build(FakeFetcher(pages), refresh_all=True)
        pyramid = self.items()["The Practical Test Pyramid"]
        self.assertEqual((pyramid["authors"], pyramid["unreachable"]), (["Ham Vocke"], True))

        # The next run tries it again and clears the mark once it is back.
        _, requested = self.build(FakeFetcher(PAGES))
        self.assertEqual(requested, 1)
        self.assertFalse(self.items()["The Practical Test Pyramid"]["unreachable"])

    def test_refresh_all_with_a_limit_keeps_the_pages_it_skipped(self) -> None:
        self.build(FakeFetcher(PAGES))
        self.build(FakeFetcher(PAGES), refresh_all=True, limit=1)
        items = self.items()
        self.assertEqual(items["The Practical Test Pyramid"]["authors"], ["Ham Vocke"])
        self.assertEqual(items["Technical Debt"]["date"], "2019-05-21")

    def test_a_dead_link_is_marked_and_the_build_goes_on(self) -> None:
        pages = dict(PAGES)
        del pages["https://martinfowler.com/articles/practical-test-pyramid.html"]
        total, requested = self.build(FakeFetcher(pages))
        self.assertEqual((total, requested), (4, 2))
        dead = [title for title, i in self.items().items() if i["unreachable"]]
        self.assertEqual(dead, ["The Practical Test Pyramid"])
        self.assertIn("— unreachable when last indexed", (self.out / "reference" / "index.md").read_text())

        # The next run tries the dead page again and fills it in once it is back.
        _, requested = self.build(FakeFetcher(PAGES))
        self.assertEqual(requested, 1)
        self.assertFalse(any(i["unreachable"] for i in self.items().values()))

    def test_a_page_held_back_by_the_limit_is_fetched_next_run(self) -> None:
        _, requested = self.build(FakeFetcher(PAGES), limit=1)
        self.assertEqual(requested, 1)
        _, requested = self.build(FakeFetcher(PAGES))
        self.assertEqual(requested, 1)
        self.assertTrue(all(i["date"] for i in self.items().values() if i["kind"] in ("bliki", "articles")))

    def test_many_new_failures_stop_the_build_and_write_nothing(self) -> None:
        with self.assertRaises(bi.BuildError):
            self.build(FakeFetcher({**PAGES, bi.MASTER_INDEX: master_with_dead_links(bi.MAX_NEW_FAILURES + 1)}))
        self.assertFalse((self.out / "index.json").exists())

    def test_links_already_dead_do_not_count_towards_the_stop(self) -> None:
        self.build(FakeFetcher({**PAGES, bi.MASTER_INDEX: master_with_dead_links(bi.MAX_NEW_FAILURES)}))
        # The same dead links and one more: only the new one counts.
        self.build(FakeFetcher({**PAGES, bi.MASTER_INDEX: master_with_dead_links(bi.MAX_NEW_FAILURES + 1)}))
        self.assertEqual(sum(i["unreachable"] for i in self.items().values()), bi.MAX_NEW_FAILURES + 1)

    def test_a_missing_catalogue_fails_before_any_page_is_fetched(self) -> None:
        pages = dict(PAGES)
        del pages[bi.CATALOG]
        fetcher = FakeFetcher(pages)
        with self.assertRaises(bi.BuildError):
            self.build(fetcher)
        self.assertEqual(fetcher.calls, [bi.MASTER_INDEX, bi.CATALOG])

    def test_markdown_from_the_site_is_escaped(self) -> None:
        item = bi.Item(url="https://martinfowler.com/bliki/X.html", title="A [b] | c \\", kind="bliki",
                       tags=["x\n# heading"])
        index = bi.index_md([item], "2026-11-29")
        self.assertIn("- [A \\[b\\] \\| c \\\\](https://martinfowler.com/bliki/X.html)", index)
        self.assertNotIn("\n# heading", index)


def master_with_dead_links(count: int) -> str:
    links = "".join(f"<p><a href = '/bliki/Gone{n}.html'>Gone {n}</a></p>" for n in range(count))
    return MASTER.replace("<div class = 'title-list'>", "<div class = 'title-list'>" + links)


class FetcherTest(unittest.TestCase):
    def test_connection_errors_are_retried_then_reported(self) -> None:
        for error in (ConnectionResetError("reset"), http.client.IncompleteRead(b"")):
            with self.subTest(error=type(error).__name__), \
                    mock.patch.object(bi.urllib.request, "urlopen", side_effect=error) as urlopen, \
                    mock.patch.object(bi.time, "sleep"):
                with self.assertRaises(bi.BuildError):
                    bi.Fetcher(0).get("https://martinfowler.com/bliki/X.html")
                self.assertEqual(urlopen.call_count, 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
