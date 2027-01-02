# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- The lock moves to mflux 0.26.0, transformers 5.27.1 and huggingface-hub 2.9.0.
  This closes CVE-2026-145808 (high), which affects only `transformers serve`.
- The lock carries doc-kg 0.36.0, ftree-kg 0.23.0, kgmodule-utils 0.42.0,
  memory-kg 0.17.0 and metabo-kg 0.20.0. Document and memory searches now list
  every direct match before any neighbor.

## [0.30.1] - 2026-12-30

### Changed

- The lock carries the current fleet releases: agent-kg 0.20.0, connectome-kg
  0.14.0, diary-kg 0.109.0, doc-kg 0.35.1, imagewright 0.3.0, kgmodule-utils
  0.41.0, memory-kg 0.16.0, metabo-kg 0.19.0, pycode-kg 0.34.1, swift-kg 0.8.0,
  tscode-kg 0.11.0 and vault-kg 0.9.0.

### Fixed

- A KG whose graph is empty is no longer reported as built. `kgrag status`,
  `health`, `list`, `info` and the visualizer show it as not built, `health`
  says how to build it, `export` refuses it, and queries skip it. Before, any
  file at the path counted. A metabolic KG still only needs its file.
- `kgrag health` suggests `tscodekg build` for a TypeScript KG, not
  `typescriptkg`, which does not exist.

## [0.30.0] - 2026-12-27

### Added

- The `flux-frontiers` marketplace lists two more plugins, `metabokg` and
  `gutenkg`, each from `plugin/` of its own repo. Their global tools are now on
  PyPI: `uv tool install "metabo-kg[simulate]"` and
  `uv tool install "gutenberg-kg[mcp]"`.
- **Extra `meta`,** in `all`, installs metabo-kg 0.18.1 or later, now that it is
  on PyPI.

### Fixed

- **Metabolic KGs answer `pack`, and name their errors.** `pack` read a field
  metabo-kg does not have and always came back empty. It now returns each hit
  with its reactions, substrates, products and enzymes. `query` and `pack` hid
  every error behind an empty result. A KG registered without `--vectors` is
  read from beside its database, not from the current directory, and one
  registered without `--sqlite` says so.
- **A command whose every KG failed exits 1.** `query`, `pack`, `timeline`,
  `synthesize` and the `corpus` and `corpus person` forms of `query` and
  `pack` exited 0, so a script took missing results for an answer. If one KG
  answers, the exit status is still 0 and the others are named on stderr. A
  pack given `--out` no longer overwrites the file when every KG failed.
- **`query --json` and `timeline --json` always print JSON.** With every KG
  failed they printed nothing, and with an empty registry a plain message.
- **`synthesize --corpus` and `imagine --corpus` go on past a failing KG** and
  name it, as they already did without `--corpus`. The KG count they print now
  leaves out KGs that failed, are unavailable or are not of the `--kind`.
- **Tables keep bracketed text.** `query`, `timeline`, `corpus query` and
  `corpus person query` showed `list[str]` as `list`, and stopped with an
  error on text such as `[/b]`. Answers streamed by `synthesize` had the same
  fault.

### Removed

- `local/`, the Docker Compose and chat setup for the retired
  `egsuchanek/kgrag-worker` image.

### Security

- **Requires genealogy-kg 0.11.0**, in the `genealogy` and `all` extras.
  Earlier versions could show text that names a living person by less than
  their full name. Rebuild family stores made by genealogy-kg 0.10.0 or
  earlier.

## [0.29.0] - 2026-12-26

### Added

- The `kgrag` plugin also installs in Codex, from the same `flux-frontiers`
  marketplace. It forwards `KGRAG_REGISTRY`, `KGRAG_LLAMA_MODEL`,
  `KG_EMBED_ENDPOINT` and the `IMAGE_*` settings to the server, which Codex
  otherwise starts without them. It forwards no API key.

### Changed

- Requires `kgmodule-utils>=0.40.0`, for the generated Codex files.
- The lock carries agent-kg 0.19.0, diary-kg 0.108.0 and pycode-kg 0.34.0.
  It still holds transformers at 5.24.1: mflux 0.25.0 needs huggingface-hub
  below 2.0.

## [0.28.0] - 2026-12-22

### Added

- **The `kgrag` Claude Code plugin.** `plugin/` holds the generated
  `plugin.json`, `.mcp.json`, `bin/kgrag-mcp` wrapper and tool reference
  beside the `kgrag`, `kgrag-usage` and `new-kg-module` skills, and the
  `flux-frontiers` marketplace lists it:
  `/plugin install kgrag@flux-frontiers`. The plugin serves the registry
  from any project, through the globally installed tool
  (`uv tool install 'kg-rag[all]'`). `tests/test_plugin.py` fails when the
  committed files differ from what `kgrag mcp --write-plugin plugin`
  generates.

### Changed

- **The quick start installs a tool:** `uv tool install 'kg-rag[all]'`
  first, `pip install` for library use.
- **The repo's `.mcp.json` no longer starts `kgrag`, `pycodekg`, `dockg`
  or `memorykg`.** Their plugins do, and both would start each server twice.
- **The Claude Copilot servers are gone** from `.mcp.json` and
  `.claude/claude_code_config.json`: `copilot-memory`, `skills-copilot` and
  `task-copilot` were not used.
- **Relocked to current releases**, including kgmodule-utils 0.39.1, doc-kg
  0.32.1, diary-kg 0.107.0, connectome-kg 0.13.0 and vault-kg 0.8.0. No
  dependency floor changed. The lock holds transformers at 5.24.1: 5.25.0
  and later need huggingface-hub 2.4.0, and mflux, used by the
  `imagine-local` extra, needs one below 2.0. An install without that extra
  can take the newer transformers.

## [0.27.0] - 2026-12-19

### Added

- `.claude-plugin/marketplace.json`: the `flux-frontiers` Claude Code
  marketplace. It lists the `pycodekg`, `dockg`, `ftreekg`, `memorykg`,
  `connkg`, `tscodekg`, `swiftkg`, `vaultkg`, `diarykg`, `agentkg` and
  `genkg` plugins, each from `plugin/` of its own repo; add it with
  `/plugin marketplace add Flux-Frontiers/KGRAG`.

### Changed

- The `kgrag`, `kgrag-usage` and `new-kg-module` Claude Code skills moved to
  `plugin/skills/`. `.claude/skills/<name>` is now a symlink to each, and
  `scripts/install-skill.sh` copies or downloads the `kgrag` skill from the
  new path.
- The `kgrag` skill no longer documents IAKG, and its DiaryKG section shows
  the current `diarykg build . --source`, `query --from/--to` and `entries`
  commands.
- `kgrag timeline` checks `--from` and `--to` with kgmodule-utils'
  `check_period` instead of its own copy. A reversed period now reads
  `start '2026-10' is after end '2026-09'`; it is still a usage error with
  exit code 2.
- **Requires kgmodule-utils 0.37.0**, for `check_period`; the `ingest` and
  `synthesis` extras take the same floor.
- The lock carries the fleet's plugin releases: pycode-kg and doc-kg
  0.32.0, memory-kg 0.15.0, diary-kg 0.106.0, ftree-kg 0.22.0, tscode-kg
  0.10.0, connectome-kg 0.12.0, swift-kg 0.7.0, vault-kg 0.7.0, agent-kg
  0.18.0 and genealogy-kg 0.10.0. agent-kg 0.18.0 fixes its summarizer
  with anthropic 2.x.

### Removed

- The `codekg-thorough-analysis` Claude Code skill. It predated the PyCodeKG
  rename and had no frontmatter; the `pycodekg-thorough-analysis` skill in
  pycode_kg replaces it.

### Fixed

- `docs/README.md` and `docs/TROUBLESHOOTING.md` no longer tell readers to
  run `~/.claude/skills/kgrag/scripts/setup-kgrag-mcp.sh`, which no install
  provides. They show the `.mcp.json` entry instead, and the troubleshooting
  test step uses `kgrag mcp --manifest`.

## [0.26.0] - 2026-12-12

### Changed

- **A diary is searched inside the dates you give.** `kgrag timeline --from
  --to`, and any query or pack with a `QueryScope.time_range`, now passes the
  dates to DiaryKG, which ranks only the entries inside them. Before, kgrag
  took the diary's best `-k` matches from all years and then applied the
  dates, so a period could come back empty although it held entries. On a
  journal with 20 October entries, an October timeline at the default `-k 8`
  went from no hits to eight. Other kinds still apply the dates afterward.
  DiaryKG raises `ValueError` for a period that is reversed or not a date, so
  from Python a `strict` query raises too, and any other skips that diary and names it
  in `failed`.
- **The `diary` extra needs diary-kg 0.105.0,** the first release whose
  `query` and `pack` take dates.
- **`docs/KGMODULE.md` describes the current base class,**
  `kg_utils.pipeline.KGModule`. It still described an old one in pycode-kg,
  with LanceDB and methods that no longer exist.

### Added

- **A KG that fails during a query is named, with its error.** It used to be
  skipped without a word, and if it was the only one the CLI said that no KG
  was registered. `CrossQueryResult` and `CrossSnippetPack` have a `failed`
  dict of error by KG name. The `query`, `pack`, `timeline` and `corpus`
  commands print it on stderr or in the pack, as do `synthesize` and
  `imagine` without `--corpus`, the web app shows a warning, and the MCP
  tools and JSON objects return it. `kgrag query --json` is a list, so there
  it is on stderr only.

### Fixed

- **`kgrag timeline` rejects a period it cannot read.** A `--from` or `--to`
  that is not an ISO date, or a `--from` after `--to`, is now a usage error.
  It used to print "No dated results."
- **A pack printed to the terminal keeps its text.** `kgrag pack`, `corpus
  pack`, `corpus person pack` and `synthesize --show-context` dropped
  bracketed words from the passages, so `list[str]` became `list`, and
  wrapped long lines. Packs written with `--out` were not affected.
- **The `new-kg-module` skill makes a KG that kgrag can serve.** Its template
  used a base class whose constructor takes no `embedder`, and its tests
  called methods that do not exist. A test now builds a package from the
  templates, runs that package's tests and queries it through kgrag.

## [0.25.0] - 2026-12-10

### Changed

- **Every KG takes the shared embedder in its constructor.** pycode-kg
  0.31.0, swift-kg 0.6.0, tscode-kg 0.9.0 and genealogy-kg 0.9.0 accept
  `embedder=`, so `ModuleKGAdapter` passes it to all of them, and the
  `embedder_in_constructor` marker and the path that set `_embedder` after
  construction are gone (fleet item 129). Those four versions are the new
  floors for the `kg`, `swift`, `typescript` and `genealogy` extras.

## [0.24.0] - 2026-12-10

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

## [0.23.0] - 2026-12-09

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

## [0.22.0] - 2026-12-09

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

## [0.21.0] - 2026-11-25

### Added

- **`kgrag rebuild-indices --exclude NAME`** skips a KG by name
  (repeatable), such as a file tree over all of `~/repos`. Each build's
  header now shows its place in the run (`3 of 151`).

### Changed

- The lock now carries ftree-kg 0.19.0.

## [0.20.0] - 2026-11-24

### Added

- **`kgrag rebuild-indices`** rebuilds every registered KG, or one corpus
  (`--corpus`), kind (`--kind`) or KG (`--name`), with its kind's own
  builder, run in the folder that holds its store. Builders are found on
  `PATH` first, then in the nearest `.venv` at or above the KG. Agent,
  Gutenberg, Internet Archive and connectome KGs are skipped with a reason,
  as is any KG whose folder is gone. The builder version is re-read after
  each build; `--dry-run` prints the plan. Exits 1 if any build fails.

### Dependencies

- Lock refreshed to kgmodule-utils 0.32.0, pycode-kg 0.30.0 and
  genealogy-kg 0.7.0. kgmodule-utils 0.32.0 omits a node's snippet when its
  source file changed since the build, and kgrag's adapters already drop
  nodes with no snippet, so stale text never reaches a federated answer.
  Floors are unchanged.

## [0.19.2] - 2026-11-23

### Security

- **kgmodule-utils 0.30.2 is the floor** for the base install and
  `[ingest]` (was 0.30.0). In kgmodule-utils 0.30.0 and 0.30.1 the default
  `omlx` synthesis backend sent `OPENAI_API_KEY` to the oMLX server
  whenever `VLLM_API_KEY` was unset, so `kgrag synthesize` could pass the
  OpenAI key to it. 0.30.2 sends each backend only its own key.

## [0.19.1] - 2026-11-23

### Security

- **imagewright 0.2.0 is the floor** in `[imagine]`, `[imagine-local]` and
  `[all]`. In imagewright 0.1.0 the `ImageConfig` repr includes `api_key`,
  so printing or logging a resolved config exposes the OpenAI key. 0.2.0
  keeps the key out of the repr.

### Changed

- **`docs/FLEET_VERSIONS.md` is regenerated** for kg-rag 0.19.0,
  kgmodule-utils 0.31.0 and the fleet's new image package, imagewright 0.1.0.

## [0.19.0] - 2026-11-22

### Added

- **`kgrag imagine`** generates an image from a prompt, or from passages
  retrieved across the registered KGs, with no `gutenberg_kg` installed.
  With `--query`, the passages (`-k`, `--kind`, `--corpus`) are rewritten
  into an image prompt by the text model; a top hit from a `doc`,
  `gutenberg` or `diary` KG uses the historical-prose prompt and any other
  kind the technical one. A failed rewrite warns and falls back to the raw
  passages; `--no-rewrite` skips it and `--context-only` prints the
  passages and the rewritten prompt without rendering. The image renders on
  an image server (`--endpoint`, `IMAGE_ENDPOINT`, or one found on
  localhost:8090/8091), in process with FLUX (after a warning), with
  OpenAI (`--backend openai`), or on a LAN worker (`--worker`, secret from
  `HANDLER_SECRET`). A query that finds no passages, including one over an
  empty corpus, is an error. Where an `imagewright` install message names
  `imagewright[flux]` or `imagewright[openai]`, a line naming
  `kg-rag[imagine-local]` follows it. The image client is `imagewright`.
  Hits with no source text, and repeats of one node, are dropped before the
  best `-k` are kept, so the rewrite never works from an empty passage.
  Two extras arrive with this release: `kg-rag[imagine]` (`imagewright` and
  `kgmodule-utils[synthesis]`, part of `all`) and `kg-rag[imagine-local]`
  (`imagewright` and `mflux`, for in-process FLUX; not part of `all`).

- **`kg_imagine` MCP tool** on the `kgrag` server: the same flow for an
  agent, returning the image under the client's size limit (through
  `imagewright.as_mcp_image`). It takes `prompt`, `query`, `corpus`,
  `kinds`, `k`, `size`, `seed` and `steps`, rejects out-of-range arguments,
  retrieves through the session's federation, and does the model work off
  the event loop. The server keeps one image client, so in-process FLUX
  loads once per server process. `kgrag-mcp` still starts without the
  `imagine` extra; only `kg_imagine` then fails, naming
  `pip install "kg-rag[imagine]"`. The CLI and the tool share one function,
  `kg_rag.imagine.imagine()`.

- **The KGRAG owl**, the system's voice in the Streamlit Synthesize tab
  (`kg_rag.owl`). An Art Techno owl avatar in a chip-package frame that shows
  what the pipeline is doing: idle (mint) while waiting, retrieving (copper,
  rays sweeping) while it walks the KGs, answering (gold, sweeping) while the
  answer streams, and lit gold once it is done, with how many snippets and KGs
  ground it. Replaces the retrieval spinner. Pure Python with no dependencies;
  `owl_svg()` returns the bare SVG for other front ends. The sweep stops under
  `prefers-reduced-motion`.

### Changed

- **`kgrag synthesize` retrieval is a shared helper.** The registry, corpus,
  `--kind` and `-k` retrieval moves from `cmd_synthesize.py` into
  `kg_rag.cli.retrieval.retrieve_snippets`, so other commands can reuse it.
  `synthesize` behaves as before.

- **The logo is redrawn in Art Techno.** The brain is replaced by the
  federation fan: five member graphs, each a small chip, feed thin traces
  into the pins of one large chip, and three spokes fan the answer out.
  `scripts/build_logo.py` draws the square mark, a 64 px icon and a banner as
  SVG and writes every PNG size under `assets/`; the 64 px and smaller logo
  sizes and the small badges now come from the icon. The README header shows
  the banner.

- **The README covers the current release.** It now lists every
  implemented backend in the overview and adds `kgrag timeline`,
  `synthesize`, `init`, `scan`, `health`, `export`/`import`, `viz2d` and the
  dashboard's five tabs. MemoryKG is no longer "coming soon", and Related
  projects gains GenealogyKG, ConnectomeKG, SwiftKG, TypeScriptKG, VaultKG
  and kgmodule-utils. The text is plain ASCII. `docs/FLEET_VERSIONS.md` is
  regenerated.

- **The lock tracks the latest fleet releases.** kgmodule-utils 0.31.0,
  memory-kg 0.13.1, agent-kg 0.14.1 and tscode-kg 0.8.2; imagewright 0.1.0
  is new. Only the `imagine` extra's floor moved (kgmodule-utils 0.31.0,
  for the second rewrite prompt).

- **CI installs the `imagine` extra for the test job**, so the image tests
  run there instead of failing on a missing import.

- **A What's new section in the README.**

- **The line under the name is a tagline.** The mark and banner read
  "ONE QUERY, MANY GRAPHS" instead of the organization and repository name.

### Removed

- **`scripts/process_logo.py`**, the raster pipeline for the old brain
  logo. `scripts/build_logo.py` draws the Art Techno logo and writes every
  size, so nothing uses it, and it would overwrite the new files.
- **`assets/gutenbergkg_logo.png`**, a copy of the old GutenbergKG brain
  logo that nothing referenced.

### Fixed

- **The pdoc and wiki logos are written.** `scripts/build_logo.py` also
  writes `src/logo.png`, which the pdoc task passes as `--logo`, and
  `assets/logo-md-256x256.png`, which `scripts/generate_wiki.py` reads. Both
  had been missing, so neither showed a logo.
- **README images show on PyPI.** The README's images used repository-relative
  paths, which PyPI cannot resolve, so its project page showed broken images.
  They now use absolute `raw.githubusercontent.com` URLs pinned to `main`.

## [0.18.2] - 2026-11-09

### Changed

- Fleet floors raised to the current releases: `kgmodule-utils` 0.30.0 (core
  and `[ingest]`), `doc-kg` 0.30.0, `pycode-kg` 0.29.3, `vault-kg` 0.6.1 and
  `connectome-kg` 0.10.1 in the extras, `all` and the dev group, and in the
  dev group alone `genealogy-kg` 0.6.0, `swift-kg` 0.5.1 and `tscode-kg`
  0.8.1. Lock refreshed.

## [0.18.1] - 2026-11-02

### Security

- **The `filetree` and `all` extras floor ftree-kg at 0.18.1**, which
  floors Pillow at 13.0.0, so neither can resolve Pillow 12.3.0 and its 41
  advisories. The other fleet floors stay where they are: their new
  releases changed only extras kg-rag does not install.
