"""Adapters for individual KG backends."""

import importlib.util

from kg_rag.adapters._stub_adapter import StubKGAdapter
from kg_rag.adapters.agent_adapter import AgentKGAdapter
from kg_rag.adapters.base import KGAdapter
from kg_rag.adapters.connectome_adapter import ConnectomeKGAdapter
from kg_rag.adapters.diary_adapter import DiaryKGAdapter
from kg_rag.adapters.disulfide_adapter import DisulfideKGAdapter
from kg_rag.adapters.dockg_adapter import DocKGAdapter
from kg_rag.adapters.ftree_adapter import FTreeKGAdapter
from kg_rag.adapters.genealogy_adapter import GenealogyKGAdapter
from kg_rag.adapters.gutenberg_adapter import GutenbergKGAdapter
from kg_rag.adapters.legal_adapter import LegalKGAdapter
from kg_rag.adapters.memory_adapter import MemoryKGAdapter
from kg_rag.adapters.metakg_adapter import MetaKGAdapter
from kg_rag.adapters.pdbfile_adapter import PDBFileKGAdapter
from kg_rag.adapters.person_adapter import PersonKGAdapter
from kg_rag.adapters.pycodekg_adaptor import CodeKGAdapter
from kg_rag.adapters.swift_adapter import SwiftKGAdapter
from kg_rag.adapters.typescript_adapter import TypeScriptKGAdapter
from kg_rag.adapters.vault_adapter import VaultKGAdapter
from kg_rag.adapters.verse_adapter import VerseKGAdapter
from kg_rag.primitives import KGKind


def make_adapter(entry, embedder=None) -> KGAdapter:
    """Factory: return the correct adapter for a KGEntry.

    :param entry: A KGEntry instance.
    :param embedder: Optional :class:`~kg_rag.embed.Embedder` to inject into
        the underlying KG backend, overriding its default sentence-transformers
        model.  Pass a :class:`~kg_rag.embed.LlamaCppEmbedder` here to enable
        llama.cpp-based embedding on ARM / Raspberry Pi.
    :return: The appropriate KGAdapter subclass.
    :raises ValueError: If the KGKind is unknown.
    """
    _map = {
        KGKind.CODE: CodeKGAdapter,
        KGKind.DOC: DocKGAdapter,
        KGKind.META: MetaKGAdapter,
        KGKind.DIARY: DiaryKGAdapter,
        KGKind.VERSE: VerseKGAdapter,
        KGKind.MEMORY: MemoryKGAdapter,
        KGKind.DISULFIDE: DisulfideKGAdapter,
        KGKind.PDBFILE: PDBFileKGAdapter,
        KGKind.LEGAL: LegalKGAdapter,
        KGKind.PERSON: PersonKGAdapter,
        KGKind.AGENT: AgentKGAdapter,
        KGKind.FILETREE: FTreeKGAdapter,
        KGKind.GUTENBERG: GutenbergKGAdapter,
        KGKind.GENEALOGY: GenealogyKGAdapter,
        KGKind.CONNECTOME: ConnectomeKGAdapter,
        KGKind.SWIFT: SwiftKGAdapter,
        KGKind.TYPESCRIPT: TypeScriptKGAdapter,
        KGKind.VAULT: VaultKGAdapter,
    }
    cls = _map.get(entry.kind)
    if cls is None:
        raise ValueError(f"Unknown KGKind: {entry.kind}")
    return cls(entry, embedder=embedder)  # type: ignore[abstract]


def unservable_reason(entry) -> str | None:
    """Say why a registered KG cannot answer queries, or return ``None``.

    An adapter that cannot serve returns empty results without an error, so
    a KG registered under it looks valid and answers nothing. A stub kind
    cannot serve while its backing package is missing, built or not. A
    backed kind is judged only once built: registering ahead of a build is
    normal, and ``kgrag list`` already shows what is unbuilt.

    :param entry: A KGEntry instance.
    :return: A one-line reason, or ``None`` if the KG can serve or is unbuilt.
    """
    adapter = make_adapter(entry)
    kind = entry.kind.value
    if isinstance(adapter, StubKGAdapter):
        pkg = adapter._pkg_name  # pylint: disable=protected-access
        if not pkg or importlib.util.find_spec(pkg) is None:
            return (
                f"kind {kind!r} has only a stub adapter and its package "
                f"{pkg or '(none)'!r} is not installed; queries return nothing"
            )
        return None
    if entry.is_built and not adapter.is_available():
        return (
            f"built, but the {kind!r} adapter reports it unavailable (is its "
            "package installed?); queries return nothing"
        )
    return None


__all__ = [
    "KGAdapter",
    "StubKGAdapter",
    "unservable_reason",
    "CodeKGAdapter",
    "DocKGAdapter",
    "MetaKGAdapter",
    "DiaryKGAdapter",
    "VerseKGAdapter",
    "MemoryKGAdapter",
    "DisulfideKGAdapter",
    "PDBFileKGAdapter",
    "LegalKGAdapter",
    "AgentKGAdapter",
    "PersonKGAdapter",
    "FTreeKGAdapter",
    "GutenbergKGAdapter",
    "GenealogyKGAdapter",
    "ConnectomeKGAdapter",
    "SwiftKGAdapter",
    "TypeScriptKGAdapter",
    "VaultKGAdapter",
    "make_adapter",
]
