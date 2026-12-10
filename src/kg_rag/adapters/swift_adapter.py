"""swift_adapter.py -- KGAdapter for SwiftKG.

Wraps ``swift_kg.SwiftKG``, the Swift port of PyCodeKG, through the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class SwiftKGAdapter(ModuleKGAdapter):
    """Adapter for SwiftKG (Swift code knowledge graphs).

    :param entry: KGEntry with ``kind=KGKind.SWIFT``.
    """

    kg_kind = KGKind.SWIFT
    module_name = "swift_kg"
    class_name = "SwiftKG"
    dist_name = "swift-kg"
    embedder_in_constructor = False
