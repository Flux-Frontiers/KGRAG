"""agent_adapter.py -- KGAdapter wrapping the agent_kg package.

AgentKG is written during a session (ingest, prune), but those writes go
through ``agent_kg`` itself. This adapter is read-only, like every other: it
serves the conversation graph through the standard KGAdapter contract.
AgentKG keeps the ``kg_utils.contract`` contract, so it rides the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`.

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

from __future__ import annotations

from typing import Any

from kg_utils.stats import flat_stats
from kg_utils.store import graph_is_built

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class AgentKGAdapter(ModuleKGAdapter):
    """Adapter wrapping ``agent_kg.AgentKG`` -- live conversational memory graph.

    Reads only; ingest, prune and context assembly are ``agent_kg``'s own.

    :param entry: KGEntry with ``kind=KGKind.AGENT``.
                  ``entry.metadata["person_id"]`` sets the UserProfile identity.
    """

    kg_kind = KGKind.AGENT
    module_name = "agent_kg.graph"
    class_name = "AgentKG"
    dist_name = "agent-kg"

    def _kg_kwargs(self) -> dict[str, Any]:
        """Add whose conversation this is.

        :return: The paths, plus ``person_id`` and ``session_id`` from the
            entry's metadata.
        """
        metadata = self.entry.metadata
        return {
            **super()._kg_kwargs(),
            "person_id": metadata.get("person_id", "default"),
            "session_id": metadata.get("session_id") or None,
        }

    def is_available(self) -> bool:
        """Return True if agent_kg is importable and the graph holds a node.

        Checks the canonical ``.agentkg/graph.sqlite`` path when
        ``entry.sqlite_path`` is not explicitly set.

        :return: True if this adapter can serve queries.
        """
        if super().is_available():
            return True
        try:
            import agent_kg  # noqa: F401, PLC0415  # pylint: disable=import-outside-toplevel
        except ImportError:
            return False
        return graph_is_built(self.entry.repo_path / ".agentkg" / "graph.sqlite")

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
