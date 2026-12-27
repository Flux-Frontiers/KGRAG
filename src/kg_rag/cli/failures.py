"""
failures.py

Tell the user which KGs raised during a federated query, and fail if all did.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from collections.abc import Mapping

import click
from rich.console import Console
from rich.markup import escape

from kg_rag.primitives import CrossQueryResult, CrossSnippetPack

# stderr, so that --json output stays parseable.
_console = Console(stderr=True)


def report_failed(failed: Mapping[str, str]) -> None:
    """Print one line for each KG that raised and was skipped.

    :param failed: A result's ``failed``: the error of each KG, by name.
    """
    for name, error in failed.items():
        _console.print(f"[yellow]KG '{escape(name)}' failed: {escape(error)}[/yellow]")


def fail_if_none_answered(result: CrossQueryResult | CrossSnippetPack) -> None:
    """End the command with exit status 1 if KGs raised and none answered.

    One answer is enough to succeed. A KG that answers with no hits has answered,
    and an empty registry is not a failure.

    :param result: The federated result, already passed to :func:`report_failed`.
    :raises click.ClickException: If every KG that was searched raised.
    """
    if result.failed and result.kgs_queried == 0:
        raise click.ClickException("No results: every KG that was searched failed.")
