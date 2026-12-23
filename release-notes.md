# Release Notes - v0.28.0

> Released: 2026-12-22

kg-rag 0.28.0 gives KGRAG its own Claude Code plugin. One install puts
federated search over every registered knowledge graph into any project, with
the skills that explain how to use it.

## What changed

**The `kgrag` plugin.** The `flux-frontiers` marketplace now lists KGRAG
beside the eleven module plugins. Install it with
`/plugin install kgrag@flux-frontiers`. It serves your registry rather than
the project that is open, so the same graphs answer everywhere, and it brings
the `kgrag`, `kgrag-usage` and `new-kg-module` skills. A test keeps the
committed plugin files equal to what the server generates.

**Installing as a tool.** The quick start now begins with
`uv tool install 'kg-rag[all]'`, because the plugin runs the global `kgrag`
command. `pip install kg-rag` remains the route for library use.

**Current releases in the lock.** The development lock moves to
kgmodule-utils 0.39.1, doc-kg 0.32.1, diary-kg 0.107.0, connectome-kg 0.13.0
and vault-kg 0.8.0, along with current third-party packages. transformers
stays at 5.24.1 there, because mflux, used by the `imagine-local` extra, does
not yet accept the huggingface-hub that newer transformers releases need.

**Repository configuration.** The repository's own `.mcp.json` no longer
starts any servers; the plugins do that now.

## Upgrading

No rebuild is needed and no minimum version changed. To use the plugin,
install or upgrade the global tool first. If a project's `.mcp.json` already
has a `kgrag` entry, remove it once the plugin is installed, or the server
starts twice.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
