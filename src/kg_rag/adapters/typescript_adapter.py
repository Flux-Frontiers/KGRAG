"""typescript_adapter.py -- KGAdapter for TypeScriptKG.

Wraps ``tscode_kg.TypeScriptKG``, the TypeScript/JavaScript port of PyCodeKG,
through the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class TypeScriptKGAdapter(ModuleKGAdapter):
    """Adapter for TypeScriptKG (TypeScript/JavaScript code knowledge graphs).

    :param entry: KGEntry with ``kind=KGKind.TYPESCRIPT``.
    """

    kg_kind = KGKind.TYPESCRIPT
    module_name = "tscode_kg"
    class_name = "TypeScriptKG"
    dist_name = "tscode-kg"
    embedder_in_constructor = False
