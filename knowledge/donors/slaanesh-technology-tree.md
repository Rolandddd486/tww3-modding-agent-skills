# Donor: the Slaanesh culture technology tree

- **Donor identity**: the technology node set `sla_mil` (culture `wh3_main_sla_slaanesh`, no
  faction key), with one row of `technology_required_building_levels_junctions` from another culture
  as a separate exemplar
- **Observable role**: a culture's whole technology tree, on two tabs
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, shipped database tables,
  schema `5d841c5`

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Technology Tree](../blueprints/technology-tree.md) | Who sees the tree | `VERIFIED_REFERENCE` | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) | the node set is keyed by culture; 10 of 36 vanilla node sets also carry a faction key |
| [Technology Tree](../blueprints/technology-tree.md) | Nodes visible on a tab | `VERIFIED_REFERENCE` | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) A | all 77 nodes have a tab junction row |
| [Technology Tree](../blueprints/technology-tree.md) | Prerequisite links | `VERIFIED_REFERENCE` | none | 117 node links, plus a required-parents count on each node |
| [Technology Tree](../blueprints/technology-tree.md) | Research cost and time | `VERIFIED_REFERENCE` | none | each node carries research points and per-round cost columns |
| [Technology Tree](../blueprints/technology-tree.md) | Research gated by a building, a technology or script | `VERIFIED_REFERENCE` for the building gate; `CANDIDATE_REFERENCE` for the script lock | none | one shipped row requires a building level for a technology; a script-lock table lists 112 technologies, none examined |
| [Technology Tree](../blueprints/technology-tree.md) | Faction-wide effects | `VERIFIED_REFERENCE` | none | 140 effect rows on this tree's technologies, mostly at unseen faction scopes |
| [Technology Tree](../blueprints/technology-tree.md) | Icons and text | `VERIFIED_REFERENCE` | [skill-and-technology-presentation-candidate](../records/skill-and-technology-presentation-candidate.md) | each technology names an icon |

## Why structurally relevant

"Add technologies" is often read as "add technology rows". A whole vanilla tree shows the separate
layers — node set scoping, nodes, links, tabs, groups, costs, gates and effects — that a working tree
carries.

## Evidence actually inspected

- `technology_node_sets`: `sla_mil` is culture-keyed. Of 36 vanilla node sets, all carry a culture and
  10 a faction key.
- `technology_nodes`: 77 nodes in `sla_mil`, each with indent, tier, research points (for example
  200), per-round cost, an optional UI group (54 of 77 use one), a required-parents count (70 nodes
  0, six 1, one 4) and pixel offsets.
- `technology_node_links`: 117 links touching these nodes, with link positions and a visibility flag.
- `technology_ui_tabs_to_technology_nodes_junctions`: one row for each of the 77 nodes — 48 on the
  campaign tab and 29 on the battle tab.
- `technology_effects_junction`: 140 rows on these technologies. Scopes include
  `faction_to_force_own_unseen` (66), `faction_to_faction_own_unseen` (35),
  `faction_to_character_own_unseen` (11), plus province and region scopes.
- `technology_required_technology_junctions`: no rows for this tree.
- `technology_required_building_levels_junctions`: no rows for this tree; the table's rows elsewhere
  tie a technology to a building level, for example a High Elf technology to a port level.
- `technology_character_traits_junctions`: 31 rows in the game, none inspected individually here.
- `technology_script_lock_reasons`: 112 technologies, none of them in this tree.
- `technologies.building_level` is filled for 76 of this tree's technologies; its meaning was not
  established.

## What an agent should inspect

- A whole tree for the target culture: its node set, tabs, groups, links and effect scopes.
- For a research gate: the required-building and required-technology tables, and the script-lock
  table, with the vanilla scripts that use them.

## What appears reusable

- The layer list, and the habit of putting faction-wide technology effects on unseen scopes.

## Tightly coupled to the vanilla feature

- The culture key on the node set, and the tab keys.

## Explicitly not authorized

- Reading node visibility as proof of effects: the owner's negative 3 shows a visible, researchable
  technology that did not trigger its route.

## Mechanism candidates

- **`MECHANISM CANDIDATE`**: on 9.0.4 every node of `sla_mil` has exactly one tab junction row.
  Scope: that tree and that version. It agrees with the visibility owner, which was proven on mod
  nodes.

## Provenance

Shipped 9.0.4 technology tables. Nothing vanilla is reproduced beyond keys, column names, counts and
small numeric values.
