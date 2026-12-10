"""_module_adapter.py -- shared KGAdapter for every KG that keeps the contract.

``kg_utils.contract`` is the contract. A KG takes its root as the first
positional argument with ``db_path`` / ``vectors_path`` and the embedder to
use, its ``query`` and ``pack`` take ``min_score`` and ``context``, and they
return nodes of one shape: score under ``relevance``, source text under
``snippet``. Every
``kg_utils.pipeline.KGModule`` keeps it (PyCodeKG, SwiftKG, TypeScriptKG,
VaultKG, ConnectomeKG, GenealogyKG), and so do FileTreeKG, DiaryKG, MemoryKG,
AgentKG and DocKG. Their adapters differ only in which package they import
and which ``KGKind`` they report, so they are thin subclasses of this one,
overriding a method only where the KG itself differs.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

import importlib
from typing import Any, ClassVar

from kg_utils.stats import flat_stats

from kg_rag.adapters.base import KGAdapter, node_metadata
from kg_rag.primitives import CrossHit, CrossSnippet, KGEntry, KGKind, QueryScope


def _semantic(node: dict[str, Any]) -> float:
    """Raw cosine similarity of a node, falling back to the reranked score.

    ``relevance["score"]`` is normalised so the top hit of every query reads
    1.0, whatever its real relevance. That makes it useless for a semantic
    floor and for ranking one KG's hits against another's, so these adapters
    use ``relevance["semantic"]``.
    """
    relevance = node.get("relevance") or {}
    return float(relevance.get("semantic", relevance.get("score", 0.0)))


def chunk_text(node: dict[str, Any]) -> str:
    """Return a chunk node's whole text, or its title when it has none.

    DocKG and MemoryKG give a node a 200-character ``docstring``; their
    adapters have always served the whole text as the hit's summary.

    :param node: A DocKG or MemoryKG result node.
    :return: The summary text.
    """
    return node.get("text") or node.get("title") or ""


class ModuleKGAdapter(KGAdapter):
    """Adapter for a KG that keeps the ``kg_utils.contract`` contract.

    Subclasses set :attr:`kg_kind`, :attr:`module_name`, :attr:`class_name`
    and :attr:`dist_name`. A path the registry entry does not record is
    passed as ``None``, so the KG derives it from its own default directory.
    Three methods are there to override: :meth:`_kg_kwargs` for a KG whose
    constructor takes more than the paths, :meth:`_query_kwargs` for one that
    can narrow a query itself, and :meth:`_hit` for one whose nodes name
    their fields differently.

    :param entry: KGEntry whose kind is the subclass's :attr:`kg_kind`.
    """

    kg_kind: ClassVar[KGKind]
    module_name: ClassVar[str]
    class_name: ClassVar[str]
    dist_name: ClassVar[str]
    #: False for a KG whose constructor does not take ``embedder`` yet
    #: (PyCodeKG, SwiftKG, TypeScriptKG, GenealogyKG, until their next
    #: releases). Such a KG is a ``KGModule``, which reads ``_embedder``.
    embedder_in_constructor: ClassVar[bool] = True

    def __init__(self, entry: KGEntry, embedder=None) -> None:
        super().__init__(entry, embedder=embedder)
        self._kg: Any = None

    def _load(self) -> None:
        if self._kg is not None:
            return
        try:
            module = importlib.import_module(self.module_name)
        except ImportError as exc:
            raise ImportError(
                f"{self.dist_name} is not installed. Install it with: pip install {self.dist_name}"
            ) from exc
        kwargs = self._kg_kwargs()
        if self.embedder_in_constructor:
            kwargs["embedder"] = self._embedder
        self._kg = getattr(module, self.class_name)(str(self.entry.repo_path), **kwargs)
        if self._embedder is not None and not self.embedder_in_constructor:
            # Set before KGModule.index is first touched, so the lazy init in
            # KGModule.embedder never fires and the shared backend is used.
            self._kg._embedder = self._embedder

    def _kg_kwargs(self) -> dict[str, Any]:
        """Return the KG's constructor arguments after the root.

        :return: ``db_path`` and ``vectors_path`` from the registry entry,
            ``None`` where it records none.
        """
        entry = self.entry
        return {
            "db_path": str(entry.sqlite_path) if entry.sqlite_path else None,
            "vectors_path": str(entry.vectors_path) if entry.vectors_path else None,
        }

    def _query_kwargs(self, scope: QueryScope | None) -> dict[str, Any]:
        """Return extra arguments for the KG's ``query`` and ``pack``.

        :param scope: The caller's scope, or ``None``.
        :return: Nothing here; a KG that narrows a query itself overrides this.
        """
        return {}

    def _hit(self, node: dict[str, Any]) -> CrossHit:
        """Build the hit for one result node.

        :param node: A node of the KG's ``query`` result.
        :return: The node as a CrossHit, scored by its semantic similarity.
        """
        return CrossHit(
            kg_name=self.entry.name,
            kg_kind=self.kg_kind,
            node_id=node.get("id", ""),
            name=node.get("name", ""),
            kind=node.get("kind", ""),
            score=_semantic(node),
            summary=node.get("docstring") or "",
            source_path=node.get("module_path") or "",
            metadata=node_metadata(node),
        )

    def is_available(self) -> bool:
        """Return True if the backing package is importable and the DB is built.

        :return: True if this adapter can serve queries.
        """
        try:
            importlib.import_module(self.module_name)
        except ImportError:
            return False
        return self.entry.is_built

    def query(
        self,
        q: str,
        k: int = 8,
        min_score: float = 0.0,
        semantic_floor: float = 0.0,
        scope: QueryScope | None = None,
    ) -> list[CrossHit]:
        """Query the graph and return ranked hits.

        :param q: Natural-language query string.
        :param k: Number of results to return.
        :param min_score: Minimum semantic score; seeds and hits below it are dropped.
        :param semantic_floor: If the best hit's semantic score is below this
            value the entire result set is discarded.
        :param scope: Passed to :meth:`_query_kwargs`; the orchestrator
            post-filters what a KG does not narrow itself.
        :return: List of CrossHit objects ranked by score.
        """
        self._load()
        result = self._kg.query(q, k=k, min_score=min_score, **self._query_kwargs(scope))
        nodes = list(result.nodes)[:k]
        if semantic_floor > 0.0 and nodes and _semantic(nodes[0]) < semantic_floor:
            return []
        return [self._hit(n) for n in nodes if _semantic(n) >= min_score]

    def pack(
        self,
        q: str,
        k: int = 8,
        context: int = 5,
        semantic_floor: float = 0.0,
        scope: QueryScope | None = None,
    ) -> list[CrossSnippet]:
        """Return source snippets for matching nodes.

        :param q: Natural-language query string.
        :param k: Number of snippets to return.
        :param context: Lines of context around each definition.
        :param semantic_floor: If the best snippet's semantic score is below
            this value the entire result set is discarded.
        :param scope: Passed to :meth:`_query_kwargs`; the orchestrator
            post-filters what a KG does not narrow itself.
        :return: List of CrossSnippet objects.
        """
        self._load()
        result = self._kg.pack(q, k=k, context=context, **self._query_kwargs(scope))
        nodes = [n for n in result.nodes if n.get("snippet")]
        if semantic_floor > 0.0 and nodes and _semantic(nodes[0]) < semantic_floor:
            return []
        return [
            CrossSnippet(
                kg_name=self.entry.name,
                kg_kind=self.kg_kind,
                node_id=n.get("id", ""),
                source_path=n["snippet"].get("path", ""),
                content=n["snippet"].get("text", ""),
                score=_semantic(n),
                lineno=n["snippet"].get("start"),
                end_lineno=n["snippet"].get("end"),
                metadata=node_metadata(n),
            )
            for n in nodes
        ]

    def analyze(self) -> str:
        """Run the module's own analysis.

        :return: Markdown-formatted analysis report.
        """
        self._load()
        try:
            return self._kg.analyze()
        except Exception as exc:  # pylint: disable=broad-exception-caught
            return f"# {self.class_name} Analysis\n\nAnalysis failed: {exc}\n"

    def _collect_snapshot_metrics(self) -> dict[str, Any]:
        """Return node and edge counts for the snapshot."""
        try:
            self._load()
            s = flat_stats(self.fleet_stats())
            return {
                "total_nodes": s.get("total_nodes", 0),
                "total_edges": s.get("total_edges", 0),
                "meaningful_nodes": s.get("meaningful_nodes", 0),
                "node_counts": s.get("node_counts", {}),
                "edge_counts": s.get("edge_counts", {}),
            }
        except Exception:  # pylint: disable=broad-exception-caught
            return {}
