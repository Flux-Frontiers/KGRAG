"""memory_adapter.py -- KGAdapter for MemoryKG (episodic memory knowledge graph).

MemoryKG keeps the ``kg_utils.contract`` contract, so it rides the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`. A hit is named by
its chunk's title and summarized by its whole text.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from kg_rag.adapters._module_adapter import ModuleKGAdapter, chunk_text
from kg_rag.primitives import CrossHit, KGKind


class MemoryKGAdapter(ModuleKGAdapter):
    """Adapter wrapping ``memory_kg.MemoryKG`` -- episodic memory knowledge graph.

    ``KGEntry.repo_path`` must point to the project root that contains
    ``.memorykg/``. Hits are scored by semantic similarity, like every other
    kind's.

    :param entry: KGEntry with ``kind=KGKind.MEMORY``.
    """

    kg_kind = KGKind.MEMORY
    module_name = "memory_kg.kg"
    class_name = "MemoryKG"
    dist_name = "memory-kg"

    def _hit(self, node: dict[str, Any]) -> CrossHit:
        """Name the hit by its title and summarize it by its whole text.

        :param node: A node of ``MemoryKG.query``'s result.
        :return: The node as a CrossHit.
        """
        return replace(
            super()._hit(node),
            name=node.get("title") or node.get("name") or node.get("id", ""),
            summary=chunk_text(node),
        )
