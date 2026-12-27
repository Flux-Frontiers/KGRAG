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
  used the raw semantic score;
- memory scored hits by rank, agent hits and diary snippets carried no dates,
  and filetree and memory snapshots counted nothing.

The model is not downloaded here: the tests skip unless it is already in the
local Hugging Face cache, which keeps CI off the Hub.
"""

from __future__ import annotations

import dataclasses
import json
import sqlite3
from datetime import UTC, datetime
from pathlib import Path

import pytest

from kg_rag.adapters import make_adapter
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

KGML = """<?xml version="1.0"?>
<pathway name="path:hsa00010" org="hsa" number="00010" title="Glycolysis">
  <entry id="1" name="cpd:C00031" type="compound"/>
  <entry id="2" name="cpd:C00668" type="compound"/>
  <entry id="3" name="hsa:3098" type="gene" reaction="rn:R00299">
    <graphics name="HK1, hexokinase"/>
  </entry>
  <reaction id="3" name="rn:R00299" type="irreversible">
    <substrate id="1" name="cpd:C00031"/>
    <product id="2" name="cpd:C00668"/>
  </reaction>
</pathway>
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


#: Longer than the 200 characters a DocKG or MemoryKG node keeps as its docstring.
WHALES = "Humpback whales sing long songs across the ocean at night. " * 6


@pytest.fixture(scope="module")
def shelved_doc_kg(tmp_path_factory) -> Path:
    """A real DocKG over two folders, with nothing recorded but the corpus root."""
    pytest.importorskip("doc_kg.kg")
    from doc_kg.kg import DocKG  # pylint: disable=import-outside-toplevel

    root = tmp_path_factory.mktemp("shelves")
    (root / "sea").mkdir()
    (root / "sky").mkdir()
    (root / "sea" / "whales.md").write_text(f"# Whales\n\n{WHALES}\n")
    (root / "sky" / "whales.md").write_text(
        "# Sky whales\n\nClouds shaped like whales drift over the hills.\n"
    )
    DocKG(
        root, model=MODEL, enable_topics=False, enable_entities=False, enable_keywords=False
    ).build(wipe=True, discover_similar=False)
    return root


@pytest.fixture(scope="module")
def metabolic_kg(tmp_path_factory) -> KGEntry:
    """A real MetaKG over a one-reaction KEGG pathway."""
    MetaKG = pytest.importorskip("metabokg").MetaKG
    root = tmp_path_factory.mktemp("metabolic")
    (root / "hsa00010.kgml").write_text(KGML)
    db, vectors = root / ".metabokg" / "hsa.sqlite", root / ".metabokg" / "vectors.sqlite"
    with MetaKG(db_path=db, vectors_path=vectors) as kg:
        kg.build(data_dir=root, enrich=False, seed_kinetics=False)
    return _entry("glycolysis", KGKind.META, root, db, vectors)


@pytest.fixture(scope="module")
def file_tree(tmp_path_factory) -> KGEntry:
    """A real FileTreeKG over one folder and two files."""
    module = pytest.importorskip("ftree_kg")
    root = tmp_path_factory.mktemp("tree")
    (root / "charts").mkdir()
    (root / "charts" / "harbor_map.txt").write_text("x")
    (root / "logbook.md").write_text("y")
    kg = module.FileTreeKG(root)
    kg.build(wipe=True)
    return _entry("tree", KGKind.FILETREE, root, kg.db_path, kg.vectors_path)


@pytest.fixture(scope="module")
def memory_kg(tmp_path_factory) -> KGEntry:
    """A real MemoryKG over two notes."""
    module = pytest.importorskip("memory_kg.kg")
    root = tmp_path_factory.mktemp("memory")
    (root / "whales.md").write_text(f"# Whales\n\n{WHALES}\n")
    (root / "rockets.md").write_text("# Rockets\n\nRockets burn fuel to fly.\n")
    kg = module.MemoryKG(
        root, model=MODEL, enable_topics=False, enable_entities=False, enable_keywords=False
    )
    kg.build(wipe=True, discover_similar=False)
    kg.close()
    return _entry("notes", KGKind.MEMORY, root, kg.db_path, kg.vectors_path)


