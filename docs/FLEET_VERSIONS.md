# Fleet versions and pins

*Generated 2026-12-22 by `scripts/versions_snapshot.py` in the fleet's private
coordination repo, with its private repos left out. Do not hand-edit; it is
regenerated there and copied here.*

This snapshot covers the two things that go stale silently: what version each
repo currently declares itself as, and whether every consumer's floor on a fleet
package has caught up to it.

## Current versions

| Repo | Package | Version | License |
|------|---------|---------|---------|
| `KG_utils` | `kgmodule-utils` | 0.39.1 | Elastic-2.0 |
| `Metabo_kg` | `metabo-kg` | 0.18.1 | Elastic-2.0 |
| `agent_gate` | `agent-gate-hook` | 0.1.0 | MIT |
| `agent_kg` | `agent-kg` | 0.18.0 | Elastic-2.0 |
| `connectome_kg` | `connectome-kg` | 0.13.0 | Elastic-2.0 |
| `corpus_pepys` | `corpus-pepys` | 0.10.0 | Elastic-2.0 |
| `diary_kg` | `diary-kg` | 0.107.0 | Elastic-2.0 |
| `doc_kg` | `doc-kg` | 0.32.1 | Elastic-2.0 |
| `ftree_kg` | `ftree-kg` | 0.22.0 | Elastic-2.0 |
| `genealogy_kg` | `genealogy-kg` | 0.10.0 | Elastic-2.0 |
| `gutenberg_kg` | `gutenberg-kg` | 1.46.2 | Elastic-2.0 |
| `imagewright` | `imagewright` | 0.2.0 | Elastic-2.0 |
| `kgrag` | `kg-rag` | 0.28.0 | Elastic-2.0 |
| `knowledge_press` | `-` | 2.2.0 | - |
| `kpress_disulfide` | `-` | 0.2.3 | - |
| `kpress_family` | `-` | 0.3.0 | - |
| `memory_kg` | `memory-kg` | 0.15.0 | Elastic-2.0 |
| `modelmap` | `modelmap` | 0.3.1 | BSD-3-Clause |
| `proteusPy` | `proteuspy` | 0.103.0 | BSD-3-Clause |
| `pycode_kg` | `pycode-kg` | 0.32.0 | Elastic-2.0 |
| `pypdb2pov` | `pypdb2pov` | 0.1.1 | BSD-3-Clause |
| `quiltwright` | `quiltwright` | 0.17.0 | BSD-3-Clause |
| `satprint` | `satprint` | 0.5.2 | BSD-3-Clause |
| `swift_kg` | `swift-kg` | 0.7.0 | Elastic-2.0 |
| `tscode_kg` | `tscode-kg` | 0.10.0 | Elastic-2.0 |
| `turtlend` | `turtlend` | 0.1.2 | BSD-3-Clause |
| `vault_kg` | `vault-kg` | 0.8.0 | Elastic-2.0 |
| `waverider` | `waverider` | 0.17.0 | Elastic-2.0 |

## Pins on fleet packages

Every declared floor a fleet repo holds on another fleet package, compared against
that package's current version above. `behind` means the floor has not caught up to
a release that already shipped -- not necessarily a bug, but worth a look if it's been
sitting that way a while.

