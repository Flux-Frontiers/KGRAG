"""
{{name}}/module.py

{{ClassName}} — KGModule for {{name}}.
"""

from __future__ import annotations

from kg_utils.pipeline import KGModule

from {{name}}.extractor import {{ExtractorName}}


class {{ClassName}}(KGModule):
    """Knowledge graph module for {{name}}.

    Build, query, pack, stats and the constructor come from ``KGModule``.
    ``{{ClassName}}(repo_root, db_path=None, vectors_path=None, *, embedder=None)``
    keeps its store in ``.{{name}}/`` under the root unless told otherwise.
    """

    _default_dir = ".{{name}}"

    def make_extractor(self) -> {{ExtractorName}}:
        """Return the domain extractor for this module.

        :return: {{ExtractorName}} instance.
        """
        return {{ExtractorName}}(self.repo_root)

    def kind(self) -> str:
        """Return the KGKind string for this module.

        :return: "{{kg_kind}}"
        """
        return "{{kg_kind}}"

    def analyze(self) -> str:
        """Run full analysis and return a Markdown report.

        :return: Markdown-formatted analysis report.
        """
        stats = self.stats()
        nodes, edges = stats["nodes"], stats["edges"]
        lines = [
            "# {{ClassName}} Analysis",
            "",
            f"**Nodes:** {nodes['total']}  ",
            f"**Edges:** {edges['total']}  ",
            "",
            "## Node breakdown",
            "",
            *(f"- `{kind}`: {count}" for kind, count in nodes["by_kind"].items()),
            "",
            "## Edge breakdown",
            "",
            *(f"- `{rel}`: {count}" for rel, count in edges["by_rel"].items()),
        ]
        return "\n".join(lines)
