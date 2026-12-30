[![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![License: Elastic-2.0](https://img.shields.io/badge/License-Elastic%202.0-blue.svg)](https://www.elastic.co/licensing/elastic-license)
[![Version](https://img.shields.io/badge/version-0.30.1-blue.svg)](https://github.com/Flux-Frontiers/KGRAG/releases)
[![CI](https://github.com/Flux-Frontiers/KGRAG/actions/workflows/ci.yml/badge.svg)](https://github.com/Flux-Frontiers/KGRAG/actions/workflows/ci.yml)
[![Poetry](https://img.shields.io/endpoint?url=https://python-poetry.org/badge/v0.json)](https://python-poetry.org/)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20018524-blue.svg)](https://doi.org/10.5281/zenodo.20018524)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Flux-Frontiers/KGRAG/main/assets/logos/kgrag_banner.png">
    <img src="https://raw.githubusercontent.com/Flux-Frontiers/KGRAG/main/assets/logos/kgrag_banner_paper.png" alt="KGRAG logo" width="720"/>
  </picture>
</p>

**KGRAG** -- Knowledge Compiler and Federated Retrieval Layer for Ontologically Grounded Domains

*Author: Eric G. Suchanek, PhD | Flux-Frontiers, Liberty TWP, OH*

---

## Overview

<p align="center">
  <img src="https://raw.githubusercontent.com/Flux-Frontiers/KGRAG/main/assets/kgrag_arch.png" alt="KGRAG architecture" width="720"/>
</p>

KGRAG is a **federation and orchestration layer** for structural knowledge graphs derived from heterogeneous source domains. It brings every backend in the KGRAG fleet under a **single five-method adapter protocol**: Python and TypeScript and Swift code, documents, Obsidian vaults, metabolic pathways, diaries, episodic and conversational memory, file system trees, book corpora, genealogies and a fly-brain connectome. [KG Types](#kg-types) lists them all.

KGRAG treats **derived structure as ground truth** and uses **semantic embeddings strictly as an acceleration layer** for locating entry points into that structure. All graph traversal, ranking, and snippet extraction is deterministic. When KGRAG output is passed to a language model for synthesis, the model receives verified facts with full source provenance, not approximate embeddings.

**How this differs from RAG and KG-RAG:**
RAG embeds text chunks and retrieves by approximate similarity: no structure, no provenance. KG-RAG (GraphRAG, LlamaIndex KG) uses an LLM to extract entities and edges from text: the graph is inferred, inheriting the extractor's hallucinations. KGRAG derives its graphs from **formal source structure** -- ASTs for code, parse trees for prose, reaction schemas for biochemistry -- with no language model in the pipeline. The graph is correct by construction. Embeddings are disposable; the graph is not. The retrieval layer **cannot** hallucinate.

-> [Technical paper](articles/kgrag.pdf) | [Manifesto](docs/MANIFESTO.md)

---

## What's new

**0.30.1 (2026-12-30)**

- **An empty KG is no longer shown as built.** `kgrag health` says how to build
  it, and queries skip it.
- **`kgrag health` names the right command for a TypeScript KG,** `tscodekg build`.

**0.30.0 (2026-12-27)**

- **A command whose every KG failed exits 1,** and `--json` prints valid JSON
  in each case. If one KG answers, the others are named on stderr.
- **`synthesize --corpus` and `imagine --corpus` go on past a failing KG.**
- **Tables keep bracketed text,** such as `list[str]`.
- **New extra `meta`** for metabolic pathway KGs, in `all`. `kgrag pack` now
  returns their text; it used to return nothing.
- **Minimum versions:** genealogy-kg 0.11.0. Rebuild family stores made by
  0.10.0 or earlier.

**0.29.0 (2026-12-26)**

- **The `kgrag` plugin installs in Codex,** from the same marketplace as
  Claude Code: `codex plugin add kgrag@flux-frontiers`.
- **Minimum versions:** kgmodule-utils 0.40.0.

**0.28.0 (2026-12-22)**

- **KGRAG has its own Claude Code plugin.** `/plugin install
  kgrag@flux-frontiers` serves your registry in every project and brings the
  `kgrag`, `kgrag-usage` and `new-kg-module` skills.
- **Install `kgrag` as a global tool:** `uv tool install 'kg-rag[all]'`. The
  plugin runs that copy.
- **The lock carries the current fleet releases,** including kgmodule-utils
  0.39.1 and diary-kg 0.107.0. No minimum version changed.

**0.27.0 (2026-12-19)**

- **KGRAG is the `flux-frontiers` Claude Code marketplace.** It lists eleven
  fleet plugins; add it with `/plugin marketplace add Flux-Frontiers/KGRAG`.
- **`kgrag timeline` checks its dates with the shared `check_period`.**
- **The lock carries every fleet plugin release,** including agent-kg
  0.18.0, which fixes its summarizer with anthropic 2.x.
- **Minimum versions:** kgmodule-utils 0.37.0.

**0.26.0 (2026-12-12)**

- **A diary is searched inside the dates you give.** `kgrag timeline --from
  --to` ranks only the entries of that period, so it no longer comes back
  empty because better matches lie in other years.
- **A KG that fails during a query is named, with its error,** in the CLI,
  the web app and the MCP tools. It used to be skipped without a word.
- **A pack printed to the terminal keeps its text.** `list[str]` used to
  come out as `list`. Packs written with `--out` were not affected.
- **Minimum versions:** diary-kg 0.105.0.

**0.25.0 (2026-12-10)**

- **Every KG takes the shared embedder in its constructor.** PyCodeKG,
  SwiftKG, TypeScriptKG and GenealogyKG now get it the same way as the
  other KGs, and the adapter's special case for them is gone.
- **Minimum versions:** pycode-kg 0.31.0, swift-kg 0.6.0, tscode-kg 0.9.0
  and genealogy-kg 0.9.0.

**0.24.0 (2026-12-10)**

- **Filetree, diary, memory, agent and doc KGs use the shared adapter,**
  and gutenberg follows doc. Filetree, diary and agent KGs now embed with
  the one model kgrag holds; each used to load its own.
- **Memory hits are scored by cosine similarity,** like every other kind's,
  so they no longer outrank better hits in a federated query. Agent and
  diary results carry their dates, so a `time_range` scope keeps them.
- **Minimum versions:** kgmodule-utils 0.35.0, doc-kg 0.31.0, memory-kg
  0.14.0, diary-kg 0.103.0, ftree-kg 0.21.0, agent-kg 0.17.0 and
  connectome-kg 0.11.0.

**0.23.0 (2026-12-09)**

- **One adapter for every `KGModule` KG.** pycode, connectome, genealogy,
  swift, typescript and vault share `ModuleKGAdapter`; gutenberg is the
  DocKG adapter under its own kind. `min_score` no longer drops valid hits.
- **Genealogy** adds person and family counts to `stats()`, and its
  snapshots record real counts instead of zeros.
- **Removed:** the gutenberg adapter's corpus methods and the agent
  adapter's write methods. Use `gutenkg` and agent-kg directly.

**0.22.0 (2026-12-09)**

- **A KG that cannot answer now says so.** `register`, `import` and `init`
  warn about a stub kind or a KG whose package is missing; `kgrag list`
  marks it with `!` and `kgrag health` reports it.
- **New extras** `genealogy`, `agent`, `swift` and `typescript`, all in
  `all`. The shared embedder is now kg_utils', and the model stack comes
  from `kgmodule-utils[semantic]`.
- **Fixed:** `semantic_floor` on genealogy KGs, time-scoped packs on doc
  and gutenberg KGs, and diary KGs stored outside `.diarykg/`.

**0.21.0 (2026-11-25)**

- **`kgrag rebuild-indices --exclude NAME`** skips a KG by name
  (repeatable), such as a file tree over a very large folder. Each build's
  header now shows its place in the run (`3 of 151`).

**0.20.0 (2026-11-24)**

- **`kgrag rebuild-indices`** rebuilds every registered KG with its own
  builder after an SDK change alters what the stores record. Narrow it with
  `--corpus`, `--kind` or `--name`, and preview it with `--dry-run`. Agent
  KGs and static corpora (Gutenberg, Internet Archive, connectome) are
  skipped. See [docs/USAGE.md](docs/USAGE.md#kgrag-rebuild-indices).

**0.19.2 (2026-11-23)**

- **Security: kgmodule-utils 0.30.2 is the floor** for the base install and
  `kg-rag[ingest]`. Before 0.30.2, the default oMLX synthesis backend sent
  `OPENAI_API_KEY` to the oMLX server when `VLLM_API_KEY` was unset.

**0.19.1 (2026-11-23)**

- **Security: imagewright 0.2.0 is the floor** for `kg-rag[imagine]`,
  `[imagine-local]` and `[all]`. imagewright 0.1.0 printed the OpenAI API key
  in a resolved config's repr.

**0.19.0 (2026-11-22)**

- **Images from your knowledge graphs.** `kgrag imagine` renders an image
  from a prompt, or from passages retrieved across the registered KGs and
  rewritten into a scene by a text model. Prose hits (documents, books,
  diaries) and non-prose hits (code, memory, connectomes) get different
  rewrite prompts. See [Image generation](#image-generation).
- **Four ways to render**, through
  [imagewright](https://github.com/Flux-Frontiers/imagewright): an image
  server, FLUX.2 Klein in process with no server at all, a LAN worker, or
  OpenAI. `pip install "kg-rag[imagine]"`; add `imagine-local` for in-process
  FLUX on Apple Silicon.
- **`kg_imagine` MCP tool.** The same flow for an agent: it returns the image
  to the MCP client. `kgrag-mcp` now serves 25 tools.
- **The KGRAG owl** shows what the pipeline is doing in the dashboard's
  Synthesize tab: waiting, retrieving, answering, done.
- **A new logo**, the federation fan, in the fleet's Art Techno style.

Earlier releases: [CHANGELOG.md](https://github.com/Flux-Frontiers/KGRAG/blob/main/CHANGELOG.md).

---

## KG Types

### Fully implemented

| Kind | Backend | Description |
|------|---------|-------------|
| `code` | PyCodeKG | Python codebase -- AST-extracted modules, classes, functions, call graphs |
| `doc` | DocKG | Document corpus -- Markdown/RST/text indexed by topic, section, and entity |
| `meta` | MetaboKG | Metabolic pathways -- biochemical reaction networks (KEGG, BioCyc) *(metabo-kg; `kg-rag[meta]`)* |
| `diary` | DiaryKG | Personal diary entries -- timestamped chunk graphs with temporal edges *(diary-kg; `kg-rag[diary]`)* |
| `agent` | AgentKG | Conversational memory -- Turn/Topic/Task/Summary graph (live session) *(agent-kg; `kg-rag[agent]`)* |
| `filetree` | FTreeKG | File system tree -- directory/file/module/dependency structure *(ftree-kg; `kg-rag[filetree]`)* |
| `memory` | MemoryKG | Episodic memory -- hybrid semantic + structural graph for conversation/event corpora |
| `gutenberg` | GutenbergKG | Project Gutenberg book corpus -- literature indexed by author, genre, and chapter via DocKG-compatible indices |
| `genealogy` | GenealogyKG | Genealogical records -- person/family graph with relational edges *(genealogy-kg; `kg-rag[genealogy]`)* |
| `connectome` | ConnectomeKG | Synapse-resolution connectome (FlyWire FAFB v783): neurons, cell types, neuropils and labels, searched by their descriptions *(connectome-kg; `kg-rag[connectome]`. Needs a store built with its vector index)* |
| `swift` | SwiftKG | Swift codebases -- classes, structs, protocols, extensions, methods, and their calls *(swift-kg; `kg-rag[swift]`)* |
| `typescript` | TypeScriptKG | TypeScript and JavaScript codebases -- modules, classes, functions, methods, and their calls *(tscode-kg; `kg-rag[typescript]`)* |
| `vault` | VaultKG | Obsidian-style Markdown vaults -- notes, sections, tags, and the wikilinks, embeds and typed links (`supports:: [[X]]`) their authors wrote *(vault-kg; `kg-rag[vault]`)* |

### Stub adapters (protocol boundary, backends under development)

| Kind | Backend | Description |
|------|---------|-------------|
| `pdbfile` | -- | PDB structure files -- 3D atomic coordinates and protein metadata |
| `disulfide` | -- | Disulfide bond data -- cysteine connectivity in protein structures |
| `verse` | -- | Scripture/verse -- Book -> Chapter -> Verse hierarchy and cross-references |
| `person` | -- | Personal knowledge -- biographical and relational graphs |
| `legal` | -- | Legal corpus -- statutory codes and regulations *(TBD)* |

A stub adapter answers nothing until its package exists. `kgrag register`
warns when the kind it registers cannot answer queries, `kgrag list` marks
the entry with `!`, and `kgrag health` reports it as `unservable`.
Internet Archive books are `gutenberg` KGs, served by the GutenbergKG adapter.

### Corpus abstractions

**Generic Corpus** -- A named collection of any KG instances grouped for scoped federated queries. Useful for project-level or thematic groupings (for example, `"KGRAG_repos"` combining code + doc KGs).

**Person Corpus** -- A corpus enriched with personal metadata representing an individual. Aggregates all KGs relevant to a person -- diaries, memories, documents, agent sessions, and more -- alongside structured personal data (birth year, address, email, contact info).

---

## Features

- **Document ingestion** -- `kgrag ingest` turns loose PDFs, Word documents, EPUBs, spreadsheets, slide decks and Markdown into a staged corpus, builds a KG over it, and registers the result in one command
- **Repo setup** -- `kgrag init` detects the code and doc layers a repository needs, builds them, and registers them; `kgrag scan` finds KGs already built under a directory tree; `kgrag rebuild-indices` rebuilds every registered KG with its own builder
- **Multi-domain federation** -- Query code, docs, metabolic pathways, diary entries, and conversation history simultaneously
- **Timeline queries** -- `kgrag timeline` orders federated hits by date instead of relevance, with `--from`/`--to` at any ISO precision; undated hits are counted, not dropped. A diary searches only the entries inside the dates, so a busy or distant month is not crowded out by better matches from other years
- **Answer synthesis** -- `kgrag synthesize` retrieves KG context and answers through a local Ollama server or any OpenAI-compatible one (omlx, LM Studio, vLLM)
- **Image generation** -- `kgrag imagine` renders an image from a prompt, or from passages retrieved across the registered KGs and rewritten into a scene by a text model; it renders on an image server, in process with FLUX, on a LAN worker or with OpenAI. The `kg_imagine` MCP tool does the same for an agent
- **Five-method adapter protocol** -- `is_available`, `query`, `pack`, `stats`, `analyze`; add a new domain by implementing five methods
- **Unified registry** -- Persistent SQLite-backed storage of KG locations, metadata, corpora, and person records
- **Corpus abstraction** -- Group KGs into named corpora for scoped federated queries
- **Person corpus** -- Model individuals with personal metadata and their associated KG collections
- **Hybrid querying** -- Semantic seeding via sqlite-vec (legacy LanceDB stores still readable) + structural BFS traversal
- **Context packing** -- Extract source-grounded snippets with line numbers for direct LLM ingestion
- **Portable KGs** -- `kgrag export` writes a registered KG to a `.kgrag.tar.gz` archive; `kgrag import` registers one on another machine
- **Health checks** -- `kgrag health` inspects every registered KG and corpus for common problems and suggests a fix command for each; `--fix` repairs the ones it can
- **MCP server** -- the fleet's five canonical tools across every registered KG, plus registry, corpus and person tools and `kg_imagine` (25 in all), for any MCP-compatible agent
- **CLI tooling** -- Full CRUD for KGs, corpora, and person corpora; query, pack, analyze, synthesize
- **Streamlit dashboard** -- `kgrag viz` opens Registry, Federated Query, Analysis, Snippet Pack and Synthesize tabs. In Synthesize, the KGRAG owl shows each stage as it runs: waiting, retrieving, answering, and done with the snippet and KG counts behind the answer
- **Qt viewer** -- `kgrag viz2d` draws one tile per registered KG in a split-viewport window
- **Deterministic retrieval** -- Auditable, source-grounded results; zero hallucination at the knowledge layer

---

## Quick start

`kgrag` is a command, so install it as a global tool. The Claude Code plugin
runs this copy:

```bash
uv tool install 'kg-rag[all]'
```

To use KGRAG as a library inside a project's virtualenv:

```bash
pip install kg-rag

# With Streamlit dashboard
pip install 'kg-rag[viz]'

# With the 2-D Qt viewer (kgrag viz2d)
pip install 'kg-rag[viz2d]'

# With the common adapter backends (PyCodeKG, DocKG, MemoryKG).
# DocKG also backs every GutenbergKG corpus, which queries through it.
pip install 'kg-rag[kg]'

# The other kinds have one extra each, rather than riding along with [kg].
# A KG answers only when its package is installed beside kg-rag;
# `kgrag list` marks one that cannot.
pip install 'kg-rag[diary]'
pip install 'kg-rag[filetree]'
pip install 'kg-rag[connectome]'
pip install 'kg-rag[vault]'
pip install 'kg-rag[genealogy]'
pip install 'kg-rag[meta]'
pip install 'kg-rag[agent]'
pip install 'kg-rag[swift]'
pip install 'kg-rag[typescript]'

# With multi-format document ingestion (PDF, Word, PowerPoint, Excel, EPUB, ...)
pip install 'kg-rag[ingest]'

# With image generation (kgrag imagine, kg_imagine), and with in-process
# FLUX on Apple Silicon as well
pip install 'kg-rag[imagine]'
pip install 'kg-rag[imagine,imagine-local]'

# Every extra except imagine-local
pip install 'kg-rag[all]'
```

```bash
# Ingest a folder of mixed-format documents: convert -> build -> register
kgrag ingest ~/Documents/specs --into ~/corpora/specs

# Build and register the code and doc KGs for a repository
kgrag init /path/to/my-repo

# Register a KG you built yourself
kgrag register my-code code /path/to/my-repo

# Federated query across all registered KGs
kgrag query "authentication flow"

# The same search, ordered by date
kgrag timeline "manifold work" --from 2026-04

# Snippet pack for LLM ingestion
kgrag pack "database connection setup" --out context.md

# Answer a question from KG context with a local model (Ollama by default)
kgrag synthesize "How does the registry store corpora?"

# Picture what the KGs say about a topic
kgrag imagine --query "the great fire of London"

# Check every registered KG and corpus
kgrag health

# Launch the dashboard
kgrag viz
```

-> [Full installation guide](docs/INSTALLATION.md) | [Usage guide](docs/USAGE.md) | [CLI reference](docs/CLI_REFERENCE.md)

---

## Image generation

`kgrag imagine` generates a PNG from a prompt, or from passages retrieved
across the registered KGs. It needs no `gutenberg_kg`; the image client is
the fleet's `imagewright` package.

```bash
# Render a prompt as given
kgrag imagine "a lighthouse in a storm, oil painting"

# Retrieve passages, rewrite them into a scene, render
kgrag imagine --query "the great fire of London" -o fire.png

# The same, scoped to a corpus, with PROMPT added as style notes
kgrag imagine "woodcut" --query "the great fire" --corpus diaries

# Show the passages and the rewritten prompt without rendering
kgrag imagine --query "registry schema" --kind code --context-only
```

With `--query`, the top passages (`-k`, `--kind`, `--corpus`, as in
`kgrag synthesize`) are joined, capped at 800 characters, and rewritten
into an image prompt by the text model that `SYNTH_BACKEND`,
`SYNTH_ENDPOINT` and `SYNTH_MODEL` configure. When the top passage comes
from a `doc`, `gutenberg` or `diary` KG, the rewrite uses the prompt for
historical prose; any other kind uses a prompt for code and technical
records. If the rewrite fails, the command warns and renders the raw
passages. `--no-rewrite` skips the text model, and `--context-only` prints
the passages and the rewritten prompt and exits.

The image renders in one of four ways. Without `--backend`, `--endpoint` or
`--worker`, the command takes the first that applies, in this order:
`IMAGE_BACKEND` and `IMAGE_ENDPOINT`, a server answering on
`localhost:8090` or `localhost:8091`, then in-process FLUX (with a warning)
if it is installed. If none applies, it prints the ways to fix that.

| Way | How to choose it | Needs |
|---|---|---|
| An image server | `--endpoint URL`, `IMAGE_ENDPOINT`, or found on `localhost:8090`/`8091` | A server such as `imagewright serve` |
| In-process FLUX | `--backend mflux-local`, or no server found | `kg-rag[imagine-local]`, Apple Silicon; the first run downloads the weights |
| A LAN worker | `--worker URL` | A worker that serves `op: imagine`; its secret in `HANDLER_SECRET` |
| OpenAI | `--backend openai` | `OPENAI_API_KEY`; the prompt leaves the machine and the call is billed |

`--worker` sends both the rewrite and the render to the worker and cannot
be combined with `--backend` or `--endpoint`. `--size WxH` (default
`1536x1024`), `--seed` and `--steps` set the render; OpenAI ignores
`--size`, and the worker takes no seed, so `--seed` is ignored there with a
warning. The image is written to `-o PATH`, or to
`imagine_YYYYMMDD_HHMMSS.png` in the current directory, and opened in the
default viewer unless `--no-open` is given.

Two extras arrive with this release. `kg-rag[imagine]` installs
`imagewright` and the text-model client (`kgmodule-utils[synthesis]`), and
is part of `kg-rag[all]`. `kg-rag[imagine-local]` installs `imagewright`
and `mflux` for in-process FLUX on Apple Silicon. It is not part of `all`,
so install it with the first: `pip install 'kg-rag[imagine,imagine-local]'`.
Without `imagewright`, `kgrag imagine` stops with a line naming
`pip install "kg-rag[imagine]"`; the rest of `kgrag` is unaffected. Where
an `imagewright` message names `imagewright[flux]` or `imagewright[openai]`,
the command adds a line naming `kg-rag[imagine-local]`.

### From an agent: `kg_imagine`

The MCP server's `kg_imagine` tool runs the same flow and returns the image
to the agent, encoded to fit the client's 5 MB image limit: PNG when it
fits, else JPEG, else a smaller JPEG. It takes `prompt`, `query`, `corpus`,
`kinds`, `k` (1-100, default 8), `size` (default `1536x1024`), `seed` and
`steps` (1-50). A prompt is at most 4000 characters and a query at most
2000; out-of-range arguments are rejected, not clamped.

The tool has no backend, endpoint or worker arguments. The server's
environment chooses, in the same order as the command: `IMAGE_BACKEND` and
`IMAGE_ENDPOINT`, a server on `localhost:8090` or `localhost:8091`, then
in-process FLUX. The rewrite uses the `SYNTH_*` text model from the same
environment. The server keeps one image client, so in-process FLUX loads
once per server process. Warnings, such as a failed rewrite, and the final
prompt reach the client as log messages. `kgrag-mcp` starts without the
`imagine` extra; only `kg_imagine` then fails, naming
`pip install "kg-rag[imagine]"`.

---

## MCP integration

KGRAG ships a built-in MCP server, on the fleet's shared base `kg_utils.mcp`, for any MCP-compatible agent (Claude Code, Cursor, GitHub Copilot, Claude Desktop):

```bash
kgrag mcp
```

```json
{
  "mcpServers": {
    "kgrag": {
      "command": "kgrag",
      "args": ["mcp"]
    }
  }
}
```

It answers the fleet's five canonical tools (`stats`, `query`, `pack`, `get_node`, `neighbors`) across every registered KG, with node ids of the form `<kg>::<node id>`, plus `list_kgs` and `kg_info`, 8 corpus tools, 9 person-corpus tools and `kg_imagine`: 25 in all. `kgrag mcp --manifest` prints them.

-> [Full MCP reference](docs/MCP.md)

### Claude Code and Codex plugins

This repo is the `flux-frontiers` Claude Code marketplace. Each fleet module
that ships a plugin is listed in `.claude-plugin/marketplace.json`; a plugin
brings the module's MCP server and skills, and runs the module's globally
installed tool. Today it lists `kgrag`, `pycodekg`, `dockg`, `ftreekg`,
`memorykg`, `connkg`, `tscodekg`, `swiftkg`, `vaultkg`, `diarykg`, `agentkg`,
`genkg`, `metabokg` and `gutenkg`:

```
/plugin marketplace add Flux-Frontiers/KGRAG
/plugin install kgrag@flux-frontiers
/plugin install pycodekg@flux-frontiers
```

The `kgrag` plugin serves the registry (`~/.kgrag/registry.sqlite`, or
`KGRAG_REGISTRY`), so its 25 tools answer across every registered KG from
any project. It brings the `kgrag`, `kgrag-usage` and `new-kg-module` skills,
and it needs the global tool: `uv tool install 'kg-rag[all]'`. A module's
plugin answers for the project that is open.

Turn on auto-update for the marketplace in `/plugin` to get each release.

Codex reads the same marketplace, and every plugin in it carries the Codex
files:

```bash
codex plugin marketplace add Flux-Frontiers/KGRAG
codex plugin add kgrag@flux-frontiers
codex plugin add pycodekg@flux-frontiers
```

---

## Documentation

| Document | Description |
|----------|-------------|
| [Technical Paper](articles/kgrag.pdf) | Architecture, design principles, and formal treatment |
| [Manifesto](docs/MANIFESTO.md) | The case for Structurally-Grounded Synthetic Intelligence |
| [Installation Guide](docs/INSTALLATION.md) | Prerequisites, venv setup, extras |
| [Usage Guide](docs/USAGE.md) | Workflows, patterns, and examples |
| [CLI Reference](docs/CLI_REFERENCE.md) | Complete command reference |
| [Ingestion Pipeline](docs/INGESTION.md) | Converting loose documents into a registered KG -- converters, staging, manifest |
| [MCP Reference](docs/MCP.md) | Tool reference and agent configuration |
| [Adapter Spec](docs/ADAPTER_SPEC.md) | Five-method protocol for new backends |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common issues and fixes |
| [Fleet Versions](docs/FLEET_VERSIONS.md) | Generated version & constraint state across the KG fleet |

---

## Related projects

| Project | Description |
|---------|-------------|
| [PyCodeKG](https://github.com/Flux-Frontiers/pycode_kg) | Deterministic knowledge graph for Python codebases |
| [DocKG](https://github.com/Flux-Frontiers/doc_kg) | Semantic knowledge graph for document corpora |
| [MetaboKG](https://github.com/Flux-Frontiers/metabo_kg) | Metabolic pathway knowledge graph |
| [DiaryKG](https://github.com/Flux-Frontiers/diary_kg) | Diary and personal journal corpus knowledge graph |
| [AgentKG](https://github.com/Flux-Frontiers/agent_kg) | Conversational memory knowledge graph |
| [FTreeKG](https://github.com/Flux-Frontiers/ftree_kg) | File system tree knowledge graph |
| [MemoryKG](https://github.com/Flux-Frontiers/memory_kg) | Episodic memory knowledge graph for conversation and event corpora |
| [GutenbergKG](https://github.com/Flux-Frontiers/gutenberg_kg) | Project Gutenberg book corpus knowledge graph |
| [GenealogyKG](https://github.com/Flux-Frontiers/genealogy_kg) | Genealogy knowledge graph built from GEDCOM files |
| [ConnectomeKG](https://github.com/Flux-Frontiers/connectome_kg) | Knowledge graph of the FlyWire FAFB v783 fly-brain connectome |
| [SwiftKG](https://github.com/Flux-Frontiers/swift_kg) | Knowledge graph for Swift codebases |
| [TypeScriptKG](https://github.com/Flux-Frontiers/tscode_kg) | Knowledge graph for TypeScript and JavaScript codebases |
| [VaultKG](https://github.com/Flux-Frontiers/vault_kg) | Knowledge graph of an Obsidian-style Markdown vault |
| [kgmodule-utils](https://github.com/Flux-Frontiers/KG_utils) | Shared SDK for the fleet: the `KGModule` base, MCP server base, ingestion and temporal helpers |

---

## License

[Elastic License 2.0](https://www.elastic.co/licensing/elastic-license) -- see [LICENSE](LICENSE).

Free to use, modify, and distribute. You may not offer the software as a hosted or managed service to third parties. Commercial internal use is permitted.

*The Knowledge Compiler concept and its execution are the subject of a pending U.S. provisional patent application.*

---

## Citation

If you use KGRAG in your research or project, please cite it:

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20018524-blue.svg)](https://doi.org/10.5281/zenodo.20018524)

> Suchanek, E. G. (2026). *KGRAG: Knowledge Compiler and Federated Retrieval Layer* (Version 0.30.1) [Software]. Flux-Frontiers. https://doi.org/10.5281/zenodo.20018524

```bibtex
@software{suchanek_kgrag,
  author    = {Suchanek, Eric G.},
  title     = {{KGRAG}: Knowledge Compiler and Federated Retrieval Layer},
  version   = {0.30.1},
  year      = {2026},
  publisher = {Flux-Frontiers},
  url       = {https://github.com/Flux-Frontiers/KGRAG},
  doi       = {10.5281/zenodo.20018524},
}
```

---
