# KGModule Developer Guide

Build a knowledge graph for a new domain by writing two classes.

---

## Overview

`kg_utils.pipeline.KGModule` (PyPI: `kgmodule-utils`) is the base class of the
fleet's knowledge graphs. You write an extractor that reads your sources and a
small subclass of `KGModule`. The base class supplies the SQLite graph, the
sqlite-vec index, hybrid search, snippet packing and statistics.
`kg_utils.snapshots` and `kg_utils.mcp` add snapshots and an MCP server.

```
MyExtractor(KGExtractor)      you write this: sources -> NodeSpec, EdgeSpec
        |
        v
MyKG(KGModule)                you write three short methods
  |- GraphStore               SQLite graph
  |- SemanticIndex            sqlite-vec vectors
  `- build, query, pack, stats, node, neighbors
```

There is a second, older `KGModule` in `kg_utils.module`. It is an abstract
interface with no implementation, and its constructor takes no `embedder`, so
kgrag cannot serve a KG built on it. Use `kg_utils.pipeline.KGModule`.

The `new-kg-module` skill in `.claude/skills/` writes a package from this
pattern.

---

## Quick start

```python
from collections.abc import Iterator

from kg_utils.extractor import KGExtractor
from kg_utils.pipeline import KGModule
from kg_utils.specs import EdgeSpec, NodeSpec


# Step 1: read your sources
class MyExtractor(KGExtractor):
    def node_kinds(self) -> list[str]:
        return ["document"]

    def edge_kinds(self) -> list[str]:
        return ["REFERENCES"]

    def extract(self) -> Iterator[NodeSpec | EdgeSpec]:
        for path in sorted(self.repo_path.rglob("*.txt")):
            text = path.read_text()
            rel = str(path.relative_to(self.repo_path))
            yield NodeSpec(
                node_id=f"document:{rel}:{path.stem}",
                kind="document",
                name=path.stem,
                qualname=path.stem,
                source_path=rel,
                lineno=1,
                end_lineno=len(text.splitlines()),
                docstring=text[:500],
            )


# Step 2: wire the extractor into a KGModule
class MyKG(KGModule):
    _default_dir = ".mykg"

    def make_extractor(self) -> MyExtractor:
        return MyExtractor(self.repo_root)

    def kind(self) -> str:
        return "doc"

    def analyze(self) -> str:
        return f"# MyKG Analysis\n\n{self.stats()['nodes']['total']} nodes.\n"


# Step 3: use it
with MyKG("/path/to/data") as kg:
    kg.build(wipe=True)
    result = kg.query("search term")
    pack = kg.pack("search term", context=3)
```

---

## API reference

### `KGExtractor`

```python
from kg_utils.extractor import KGExtractor
```

You must implement:

| Method | Returns | Description |
|--------|---------|-------------|
| `node_kinds()` | `list[str]` | The node kinds the extractor emits |
| `edge_kinds()` | `list[str]` | The edge relations the extractor emits |
| `extract()` | `Iterator[NodeSpec \| EdgeSpec]` | Read the sources, yield nodes and edges |

You may override:

| Method | Default | When to override |
|--------|---------|-----------------|
| `meaningful_node_kinds()` | all `node_kinds()` | To leave structural stubs out of the vector index and the coverage metric |
| `coverage_metric(nodes)` | fraction with a docstring | When another quality signal suits the domain |

### `NodeSpec`

| Field | Type | Description |
|-------|------|-------------|
| `node_id` | `str` | Stable, unique ID |
| `kind` | `str` | Domain kind (`function`, `gene`, `statute`) |
| `name` | `str` | Short name |
| `qualname` | `str` | Full name within its source |
| `source_path` | `str` | Path of the source file, relative to the root |
| `lineno`, `end_lineno` | `int \| None` | 1-based line span; `pack()` reads the snippet from it |
| `docstring` | `str` | The node's text, which is what gets embedded |
| `metadata` | `dict` | Domain data, stored as JSON |

Write `node_id` as `<kind>:<source_path>:<qualname>`, for example
`function:src/app.py:MyClass.my_method`. Keep it the same from build to build,
because snapshots compare by it.

A KG whose nodes have dates writes them to `metadata` with the keys in
`kg_utils.temporal` (`occurred_start`, `occurred_end`, `recorded_at`).
`kgrag timeline` reads those.

### `EdgeSpec`

| Field | Type | Description |
|-------|------|-------------|
| `source_id` | `str` | `node_id` of the source node |
| `target_id` | `str` | `node_id` of the target node |
| `relation` | `str` | Relation (`CALLS`, `CONTAINS`) |
| `weight` | `float` | Edge weight, default 1.0 |
| `metadata` | `dict` | Domain data |

An edge may name a node that has not been yielded yet. All nodes are written
before any edge.

### `KGModule`

```python
KGModule(
    repo_root,
    db_path=None,        # default: <repo_root>/<_default_dir>/graph.sqlite
    vectors_path=None,   # default: <repo_root>/<_default_dir>/vectors.sqlite
    *,
    model=DEFAULT_MODEL,
    table="kg_nodes",
    vector_backend="auto",
    embedder=None,
)
```

You must implement:

| Method | Returns | Description |
|--------|---------|-------------|
| `make_extractor()` | `KGExtractor` | The extractor for this module |
| `kind()` | `str` | Its kgrag kind: `"code"`, `"doc"`, `"meta"` or a new one |
| `analyze()` | `str` | A Markdown analysis report |

The base class provides:

| Method | Description |
|--------|-------------|
| `build(wipe=False)` | Extract, write the graph, embed. Returns `BuildStats` |
| `build_graph(wipe=False)`, `build_index(wipe=False)` | The two halves of `build()` |
| `sync()` | Update an existing build after the sources change |
| `query(q, k=8, hop=1, min_score=0.0, ...)` | Hybrid search. Returns `QueryResult` |
| `pack(q, k=8, hop=1, context=5, ...)` | The same, with source text. Returns `SnippetPack` |
| `stats()` | Node and edge counts, `{"kind", "nodes", "edges", ...}` |
| `node(node_id)` | One node, or `None` |
| `neighbors(node_id, rels=None, direction="both", limit=50)` | A node's edges and the nodes at their far ends |
| `callers(node_id, rel="CALLS")` | Nodes with that edge into this one |
| `close()` | Release the store; also called on leaving a `with` block |

You may override:

| Name | Use |
|------|-----|
| `_default_dir` | The directory that holds the store |
| `_kind_priority(kind)` | Order node kinds in results |
| `_post_build_hook(store)` | Work on the graph after it is written |

### Results

`query()` and `pack()` return nodes as dicts, in `result.nodes`. Each has
`id`, `kind`, `name`, `module_path`, `docstring`, `metadata` and `relevance`.
`relevance["semantic"]` is the raw cosine similarity; `relevance["score"]` is
scaled so that the best hit of every query reads 1.0. After `pack()`, a node
with source text has a `snippet` with `path`, `start`, `end` and `text`, whose
lines are numbered.
`kg_utils.contract` documents the shape and has functions that check a KG
against it.

### Snapshots and MCP

```python
from kg_utils.snapshots import SnapshotManager