- **The lock moves to the 2026-11-02 fleet releases**: kgmodule-utils
  0.29.2, pycode-kg 0.29.3, connectome-kg 0.10.1, ftree-kg 0.18.1, vault-kg
  0.6.1, and in the dev group genealogy-kg 0.6.0, swift-kg 0.5.1 and
  tscode-kg 0.8.1. The earlier lock refresh (#67) moved Pillow, Streamlit,
  certifi, filelock, msgpack, setuptools and virtualenv to patched
  releases, clearing the 57 open Dependabot alerts.

## [0.18.0] - 2026-10-26

### Changed

- **The KGRAG MCP server is built on `kg_utils.mcp`, and its tools drop the
  `kgrag_` prefix.** `kg_rag.mcp_server` no longer hand-rolls the low-level
  `Server` API: `build_server()` serves a new `kg_rag.federation.Federation`
  through `make_server()`, so `kgrag mcp` takes the fleet's standard flags
  (`--db`, `--repo`, `--transport stdio|streamable-http`, `--host`, `--port`,
  `--manifest`) and answers the five canonical tools -- `stats`, `query`,
  `pack`, `get_node`, `neighbors` -- like every other fleet server, plus 19
  extras (`list_kgs`, `kg_info`, `corpus_*`, `person_*`): 24 tools. Renamed
  with no aliases, per the centralization plan: `kgrag_query` is `query`,
  `kgrag_corpus_query` is `corpus_query`, and so on. Federated node ids are
  `<kg>::<node id>`, and `get_node` / `neighbors` take them unchanged.
  `query` and `pack` take `hop`, `max_nodes` and `rels`; `hop=0`, the
  default, returns what the old tools returned, and `hop>0` appends each
  seed's neighbourhood ranked after the seeds. `--db` is the registry;
  `--registry`, its old spelling, is accepted with a warning until 0.19.
  `--vectors` and `--model` are refused: each registered KG uses its own.
  The direct `mcp` pin is replaced by `kgmodule-utils[mcp]>=0.29.0`, whose
  extra brings `mcp>=1.23.0,<2`.
- **Floors onto the 0.29.0 fleet releases**, whose `stats()` the adapters
  read in the fleet shape: doc-kg 0.29.0, memory-kg 0.13.0, pycode-kg 0.29.0,
  diary-kg 0.101.0, ftree-kg 0.18.0, connectome-kg 0.9.0 and vault-kg 0.6.0
  (the extras and the dev group), plus agent-kg 0.14.0, genealogy-kg 0.4.0,
  swift-kg 0.5.0, tscode-kg 0.8.0 and metabo-kg v0.18.0 (dev group).
- **Every adapter reports stats in the fleet shape.** `KGAdapter.stats()`
  is concrete and returns `{"kind", "nodes": {"total", "by_kind"},
  "edges": {"total", "by_rel"}, ...}` (FLEET_STANDARDS, "KG stats shape"),
  with `kind` set to the registry kind and the envelope (`kg_name`,
  `available`, `builder_version`, `db_size_mb`) as extras. Eleven adapter
  overrides and the stub adapters' flat `stats()` are gone; the vault
  adapter builds on `super().stats()`.
  Modules not yet on the shape are read through `fleet_stats()`, which maps
  the old flat keys and files any uncounted remainder under
  `"(unreported)"`, so the pycodekg adapter no longer reports
  `meaningful_nodes` as its node count. `kgrag status` and `kgrag analyze`
  read totals through the new `stat_totals()`, and the per-domain status
  line lists each KG's top node kinds rather than a hand-written field per
  kind.
  Snapshot metrics read the same shape (flattened back to `total_nodes` /
  `node_counts`), so the code, agent, diary, connectome and stub adapters
  keep recording real counts against modules whose `stats()` has moved to
  the shape, rather than zeros.
- **`docs/MCP.md`'s tool reference is generated.** `scripts/gen_mcp_reference.py`
  renders it from `kgrag mcp --manifest`; `--check` fails when the file has
  drifted, and a test runs it. `Claude.mcp.json`, `CLAUDE.md`, `AGENTS.md`,
  the skills and the docs use the canonical tool names.

### Removed

- **LanceDB is retired.** `kgrag audit-lancedb` is deleted, `kgrag register
  --lancedb` is gone, `KGEntry` loses `lancedb_path`, and the doc and
  gutenberg adapters pass `vectors_path`. The registry keeps its
  `lancedb_path` column, unused, because a released kgrag still writes it;
  corpus import skips the field with a warning, and `kgrag health` reports
  a KG with only a LanceDB store as `lancedb_only`.

- **`agent-kg` dev floor raised to `>=0.13.0`, and the lock moved to it.**
  agent-kg 0.13.0 removed the private `agent_kg.graph._PROFILE_BASE`
  constant the real-class agent adapter test patched, and added the
  `AGENTKG_PROFILE_ROOT` variable that replaces it. The test now sets the
  variable, so it still keeps the profile out of `~/.kgrag/profiles`; older
  agent-kg releases ignore the variable, hence the floor.

## [0.17.2] - 2026-10-20

### Changed

- **The memory, diary, filetree and connectome adapters are tested against
  the real upstream classes.** Their `_load()` had only mocked tests, which
  accept any constructor arguments, so a signature change upstream could
  ship unseen. Four tests in `tests/test_adapters.py` now build a real
  `MemoryKG`, `DiaryKG`, `FileTreeKG` and `ConnectomeKG`; a stale argument
  added to the memory adapter fails the new test and leaves the 16 mocked
  ones green. `memory-kg`, `diary-kg`, `ftree-kg` and `connectome-kg` join
  the dev group, at their extras' floors, so CI has them.
- **Every backed adapter is now tested against its real class.** The
  genealogy, metabo, agent, swift, typescript and vault adapters join the
  four above. `metabo-kg` is not on PyPI and comes from git at tag
  `v0.17.0`; the rest come from PyPI. The metakg test fails on the stale
  `lancedb_dir=` argument that once shipped as a `TypeError`. The agent
  test points `agent_kg.graph._PROFILE_BASE` at a temporary directory, so
  nothing touches `~/.kgrag/profiles`, and a mocked agent test now blocks
  `agent_kg.graph` as well as `agent_kg`, which it needs once the package
  is installed.
- Relocked onto `doc-kg` 0.28.0, `pycode-kg` 0.28.2 and `vault-kg` 0.5.0.
  Floors are unchanged.
- Dependencies refreshed to clear 22 Dependabot alerts (#63): pyjwt 2.15.1,
  urllib3 2.8.0, mcp 1.30.0 and virtualenv 21.14.11 (dev), all transitive.

### Fixed

- **PDF support in `[all]` and `[ingest]` on a fresh install.** pymupdf4llm
  2.0 (2026-10-16) is an empty placeholder: its code now ships inside the
  pymupdf 2.0 wheel. `[all]` named `pymupdf4llm>=1.28.2` directly, and
  `[ingest]` floored `kgmodule-utils[ingest]>=0.27.0`, whose own extra
  declared the same; both resolved to no PDF code. `[all]` now declares
  `pymupdf>=2.0` and `[ingest]` floors `kgmodule-utils[ingest]>=0.27.1`.
  The lock moves to kgmodule-utils 0.27.1, doc-kg 0.28.1, diary-kg 0.100.1
  and pymupdf 2.0.

## [0.17.1] - 2026-10-14

### Fixed

- **`kg-rag[ingest]` converts PDFs again under kgmodule-utils 0.27.0.** The
  SDK moved PDF from anydoc to `pymupdf4llm`, and the `ingest` extra named
  `firecrawl-anydoc` directly, so an install with `[ingest]` but not `[kg]`
  recorded every PDF as failed ("pymupdf4llm is not installed"). The extra
  is now `kgmodule-utils[ingest]>=0.27.0`, so the SDK decides which converter
  owns each format. `[all]` names `firecrawl-anydoc` and `pymupdf4llm`
  directly, because re-listing `kgmodule-utils[ingest]` there beside the core
  `kgmodule-utils` makes poetry's solver fail. New
  `tests/test_ingest_real_pdf.py` converts a real PDF through `kgrag ingest`
  and checks the extra's metadata; every earlier ingest test mocked the
  pipeline, which is how the gap went unseen.

### Changed

- `kgmodule-utils` floor raised to `>=0.27.0` (one converter per format,
  `KGModule.sync()`), and `vault-kg` to `>=0.3.0` (persistent build config).
  `kgrag ingest` now also stages `.tex` and `.html` where `pandoc` is
  installed. Help text, `docs/CLI_REFERENCE.md` and `docs/INGESTION.md`
  describe the three converters.
- Fleet dependency floors raised to each sibling's newest release and
  relocked: `kgmodule-utils` 0.26.0, `connectome-kg` 0.8.1, `vault-kg`
  0.2.0, `pycode-kg` 0.28.1, `memory-kg` 0.12.0, `diary-kg` 0.100.0,
  `ftree-kg` 0.17.0.
- `docs/FLEET_VERSIONS.md` regenerated from the current fleet. It had not
  been regenerated since 2026-08-15.

### Removed

- `scripts/fleet_versions.py`. The page is now generated outside this repo,
  and `--write` would have overwritten it in the old format.

## [0.17.0] - 2026-09-22

### Added

- **A new KG kind: `vault`** (Obsidian-style Markdown vaults, backed by
  `vault-kg`). The vault's own structure becomes the graph: notes,
  sections, tags, wikilinks, embeds and typed links (`supports:: [[X]]`,
  or frontmatter keys holding wikilinks). All of it is parsed, not extracted
  by a model, which is the same rule the rest of the fleet follows.
  `.vaultkg/` is a discovery marker, and the kind has a `VaultKGAdapter`, a
  colour and icon in the app, and a place in the three MCP tool kind
  filters. VaultKG is a `KGModule` with the code modules' constructor and
  node shape, so the adapter subclasses `CodeModuleKGAdapter` and adds only
  vault counts to `stats()`. Notes with frontmatter `date`/`created` carry
  the fleet temporal keys through hit metadata, so `time_range` scopes
  filter them. Checked end to end: `kgrag scan --auto-register` then
  `kgrag query` against a 250-note vault with a real MiniLM index.
  Install the backend with the new `vault` extra, `kg-rag[vault]`
  (`vault-kg>=0.1.0`, the first release), also part of `all`; without it
  the adapter reports unavailable, as every optional kind does. The kind is
  listed in `docs/ADAPTER_SPEC.md` and `docs/SISTER_PROJECTS.md`.

### Removed

- **The `pi` extra** (`llama-cpp-python`). Added 2026-04-25 for a Raspberry
  Pi deployment that never happened, and never installed by anything: no
  `[tool.kgrag]` block in the fleet sets `embed_backend = "llama"`, no
  dependent requests `kg-rag[pi]`, and CI installs no extras. The backend
  itself is unchanged -- `embed_backend = "llama"` still works, and
  `LlamaCppEmbedder` already tells you to `pip install llama-cpp-python`.
  Only the packaging goes, which makes `--all-extras` correct in this repo
  again: it was the one extra that needed a compiler, and the reason the
  fleet's `--all-extras` convention carried a documented exception for
  kg-rag. The no-torch case it was meant to serve is now TEI's job
  (decided 2026-08-15).

### Changed

- **Relocked onto the latest fleet releases**: `connectome-kg` 0.5.0 ->
  0.7.1, `diary-kg` 0.99.0 -> 0.100.0, `ftree-kg` 0.16.0 -> 0.17.0 and
  `memory-kg` 0.11.0 -> 0.12.0, plus `vault-kg` 0.1.0 for the new extra. No
  floor moved: nothing here needs what those releases added.
- **Fleet dependency floors raised and relocked** (`kgrag_priv` sweep item 46):
  `kgmodule-utils` to `>=0.23.0`, `doc-kg` to `>=0.27.0`, `pycode-kg` to `>=0.28.0`. The three packages released on 2026-09-20 and put
  every consumer's lock behind them within hours; this is the routine
  currency bump that follows.

- **`ftree-kg` floor 0.14.0 -> 0.16.0** in the `filetree` and `all` extras,
  with the lock moved to match. It was the one fleet package kg-rag still
  locked behind its newest release.
- **`connectome-kg` floor 0.3.1 -> 0.5.0** in the `connectome` and `all`
  extras, with the lock moved to match (`kgrag_priv` sweep item 49, tier 1).
  It was the widest single gap in the fleet: `connectome_kg` released 0.4.0
  and 0.5.0 on 2026-09-19/20, and 0.5.0 renames `Dataset.licence` to
  `Dataset.license`. The adapter does not read that attribute -- it wraps
  `ConnectomeKG` only -- and was smoke-tested against the real 0.5.0 class.
- **`ruff` floor raised from `>=0.4.0` to `>=0.15`**, inside the existing
  `<0.16` cap. Every fleet lock already installs 0.15.

### Fixed

- **Stale kind listings in the docs and the version script.** GenealogyKG,
  SwiftKG and TypeScriptKG are in `docs/ADAPTER_SPEC.md`'s adapter table,
  replacing a TypeScript row that still called it planned under a `tskg`
  name; GenealogyKG and SwiftKG are in `docs/SISTER_PROJECTS.md`; and
  `scripts/fleet_versions.py` now tracks `genealogy-kg`, `swift-kg`,
  `quiltwright` and `vault-kg`. The README no longer says `genealogy-kg` is
  unpublished; it has been on PyPI since 0.1.0.
  `docs/USAGE.md` counts 19 KG types, and the README's install block lists
  the `connectome` and `vault` extras beside `diary` and `filetree`.

## [0.16.0] - 2026-09-18

### Added

- **Three new KG kinds: `connectome`, `swift` and `typescript`.** kg-rag
  could not see three fleet KGs at all. Discovery walks a fixed table of
  store directories, and `.connectomekg/`, `.swiftkg/` and `.tscodekg/` were
  not in it, with no `KGKind` or adapter behind them, so `kgrag scan` walked
  past every ConnectomeKG, SwiftKG and TypeScriptKG store. Each kind now has
  its marker, an adapter, a colour and icon in the app, and a place in the
  three MCP tool kind filters.

  - `swift` and `typescript` share one adapter base,
    `CodeModuleKGAdapter`: SwiftKG and TypeScriptKG are ports of PyCodeKG
    with the same constructor and node shape, so the two adapters differ only
    in which package they import. Both modules call themselves `code`
    internally; they are separate kinds here so a registry can filter by
    language.
  - `connectome` wraps ConnectomeKG (the FlyWire FAFB v783 fly connectome).
    Its nodes have no source file, so `KGModule.pack()` gives them no
    `snippet`; the adapter packs each node's description, a full English
    sentence about the cell type or neuropil, instead of returning nothing.
    A connectome can be built without a vector index (`connkg build
    --no-index`), which `ConnectomeKG.query()` answers by raising, so the
    adapter reports itself available only when the graph **and** the vector
    store exist, not either one as `KGEntry.is_built` accepts. Install it with
    the new `connectome` extra, `pip install "kg-rag[connectome]"`, which
    requires `connectome-kg>=0.3.1`, its first PyPI release. Earlier versions
    demand the raw Codex release for every query and fail with
    `source='codex' needs data_dir`. Each connectome is its own KG under
    `connectomes/<dataset_id>/.connectomekg/`, so discovery registers each
    dataset separately.

  All three adapters were checked against real stores (Alamofire's Swift
  graph, a TypeScript project, the full v783 connectome), and all three
  score hits by the raw `relevance["semantic"]` similarity, as
  `CodeKGAdapter` does. The reranked `relevance["score"]` is normalised so
  every query's top hit reads 1.0, which would make `semantic_floor` a no-op
  and rank each KG's best hit level with every other KG's.

### Fixed

- **A registry row of an unknown kind no longer breaks every read.** The
  registry is shared by every kg-rag on the machine, so a newer kg-rag can
  write a kind an older one has never heard of. `KGKind(row["kind"])` then
  raised out of `list()`, `get()` and `stats()`, taking down `kgrag list`,
  `kgrag status` and the MCP server over one row. The row is now skipped
  with a `RuntimeWarning` and left in place for the version that wrote it.
  This release is the first to add kinds since that was possible to hit:
  registering a `swift`, `typescript` or `connectome` store makes any
  installed kg-rag older than this one fail until it is upgraded.

## [0.15.1] - 2026-09-18

### Changed

- **Dependency floors raised to pick up published fixes**, all skipping a
  known-bad `.0` where one exists:
  - `doc-kg>=0.24.1` and `pycode-kg>=0.25.1` (both extras and the dev-group
    real-class test dependencies). `.0` of each shipped the snapshot key
    scheme with a `save_snapshot` that dropped `snapshot_key`/`subject`/`tool`
    on the way to disk, so every snapshot fell back to tree-hash keying
    regardless of the fix; `.1` is the correction.
  - `diary-kg>=0.98.0` -- `DiaryKG` gained `close()`/`__enter__`/`__exit__`.
    `DiaryKGAdapter` holds a `DiaryKG` for its lifetime with no prior way to
    release it.
  - `memory-kg>=0.9.0` -- 0.9.0 is the first release where `MemoryKG`'s store
    has a `metadata` column at all, which `QueryScope.time_range` needs to
    reach a memory-kg corpus. Below it, a federated time-scoped query against
    one was structurally impossible, not merely untested.

  `kgmodule-utils`'s own floor stayed at `>=0.18.0` here, resolving to 0.19.0
  only transitively through `diary-kg`/`memory-kg`.

- **Floors raised again to the current fleet releases**: `kgmodule-utils`
  `>=0.18.0` -> `>=0.22.0`, `doc-kg` `>=0.24.1` -> `>=0.26.0`, `pycode-kg`
  `>=0.25.1` -> `>=0.27.1`, `memory-kg` `>=0.9.0` -> `>=0.11.0`, and
  `diary-kg` `>=0.98.0` -> `>=0.99.0`. `doc-kg`/`pycode-kg`'s dev-group
  real-class test dependencies had also drifted below the extras' own floor
  -- the dev-dep pin is what actually governs which real class the adapter
  tests construct, so a lagging pin there was testing against an older class
  than the one the extras ship. No source change: `kg_rag.snapshots` inherits
  `kgmodule-utils`'s snapshot scheme with no subclass, so raising its floor
  explicitly rather than leaving it to resolve transitively is a declaration
  change, not a behavior one.

- **`kgrag timeline` no longer implies that an undated module is unfinished.**
  The line read *"their module does not write the temporal contract"*, which
  frames being undated as a gap. It usually is not: code KGs answer "how did
  this change" with snapshots and git already owns their dates, and a metabolic
  pathway does not occur at a time — its `t=0..100` is an integration axis.
  Those modules are correctly abstaining, and the old wording made a settled
  design decision read as a defect.

  The count now names which KGs the undated hits came from and says plainly
  that not every KG is dated.

- Lock moved to `kgmodule-utils` 0.18.1 and `pycode-kg` 0.24.1. Floors are
  unchanged and deliberately so: `kgmodule-utils>=0.18.0` is a requirement
  statement (`QueryScope.time_range` needs `kg_utils.temporal`) and nothing in
  0.18.1 is needed. `memory-kg>=0.7.0` likewise stays put -- 0.8.0 exists in
  that repo's CHANGELOG but was never published to PyPI, so it is not a floor
  anything can resolve.
- Trimmed the `kgmodule-utils` dependency comment, which had accreted a
  paragraph per floor bump (0.13.0, 0.13.1, 0.17.0) plus merge-sequencing
  advice that expired when 0.18.0 shipped. Git records that history; the
  comment now states only why the current floor is what it is.
- Regenerated `.secrets.baseline`, stale since 2026-08-15. Three SHA-256
  checksums in `docs/INGESTION.md`'s example manifest were failing
  `detect-secrets` on `--all-files` runs.

### Fixed

- **`kgrag audit-lancedb` could tell you to delete a live index.** The audit
  decided a KG had migrated to sqlite-vec by calling `Path.exists()` on its
  `vectors.sqlite`. A failed or interrupted migration leaves a zero-table stub
  behind, and to that check the stub is indistinguishable from a finished
  migration -- so the KG classified as `residue` rather than `unmigrated`, and
  `residue`'s emitted remediation is `rm -rf` of the LanceDB directory that, in
  that state, still holds the only copy of the index. `_find_vectors()` now
  reports a store only when its `vec_meta` table exists and carries at least
  one row. `vec_meta` is the plain table `kg_utils.vector_backend` writes
  alongside the `vec_nodes` `vec0` virtual table, so the check reads without
  loading the sqlite-vec extension. Found on `waverider`'s doc KG, 2026-08-25.
  The test fixtures could never have caught this: they built every "migrated"
  store with `Path.touch()`, which is exactly the empty-stub shape. They now
  write a real populated `vec_meta`, and three cases cover the stub, an
  unreadable file, and the populated store that must still read as `residue`.

## [0.15.0] - 2026-08-23

### Added

- **`KGKind.GENEALOGY` -- federation support for GenealogyKG.** New adapter
  (`genealogy_adapter.py`), registry directory marker (`.genealogykg`), and
  colour/icon in the visualizer, following the same four touches every new
  kind has needed. genealogy-kg is not yet published; the adapter lazily
  imports it and reports unavailable until it is.

  Its `query()`/`pack()` reshaping reads `node["relevance"]["score"]` and
  `node["snippet"]`, which is where the generic `kg_utils.pipeline.KGModule`
  base class puts them. That prompted a check of `ftree_adapter.py`, which
  reads the older `node_id` / top-level `score` / `.snippets` shape instead
  -- initially logged here as a bug on the assumption every KGModule
  subclass returns the shared base shape. It does not: `FileTreeKG`
  overrides `query()`/`pack()` itself and deliberately keeps the older
  shape for backward compatibility (`ftree_kg/module.py`'s own docstrings
  say so, and a live build confirmed `node_id`/`score` were already
  correct). Retracted below.

### Fixed

- **`ftree_adapter.py.pack()` dropped snippet metadata.** `FileTreeKG.pack()`
  populates each snippet's `metadata` (including the temporal contract
  keys); `query()`'s `CrossHit` already read it via `node_metadata()`, but
  `pack()`'s `CrossSnippet` never did, so a `time_range`-scoped `pack()`
  call saw every FTreeKG snippet as undated even though the same KG's
  `query()` correctly dated it. One line (`metadata=node_metadata(s)`),
  pinned by two new tests in `tests/test_adapters.py`. This is the one real
  defect in `ftree_adapter.py`; the `node_id`/score/`.snippets` reads noted
  above are correct as written.

## [0.14.0] - 2026-08-22

### Added

- **`kgrag timeline` — chronological cross-KG query.** The point at which the
  temporal contract becomes something a person can ask a question with. A diary
  entry, a book publication, a photograph and a conversation topic sort into
  one sequence, because every adopting module writes the same three keys.

  Ordered by *when*, not by relevance — that is what separates it from
  `kgrag query --from`. `--from` / `--to` accept any ISO precision, and the
  precision is meaningful: `--from 1876` means the whole of 1876, not its first
  midnight.

  Three things it is careful not to lie about:

  - **Precision is shown, never padded.** A book dated `1876` renders as
    `1876`, not as a false midnight on 1 January.
  - **Only an explicit `occurred_end` becomes a range.** A year-precision span
    *implies* an end of 31 December, and printing `1876 → 1876-12-31` would
    claim a bound the source never wrote.
  - **A recorded-only date is marked `~`.** It says when something was written
    down, not when it happened, and a timeline showing the two identically is
    lying about one of them.

  Undated hits are counted and reported rather than silently dropped — a module
  that has not adopted the contract would otherwise look like a module with
  nothing to say.

- **`QueryScope.time_range` — time becomes a federation axis.** A federated
  query can now be scoped to a window as well as a subtree and node kinds:
  `QueryScope(time_range=("2026-04-01", "2026-04-30"))`. Either bound may be
  `None` for an open-ended window. Filtering reads the shared temporal
  contract in `kg_utils.temporal`, so precision is honoured — a node dated
  `"1876"` overlaps any window touching that year, and a node's *occurrence*
  outranks when it was recorded.

  This fills the slot `metadata_eq` had been reserving since 0.10.0, and it is
  what makes "what happened in April" answerable across diary, memory,
  conversation, filesystem and snapshot KGs in one call rather than per-repo.

  **Undated results are rejected when `time_range` is set** — the opposite of
  how an unknown `kind` is treated, and deliberately so. A result with no
  temporal metadata cannot answer "when", and admitting it would make the
  window meaningless: a code KG would return every function for every window.
  The practical consequence is that a module which has not yet adopted the
  temporal contract drops out of time-scoped queries entirely. That is the
  honest outcome rather than a silent one.

  `CrossHit` and `CrossSnippet` gained a `metadata` field (defaulting to `{}`)
  so the orchestrator's post-filter has something to read for adapters without
  scope pushdown. Without it, time scoping would have silently matched nothing
  on the degradation path — the failure mode the class was written to avoid.
  Adapters populate it as they adopt the contract; until an adapter does, its
  hits count as undated.

  Requires `kgmodule-utils>=0.18.0`, and the floor moves with it. That release
  also fixes the reason this could not have worked before: `GraphStore` was
  dropping node metadata on write, so a module could attach `occurred_start`
  to a node and no query would ever see it.

- **Adapters carry node metadata into hits** via a new `node_metadata()` helper
  in `kg_rag.adapters.base`, wired into the doc, gutenberg, diary, memory and
  filetree adapters. It reads either a nested `metadata` mapping or the
  temporal keys flattened onto the node, since backends differ, and returns a
  copy so a hit cannot mutate the backend's node.

  Without this the `time_range` scope would have been inert in practice:
  hits arrived with empty metadata, so every result counted as undated and
  a time-scoped query returned nothing at all.

- **`memory-kg` is now a declared dependency** (the `kg` and `all` extras).
  It was in no extra at all, so a registered `kind=memory` KG could never be
  queried through KGRAG on a stock install -- `kgrag query --kind memory`
  reported "No available KGs to query" no matter how the KG was built. It is
  on PyPI and is floored at `>=0.7.0`.

- **`--json` on `kgrag status`.** Both modes -- the fast registry-only view
  and `--stats` (which opens each built KG and reads live domain counts via
  its adapter) -- now accept `--json` and emit the same data as a plain
  `print(json.dumps(...))` instead of a Rich table, matching the existing
  `--json` convention on `kgrag corpus query`/`pack`. `--stats --json`
  passes through each adapter's full `stats()` dict under `"domain"`
  (`node_count`, `edge_count`, `document_count` for doc kinds, and so on)
  rather than the pre-formatted summary string the table shows, so a caller
  gets the real numbers without re-parsing rendered text. Added for
  `kgrag_priv`'s fleet-audit roll-up, which previously had no source for
  fleet-wide document/node/edge totals short of reading every registered
  KG's SQLite file directly.

### Fixed

- **`KGRAG` no longer loads an embedding model just to be constructed.** The
  shared embedder is now resolved on the first adapter that needs one instead
  of in `__init__`, so everything that never reaches an adapter -- `kgrag
  status`, `status --stats` over unbuilt KGs, a registry listing, an MCP call
  that resolves nothing -- does no model download and no model load at all. On
  a cold cache that was ~130 MB from the HuggingFace Hub before the command
  could print a single row. Resolution still happens once per orchestrator and
  is cached, including the `None` result that means "let each KG use its own
  default embedder"; an explicitly supplied `embedder=` is used as-is. The one
  behavioural change: a misconfigured `embed_backend` (say `llama` with no
  model path) now raises on first use rather than at construction.

- **`kgrag scan` was blind to FTreeKG and AgentKG instances.** `_KG_MARKERS`
  mapped every KG marker directory to its kind except `.filetreekg` and
  `.agentkg`, even though both have real adapters (`ftree_adapter`,
  `agent_adapter`) and `filetree`/`agent` are valid `KGKind` values -- `scan`
  simply never looked for those two directory names. `kgrag register` worked
  fine for them all along; only auto-discovery missed them. Found scanning
  the fleet for Phase D of `kgrag_priv`'s fleet-operations ADR, where it
  meant the fleet's own FTreeKG graph would have gone unregistered by `scan
  --auto-register` with no error or warning.

- **`.metakg` removed from `_KG_MARKERS`.** Predates the `Metabo_kg` rename
  and matches no directory any fleet repo actually produces -- confirmed no
  `.metakg` directory exists on disk and no registry entry carries
  `kind=meta`. `scan` no longer looks for it. `KGKind.META`/`MetaKGAdapter`
  are untouched; this only removes scan's dead auto-discovery entry for it.

- **`MemoryKGAdapter` no longer raises on load.** It passed `lancedb_dir=` to
  `MemoryKG.__init__`, a parameter memory-kg dropped in 0.7.0 when it moved to
  sqlite-vec, so every construction died with `TypeError: unexpected keyword
  argument 'lancedb_dir'`. It now passes `vectors_path=` instead, and leaves it
  `None` for the default layout so memory-kg derives the sidecar next to the
  graph -- the same idiom `DocKGAdapter` already used.

### Changed

- **`pyproject.toml` converted to PEP 621.** Metadata, extras, URLs and console
  scripts moved from `[tool.poetry]` to the standard `[project]`,
  `[project.optional-dependencies]`, `[project.urls]` and `[project.scripts]`
  tables, matching `gutenberg_kg`. `[tool.poetry]` now carries only `packages`,
  plus the `torch` source enrichment PEP 621 cannot express and the optional
  dependency groups. Resolution is unchanged: the regenerated lock installs the
  identical package set at identical versions.
- **`diary-kg` and `ftree-kg` moved out of the `kg` extra** into their own
  `diary` and `filetree` extras. They back KG kinds most registries never hold,
  and `diary-kg` pulls spacy (~21M) for a backend that then sits unused. `kg`
  now carries the three that a typical registry leans on -- `pycode-kg`
  (`code`), `doc-kg` (`doc`, and every `gutenberg` KG, which queries through
  `DocKG`) and `memory-kg` (`memory`). `all` is unchanged and still installs
  every one of them. **Breaking** for anyone who relied on `kg-rag[kg]` to
  supply diary or filetree support; install `kg-rag[kg,diary,filetree]`.
- **`[tool.memorykg]` rewritten to the keys memory-kg actually reads.** The
  block declared `source`, `extra`, `output` and `corpus_name` -- none of which
  anything reads -- and its comment documented `memorykg build --source ...
  --extra ...`, flags the CLI no longer has. `exclude` is the only key
  `memory_kg.config.load_exclude_dirs` looks for, so the ten exclusions had to
  be repeated by hand as `--exclude-dir` on every rebuild. Rebuilding the
  `claude_t_self` corpus is now just `memorykg build --repo .`.
- **Dropped the orphaned `spacy` dependency.** It was marked `optional = true`
  but listed in no extra, so no install could ever select it, and nothing in
  `src/` or `tests/` imports it. It still arrives transitively via `diary-kg`.
- **`torch` routes to the CPU-only wheel index on Linux** (`pyproject.toml`).
  The default PyPI Linux wheel bundles the full CUDA runtime (~2.7G of
  `nvidia-*` packages, ~700M of `triton`) regardless of whether a GPU is
  present; CI and most dev machines here have none. Matches the pattern
  already in use in `pycode_kg`. macOS/Windows are unaffected — their torch
  builds are already CPU/MPS and are left on plain PyPI. Not part of
  published wheel metadata, so a GPU user installing `kg-rag` still resolves
  torch normally.

## [0.13.0] - 2026-08-18

### Added

- **`kgrag ingest` — one command from loose documents to a registered,
  queryable KG.** KGRAG could previously only read corpora that already existed
  as Markdown or plain text on disk. This supplies the missing front end: point
  it at PDFs, Word documents, EPUBs, spreadsheets, slide decks or a directory
  of mixed formats and it normalizes them to Markdown, builds a DocKG over the
  result, and registers that KG.

  ```
  kgrag ingest ~/Documents/specs --into ~/corpora/specs
  kgrag ingest report.pdf notes.docx --into ~/corpora/mixed --corpus research
  ```

  Three stages — stage, build, register — each independently skippable via
  `--no-build` / `--no-register`, so the command is usable as a pure converter
  when that is all you want. `--corpus NAME` folds the result into an existing
  corpus in the same run, mirroring `kgrag init`.

  Conversion comes from `kg_utils.ingest` (kgmodule-utils 0.17.0) rather than
  from a converter vendored here, so `dockg build` and every other KGModule
  builder gains the same multi-format front end instead of KGRAG holding a
  private copy of it.

- **Documents that cannot be ingested are reported, not dropped.** The run
  prints a "Not ingested" table naming each skipped or failed document with its
  reason — unsupported format, malformed file, or converted-to-empty, which is
  what a scanned PDF looks like to a converter that does no OCR — and points at
  the staging manifest for the full record.

- **A run rebuilds the staged corpus from nothing; `--update` is incremental.**
  Matches what the fleet's builders already settled on — `dockg build` /
  `dockg build --update` and `pycodekg build` / `pycodekg update` — where the
  wipe is implicit and the incremental path is the named opt-in. The corpus
  therefore reflects exactly the sources given: a document removed upstream does
  not linger as a phantom, and a converter upgrade needs no special flag.
  Sources are deduplicated by content digest in both modes.

- **`kgmodule-utils` floor raised to `>=0.17.0`** (`pyproject.toml`):
  `kgrag ingest` needs `kg_utils.ingest`, which shipped to PyPI in 0.17.0 on
  2026-08-18. While this branch was open the floor sat at `>=0.16.0` with the
  ingest import guarded — declaring a floor no resolution could satisfy would
  have broken `poetry lock` outright — and the guard itself stays, since it is
  what reports `pip install -U 'kgmodule-utils[ingest]'` when the extra is
  absent.

- **`firecrawl-anydoc` added as a new optional `ingest` extra**
  (`pyproject.toml`), folded into `all` but not `kg`. Imported lazily by
  `kg_utils.ingest`, so staging `.md`/`.txt`/`.rst` needs nothing extra, and a
  format the extra covers is reported per-document with its install command
  rather than failing the run.

- **`embed_backend = "tei"` — route embedding to a Text Embeddings Inference
  server** (`src/kg_rag/embed.py`). Selects `kg_utils.embedder.TEIEmbedder`, so
  no model, no torch and no sentence-transformers load in this process. Reads
  `tei_endpoint` (or `KG_EMBED_ENDPOINT`) plus optional `tei_dim`, `tei_model`,
  `tei_api_key`, `tei_timeout`, `tei_max_retries`, `tei_max_batch` from
  `[tool.kgrag]`; all keys are documented, commented out, in `pyproject.toml`.
  Everything downstream — orchestrator, adapters, `SemanticIndex` — is already
  injection-based and needed no change.

  **Not the default, deliberately.** Benchmarked at roughly half the throughput
  of in-process torch on CPU (19 vs 41 items/s); it earns its place by keeping
  torch out of the client (176 MiB vs 1.5 GiB RSS to serve the same model), not
  by being faster. Vectors are interchangeable with the sentence-transformers
  backend (cosine ≥ 0.999997), so switching does not require re-embedding. See
  `docs/TEI_EVALUATION.md` for the full Phase 0 evaluation and the deferred
  GPU-benchmark decisions.

- **`kgmodule-utils` floor raised to `>=0.13.0`** (`pyproject.toml`), which is
  the release that ships `TEIEmbedder`. While the class was unreleased this
  package imported it inside a `try/except ImportError` that reported
  `pip install -U kgmodule-utils`, deliberately declaring no floor it could
  not satisfy. 0.13.0 is on PyPI, so the floor states the requirement and the
  shim — plus the module-level `importorskip` its test needed — is gone.
  Selecting `embed_backend = "tei"` against a resolution that satisfies the
  manifest can no longer produce an upgrade message instead of an embedder.

- **Backend dispatch is now tested** (`tests/test_embed_factory.py`, 7 tests):
  the `tei` branch end to end with a stubbed HTTP layer, plus the previously
  untested no-backend, unknown-backend and missing-llama-path paths.

## [0.12.0] - 2026-08-14

### Changed

- **Deployment infrastructure and fleet coordination moved out of the public
  repo** (commit `681c5e8`). `runpod/` and `.runpod/` (the RunPod worker and
  Hub config) now live in the private fleet repo; `TODO.md` is retired, its
  LanceDB-retirement state folded into the private fleet sweep plan (the
  fleet migration is complete — re-verified 2026-08-14, all published
  packages ship sqlite-vec); `FLEET_VERSIONS.md` moved to `docs/` with
  `scripts/fleet_versions.py` repointed and a README link added; the README
  feature list now credits sqlite-vec rather than LanceDB for semantic
  seeding. `scripts/test_llama_{build,embed}.py` removed (unreferenced
  April experiments). None of this changes the published package contents.

### Removed

- **The Jupyter notebook stack is no longer installed — by anything**
  (`pyproject.toml`). `jupyter-server >=2.18.0` and `mistune >=3.2.1` were
  declared as *non-optional* dependencies with no comment, so every install —
  including a headless CLI one with no extras — pulled a notebook server.
  Confirmed in a no-extras venv, where both reported `Required-by: kg-rag`
  while PyVista itself was absent.

  Neither is imported anywhere in `src/`. They were floor pins on packages that
  arrive transitively through `pyvista[jupyter]`
  (`jupyter-server-proxy` → `jupyter-server`, `nbconvert` → `mistune`) — the
  shape of a security bump on a transitive dependency, though nothing in the
  repo records that intent.

  The `jupyter` extra is dropped from PyVista in both the optional dependency
  and the `viz3d` group, and the two pins are deleted rather than relocated:
  no module calls `pv.set_jupyter_backend()`, `trame` appears nowhere in
  `src/`, and 3D rendering is Qt-based via `pyvistaqt.QtInteractor`
  (`viz.py:57`). Re-add the extra alongside code that actually drives PyVista
  from a notebook.

  **56 packages leave the lock, none are added** (262 → 206): the whole
  jupyter/ipywidgets/nbconvert tree plus `trame`, `trame-server` and
  `trame-vuetify`. Core runtime dependencies drop from 12 to 10. `trame-vtk`
  and `pyvista` stay in `viz3d`, and all seven extras are unchanged. Verified
  against the built wheel — metadata carries no jupyter/mistune requirement,
  and all 14 console scripts still load from a clean venv install of it, where
  `jupyter_server`, `mistune` and `nbconvert` are absent. Suite unchanged at
  497 passed.

- **`pip` is no longer a runtime dependency** (`pyproject.toml`). `pip = "^26.0.1"`
  was declared alongside the real dependencies, so every `pip install kg-rag`
  carried a version constraint on the installer itself — a needless resolution
  constraint on consumer environments, and one that could conflict with
  whatever pip the target environment already has. Nothing imports it: the only
  `pip` occurrences in `src/` are error-message strings telling users what to
  install. It remains a `dev` dependency (pip-audit needs it), so the lock diff
  is a single line moving it from `groups = ["main", "dev"]` to
  `groups = ["dev"]`.

  Verified: the built wheel's metadata drops `Requires-Dist: pip` (26 entries
  remain, extras unchanged), and all 14 console scripts still load from a clean
  venv install of that wheel.

### Fixed

- **`ruff format --check .` failed on `main`, and pre-commit could not see it**
  (`pyproject.toml`). The dev floor was an unbounded `ruff = ">=0.4.0"`, so the
  lock resolved **0.16.3**, which formats Python *inside Markdown code blocks*
  — rewriting hand-aligned examples in 11 files (`docs/ADAPTER_SPEC.md`,
  `docs/MCP.md`, `articles/kgrag_medium.md` and others). Verified on
  `origin/main` itself, not just on a branch: 11 files would be reformatted
  there too, so any PR inherited a red lint job it did not cause.

  The divergence was invisible locally because `.pre-commit-config.yaml`
  already pins `ruff-pre-commit` at **v0.15.13** — below 0.16 — while CI runs
  `poetry run ruff` from the unbounded lock. The two were running different
  formatters against the same tree.

  Capped at `>=0.4.0,<0.16`, matching `kgmodule-utils`, which took the same
  cap for the same reason. Ruff resolves to 0.15.22, consistent with the
  pre-commit pin; the lock diff is that one version plus the content hash.
  Lift the cap deliberately, together with the reformatting it implies.

- **`make_embedder`'s unknown-backend error listed only `'llama'`**
  (`src/kg_rag/embed.py`) — it has accepted `sentence_transformers` for some
  time, which is also the value this repo's own `[tool.kgrag]` sets, so the
  message pointed users away from the working configuration. Now lists all
  three supported backends.

- **`kgrag health` probed every code/doc/memory KG with a broken command**
  (`src/kg_rag/cli/cmd_health.py`) — three independent defects, all of which
  made `_probe_kg` report a false failure (`stale_lancedb_probe`) on healthy
  KGs. Verified against the installed CLIs (pycode-kg 0.21.2, doc-kg 0.19.1):
  - **`-k 1` is not a valid option.** These CLIs declare only the long `--k`,
    so every probe died on `Error: No such option '-k'` before touching an
    index. This affected code, doc *and* memory probes regardless of migration
    state.
  - **`codekg` is not a binary.** pycode-kg ships `pycodekg` (renamed at 0.14);
    the code probe and the code build-fix command both invoked `codekg`, so
    they failed with "command not found". `cmd_audit.py` already used the
    correct name — `cmd_health.py` was missed in the rename.
  - **`--lancedb` with an empty value swallowed the next token.** The template
    interpolated `entry.lancedb_path or ""`, and an empty value collapses under
    `shlex.split`, leaving `--lancedb` to consume `-k`. Migrated KGs (which
    record `vectors_path`, not `lancedb_path`) hit this every time; pycode-kg
    ≥0.20 has no `--lancedb` option at all.

  The probe now selects the flag from what the registry actually records —
  `--vectors` for code, `--vectors-path`/`--lancedb` for the doc family, and
  `--lancedb` only for memory (memory-kg 0.6.2 has no sqlite-vec support at all,
  so a converted memory KG cannot be probed — the failure there is real signal
  rather than a malformed command) — omits
  it entirely when no store is recorded (each CLI has its own default layout,
  and doc-kg's `--vector-backend auto` self-detects), shell-quotes paths, and
  skips KGs with no graph. New tests in `tests/test_cmd_health.py` assert the
  constructed argv: the existing probe tests all patched `_probe_kg`, so none
  of them ever exercised a template, which is how this went unnoticed. One
  pre-existing test asserted the `codekg` name and was corrected.

- **`release.yml` titled GitHub releases "CodeKG"** — `gh release create
  --title "CodeKG $TAG"` was a copy-paste from the code-kg repo, so every
  published KGRAG release carried the wrong product name (v0.11.0 is titled
  "CodeKG v0.11.0" on GitHub and needs a manual retitle).

### Changed

- **`runpod/requirements.txt` now declares `kgmodule-utils>=0.10.0`.** It was
  only ever pulled in transitively by doc-kg, and an undeclared transitive is
  exactly how the published `egsuchanek/kgrag-worker:latest` ended up shipping
  **0.2.4** while the fleet sat at 0.10.0 — alongside `doc-kg 0.14.0` and
  `kg-rag 0.7.0`. That stale `kg-rag` predates `KGEntry.vectors_path` and
  crash-looped the corpus_pepys worker at registry bootstrap, since it derives
  from this base. `scripts/fleet_versions.py` did not catch it: it compares
  declared constraints across pyproject/requirements/Dockerfile ARGs, so a
  package named in *no* manifest is invisible to it, and the check passed clean
  the whole time. The `[semantic]` extra still arrives via doc-kg; nothing in
  the worker needs the others.
- `runpod/requirements.txt`: recorded **why `lancedb` stays**. doc-kg ≥0.18.2
  moved its own vectors to sqlite-vec, which makes the dependency look
  vestigial, but `runpod/handler.py` registers the Gutenberg and MetaboKG
  entries with `lancedb_path=` and neither package declares `lancedb` itself —
  this line is the only thing installing it. The volume-mounted Gutenberg and
  Metabo indices remain LanceDB-backed.
- `FLEET_VERSIONS.md` regenerated (`--write`): picks up the new constraint row,
  and `metabo-kg` 0.10.0 → 0.11.0 from that repo's release earlier today.
- **`TODO.md` corrections** — the kgmodule-utils note cited 0.7.0 as the
  version "planning" to split `lancedb` out of `[semantic]`; 0.7.0 shipped long
  ago and 0.9.0 is current, where `lancedb>=0.19.0` is *still* in `[semantic]`.
  Also records that `gutenberg_kg` is migrated, which invalidates the
  237-gutenberg row of the 2026-07-26 audit table (now flagged stale).
- **`TODO.md` staleness pass** — three defects that misdirected readers:
  both "see CHANGELOG `[Unreleased]`" pointers referred to work that shipped in
  `[0.11.0]`, so they now landed on unrelated content (the health fixes above);
  the LanceDB-retirement heading asserted "~96% un-migrated" directly above the
  note retracting that figure; and the doc-kg/diary-kg coordination bullet still
  implied the migration was two dependency demotions, contradicting the
  diary-kg correction 80 lines earlier. Finished work is now collapsed into a
  "Landed — no action required" section instead of occupying the first third of
  the file, and the in-place `dockg convert-index` advice carries the plan's
  delete-and-rebuild counterpoint plus its two pre-flight guards (capture
  queries before deleting; reconcile node count against index count).
- **`TODO.md` fleet audit reconciled against `pycode_kg`'s
  `MIGRATION-sqlite-vec.md`** — that document is the plan of record (phases,
  per-repo effort, reference-implementation checklist) and `TODO.md` now defers
  to it. It independently found the same `cmd_health.py` probe bug fixed above.
  One of our findings was **wrong and is corrected**: diary-kg was called a
  "dead dependency" droppable in a one-line release, on the basis that its
  published wheel has zero `import lancedb`. It delegates to `dockg build` but
  still passes `--lancedb` paths to that subprocess and plumbs
  `self._lancedb_dir` throughout; the plan counts 30 source refs and sizes it as
  a real Phase-1 port. A wheel-level grep cannot see CLI strings, prose, tests
  or docs — the plan's repo-level counts supersede ours.

## [0.11.0] - 2026-07-29

### Added

- **`kgrag audit-lancedb`** (`src/kg_rag/cli/cmd_audit.py`) — LanceDB retirement
  audit. Classifies every KG as `unmigrated` (LanceDB is still the live index),
  `residue` (migrated, but the `lancedb/` dir still costs disk), `stale-row`
  (registry references a LanceDB dir that is already gone), `clean`, or
  `no-index`, and emits the exact remediation command for each. Scope with a KG
  name, `--corpus NAME`, or default to the whole registry; `--commands` emits
  pipeable fix commands, `--json` is machine-readable, `--no-sizes` skips disk
  measurement. Reports only — it never deletes or rebuilds. It also finds
  `lancedb/` directories left on disk with no registry reference at all.

- **`KGEntry.vectors_path`** (`src/kg_rag/primitives.py`) — first-class field recording
  the sqlite-vec vector store *file* (e.g. `.pycodekg/vectors.sqlite`), superseding
  `lancedb_path` for builders that have migrated off LanceDB. Backed by a new
  `vectors_path TEXT` column with an in-place `_migrate()` step
  (`src/kg_rag/registry.py`), so existing registries gain the column on next open
  with no data loss.
- **`kgrag register --vectors PATH`** — record a vector store outside the default
  layout. Auto-detection probes `<db_dir>/vectors.sqlite`, and `kgrag scan` reports
  and registers a discovered store.
- **`stale_vectors` health check** (`src/kg_rag/cli/cmd_health.py`) — flags a
  registered vector store whose file has gone missing.
- **`tests/test_mcp_server.py`** — MCP server regression tests. KGRAG builds its
  server inside `_make_server()` rather than at module scope, so the import-only
  check used elsewhere in the fleet would pass while `kgrag-mcp` stayed broken.
  These build the server for real and assert the handlers register, plus a
  standalone assertion that the `Server` decorator API still exists, so a future
  break names the missing API instead of surfacing as an opaque `AttributeError`
  from inside `_make_server()`.

### Changed

- **Dependency floor raised**: `doc-kg` `>=0.18.1` → `>=0.18.2`, which adds
  `DocKG(vectors_path=...)` and the matching `--vectors-path` CLI option.
  Required by the adapter fix below.
- **Dependency constraints updated** (`pyproject.toml`): `mcp` `>=1.0.0` →
  `>=1.0.0,<2` (see Fixed), `transformers` `>=4.40.0,<4.57` → `>=5.5.0,<6`, and
  `ftree-kg` `>=0.8.0` → `>=0.9.0`. The stale `transformers` ceiling was
  unsatisfiable against `pycode-kg` 0.21.1's `transformers>=5.5.0,<6`, so
  `poetry update` silently resolved pycode-kg back to 0.20.0. The lock now
  resolves pycode-kg 0.21.1, doc-kg 0.19.1, ftree-kg 0.9.0 and mcp 1.27.2.

- **`KGEntry.is_built`** — an existing `vectors_path` now counts as evidence of a
  built KG. Previously only `sqlite_path`/`lancedb_path` did, so a sqlite-vec-only
  corpus read as unbuilt.
- **`lancedb_path` is no longer written for code KGs** — `kgrag register`, `kgrag
  scan --auto-register`, and `kgrag init` skip LanceDB auto-detection for
  `kind=code` (sqlite-vec only since pycode-kg 0.20.0). Other kinds still detect it,
  as doc/memory/gutenberg corpora may still ship a LanceDB index. `--lancedb` still
  works but now prints a deprecation notice.
- **Vector store surfaced in UI/API** — `kgrag info`, `kgrag scan`, `kgrag init`,
  the Streamlit registry view, and the MCP `list_kgs`/`get_kg` payloads all report
  `vectors_path` instead of labelling everything "LanceDB".

### Fixed

- **`kgrag-mcp` could not start on a clean install** (`pyproject.toml`) — mcp 2.0
  removed the low-level `Server` decorator API (`@server.list_tools()` /
  `@server.call_tool()`) that `src/kg_rag/mcp_server.py` is built on. The
  `Server` class still *imports* under 2.0, so nothing fails until
  `_make_server()` runs, at which point it raises `AttributeError` and no handler
  is ever registered. The unbounded `mcp>=1.0.0` meant a fresh install resolved
  2.0; developers never saw it because a pinned lock file keeps working. Now
  pinned `<2` — lift it only alongside a port to the 2.x handler API.

- **`FTreeKGAdapter` passed a parameter that no longer exists**
  (`src/kg_rag/adapters/ftree_adapter.py`) — ftree-kg 0.9.0 migrated to
  sqlite-vec and renamed `FileTreeKG`'s `lancedb_path` (a directory) to
  `vectors_path` (a file), so every FileTree query raised `TypeError`. The
  adapter now reads `entry.vectors_path`, falling back to `None` so `FileTreeKG`
  derives its own default rather than being handed a stale `lancedb/` directory.
  Masked until now by the `ftree-kg >=0.8.0` floor.

- **`DocKGAdapter` / `GutenbergKGAdapter` now honour `KGEntry.vectors_path`**
  (`src/kg_rag/adapters/dockg_adapter.py`, `gutenberg_adapter.py`) — doc-family
  KGs previously ignored the registered vector store entirely, because doc-kg
  had no way to accept one and derived `vectors.sqlite` from the graph's
  directory. A corpus whose vectors lived anywhere else was unreachable: the
  adapter opened the (absent or empty) sidecar and failed with
  `no such table: vec_nodes`. Fixed upstream in doc-kg 0.18.2
  (`DocKG(vectors_path=...)`) and wired through here. Passing `None` keeps the
  derived-sidecar behaviour, so default layouts are unaffected. This closes the
  gap noted in `TODO.md` — `vectors_path` is now authoritative for every KG
  kind, not just code.

- **`kgrag export` silently shipped code-KG bundles without their vectors**
  (`src/kg_rag/cli/cmd_corpus_io.py`) — export tarred a `lancedb/` *directory*, so a
  file-shaped sqlite-vec store was never included and imported corpora had no
  semantic search. Export now bundles `vectors.sqlite` (manifest key `has_vectors`),
  import restores it to `vectors_path`, and a vectors-only KG exports correctly.
- **`CodeKGAdapter._load`** (`src/kg_rag/adapters/pycodekg_adaptor.py`) — reads
  `entry.vectors_path` directly, replacing the 0.10.1 stopgap that guessed the store
  as a sibling of the recorded `lancedb_path`. That guess was correct only for the
  default `.pycodekg/` layout and wrong for any repo built with `--vectors`. Falls
  back to `<repo>/.pycodekg/vectors.sqlite` when the registry has no recorded path,
  so entries registered before this release keep working.

## [0.10.1] - 2026-07-26 — *never released*

> This version was never tagged or published; PyPI goes straight from 0.10.0 to
> 0.11.0. The changes below are real and shipped — they simply reached users as
> part of 0.11.0. Retained as a record of when the work landed.

### Added

- **`AGENTS.md`** — Codex/OpenAI agent instructions mirroring `CLAUDE.md`: KG-first
  tool priority and pointer to `TODO.md` for open modelling debt.
- **`TODO.md`** — structured debt tracker; initial entry documents the
  `KGEntry.lancedb_path` registry schema mismatch introduced by `pycode-kg 0.20.0`
  (sqlite-vec replaces LanceDB for code KGs), including the stopgap in place, all
  five downstream callsites that need updating, and a suggested migration shape.

### Changed

- **`pyproject.toml` version** — bumped `0.10.0` → `0.10.1`.
- **Dependency floors tightened** (`pyproject.toml`, `poetry.lock`):
  - `kgmodule-utils` `>=0.4.9` → `>=0.8.0` (adds `sqlite-vec` extra and `viz` extra)
  - `pycode-kg` `>=0.19.3` → `>=0.20.0` (sqlite-vec replaces LanceDB as vector backend)
  - `doc-kg` `>=0.17.0` → `>=0.18.1`
- **`all` extra** (`pyproject.toml`) — `llama-cpp-python` removed; requires a compiler
  toolchain on platforms without a prebuilt wheel, making `--extras all` unexpectedly
  hard. Install with `--extras pi` explicitly. Explanatory comment added.
- **`CLAUDE.md`** — added "Open Work" section pointing to `TODO.md`.
- **`.gitignore`** — consolidated `.pycodekg/*.sqlite` glob (was two separate lines);
  added `.agents/` and `.codex/` ignore entries.

### Fixed

- **`CodeKGAdapter._load`** (`src/kg_rag/adapters/pycodekg_adaptor.py`) — `pycode-kg
  0.20.0` replaced `lancedb_dir=` with `vectors_path=` (sqlite-vec file). The adapter
  now derives `vectors.sqlite` as a sibling of the recorded `lancedb_path`, falling
  back to `<repo>/.pycodekg/vectors.sqlite`, until the registry schema gains a proper
  `vectors_path` column. Documented in `TODO.md` as modelling debt.

## [0.10.0] - 2026-06-09

### Added
- **`QueryScope` — in-KG query scoping** (`src/kg_rag/primitives.py`): a frozen,
  hashable dataclass with `source_path_prefixes`, `node_kinds`, and (reserved)
  `metadata_eq`, plus a `matches()` post-filter helper. Lets a federated query
  restrict retrieval to a subtree (e.g. one genre of a consolidated Gutenberg
  corpus) and/or node kinds *before* ranking is finalized, instead of querying
  the whole KG and letting out-of-scope results starve the relevant ones.
- **Scope threading through the orchestrator** (`src/kg_rag/orchestrator.py`):
  `KGRAG.query`, `pack`, `query_corpus`, and `pack_corpus` accept an optional
  `scope`. Scope-aware adapters receive it for true backend pushdown; for all
  adapters the orchestrator also applies `scope.matches()` as a best-effort
  post-filter, so scoping degrades gracefully when a backend cannot push down
  (with an automatic unscoped retry if an older backend rejects the keyword).
- **Scope-aware adapters** (`src/kg_rag/adapters/`): the `KGAdapter.query`/`pack`
  contract gains an optional `scope` argument plus a `supports_scope` flag and a
  shared `_doc_scope_kwargs()` translator on the base; `DocKGAdapter` and
  `GutenbergKGAdapter` set `supports_scope = True` and forward the scope into
  `DocKG.query`/`pack` (`source_path_prefixes` / `node_kinds`). All other
  adapters accept and ignore `scope` (the orchestrator post-filters their hits).
- Tests: `tests/test_primitives.py::TestQueryScope` and
  `tests/test_orchestrator.py::TestQueryScope` cover scope matching, pushdown
  passthrough, the TypeError→unscoped fallback, and path/kind post-filtering.

### Changed
- **Federation refactor** (`src/kg_rag/orchestrator.py`): the per-tier
  query/pack/stats loops (global, corpus, person) — previously three near-identical
  copies — now route through shared `_federate_query` / `_federate_pack` /
  `_federate_stats` engines, which also host the new scope handling.
- **`doc-kg` floor bumped to `>=0.15.7`** (`pyproject.toml`): 0.15.7 adds the
  `source_path_prefixes` / `node_kinds` pushdown that `DocKGAdapter` and
  `GutenbergKGAdapter` forward, so `QueryScope` filters in-database rather than
  via the post-filter fallback. (The fallback still covers any backend that
  predates pushdown.)

### Changed (continued)

- **GitHub release workflow** (`.github/workflows/release.yml`) — renamed from
  `publish.yml`; release job renamed to `release`; `Run tests` step removed from
  the publish pipeline (`--only main` install instead of full `poetry install`),
  keeping CI tests separate from PyPI publishing.
- **`docs/INSTALLATION.md`** — complete rewrite: `uv tool install` replaces the
  pipx-inject recipe as the recommended installation method; adds uv
  prerequisites, per-tool and full-fleet install sections, `REINSTALL=1` flag,
  upgrade/uninstall instructions, and a concise troubleshooting table. Removes
  the old multi-step `pipx inject` walkthroughs.
- **`scripts/install-kgs.sh`** — redesigned for clean-machine installs from
  PyPI and GitHub; no local checkout required. PyPI adaptors (`pycode-kg`,
  `doc-kg`, `ftree-kg`, `diary-kg`) install via `uv tool install`; git-only
  adaptors (`gutenberg_kg`, `metabo_kg`, `agent_kg`) install from GitHub.
  `memory_kg` and `ia_kg` removed (not yet public).
- **`README.md`** — MemoryKG and IABookKG rows updated to `*(coming soon)*`;
  GitHub links removed until packages are published.
- **`docs/stack/memory_kg.md`** — package line updated to `*(not yet public)*`.
- **`pyproject.toml`** — `memory-kg` removed from the git-only adapters install
  comment block.

### Fixed

### Removed

- **`docs/CLI_REFERENCE.md`** — `memorykg` CLI section removed (package not yet
  public); `kgrag-register` example simplified to a generic doc-KG pattern.

## [0.9.1] - 2026-06-05

### Changed

- **PyPI dependency cleanup** (`pyproject.toml`, `poetry.lock`) — removed
  `agent-kg`, `memory-kg`, and `metabo-kg` git-URL optional dependencies (not
  on PyPI; install separately via `uv add git+...`); converted `diary-kg` from
  a git source to a PyPI version specifier (`>=0.92.4`); dropped the `kg-git`
  extra; added `diary-kg` to the `kg` and `all` extras. This unblocks PyPI
  publishing, which rejects packages with direct-URL dependencies.
- **Linter: pylint → ruff** (`pyproject.toml`, `.pre-commit-config.yaml`) —
  removed `pylint` dev dependency and its pre-commit hook; extended ruff rule
  set from `["E","F","W","I","UP"]` to add `B` (flake8-bugbear), `BLE`
  (blind-except), and `PLC` (pylint-convention). `BLE001`, `PLC0415`, and
  `PLC0414` are globally ignored as intentional patterns (boundary catches,
  lazy CLI imports, `X as X` re-exports); `B017` suppressed in tests.

### Fixed

- **Exception chaining** (`src/kg_rag/cli/cmd_corpus.py` ×4,
  `src/kg_rag/primitives.py`) — `raise ... from None` on `SystemExit` and
  `ValueError` raises inside `except` blocks (B904).
- **`zip()` missing `strict=`** (`src/kg_rag/cli/cmd_corpus.py`) — added
  `strict=False` to `zip(kg_refs, kg_ids)` (B905).
- **Unused loop variable** (`src/kg_rag/cli/cmd_init.py`) — renamed `dirpath`
  → `_dirpath` in `os.walk` loop (B007).

- **Type checker: mypy → ty** (`pyproject.toml`, `.pre-commit-config.yaml`,
  `.github/workflows/ci.yml`) — replaced `mypy` with Astral's `ty` (`^0.0.41`)
  across the dev tooling. The `pre-commit` `mypy` hook and the CI *Run mypy*
  step now invoke `poetry run ty check src/`. Config migrated from
  `[tool.mypy]` to `[tool.ty.environment]` (`root = ["src"]`,
  `python-version = "3.12"`) and `[tool.ty.rules]` (`unresolved-import =
  "ignore"`, mirroring mypy's `ignore_missing_imports`).
- **Pre-commit ruff bumped `v0.9.10` → `v0.15.13`** (`.pre-commit-config.yaml`)
  — aligns the pinned hook with the locally installed ruff, which disagreed on
  wrapping `def` signatures whose only overflow past the 100-char limit is a
  trailing `# ty: ignore[...]` pragma (0.9.10 wrapped them, 0.15 keeps them on
  one line). Also renamed the deprecated `ruff` hook id to `ruff-check`.

### Fixed

- **`_probe_kg` parameter type** (`src/kg_rag/cli/cmd_health.py`) — annotated
  `entry` as `KGEntry` instead of `object`, removing four
  `# type: ignore[attr-defined]` suppressions on `kind` / `sqlite_path` /
  `lancedb_path` / `repo_path` accesses.
- **Qt label references** (`src/kg_rag/viz_qt.py`) — the *Columns* and
  *Viewport width* labels are now held directly when created rather than
  fished back out via `layout.itemAt(...).widget()` (which `ty` flagged as
  possibly `None`), dropping two `# type: ignore[union-attr]` suppressions.
- **`ty` false positives on shadowed `list` return types** (`registry.py`,
  `corpus_registry.py`, `person_registry.py`) — under
  `from __future__ import annotations`, `ty` resolves the `list[...]` return
  annotation of methods named `list()` to the method itself; suppressed with
  `# ty: ignore[invalid-type-form]` (replacing the prior mypy
  `# type: ignore[valid-type]` comments).
- **`.secrets.baseline`** — regenerated with a single `detect-secrets scan`,
  clearing stale entries that caused the pre-commit hook to thrash
  (non-convergent rewrites) across runs.

### Added

- **OpenAI-compatible inference backend for `kgrag synthesize`**
  (`src/kg_rag/cli/cmd_synthesize.py`) — `--backend openai` routes synthesis
  through any server that speaks the OpenAI `/v1/chat/completions` wire
  protocol (omlx, LM Studio, vLLM, llama.cpp, etc.) instead of Ollama's
  native `/api/generate` endpoint. New options:
  - `--backend ollama|openai` (default: `ollama`) — selects the inference
    engine; `openai` is significantly faster when using omlx on Apple Silicon.
  - `--openai-url URL` (default: `http://127.0.0.1:8000/v1`,
    env: `$OPENAI_BASE_URL`) — base URL of the OpenAI-compatible server.
  - `--api-key KEY` (env: `$OPENAI_API_KEY`) — bearer token for servers that
    require authentication (e.g. omlx with a configured key).
  - Default model auto-selects per backend: `qwen3:8b` for Ollama,
    `Qwen3-4B-Instruct-2507-MLX-8bit` for the openai backend; `--model`
    overrides either.
  - SSE streaming parser handles `data:` prefix, `[DONE]` sentinel, blank
    lines, and malformed JSON chunks gracefully.
- **`tests/test_cmd_synthesize.py`** — 48-test suite covering both backends:
  `_call_ollama` (stream/non-stream, HTTP errors, ConnectError, URL
  construction), `_call_openai_compat` (SSE parsing, auth header
  present/absent, HTTP errors, ConnectError), and `synthesize` CLI
  (backend routing, model defaults, option pass-through, env vars, no-snippets
  exit, `--show-context`, `--no-stream`, `--max-context` truncation, invalid
  backend rejection).
- **`scripts/install-kgs.sh`** — convenience script to install the full KGRAG
  fleet as `uv tool --editable` global commands in one shot; supports
  per-adaptor selection and `REINSTALL=1` for a clean rebuild.
- **`.claude/skills/kgrag/SKILL.md`** — embedded KGRAG orchestrator skill
  with complete tool decision tree and CLI reference for the full fleet
  (PyCodeKG, DocKG, MemoryKG, DiaryKG, FTreeKG, AgentKG, MetaboKG,
  GutenbergKG, IAKG).

### Changed

- **`kg-git` and `all` extras** (`pyproject.toml`) — `kg-git` bundles the
  four git-sourced KG adapters (`agent-kg`, `diary-kg`, `memory-kg`,
  `metabo-kg`) as a single optional set; `all` rolls up every optional
  surface (PyPI KGs + git KGs + `viz` + `viz3d` + `pi`) so the whole stack
  installs in one shot. Enables a universal CLI install via
  `uv tool install --editable ".[all]" --python 3.12`, which exposes every
  `kgrag*` script (orchestrator, MCP, query, pack, analyze, viz, viz2d,
  register/init/scan/info/list/status) on PATH from any cwd, backed by an
  isolated uv-managed venv.

### Changed

- **`[tool.poetry.dependencies]`** (`pyproject.toml`) — `agent-kg`,
  `diary-kg`, `memory-kg`, and `metabo-kg` promoted from the
  `[tool.poetry.group.kgdeps]` group into optional top-level dependencies
  (with their git URLs) so pipx/uv/pip can pick them up via the new
  `kg-git` / `all` extras. Poetry workflows that used
  `poetry install --with kgdeps` should switch to
  `poetry install --extras "kg-git"` (or `--extras "all"`).
- **Install-recipe header** (`pyproject.toml`) — refreshed the poetry/pip
  examples to reflect the new extra split and added a dedicated
  *Universal CLI on PATH (uv)* block documenting `uv tool install`,
  `uv tool upgrade`, and `uv tool uninstall` for the orchestrator.
- **`poetry.lock`** — regenerated after the extras restructure so the
  optional-deps graph stays consistent with `pyproject.toml`.
- **`.claude/commands/release.md`** — rewrote the release workflow to be
  scoped to the kgrag repo (`src/kg_rag/`, `Flux-Frontiers/KGRAG` remote),
  added a `/bump`-aware skip for the version-bump step, dropped the
  CodeKG-analysis sub-step that belonged to the code-kg template, and
  made the tag push explicitly gated on user confirmation per
  `feedback_no_commit_without_permission.md`.

### Changed (continued)

- **Streamlit Synthesize tab** (`src/kg_rag/app.py`) — overhauled to match
  `cmd_synthesize` as the reference implementation:
  - Added **backend radio** (`openai` default / `ollama`) mirroring the CLI's
    `--backend` option; model field resets to the backend-appropriate default
    on switch (`qwen3:8b` ↔ `Qwen3-4B-Instruct-2507-MLX-8bit`).
  - Added **OpenAI-compat URL** and **API key** fields; both pre-fill from
    `$OPENAI_BASE_URL` / `$OPENAI_API_KEY` on fresh page load.
  - Added **Max snippets to LLM** input (default 20) matching CLI
    `--max-context`; prevents oversized prompts when hundreds of KGs are
    registered.
  - Replaced standalone `_call_ollama_stream` + duplicate constants with
    `_stream_ollama` / `_stream_openai_compat` generator pair that import
    `_SYSTEM_PROMPT`, `_DEFAULT_MODEL`, `_DEFAULT_OPENAI_MODEL`,
    `_DEFAULT_OLLAMA_URL`, `_DEFAULT_OPENAI_URL` directly from
    `cmd_synthesize` — single source of truth for both surfaces.
  - Sidebar KG list now filtered to `is_available()` entries only; stubbed
    adapters (legal, pdb, etc.) no longer crowd the selector.
- **`scripts/install-skill.sh`** — extended to also install the new
  `kgrag` orchestrator skill (`~/.claude/skills/kgrag/SKILL.md`) alongside
  the existing `codekg` skill; copies from local clone when available,
  falls back to GitHub download.

### Fixed

### Removed

- **`[tool.poetry.group.kgdeps]`** (`pyproject.toml`) — removed; its four
  git-sourced KG adapters now live as optional top-level deps surfaced by
  the `kg-git` / `all` extras.

## [0.8.0] - 2026-05-25

### Added

- **`kgrag export` / `kgrag import` CLI commands**
  (`src/kg_rag/cli/cmd_corpus_io.py`, registered in
  `src/kg_rag/cli/main.py`) — make a registered KG portable as a single
  `.kgrag.tar.gz` archive containing the SQLite graph, LanceDB index, and a
  manifest (`manifest_version`, `name`, `kind`, `version`, `builder_version`,
  `tags`, `metadata`, `exported_at`). `kgrag import` peeks at the manifest,
  unpacks to `~/.kgrag/corpora/<name>/` (or `--dest`), and re-registers the
  KG with `imported` tagged in `metadata`. Supports `--force`, `--name` for
  rename-on-import, and `--no-register` for unpack-only. Mirror tests live
  in `tests/test_cmd_corpus_io.py` (round-trip, manifest-version mismatch,
  collision handling, archive validation).
- **`local/` — local development environment for the KGRAG worker** — complete
  stack for running and testing the worker without a RunPod account:
  - **`local/handler.py`** — RunPod serverless handler configured for local
    use; includes `.diarykg/` bootstrap support and `max_tokens: 2048` for
    synthesis (mirrors the changes made to `runpod/handler.py` this session).
  - **`local/docker-compose.yml`** — mounts GutenbergKG `corpus/` and MetaboKG
    directories, exposes the RunPod serverless API on `http://localhost:8000`,
    and live-reloads `handler.py` from the working tree via a bind mount.
  - **`local/.env.example`** — template `.env`; documents `GUTENBERG_CORPUS`,
    `METABO_REPO`, optional `HANDLER_SECRET`, and Ollama synthesis variables.
  - **`local/chat.py`** — Streamlit chat UI that sends queries to the running
    `kgrag-worker` container and renders synthesized answers with collapsible
    source-hit cards (KG-kind badges, score bars, source paths).
- **`docs/haystacks_to_forests.{md,tex,pdf}`** — public-facing technical
  article (*"We Have Been Building Haystacks When We Need Forests of
  Knowledge Trees"*) framing KGRAG as a federated forest of domain-specific
  knowledge graphs and contrasting it with monolithic-LLM retrieval.
- **`docs/COMPLETE_TECHNICAL_ARTICLE_internal.md`** — internal long-form
  write-up of the prose-to-conversational-memory pipeline (Pepys validation,
  5-phase NLP transformation, direct temporal-DB writes that unblock local
  4B-model execution).

### Changed

- **`poetry.lock`** — dev-dependency refresh (notably `ast-serialize`
  `0.4.0 → 0.5.0`); regenerated after the `0.8.0` version bump in
  `pyproject.toml` / `src/kg_rag/__init__.py`.
- **`src/kg_rag/cli/cmd_corpus_io.py`** — narrow `entry.sqlite_path` /
  `entry.lancedb_path` to non-`None` locals before passing to
  `TarFile.add()`, eliminating two `mypy` `arg-type` errors on the export
  path.

### Fixed

- **`.diarykg/` support in `_bootstrap_registry()`** (`runpod/handler.py`) —
  the bootstrap previously hard-coded `.dockg/graph.sqlite` as the only index
  location; diary books (Pepys, Evelyn Vol 1 & 2, Boswell) were therefore
  invisible to the worker at startup.  The loop now tries `.diarykg/` first,
  then falls back to `.dockg/`, so both diary and standard Gutenberg books are
  registered correctly.

- **`max_tokens` raised 512 → 2048** (`runpod/handler.py`) — synthesis answers
  were being cut off mid-sentence; both `runpod/handler.py` and the new
  `local/handler.py` now pass `"max_tokens": 2048` to the vLLM endpoint.

### Removed

## [0.7.5] - 2026-05-18

### Changed

- **`poetry.lock`** — `doc-kg` bumped from `0.15.0` to `0.15.2`; adds
  `transformers >=4.40.0,<4.57` constraint and tightens `rich <15.0.0`.
  Fixes the broken `poetry.lock` that caused the v0.7.4 release to fail.
- **`runpod/docker-compose.yml`** — `HANDLER_SECRET` env var added to the
  service definition so local Docker tests honour the same secret as the
  RunPod endpoint.
- **`src/kg_rag/mcp_server.py`** — MCP tool schemas updated: `agent`,
  `filetree`, `gutenberg`, and `ia` KG kinds added to the `kind` enum in
  `kgrag_query`, `kgrag_corpus_query`, and `kgrag_person_query` tool
  definitions.

## [0.7.4] - 2026-05-17

### Added

- **`HANDLER_SECRET` auth** (`runpod/handler.py`) - optional shared secret;
  requests must include `{"secret": "<value>"}` or receive `{"error": "unauthorized"}`.
  Exposed as a Hub env var UI field in `.runpod/hub.json`.

### Changed

- **`SentenceTransformerEmbedder`** (`src/kg_rag/_embedders.py`) - pass
  `show_progress_bar=False` to all `encode()` calls, eliminating tqdm batch
  progress bars from logs.
- **`runpod/handler.py`** - replace Unicode ellipsis and em-dash chars with
  plain ASCII; remove tqdm monkeypatch (no longer needed).
- **`runpod/.env.example`** - document `HANDLER_SECRET` variable.

## [0.7.3] - 2026-05-17

### Changed

- **`.runpod/tests.json`** — remove empty-input smoke test (test 3) that was
  causing Hub test runs to abort.
- **`pyproject.toml`** — tighten `doc-kg` lower bound to `>=0.15.2`.

## [0.7.2] - 2026-05-17

### Changed

- **Maintenance bump** — forces RunPod Hub to pull the latest image and re-index
  all registered corpora. No functional changes.

## [0.7.1] - 2026-05-17

### Added

- **`.runpod/` Hub publishing config** — `hub.json` (listing metadata, GPU pool
  `ADA_24,AMPERE_16`, env var UI for `KG_VOLUME`, `RUNPOD_API_KEY`, optional
  vLLM settings), `tests.json` (three smoke tests: gutenberg query, all-corpora
  query, missing-query error field), and a Hub-compatible `Dockerfile` that
  installs `kg-rag`, `gutenberg-kg`, and `metabo-kg` from GitHub instead of
  local wheels — enabling one-click deploy from the RunPod Hub.

- **`build_kg.py --cpu`** — forces CPU-only embedding by setting
  `CUDA_VISIBLE_DEVICES=-1`; workaround for pods where the GPU driver is too
  old for the installed PyTorch CUDA build.

- **Expanded default genre list in `build_kg.py`** — grows from 3 genres
  (`philosophy`, `english-literature`, `russian-literature`) to the full 13
  (`american-literature`, `ancient-classical`, `audel-electric`,
  `english-literature`, `french-literature`, `german-literature`, `philosophy`,
  `russian-literature`, `sacred-texts`, `science-fiction`, `shakespeare`,
  `spanish`, `world-literature`).

- **`runpod/docker-compose.yml`** — local test environment for the KGRAG worker;
  mounts GutenbergKG `corpus/` and MetaboKG directories as read-write volumes
  (LanceDB needs write access for lock files), exposes the RunPod serverless API
  on `http://localhost:8000`, and forwards Ollama synthesis to the host via
  `host.docker.internal:11434`.

- **`runpod/.env.example`** — template `.env` for `docker compose`; documents
  `GUTENBERG_CORPUS`, `METABO_REPO`, and optional synthesis variables
  (`VLLM_ENDPOINT_URL`, `VLLM_MODEL`, `RUNPOD_API_KEY`).

- **`kgrag synthesize --max-context N`** (`src/kg_rag/cli/cmd_synthesize.py`) —
  caps the number of snippets sent to the LLM at N (default 20, sorted by score).
  Without this, querying all 211 registered KGs with `-k 8` yields ~1 900
  snippets, producing a prompt too large for Ollama models and triggering
  premature timeouts.

### Changed

- **`build_kg.py` skips downloads for genres already present** — checks whether
  `corpus/<genre>/` is non-empty before running `gutenkg download fetch-genre`,
  so `--rebuild-only` and interrupted builds resume without re-downloading.

- **`build_kg.py` install step** — installs `torch` explicitly from the
  `cu124` wheel index before the project packages; uses `TORCH_CUDA_INDEX`
  env var to override the index URL. Removes `--quiet` for better progress
  visibility on long pod builds.

- **`runpod/handler.py`** — removed `_CORPUS_MAP` (single gutenberg entry +
  three inline metabo entries); replaced with `_METABO_MAP` (static metabo
  paths) and `_GUTENBERG_CORPUS_DIR` constant. Docstring updated with explicit
  volume layout tree. `_bootstrap_registry()` now skips books whose
  `.dockg/graph.sqlite` is absent so partial volumes work without error.

- **`runpod/push_indices.sh`** — gutenberg sync changed from top-level
  `.dockg/` to the full `corpus/` tree, but using a selective rsync filter
  (`--include=.dockg/***`) so only index files are uploaded, not raw text.
  Verification check updated to test for the `corpus/` directory rather than
  a specific SQLite path.

### Fixed

- **httpx read timeout in `kgrag synthesize`** (`src/kg_rag/cli/cmd_synthesize.py`)
  — replaced scalar `timeout=120` with
  `httpx.Timeout(connect=10.0, read=600.0, write=60.0, pool=10.0)`. The scalar
  form applied the same limit to all phases; the read timeout fired after 120 s
  of silence, which is easily exceeded while waiting for the first token from a
  large local model like `qwen3:8b`.

- **httpx read timeout in RunPod worker synthesis** (`runpod/handler.py`) —
  same fix: `timeout=60` → `httpx.Timeout(connect=10.0, read=600.0, write=60.0,
  pool=10.0)`, allowing up to 10 minutes of inactivity between response chunks
  when the vLLM endpoint is under load.

- **Per-book Gutenberg registry** (`runpod/handler.py`) — `_bootstrap_registry()`
  now walks `corpus/<genre>/<book>/.dockg/` at worker startup and registers each
  book as a separate `KGKind.GUTENBERG` entry (203 books in a typical corpus).
  Replaces the old single consolidated `.dockg` entry that was slow to build
  (full corpus SIMILAR_TO pass on ~300 k rows) and polluted results with
  project documentation. Each book now has its own isolated DocKG index so
  queries return actual book text ranked by semantic relevance.

- **`runpod/build_kg.py`** — `build_gutenbergkg()` now syncs `corpus/` with
  the same selective rsync filter instead of `.dockg/`; `print_summary()`
  reports `corpus/` size.

- **`transformers` version constraint** (`pyproject.toml`) — tightened from
  `>=4.57.6` to `>=4.40.0,<4.57` after 4.57.x (and all 5.x releases tested)
  proved broken at import time (`ValueError: Backend tensorflow_text not in
  BACKENDS_MAPPING`). 4.56.x is confirmed working at 384-dim embedding.

- **`safetensors` version constraint** (`pyproject.toml`) — relaxed from
  `^0.5.0` (blocks minor bumps) to `>=0.5.0`.

- **Version bump**: `0.6.1` → `0.7.0` in `pyproject.toml` and
  `src/kg_rag/__init__.py`.

### Fixed

- **RunPod serverless worker** (`runpod/`) — complete deployment package for
  hosting KGRAG-powered semantic search over GutenbergKG and MetaboKG as a
  cost-efficient cloud endpoint that scales to zero. Includes:
  - `handler.py` — RunPod serverless handler; bootstraps a KGRegistry from a
    mounted Network Volume at startup, loads `BAAI/bge-small-en-v1.5` once,
    and serves federated queries across `gutenberg`, `metabo_hsa`,
    `metabo_cge`, and `metabo_icho` corpora via the KGRAG orchestrator.
    Optional LLM synthesis via a separate vLLM endpoint (`synthesize: true`).
  - `Dockerfile` — `python:3.12-slim` image with the embedding model baked in
    to eliminate cold-start downloads.
  - `requirements.txt` — PyPI dependencies for the worker image.
  - `build_image.sh` — builds local wheels for `kg-rag`, `gutenberg-kg`, and
    `metabo-kg` (not yet on PyPI), then runs `docker build`.
  - `push_indices.sh` — rsyncs pre-built `.dockg` / `.metabokg` indices from
    the local machine to a RunPod pod over SSH (~130 MB upload).
  - `build_kg.py` — Python CLI that replaces `setup_volume.sh` and
    `rebuild_indices.sh`; flags: `--dest`, `--genres`, `--metabo-only`,
    `--gutenberg-only`, `--skip-download`, `--rebuild-only`.  Streams
    subprocess output line-by-line so tqdm/rich `\r` progress bars never
    corrupt log lines.
  - `build_volume.sh` — entrypoint that documents when to use each loading
    workflow (push vs. build-in-pod).
  - `test_local.py` — smoke-test that auto-creates symlinks to local repo
    indices, imports the handler, and exercises all four corpora end-to-end
    without Docker or a RunPod account.
- **`articles/haystacks_to_forests.txt`** — plain-text version of the
  *"We Have Been Building Haystacks When We Need Forests"* manifesto for
  corpus ingestion into the GutenbergKG / DocKG pipeline.

### Fixed

- **`transformers` version constraint** (`pyproject.toml`) — relaxed from
  `^4.57.6` (blocks 5.x) to `>=4.57.6` so downstream packages requiring
  `transformers >=5.8.1` (e.g. `gutenberg-kg`) can resolve without conflict.

- **`MetaKGAdapter.query`** (`src/kg_rag/adapters/metakg_adapter.py`) —
  adapter was silently returning zero hits against `metabo-kg >= 0.8.x`
  because it checked for `result.ranked_hits` (removed in the current API)
  instead of `result.hits`. Fixed to use `result.hits` (list of dicts) as the
  primary path; converts `_distance` → similarity score via `1 - _distance`;
  retains the old object-based path as a fallback for backwards compatibility.

- **`GutenbergKGAdapter` corpus-level status and snapshot methods**
  (`src/kg_rag/adapters/gutenberg_adapter.py`) — five new methods delegate
  to `gutenberg_kg.corpus` (the new path-parametrised library layer) rather
  than reimplementing logic in the adapter. `corpus_status()` returns live
  per-genre counts from the KGRAG registry; `snapshot_save()` captures and
  writes a timestamped JSON snapshot; `snapshot_list()` / `snapshot_show()` /
  `snapshot_diff()` query the `corpus/.snapshots/` archive. Three private
  helpers (`_corpus_lib`, `_registry`, `_snapshots_dir`) centralise the lazy
  import and path resolution. Module docstring added with author / revision /
  Elastic 2.0 licence header.
- **WaveRider brand identity** added to `assets/brands.md` — visual language
  for the geometric-ML product family: curved triangulated manifold surface,
  ManifoldWalker trajectory nodes, orthonormal tangent frame, extrinsic
  observer hovering above, coral `#FF6B35` / steel-blue `#5B7FA8` palette.
  Document title updated to *Flux-Frontiers* to cover both KG and WaveRider
  families; WaveRider colour-palette row added to the family table.

### Changed

- **Version bump**: `0.6.0` → `0.6.1` in `pyproject.toml` and `src/kg_rag/__init__.py`.

- **`runpod/build_kg.py`** replaces `setup_volume.sh` and
  `rebuild_indices.sh` with a proper Python CLI (`argparse`, streaming
  subprocess output, `pathlib` throughout).  Default `--dest` is `/workspace`
  (RunPod's actual Network Volume mount point); `--rebuild-only` skips
  venv/clone/install and just rebuilds indices.  `handler.py` and `README.md`
  updated to match the `/workspace` default.
  - `--genres` now auto-detects all genres present in the corpus directory
    when running with `--rebuild-only` (no explicit list required); falls back
    to the standard three genres in full-build mode.
  - `resolve_genres()` helper encapsulates the detection logic.

- **`runpod/push_indices.sh`** — `DEST_BASE` default corrected from
  `/mnt/kgdata` to `/workspace`; added `SSH_KEY` variable (default:
  `~/.ssh/id_ed25519`) and unified `SSH_OPTS` used by both `ssh` and
  `rsync -e` calls.

- **`Claude.mcp.json`** — renamed `codekg` server to `pycodekg` (matching the
  CLI rename); added `agent-kg`, `memorykg`, and `metabokg` MCP server entries
  for the full KGRAG stack.

### Removed

- **`runpod/`** — entire deployment package moved out of this repo; the
  `build_kg.py`, `handler.py`, `Dockerfile`, and supporting scripts now live
  in the dedicated deployment repository.

- **`runpod/setup_volume.sh`** and **`runpod/rebuild_indices.sh`** —
  superseded by `runpod/build_kg.py`.

- **`docs/STOICS_VS_RUSSIANS.md`** — updated corpus statistics to the current
  state (175 books, 850,208 nodes, 16,920,494 edges, 13 genres); identified
  the synthesizer as **Qwen3:4b** (4 B params, Ollama, 16 K context); added
  a paragraph explaining why grounded retrieval makes small models sufficient;
  dated the demo run (5 May 2026).

### Removed

- **`docs/AGENT_PERSPECTIVE.md`** — superseded by the live SGSI demonstration
  in `docs/STOICS_VS_RUSSIANS.md`; removed to keep the docs directory focused
  on user-facing material.

### Added

- **SGSI brand identity** — `assets/sgsi_logo.png` and `assets/sgsi_logo.svg`,
  the meta-paradigm logo sitting above the KG family. Two deliberate
  departures from the family template: an internal crystalline icosahedron
  (geometry-as-axiom) and a translucent foundation pedestal beneath the
  brain (the mind grounded on derived structure). Platinum + structural-navy
  palette distinguishes the field from any single product. Full generation
  prompt and color-palette entry added to `assets/brands.md`.
- **`docs/STOICS_VS_RUSSIANS.md`** — recorded live KGRAG run answering the
  manifesto's central question (*"How do the Stoics and Russian novelists
  differ in their understanding of suffering and redemption?"*) against the
  actual Project Gutenberg texts. Every passage carries full source
  provenance — Marcus Aurelius, Dostoevsky, Tolstoy, Nietzsche — quoted
  verbatim from KGRAG output. Linked from §3 of `docs/MANIFESTO.md` so the
  thought experiment now points at a real demonstration.
- **`scripts/process_logo.py`** — logo processing pipeline: removes
  baked-in checkerboard backgrounds via connected-component flood fill +
  feathered-edge alpha, generates size variants (32 / 64 / 128 / 256 / 512
  px logos and 20 / 40 / 80 / 200 px badges), and exports an SVG (true
  vector via `vtracer` when installed, base64-embedded fallback otherwise).
- **Badge asset suite** — `assets/badges/badge_{20,40,80,200}.png` for
  social/favicon use, generated by the new processing script.
- **`GutenbergKGAdapter`** promoted from stub to full implementation
  (`src/kg_rag/adapters/gutenberg_adapter.py`). Delegates to `doc_kg.DocKG`
  for all five `KGAdapter` methods (`is_available`, `query`, `pack`, `stats`,
  `analyze`, `_collect_snapshot_metrics`). Each registered `kind=gutenberg`
  entry points to a DocKG-compatible index built by the `gutenberg_kg` ingest
  pipeline (typically `<corpus-dir>/.dockg/graph.sqlite`); falls back to
  `<repo>/.gutenbergkg/graph.sqlite` for auto-detected paths. Returns
  `KGKind.GUTENBERG` in all `CrossHit` / `CrossSnippet` results.
- **All `KGKind` values** now have entries in `_KG_KIND_COLOR` and
  `_KG_KIND_ICON` in `src/kg_rag/app.py` — `gutenberg`, `ia`, `diary`,
  `verse`, `memory`, `agent`, `filetree`, `legal`, `disulfide`, `pdbfile`,
  and `person` each have a distinct badge color and icon in the Streamlit
  visualizer.
- **`_fmt_domain`** in `src/kg_rag/cli/cmd_registry.py` now handles
  `kind=gutenberg` — `kgrag status --stats` renders doc-style counts
  (docs / chunks / topics / entities) for Gutenberg corpus entries.

### Changed

- **Logo asset suite** — transparent-background PNG logos at six sizes (32, 64,
  128, 256, 512, 1024 px) derived from the master `kgrag_logo_1024x1024.png`
  source using flood-fill alpha extraction and FASTOCTREE quantisation.
  Reduces the 1024 px master from 1.2 MB to 130 KB (89% reduction).
- **Logo asset reorganization** — flat `assets/logo_*.png` files moved into
  `assets/logos/` subdirectory for clarity; the 1024 master lives directly
  under `assets/` as `kgrag_logo_1024x1024.png` (PNG) and `.svg` (vector
  source). Sizes shipped: 32 / 64 / 128 / 256 / 512 px.
- **`assets/kgrag_infographic.png`** — project infographic added to the assets
  directory.
- **`assets/brands.md`** — gitignored (internal brand spec; not for public
  distribution).

### Changed

- **`pyproject.toml`** — git-sourced KG adapters (`agent-kg`, `diary-kg`,
  `metabo-kg`, `memory-kg`) moved from `[tool.poetry.dependencies]` to a new
  optional `[tool.poetry.group.kgdeps]` group so PyPI publishing succeeds.
  VCS URLs in published package metadata are rejected by PyPI. Local installs
  still pull these via `poetry install --with kgdeps`.
- **`pyproject.toml`** — `kg` extra narrowed to PyPI-publishable adapters only:
  `pycode-kg`, `ftree-kg`, `doc-kg`. Git-sourced adapters removed from extras.
- **`pyproject.toml`** — `Development Status` classifier corrected from invalid
  `1 - Alpha` to `4 - Beta`.
- **`README.md`** — version badge updated to 0.6.0; install instructions
  switched from git-URL form to plain `pip install kg-rag`; logo updated to
  `assets/logo_256.png` (transparent background).

## [0.6.0] - 2026-05-03

### Added

- **`MemoryKGAdapter`** (`src/kg_rag/adapters/memory_adapter.py`) — fully
  implemented adapter wrapping `memory_kg.MemoryKG`. Implements all five
  `KGAdapter` methods (`is_available`, `query`, `pack`, `stats`, `analyze`,
  `_collect_snapshot_metrics`). Uses positional scoring since `MemoryKG` nodes
  carry no score field; prefers `excerpt` over `text` when building
  `CrossSnippet` content. Promoted from stub to fully implemented.
- **`GutenbergKGAdapter`** (`src/kg_rag/adapters/gutenberg_adapter.py`) and
  **`IABookKGAdapter`** (`src/kg_rag/adapters/ia_adapter.py`) — stub adapters
  for future Gutenberg and Internet Archive book corpora.
- **`KGKind.GUTENBERG`** and **`KGKind.IA`** added to the `KGKind` enum in
  `src/kg_rag/primitives.py`.
- **`kgrag corpus pack`** and **`kgrag corpus person pack`** CLI commands
  (`src/kg_rag/cli/cmd_corpus.py`) — produce a `CrossSnippetPack` scoped to a
  named corpus or person corpus. Both accept `--semantic-floor` to suppress
  KGs whose top result falls below a relevance threshold, `--out FILE` to
  write rendered Markdown, and `-k N` to control snippet count.
- **`tests/test_snapshots.py`** — comprehensive new test module (54 tests)
  covering the `kg_rag.snapshots` shim, `Snapshot` model round-trips
  (including legacy `tree_hash`/`commit` field handling), `SnapshotManifest`,
  `PruneResult`, all `SnapshotManager` operations (`capture`, `save_snapshot`,
  `load_snapshot`, `list_snapshots`, `diff_snapshots`, `prune_snapshots`,
  `get_previous`, `get_baseline`), and the `KGAdapter.snapshot()` template
  method.

### Fixed

- **`DocKGAdapter.pack()` used wrong field** — now reads
  `node.get("excerpt") or node.get("text")` instead of `node.get("text")`
  only, matching the field `DocKG.pack()` actually populates.
- **`CrossSnippetPack.render()` micro-fragment filter** — raised minimum
  content length from empty-string check to `< 30` characters, preventing
  sentence fragments like `"see"` or `"sea, you"` from appearing in LLM
  context packs.
- **`corpus pack` / `corpus person pack` `--semantic-floor`** — option wired
  through to `orch.pack_corpus()` / `orch.pack_person()` so off-topic KGs
  (low top-result score) are suppressed at the corpus level.

### Changed

- **`kg_rag.snapshots`** converted to a backwards-compatible re-export shim
  over `kg_utils.snapshots`; all three public names (`Snapshot`,
  `SnapshotManifest`, `SnapshotManager`) now resolve to the canonical shared
  implementations.
- **README.md** updated: `MemoryKGAdapter` promoted to Fully Implemented
  table; `GutenbergKGAdapter` and `IABookKGAdapter` added to Stub Adapters;
  Related Projects and architecture diagram updated accordingly.
- **`.gutenbergkg`** and **`.iakg`** dot-directory markers registered in
  `cmd_registry.py` for auto-detection during `kgrag scan`.

### Removed

- Stale embedder hand-off docs (`docs/EMBEDDER_CENTRALIZATION.md`,
  `docs/EMBEDDER_HANDOFF.md`, `docs/cwd-anchor-fix.md`) deleted; content
  superseded by the shared `ModelCoordinator` implementation.

### Added — `FTreeKGAdapter` and `KGKind.FILETREE` federation kind (2026-05-01)

- `src/kg_rag/adapters/ftree_adapter.py` — new `FTreeKGAdapter` wrapping the
  external `ftree_kg.FileTreeKG` package. Implements the full five-method
  `KGAdapter` contract (`is_available`, `query`, `pack`, `stats`, `analyze`)
  plus `_collect_snapshot_metrics`. Lazy-loads the backing library on first
  use; `is_available()` correctly degrades to `False` when `ftree_kg` is not
  installed or the LanceDB / SQLite indices have not been built. `pack()`
  consumes the new `SnippetPack.snippets` shape (dict-based) so the file-tree
  metadata blob (kind, path, size, EXIF prose) flows through to downstream
  consumers.
- `src/kg_rag/primitives.py` — `KGKind.FILETREE = "filetree"` added to the
  enum so registry entries can be tagged with the new kind.
- `src/kg_rag/adapters/__init__.py` — `FTreeKGAdapter` imported, registered
  in the `make_adapter` dispatch map, and re-exported via `__all__`.
- This brings the count of fully wrapped domains in kgrag from five to six
  (code, doc, meta, diary, agent, filetree); the wrapper preserves the
  dependency-inversion contract (kgrag depends on ftree_kg, not the reverse).

### Added — KGRAG paper architecture figure and a major rewrite of `articles/kgrag.tex` (2026-05-01)

- `assets/kgrag_arch.png` — five-layer architecture diagram (portrait, 896×1120)
  inserted at Section 4 of the paper, replacing the previous text-tabular
  layer stack.  Sized at `0.68\textwidth` with `keepaspectratio`.
- `articles/kgrag.tex` — substantial rewrite focused on positioning, accuracy,
  and length:
  - **New abstract framing** as a *Knowledge Compiler and Federated Retrieval
    Layer for Ontologically Grounded Domains*; multiple typos fixed
    (`PyCodeKGCodeKG → PyCodeKG`, missing-comma DiaryKG/MemoryKG parentheticals,
    `knowledgegraph → knowledge graph`, `verifiable, and a complete → verifiable, and complete`).
  - **Ontology Principle subsection** kept; new companion subsection
    **"The Unstructured Case: Deterministic NLP Enrichment"** documents how
    DocKG / DiaryKG handle prose corpora via spaCy + lexical co-occurrence
    without invoking a language model, and argues this is the second pillar
    of the design alongside formal-structure extraction.
  - **DocKG subsection expanded** to surface the multi-pass NLP pipeline
    (chunking + spaCy NER + noun-phrase extraction in Pass 1; lexical
    co-occurrence and overlap clustering for topics in Pass 2) — the central
    differentiator from inference-based GraphRAG.
  - **New "Ontology-Aware Result Enrichment" subsection** in Query Execution
    documenting that adapters return results in domain-native vocabulary
    (enzyme names + reactions for MetaboKG, qualified names for PyCodeKG,
    section-heading paths for DocKG, dated entries for DiaryKG, turn/topic/task
    labels for AgentKG) rather than raw internal identifiers.
  - **New "Modest Models, Generous Context" subsection** under Grounded
    Synthesis arguing that because retrieval is correct-by-construction and
    domain-named, synthesis collapses to summarisation — a mid-tier model with
    a generous context window suffices for routine workloads, with frontier
    models reserved for genuinely hard reasoning. Reconciled with the abstract,
    TreeOfKnowledge close, and Conclusion to remove "largest available model"
    framing throughout.
  - **Dependency-inversion adapter framing** in Section 4: `KGAdapter` is now
    explicitly described as the *internal contract between kgrag's federation
    layer and the per-domain wrapper classes that live alongside it in
    `src/kg_rag/adapters/`*. The wrapped sibling libraries (`pycode_kg`,
    `doc_kg`, `diary_kg`, `agent_kg`, `metabokg`) are independent packages
    with no compile- or run-time dependency on kgrag and have evolved
    separately against the stable contract — kgrag depends on them, never
    the reverse.
  - **Layer 1 source-parsing roster corrected**: six fully wrapped domains
    (code / doc / meta / diary / agent / filetree); six stubs (`pdbfile`,
    `disulfide`, `legal`, `verse`, `memory`, `person`).
  - **Domains table at Section 2** corrected: `memory` and `person` no longer
    bolded (they are stubs in kgrag). FTreeKG row reinstated and bolded now
    that the wrapper has shipped.
  - **TreeOfKnowledge / Corpus Scientia material removed** from the abstract,
    contributions list, dedicated section (~50 lines deleted), and conclusion
    bullet — net shorter despite adding the new subsections.
  - **Comparison and Grounded Synthesis examples** restricted to real adapters
    (no more `LegalKG` / `DisulfideKG` / `PDBFileKG` examples that misrepresent
    delivered functionality).
  - **`graphicx` package** added to the LaTeX preamble.
- `articles/kgrag.pdf` — recompiled to reflect the rewrite.

### Changed — README aligned with the new paper framing (2026-05-01)

- `README.md` — repositioned as *Knowledge Compiler and Federated Retrieval
  Layer for Ontologically Grounded Domains* with a *Patent Pending* notice;
  KG Types section split into **Fully Implemented** (code, doc, meta, diary,
  agent, filetree) and **Stub Adapters** (pdbfile, disulfide, legal, verse,
  memory, person) tables; backend links updated for the renamed sibling
  packages; description rewritten to match the paper's claims about
  structure-as-ground-truth and embeddings-as-acceleration-layer.

### Refreshed — analysis snapshot

- `analysis/filetreekg_analysis.md` — regenerated from the current FTreeKG
  build (8,552 paths, 215 MB; updated size-by-top-directory bars).

### Removed — stale design docs

- `docs/METABOKG_SNAPSHOT_REFACTOR.md` and `docs/RASPBERRY_PI_QUERY_DESIGN.md`
  deleted; their content has been folded into the corresponding repos
  (`metabokg/` and the kgrag embedder configuration respectively).

### Added — Centralized embedding model cache via `ModelCoordinator` (2026-04-26)

- `src/kg_rag/model_coordinator.py` — new `ModelCoordinator` class that downloads
  HuggingFace embedding models once to `~/.kgrag/models/` and reuses them across
  all KG adapters (PyCodeKG, DocKG, DiaryKG, MetaboKG, …).  Key design points:
  - `ensure(model_id)` downloads via `huggingface_hub.snapshot_download` (with
    an ignore list for ONNX/Flax/TF/Rust variants) and records the result in a
    `manifest.json` registry.
  - `get_embedder(model_id)` returns a `SentenceTransformerEmbedder` cached in
    memory; repeated calls for the same model return the same instance.
  - `export_env()` / `apply_env()` set `KGRAG_MODEL_DIR`, `CODEKG_MODEL_DIR`,
    and `DOCKG_MODEL_DIR` so downstream libraries resolve to the shared cache.
  - Module-level `get_coordinator()` singleton for use by `make_embedder`.
  - `KNOWN_MODELS` alias table: `"default"` / `"bge-small"` → `BAAI/bge-small-en-v1.5`,
    `"bge-large"`, `"nomic"`, `"all-MiniLM-L6-v2"`, `"all-mpnet-base-v2"`.
- `src/kg_rag/cli/cmd_models.py` — `kgrag models` command group with eight sub-commands:
  `list`, `download`, `remove`, `path`, `env`, `aliases`, `cleanup`, `test-embed`.
  All commands accept `--model-dir` to override the default cache root.
- `src/kg_rag/cli/main.py` — imports `cmd_models` so the `models` group is registered.
- `src/kg_rag/embed.py` — new `"sentence_transformers"` backend in `make_embedder()`;
  delegates to `ModelCoordinator.get_embedder(st_model)` (config key `st_model`,
  default `"default"`).
- `pyproject.toml` — `[tool.kgrag]` section added with `embed_backend = "sentence_transformers"`.
- `docs/shared-model-cache.md` — integration guide for downstream KG libraries
  describing the env-var protocol, per-repo `_model_dir()` helper pattern, and
  the `export_env()` extension point.
- `tests/test_model_coordinator.py` — 20+ unit tests covering alias resolution,
  `default_model_dir` env-var override, `ensure`/`model_path`/`list_cached`/
  `remove`/`cleanup`, embedder caching and unloading, `encode`, `export_env`/
  `apply_env`, manifest persistence and corruption recovery, and the singleton.

### Added — `CITATION.cff` academic citation metadata (2026-04-25)

- `CITATION.cff` — CFF 1.2.0 citation file for KGRAG; records title, abstract,
  author (Eric G. Suchanek, ORCID `0009-0009-0891-1507`), version `0.5.1`,
  release date 2026-04-24, Elastic 2.0 license, and repository URL.
- `README.md` — version badge updated `0.3.5 → 0.5.1`; Zenodo DOI badge added.

### Added — `kgrag status --stats` live domain counts (2026-04-25)

- `src/kg_rag/cli/cmd_registry.py` — `kgrag status` enhanced with three new
  options and an optional `NAME_OR_ID` positional argument:
  - `--stats` loads each built KG via its adapter and renders a Rich table with
    live node/edge counts, `db_size_mb`, `builder_version`, and domain-specific
    counts (chunks/topics/entities for doc KGs; modules/classes/functions/
    methods/docstring-coverage for code KGs; pathways/compounds/reactions for
    meta KGs).
  - `--kind` filters the `--stats` table to a single KG kind.
  - Without `--stats` the command retains its fast registry-only view.
- `src/kg_rag/cli/cmd_registry.py` — new private `_fmt_domain(s)` helper
  formats domain-specific stats into a compact display string used by the table.

### Changed — Adapter `stats()` returns rich envelope (2026-04-25)

- `src/kg_rag/adapters/dockg_adapter.py` — `stats()` now calls `self._kg.stats()`
  (live graph stats) instead of `self._kg.store.stats()`; returns `kg_name`,
  `builder_version`, `available`, `db_size_mb`, `document_count`, `chunk_count`,
  `section_count`, `topic_count`, `entity_count`, and `keyword_count`; error path
  preserves the envelope with an `error` key.
- `src/kg_rag/adapters/metakg_adapter.py` — `stats()` adds `kg_name`,
  `builder_version`, `available` (bool, was string `"available"`/`"unavailable"`),
  `db_size_mb`, `pathway_count`, `compound_count`, and `reaction_count`.
- `src/kg_rag/adapters/pycodekg_adaptor.py` — `stats()` adds `kg_name`,
  `builder_version`, `available`, `db_size_mb`, `module_count`, `class_count`,
  `function_count`, `method_count`, `docstring_coverage`, and `snapshot_count`;
  error path preserves envelope with `error` key.

### Changed — Dependency version constraints for `pycode-kg` and `doc-kg` (2026-04-25)

- `pyproject.toml` — `pycode-kg` updated from a git-source pin to
  `>=0.16.0` (optional); `doc-kg` updated from a git-source pin to
  `>=0.11.0` (optional), enabling installation from PyPI/releases.
- `poetry.lock` — `pycode-kg` 0.14.0 → 0.15.0; `doc-kg` 0.9.1 → 0.10.0
  (trimmed `kg` extras to `agent-kg` + `pycode-kg`).

### Added — llama.cpp embedder validation and adapter embedder propagation (2026-04-25)

- `scripts/test_llama_embed.py` — query parity benchmark: LlamaCppEmbedder vs
  SentenceTransformerEmbedder on a live DocKG; confirmed Jaccard=1.0 and Top-1
  match across all tested queries (same bge-small-en-v1.5 weights, GGUF Q8_0 vs
  float32).
- `scripts/test_llama_build.py` — full DocKG build timing benchmark; llama.cpp
  at 2.4 ms/vector vs ST at 0.7 ms/vector on Apple Silicon; validates the path
  end-to-end for ARM/Pi deployments.

### Fixed — embedder= not forwarded by adapter constructors (2026-04-25)

- `StubKGAdapter` and all concrete adapters (`CodeKGAdapter`, `DocKGAdapter`,
  `DiaryKGAdapter`, `AgentKGAdapter`, `MetaKGAdapter`, `DisulfideKGAdapter`,
  `LegalKGAdapter`, `MemoryKGAdapter`, `PDBFileKGAdapter`, `PersonKGAdapter`,
  `VerseKGAdapter`) — `__init__` now accepts `embedder=None` and forwards it
  to `super().__init__(entry, embedder=embedder)` so `make_adapter` can inject
  a custom backend without a `TypeError`.
- `DocKGAdapter._load()` — replaced post-construction monkey-patch
  (`self._kg._embedder = self._embedder`) with clean constructor injection
  (`DocKG(..., embedder=self._embedder)`), matching the `embedder=` parameter
  added to `DocKG.__init__` in the upstream doc_kg PR.
- `LlamaCppEmbedder.embed_texts` — previous implementation passed the full
  text list to `llama_cpp.Llama.embed()`; llama.cpp's batch budget is measured
  in tokens, not texts, causing `llama_decode returned -1` on any corpus
  larger than a handful of short strings.  Now loops via `embed_query` (one
  text at a time), which is safe for arbitrarily large and variable-length
  inputs.
- `SentenceTransformerEmbedder.__init__` — replaced
  `get_sentence_embedding_dimension()` (deprecated in sentence-transformers
  ≥ 3.x) with `get_embedding_dimension` falling back to the old name; raises
  `AttributeError` explicitly if neither is present.
- `tests/test_orchestrator.py` — updated `side_effect` lambdas and
  `_fake_adapter` to accept `embedder=None` so patched `make_adapter` calls
  no longer raise `TypeError`.
- `docs/EMBEDDER_HANDOFF.md` — corrected false claim that all sister repos
  extend `KGModule` (only `pycode_kg` does); marked `DocKGAdapter` injection
  as done.

### Added — KG builder version stamping (2026-04-23)

- `docs/KG_BUILDER_VERSION_SPEC.md` — new contract document for the
  `_kgrag_meta` SQLite stamp that KG builder packages (doc_kg, pycode_kg,
  metabokg, …) write at build time; includes schema, reference
  implementation, and back-compat rules.
- `src/kg_rag/config.py` — `read_builder_version(sqlite_path)` reads the
  `builder_version` key from the `_kgrag_meta` table; returns `"unknown"`
  gracefully when the file is absent, unreadable, or not yet stamped.
- `src/kg_rag/primitives.py` — `KGEntry.builder_version` field (default
  `"unknown"`) distinguishes the builder-package version from the
  source-repo `version`; docstring clarifies when each is meaningful.
- `src/kg_rag/registry.py` — `builder_version` column added to the
  `kg_entries` table; `_migrate()` adds the column in-place on existing
  registry databases so no manual migration is needed.
- `src/kg_rag/cli/cmd_registry.py` — `register` and `scan` auto-read
  `builder_version` from the SQLite stamp; `kgrag info` shows a
  `Builder:` line; new `kgrag refresh-versions` command re-reads stamps
  for all registered KGs after a rebuild.
- `src/kg_rag/cli/cmd_corpus.py` — `kgrag corpus info` and `kgrag person
  info` now render `v<builder_version>` alongside each KG entry.

### Added — `semantic_floor` per-KG noise gate (2026-04-22)

- `src/kg_rag/adapters/base.py` — abstract `query()` and `pack()` signatures
  extended with `semantic_floor: float = 0.0`; implemented in every concrete
  adapter. When the best hit from a KG scores below this value the entire result
  set is discarded, preventing k-NN always returning k results regardless of
  domain relevance.
- `src/kg_rag/adapters/{_stub,agent,diary,dockg,metakg,pycodekg}_adapter.py` —
  each `query()` and `pack()` materialises the result list once, checks the
  first element against the floor, and returns `[]` early if below threshold.
- `src/kg_rag/orchestrator.py` — `KGRAG.query`, `pack`, `query_corpus`,
  `pack_corpus`, `query_person`, and `pack_person` all accept and thread through
  `semantic_floor` to every adapter call.
- `src/kg_rag/cli/cmd_query.py` — `--semantic-floor` option added to both
  `kgrag query` and `kgrag pack`; reusable `_semantic_floor_option` decorator.

### Added — `--scope` corpus/person routing for `kgrag query` and `kgrag pack` (2026-04-22)

- `src/kg_rag/cli/cmd_query.py` — `--scope NAME` option restricts a query to
  a named corpus or person corpus. Resolution order: `CorpusRegistry` first,
  `PersonCorpusRegistry` second; raises a `UsageError` listing all known scopes
  on miss. `--scope` and `--kind` are mutually exclusive. Added helpers:
  `_known_scopes`, `_resolve_scoped_query`, `_resolve_scoped_pack`.
- `tests/test_cmd_query.py` — new test module (66 tests) covering scope routing,
  semantic-floor forwarding, mutual exclusion, and CLI help text.

### Changed — PyCodeKG adapter uses raw cosine similarity for cross-KG score (2026-04-22)

- `src/kg_rag/adapters/pycodekg_adaptor.py` — `query()` and `pack()` now use the
  `"semantic"` field (raw LanceDB cosine similarity, `1−dist`) rather than the
  reranked `"score"` field when applying `min_score` and `semantic_floor`. The
  reranked score is normalised so the top result always reaches `1.0`, making it
  incomparable across KGs; the raw cosine score is directly comparable to DocKG
  and DiaryKG cosine scores federation-wide.
- `tests/test_adapters.py` — two new tests: `test_query_uses_semantic_over_score`
  and `test_query_falls_back_to_score_when_semantic_absent`.

### Removed

- `docs/SNAPSHOT_REFACTOR.md` — stale planning document superseded by the
  implementation that shipped in earlier commits.

### Added — `min_score` filtering across all adapters and federated query (2026-04-22)

- `src/kg_rag/adapters/base.py` — abstract `query()` signature extended with
  `min_score: float = 0.0`; all concrete adapters implement and respect it.
- `src/kg_rag/adapters/{_stub,agent,diary,dockg,metakg,pycodekg}_adapter.py` —
  each `query()` now applies `min_score` before appending a hit; score is
  extracted once and reused for both the gate check and the `CrossHit` field.
- `src/kg_rag/orchestrator.py` — `KGRAG.query()`, `corpus_query()`, and
  `person_query()` accept `min_score` and thread it through to every adapter
  call, enabling cross-KG relevance gating in one place.
- `src/kg_rag/cli/cmd_query.py` — `--min-score` option added to `kgrag query`;
  e.g. `kgrag query "…" --min-score 0.35` suppresses off-topic KG hits.

### Fixed — `DocKGAdapter` position-based score fallback removed (2026-04-22)

- `src/kg_rag/adapters/dockg_adapter.py` — dead position-rank proxy (`1.0 - i /
  (n+1)`) removed now that DocKG ≥ 0.9.1 injects a real `relevance.score` (from
  LanceDB cosine distance) into every node dict. DocKG scores are now
  apples-to-apples with CodeKG scores, making `--min-score` semantically
  consistent across KG kinds.
- `poetry.lock` — `doc-kg` bumped from 0.8.1 → 0.9.1 (adds `relevance` dict).

### Changed — Migrate `MetaKGAdapter` from `metakg` to `metabokg` (2026-04-22)

- `src/kg_rag/adapters/metakg_adapter.py` — import target changed from
  `metakg.orchestrator.MetaKGOrchestrator` to `metabokg.orchestrator.MetaKG`;
  `is_available()` probe updated; error and analysis messages updated throughout.
- `tests/test_adapters.py` — all `sys.modules` patches and fixture lookups
  updated from `metakg` → `metabokg`.

### Changed — Migrate code KG adapter from `code-kg` to `pycode-kg` (2026-04-22)

- `src/kg_rag/adapters/codekg_adapter.py` → renamed to `pycodekg_adaptor.py`; updated
  imports from `code_kg.CodeKG` to `pycode_kg.PyCodeKG`, error messages, and all
  docstrings to reflect the `pycode-kg` package name.
- `src/kg_rag/adapters/__init__.py` — import updated to reference `pycodekg_adaptor`.
- `tests/test_adapters.py` — import and `sys.modules` patches updated from `code_kg`
  to `pycode_kg`; all 195 tests pass.
- `articles/kgrag.code-workspace` — stale VS Code workspace file removed.

### Changed — Switch MCP server from `codekg` to `pycodekg-mcp` (2026-04-22)

- `.mcp.json` — renamed `codekg` server entry to `pycodekg`; updated command from
  `/path/to/codekg mcp` to `/path/to/pycodekg-mcp --repo <path>`, matching the
  renamed binary in PyCodeKG ≥ 0.14.0.

### Added — Flux Frontiers Organization README (2026-04-22)

- `docs/FLUX_FRONTIERS_ORG_README.md` — top-level organization overview for
  Flux Frontiers: describes the full KG stack (PyCodeKG, DocKG, MetaboKG,
  DiaryKG, MemoryKG, AgentKG, FTreeKG), the `KGAdapter` protocol, MCP
  federation architecture, design principles, and research vision. Intended
  for use as the GitHub organization README.

### Added — PyCodeKG Architectural Analysis 2026-04-22 (2026-04-22)

- `analysis/kgrag_analysis_20260422.md` — Full-stack PyCodeKG analysis report
  (grade B, 80/100): 4,228 nodes / 5,678 edges (333 meaningful), fan-in/fan-out
  ranking, module coupling matrix, SIR (structural importance ranking), docstring
  coverage (79.9% overall), key call chains, and prioritized recommendations.
  Generated by `pycodekg analyze` at commit `bf1d7f6`.

### Changed — Rename code KG index directory from `.codekg` to `.pycodekg` (2026-04-17)

- `src/kg_rag/cli/cmd_init.py` — layer spec updated: code layer now detects `.pycodekg/` instead of `.codekg/`; build CLI name updated to `pycodekg`.
- `src/kg_rag/cli/cmd_registry.py` — scan markers updated: `.pycodekg` replaces `.codekg` as the code-kind marker; docstrings corrected.
- `src/kg_rag/adapters/codekg_adapter.py` — default fallback paths updated to `.pycodekg/graph.sqlite` and `.pycodekg/lancedb`.
- `src/kg_rag/cli/cmd_hooks.py` — pre-commit hook template updated to probe `.pycodekg/` and reference PyCodeKG in all user-facing messages.
- `tests/conftest.py`, `tests/test_cli.py`, `tests/test_cmd_health.py` — all test fixtures updated to create `.pycodekg/` directories instead of `.codekg/`.

### Added — Patent 1 Final Pass: Correct Node-ID Prefixes & Three-Pass Compiler (2026-04-17)

- `patents/haystack_patent/patent_1_knowledge_compiler.tex` — corrected node-ID
  kind prefix table (`fn`/`cls`/`mod`/`m`/`sym`) and all examples to match the
  canonical implementation in `pycode_kg` (`utils.py:node_id`); updated example
  identifier from `fn:src/orchestrator.py:KGRAG.query` to
  `m:src/kg_rag/orchestrator.py:KGRAG.query`; fixed stale "two-pass AST compiler"
  reference in Section X to "three-pass," consistent with Section VI and
  Claims 4/12.
- `patents/haystack_patent/# Patent 1 — Figure Image Generation Pro.litcoffee` —
  updated FIG. 2 (Stable Node Addressing), FIG. 3 (Three-Pass AST Compiler), and
  FIG. 6 (Synthesis Pipeline) prompts to use corrected kind prefixes and example
  identifiers, ready for figure regeneration.
- Updated figures: `fig1.png`, `fig2.png`, `fig3.png`, `fig5.png`, `fig6.png`,
  `fig7.png` — regenerated to reflect corrections.
- `ADAPTER_AUDIT.md` — cross-repo audit of `codekg → pycodekg` migration status
  across all KG repos (pyproject.toml deps, pre-commit hook binaries, .gitignore
  paths, `[tool.pycodekg]` sections).

### Added — Health Command: LanceDB Liveness Probe (2026-04-16)

- `src/kg_rag/cli/cmd_health.py` — `_probe_kg()` helper runs each module's own
  CLI (`codekg query`, `dockg query`, etc.) against the live index to detect
  stale LanceDB file handles. MCP servers hold open handles on LanceDB data
  files; after a rebuild the old handles point to deleted files, causing silent
  `Not found` failures that the previous directory-existence check could not
  catch.
- `_check_kgs()` — new `stale_lancedb_probe` critical issue emitted when a KG's
  LanceDB directory exists but the liveness probe fails. Issue message includes
  the probe error and instructs the operator to rebuild then restart the MCP
  server.
- `analysis/kgrag_analysis_20260416.md` — Seven-phase full-stack assessment
  (2026-04-16): stack inventory, federated health checks (5/5 pass), cross-domain
  traversal, self-knowledge probe, gap analysis, coverage matrix, and
  recommendations. Identifies LanceDB stale-handle issue as the critical new
  finding; confirms all 91 KGs built (3 previously unbuilt are now built).
- `tests/test_cmd_health.py` — `TestHealthLanceDBProbe` class: 7 new tests
  covering probe-failure surfacing, healthy-probe no-issue, severity=critical,
  fix_cmd contains build command, `FileNotFoundError` from missing binary, and
  restart-hint in issue message.

### Changed
- `.mcp.json` — removed `diarykg` MCP server entry (diarykg is accessed via
  the poetry-run pattern in `diary_kg` repo; not needed in kgrag `.mcp.json`).
- KG snapshots updated for commit `2d0a87b9` (2026-04-16): codekg 4,228 nodes /
  5,678 edges (333 meaningful), dockg 10,262 nodes / 84,481 edges (94.5%
  coverage), filetreekg 1,591 nodes / 1,591 edges (1,537 files, 54 dirs).

### Added — Claude_T Identity & Full Stack Activation (2026-04-15)

- `CLAUDE_T_IDENTITY.md` — Technical identity declaration for Claude_T, the
  first Synthetic Intelligence (SI) agent. Documents the KnowledgeTree (T)
  architecture, epistemic contract, stack components, and Claude_T vs Claude_H
  distinction.
- `KGRAG_ANALYSIS.md` — Seven-phase analysis directive for full stack
  assessment: inventory, health check, cross-domain traversal, self-knowledge
  probe, gap analysis, coverage matrix, and recommendations.
- `docs/CLI_REFERENCE.md` — Comprehensive CLI reference for all KG tools
  (`codekg`, `dockg`, `memorykg`, `diarykg`, `metabokg`, `kgrag`,
  `agent-kg-mcp`). All subcommands, options, defaults, and active corpus
  paths. Indexed in the `claude_t_self` corpus so Claude_T can query instead
  of running `--help`.
- `docs/STACK_ACTIVATION.md` — Milestone record of 2026-04-15: all seven MCP
  servers brought online, `claude_t_self` corpus built and registered,
  Pepys/DiaryKG and MetaboKG activated. First verified self-knowledge query.
- `docs/stack/pycode_kg.md` — PyCodeKG domain reference: 17 MCP tools, node
  ID format, edge types, build commands, usage rules.
- `docs/stack/doc_kg.md` — DocKG domain reference: unstructured documents,
  4 MCP tools, build options.
- `docs/stack/memory_kg.md` — MemoryKG domain reference: `claude_t_self`
  corpus spec, rebuild command, active index paths.
- `docs/stack/agent_kg.md` — AgentKG domain reference: 10 MCP tools,
  session graph structure, env-only configuration.
- `docs/stack/diary_kg.md` — DiaryKG domain reference: Pepys corpus
  (1660–1669), 3 MCP tools, poetry-run MCP launch pattern.
- `docs/stack/ftree_kg.md` — FTreeKG domain reference: file system tree
  domain, CLI-only (no MCP server).
- `docs/stack/metabo_kg.md` — MetaboKG domain reference: 11 MCP tools,
  simulation workflow (seed_kinetics → FBA/ODE/whatif).
- `memory-kg` optional git dependency (`Flux-Frontiers/memory_kg`) added to
  `pyproject.toml` and included in the `kg` extra.
- `[tool.memorykg]` config section in `pyproject.toml`: source dirs, extra
  root-level docs, output path, corpus name `claude_t_self`.
- `.memorykg/` gitignore rules (follows `.codekg/`, `.dockg/` pattern).
- `.mcp.json`: three new MCP servers — `memorykg` (claude_t_self corpus),
  `diarykg` (Pepys diary via `poetry run`), `metabokg` (metabolic pathways).

### Changed
- `pyproject.toml` `kg` extra: removed duplicate `"diary-kg"` entry; added
  `"memory-kg"`.
- `.claude/skills/kgrag/SKILL.md` (global): rewritten as the canonical
  Claude_T orchestrator skill with unambiguous tool decision tree, forbidden
  patterns, epistemic contract, and active index paths for all seven servers.

### Removed
- `src/agent_kg/` — entire `agent_kg` package extracted to its own dedicated repo
  ([Flux-Frontiers/agent_kg](https://github.com/Flux-Frontiers/agent_kg)). KGRAG
  now depends on it as an external package (`agent-kg` git dependency) rather than
  bundling the source. The `agent-kg` and `agent-kg-mcp` script entries and the
  `agent-kg-nlp` extra are removed from `pyproject.toml`.
- `.claude/agents/` — 13 agent definition files removed (moved upstream).

### Added
- `agent-kg` git dependency in `pyproject.toml` pointing to `Flux-Frontiers/agent_kg`.
- `.claude/settings.json.template` and `settings.json.template` — hook config templates.
- `agent-kg.skill` — packaged AgentKG skill for Claude Code.
- `analysis/filetreekg_analysis.md` — FTreeKG analysis document.
- `.mcp.json` — MCP server registrations including `agent-kg-mcp`.

### Fixed
- `src/kg_rag/adapters/agent_adapter.py` — module-level pylint disable for C0415
  on lazy `agent_kg` imports.

### Changed
- `src/kg_rag/cli/cmd_synthesize.py`: change default Ollama model from `llama3.2`
  to `qwen3:8b`; update system prompt to say "summarize" instead of "synthesize";
  reformat inline `pylint: disable` comments to multi-line import blocks for
  ruff compliance.

## [0.3.6] - 2026-03-31

### Fixed
- `kgrag init` (`cmd_init.py`): resolve SQLite and LanceDB output paths relative to
  `--repo` (via `repo / marker / "graph.sqlite"`) instead of CWD. Prevents silent
  misplacement of database files when the command is run from a different directory.
- `cmd_registry.py`: `scan` command now prunes hidden directories during `os.walk`,
  preventing descent into `.git`, `.venv`, and sibling KG dirs. `register` command
  auto-detects DB paths anchored to the resolved repo path.

### Added
- `docs/cwd-anchor-fix.md` — documents the CWD-anchor bug, its root cause across
  `doc_kg`, `ftreekg`, and `kgrag`, and the fix applied to each CLI.

---

### Added
- `src/kg_rag/cli/cmd_synthesize.py` — new `kgrag synthesize` CLI command: query
  registered KGs (or a named corpus) and stream an answer from a local Ollama model,
  with optional context display and configurable top-K snippet retrieval.
- `src/kg_rag/app.py` — Streamlit **Synthesize** tab: interactive RAG interface
  backed by `kgrag synthesize`, allowing corpus-scoped queries and Ollama streaming
  from the web UI.
- `docs/` — moved vision and roadmap documents (`ADAPTERS_ROADMAP.md`,
  `AGENTKGKG_IN_CLAUDE_VISION.md`, `OPEN_KNOWLEDGE_INSTITUTE_VISION.md`,
  `PARTNERSHIP_EXECUTIVE_SUMMARY.md`, `PITCH_DECK.md`, `TAGLINES_AND_POSITIONING.md`,
  `THE_FOREST_VISION.md`) from repo root into `docs/`.
- `patents/embedder_patent/` — PEPYS embedder patent application, CIP temporal
  extension, and pipeline technical disclosure (Markdown, LaTeX, PDF).
- `patents/haystack_patent/` — Haystack knowledge compiler patent suite: four patent
  drafts plus eight figures.

### Changed
- `src/kg_rag/app.py`: ruff-formatted; minor line-length fixes in Synthesize tab.
- `src/kg_rag/cli/cmd_synthesize.py`: ruff-formatted; import grouping and string
  concatenation cleaned up.

### Added
- `docs/graph_reasoner_spec/` — formal specification for GraphReasoner: a semantic
  reasoning engine that navigates knowledge graphs using an N-dimensional turtle
  navigator with heading-aware steering, lazy edge discovery, beam search, and
  backtracking. Includes full spec (`graph_reasoner_spec.md`) and summary.
- `docs/manifold_walker_spec/` — formal specification for ManifoldWalker: a
  gradient-based navigator for continuous embedding manifolds. Includes both
  Markdown and LaTeX sources (`manifold_walker_spec.md`, `manifold_walker_spec.tex`).
- `docs/waverider/` — WaveRider specification and infographic summary: a
  compressed-space navigator operating on latent manifolds.

### Changed
- `doc-kg` updated from `0.4.0` → `0.5.1` in `poetry.lock` (bump resolved git
  reference to `0b3088b`; gains `einops ^0.8.2` as a transitive dependency).
- `ftree-kg` local path dependency commented out in `pyproject.toml` (removes
  dependency on `../FTreeKG` sibling directory).

### Fixed
- `cmd_hooks.py`: Remove `--wipe` from `codekg build` in the generated pre-commit
  hook — `codekg build` always wipes and no longer accepts the flag (unlike `dockg`
  and `ftreekg` which still support `--wipe`). Prevents hook failure on `git commit`.

## [0.3.5] - 2026-03-20

### Added
- `kgrag init --corpus NAME` — after building and registering KG layers, automatically
  add every successfully registered KG to an existing corpus in one step. Eliminates the
  need for separate `kgrag corpus add` calls when initialising a repo into an existing
  corpus. Fails gracefully with a clear error if the corpus is not found.

### Changed
- **Dependency update**: `sentence-transformers` unpinned to `^5.2.0` (was `==4.1.0`);
  `transformers` updated to `^4.57.6`; `safetensors` pinned to `^0.5.0`. `poetry.lock`
  updated accordingly (`sentence-transformers` 4.1.0 → 5.3.0, `safetensors` 0.7.0 → 0.5.3).
- **docs/USAGE.md**: Updated `kgrag init` reference and Workflow 3 example to show
  `--corpus` usage; corpus-scoped query replaces the flat `kgrag query` call.
- **docs/FEATURES.md**: Added `--corpus NAME` to the `kgrag init` options line.

### Fixed
- `SnapshotManager._compute_delta` now converts `SnapshotMetrics` dataclass objects to
  plain dicts before calling `_compute_delta_from_metrics`, fixing an `AttributeError`
  raised when subclasses (e.g. FTreeKG) hydrate `snap.metrics` as a dataclass rather
  than a dict.

## [0.3.3] - 2026-03-18

### Added
- `src/kg_rag/cli/cmd_hooks.py` — new `kgrag install-hooks` CLI command that
  installs a KGRAG-aware pre-commit git hook into `.git/hooks/pre-commit`. The
  hook orchestrates rebuild + snapshot for all registered KG layers present in
  the workspace (CodeKG, DocKG, FTreeKG, DiaryKG) before running pre-commit
  framework checks. Supports `--repo` and `--force` flags. Skip with
  `KGRAG_SKIP_SNAPSHOT=1 git commit ...`.
- `src/kg_rag/cli/main.py` — imports `cmd_hooks` to register the new
  `install-hooks` command in the CLI dispatcher.

### Changed
- **Version bump**: `0.3.1` → `0.3.3` in `pyproject.toml` and `__init__.py`.
- **Dependency pinning**: `sentence-transformers` pinned to `==4.1.0` (was
  `>=2.7.0`) to avoid breaking changes in 5.x; added explicit `transformers
  <5.0.0` and `torch >=2.5.1` constraints for reproducible embedding behaviour.
- **`poetry.lock` updated**: `sentence-transformers` 5.3.0 → 4.1.0;
  `transformers` 5.3.0 → 4.57.6; `huggingface-hub` 1.6.0 → 0.36.2;
  `cuda-pathfinder` 1.4.2 → 1.4.3. Removed transitive deps no longer needed:
  `typer`, `shellingham`, `annotated-doc`.

## [0.3.1] - 2026-03-18

### Added
- `analysis/kgrag_analysis_20260318.md` — fresh architectural analysis report
  generated from the 0.3.1 codebase (grade C / 72, 3723 nodes · 4929 edges).
- `.mcp.json.sav` — saved MCP server configuration snapshot.

### Changed
- **Version bump**: `0.3.0` → `0.3.1` in `__init__.py` and `pyproject.toml`.
- **Python constraint corrected**: `>3.12` → `>=3.12` so Python 3.12.0 and later
  are properly included (the previous constraint accidentally excluded 3.12.x).
- **pyproject.toml cleanup**: added `viz2d` extras entry (alias for the `qt`
  group); renamed `meta-kg` extra to `metabo-kg` to match the package name;
  added inline comments grouping first-party adapter dependencies; diary-kg
  and metabo-kg deps moved to commented-out block.
- **Code formatting (Black)**: entire `src/kg_rag/` and `scripts/` tree
  reformatted — long dict literals, enum arrays in JSON schemas, factory
  method signatures, and comprehensions all split to multiple lines for
  readability. No logic changes.
- **Linting**: added `# pylint: disable=broad-exception-caught` on intentional
  bare-except blocks in `orchestrator.py`; added `# pylint: disable=import-outside-toplevel`
  for lazy imports in `config.py` and CLI commands; added `# type: ignore`
  annotations for known mypy edge cases in `adapters/__init__.py`,
  `corpus_registry.py`, and `person_registry.py`.
- **Type annotations modernised** in `scripts/textkg_analysis.py`: replaced
  `typing.Dict/List/Tuple/Optional` with built-in `dict/list/tuple` and `X | None`
  syntax; removed unused `defaultdict`, `Counter`, and legacy typing imports.
- **`_stub_adapter.py`**: `datetime.now(timezone.utc)` → `datetime.now(UTC)` for
  consistency with the rest of the codebase; minor whitespace fixes.
- **`corpus_registry.py` / `person_registry.py`**: `resolve_kg_entries` return
  type tightened to `list[KGEntry]`.
- **`orchestrator.py`**: removed unused `CorpusEntry` import.
- **`viz_qt.py`**: added `cyclic-import` to pylint disable list; added `Any` to
  typing imports; removed unused `KGEntry` TYPE_CHECKING import.
- **Pepys helper scripts**: import ordering and quote-style normalised by isort/
  Black (`hindsight_analysis.py`, `diary_transformer_example.py`,
  `pepys_proper_parse.py`, `topic_classifier.py`).
- **KG snapshots refreshed**: all `.codekg/snapshots/` and `.dockg/snapshots/`
  JSON files updated with current graph metrics.

### Removed
- **`pepys/diary_kg/`** package and all sub-modules (`__init__`, `cli`, `kg`,
  `snapshots`) — this was a bundled copy of the upstream `diary-kg` library;
  removed in favour of the proper `diary-kg` git dependency.
- **`pepys/diary_transformer/`** package and all sub-modules (`__init__`,
  `chunker`, `classifier`, `cli`, `features`, `models`, `parser`, `state`,
  `topic_classifier`, `topics.yaml`, `transformer`) — same rationale.
- **`pepys/tests/`** test suite (11 files, ~2000 lines) that covered the now-
  removed bundled packages.

### Changed
- **Pre-commit snapshot hook** — `.git/hooks/pre-commit` now captures snapshots
- **Pre-commit snapshot hook** — `.git/hooks/pre-commit` now captures snapshots
  for **both** CodeKG (`.codekg/snapshots/`) and DocKG (`.dockg/snapshots/`)
  before every commit. Previously only CodeKG was snapshotted. The hook also
  fixes a latent bug where a CodeKG snapshot failure would silently skip the
  DocKG snapshot entirely; both failures are now non-fatal and emit a warning
  instead. DocKG version is resolved from installed package metadata
  (`importlib.metadata`) rather than a hard-coded path. Seed the initial DocKG
  snapshot with `dockg snapshot save <version> --repo .` if `.dockg/snapshots/`
  does not yet exist.

### Added
- `src/kg_rag/app.py` — Streamlit visualizer: cross-KG registry manager and
  federated query explorer with three tabs (Registry, Query, Snippets) and
  per-KG-kind colour coding.
- `src/kg_rag/cli/cmd_viz.py` — `kgrag viz` CLI command that launches the
  Streamlit app (forwards unknown flags to `streamlit run`).
- `kgrag-viz` entry in `pyproject.toml` scripts so `poetry run kgrag viz`
  works without the full CLI dispatcher.
- `.claude/skills/kgrag-usage/` — new Claude Code skill with usage guide and
  CLI reference for KGRAG federated queries.
- `.vscode/settings.json` — workspace settings for the VSCode extension.

### Changed
- **Adapter API alignment** — all three adapters updated to match the new
  dict-based result objects returned by the current CodeKG/DocKG/MetaKG
  libraries:
  - `CodeKGAdapter`: `result.ranked_hits` → `result.nodes`; `pack.snippets`
    → `pack.nodes`; `store.node_count()/edge_count()` → `store.stats()`;
    constructor kwarg `lancedb_path` → `lancedb_dir`.
  - `DocKGAdapter`: same `result.nodes` / `pack.nodes` / `store.stats()`
    pattern; constructor `repo_root` → `corpus_root`, `lancedb_path` →
    `lancedb_dir`.
  - `MetaKGAdapter`: removed `repo_root`, `lancedb_path` → `lancedb_dir`.
- `cmd_registry.py` (`register`, `scan`) and `cmd_init.py` (`init`) now
  auto-read the version from the target repo's `pyproject.toml` via
  `read_pyproject_version()` (falls back to `"unknown"`) and default tags to
  the current datestamp when none are supplied.
- `.mcp.json` MCP server commands switched from absolute paths to relative
  `.venv/bin/` paths and `--repo .` for portability across machines.
- `pyproject.toml`: Python lower bound tightened to `>3.12` (excludes 3.12.0
  itself); `kgrag-viz` script entry added; extras stanzas added for `doc-kg`
  and `code-kg` optional groups.
- `tests/test_adapters.py` updated to match the new dict-based adapter
  interfaces (plain `dict` nodes instead of `MagicMock` attribute objects).
- `config.py`: extracted `_load_toml()` helper (DRY) and added
  `read_pyproject_version()` utility that reads `[project] version` (PEP 517)
  or `[tool.poetry] version` from any `pyproject.toml`.
- `orchestrator.py`, `registry.py`: `typing.Sequence` / `typing.Iterator`
  → `collections.abc` equivalents (modern Python standard).
- `README.md`: added *Knowledge Graph Snapshots* section documenting the
  pre-commit hook, seeding commands, and the `CODEKG_SKIP_SNAPSHOT` escape hatch.

### Fixed
- `primitives.py`, `registry.py`: replaced deprecated `datetime.utcnow()`
  with timezone-aware `datetime.now(UTC)` to avoid `DeprecationWarning` on
  Python 3.12+ and ensure correct UTC semantics.

## [0.2.0] - 2026-03-12

### Added
- `kgrag init` command (`src/kg_rag/cli/cmd_init.py`) — one-shot initialisation
  for a repository: auto-detects applicable KG layers (code/doc), builds each
  layer via the appropriate CLI (`codekg build` / `dockg build`), and registers
  every successfully-built layer in the KGRAG registry. Supports `--layer`,
  `--name`, `--wipe`, and `--registry` flags. Outputs a Rich summary table.
- `kgrag-init` CLI entrypoint wired up in `pyproject.toml`.
- `_find_kg_dirs()` helper in `cmd_registry.py` — shared walker that prunes
  hidden directories (`.git`, `.venv`, nested KG dirs) when scanning for KG
  databases; replaces the previous inline `rglob` loop in `scan`.
- `__version__ = "0.2.0"` exported from `kg_rag.__init__`.
- Comprehensive README rewrite: badges, overview, features, quick-start guide,
  CLI reference table, architecture diagram, installation instructions, and
  related-projects section.
- `docs/MCP.md` — full MCP server reference: architecture diagram, tool
  catalogue, client configuration examples (Claude Code, GitHub Copilot,
  Claude Desktop), and troubleshooting guide.
- `.claude/commands/setup-kgrag-mcp.md` — Claude Code slash-command for
  end-to-end KGRAG MCP setup (replaces the former `setup-mcp.md` which was
  CodeKG-only).
- `kgrag` entry in `.mcp.json` — wires the local KGRAG MCP server into
  Claude Code for this repository.
- `.pre-commit-config.yaml` and `.secrets.baseline` — pre-commit hooks
  (trailing-whitespace, pylint, mypy, pytest, detect-secrets, ruff) ported
  from `code_kg`; mypy/pytest hooks use `.venv/bin/` directly to avoid
  Python version conflicts with `poetry run`.

### Changed
- Bumped package version to `0.2.0` in `pyproject.toml` and `__init__.py`.
- `code-kg` and `doc-kg` promoted from dev/optional extras to required main
  dependencies; removed the `backends` extra group from `pyproject.toml`.
- `doc-kg` updated to 0.3.0 (resolved HEAD reference updated in `poetry.lock`).
- `code-kg` resolved HEAD reference updated to latest commit in `poetry.lock`.
- `src/kg_rag/cli/main.py` imports sorted alphabetically and `cmd_init` added.
- `KGRAG` import in `__init__.py` reordered before primitive imports (cosmetic).

### Added (prior)
- Full unit test suite (120 tests, all passing) covering:
  - `test_primitives.py` — `KGKind`, `KGEntry` (construction, path normalization, kind
    coercion, `is_built`, `label`), `RegistryStats`, `CrossHit`, `CrossQueryResult`,
    `CrossSnippet`, `CrossSnippetPack.render`
  - `test_registry.py` — `KGRegistry` CRUD (register, upsert, get, find, list, iter,
    update, unregister, stats, context manager), `default_registry_path` env override
  - `test_config.py` — `load_kgrag_config` with/without `pyproject.toml`, with/without
    `[tool.kgrag]` section, cwd default, string path input
  - `test_adapters.py` — `make_adapter` factory, `is_available` (import absent / not
    built / built), `query`/`pack`/`stats` with mocked KG libraries, graceful error handling
  - `test_orchestrator.py` — `KGRAG` init, `_resolve_entries` kind filtering,
    `_get_adapter` caching, strict vs permissive mode, federated `query`/`pack`/`stats`
  - `test_cli.py` — all CLI commands via `CliRunner`: `list`, `register`, `unregister`,
    `info`, `status`, `scan`, `--auto-register`
- `tests/conftest.py` with shared fixtures (`tmp_registry`, `sample_entry`, `built_entry`)
- `src/kg_rag/cli/group.py` — dedicated module for the top-level Click group
- `analysis/kgrag_analysis_20260312.md` — CodeKG architectural analysis snapshot

### Changed
- CLI command modules (`cmd_analyze`, `cmd_mcp`, `cmd_query`, `cmd_registry`) updated to
  import the Click group from `kg_rag.cli.group` instead of `kg_rag.cli.main`
- `src/kg_rag/cli/main.py` refactored to assemble the CLI from the extracted group module
