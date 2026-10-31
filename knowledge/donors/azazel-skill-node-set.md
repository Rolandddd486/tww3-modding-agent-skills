# Donor: a legendary lord's skill node set

- **Donor identity**: the node set `wh3_dlc20_skill_node_set_sla_azazel`, bound to the subtype
  `wh3_dlc20_sla_azazel` (the subtype's identity profile is a separate donor:
  [legendary-lord-subtype-profile](legendary-lord-subtype-profile.md))
- **Observable role**: one complete legendary lord skill tree
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, shipped character-skill tables,
  schema `5d841c5`

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Node set bound to the character | `VERIFIED_REFERENCE` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) for a hero's copied tree | one node set, keyed by agent and subtype, no faction key |
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Nodes placed in cells | `VERIFIED_REFERENCE` | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) | 61 memberships with tier and indent |
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Prerequisite links | `VERIFIED_REFERENCE` | [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md) | 76 links, half `REQUIRED`, half `SUBSET_REQUIRED` |
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Rank gate | `VERIFIED_REFERENCE` | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) A | level-detail rows with unlock ranks |
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Effects on the character | `VERIFIED_REFERENCE` | none for stat effects | 311 effect rows, mostly at the character's own scope |
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Effects on a lord's own army | `VERIFIED_REFERENCE` | none | 66 rows at `general_to_force_own` and 11 more at its unseen form |
| [Character Skill Tree](../blueprints/character-skill-tree.md) | Hidden or automatic skills | `VERIFIED_REFERENCE` | [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) B | 3 hidden nodes; 3 nodes with points on creation |

## Why structurally relevant

A shipped legendary-lord tree shows the parts a working tree has — memberships, cells, both link
types, rank gates and effect scopes — so an agent does not reduce "make a skill tree" to skill rows.

## Evidence actually inspected

- `character_skill_node_sets`: one set for the subtype, agent `general`, no faction, subculture or
  campaign key. 594 node sets exist in the game.
- `character_skill_node_set_items`: 61 memberships.
- `character_skill_nodes`: tiers 0 to 8 and beyond; indents 0–5 plus single nodes at indents 11 and
  99; 58 visible and 3 hidden; 58 with no points on creation, 2 with one and 1 with two; none
  faction-keyed.
- `character_skill_node_links`: 76 links into these nodes — 38 `REQUIRED`, 38 `SUBSET_REQUIRED` —
  with link positions.
- `character_skill_level_details`: 10 rows for this set's skills, with unlock ranks between 6 and 29.
- `character_skill_level_to_effects_junctions`: 311 rows. Scopes: `character_to_character_own` 196,
  `general_to_force_own` 66, `general_to_force_own_unseen` 11, `character_to_character_own_armytext`
  9, and a few others.
- No skill in the set grants an ancillary through `character_skill_level_to_ancillaries_junctions`.

## What an agent should inspect

- The target subtype's own set, or the closest vanilla subtype's, with its links, level details and
  effect scopes.
- What the special indents hold before placing nodes near them.

## What appears reusable

- The layer list, both link types, and rank gates kept in level details.

## Tightly coupled to the vanilla feature

- The lord's own skills, lines and effect values.

## Explicitly not authorized

- Copying the tree as a base for a new character without the owners' load and save rules
  ([character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md)).
- Reading the special indents' purpose from this inspection: it was not established.

## Mechanism candidates

- None beyond the inspected rows.

## Provenance

Shipped 9.0.4 character-skill tables. Nothing vanilla is reproduced beyond keys, column names and
counts.
