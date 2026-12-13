# Release Notes - v0.26.0

> Released: 2026-12-12

kg-rag 0.26.0 makes time queries on a diary work as you would expect, and
stops hiding two kinds of trouble: a knowledge graph that fails in the middle
of a search, and text that was lost when a pack was printed.

## What changed

**Dates.** `kgrag timeline --from 2026-10 --to 2026-10` now searches a diary
only inside October. Before, kgrag took the diary's best matches from all
years and then applied the dates, so a month with plenty of entries could
come back empty. The same holds for any query or pack with a
`QueryScope.time_range`. Other kinds of KG still apply the dates after the
search, so raise `-k` for those. A date that cannot be read, or a range that
runs backward, is now an error instead of an empty timeline.

**Failures.** When a KG raised an error during a federated query, kgrag
skipped it and said nothing. If it was the only KG, the CLI claimed that none
was registered. Each failure is now reported with the KG's name and its error:
on stderr, in a printed pack, in the web app, and as `failed` in JSON objects
and MCP results. The other KGs still answer.

**Printed packs.** `kgrag pack` and `kgrag corpus pack` dropped bracketed
words when printing to the terminal or a pipe, so `list[str]` became `list`,
and wrapped long lines. If you piped a pack into a model, it read altered code.
Packs written with `--out` were correct.

**Building a new KG.** The `new-kg-module` skill produced a package that
kgrag could not serve. It now uses the current base class, and the developer
guide describes that class.

## Upgrading

The `diary` extra needs diary-kg 0.105.0. No rebuild or registry change is
needed. If your code compares kgrag's JSON or MCP results key by key, expect
the new `failed` key.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
