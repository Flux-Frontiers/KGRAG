"""genealogy_adapter.py -- KGAdapter for GenealogyKG.

Wraps the ``genealogy_kg.GenealogyKG`` class through the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`. Surfaces a
genealogical knowledge graph -- people, families, events, places and sources
built from a GEDCOM file -- through the standard KGRAG federation interface,
and draws it in the visualizer as a descent chart or a family network.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from typing import Any

from kg_utils.stats import flat_stats

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind
from kg_rag.viz import DisplayMode, RenderBackend, Viewport


class GenealogyKGAdapter(ModuleKGAdapter):
    """Adapter wrapping the ``genealogy_kg.GenealogyKG`` class.

    :param entry: KGEntry with ``kind=KGKind.GENEALOGY``.
    """

    kg_kind = KGKind.GENEALOGY
    module_name = "genealogy_kg"
    class_name = "GenealogyKG"
    dist_name = "genealogy-kg"
    embedder_in_constructor = False

    def stats(self) -> dict[str, Any]:
        """Standard envelope plus person and family counts.

        :return: The shared envelope from the base adapter, with
            ``person_count`` and ``family_count``.
        """
        s = super().stats()
        if "error" in s:
            return s
        by_kind = s.get("nodes", {}).get("by_kind", {})
        s["person_count"] = by_kind.get("person", 0)
        s["family_count"] = by_kind.get("family", 0)
        return s

    def _display_root(self) -> str | None:
        """Return the person a family tree should be rooted at.

        The first person with no known parents -- a progenitor, which is what
        a descent chart wants at its top. Store order is GEDCOM file order, so
        the choice is deterministic for a given file.

        :return: A ``person:`` node id, or ``None`` when the graph has nobody.
        """
        people = self._kg.store.query_nodes(kinds=["person"])
        if not people:
            return None
        for person in people:
            if not self._kg.store.callers_of(person["id"], rel="PARENT_OF"):
                return str(person["id"])
        return str(people[0]["id"])

    def display(self, viewport: Viewport) -> None:
        """Render the genealogy graph into a KGRAG viewport.

        ``SEMANTIC`` draws the descent chart from a progenitor, and
        ``ONTOLOGICAL`` draws the person/family network. Both need
        genealogy-kg's ``viz`` extra; without it, or on a non-Streamlit
        backend, this falls back to the base placeholder card.

        :param viewport: The display region to render into. Never raises; a
            failure renders an error card inside the viewport instead.
        """
        if viewport.backend != RenderBackend.STREAMLIT:
            self._display_stub(viewport)
            return
        try:
            # pylint: disable=import-outside-toplevel
            import streamlit as st
            import streamlit.components.v1 as components
            from genealogy_kg import viz as render

            # pylint: enable=import-outside-toplevel
            self._load()
            root = viewport.metadata.get("root_id") or self._display_root()
            if root is None:
                with viewport.container:
                    st.info(f"`{self.entry.name}` holds no people to draw.")
                return

            height = viewport.height or 600
            with viewport.container:
                if viewport.mode == DisplayMode.ONTOLOGICAL:
                    components.html(
                        render.network_html(self._kg.store, root_id=root, height=f"{height}px"),
                        height=height,
                    )
                else:
                    st.plotly_chart(
                        render.pedigree_figure(self._kg.store, root),
                        use_container_width=True,
                    )
        except ImportError:
            self._display_stub(viewport)
        except Exception as exc:  # pylint: disable=broad-exception-caught
            try:
                viewport.container.error(f"GenealogyKG display failed: {exc}")
            except Exception:  # pylint: disable=broad-exception-caught
                pass

    def _collect_snapshot_metrics(self) -> dict[str, Any]:
        """Return genealogy-specific metrics for the snapshot."""
        try:
            self._load()
            s = flat_stats(self.fleet_stats())
            counts = s.get("node_counts", {})
            return {
                "total_nodes": s.get("total_nodes", 0),
                "total_edges": s.get("total_edges", 0),
                "person_count": counts.get("person", 0),
                "family_count": counts.get("family", 0),
            }
        except Exception:  # pylint: disable=broad-exception-caught
            return {}
