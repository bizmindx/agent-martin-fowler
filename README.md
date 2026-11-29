# agent-martin-fowler

[![ci](https://github.com/bizmindx/agent-martin-fowler/actions/workflows/ci.yml/badge.svg)](https://github.com/bizmindx/agent-martin-fowler/actions/workflows/ci.yml)

An unofficial, agent-readable library of Martin Fowler's published work, built
as a foundation for first-principles thinking about software design.

> **Not affiliated with or endorsed by Martin Fowler or Thoughtworks.** This
> repository holds an index of links and our own summaries. The writing itself
> lives on [martinfowler.com](https://martinfowler.com) and
> [refactoring.com](https://refactoring.com), © Martin Fowler, and agents are
> told to read it there.

## Why

Coding agents quote Martin Fowler all the time, mostly from memory, and memory
drifts: ideas get misattributed, guest authors get erased, and "refactoring"
comes to mean any clean-up. This skill gives an agent three things instead:

- **First principles**: 21 ideas that run through Fowler's writing, in plain
  words, each with the question it makes you ask, the pages to read, and the
  person it came from when that isn't Fowler
  ([`first-principles.md`](skills/martin-fowler/reference/first-principles.md)).
- **The library, indexed**: every item in martinfowler.com's own
  [Index of All Content](https://martinfowler.com/tags/) (title, link, authors,
  date, tags) and every entry in the refactoring catalogue, so the agent can
  find the right page instead of guessing.
- **Rules for using it**: read the live page before relying on it, credit
  guest authors, never speak as Fowler, and decide for your own codebase.

## Install

The skill follows the [Agent Skills](https://agentskills.io) format, so it
works with Claude Code, Codex and other agents that read `SKILL.md`.

For every project on your machine:

```bash
git clone https://github.com/bizmindx/agent-martin-fowler ~/src/agent-martin-fowler
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s ~/src/agent-martin-fowler/skills/martin-fowler ~/.agents/skills/martin-fowler  # Codex and others
ln -s ~/src/agent-martin-fowler/skills/martin-fowler ~/.claude/skills/martin-fowler  # Claude Code
```

Update with `git -C ~/src/agent-martin-fowler pull`.

For one repository, copy `skills/martin-fowler/` to `.agents/skills/martin-fowler/`
and, for Claude Code, link it:
`ln -s ../../.agents/skills/martin-fowler .claude/skills/martin-fowler`.

Then ask as usual ("should we split this service?", "is this worth
refactoring before the change?"). The agent loads the skill when the task
matches, or you can name it: `/martin-fowler` in Claude Code, `$martin-fowler`
in Codex.

## Layout

```
skills/martin-fowler/
  SKILL.md                      when to use it, how, and the rules
  reference/first-principles.md hand-written: the ideas, the questions, the sources
  reference/index.md            generated: the site's Index of All Content
  reference/catalog.md          generated: the refactoring catalogue
  index.json                    generated: the same index, for tools
scripts/build_index.py          builds the generated files
tests/                          tests for the script and the skill
```

## How the index stays current

`scripts/build_index.py` reads the sites' own index pages:
martinfowler.com's [Index of All Content](https://martinfowler.com/tags/), each
page on it (for its date, tags and authors) and the
[refactoring catalogue](https://refactoring.com/catalog/). It identifies
itself, waits a second between requests and stores metadata only. Later runs
fetch only new pages and ones that failed last time; run `--refresh-all` now
and then to pick up articles revised since they were indexed.

```bash
python3 scripts/build_index.py              # incremental
python3 scripts/build_index.py --refresh-all  # read every page again
```

A [weekly workflow](.github/workflows/refresh.yml) rebuilds the index every
Monday, runs the tests, and opens or updates one PR when something changed, so
new articles show up as a reviewable diff. When one belongs in
`first-principles.md`, add it by hand. The tests run inside that workflow
because a PR opened with the workflow's own token doesn't trigger CI. In a
fork, allow GitHub Actions to create pull requests (Settings → Actions →
General) for it to work.

What it doesn't cover: pages the site leaves out of its own index, such as the
Software Architecture Guide and the *Patterns of Enterprise Application
Architecture* catalogue, and dates or tags for the slide-deck pages and the few
short posts that don't show them. Talks elsewhere and PDFs aren't read, so
their authors show as "not recorded".

## Testing

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

The script's tests run on fixtures, with no network. The skill's tests check
that every link in `first-principles.md` is in the index and that guest authors
are credited. Standard library only, Python 3.9 or newer.

## Licence

MIT for the code and the text written here (see [LICENSE](LICENSE)). The
content of martinfowler.com and refactoring.com is © Martin Fowler and is
linked to, not copied.
