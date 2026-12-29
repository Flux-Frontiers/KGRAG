"""
test_unservable.py

A KG registered under a kind that cannot answer must say so: at
registration, in ``kgrag list`` and in ``kgrag health``. The stub kind used
here is ``legal``, whose package ``legal_kg`` does not exist.
"""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import patch

from click.testing import CliRunner
from conftest import make_graph

from kg_rag.adapters import unservable_reason
from kg_rag.cli.main import cli
from kg_rag.primitives import KGEntry, KGKind
from kg_rag.registry import KGRegistry


def _entry(tmp_path: Path, kind: KGKind, *, built: bool) -> KGEntry:
    """Build a registry entry, with a one-node graph when *built*.

    :param tmp_path: Pytest temporary directory.
    :param kind: KG kind for the entry.
    :param built: Whether to create the graph file.
    :return: The registry entry.
    """
    repo = tmp_path / f"{kind.value}-repo"
    repo.mkdir(exist_ok=True)
    sqlite = None
    if built:
        sqlite = make_graph(repo / "graph.sqlite")
    return KGEntry(
        name=f"my-{kind.value}",
        kind=kind,
        repo_path=repo,
        venv_path=repo / ".venv",
        sqlite_path=sqlite,
    )


def _reg(tmp_path: Path) -> list[str]:
    return ["--registry", str(tmp_path / "registry.sqlite")]


class TestUnservableReason:
    def test_stub_kind_without_its_package(self, tmp_path):
        reason = unservable_reason(_entry(tmp_path, KGKind.LEGAL, built=False))
        assert reason is not None
        assert "legal_kg" in reason and "stub" in reason

    def test_backed_kind_built_can_serve(self, tmp_path):
        assert unservable_reason(_entry(tmp_path, KGKind.DOC, built=True)) is None

    def test_backed_kind_unbuilt_is_left_to_the_built_column(self, tmp_path):
        assert unservable_reason(_entry(tmp_path, KGKind.DOC, built=False)) is None

    def test_backed_kind_built_but_package_missing(self, tmp_path):
        # The one boundary faked: an uninstalled package.
        with patch.dict("sys.modules", {"doc_kg": None, "doc_kg.kg": None}):
            reason = unservable_reason(_entry(tmp_path, KGKind.DOC, built=True))
        assert reason is not None and "'doc'" in reason


class TestCliSaysSo:
    def test_register_warns_for_a_stub_kind(self, tmp_path):
        repo = tmp_path / "repo"
        repo.mkdir()
        result = CliRunner().invoke(cli, ["register", "laws", "legal", str(repo)] + _reg(tmp_path))
        assert result.exit_code == 0
        assert "Registered" in result.output
        assert "Warning" in result.output and "legal_kg" in result.output

    def test_register_is_quiet_for_a_backed_kind(self, tmp_path):
        repo = tmp_path / "repo"
        repo.mkdir()
        result = CliRunner().invoke(cli, ["register", "docs", "doc", str(repo)] + _reg(tmp_path))
        assert result.exit_code == 0
        assert "Warning" not in result.output

    def test_list_marks_the_entry(self, tmp_path):
        with KGRegistry(db_path=tmp_path / "registry.sqlite") as reg:
            reg.register(_entry(tmp_path, KGKind.LEGAL, built=True))
            reg.register(_entry(tmp_path, KGKind.DOC, built=True))
        result = CliRunner().invoke(cli, ["list"] + _reg(tmp_path))
        assert result.exit_code == 0
        assert "1 cannot answer queries" in result.output
        assert "my-legal" in result.output.split("cannot answer queries")[1]
        assert "my-doc" not in result.output.split("cannot answer queries")[1]

    def test_health_reports_it(self, tmp_path):
        with KGRegistry(db_path=tmp_path / "registry.sqlite") as reg:
            reg.register(_entry(tmp_path, KGKind.LEGAL, built=True))
        result = CliRunner().invoke(cli, ["health", "--json"] + _reg(tmp_path))
        issues = json.loads(result.output)["issues"]
        assert [(i["check"], i["target"], i["severity"]) for i in issues] == [
            ("unservable", "my-legal", "critical")
        ]
