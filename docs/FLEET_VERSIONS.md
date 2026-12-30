# Fleet versions and pins

*Generated 2026-12-30 by `scripts/versions_snapshot.py` in the fleet's private
coordination repo, with its private repos left out. Do not hand-edit; it is
regenerated there and copied here.*

This snapshot covers the two things that go stale silently: what version each
repo currently declares itself as, and whether every consumer's floor on a fleet
package has caught up to it.

## Current versions

| Repo | Package | Version | License |
|------|---------|---------|---------|
| `KG_utils` | `kgmodule-utils` | 0.41.0 | Elastic-2.0 |
| `Metabo_kg` | `metabo-kg` | 0.19.0 | Elastic-2.0 |
| `agent_gate` | `agent-gate-hook` | 0.1.1 | MIT |
| `agent_kg` | `agent-kg` | 0.20.0 | Elastic-2.0 |
| `connectome_kg` | `connectome-kg` | 0.14.0 | Elastic-2.0 |
| `corpus_pepys` | `corpus-pepys` | 0.11.1 | Elastic-2.0 |
| `diary_kg` | `diary-kg` | 0.109.0 | Elastic-2.0 |
| `doc_kg` | `doc-kg` | 0.35.1 | Elastic-2.0 |
| `ftree_kg` | `ftree-kg` | 0.22.0 | Elastic-2.0 |
| `genealogy_kg` | `genealogy-kg` | 0.11.0 | Elastic-2.0 |
| `gutenberg_kg` | `gutenberg-kg` | 1.50.0 | Elastic-2.0 |
| `imagewright` | `imagewright` | 0.3.0 | Elastic-2.0 |
| `kgrag` | `kg-rag` | 0.30.1 | Elastic-2.0 |
| `knowledge_press` | `-` | 2.3.0 | - |
| `kpress_disulfide` | `-` | 0.2.3 | - |
| `kpress_family` | `-` | 0.3.1 | - |
| `memory_kg` | `memory-kg` | 0.16.0 | Elastic-2.0 |
| `modelmap` | `modelmap` | 0.3.1 | BSD-3-Clause |
| `proteusPy` | `proteuspy` | 0.103.0 | BSD-3-Clause |
| `pycode_kg` | `pycode-kg` | 0.34.1 | Elastic-2.0 |
| `pypdb2pov` | `pypdb2pov` | 0.1.1 | BSD-3-Clause |
| `quiltwright` | `quiltwright` | 0.17.1 | BSD-3-Clause |
| `satprint` | `satprint` | 0.5.2 | BSD-3-Clause |
| `swift_kg` | `swift-kg` | 0.8.0 | Elastic-2.0 |
| `tscode_kg` | `tscode-kg` | 0.11.0 | Elastic-2.0 |
| `turtlend` | `turtlend` | 0.1.2 | BSD-3-Clause |
| `vault_kg` | `vault-kg` | 0.9.0 | Elastic-2.0 |
| `waverider` | `waverider` | 0.17.2 | Elastic-2.0 |

## Pins on fleet packages

Every declared floor a fleet repo holds on another fleet package, compared against
that package's current version above. `behind` means the floor has not caught up to
a release that already shipped -- not necessarily a bug, but worth a look if it's been
sitting that way a while.