@pytest.fixture(scope="module")
def agent_kg(tmp_path_factory) -> Path:
    """A real AgentKG holding two turns ingested just now, registered."""
    module = pytest.importorskip("agent_kg.graph")
    root = tmp_path_factory.mktemp("agent")
    # AgentKG keeps a user profile under the home directory unless told otherwise.
    with pytest.MonkeyPatch.context() as patched:
        patched.setenv("AGENTKG_PROFILE_ROOT", str(root / "profiles"))
        kg = module.AgentKG(root, person_id="tester")
        kg.ingest("We should migrate the database schema before the deploy.", role="user")
        kg.ingest("I will write the migration and add testing for it.", role="assistant")
        kg.close()
    entry = KGEntry(
        name="chat",
        kind=KGKind.AGENT,
        repo_path=root,
        venv_path=root / ".venv",
        sqlite_path=root / ".agentkg" / "graph.sqlite",
        metadata={"person_id": "tester"},
    )
    reg_path = root / "registry.sqlite"
    with KGRegistry(db_path=reg_path) as reg:
        reg.register(entry)
    return reg_path


@pytest.fixture(scope="module")
def diary_kg(tmp_path_factory) -> KGEntry:
    """A real DiaryKG over two dated entries."""
    return _diary(
        tmp_path_factory.mktemp("diary"),
        {
            "0000_1660-01-01.md": ("1660-01-01T00:00", "Whales were sighted at sea."),
            "0001_1660-01-02.md": ("1660-01-02T09:00", "To the office about the navy."),
        },
    )


@pytest.fixture(scope="module")
def long_diary_kg(tmp_path_factory) -> KGEntry:
    """A real DiaryKG whose September entries all outrank its one October entry."""
    september = {
        f"{day:04}_1666-09-{day:02}.md": (
            f"1666-09-{day:02}T09:00",
            f"The great fire burned {street} in London.",
        )
        for day, street in enumerate(
            ("Pudding Lane", "Cheapside", "Fish Street", "Cornhill", "Thames Street"), start=2
        )
    }
    october = {"0009_1666-10-05.md": ("1666-10-05T09:00", "Dined at home on a venison pasty.")}
    return _diary(tmp_path_factory.mktemp("long_diary"), september | october)


def _diary(root: Path, entries: dict[str, tuple[str, str]]) -> KGEntry:
    """Build a DiaryKG the way diary-kg's own tests do.

    :param root: Directory to build in.
    :param entries: Timestamp and text of each entry, by chunk file name.
    :return: The registry entry for it.
    """
    module = pytest.importorskip("diary_kg.kg")
    from doc_kg import DocKG  # pylint: disable=import-outside-toplevel

    store = root / ".diarykg"
    corpus = store / "corpus"
    corpus.mkdir(parents=True)
    for name, (stamp, text) in entries.items():
        (corpus / name).write_text(
            f"---\ntimestamp: {stamp}\ncategory: work\ncontext: Office\n"
            f"source_file: pepys.txt\n---\n\n{text}\n"
        )
    (store / "config.json").write_text(json.dumps({"source_file": "pepys.txt"}))
    built = DocKG(
        corpus,
        store / "graph.sqlite",
        store / "vectors.sqlite",
        model=MODEL,
        chunk_strategy="fixed",
        enable_topics=False,
        enable_entities=False,
        enable_keywords=False,
    )
    built.build(wipe=True, discover_similar=False)
    built.close()
    assert module.DiaryKG(root)._enrich_metadata() == len(entries)
    entry = _entry("pepys", KGKind.DIARY, root, store / "graph.sqlite", store / "vectors.sqlite")
    entry.metadata["source_file"] = "pepys.txt"
    return entry


@pytest.fixture(scope="module")
def counting():
    """The real embedder, counting the queries it is asked to embed."""
    from kg_utils.embedder import (  # pylint: disable=import-outside-toplevel
        SentenceTransformerEmbedder,
    )

    class Counting(SentenceTransformerEmbedder):
        calls = 0

        def embed_query(self, query):
            type(self).calls += 1
            return super().embed_query(query)

    return Counting(MODEL)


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


