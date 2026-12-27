"""A KG that raises during a query is named, with its error, wherever results are shown.

Permissive mode skips it, which is right, but used to say nothing. If it was
the only KG, the CLI then claimed that no KG was registered.
"""

from __future__ import annotations

import json
from unittest.mock import patch

import httpx
import pytest
from click.testing import CliRunner

from kg_rag.cli.main import cli
from kg_rag.cli.retrieval import retrieve_snippets
from kg_rag.corpus_registry import CorpusRegistry
from kg_rag.federation import Federation
from kg_rag.orchestrator import KGRAG
from kg_rag.person_registry import PersonCorpusRegistry
from kg_rag.primitives import (
    CorpusEntry,
    CrossHit,
    CrossSnippet,
    KGEntry,
    KGKind,
    PersonCorpusEntry,
)
from kg_rag.registry import KGRegistry

ERROR = "OperationalError: no such table: [nodes]"


class OperationalError(Exception):
    """Named like sqlite3's, so the reported text reads as a user would see it."""


class _Adapter:
    supports_scope = False

    def __init__(self, entry: KGEntry) -> None:
        self.entry = entry

    def is_available(self) -> bool:
        return True

    def _check(self) -> None:
        if self.entry.name == "broken":
            raise OperationalError("no such table: [nodes]")

    def query(self, q, **_):
        self._check()
        return [
            CrossHit(
                "sound",
                KGKind.DOC,
                "n1",
                "harbor[bay]",
                "chunk",
                0.8,
                "text [/b] dict[str]",
                "a.md",
                metadata={"occurred_start": "1666-09-02"},
            )
        ]

    def pack(self, q, **_):
        self._check()
        return [
            CrossSnippet(
                "sound", KGKind.DOC, "n1", "a.md", "The harbor was full of ships[0] that day."
            )
        ]


@pytest.fixture(autouse=True)
def _adapters():
    with patch(
        "kg_rag.orchestrator.make_adapter", side_effect=lambda e, embedder=None: _Adapter(e)
    ):
        yield


@pytest.fixture
def registry(tmp_path):
    """Register KGs by name; a corpus ``all`` and a person ``someone`` hold them."""

    def make(*names: str) -> str:
        path = tmp_path / "registry.sqlite"
        with KGRegistry(db_path=path) as reg, CorpusRegistry(db_path=path) as corpora:
            entries = [
                KGEntry(name=n, kind=KGKind.DOC, repo_path=tmp_path, venv_path=tmp_path)
                for n in names
            ]
            for entry in entries:
                reg.register(entry)
            corpora.create(CorpusEntry(name="all", kg_ids=[e.id for e in entries]))
        with PersonCorpusRegistry(db_path=path) as people:
            people.create(PersonCorpusEntry(name="someone", kg_ids=[e.id for e in entries]))
        return str(path)

    return make


def test_the_results_carry_the_failure_and_the_other_hits(registry):
    with KGRAG(registry_path=registry("broken", "sound")) as rag:
        for result in (rag.query("harbor"), rag.pack("harbor")):
            assert result.failed == {"broken": ERROR}
            assert result.kgs_queried == 1


def test_nothing_failed_is_empty(registry):
    with KGRAG(registry_path=registry("sound")) as rag:
        assert rag.query("harbor").failed == {}
        assert "failed" not in rag.pack("harbor").render()


def test_a_rendered_pack_says_what_it_is_missing(registry):
    with KGRAG(registry_path=registry("broken", "sound")) as rag:
        text = rag.pack("harbor").render()
    assert "The harbor was full of ships[0] that day." in text
    assert f"`broken`: {ERROR}" in text


COMMANDS = [
    ["query"],
    ["pack"],
    ["timeline"],
    ["corpus", "query", "all"],
    ["corpus", "pack", "all"],
    ["corpus", "person", "query", "someone"],
    ["corpus", "person", "pack", "someone"],
]
JSON_COMMANDS = [c for c in COMMANDS if "pack" not in c]


@pytest.mark.parametrize("command", COMMANDS, ids=" ".join)
def test_a_command_names_the_kg_and_the_error(registry, command):
    result = CliRunner().invoke(cli, [*command, "harbor", "--registry", registry("broken")])
    assert result.exit_code == 1
    said = " ".join(result.output.split())
    assert "broken" in said and ERROR in said
    assert "Register and build some first" not in said


@pytest.mark.parametrize("command", JSON_COMMANDS, ids=" ".join)
def test_json_output_stays_json(registry, command):
    args = [*command, "harbor", "--json", "--registry", registry("broken", "sound")]
    result = CliRunner().invoke(cli, args)
    json.loads(result.stdout)
    assert "broken" in result.stderr


