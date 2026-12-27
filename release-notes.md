# Release Notes - v0.29.0

> Released: 2026-12-26

The `kgrag` plugin now installs in Codex as well as Claude Code, from the same
marketplace. The commands, tools and registry format are unchanged.

## What changed

**Codex plugin.** The plugin brings the same 25 MCP tools and three skills to
Codex, and runs the globally installed `kgrag`:

```
uv tool install 'kg-rag[all]'
codex plugin marketplace add Flux-Frontiers/KGRAG
codex plugin add kgrag@flux-frontiers
```

Codex passes an MCP server only the environment variables its plugin names.
This one names the registry, model, embedding and image settings; `docs/MCP.md`
lists them. It names no API key, so under Codex `kg_imagine` cannot use an
image service that needs one.

**The marketplace serves both clients.** `agentkg`, `diarykg`, `kgrag` and
`pycodekg` carry the Codex files today. The other modules follow at their next
releases.

**Newer SDK.** KGRAG requires `kgmodule-utils` 0.40.0 or later, which
generates the Codex files. The development lock also moves to agent-kg 0.19.0,
diary-kg 0.108.0 and pycode-kg 0.34.0. transformers stays at 5.24.1 there,
because mflux, used by the `imagine-local` extra, does not yet accept the
huggingface-hub that newer transformers releases need.

## Upgrading

```
uv tool upgrade kg-rag
```

No rebuild is needed. If a project's `.codex/config.toml` has an
`[mcp_servers.kgrag]` entry, remove it when you install the plugin: it takes
precedence over the plugin's server.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
