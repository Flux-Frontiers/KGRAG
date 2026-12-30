# Release Notes -- v0.30.1

> Released: 2026-12-30

KGRAG no longer reports an empty knowledge graph as built, and is tested with
the current release of every KG package.

## What changed

**Empty graphs.** Any file at a KG's path used to count as a built graph, even
one with nothing in it. `kgrag status`, `health`, `list`, `info` and the
visualizer now show such a KG as not built, `health` says how to build it,
`export` refuses it, and queries skip it. A metabolic KG still only needs its
file.

**TypeScript KGs.** `kgrag health` suggested `typescriptkg`, a command that does
not exist. It now suggests `tscodekg build`.

**Current packages.** The development lock carries the latest KG releases,
among them doc-kg 0.35.1, metabo-kg 0.19.0, swift-kg 0.8.0 and tscode-kg 0.11.0. The
minimum versions are unchanged.

## Upgrading

```
uv tool upgrade kg-rag
```

Existing stores need no rebuild. If a KG now shows as not built, run the command
that `kgrag health` gives.

The development lock keeps transformers at 5.24.1, because mflux, used by the
`imagine-local` extra, does not yet accept the huggingface-hub that newer
transformers releases need. CVE-2026-145808 affects that version only through
`transformers serve`, which KGRAG does not run.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
