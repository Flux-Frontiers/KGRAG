"""
retrieval.py

Federated passage retrieval shared by CLI commands that ground an LLM call in
registered KGs (``kgrag synthesize``).
"""

from __future__ import annotations

import sys

import click
from rich.console import Console

from kg_rag.cli.failures import fail_if_none_answered, report_failed
from kg_rag.orchestrator import KGRAG
from kg_rag.primitives import CrossSnippet, KGKind

console = Console()


def retrieve_snippets(
    kg: KGRAG,
    query_text: str,
    *,
    k: int,
    kinds: list[KGKind] | None,
    corpus: str | None,
    context_lines: int,
    max_context: int,
) -> tuple[list[CrossSnippet], int]:
    """Retrieve the top passages for a query from all registered KGs or one corpus.

    A KG that raises is named on stderr and skipped, as in ``kgrag pack``.

    :param kg: Open KGRAG orchestrator for the registry.
    :param query_text: Natural-language query.
    :param k: Snippets per KG.
    :param kinds: Keep only KGs of these kinds, or None for all.
    :param corpus: Corpus name to scope retrieval to, or None for all KGs.
    :param context_lines: Lines of surrounding context per snippet.
    :param max_context: Most snippets to return (top-N by score).
    :return: ``(snippets, kgs_queried)``. Each snippet's ``kg_kind`` names
        the kind of KG it came from.
    :raises click.ClickException: If ``corpus`` is not in the registry, or if
        every KG searched raised.
    """
    if corpus:
        try:
            entries = kg._resolve_corpus_entries(corpus)  # pylint: disable=protected-access
        except KeyError:
            raise click.ClickException(f"Corpus not found: {corpus!r}") from None
        if not entries:
            console.print(f"[yellow]Corpus {corpus!r} has no registered KGs.[/yellow]")
            sys.exit(0)
        if kinds:
            entries = [e for e in entries if e.kind in kinds]
        result = kg._federate_pack(  # pylint: disable=protected-access
            entries, query_text, k=k, context=context_lines, semantic_floor=0.0
        )
    else:
        result = kg.pack(query_text, k=k, context=context_lines, kinds=kinds)
    report_failed(result.failed)
    fail_if_none_answered(result)
    return result.snippets[:max_context], result.kgs_queried
