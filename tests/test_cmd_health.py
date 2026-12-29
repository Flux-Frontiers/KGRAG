"""
test_cmd_health.py

Tests for `kgrag health` — the full-stack registry health command.

All tests use an isolated temp registry via --registry so they never
touch ~/.kgrag.
"""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch

from click.testing import CliRunner
from conftest import make_graph

from kg_rag.cli.cmd_health import _build_cmd
from kg_rag.cli.main import cli
from kg_rag.corpus_registry import CorpusRegistry
from kg_rag.primitives import CorpusEntry, KGEntry, KGKind
from kg_rag.registry import KGRegistry

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _runner() -> CliRunner:
    return CliRunner()


def _reg_args(db: Path) -> list[str]:
    return ["--registry", str(db)]


def _reg_db(tmp_path: Path) -> Path:
    return tmp_path / "registry.sqlite"


def _make_built_entry(tmp_path: Path, name: str, kind: KGKind = KGKind.CODE) -> KGEntry:
    """Create a KGEntry whose graph holds a node."""
    repo = tmp_path / name
    repo.mkdir(exist_ok=True)
    marker = repo / f".{kind.value}kg"
    marker.mkdir(exist_ok=True)
    sqlite = make_graph(marker / "graph.sqlite")
    return KGEntry(
        name=name,
        kind=kind,
        repo_path=repo,
        venv_path=repo / ".venv",
        sqlite_path=sqlite,
    )


def _make_unbuilt_entry(tmp_path: Path, name: str, kind: KGKind = KGKind.CODE) -> KGEntry:
    """Create a KGEntry with no SQLite file (is_built=False)."""
    repo = tmp_path / name
    repo.mkdir(exist_ok=True)
    return KGEntry(
        name=name,
        kind=kind,
        repo_path=repo,
        venv_path=repo / ".venv",
        sqlite_path=None,
    )


# ---------------------------------------------------------------------------
# Basic invocation
# ---------------------------------------------------------------------------


