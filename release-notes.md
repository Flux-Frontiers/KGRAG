# Release Notes - v0.25.0

> Released: 2026-12-10

kg-rag 0.25.0 finishes the move to one shared embedder. Every KG kgrag
serves now takes the embedder in its constructor, so no KG loads a model
of its own and the adapter has one load path for all of them.

### Changed

- **Every KG takes the shared embedder in its constructor.** pycode-kg
  0.31.0, swift-kg 0.6.0, tscode-kg 0.9.0 and genealogy-kg 0.9.0 accept
  `embedder=`. `ModuleKGAdapter` passes it to every KG, and the
  `embedder_in_constructor` marker, and the path that set the embedder
  after construction for these four, are gone (fleet item 129). Results
  are unchanged.
- **Minimum versions.** Those four releases are the new floors for the
  `kg`, `swift`, `typescript` and `genealogy` extras. An older release
  rejects `embedder=`, so install them with kg-rag 0.25.0.

### Upgrading

Upgrade the four KGs with kg-rag; pip and Poetry do this from the new
floors. No registry change or rebuild is needed.

---

_Full changelog: [CHANGELOG.md](CHANGELOG.md)_
