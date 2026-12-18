"""
tests/test_query.py

Tests for {{ClassName}} query and pack.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from kg_utils.snapshots import SnapshotManager

from {{name}}.module import {{ClassName}}


@pytest.fixture
def kg(tmp_path: Path) -> Iterator[{{ClassName}}]:
    # TODO: populate tmp_path with representative sample source files
    with {{ClassName}}(tmp_path) as instance:
        instance.build(wipe=True)
        yield instance


def test_build_produces_nodes(kg):
    assert kg.stats()["nodes"]["total"] > 0, "build should produce at least one node"


def test_query_returns_results(kg):
    # Use a term likely to match something in the fixture corpus
    result = kg.query("TODO: replace with domain-relevant query term", k=5)
    assert result.nodes


def test_query_scores_in_range(kg):
    result = kg.query("TODO: replace with domain-relevant query term", k=5)
    for node in result.nodes:
        assert 0.0 <= node["relevance"]["score"] <= 1.0


def test_pack_nodes_carry_their_source(kg):
    pack = kg.pack("TODO: replace with domain-relevant query term", k=3)
    snippets = [n["snippet"] for n in pack.nodes if n.get("snippet")]
    assert snippets, "give NodeSpec a source_path, lineno and end_lineno to be packed"
    assert all(s["path"] and s["text"].strip() for s in snippets)


def test_analyze_returns_markdown(kg):
    report = kg.analyze()
    assert report.startswith("#"), "analyze() must return Markdown starting with a heading"
    assert "{{ClassName}}" in report or "Analysis" in report


def test_snapshot_round_trip(kg, tmp_path):
    manager = SnapshotManager(tmp_path / ".{{name}}" / "snapshots", package_name="{{name}}")
    manager.save_snapshot(manager.capture(key="0.0.1", graph_stats_dict=kg.stats()))
    assert manager.load_snapshot("0.0.1").metrics["total_nodes"] > 0