manager = SnapshotManager(".mykg/snapshots", package_name="my-kg")
manager.save_snapshot(manager.capture(key="0.1.0", graph_stats_dict=kg.stats()))
```

`kg_utils.mcp.make_server` builds an MCP server with `stats`, `query`, `pack`,
`get_node` and `neighbors` from any KG that keeps the contract.

---

## Reference implementation

`PyCodeKG` (`src/pycode_kg/kg.py` in `pycode_kg`) is a `KGModule` subclass for
Python code.

---

## KGRAG Integration

kgrag federates a `KGModule` through `ModuleKGAdapter`
(`src/kg_rag/adapters/_module_adapter.py`). It builds the KG with the root
as the first positional argument and `db_path` / `vectors_path` as keywords
(the constructor contract in `kg_utils.contract`), and maps the module's
query and pack nodes to `CrossHit` and `CrossSnippet`. A new kind needs only
a subclass that names the package, the class and the kind:

```python
# In src/kg_rag/adapters/my_adapter.py
from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class MyKGAdapter(ModuleKGAdapter):
    """Adapter for MyKG.

    :param entry: KGEntry with ``kind=KGKind.MY``.
    """

    kg_kind = KGKind.MY
    module_name = "my_kg"
    class_name = "MyKG"
    dist_name = "my-kg"
```

Override a method only where the KG differs. `ConnectomeKGAdapter`
overrides `pack()` because connectome nodes have no source span, and
`GenealogyKGAdapter` adds person and family counts to `stats()`.

The adapter also passes `embedder=` to the constructor: the one embedder
kgrag holds, so a KG it serves loads no model of its own.
`kg_utils.pipeline.KGModule` takes it as of kgmodule-utils 0.35.0. A KG
with its own `__init__` must accept `embedder=None` and use it or pass it
on. Every KG kgrag serves through this adapter does, as of the
2026-12-10 releases.

See [ADAPTER_SPEC.md](ADAPTER_SPEC.md) (in the KGRAG repo) for the full adapter
contract and checklist.

---

## Checklist: New KG Module

- [ ] Implement `KGExtractor` subclass:
  - [ ] `node_kinds()` -- list your node types
  - [ ] `edge_kinds()` -- list your edge relations
  - [ ] `extract()` -- parse source, yield `NodeSpec` / `EdgeSpec`
  - [ ] `meaningful_node_kinds()` -- exclude structural stubs *(optional)*
  - [ ] `coverage_metric()` -- domain-appropriate quality signal *(optional)*
- [ ] Implement `KGModule` subclass:
  - [ ] `make_extractor()` -- return your extractor
  - [ ] `kind()` -- return KGKind string
  - [ ] `analyze()` -- Markdown analysis report
- [ ] Write tests:
  - [ ] `test_extractor.py` -- node/edge counts, schema correctness
  - [ ] `test_query.py` -- semantic and structural query results
  - [ ] `test_pack.py` -- snippet content and line numbers
  - [ ] `test_snapshots.py` -- save, list, diff round-trip
- [ ] Subclass `ModuleKGAdapter` in KGRAG (see KGRAG Integration above)
- [ ] Register in `make_adapter()` factory (`adapters/__init__.py`)
- [ ] Document in KGRAG `docs/ADAPTER_SPEC.md` KG Module Catalog table

---

*See [ADAPTER_SPEC.md](https://github.com/Flux-Frontiers/kgrag/blob/main/docs/ADAPTER_SPEC.md) for the KGRAG integration contract.*
