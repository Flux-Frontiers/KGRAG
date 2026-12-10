"""_module_adapter.py -- shared KGAdapter for every ``KGModule``-based KG.

PyCodeKG, SwiftKG, TypeScriptKG, VaultKG, ConnectomeKG and GenealogyKG all
subclass ``kg_utils.pipeline.KGModule``. They take the root as their first
positional argument with ``db_path`` / ``vectors_path`` (see
``kg_utils.contract``) and return nodes of the same shape: score under
``relevance``, source span under ``snippet``. Their adapters differ only in
which package they import and which ``KGKind`` they report, so they are thin
subclasses of this one, overriding a method only where the KG itself differs.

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


class ModuleKGAdapter(KGAdapter):
    """Adapter for a KG built on ``kg_utils.pipeline.KGModule``.

    Subclasses set :attr:`kg_kind`, :attr:`module_name`, :attr:`class_name`
    and :attr:`dist_name`. A path the registry entry does not record is
    passed as ``None``, so the KG derives it from its own default directory.

    :param entry: KGEntry whose kind is the subclass's :attr:`kg_kind`.
    """

    kg_kind: ClassVar[KGKind]
    module_name: ClassVar[str]
    class_name: ClassVar[str]
    dist_name: ClassVar[str]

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
        entry = self.entry
        self._kg = getattr(module, self.class_name)(
            str(entry.repo_path),
            db_path=str(entry.sqlite_path) if entry.sqlite_path else None,
            vectors_path=str(entry.vectors_path) if entry.vectors_path else None,
        )
        if self._embedder is not None:
            # Inject before KGModule.index is first touched, so the lazy init
            # in KGModule.embedder never fires and the shared backend is used.
            self._kg._embedder = self._embedder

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
        :param scope: Unused; the orchestrator post-filters dated hits.
        :return: List of CrossHit objects ranked by score.
        """
        self._load()
        nodes = list(self._kg.query(q, k=k, min_score=min_score).nodes)[:k]
        if semantic_floor > 0.0 and nodes and _semantic(nodes[0]) < semantic_floor:
            return []
        hits = []
        for n in nodes:
            score = _semantic(n)
            if score < min_score:
                continue
            hits.append(
                CrossHit(
                    kg_name=self.entry.name,
                    kg_kind=self.kg_kind,
                    node_id=n.get("id", ""),
                    name=n.get("name", ""),
                    kind=n.get("kind", ""),
                    score=score,
                    summary=n.get("docstring") or "",
                    source_path=n.get("module_path") or "",
                    metadata=node_metadata(n),
                )
            )
        return hits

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
        :param scope: Unused; the orchestrator post-filters dated hits.
        :return: List of CrossSnippet objects.
        """
        self._load()
        nodes = [n for n in self._kg.pack(q, k=k, context=context).nodes if n.get("snippet")]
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
