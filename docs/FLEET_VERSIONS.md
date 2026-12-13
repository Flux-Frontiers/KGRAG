# Fleet versions and pins

*Generated 2026-12-12 by `scripts/versions_snapshot.py` in the fleet's private
coordination repo, with its private repos left out. Do not hand-edit; it is
regenerated there and copied here.*

This snapshot covers the two things that go stale silently: what version each
repo currently declares itself as, and whether every consumer's floor on a fleet
package has caught up to it.

## Current versions

| Repo | Package | Version | License |
|------|---------|---------|---------|
| `KG_utils` | `kgmodule-utils` | 0.36.0 | Elastic-2.0 |
| `Metabo_kg` | `metabo-kg` | 0.18.1 | Elastic-2.0 |
| `agent_gate` | `agent-gate-hook` | 0.1.0 | MIT |
| `agent_kg` | `agent-kg` | 0.17.0 | Elastic-2.0 |
| `connectome_kg` | `connectome-kg` | 0.11.0 | Elastic-2.0 |
| `corpus_pepys` | `corpus-pepys` | 0.8.1 | Elastic-2.0 |
| `diary_kg` | `diary-kg` | 0.105.0 | Elastic-2.0 |
| `doc_kg` | `doc-kg` | 0.31.0 | Elastic-2.0 |
| `ftree_kg` | `ftree-kg` | 0.21.0 | Elastic-2.0 |
| `genealogy_kg` | `genealogy-kg` | 0.9.0 | Elastic-2.0 |
| `gutenberg_kg` | `gutenberg-kg` | 1.45.0 | Elastic-2.0 |
| `imagewright` | `imagewright` | 0.2.0 | Elastic-2.0 |
| `kgrag` | `kg-rag` | 0.26.0 | Elastic-2.0 |
| `knowledge_press` | `-` | 2.0.2 | - |
| `kpress_disulfide` | `-` | 0.2.2 | - |
| `kpress_family` | `-` | 0.2.0 | - |
| `memory_kg` | `memory-kg` | 0.14.0 | Elastic-2.0 |
| `modelmap` | `modelmap` | 0.3.1 | BSD-3-Clause |
| `proteusPy` | `proteuspy` | 0.103.0 | BSD-3-Clause |
| `pycode_kg` | `pycode-kg` | 0.31.0 | Elastic-2.0 |
| `pypdb2pov` | `pypdb2pov` | 0.1.1 | BSD-3-Clause |
| `quiltwright` | `quiltwright` | 0.17.0 | BSD-3-Clause |
| `satprint` | `satprint` | 0.5.2 | BSD-3-Clause |
| `swift_kg` | `swift-kg` | 0.6.1 | Elastic-2.0 |
| `tscode_kg` | `tscode-kg` | 0.9.0 | Elastic-2.0 |
| `turtlend` | `turtlend` | 0.1.2 | BSD-3-Clause |
| `vault_kg` | `vault-kg` | 0.6.2 | Elastic-2.0 |
| `waverider` | `waverider` | 0.17.0 | Elastic-2.0 |

## Pins on fleet packages

Every declared floor a fleet repo holds on another fleet package, compared against
that package's current version above. `behind` means the floor has not caught up to
a release that already shipped -- not necessarily a bug, but worth a look if it's been
sitting that way a while.