class TestFileTreeBehindTheSharedAdapter:
    def test_a_hit_is_the_file_and_its_path(self, file_tree):
        hit = make_adapter(file_tree).query("harbor map", k=3)[0]
        assert hit.node_id == "file:charts/harbor_map.txt:harbor_map.txt"
        assert (hit.name, hit.kind, hit.source_path) == (
            "harbor_map.txt",
            "file",
            "charts/harbor_map.txt",
        )
        assert 0.0 < hit.score < 1.0

    def test_a_snippet_describes_the_file_and_has_no_lines(self, file_tree):
        snippet = make_adapter(file_tree).pack("harbor map", k=3)[0]
        assert snippet.source_path == "charts/harbor_map.txt"
        assert "charts/harbor_map.txt" in snippet.content
        assert (snippet.lineno, snippet.end_lineno) == (None, None)

    def test_the_snapshot_counts_the_tree(self, file_tree):
        metrics = make_adapter(file_tree)._collect_snapshot_metrics()
        assert metrics["node_counts"] == {"directory": 1, "file": 2}
        assert (metrics["total_nodes"], metrics["total_edges"]) == (3, 3)


class TestMemoryBehindTheSharedAdapter:
    def test_a_hit_has_its_title_its_whole_text_and_a_real_score(self, memory_kg):
        hits = make_adapter(memory_kg).query("songs of the humpback", k=3)
        chunk = next(h for h in hits if h.kind == "chunk")
        assert chunk.name == "Whales"
        assert chunk.summary == WHALES.strip() and len(chunk.summary) > 200
        assert chunk.source_path == "whales.md"
        assert all(0.0 < h.score < 1.0 for h in hits)  # cosine, not rank

    def test_a_pack_serves_only_nodes_that_have_text(self, memory_kg):
        snippets = make_adapter(memory_kg).pack("songs of the humpback", k=3)
        assert snippets and all(s.content.strip() for s in snippets)
        assert snippets[0].content.strip().endswith(WHALES.strip())

    def test_the_snapshot_and_the_report_count_the_graph(self, memory_kg):
        adapter = make_adapter(memory_kg)
        metrics = adapter._collect_snapshot_metrics()
        assert metrics["node_counts"] == {"chunk": 2, "document": 2, "section": 2}
        report = adapter.analyze()
        assert report.startswith("# MemoryKG Analysis Report")
        assert "Total nodes: **6**" in report


class TestAgentBehindTheSharedAdapter:
    Q = "database migration"

    @pytest.fixture(autouse=True)
    def _profiles_out_of_home(self, tmp_path, monkeypatch):
        monkeypatch.setenv("AGENTKG_PROFILE_ROOT", str(tmp_path / "profiles"))

    def test_a_time_scope_keeps_the_turns_inside_it(self, agent_kg):
        rag = KGRAG(registry_path=agent_kg)
        year = datetime.now(UTC).year
        scope = QueryScope(time_range=(str(year - 1), str(year + 2)))
        hits = rag.query(self.Q, scope=scope).hits
        assert hits and all(h.metadata["occurred_start"] for h in hits)
        snippets = rag.pack(self.Q, scope=scope).snippets
        assert any(s.content.startswith("[USER] We should migrate") for s in snippets)

    def test_a_time_scope_before_the_turns_excludes_them(self, agent_kg):
        rag = KGRAG(registry_path=agent_kg)
        scope = QueryScope(time_range=("1990", "1991"))
        assert rag.query(self.Q, scope=scope).hits == []
        assert rag.pack(self.Q, scope=scope).snippets == []

    def test_the_snapshot_counts_the_turns(self, agent_kg):
        with KGRegistry(db_path=agent_kg) as reg:
            entry = reg.get("chat")
        metrics = make_adapter(entry)._collect_snapshot_metrics()
        assert metrics["turn_count"] == 2
        assert metrics["session_id"]


