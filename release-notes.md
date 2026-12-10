# Release Notes - v0.24.0

> Released: 2026-12-10

### Changed

- **Filetree, diary, memory, agent and doc KGs use the shared adapter.**
  FileTreeKG, DiaryKG, MemoryKG, AgentKG and DocKG now keep the same
  contract as the `KGModule` KGs (`kg_utils.contract`), so their adapters
  are thin subclasses of `ModuleKGAdapter` and gutenberg follows doc.
  Compared with 0.23.0 on 21 registered stores, doc, gutenberg, filetree,
  diary and agent hits and pack text are unchanged, with and without a
  scope, `min_score`, `semantic_floor` or the shared embedder. What changes
  is listed below.
- **Filetree, diary and agent KGs use the shared embedder.** kgrag hands
  every KG the one embedder it holds, but these three never read it and
  each loaded a model of its own (filetree on every query). The adapter
  now passes the embedder to the KG's constructor, as the contract names
  it, and all three embed with it. Results are unchanged. PyCodeKG,
  SwiftKG, TypeScriptKG and GenealogyKG get it as before, until their
  constructors take it.
- **Memory hits are scored by cosine similarity,** like every other kind's.
  They were scored by rank (1.0 for the first hit, whatever its relevance),
  which put memory hits ahead of better hits from other KGs in a federated
  query and made `min_score` and `semantic_floor` meaningless for them. A
  memory pack no longer serves nodes that have no text.
- **Agent hits and snippets, and diary snippets, carry their dates,** so a
  `time_range` scope keeps the ones inside the range. Before, a time-scoped
  query dropped every agent hit.
- **The analysis report is each KG's own.** Doc and gutenberg reports open
  with `# DocKG Analysis Report` and name the corpus path, not the registry
  name.
- Snapshot metrics of the filetree, diary, memory, doc and gutenberg kinds
  now include `meaningful_nodes`, `node_counts` and `edge_counts`.
- **Minimum versions.** The floors are now kgmodule-utils 0.35.0, doc-kg
  0.31.0, memory-kg 0.14.0, diary-kg 0.103.0, ftree-kg 0.21.0, agent-kg
  0.17.0 and connectome-kg 0.11.0. The first six are needed: an older
  filetree, diary, memory, agent or doc KG rejects one or more of the
  arguments the shared adapter passes (`min_score`, `context`,
  `embedder=`), and permissive mode would then skip that KG without a
  message. connectome-kg 0.10.1 still answers; its floor follows the
  release that names the constructor's paths. The lock also moves
  genealogy-kg from 0.7.0 to 0.8.0.

### Fixed

- Filetree and memory snapshots recorded zero nodes and edges, and the
  memory analysis report said `n/a` for both.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
