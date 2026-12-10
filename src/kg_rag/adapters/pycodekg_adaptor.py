"""
pycodekg_adaptor.py

Adapter wrapping the pycode_kg.PyCodeKG class, through the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`.
"""

from __future__ import annotations

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class CodeKGAdapter(ModuleKGAdapter):
    """Adapter for PyCodeKG (Python code knowledge graphs).

    :param entry: KGEntry with kind=KGKind.CODE.
    """

    kg_kind = KGKind.CODE
    module_name = "pycode_kg"
    class_name = "PyCodeKG"
    dist_name = "pycode-kg"
    embedder_in_constructor = False
