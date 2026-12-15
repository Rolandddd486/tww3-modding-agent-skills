# Pattern: skill trees and technology trees

> Established pattern. Skill trees and technology trees are the same kind of thing: a node set, the
> nodes placed in cells, links between them, a gate, and effects. Build either one from a vanilla tree
> of the same kind ([new-object-from-vanilla](new-object-from-vanilla.md)). Effects attach as in
> [effect-delivery](effect-delivery.md).

## Skill tree

| Part | Rows | Rules |
|---|---|---|
| tree | `character_skill_node_sets` (keyed by agent and subtype) | every character of that subtype gets the tree. For one faction only, see "Changing an existing tree" below |
| skills | `character_skills`, `character_skill_level_details` | one definition per skill; the unlock rank in `level_details` is the rank gate the game enforces ([mount](../records/lord-mount-on-custom-subtype.md)); its `image_path` overrides the skill's icon |
| nodes | `character_skill_nodes`, `character_skill_node_set_items` | each node needs both rows. Place it by `tier` (column) and `indent` (row) within the live tree's range: an out-of-range indent hides the node ([record](../records/faction-scoped-skill-node-substitution.md)) |
| links | `character_skill_node_links`, `REQUIRED` or `SUBSET_REQUIRED` with `required_num_parents` | a first-column node cannot be gated; start a gated line one tier after its parent ([links](../records/skill-node-prerequisite-links.md)) |
| effects | `character_skill_level_to_effects_junctions` | [effect-delivery](effect-delivery.md) |
| items | `character_skill_level_to_ancillaries_junctions` | [item skills](../records/skill-to-ancillary-direct-equip.md) |
| hidden or scripted skills | a node with `visible_in_ui = false` and 0 points, in the character's own tree | grant by script with `cm:add_skill`; a skill with no node in that character's tree is granted silently and does nothing ([carrier](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1, [items](../records/skill-to-ancillary-direct-equip.md) D) |

**Changing an existing tree:**

- **For one faction only**: clone the node set keyed to the faction, for characters recruited in the
  game.
- **For a character from the start position**: add faction-gated nodes in the same cells of the
  shared set ([record](../records/faction-scoped-skill-node-substitution.md)).
- **Never** disable or edit rows of a shared vanilla set.

**After release**:

- Never change the skill key of a visible node. Saves would lose it.
- Swap what the skill does with hidden skills instead
  ([record](../records/replacing-a-visible-skills-ability-save-safely.md)).

## Technology tree

| Part | Rows | Rules |
|---|---|---|
| tree | `technology_node_sets` (keyed by culture, optionally faction) | a culture-keyed set is shared by that culture's factions |
| technologies | `technologies` (key, icon, category flags) | |
| nodes | `technology_nodes` | `indent` is the row, `tier` the column; `research_points_required` sets the cost; `required_parents` sets how many parents must be researched |
| tab | `technology_ui_tabs` and **one `technology_ui_tabs_to_technology_nodes_junctions` row per visible node** | without its tab row a node flashes once and vanishes ([record](../records/technology-node-tab-junction-visibility.md)) |
| groups | `technology_ui_groups` and its node junction | optional visual grouping |
| links | `technology_node_links` | the arrows and the research order |
| gates | `technology_required_building_levels_junctions`; script locks | a building level, or a lock that script releases |
| effects | `technology_effects_junction` | [effect-delivery](effect-delivery.md); vanilla uses `faction_to_force_own_unseen` and `faction_to_faction_own_unseen` most |
| a trait for a named character | `technology_character_traits_junctions` (the trait **level** key) plus a script grant | [record](../records/technology-research-to-visible-character-trait.md) |
| a payload for one character's army | a hidden carrier skill granted by script on research | [record](../records/technology-carrier-skill-conditional-army-attribute.md) |

## What breaks it

| Mistake | What happens | Evidence |
|---|---|---|
| Skill tables that do not close, as listed in the evidence | the game crashes at startup; the loader's report names the table and its primary key | [db-load closure](../records/character-skill-table-db-load-closure.md) |
| A node at an out-of-range indent | the node is not shown | [record](../records/faction-scoped-skill-node-substitution.md) negative 3 |
| A first-column node with a parent link | it stays purchasable | [links](../records/skill-node-prerequisite-links.md) A |
| A released visible skill pointed at a new skill key | saves lose the skill and lock its children | [record](../records/replacing-a-visible-skills-ability-save-safely.md) A |
| A shared vanilla node set edited for one faction | every faction with that subtype changes | [record](../records/faction-scoped-skill-node-substitution.md) negative 2 |
| A reward skill on a visible zero-cost node | it can be bought again and again | [items](../records/skill-to-ancillary-direct-equip.md) negative 4 |
| A technology node with no tab row | it flashes and vanishes | [record](../records/technology-node-tab-junction-visibility.md) negative 1 |
| `indent` used as the column | nodes stack vertically | [record](../records/technology-node-tab-junction-visibility.md) negative 2 |
| The technology-to-trait junction given the trait key | it fails diagnostics; it needs the trait level key | [record](../records/technology-research-to-visible-character-trait.md) negative 1 |

The skill tables close when:

- every skill a row refers to has one definition;
- vanilla references use current keys;
- each node-set membership is unique;
- every link resolves.

## Evidence

- The linked records, each runtime-verified for its part.
- **A released mod** ships both kinds of tree:
  - full skill trees, with nodes, links and level details;
  - technology trees, with nodes, links, tabs, groups, building gates and effects.

  Its releases passed its owner's in-game test.
- **Vanilla**: [Azazel's skill tree](../donors/azazel-skill-node-set.md),
  [the Slaanesh technology tree](../donors/slaanesh-technology-tree.md).
