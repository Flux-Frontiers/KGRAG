"""
test_adapters_real_kg.py

Adapters against real KGs built from tiny fixtures, with the real embedding
model. The mapping tests in test_adapters.py hand each adapter a node dict
someone wrote down; these hand it what the KG actually returns, which is
where the adapters had drifted:

- genealogy floored ``semantic_floor`` on the pipeline's normalized score,
  which is 1.0 for the top hit of every query, so the floor never fired;
- doc and gutenberg ``pack()`` dropped node metadata, so a time-scoped pack
  lost every snippet while the same scoped query kept its hits;
- pycode ``pack()`` scored snippets on the normalized score while ``query()``
  used the raw semantic score.

The model is not downloaded here: the tests skip unless it is already in the
local Hugging Face cache, which keeps CI off the Hub.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pytest

from kg_rag.orchestrator import KGRAG
from kg_rag.primitives import KGEntry, KGKind, QueryScope
from kg_rag.registry import KGRegistry

MODEL = "BAAI/bge-small-en-v1.5"


def _model_cached() -> bool:
    try:
        from huggingface_hub import (
            try_to_load_from_cache,  # pylint: disable=import-outside-toplevel
        )
    except ImportError:
        return False
    return isinstance(try_to_load_from_cache(MODEL, "config.json"), str)


pytestmark = pytest.mark.skipif(not _model_cached(), reason=f"{MODEL} not in the local HF cache")

#: A score no unrelated query reaches on the raw semantic scale, and that a
#: normalized top hit (always 1.0) always passes.
FLOOR = 0.9
OFF_TOPIC = "lattice quantum chromodynamics on a supercomputer"

GEDCOM = """0 HEAD
1 GEDC
2 VERS 5.5.1
2 FORM LINEAGE-LINKED
1 CHAR UTF-8
0 @I1@ INDI
1 NAME John /Hartwell/
1 SEX M
1 BIRT
2 DATE ABT 1820
2 PLAC Yorkshire, England
1 DEAT
2 DATE 7 NOV 1891
2 PLAC Cincinnati, Ohio, USA
1 OCCU Ironmonger
1 FAMS @F1@
0 @I2@ INDI
1 NAME Mary /Collins/
1 SEX F
1 BIRT
2 DATE 1824
1 DEAT
2 DATE 1899
1 FAMS @F1@
0 @F1@ FAM
1 HUSB @I1@
1 WIFE @I2@
1 MARR
2 DATE 1845
0 TRLR
"""


def _entry(name: str, kind: KGKind, repo: Path, sqlite: Path, vectors: Path) -> KGEntry:
    return KGEntry(
        name=name,
        kind=kind,
        repo_path=repo,
        venv_path=repo / ".venv",
        sqlite_path=sqlite,
        vectors_path=vectors,
    )


@pytest.fixture(scope="module")
def genealogy_kg(tmp_path_factory) -> tuple[Path, KGEntry]:
    """A real GenealogyKG over a two-person GEDCOM, registered."""
    module = pytest.importorskip("genealogy_kg.module")
    root = tmp_path_factory.mktemp("genealogy")
    (root / "family.ged").write_text(GEDCOM)
    kg = module.GenealogyKG(repo_root=root, sources=[Path("family.ged")], living_cutoff_years=100)
    kg.build(wipe=True)
    entry = _entry("family", KGKind.GENEALOGY, root, kg.db_path, kg.vectors_path)
    reg_path = root / "registry.sqlite"
    with KGRegistry(db_path=reg_path) as reg:
        reg.register(entry)
    return reg_path, entry


@pytest.fixture(scope="module")
def dated_doc_kg(tmp_path_factory) -> Path:
    """A real DocKG whose nodes carry a 1876 date, stamped the way
    gutenberg_kg's ``stamp_publication_year`` does, registered as doc and as
    gutenberg over the same store.
    """
    pytest.importorskip("doc_kg.kg")
    from doc_kg.kg import DocKG  # pylint: disable=import-outside-toplevel
    from kg_utils.temporal import temporal_metadata  # pylint: disable=import-outside-toplevel

    root = tmp_path_factory.mktemp("docs")
    (root / "river.md").write_text(
        "# The River\n\nTom and Huck rafted down the Mississippi river at night, "
        "watching the steamboats pass under the stars.\n"
    )
    (root / "fence.md").write_text(
        "# The Fence\n\nTom persuaded the other boys to whitewash the fence for him, "
        "and they paid him for the privilege.\n"
    )
    db = root / ".dockg" / "graph.sqlite"
    vectors = root / ".dockg" / "vectors.sqlite"
    DocKG(
        root,
        db_path=db,
        vectors_path=vectors,
        model=MODEL,
        enable_topics=False,
        enable_entities=False,
        enable_keywords=False,
    ).build(wipe=True, discover_similar=False)

    stamp = temporal_metadata(occurred_start="1876")
    with sqlite3.connect(db) as con:
        for node_id, raw in con.execute("SELECT id, metadata FROM nodes").fetchall():
            merged = {**(json.loads(raw) if raw else {}), **stamp}
            con.execute("UPDATE nodes SET metadata = ? WHERE id = ?", (json.dumps(merged), node_id))

    reg_path = root / "registry.sqlite"
    with KGRegistry(db_path=reg_path) as reg:
        reg.register(_entry("twain-doc", KGKind.DOC, root, db, vectors))
        reg.register(_entry("twain-gutenberg", KGKind.GUTENBERG, root, db, vectors))
    return reg_path


@pytest.fixture(scope="module")
def code_kg(tmp_path_factory) -> Path:
    """A real PyCodeKG over a two-function module, registered."""
    pytest.importorskip("pycode_kg.kg")
    from pycode_kg.kg import PyCodeKG  # pylint: disable=import-outside-toplevel

    root = tmp_path_factory.mktemp("code")
    (root / "retry.py").write_text(
        '"""Network helpers."""\n\n\n'
        "def retry_request(url, attempts=3):\n"
        '    """Retry an HTTP request with exponential backoff."""\n'
        "    return url, attempts\n\n\n"
        "def parse_header(line):\n"
        '    """Split one HTTP header line into its name and value."""\n'
        '    return line.split(":", 1)\n'
    )
    db = root / ".pycodekg" / "graph.sqlite"
    vectors = root / ".pycodekg" / "vectors.sqlite"
    PyCodeKG(root, db_path=db, vectors_path=vectors, model=MODEL).build(wipe=True)
    reg_path = root / "registry.sqlite"
    with KGRegistry(db_path=reg_path) as reg:
        reg.register(_entry("retry", KGKind.CODE, root, db, vectors))
    return reg_path


class TestCodePackScoresLikeQuery:
    def test_top_snippet_scores_the_same_as_the_top_hit(self, code_kg):
        rag = KGRAG(registry_path=code_kg)
        q = "retry a failed request with backoff"
        top_hit = rag.query(q).hits[0]
        top_snippet = max(rag.pack(q).snippets, key=lambda s: s.score)
        assert top_snippet.node_id == top_hit.node_id
        assert top_snippet.score == pytest.approx(top_hit.score)
        assert top_snippet.score < 1.0  # raw cosine, not the normalized rank


class TestSharedEmbedder:
    """The embedder kgrag shares across KGs is kg_utils.embedder's.

    conftest patches the orchestrator's ``make_embedder`` to ``None`` for the
    unit suite; this calls the real one and injects what it returns.
    """

    def test_shared_embedder_answers_like_each_kgs_own(self, dated_doc_kg):
        from kg_utils.embedder import (  # pylint: disable=import-outside-toplevel
            SentenceTransformerEmbedder,
        )

        from kg_rag.embed import make_embedder  # pylint: disable=import-outside-toplevel
        from kg_rag.model_coordinator import (  # pylint: disable=import-outside-toplevel
            ModelCoordinator,
        )

        if ModelCoordinator().model_path("default") is None:
            pytest.skip("the default model is not in ~/.kgrag/models")
        shared = make_embedder({"embed_backend": "sentence_transformers"})
        assert isinstance(shared, SentenceTransformerEmbedder)

        q = "whitewashing the fence"
        own = KGRAG(registry_path=dated_doc_kg).query(q, kinds=[KGKind.DOC]).hits
        injected = (
            KGRAG(registry_path=dated_doc_kg, embedder=shared).query(q, kinds=[KGKind.DOC]).hits
        )
        assert [h.node_id for h in injected] == [h.node_id for h in own]
        assert [h.score for h in injected] == pytest.approx([h.score for h in own], abs=1e-5)


class TestGenealogySemanticFloor:
    def test_floor_drops_an_off_topic_query(self, genealogy_kg):
        reg_path, _ = genealogy_kg
        hits = KGRAG(registry_path=reg_path).query(OFF_TOPIC, semantic_floor=FLOOR).hits
        assert hits == []

    def test_floor_keeps_an_on_topic_query(self, genealogy_kg):
        reg_path, _ = genealogy_kg
        hits = KGRAG(registry_path=reg_path).query("John Hartwell", semantic_floor=0.3).hits
        assert any("Hartwell" in h.name for h in hits)


class TestTimeScopedPackKeepsDatedSnippets:
    @pytest.mark.parametrize("kind", [KGKind.DOC, KGKind.GUTENBERG])
    def test_scoped_pack_matches_scoped_query(self, dated_doc_kg, kind):
        rag = KGRAG(registry_path=dated_doc_kg)
        scope = QueryScope(time_range=("1870", "1880"))
        hits = rag.query("rafting on the river", kinds=[kind], scope=scope).hits
        snippets = rag.pack("rafting on the river", kinds=[kind], scope=scope).snippets
        assert hits, "the dated query itself found nothing; the fixture is wrong"
        assert snippets
        assert all(s.metadata.get("occurred_start") == "1876" for s in snippets)

    @pytest.mark.parametrize("kind", [KGKind.DOC, KGKind.GUTENBERG])
    def test_out_of_range_scope_still_excludes(self, dated_doc_kg, kind):
        rag = KGRAG(registry_path=dated_doc_kg)
        scope = QueryScope(time_range=("1900", "1950"))
        assert rag.pack("rafting on the river", kinds=[kind], scope=scope).snippets == []
