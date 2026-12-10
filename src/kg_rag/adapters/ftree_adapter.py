"""ftree_adapter.py -- KGAdapter for FileTreeKG.

Wraps the ``ftree_kg.FileTreeKG`` class. Surfaces a file-system / repository
structure graph (directories, files, modules, dependency and import edges)
through the standard KGRAG federation interface. FileTreeKG keeps the
``kg_utils.contract`` contract, so it rides the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class FTreeKGAdapter(ModuleKGAdapter):
    """Adapter wrapping the ``ftree_kg.FileTreeKG`` class.

    :param entry: KGEntry with ``kind=KGKind.FILETREE``.
    """

    kg_kind = KGKind.FILETREE
    module_name = "ftree_kg"
    class_name = "FileTreeKG"
    dist_name = "ftree-kg"
