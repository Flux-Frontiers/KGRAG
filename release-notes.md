# Release Notes - v0.27.0

> Released: 2026-12-19

kg-rag 0.27.0 moves the whole fleet forward at once. The lock now carries the
release of every module that ships a Claude Code plugin, and the KGRAG
repository is the `flux-frontiers` marketplace from which those plugins
install.

## What changed

**The `flux-frontiers` marketplace.** `.claude-plugin/marketplace.json` lists
eleven plugins: `pycodekg`, `dockg`, `ftreekg`, `memorykg`, `connkg`,
`tscodekg`, `swiftkg`, `vaultkg`, `diarykg`, `agentkg` and `genkg`. Each
plugin brings its module's MCP server and skills, and runs the module's
globally installed tool. Add the marketplace with
`/plugin marketplace add Flux-Frontiers/KGRAG`. Claude Code reads the
marketplace from GitHub, so it does not depend on this release.

**Fleet releases in the lock.** pycode-kg and doc-kg 0.32.0, memory-kg
0.15.0, diary-kg 0.106.0, ftree-kg 0.22.0, tscode-kg 0.10.0, connectome-kg
0.12.0, swift-kg 0.7.0, vault-kg 0.7.0, agent-kg 0.18.0 and genealogy-kg
0.10.0. agent-kg 0.18.0 fixes its summarizer with anthropic 2.x, and
genealogy-kg 0.10.0 keeps more details of living people out of packs.

**One date check.** `kgrag timeline` now checks `--from` and `--to` with
kgmodule-utils' `check_period`, the same check DiaryKG uses. A reversed
period is still a usage error; only the wording of its message changed.

**Skills.** The `kgrag`, `kgrag-usage` and `new-kg-module` skills moved to
`plugin/skills/`. The outdated `codekg-thorough-analysis` skill is gone.

## Upgrading

Requires kgmodule-utils 0.37.0. No rebuild is needed. A script that matched
the old `--from ... is after --to ...` message must match
`start '...' is after end '...'` instead.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