@pytest.mark.parametrize("command", COMMANDS, ids=" ".join)
def test_a_command_with_one_answer_succeeds(registry, command):
    args = [*command, "harbor", "--registry", registry("broken", "sound")]
    assert CliRunner().invoke(cli, args).exit_code == 0


@pytest.mark.parametrize("command", JSON_COMMANDS, ids=" ".join)
@pytest.mark.parametrize("kgs, status", [(["broken"], 1), ([], 0)], ids=["all-failed", "no-kgs"])
def test_json_output_stays_json_with_no_answer(registry, command, kgs, status):
    args = [*command, "harbor", "--json", "--registry", registry(*kgs)]
    result = CliRunner().invoke(cli, args)
    assert result.exit_code == status
    data = json.loads(result.stdout)
    if command == ["query"]:
        assert data == []
    else:
        assert data["failed"] == dict.fromkeys(kgs, ERROR)


@pytest.mark.parametrize("command", [c for c in COMMANDS if "pack" in c], ids=" ".join)
def test_a_failed_pack_leaves_the_file_alone(registry, tmp_path, command):
    out = tmp_path / "pack.md"
    out.write_text("yesterday's pack")
    args = [*command, "harbor", "--out", str(out), "--registry", registry("broken")]
    assert CliRunner().invoke(cli, args).exit_code == 1
    assert out.read_text() == "yesterday's pack"


@pytest.mark.parametrize("command", JSON_COMMANDS, ids=" ".join)
def test_a_table_keeps_bracketed_text(registry, command):
    args = [*command, "list[str] [/end]", "--registry", registry("sound")]
    result = CliRunner().invoke(cli, args, env={"COLUMNS": "200"})
    assert result.exit_code == 0, result.exception
    # The query is in the title; the name and summary are the adapter's.
    for text in ("list[str] [/end]", "harbor[bay]", "text [/b] dict[str]"):
        assert text in result.output


def test_an_empty_registry_still_says_to_register(registry):
    result = CliRunner().invoke(cli, ["timeline", "harbor", "--registry", registry()])
    assert "Register and build some first" in result.output


def test_a_pack_written_to_a_file_reports_on_the_terminal_too(registry, tmp_path):
    out = tmp_path / "pack.md"
    args = ["pack", "harbor", "--out", str(out), "--registry", registry("broken", "sound")]
    result = CliRunner().invoke(cli, args)
    assert "broken" in result.stderr and ERROR in out.read_text()


def test_the_mcp_query_returns_it(registry):
    federation = Federation(registry_path=registry("broken", "sound"))
    assert federation.query("harbor")["failed"] == {"broken": ERROR}


@pytest.mark.parametrize("corpus", [None, "all"])
def test_retrieval_for_synthesize_and_imagine_reports_it(registry, capsys, corpus):
    with KGRAG(registry_path=registry("broken", "sound")) as rag:
        snippets, kgs_queried = retrieve_snippets(
            rag, "harbor", k=3, kinds=None, corpus=corpus, context_lines=0, max_context=3
        )
    assert (len(snippets), kgs_queried) == (1, 1)
    assert "broken" in capsys.readouterr().err


@pytest.mark.parametrize("corpus", [[], ["--corpus", "all"]], ids=["registry", "corpus"])
@pytest.mark.parametrize("command", [["synthesize"], ["imagine", "--context-only", "--query"]])
def test_synthesize_and_imagine_fail_when_every_kg_did(registry, command, corpus):
    args = [*command, "harbor", *corpus, "--registry", registry("broken")]
    result = CliRunner().invoke(cli, args)
    assert result.exit_code == 1
    assert ERROR in " ".join(result.stderr.split())
    assert "Register and build KGs first" not in result.output


@pytest.mark.parametrize("backend", ["ollama", "openai"])
@pytest.mark.parametrize("stream", [True, False], ids=["stream", "whole"])
def test_synthesize_prints_bracketed_text(registry, backend, stream):
    """The model's answer is printed as it is; only the HTTP server is faked."""
    answer = "It returns `list[str]` [/end]"
    if backend == "ollama":
        body = {"response": answer, "done": True}
        text = json.dumps(body)
    else:
        body = {"choices": [{"message": {"content": answer}, "delta": {"content": answer}}]}
        text = f"data: {json.dumps(body)}" if stream else json.dumps(body)
    client = httpx.Client(transport=httpx.MockTransport(lambda _: httpx.Response(200, text=text)))
    args = ["synthesize", "harbor", "--backend", backend, "--registry", registry("sound")]
    with patch("httpx.stream", client.stream), patch("httpx.post", client.post):
        result = CliRunner().invoke(cli, args if stream else [*args, "--no-stream"])
    assert result.exit_code == 0, result.exception
    assert "list[str]" in result.output and "[/end]" in result.output
