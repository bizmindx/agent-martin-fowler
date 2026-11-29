---
name: martin-fowler
description: Use when designing, refactoring, reviewing or debating software structure, architecture, testing, integration or delivery, and you want to reason from first principles with Martin Fowler's published work instead of memory. An index of martinfowler.com's Index of All Content and the refactoring.com catalogue, the ideas that run through his writing as first principles with their originators credited, and how to read and cite them. Unofficial.
---

# Martin Fowler, as first principles

An unofficial library of Martin Fowler's published work, for agents. It is not
Martin Fowler and does not speak for him. It helps you find what he, and the
guest authors on his site, actually wrote, and reason from it.

## When to use it

- A design or refactoring decision: how to structure code, whether to refactor
  now, what a smell is telling you, which refactoring applies.
- Architecture: one service or several, where the boundaries go, how to evolve
  a legacy system, how much design to do up front.
- Testing, integration and delivery: the balance of tests, continuous
  integration, branching, feature toggles, release.
- A review where you want to name the principle behind a comment.

## How to use it

1. **Start from the problem, not a quote.** Say what you are deciding and what
   would make it expensive to change later.
2. **Find the principle** in `reference/first-principles.md`: the idea in our
   words, the question it makes you ask, and where to read more.
3. **Find the pages.** `reference/index.md` lists every item in the site's
   own Index of All Content, one per line: title, link, the authors when they
   are not Martin Fowler alone ("authors not recorded" when the index doesn't
   know), date and tags. `reference/catalog.md` lists the refactorings in the
   catalogue with their older names. Search them:

   ```bash
   grep -i "technical debt" reference/index.md
   grep -i "extract" reference/catalog.md
   ```

   `index.json` holds the same data for tools.
4. **Read the live page before you rely on it.** The library holds titles and
   links, not the writing. Fetch the page and read the part that applies.
5. **Cite it** with title, author and link. Many articles on the site are by
   guest authors, and many ideas Fowler writes about came from someone else
   (the page usually says who): credit them, not Fowler.
6. **Decide in your own words, for this codebase.** A principle is a reason,
   not a verdict.

## Rules

- Never present something as Fowler's view unless you read it on the page in
  this session. Otherwise say "from memory, unverified", or go and read it.
- Never write as Martin Fowler ("I think…") or suggest he endorses a decision.
- Link to pages; don't copy them into the repo you work in. A short quote with
  a citation is fine.
- The repo's own conventions and your team's rules come first. These ideas
  inform a decision; they don't override the people who own the code.
- If a page and this library disagree, the page wins. The library is our
  summary.

## Files

| file | read it for |
| --- | --- |
| `reference/first-principles.md` | his core ideas as first principles, with the question each one asks and its sources |
| `reference/index.md` | every item in martinfowler.com's Index of All Content: title, link, authors, date, tags |
| `reference/catalog.md` | the refactoring catalogue: names, older names, tags, links |
| `index.json` | the same index, for tools |

The index is rebuilt weekly from the sites' own index pages; the date it was
built is at the top of `reference/index.md`.