class TestDiaryBehindTheSharedAdapter:
    def test_a_hit_is_named_by_its_date_and_sourced_to_the_diary(self, diary_kg):
        hit = make_adapter(diary_kg).query("the navy office", k=2)[0]
        assert hit.name == "1660-01-02T09:00"
        assert hit.source_path == "pepys.txt"
        assert hit.metadata["occurred_start"].startswith("1660-01-02")

    def test_a_snippet_carries_its_date(self, diary_kg):
        snippet = make_adapter(diary_kg).pack("the navy office", k=2)[0]
        assert "To the office about the navy." in snippet.content
        assert snippet.source_path == "pepys.txt"
        assert snippet.metadata["occurred_start"].startswith("1660-01-02")

    def test_info_reports_the_span(self, diary_kg):
        info = make_adapter(diary_kg).info()
        assert info["source_file"] == "pepys.txt"
        assert info["temporal_span"] == {"start": "1660-01-01T00:00", "end": "1660-01-02T09:00"}


class TestDiaryDatesAreAppliedBeforeRanking:
    """A period is searched in full, not filtered out of the best few matches."""

    Q = "the great fire of London"
    OCTOBER = QueryScope(time_range=("1666-10", "1666-10"))

    def test_the_period_is_outranked_without_the_dates(self, long_diary_kg):
        adapter = make_adapter(long_diary_kg)
        assert all(h.name.startswith("1666-09") for h in adapter.query(self.Q, k=2))
        assert all(
            s.metadata["occurred_start"].startswith("1666-09") for s in adapter.pack(self.Q, k=2)
        )

    def test_the_adapter_finds_it_with_them(self, long_diary_kg):
        adapter = make_adapter(long_diary_kg)
        hits = adapter.query(self.Q, k=2, scope=self.OCTOBER)
        assert [h.name for h in hits] == ["1666-10-05T09:00"]
        snippets = adapter.pack(self.Q, k=2, scope=self.OCTOBER)
        assert ["venison pasty" in s.content for s in snippets] == [True]

    def test_so_does_a_federated_query_and_pack(self, long_diary_kg, tmp_path):
        registry = tmp_path / "registry.sqlite"
        with KGRegistry(db_path=registry) as reg:
            reg.register(long_diary_kg)
        with KGRAG(registry_path=registry) as rag:
            hits = rag.query(self.Q, k=2, scope=self.OCTOBER).hits
            snippets = rag.pack(self.Q, k=2, scope=self.OCTOBER).snippets
        assert [h.name for h in hits] == ["1666-10-05T09:00"]
        assert ["venison pasty" in s.content for s in snippets] == [True]


@pytest.mark.parametrize("kind", [KGKind.DOC, KGKind.GUTENBERG])
class TestDocBehindTheSharedAdapter:
    def _adapter(self, root: Path, kind: KGKind):
        store = root / ".dockg"
        return make_adapter(
            _entry("shelves", kind, root, store / "graph.sqlite", store / "vectors.sqlite")
        )

    def test_a_hit_is_summarized_by_its_whole_text(self, shelved_doc_kg, kind):
        hits = self._adapter(shelved_doc_kg, kind).query("songs of the humpback", k=3)
        chunk = next(h for h in hits if h.kind == "chunk")
        assert chunk.kg_kind == kind
        assert chunk.summary == WHALES.strip() and len(chunk.summary) > 200
        assert chunk.source_path == "sea/whales.md"

    def test_a_snippet_is_the_excerpt_with_no_lines(self, shelved_doc_kg, kind):
        snippet = self._adapter(shelved_doc_kg, kind).pack("songs of the humpback", k=3)[0]
        assert snippet.content == WHALES.strip()
        assert (snippet.lineno, snippet.end_lineno) == (None, None)

    def test_a_path_prefix_scope_narrows_the_search(self, shelved_doc_kg, kind):
        adapter = self._adapter(shelved_doc_kg, kind)
        scope = QueryScope(source_path_prefixes=("sky/",))
        assert {h.source_path for h in adapter.query("whales", k=5, scope=scope)} == {
            "sky/whales.md"
        }
        assert {s.source_path for s in adapter.pack("whales", k=5, scope=scope)} == {
            "sky/whales.md"
        }


