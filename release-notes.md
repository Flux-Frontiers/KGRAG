# Release Notes - v0.22.0

> Released: 2026-12-09

### Added

- **A KG that cannot answer now says so.** A stub kind, or a built KG whose
  backing package is missing, returns no results and no error.
  `kgrag register`, `register --auto-register`, `import` and `init` now warn
  when they register one. `kgrag list` marks it with `!` and gives the
  reason. `kgrag health` reports it as a critical `unservable` issue. A
  backed kind that is not built yet draws no warning.
- **Extras for the last four backed kinds:** `genealogy`, `agent`, `swift`
  and `typescript`, each also in `all`. Before, those KGs answered only if
  their package happened to be installed beside kg-rag. `meta` has no extra:
  metabo-kg is not on PyPI.

### Changed

- **The shared embedder is kg_utils'.** kgrag's own
  `SentenceTransformerEmbedder` copy is gone; `kg_rag.embed` and the model
  coordinator use `kg_utils.embedder.SentenceTransformerEmbedder`, so query
  vectors come from the same class the KGs were built with. Measured on
  bge-small-en-v1.5, the vectors are identical to within 3e-8. The private
  `kg_rag._embedders.SentenceTransformerEmbedder` name is gone with it:
  gutenberg-kg 1.44.0's `export-swift` and worker imported it, so pair this
  release with gutenberg-kg 1.44.1 or later.
- **The model stack comes from `kgmodule-utils[semantic]`.** The direct
  `transformers` and `safetensors` requirements are gone (the SDK declares
  `transformers>=5.5.0,<6`, the same constraint). `sentence-transformers`
  stays declared as `>=5.4.1,<6`: the floor now matches the SDK's, and the
  `<6` cap is one the SDK does not set. `torch` stays so Linux installs keep
  the CPU wheel index.
- **`pandas` moved to the `viz` extra**, the only place it is used (the
  Streamlit app's registry table).
- **Fleet floors raised to the current releases:** kgmodule-utils 0.33.0,
  pycode-kg 0.30.0, diary-kg 0.101.1, memory-kg 0.13.1, ftree-kg 0.19.0,
  agent-kg 0.16.0, genealogy-kg 0.7.0 and tscode-kg 0.8.2.

### Removed

- **`KGKind.IA` and its stub adapter.** `ia_kg` is archived, and Internet
  Archive books are `gutenberg` KGs served by the GutenbergKG adapter. A
  registry row of kind `ia` is skipped with a warning, as for any kind this
  version does not know.

### Fixed

- **`semantic_floor` works on genealogy KGs.** The genealogy adapter scored
  hits on the pipeline's reranked score, which is normalized so the top hit
  of every query reads 1.0, so the floor never discarded anything. It now
  uses the raw semantic score, as the code and connectome adapters do.
- **A time-scoped pack keeps dated doc and gutenberg snippets.** Their
  `pack()` left out node metadata, so a `time_range` scope dropped every
  snippet while the same scoped query kept its hits.
- **The diary adapter opens the store the registry names.** It now passes
  the entry's `sqlite_path` and `vectors_path` to `DiaryKG`, as every other
  backed adapter does. Before, a diary KG registered with its store outside
  `<repo>/.diarykg/` could not be queried. An entry without paths keeps the
  default layout.
- **INSTALLATION.md installs `kg-rag`.** Its pip, uv and Poetry examples
  named the package `kgrag`, which is not what PyPI publishes.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