class TestHealthBasic:
    def test_help(self):
        result = _runner().invoke(cli, ["health", "--help"])
        assert result.exit_code == 0
        assert "health" in result.output.lower()

    def test_empty_registry_is_healthy(self, tmp_path):
        db = _reg_db(tmp_path)
        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "passed" in result.output.lower() or "healthy" in result.output.lower()

    def test_all_built_is_healthy(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_built_entry(tmp_path, "my-code")
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "passed" in result.output.lower() or "healthy" in result.output.lower()


# ---------------------------------------------------------------------------
# Unbuilt KG detection
# ---------------------------------------------------------------------------


class TestHealthUnbuilt:
    def test_detects_unbuilt_kg(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code")
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "unbuilt" in result.output
        assert "stale-code" in result.output

    def test_suggests_build_command(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert "pycodekg build" in result.output

    def test_doc_kg_suggests_dockg_build(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-doc", kind=KGKind.DOC)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert "dockg build" in result.output


# ---------------------------------------------------------------------------
# Missing repo path (critical)
# ---------------------------------------------------------------------------


class TestHealthMissingRepo:
    def test_detects_missing_repo(self, tmp_path):
        db = _reg_db(tmp_path)
        # Register with a path that doesn't exist
        ghost_repo = tmp_path / "ghost"
        entry = KGEntry(
            name="ghost-kg",
            kind=KGKind.CODE,
            repo_path=ghost_repo,
            venv_path=ghost_repo / ".venv",
        )
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "missing_repo" in result.output
        assert "ghost-kg" in result.output
        assert "critical" in result.output.lower() or "✖" in result.output

    def test_nudges_toward_fix(self, tmp_path):
        """Auto-fixable issues should display the --fix nudge, not a manual cmd."""
        db = _reg_db(tmp_path)
        ghost_repo = tmp_path / "ghost"
        entry = KGEntry(
            name="ghost-kg",
            kind=KGKind.CODE,
            repo_path=ghost_repo,
            venv_path=ghost_repo / ".venv",
        )
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        # auto-fixable: nudge shown, not a manual command block
        assert "auto-repair" in result.output or "--fix" in result.output

    def test_fix_unregisters_with_confirmation(self, tmp_path):
        db = _reg_db(tmp_path)
        ghost_repo = tmp_path / "ghost"
        entry = KGEntry(
            name="ghost-kg",
            kind=KGKind.CODE,
            repo_path=ghost_repo,
            venv_path=ghost_repo / ".venv",
        )
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        # Provide 'y' to the confirmation prompt
        result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")
        assert result.exit_code == 0
        assert "Unregistered" in result.output or "fixed" in result.output

        # Confirm it's actually gone
        with KGRegistry(db_path=db) as reg:
            assert reg.get("ghost-kg") is None

    def test_fix_skips_if_declined(self, tmp_path):
        db = _reg_db(tmp_path)
        ghost_repo = tmp_path / "ghost"
        entry = KGEntry(
            name="ghost-kg",
            kind=KGKind.CODE,
            repo_path=ghost_repo,
            venv_path=ghost_repo / ".venv",
        )
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="n\n")
        assert result.exit_code == 0
        # Still present
        with KGRegistry(db_path=db) as reg:
            assert reg.get("ghost-kg") is not None


# ---------------------------------------------------------------------------
# Stale index paths
# ---------------------------------------------------------------------------


class TestHealthStalePaths:
    def test_detects_stale_sqlite(self, tmp_path):
        db = _reg_db(tmp_path)
        repo = tmp_path / "myrepo"
        repo.mkdir()
        entry = KGEntry(
            name="stale-sqlite",
            kind=KGKind.CODE,
            repo_path=repo,
            venv_path=repo / ".venv",
            sqlite_path=repo / ".pycodekg" / "graph.sqlite",  # path set but file absent
        )
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "stale_sqlite" in result.output
        assert "stale-sqlite" in result.output

    def _doc_entry(self, tmp_path, *, lancedb: bool, vectors: bool) -> KGEntry:
        repo = tmp_path / "corpus"
        db_dir = repo / ".dockg"
        db_dir.mkdir(parents=True)
        sqlite = make_graph(db_dir / "graph.sqlite")
        if lancedb:
            (db_dir / "lancedb").mkdir()
        if vectors:
            (db_dir / "vectors.sqlite").touch()
        return KGEntry(
            name="old-docs",
            kind=KGKind.DOC,
            repo_path=repo,
            venv_path=repo / ".venv",
            sqlite_path=sqlite,
        )

    def test_detects_a_lancedb_only_store(self, tmp_path):
        """LanceDB is no longer read: a store holding only lancedb/ needs a rebuild."""
        db = _reg_db(tmp_path)
        with KGRegistry(db_path=db) as reg:
            reg.register(self._doc_entry(tmp_path, lancedb=True, vectors=False))

        result = _runner().invoke(cli, ["health", "--json"] + _reg_args(db))
        assert result.exit_code == 0
        issue = next(i for i in json.loads(result.output)["issues"] if i["check"] == "lancedb_only")
        assert issue["target"] == "old-docs" and "dockg build" in (issue["fix_cmd"] or "")

    def test_a_stale_lancedb_beside_vectors_is_not_a_finding(self, tmp_path):
        db = _reg_db(tmp_path)
        with KGRegistry(db_path=db) as reg:
            reg.register(self._doc_entry(tmp_path, lancedb=True, vectors=True))

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "lancedb_only" not in result.output


# ---------------------------------------------------------------------------
# Corpus checks
# ---------------------------------------------------------------------------


class TestHealthCorpus:
    def test_detects_broken_corpus_ref(self, tmp_path):
        db = _reg_db(tmp_path)
        # Create a corpus that references a KG UUID that doesn't exist
        fake_id = "00000000-0000-0000-0000-000000000000"
        corpus = CorpusEntry(name="my-corpus", kg_ids=[fake_id])
        with CorpusRegistry(db_path=db) as corp_reg:
            corp_reg.create(corpus)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "corpus_broken_ref" in result.output
        assert "my-corpus" in result.output

    def test_fix_removes_broken_corpus_ref(self, tmp_path):
        db = _reg_db(tmp_path)
        fake_id = "00000000-0000-0000-0000-000000000000"
        corpus = CorpusEntry(name="my-corpus", kg_ids=[fake_id])
        with CorpusRegistry(db_path=db) as corp_reg:
            corp_reg.create(corpus)

        result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db))
        assert result.exit_code == 0
        assert "fixed" in result.output or "Removed" in result.output

        with CorpusRegistry(db_path=db) as corp_reg:
            updated = corp_reg.get("my-corpus")
            assert updated is not None
            assert fake_id not in updated.kg_ids

    def test_detects_corpus_unbuilt_member(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "unbuilt-member")
        with KGRegistry(db_path=db) as kg_reg:
            kg_reg.register(entry)
            registered = kg_reg.get("unbuilt-member")

        corpus = CorpusEntry(name="my-corpus", kg_ids=[registered.id])
        with CorpusRegistry(db_path=db) as corp_reg:
            corp_reg.create(corpus)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "corpus_unbuilt_member" in result.output
        assert "my-corpus" in result.output

    def test_healthy_corpus_no_issues(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_built_entry(tmp_path, "good-member")
        with KGRegistry(db_path=db) as kg_reg:
            kg_reg.register(entry)
            registered = kg_reg.get("good-member")

        corpus = CorpusEntry(name="good-corpus", kg_ids=[registered.id])
        with CorpusRegistry(db_path=db) as corp_reg:
            corp_reg.create(corpus)

        result = _runner().invoke(cli, ["health"] + _reg_args(db))
        assert result.exit_code == 0
        assert "passed" in result.output.lower() or "healthy" in result.output.lower()


# ---------------------------------------------------------------------------
# JSON output
# ---------------------------------------------------------------------------


class TestHealthJSON:
    def test_json_empty_registry(self, tmp_path):
        db = _reg_db(tmp_path)
        result = _runner().invoke(cli, ["health", "--json"] + _reg_args(db))
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert data["issues"] == []
        assert data["total_kgs"] == 0

    def test_json_reports_issues(self, tmp_path):
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "unbuilt")
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        result = _runner().invoke(cli, ["health", "--json"] + _reg_args(db))
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert len(data["issues"]) == 1
        assert data["issues"][0]["check"] == "unbuilt"
        assert data["issues"][0]["target"] == "unbuilt"
        assert data["issues"][0]["severity"] == "warning"

    def test_json_fix_log_populated(self, tmp_path):
        db = _reg_db(tmp_path)
        fake_id = "00000000-0000-0000-0000-000000000000"
        corpus = CorpusEntry(name="corp", kg_ids=[fake_id])
        with CorpusRegistry(db_path=db) as corp_reg:
            corp_reg.create(corpus)

        result = _runner().invoke(cli, ["health", "--fix", "--json"] + _reg_args(db))
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert len(data["fixed"]) == 1
        assert len(data["issues"]) == 0


# ---------------------------------------------------------------------------
# Subprocess execution (--fix with build commands)
# ---------------------------------------------------------------------------


def _make_proc(returncode: int = 0, output: str = "build ok\n") -> MagicMock:
    """Return a mock Popen object that streams *output* and exits with *returncode*."""
    proc = MagicMock()
    proc.stdout = iter(output.splitlines(keepends=True))
    proc.returncode = returncode
    proc.wait.return_value = None
    return proc


class TestHealthFixSubprocess:
    def test_fix_runs_build_command_on_unbuilt_kg(self, tmp_path):
        """--fix should invoke the build command for an unbuilt KG."""
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        with patch("subprocess.Popen", return_value=_make_proc(0)) as mock_popen:
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")

        assert result.exit_code == 0
        mock_popen.assert_called_once()
        called_cmd = mock_popen.call_args[0][0]
        assert called_cmd[0] == "pycodekg"  # renamed binary; no `codekg` since 0.14
        assert "build" in called_cmd

    def test_fix_shows_streaming_output(self, tmp_path):
        """Build command output lines should appear in the terminal."""
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        fake_output = "Indexing modules…\nDone — 42 nodes\n"
        with patch("subprocess.Popen", return_value=_make_proc(0, fake_output)):
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")

        assert "Indexing modules" in result.output
        assert "Done" in result.output

    def test_fix_reports_success(self, tmp_path):
        """A successful build should print the green checkmark summary."""
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        with patch("subprocess.Popen", return_value=_make_proc(0)):
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")

        assert "✔" in result.output or "fixed" in result.output.lower()

    def test_fix_reports_failure(self, tmp_path):
        """A failed build (non-zero exit) should surface an error line."""
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        with patch("subprocess.Popen", return_value=_make_proc(1, "error!\n")):
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")

        assert result.exit_code == 0  # health command itself doesn't fail
        assert "✖" in result.output or "exit 1" in result.output

    def test_fix_skips_build_when_declined(self, tmp_path):
        """Answering 'n' to the confirmation should not spawn a subprocess."""
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        with patch("subprocess.Popen") as mock_popen:
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="n\n")

        assert result.exit_code == 0
        mock_popen.assert_not_called()

    def test_fix_deduplicates_same_build_command(self, tmp_path):
        """Two issues sharing an identical fix_cmd should trigger only one subprocess."""
        db = _reg_db(tmp_path)
        repo = tmp_path / "myrepo"
        repo.mkdir()
        # SQLite path registered but missing → stale_sqlite
        # Vector store registered but missing → stale_vectors
        # Both map to the same "pycodekg build --repo ..." command.
        db_dir = repo / ".pycodekg"
        db_dir.mkdir()
        sqlite = db_dir / "graph.sqlite"
        sqlite.touch()  # exists → is_built = True; stale checks proceed
        entry = KGEntry(
            name="dual-stale",
            kind=KGKind.CODE,
            repo_path=repo,
            venv_path=repo / ".venv",
            sqlite_path=repo / ".pycodekg" / "nope.sqlite",  # missing
            vectors_path=db_dir / "vectors.sqlite",  # missing
        )
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        with patch("subprocess.Popen", return_value=_make_proc(0)) as mock_popen:
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")

        assert result.exit_code == 0
        # Same fix_cmd for both stale issues → executed exactly once
        assert mock_popen.call_count == 1

    def test_fix_command_not_found_handled(self, tmp_path):
        """A missing executable should not crash the health command."""
        db = _reg_db(tmp_path)
        entry = _make_unbuilt_entry(tmp_path, "stale-code", kind=KGKind.CODE)
        with KGRegistry(db_path=db) as reg:
            reg.register(entry)

        with patch("subprocess.Popen", side_effect=FileNotFoundError):
            result = _runner().invoke(cli, ["health", "--fix"] + _reg_args(db), input="y\n")

        assert result.exit_code == 0
        assert "not found" in result.output


# ---------------------------------------------------------------------------
# Build command
# ---------------------------------------------------------------------------


def test_code_build_cmd_uses_pycodekg_binary(tmp_path):
    """pycode-kg ships `pycodekg`; there has been no `codekg` binary since 0.14."""
    assert _build_cmd("code", tmp_path).startswith("pycodekg build")


def test_typescript_build_cmd_uses_tscodekg_binary(tmp_path):
    """The kind is ``typescript``, but the console script is ``tscodekg``."""
    assert _build_cmd("typescript", tmp_path) == f"tscodekg build --repo {tmp_path}"
