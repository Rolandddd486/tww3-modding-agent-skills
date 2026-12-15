# Pattern: effects from buildings, technologies, skills, traits, items and bundles

> Established pattern. How any effect is attached to whatever carries it, and who receives it. For an
> effect whose job is to give units an ability, an attribute or an on-hit state, also follow
> [unit-payload-delivery](unit-payload-delivery.md).

## The structure

```text
carrier row ──► effect ──► scope ──► the receiver gets the effect's value
 (building level, technology,  (effects row     (who: the faction, its armies, a region,
  skill level, trait level,     + its text)      a province, a character, a building, ...)
  item, effect bundle)
```

Every carrier uses the same four columns — effect, scope, value, plus its own key — and the same
`effects` rows. What differs is only which table holds the row:

| Carrier | Table | Its own key | Note |
|---|---|---|---|
| building level | `building_effects_junction` | `building` (the level) | one row per level, carrying that level's total; a higher tier replaces the lower one ([record](../records/building-level-factionwide-force-stat.md)). The row also holds the value while damaged and while ruined |
| technology | `technology_effects_junction` | `technology` | applies once researched |
| skill level | `character_skill_level_to_effects_junctions` | `character_skill_key`, `level` | applies while the character has the skill |
| trait level | `trait_level_effects` | `trait_level` | applies while the character has that trait level |
| item | `ancillary_to_effects` | `ancillary` | applies while equipped |
| effect bundle | `effect_bundles_to_effects_junctions` | `effect_bundle_key` | applied by script, a mission or dilemma payload, a set-piece army, or the faction's starting effects |
| dynamic, script-built | a custom bundle created and applied by script | — | for values that follow a count: remove the old bundle, create one, apply one ([record](../records/scripted-factionwide-effect-bundle-reconcile.md)) |

## Step 1 — the effect

- **Reuse a vanilla effect** when one already does what you want, such as
  `wh_main_effect_force_stat_armour` or `wh_main_effect_force_all_campaign_upkeep`. Its consumer is
  built into the game, so the effect needs no junction.
- **Make your own effect** (a new `effects` row) when you need your own text or your own consumer
  junction.
  - Your own text: every effect that shows needs `effects_description_<effect>` in your loc. The
    description goes on the effect that does the work, not on a dummy.
  - Your own consumer junction: for unit payloads, see [unit-payload-delivery](unit-payload-delivery.md).
  - Other consumer families exist for building costs and times, pooled-resource factors and per-unit
    recruitment rules. Copy the row shape from a vanilla effect that does the same.
- The effect's `category` (`campaign`, `battle`, `both`) tells you where to look for the result. A
  battle stat does not show in a campaign tooltip ([record](../records/building-level-factionwide-force-stat.md)
  negative 2).

## Step 2 — the scope: who receives it

The scope key reads `<from>_to_<who>`. Scopes ending in `_unseen` apply without listing the effect on
the receiver; vanilla uses them for most technology and faction-wide effects.

| Who should receive it | Typical scope | Used by |
|---|---|---|
| the whole faction (income, growth, capacity, …) | `faction_to_faction_own_unseen` | technologies, buildings, bundles |
| every army of the faction | `faction_to_force_own_unseen`, `faction_to_force_own` | technologies (most common), bundles, buildings |
| every army, from a building | `building_to_force_own_factionwide` | buildings |
| the building's own region or province | `region_to_region_own`, `region_to_province_own_unseen`, `province_to_province_own_unseen` | buildings |
| the building itself | `building_to_building_own` | buildings |
| a character | `character_to_character_own` | skills, traits, items |
| a lord's own army | `general_to_force_own` | skills, traits, items |
| the army a hero is in | `agent_to_parent_army_own` | skills, traits, items |
| the army a bundle is applied to | `force_to_force_own` | bundles |
| the character's faction | `character_to_faction_unseen` | skills |

The proven set is every scope in this table. The originating mod uses each of them, from each carrier
shown, in a release that passed its owner's in-game test (counts under Evidence). For any other scope,
copy one vanilla row that uses that scope with the same carrier; it is the same structure.

## Step 3 — the value

`value` is the amount: a percentage or a flat number depending on the effect, or `1` for a switch
such as `enable`. Copy the twin's sign and size convention. Buildings carry each level's total, not
the increment.

## What breaks it

| Mistake | What happens | Evidence |
|---|---|---|
| A visible-scope effect used for display only | its line also fills the receiver's persistent effect list | [item skill](../records/item-skill-display-grant-and-tooltip-layers.md) negative 1 |
| A tooltip line taken as proof | the effect may still not apply; measure the result | [reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) negative 3 |
| A scripted value re-applied every turn without removing the old bundle | the value accumulates | [reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md), [autoresolve](../records/faction-scoped-autoresolve-strength.md) |
| A count read from chain keys or tooltip text instead of owned level keys | the count stays 0 | [reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) negative 4 |
| An army upkeep effect put directly on a building at a faction scope | in one project it did not change remote armies; the scripted bundle did | [reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) negative 1 — if a building effect does not apply, use the scripted bundle |
| A consumer value the engine does not know | the database rejects the row | [db-load closure](../records/character-skill-table-db-load-closure.md) negative 1 |

## Evidence

- **Released mod** (originating project, release-pack data at its current commit; each release passed
  its owner's in-game test):
  - skills: 1,778 rows, including 147 at `general_to_force_own`, 90 at `agent_to_parent_army_own` and
    36 at `faction_to_faction_own`;
  - technologies: 110 rows, including 75 at `faction_to_force_own_unseen` and 21 at
    `faction_to_faction_own_unseen`;
  - buildings: 934 rows, including 379 at `region_to_region_own`, 120 at
    `faction_to_faction_own_unseen` and 82 at `building_to_building_own`;
  - traits: 72 rows; items: 354 rows; bundles: 284 rows, 215 of them at `force_to_force_own`.
- **Vanilla, build 27229048**:
  - technologies: 4,079 rows, mostly `faction_to_force_own_unseen` (1,930) and
    `faction_to_faction_own_unseen` (898);
  - buildings: 23,826 rows over 195 scopes;
  - skills: 18,695 rows; traits: 1,870 rows; items: 4,922 rows; bundles: 18,259 rows;
  - effects: 8,443 campaign, 7,839 battle and 1,523 both.
- **Records**: [building stat](../records/building-level-factionwide-force-stat.md),
  [reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md),
  [seduction](../records/skill-seduction-budget-and-capacity.md) (faction scopes from a skill),
  [autoresolve](../records/faction-scoped-autoresolve-strength.md),
  [technology → trait](../records/technology-research-to-visible-character-trait.md).