class TestTheSharedEmbedderIsTheOneCalled:
    """Every kind embeds a query with the embedder kgrag hands it, and loads no model.

    Results cannot show this, because the shared model is each KG's own
    default: a KG that ignored the embedder and loaded its own would answer
    the same, once per KG. So count the calls, and refuse every model load.
    """

    @pytest.fixture(autouse=True)
    def _no_second_model(self, counting, tmp_path, monkeypatch):
        def refuse(*_args, **_kwargs):
            raise AssertionError("a KG loaded a model of its own")

        monkeypatch.setattr("kg_utils.embedder.load_sentence_transformer", refuse)
        monkeypatch.setattr("agent_kg.store._load_sentence_transformer", refuse)
        monkeypatch.setenv("AGENTKG_PROFILE_ROOT", str(tmp_path / "profiles"))

    def _uses(self, entry: KGEntry, counting, q: str) -> bool:
        """Whether a query and a pack through the adapter each call the shared embedder."""
        adapter = make_adapter(entry, embedder=counting)
        start = type(counting).calls
        assert adapter.query(q, k=2)
        queried = type(counting).calls
        assert adapter.pack(q, k=2)
        return queried > start and type(counting).calls > queried

    def _registered(self, reg_path: Path, name: str) -> KGEntry:
        with KGRegistry(db_path=reg_path) as reg:
            return reg.get(name)

    def test_memory(self, memory_kg, counting):
        assert self._uses(memory_kg, counting, "songs of the humpback")

    @pytest.mark.parametrize("kind", [KGKind.DOC, KGKind.GUTENBERG])
    def test_doc_and_gutenberg(self, shelved_doc_kg, counting, kind):
        store = shelved_doc_kg / ".dockg"
        entry = _entry(
            "shelves", kind, shelved_doc_kg, store / "graph.sqlite", store / "vectors.sqlite"
        )
        assert self._uses(entry, counting, "songs of the humpback")

    def test_filetree(self, file_tree, counting):
        assert self._uses(file_tree, counting, "harbor map")

    def test_diary(self, diary_kg, counting):
        assert self._uses(diary_kg, counting, "the navy office")

    def test_agent(self, agent_kg, counting):
        entry = self._registered(agent_kg, "chat")
        assert self._uses(entry, counting, "database migration")

    def test_code(self, code_kg, counting):
        entry = self._registered(code_kg, "retry")
        assert self._uses(entry, counting, "retry a failed request")

    def test_genealogy(self, genealogy_kg, counting):
        _, entry = genealogy_kg
        assert self._uses(entry, counting, "John Hartwell")


class TestMetabolic:
    def test_a_query_finds_the_pathway(self, metabolic_kg):
        hits = make_adapter(metabolic_kg).query("glycolysis pathway", k=4)
        assert "Glycolysis" in [h.name for h in hits]
        assert all(0.0 < h.score <= 1.0 for h in hits)

    def test_a_pack_holds_the_text_and_score_of_each_hit(self, metabolic_kg):
        adapter = make_adapter(metabolic_kg)
        hits = adapter.query("glycolysis pathway", k=4)
        snippets = adapter.pack("glycolysis pathway", k=4)
        assert {s.node_id: s.score for s in snippets} == {h.node_id: h.score for h in hits}
        assert [s.score for s in snippets] == sorted((s.score for s in snippets), reverse=True)
        pathway = next(s for s in snippets if s.node_id.startswith("pwy:"))
        assert "Glycolysis" in pathway.content and "Substrates" in pathway.content

    def test_the_floor_drops_an_off_topic_pack(self, metabolic_kg):
        assert make_adapter(metabolic_kg).pack(OFF_TOPIC, semantic_floor=FLOOR) == []

    def test_the_vectors_are_found_beside_the_store(self, metabolic_kg):
        entry = dataclasses.replace(metabolic_kg, vectors_path=None)
        assert make_adapter(entry).query("glycolysis pathway")