| Consumer | Pinned package | Floor | Current | Status |
|----------|-----------------|-------|---------|--------|
| `KG_utils` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `KG_utils` | `doc-kg` | 0.30.0 | 0.32.1 | **behind** |
| `Metabo_kg` | `kgmodule-utils` | 0.29.0 | 0.39.1 | **behind** |
| `agent_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `connectome_kg` | `kgmodule-utils` | 0.39.0 | 0.39.1 | **behind** |
| `connectome_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `corpus_pepys` | `imagewright` | 0.2.0 | 0.2.0 | current |
| `corpus_pepys` | `kgmodule-utils` | 0.39.1 | 0.39.1 | current |
| `corpus_pepys` | `diary-kg` | 0.107.0 | 0.107.0 | current |
| `corpus_pepys` | `doc-kg` | 0.32.1 | 0.32.1 | current |
| `diary_kg` | `doc-kg` | 0.31.1 | 0.32.1 | **behind** |
| `diary_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `doc_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `ftree_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `genealogy_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `genealogy_kg` | `kg-rag` | 0.17.0 | 0.28.0 | **behind** |
| `genealogy_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `gutenberg_kg` | `kgmodule-utils` | 0.39.1 | 0.39.1 | current |
| `gutenberg_kg` | `doc-kg` | 0.32.1 | 0.32.1 | current |
| `gutenberg_kg` | `diary-kg` | 0.107.0 | 0.107.0 | current |
| `gutenberg_kg` | `imagewright` | 0.2.0 | 0.2.0 | current |
| `gutenberg_kg` | `kg-rag` | 0.27.0 | 0.28.0 | **behind** |
| `gutenberg_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `kgrag` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `kgrag` | `doc-kg` | 0.31.0 | 0.32.1 | **behind** |
| `kgrag` | `memory-kg` | 0.14.0 | 0.15.0 | **behind** |
| `kgrag` | `pycode-kg` | 0.31.0 | 0.32.0 | **behind** |
| `kgrag` | `diary-kg` | 0.105.0 | 0.107.0 | **behind** |
| `kgrag` | `ftree-kg` | 0.21.0 | 0.22.0 | **behind** |
| `kgrag` | `connectome-kg` | 0.11.0 | 0.13.0 | **behind** |
| `kgrag` | `vault-kg` | 0.6.1 | 0.8.0 | **behind** |
| `kgrag` | `genealogy-kg` | 0.9.0 | 0.10.0 | **behind** |
| `kgrag` | `agent-kg` | 0.17.0 | 0.18.0 | **behind** |
| `kgrag` | `swift-kg` | 0.6.0 | 0.7.0 | **behind** |
| `kgrag` | `tscode-kg` | 0.9.0 | 0.10.0 | **behind** |
| `kgrag` | `imagewright` | 0.2.0 | 0.2.0 | current |
| `memory_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `proteusPy` | `turtlend` | 0.1.2 | 0.1.2 | current |
| `pycode_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `pycode_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `quiltwright` | `pypdb2pov` | 0.1.1 | 0.1.1 | current |
| `swift_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `tscode_kg` | `kgmodule-utils` | 0.37.0 | 0.39.1 | **behind** |
| `vault_kg` | `kgmodule-utils` | 0.39.0 | 0.39.1 | **behind** |
| `vault_kg` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `waverider` | `turtlend` | 0.1.2 | 0.1.2 | current |
| `waverider` | `quiltwright` | 0.17.0 | 0.17.0 | current |
| `waverider` | `proteuspy` | 0.100.6 | 0.103.0 | **behind** |

## Behind, at a glance

- `KG_utils` pins `doc-kg` at 0.30.0, current is 0.32.1
- `Metabo_kg` pins `kgmodule-utils` at 0.29.0, current is 0.39.1
- `agent_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `connectome_kg` pins `kgmodule-utils` at 0.39.0, current is 0.39.1
- `diary_kg` pins `doc-kg` at 0.31.1, current is 0.32.1
- `diary_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `doc_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `ftree_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `genealogy_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `genealogy_kg` pins `kg-rag` at 0.17.0, current is 0.28.0
- `gutenberg_kg` pins `kg-rag` at 0.27.0, current is 0.28.0
- `kgrag` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `kgrag` pins `doc-kg` at 0.31.0, current is 0.32.1
- `kgrag` pins `memory-kg` at 0.14.0, current is 0.15.0
- `kgrag` pins `pycode-kg` at 0.31.0, current is 0.32.0
- `kgrag` pins `diary-kg` at 0.105.0, current is 0.107.0
- `kgrag` pins `ftree-kg` at 0.21.0, current is 0.22.0
- `kgrag` pins `connectome-kg` at 0.11.0, current is 0.13.0
- `kgrag` pins `vault-kg` at 0.6.1, current is 0.8.0
- `kgrag` pins `genealogy-kg` at 0.9.0, current is 0.10.0
- `kgrag` pins `agent-kg` at 0.17.0, current is 0.18.0
- `kgrag` pins `swift-kg` at 0.6.0, current is 0.7.0
- `kgrag` pins `tscode-kg` at 0.9.0, current is 0.10.0
- `memory_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `pycode_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `swift_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `tscode_kg` pins `kgmodule-utils` at 0.37.0, current is 0.39.1
- `vault_kg` pins `kgmodule-utils` at 0.39.0, current is 0.39.1
- `waverider` pins `proteuspy` at 0.100.6, current is 0.103.0
