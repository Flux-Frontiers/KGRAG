"""The new-kg-module templates make a package that works, and that kgrag can serve.

Nothing else runs them, so they went on using an old base class whose
constructor takes no ``embedder``, and kgrag rejected every KG they made.
"""

from __future__ import annotations

import importlib
import os
import subprocess
import sys
from pathlib import Path

import pytest
from kg_utils.contract import check_query

from kg_rag.adapters._module_adapter import ModuleKGAdapter
from kg_rag.primitives import KGEntry, KGKind

ASSETS = Path(__file__).parents[1] / ".claude" / "skills" / "new-kg-module" / "assets"
NAMES = {
    "{{name}}": "harborkg",
    "{{ClassName}}": "HarborKG",
    "{{ExtractorName}}": "HarborKGExtractor",
    "{{node_kinds}}": '["file"]',
    "{{edge_kinds}}": '["CONTAINS"]',
    "{{kg_kind}}": "doc",
}
EXTRACT = """for path in sorted(self.repo_path.glob("*.txt")):
            text = path.read_text()
            yield NodeSpec(
                node_id=f"file:{path.name}:{path.stem}",
                kind="file",
                name=path.stem,
                qualname=path.stem,
                source_path=path.name,
                lineno=1,
                end_lineno=len(text.splitlines()),
                docstring=text,
            )
"""
SAMPLE = "The harbor was full of ships that day."


def _model_cached() -> bool:
    from huggingface_hub import try_to_load_from_cache  # pylint: disable=import-outside-toplevel

    return isinstance(try_to_load_from_cache("BAAI/bge-small-en-v1.5", "config.json"), str)


needs_model = pytest.mark.skipif(not _model_cached(), reason="embedding model not cached")


@pytest.fixture
def package(tmp_path, monkeypatch) -> Path:
    """Fill in the templates as the skill says to, with a one-kind extractor."""

    def render(template: str, target: Path) -> None:
        text = (ASSETS / template).read_text()
        for key, value in NAMES.items():
            text = text.replace(key, value)
        text = text.replace("raise NotImplementedError", EXTRACT)
        text = text.replace(
            "# TODO: populate tmp_path with representative sample source files",
            f'(tmp_path / "log.txt").write_text("{SAMPLE}")',
        )
        target.parent.mkdir(exist_ok=True)
        target.write_text(text)

    for name in ("init", "extractor", "module"):
        target = "__init__" if name == "init" else name
        render(f"{name}.py.tpl", tmp_path / "harborkg" / f"{target}.py")
    for name in ("test_extractor", "test_query"):
        render(f"{name}.py.tpl", tmp_path / "tests" / f"{name}.py")
    monkeypatch.syspath_prepend(str(tmp_path))
    yield tmp_path
    for name in [m for m in sys.modules if m.split(".")[0] == "harborkg"]:
        del sys.modules[name]


def _entry(root: Path, db_path: Path) -> KGEntry:
    return KGEntry("harbor", KGKind.DOC, root, root, sqlite_path=db_path)


class HarborKGAdapter(ModuleKGAdapter):
    kg_kind = KGKind.DOC
    module_name = "harborkg"
    class_name = "HarborKG"
    dist_name = "harborkg"


def test_kgrag_constructs_it_and_its_graph_reports(package, tmp_path_factory):
    """Needs no model, so it also runs in CI."""
    root = tmp_path_factory.mktemp("corpus")
    (root / "log.txt").write_text(SAMPLE)
    adapter = HarborKGAdapter(_entry(root, root / ".harborkg" / "graph.sqlite"))
    adapter._load()
    adapter._kg.build_graph(wipe=True)
    assert adapter._kg.stats()["nodes"]["by_kind"] == {"file": 1}
    assert "**Nodes:** 1" in adapter._kg.analyze()


@needs_model
def test_its_own_tests_pass(package):
    run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"],
        cwd=package,
        env={**os.environ, "PYTHONPATH": str(package)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert run.returncode == 0, run.stdout[-3000:]


@needs_model
def test_kgrag_serves_it(package, tmp_path_factory):
    root = tmp_path_factory.mktemp("corpus")
    (root / "log.txt").write_text(SAMPLE)
    (root / "mill.txt").write_text("The mill ground corn all winter long.")
    with importlib.import_module("harborkg").HarborKG(root) as kg:
        kg.build(wipe=True)
        assert check_query(kg, "ships") == []
        adapter = HarborKGAdapter(_entry(root, kg.db_path))
    assert [h.name for h in adapter.query("ships")] == ["log", "mill"]
    assert SAMPLE in adapter.pack("ships")[0].content
