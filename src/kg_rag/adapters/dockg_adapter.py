"""dockg_adapter.py -- KGAdapter for DocKG.

DocKG keeps the ``kg_utils.contract`` contract, so it rides the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`. Two things are its
own: it narrows a query to a subtree or to node kinds itself, and a hit is
summarized by its chunk's whole text.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any, ClassVar

from kg_rag.adapters._module_adapter import ModuleKGAdapter, chunk_text
from kg_rag.primitives import CrossHit, KGKind, QueryScope


class DocKGAdapter(ModuleKGAdapter):
    """Adapter for DocKG (document/markdown knowledge graphs).

    :param entry: KGEntry with kind=KGKind.DOC.
    """

    supports_scope = True
    kg_kind = KGKind.DOC
    module_name = "doc_kg.kg"
    class_name = "DocKG"
    dist_name = "doc-kg"
    #: Store directory under the corpus root when the entry records no db path.
    store_dir: ClassVar[str] = ".dockg"

    def _kg_kwargs(self) -> dict[str, Any]:
        """Point an entry with no db path at :attr:`store_dir`.

        ``vectors_path`` stays ``None`` when unrecorded, so doc-kg derives the
        sidecar (``<corpus>/.dockg/vectors.sqlite``).

        :return: The paths, with ``db_path`` always set.
        """
        kwargs = super()._kg_kwargs()
        if kwargs["db_path"] is None:
            kwargs["db_path"] = str(self.entry.repo_path / self.store_dir / "graph.sqlite")
        return kwargs

    def _query_kwargs(self, scope: QueryScope | None) -> dict[str, Any]:
        """Push a subtree or node-kind scope down into DocKG's retrieval.

        :param scope: The caller's scope, or ``None``.
        :return: ``source_path_prefixes`` and ``node_kinds``, where set.
        """
        return self._doc_scope_kwargs(scope)

    def _hit(self, node: dict[str, Any]) -> CrossHit:
        """Summarize the hit by its whole text.

        :param node: A node of ``DocKG.query``'s result.
        :return: The node as a CrossHit.
        """
        return replace(super()._hit(node), summary=chunk_text(node))
