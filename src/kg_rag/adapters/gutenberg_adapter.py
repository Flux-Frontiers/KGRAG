"""
gutenberg_adapter.py

KGAdapter for GutenbergKG -- Project Gutenberg book corpus.

A GutenbergKG is a DocKG built by the ``gutenberg_kg`` ingest pipeline, so
this is :class:`~kg_rag.adapters.dockg_adapter.DocKGAdapter` under its own
kind and default store directory. Corpus-wide status and snapshots belong to
``gutenkg`` itself.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from kg_rag.adapters.dockg_adapter import DocKGAdapter
from kg_rag.primitives import KGKind


class GutenbergKGAdapter(DocKGAdapter):
    """Adapter for GutenbergKG -- Project Gutenberg book and literature corpus.

    Each registered KG entry points to one DocKG-compatible ``graph.sqlite``
    (typically at ``<corpus-dir>/.dockg/graph.sqlite``). With no path
    recorded, falls back to ``<repo>/.gutenbergkg/graph.sqlite``.

    :param entry: A KGEntry instance with ``kind=KGKind.GUTENBERG``.
    """

    kg_kind = KGKind.GUTENBERG
    store_dir = ".gutenbergkg"
    title = "GutenbergKG"
