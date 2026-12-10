"""agent_adapter.py — KGAdapter wrapping the agent_kg package.

AgentKG is written during a session (ingest, prune), but those writes go
through ``agent_kg`` itself. This adapter is read-only, like every other: it
serves the conversation graph through the standard KGAdapter contract.

Storage layout (auto-created on first use)::

    <repo>/.agentkg/
        graph.sqlite       # conversation tree (Turn, Topic, Task, Summary nodes)
        vectors.sqlite     # semantic embeddings (sqlite-vec)
        snapshots/         # temporal snapshots

    ~/.kgrag/profiles/<person_id>/
        userprofile.sqlite # global UserProfile (Preference, Expertise, etc.)

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

# pylint: disable=import-outside-toplevel

from __future__ import annotations

from typing import Any

from kg_utils.stats import flat_stats

from kg_rag.adapters.base import KGAdapter
from kg_rag.primitives import CrossHit, CrossSnippet, KGEntry, KGKind, QueryScope


class AgentKGAdapter(KGAdapter):
    """Adapter wrapping ``agent_kg.AgentKG`` — live conversational memory graph.

    Reads only; ingest, prune and context assembly are ``agent_kg``'s own.

    :param entry: KGEntry with ``kind=KGKind.AGENT``.
                  ``entry.metadata["person_id"]`` sets the UserProfile identity.
    """

    def __init__(self, entry: KGEntry, embedder=None) -> None:
        super().__init__(entry, embedder=embedder)
        self._kg: Any = None

    # ------------------------------------------------------------------
    # Lazy init
    # ------------------------------------------------------------------

    def _load(self) -> None:
        if self._kg is not None:
            return
        try:
            from agent_kg.graph import AgentKG  # noqa: PLC0415
        except ImportError as exc:
            raise ImportError(
                "agent-kg is not installed. "
                "It lives in src/agent_kg/ — run `poetry install` to include it."
            ) from exc
        person_id = self.entry.metadata.get("person_id", "default")
        session_id = self.entry.metadata.get("session_id", None)
        self._kg = AgentKG(
            repo_path=self.entry.repo_path,
            person_id=person_id,
            session_id=session_id or None,
        )

    # ------------------------------------------------------------------
    # KGAdapter contract (read)
    # ------------------------------------------------------------------

    def is_available(self) -> bool:
        """Return True if agent_kg is importable and the graph DB exists.

        Checks the canonical ``.agentkg/graph.sqlite`` path when
        ``entry.sqlite_path`` is not explicitly set.

        :return: True if this adapter can serve queries.
        """
        try:
            import agent_kg  # noqa: F401, PLC0415
        except ImportError:
            return False
        if self.entry.is_built:
            return True
        # Also check the default .agentkg/ location
        default_db = self.entry.repo_path / ".agentkg" / "graph.sqlite"
        return default_db.exists()

    def query(
        self,
        q: str,
        k: int = 8,
        min_score: float = 0.0,
        semantic_floor: float = 0.0,
        scope: QueryScope | None = None,
    ) -> list[CrossHit]:
        """Semantic search over the conversation graph.

        :param q: Natural-language query string.
        :param k: Number of results to return.
        :param min_score: Minimum relevance score; hits below this are dropped.
        :param semantic_floor: If the best hit's score is below this value the
            entire result set is discarded.
        :return: Ranked list of :class:`~kg_rag.primitives.CrossHit` objects.
        """
        self._load()
        raw = list(self._kg.index.search(q, k=k))
        if semantic_floor > 0.0 and raw:
            if raw[0].get("score", 0.0) < semantic_floor:
                return []
        hits = []
        for h in raw:
            score = h.get("score", 0.0)
            if score < min_score:
                continue
            hits.append(
                CrossHit(
                    kg_name=self.entry.name,
                    kg_kind=KGKind.AGENT,
                    node_id=h.get("node_id", ""),
                    name=h.get("label", h.get("text", ""))[:80],
                    kind=h.get("kind", "turn"),
                    score=score,
                    summary=h.get("text", "")[:200],
                    source_path=str(self.entry.repo_path / ".agentkg" / "graph.sqlite"),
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
        """Return conversation snippets for LLM context injection.

        :param q: Natural-language query string.
        :param k: Number of snippets to return.
        :param context: Unused (no line-number semantics in AgentKG).
        :param semantic_floor: If the best snippet's score is below this value
            the entire result set is discarded.
        :return: List of :class:`~kg_rag.primitives.CrossSnippet` objects.
        """
        self._load()
        raw = list(self._kg.pack(q, k=k))
        if semantic_floor > 0.0 and raw:
            if raw[0].get("score", 0.0) < semantic_floor:
                return []
        snippets = []
        for s in raw:
            snippets.append(
                CrossSnippet(
                    kg_name=self.entry.name,
                    kg_kind=KGKind.AGENT,
                    node_id=s.get("node_id", ""),
                    source_path=str(self.entry.repo_path / ".agentkg" / "graph.sqlite"),
                    content=s.get("content", ""),
                    score=s.get("score", 0.0),
                )
            )
        return snippets

    def analyze(self) -> str:
        """Return a Markdown analysis report for this AgentKG instance.

        :return: Markdown-formatted report string.
        """
        self._load()
        try:
            return self._kg.analyze()
        except Exception as exc:  # pylint: disable=broad-exception-caught
            return f"# AgentKG Analysis\n\nAnalysis failed: {exc}"

    # ------------------------------------------------------------------
    # Snapshot support
    # ------------------------------------------------------------------

    def _collect_snapshot_metrics(self) -> dict[str, Any]:
        """Return AgentKG-specific metrics for the snapshot."""
        try:
            self._load()
            s = flat_stats(self.fleet_stats())
            return {
                "total_nodes": s.get("total_nodes", 0),
                "total_edges": s.get("total_edges", 0),
                "turn_count": s.get("turn_count", 0),
                "session_id": s.get("session_id", ""),
            }
        except Exception:  # pylint: disable=broad-exception-caught
            return {}
