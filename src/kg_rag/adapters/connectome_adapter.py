"""connectome_adapter.py -- KGAdapter for ConnectomeKG.

Wraps the ``connectomekg.ConnectomeKG`` class (PyPI/repo ``connectome_kg``)
through the shared :class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`.
Surfaces a synapse-resolution connectome -- neurons, cell types, neuropils,
hemilineages, labels and ontology terms, built from a FlyWire Codex release --
through the standard KGRAG federation interface.

A connectome has no source files, so unlike the code and document kinds its
nodes carry no source span and ``KGModule.pack()`` returns no ``snippet`` for
them. Each node's ``docstring`` is instead a full English description ("Cell
type DNp01: 2 neurons (1 left, 1 right); descending, ..."), and that is what
this adapter packs.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from typing import Any

from kg_utils.stats import flat_stats

from kg_rag.adapters._module_adapter import ModuleKGAdapter, _semantic
from kg_rag.adapters.base import node_metadata
from kg_rag.primitives import CrossSnippet, KGKind, QueryScope


class ConnectomeKGAdapter(ModuleKGAdapter):
    """Adapter wrapping the ``connectomekg.ConnectomeKG`` class.

    :param entry: KGEntry with ``kind=KGKind.CONNECTOME``.
    """

    kg_kind = KGKind.CONNECTOME
    module_name = "connectomekg"
    class_name = "ConnectomeKG"
    dist_name = "connectome-kg"

    def is_available(self) -> bool:
        """Return True if connectomekg is importable and both stores exist.

        Stricter than the other kinds' ``entry.is_built``, which accepts either
        store. ``ConnectomeKG.query()`` raises ``FileNotFoundError`` when there
        is no vector index, and a connectome can legitimately be built without
        one (``connkg build --no-index``). Reporting such a KG as available
        would make every federated query against it fail rather than skip it.

        :return: True if this adapter can serve queries.
        """
        if not super().is_available():
            return False
        entry = self.entry
        return bool(
            entry.sqlite_path
            and entry.sqlite_path.exists()
            and entry.vectors_path
            and entry.vectors_path.exists()
        )

    def pack(
        self,
        q: str,
        k: int = 8,
        context: int = 5,
        semantic_floor: float = 0.0,
        scope: QueryScope | None = None,
    ) -> list[CrossSnippet]:
        """Return a description snippet for each matching connectome node.

        :param q: Natural-language query string.
        :param k: Number of snippets to return.
        :param context: Unused; connectome nodes have no source span.
        :param semantic_floor: If the best snippet's score is below this value
            the entire result set is discarded.
        :param scope: Unused; connectome nodes carry no dates.
        :return: List of CrossSnippet objects.
        """
        self._load()
        nodes = [n for n in self._kg.pack(q, k=k).nodes if n.get("docstring")][:k]
        if semantic_floor > 0.0 and nodes and _semantic(nodes[0]) < semantic_floor:
            return []
        return [
            CrossSnippet(
                kg_name=self.entry.name,
                kg_kind=KGKind.CONNECTOME,
                node_id=n.get("id", ""),
                source_path=n.get("module_path", ""),
                content=f"{n.get('name', '')} ({n.get('kind', '')})\n\n{n['docstring']}",
                score=_semantic(n),
                metadata=node_metadata(n),
            )
            for n in nodes
        ]

    def _collect_snapshot_metrics(self) -> dict[str, Any]:
        """Return connectome-specific metrics for the snapshot."""
        try:
            self._load()
            s = flat_stats(self.fleet_stats())
            nodes = s.get("node_counts", {})
            return {
                "total_nodes": s.get("total_nodes", 0),
                "total_edges": s.get("total_edges", 0),
                "neuron_count": nodes.get("neuron", 0),
                "cell_type_count": nodes.get("cell_type", 0),
            }
        except Exception:  # pylint: disable=broad-exception-caught
            return {}
