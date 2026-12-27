"""
metakg_adapter.py

Adapter wrapping the metabokg package.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

import dataclasses
from typing import Any

from kg_rag.adapters.base import KGAdapter
from kg_rag.primitives import CrossHit, CrossSnippet, KGEntry, KGKind, QueryScope


class MetaKGAdapter(KGAdapter):
    """Adapter for MetaKG (metabolic pathway knowledge graphs).

    :param entry: KGEntry with kind=KGKind.META.
    """

    def __init__(self, entry: KGEntry, embedder=None) -> None:
        super().__init__(entry, embedder=embedder)
        self._kg: Any = None

    def _load(self):
        if self._kg is not None:
            return
        try:
            from metabokg.orchestrator import MetaKG  # pylint: disable=import-outside-toplevel
        except ImportError as e:
            raise ImportError("metabo-kg is not installed.") from e
        entry = self.entry
        # Both paths are always passed: MetaKG looks for a missing one in the
        # current directory, not beside the store.
        if entry.sqlite_path is None:
            raise ValueError(
                "registered without its database; register it again with --sqlite, "
                "e.g. .metabokg/hsa.sqlite"
            )
        self._kg = MetaKG(
            db_path=entry.sqlite_path,
            vectors_path=entry.vectors_path or entry.sqlite_path.with_name("vectors.sqlite"),
        )

    def is_available(self) -> bool:
        """Return True if metakg is installed and the DB is built.

        :return: True if this adapter can serve queries.
        """
        try:
            import metabokg  # noqa: F401  # pylint: disable=import-outside-toplevel

            return self.entry.is_built
        except ImportError:
            return False

    def query(
        self,
        q: str,
        k: int = 8,
        min_score: float = 0.0,
        semantic_floor: float = 0.0,
        scope: QueryScope | None = None,
    ) -> list[CrossHit]:
        """Query the MetaKG and return ranked hits.

        :param q: Natural-language query string.
        :param k: Number of results to return.
        :param min_score: Minimum relevance score; hits below this are dropped.
        :param semantic_floor: If the best hit's score is below this value the
            entire result set is discarded.
        :return: List of CrossHit objects ranked by score.
        """
        self._load()
        result = self._kg.query(q, k=k)
        # MetabolicQueryResult.hits is a list of dicts (current API).
        # Older builds may expose result.ranked_hits as objects with .score.
        raw: list = getattr(result, "hits", None) or getattr(result, "ranked_hits", [])
        raw = raw[:k]

        def _score(hit) -> float:
            if isinstance(hit, dict):
                # _distance is cosine distance; convert to similarity
                return round(1.0 - float(hit.get("_distance", 1.0)), 4)
            return float(getattr(hit, "score", 0.0))

        if semantic_floor > 0.0 and raw:
            if _score(raw[0]) < semantic_floor:
                return []

        hits = []
        for hit in raw:
            score = _score(hit)
            if score < min_score:
                continue
            if isinstance(hit, dict):
                hits.append(
                    CrossHit(
                        kg_name=self.entry.name,
                        kg_kind=KGKind.META,
                        node_id=hit.get("id", ""),
                        name=hit.get("name", ""),
                        kind=hit.get("kind", "node"),
                        score=score,
                        summary=hit.get("description", "") or hit.get("name", ""),
                        source_path=hit.get("source_file", "") or "",
                    )
                )
            else:
                node = hit.node if hasattr(hit, "node") else hit
                hits.append(
                    CrossHit(
                        kg_name=self.entry.name,
                        kg_kind=KGKind.META,
                        node_id=getattr(node, "id", str(node)),
                        name=getattr(node, "name", str(node)),
                        kind=getattr(node, "kind", "pathway"),
                        score=score,
                        summary=getattr(node, "description", "") or "",
                        source_path=getattr(node, "source", "") or "",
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
        """Query the MetaKG and return each hit with its reactions and enzymes.

        :param q: Natural-language query string.
        :param k: Number of snippets to return.
        :param context: Lines of context (unused for meta KGs).
        :param semantic_floor: If the best snippet's score is below this value
            the entire result set is discarded.
        :return: List of CrossSnippet objects.
        """
        self._load()
        # A pack holds one section per hit, without its score or a rendering of
        # its own, so the scores come from the query. hop=0: only the hits.
        hits = {h.node_id: h for h in self.query(q, k=k, semantic_floor=semantic_floor)}
        if not hits:
            return []
        pack = self._kg.pack(q, k=k, hop=0)
        snippets = []
        for section in pack.sections:
            hit = hits[section["id"]]
            text = dataclasses.replace(pack, sections=[section]).to_markdown()
            snippets.append(
                CrossSnippet(
                    kg_name=self.entry.name,
                    kg_kind=KGKind.META,
                    node_id=hit.node_id,
                    source_path=hit.source_path,
                    # Without the pack's own title, which repeats the query.
                    content=text.split("\n", 1)[1].strip(),
                    score=hit.score,
                )
            )
        snippets.sort(key=lambda s: s.score, reverse=True)
        return snippets

    def analyze(self) -> str:
        """Run analysis on this MetaKG instance and return a Markdown report.

        Delegates to the MetaKGOrchestrator's ``analyze()`` method when available.
        Falls back to a stats-based summary report when the underlying library
        does not expose a dedicated analyzer.

        :return: Markdown-formatted analysis report.
        """
        header = (
            "# MetaKG Analysis Report\n\n"
            f"**KG:** `{self.entry.name}`  |  **repo:** `{self.entry.repo_path}`\n"
        )
        if not self.is_available():
            return header + "\n**Status:** unavailable — metabo-kg library not installed.\n"

        try:
            self._load()
            # Prefer a dedicated analyze() on the orchestrator if it exists
            if callable(getattr(self._kg, "analyze", None)):
                result = self._kg.analyze()
                if isinstance(result, str):
                    return header + "\n" + result
                if isinstance(result, dict):
                    import json  # pylint: disable=import-outside-toplevel

                    return header + "\n```json\n" + json.dumps(result, indent=2) + "\n```\n"

            # Fallback: stats-based summary
            s = self.stats()
            lines: list[str] = [
                header,
                "## Summary",
                "",
                f"- **Status:** {s.get('status', 'unknown')}",
                f"- **Node count:** {s.get('node_count', 'n/a')}",
                f"- **Edge count:** {s.get('edge_count', 'n/a')}",
                "",
                "> Detailed analysis requires the MetaKGOrchestrator to expose an"
                " `analyze()` method. Implement `MetaKGOrchestrator.analyze()` in"
                " the metabokg package to enable full reporting.",
                "",
            ]
            return "\n".join(lines)
        except Exception as exc:  # pylint: disable=broad-exception-caught
            return header + f"\nAnalysis failed: {exc}\n"

    def _collect_snapshot_metrics(self) -> dict[str, Any]:
        """Return meta-specific metrics and availability status."""
        return {"status": "available" if self.is_available() else "unavailable"}
