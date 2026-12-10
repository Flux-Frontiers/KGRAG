# Release Notes - v0.23.0

> Released: 2026-12-09

### Changed

- **One adapter for every `KGModule` KG.** The shared adapter for the
  tree-sitter code KGs is now `ModuleKGAdapter`, and the pycode, connectome
  and genealogy adapters are thin subclasses of it, beside swift,
  typescript and vault. Unfiltered query and pack results are unchanged on
  a real code, doc, connectome, vault, genealogy, gutenberg and swift KG,
  compared before and after.
- **`min_score` keeps more hits for swift, typescript, vault, connectome
  and genealogy.** It now reaches `KGModule.query()` as a seed filter, as
  it always did for pycode. Before, these kinds took their top `k` first
  and then dropped hits below the threshold, so they returned fewer hits
  than `k` even when more cleared it. Every hit still clears the threshold.
- **Connectome and genealogy KGs use the shared embedder** when kgrag has
  one, as the other `KGModule` kinds already did. Results with the default
  model are identical.
- **The gutenberg adapter is the DocKG adapter** under its own kind and
  default store directory (`.gutenbergkg`).
- **The genealogy adapter carries genealogy-kg's extras:** `stats()` adds
  `person_count` and `family_count`, and `display()` draws the descent
  chart (semantic mode) or the family network (ontological mode) when
  genealogy-kg's `viz` extra is installed.
- Snapshot metrics of the `KGModule` kinds now include `edge_counts`.

### Fixed

- Genealogy snapshots recorded zero nodes, edges, people and families. They
  read a stats key the fleet stats shape no longer has.

### Removed

- `GutenbergKGAdapter.corpus_status()`, `snapshot_save()`,
  `snapshot_list()`, `snapshot_show()` and `snapshot_diff()`. Nothing
  called them; use `gutenkg status` and `gutenkg snapshot`.
- `AgentKGAdapter.ingest()`, `prune()`, `assemble_context()`,
  `should_prune()` and `close_session()`. Nothing called them; agent-kg's
  own `AgentKG` has the same methods. The adapter is now read-only, like
  every other adapter.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