| Consumer | Pinned package | Floor | Current | Status |
|----------|-----------------|-------|---------|--------|
| `KG_utils` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `KG_utils` | `doc-kg` | 0.30.0 | 0.31.0 | **behind** |
| `Metabo_kg` | `kgmodule-utils` | 0.29.0 | 0.36.0 | **behind** |
| `agent_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `connectome_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `connectome_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `corpus_pepys` | `imagewright` | 0.2.0 | 0.2.0 | current |
| `corpus_pepys` | `kgmodule-utils` | 0.31.0 | 0.36.0 | **behind** |
| `corpus_pepys` | `diary-kg` | 0.101.0 | 0.105.0 | **behind** |
| `corpus_pepys` | `doc-kg` | 0.30.0 | 0.31.0 | **behind** |
| `diary_kg` | `doc-kg` | 0.30.0 | 0.31.0 | **behind** |
| `diary_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `doc_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `ftree_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `genealogy_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `genealogy_kg` | `kg-rag` | 0.17.0 | 0.26.0 | **behind** |
| `genealogy_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `gutenberg_kg` | `kgmodule-utils` | 0.36.0 | 0.36.0 | current |
| `gutenberg_kg` | `doc-kg` | 0.31.0 | 0.31.0 | current |
| `gutenberg_kg` | `diary-kg` | 0.103.0 | 0.105.0 | **behind** |
| `gutenberg_kg` | `imagewright` | 0.2.0 | 0.2.0 | current |
| `gutenberg_kg` | `kg-rag` | 0.25.0 | 0.26.0 | **behind** |
| `gutenberg_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `kgrag` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `kgrag` | `doc-kg` | 0.31.0 | 0.31.0 | current |
| `kgrag` | `memory-kg` | 0.14.0 | 0.14.0 | current |
| `kgrag` | `pycode-kg` | 0.31.0 | 0.31.0 | current |
| `kgrag` | `diary-kg` | 0.105.0 | 0.105.0 | current |
| `kgrag` | `ftree-kg` | 0.21.0 | 0.21.0 | current |
| `kgrag` | `connectome-kg` | 0.11.0 | 0.11.0 | current |
| `kgrag` | `vault-kg` | 0.6.1 | 0.6.2 | **behind** |
| `kgrag` | `genealogy-kg` | 0.9.0 | 0.9.0 | current |
| `kgrag` | `agent-kg` | 0.17.0 | 0.17.0 | current |
| `kgrag` | `swift-kg` | 0.6.0 | 0.6.1 | **behind** |
| `kgrag` | `tscode-kg` | 0.9.0 | 0.9.0 | current |
| `kgrag` | `imagewright` | 0.2.0 | 0.2.0 | current |
| `memory_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `proteusPy` | `turtlend` | 0.1.2 | 0.1.2 | current |
| `pycode_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `pycode_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `quiltwright` | `pypdb2pov` | 0.1.1 | 0.1.1 | current |
| `swift_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `tscode_kg` | `kgmodule-utils` | 0.35.0 | 0.36.0 | **behind** |
| `vault_kg` | `kgmodule-utils` | 0.29.0 | 0.36.0 | **behind** |
| `vault_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `waverider` | `turtlend` | 0.1.2 | 0.1.2 | current |
| `waverider` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `waverider` | `proteuspy` | 0.100.6 | 0.103.0 | **behind** |

## Behind, at a glance

- `KG_utils` pins `doc-kg` at 0.30.0, current is 0.31.0
- `Metabo_kg` pins `kgmodule-utils` at 0.29.0, current is 0.36.0
- `agent_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `connectome_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `corpus_pepys` pins `kgmodule-utils` at 0.31.0, current is 0.36.0
- `corpus_pepys` pins `diary-kg` at 0.101.0, current is 0.105.0
- `corpus_pepys` pins `doc-kg` at 0.30.0, current is 0.31.0
- `diary_kg` pins `doc-kg` at 0.30.0, current is 0.31.0
- `diary_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `doc_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `ftree_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `genealogy_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `genealogy_kg` pins `kg-rag` at 0.17.0, current is 0.26.0
- `gutenberg_kg` pins `kg-rag` at 0.25.0, current is 0.26.0
- `gutenberg_kg` pins `diary-kg` at 0.103.0, current is 0.105.0
- `kgrag` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `kgrag` pins `vault-kg` at 0.6.1, current is 0.6.2
- `kgrag` pins `swift-kg` at 0.6.0, current is 0.6.1
- `memory_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `pycode_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `swift_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `tscode_kg` pins `kgmodule-utils` at 0.35.0, current is 0.36.0
- `vault_kg` pins `kgmodule-utils` at 0.29.0, current is 0.36.0
- `waverider` pins `proteuspy` at 0.100.6, current is 0.103.0
