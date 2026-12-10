"""diary_adapter.py -- KGAdapter for DiaryKG.

DiaryKG keeps the ``kg_utils.contract`` contract, so it rides the shared
:class:`~kg_rag.adapters._module_adapter.ModuleKGAdapter`. Two things are its
own: the source file it was built from, and ``info()``.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from typing import Any

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGKind


class DiaryKGAdapter(ModuleKGAdapter):
    """Adapter wrapping ``diary_kg.DiaryKG``.

    ``KGEntry.repo_path`` must point to the project root that contains
    ``.diarykg/``.  The original source file is read from
    ``KGEntry.metadata["source_file"]`` (set at registration time) and passed
    to ``DiaryKG`` as the provenance anchor. A hit's ``source_path`` is that
    original file, not a generated chunk, and its name is the entry's date.

    :param entry: KGEntry with ``kind=KGKind.DIARY``.
    """

    kg_kind = KGKind.DIARY
    module_name = "diary_kg.kg"
    class_name = "DiaryKG"
    dist_name = "diary-kg"

    def _kg_kwargs(self) -> dict[str, Any]:
        """Add the source file the diary was built from.

        :return: The paths, plus ``source_file`` from the entry's metadata.
        """
        return {**super()._kg_kwargs(), "source_file": self.entry.metadata.get("source_file")}

    def info(self) -> dict[str, Any]:
        """Return diary-specific corpus information.

        Rich introspection: temporal span, topic distribution, context
        breakdown, chunk + entry counts.  Not part of the base KGAdapter
        contract -- call directly when diary detail is needed.

        :return: Dict from ``DiaryKG.info()``.
        """
        self._load()
        return self._kg.info()