| Consumer | Pinned package | Floor | Current | Status |
|----------|-----------------|-------|---------|--------|
| `KG_utils` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `KG_utils` | `doc-kg` | 0.30.0 | 0.35.1 | **behind** |
| `Metabo_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `agent_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `connectome_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `connectome_kg` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `corpus_pepys` | `imagewright` | 0.2.0 | 0.3.0 | **behind** |
| `corpus_pepys` | `kgmodule-utils` | 0.41.0 | 0.41.0 | current |
| `corpus_pepys` | `diary-kg` | 0.107.0 | 0.109.0 | **behind** |
| `corpus_pepys` | `doc-kg` | 0.32.1 | 0.35.1 | **behind** |
| `diary_kg` | `doc-kg` | 0.34.0 | 0.35.1 | **behind** |
| `diary_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `doc_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `ftree_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `genealogy_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `genealogy_kg` | `kg-rag` | 0.17.0 | 0.30.0 | **behind** |
| `genealogy_kg` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `gutenberg_kg` | `kgmodule-utils` | 0.41.0 | 0.41.0 | current |
| `gutenberg_kg` | `doc-kg` | 0.35.0 | 0.35.1 | **behind** |
| `gutenberg_kg` | `diary-kg` | 0.109.0 | 0.109.0 | current |
| `gutenberg_kg` | `imagewright` | 0.2.0 | 0.3.0 | **behind** |
| `gutenberg_kg` | `kg-rag` | 0.30.0 | 0.30.0 | current |
| `gutenberg_kg` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `kgrag` | `kgmodule-utils` | 0.41.0 | 0.41.0 | current |
| `kgrag` | `doc-kg` | 0.31.0 | 0.35.1 | **behind** |
| `kgrag` | `memory-kg` | 0.14.0 | 0.16.0 | **behind** |
| `kgrag` | `pycode-kg` | 0.31.0 | 0.34.1 | **behind** |
| `kgrag` | `diary-kg` | 0.105.0 | 0.109.0 | **behind** |
| `kgrag` | `ftree-kg` | 0.21.0 | 0.22.0 | **behind** |
| `kgrag` | `connectome-kg` | 0.11.0 | 0.14.0 | **behind** |
| `kgrag` | `vault-kg` | 0.6.1 | 0.9.0 | **behind** |
| `kgrag` | `metabo-kg` | 0.18.1 | 0.19.0 | **behind** |
| `kgrag` | `genealogy-kg` | 0.11.0 | 0.11.0 | current |
| `kgrag` | `agent-kg` | 0.17.0 | 0.20.0 | **behind** |
| `kgrag` | `swift-kg` | 0.6.0 | 0.8.0 | **behind** |
| `kgrag` | `tscode-kg` | 0.9.0 | 0.11.0 | **behind** |
| `kgrag` | `imagewright` | 0.2.0 | 0.3.0 | **behind** |
| `memory_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `proteusPy` | `turtlend` | 0.1.2 | 0.1.2 | current |
| `pycode_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `pycode_kg` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `quiltwright` | `pypdb2pov` | 0.1.1 | 0.1.1 | current |
| `swift_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `tscode_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `vault_kg` | `kgmodule-utils` | 0.40.0 | 0.41.0 | **behind** |
| `vault_kg` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `waverider` | `turtlend` | 0.1.2 | 0.1.2 | current |
| `waverider` | `quiltwright` | 0.17.0 | 0.17.1 | **behind** |
| `waverider` | `proteuspy` | 0.100.6 | 0.103.0 | **behind** |

## Behind, at a glance

- `KG_utils` pins `quiltwright` at 0.17.0, current is 0.17.1
- `KG_utils` pins `doc-kg` at 0.30.0, current is 0.35.1
- `Metabo_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `agent_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `connectome_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `connectome_kg` pins `quiltwright` at 0.17.0, current is 0.17.1
- `corpus_pepys` pins `imagewright` at 0.2.0, current is 0.3.0
- `corpus_pepys` pins `diary-kg` at 0.107.0, current is 0.109.0
- `corpus_pepys` pins `doc-kg` at 0.32.1, current is 0.35.1
- `diary_kg` pins `doc-kg` at 0.34.0, current is 0.35.1
- `diary_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `doc_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `ftree_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `genealogy_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `genealogy_kg` pins `kg-rag` at 0.17.0, current is 0.30.0
- `genealogy_kg` pins `quiltwright` at 0.17.0, current is 0.17.1
- `gutenberg_kg` pins `doc-kg` at 0.35.0, current is 0.35.1
- `gutenberg_kg` pins `imagewright` at 0.2.0, current is 0.3.0
- `gutenberg_kg` pins `quiltwright` at 0.17.0, current is 0.17.1
- `kgrag` pins `doc-kg` at 0.31.0, current is 0.35.1
- `kgrag` pins `memory-kg` at 0.14.0, current is 0.16.0
- `kgrag` pins `pycode-kg` at 0.31.0, current is 0.34.1
- `kgrag` pins `diary-kg` at 0.105.0, current is 0.109.0
- `kgrag` pins `ftree-kg` at 0.21.0, current is 0.22.0
- `kgrag` pins `connectome-kg` at 0.11.0, current is 0.14.0
- `kgrag` pins `vault-kg` at 0.6.1, current is 0.9.0
- `kgrag` pins `metabo-kg` at 0.18.1, current is 0.19.0
- `kgrag` pins `agent-kg` at 0.17.0, current is 0.20.0
- `kgrag` pins `swift-kg` at 0.6.0, current is 0.8.0
- `kgrag` pins `tscode-kg` at 0.9.0, current is 0.11.0
- `kgrag` pins `imagewright` at 0.2.0, current is 0.3.0
- `memory_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `pycode_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `pycode_kg` pins `quiltwright` at 0.17.0, current is 0.17.1
- `swift_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `tscode_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `vault_kg` pins `kgmodule-utils` at 0.40.0, current is 0.41.0
- `vault_kg` pins `quiltwright` at 0.17.0, current is 0.17.1
- `waverider` pins `quiltwright` at 0.17.0, current is 0.17.1
- `waverider` pins `proteuspy` at 0.100.6, current is 0.103.0
