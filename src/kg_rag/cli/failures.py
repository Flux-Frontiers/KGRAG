"""
failures.py

Tell the user which KGs raised during a federated query.

Author: Eric G. Suchanek, PhD
License: Elastic 2.0
"""

from __future__ import annotations

from collections.abc import Mapping

from rich.console import Console
from rich.markup import escape

# stderr, so that --json output stays parseable.
_console = Console(stderr=True)


def report_failed(failed: Mapping[str, str]) -> None:
    """Print one line for each KG that raised and was skipped.

    :param failed: A result's ``failed``: the error of each KG, by name.
    """
    for name, error in failed.items():
        _console.print(f"[yellow]KG '{escape(name)}' failed: {escape(error)}[/yellow]")
