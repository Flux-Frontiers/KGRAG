# Release Notes - v0.30.0

> Released: 2026-12-27

A `kgrag` command now fails when every knowledge graph it searched failed, so a
script can no longer take missing results for an answer. Metabolic pathway KGs
have their own extra and answer `pack`.

## What changed

**Failures are visible.** `query`, `pack`, `timeline`, `synthesize` and their
corpus and person forms exited 0 even when every KG had raised an error. They
now exit 1. When at least one KG answers, the command still succeeds and names
the failed ones on stderr. With `--json`, stdout is valid JSON in each case,
including an empty registry. A failed `pack --out` leaves the existing file as
it was.

**One bad KG no longer stops a corpus.** `synthesize --corpus` and
`imagine --corpus` ended at the first KG that failed. They now name it and use
the rest. The number of KGs they report counts only those that answered.

**Bracketed text survives.** Result tables showed `list[str]` as `list`, and
text such as `[/b]` ended the command with an error. Both are fixed, also in
the answers `synthesize` streams.

**Metabolic KGs.** `kg-rag[meta]` installs metabo-kg, which is now on PyPI and
part of `kg-rag[all]`. `kgrag pack` returned nothing for these KGs and hid
their errors. It now returns each match with its reactions, substrates,
products and enzymes.

**Living people in family stores.** KGRAG requires genealogy-kg 0.11.0.
Earlier versions could show text that names a living person by less than their
full name.

**Plugins and cleanup.** The `flux-frontiers` marketplace adds `metabokg` and
`gutenkg`. The Docker setup in `local/`, for a worker image that is no longer
published, is gone.

## Upgrading

```
uv tool upgrade kg-rag
```

Rebuild any family store made by genealogy-kg 0.10.0 or earlier. Other stores
need no rebuild. If a script calls `kgrag`, check that it handles exit status 1.

The development lock keeps transformers at 5.24.1, because mflux, used by the
`imagine-local` extra, does not yet accept the huggingface-hub that newer
transformers releases need. CVE-2026-145808 affects that version only through
`transformers serve`, which KGRAG does not run.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
