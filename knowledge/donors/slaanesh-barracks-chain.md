# Donor: a two-level Slaanesh barracks chain

- **Donor identity**: the building chain `wh3_main_sla_barracks`, levels `wh3_dlc27_sla_barracks_0`
  and `wh3_main_sla_barracks_1`
- **Observable role**: an ordinary secondary military building that recruits units
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, exact-value search of the
  chain and level keys across the decodable shipped database tables, schema `5d841c5`

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Building Chain](../blueprints/building-chain.md) | Chain and level definitions | `VERIFIED_REFERENCE` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) A | a chain row and two level rows, level 0 and level 1 |
| [Building Chain](../blueprints/building-chain.md) | Upgrade edges | `VERIFIED_REFERENCE` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) B | one explicit `from`/`to` row joins the two levels |
| [Building Chain](../blueprints/building-chain.md) | Construction candidate in the browser | `VERIFIED_REFERENCE` | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) | two building-set rows by chain, blank level, not excluded |
| [Building Chain](../blueprints/building-chain.md) | Faction and culture availability | `VERIFIED_REFERENCE` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) C | the chain sits in two availability sets |
| [Building Chain](../blueprints/building-chain.md) | Slot and location context | `VERIFIED_REFERENCE` | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) | one chain-set item in the generic minor secondary set |
| [Building Chain](../blueprints/building-chain.md) | Name, icon and description per level | `VERIFIED_REFERENCE` | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) | one culture-keyed variant row per level |
| [Building Chain](../blueprints/building-chain.md) | Construction cost, time and upkeep | `VERIFIED_REFERENCE` | none | the level rows carry cost and time |
| [Building Chain](../blueprints/building-chain.md) | Settlement tier required by a level | `VERIFIED_REFERENCE` | none | each level names a primary-slot level requirement |
| [Building Chain](../blueprints/building-chain.md) | Unit recruitment | `VERIFIED_REFERENCE` | none | five unit rows across the two levels |
| [Custom Unit](../blueprints/custom-unit.md) | Recruitment from a building | `VERIFIED_REFERENCE` | none | five unit rows across the two levels |
| [Building Chain](../blueprints/building-chain.md) | AI construction | `VERIFIED_REFERENCE` | none | two AI construction-value rows, one of them faction-specific |
| [Building Chain](../blueprints/building-chain.md) | Pooled-resource cost or effect | `CANDIDATE_REFERENCE` | none | a resource-cost record keyed like level 1 debits a pooled-resource factor, but the level's own cost column is empty and the binding was not found |

## Why structurally relevant

A small, ordinary recruitment chain shows most of the separate layers a secondary building needs in
one place, without the extra shapes of primaries, landmarks or ports.

## Evidence actually inspected

- `building_chains`: category `military`, a recognised superchain, can be dismantled.
- `building_levels`: level 0 costs 500 and builds in 1 turn; level 1 costs 2000 and builds in 3;
  both visible in the UI, both name one building instance, and they require primary-slot levels 1
  and 3.
- `building_upgrades_junction`: one row, level 0 to level 1.
- `building_culture_variants`: one row per level, culture-keyed, with icon and description fields.
- `building_set_to_building_junctions`: the chain in two culture military sets.
- `building_chain_set_items`: the chain in the generic minor secondary set.
- `building_chain_availability_sets`: two availability set ids.
- `building_units_allowed`: level 0 recruits two units, level 1 three.
- `cai_construction_system_building_values_tables`: two rows, one general and one for one faction.
- No `building_effects_junction` rows for either level.
- A `resource_costs` row and a pooled-resource junction both keyed `wh3_main_sla_barracks_1`
  (−300 of one factor), while that level's `resource_cost` column is empty. On 9.0.4, 555 of 5678
  levels fill that column.

## What an agent should inspect

- Every row above for the chain and its levels, before writing a new chain.
- For a pooled-resource construction cost, find how vanilla binds such a record to a level.

## What appears reusable

- The layered shape: chain, levels, edges, culture variants, set membership, availability,
  recruitment, AI values.

## Tightly coupled to the vanilla feature

- The culture's own sets and availability ids, and its pooled resource.

## Explicitly not authorized

- Treating membership in these exact sets as what a new chain needs; the owners say which layers
  were proven for a mod chain.

## Mechanism candidates

- None beyond the inspected rows.

## Provenance

Exact-value search of the shipped 9.0.4 database tables. Nothing vanilla is reproduced beyond keys,
column names, counts and small numeric values.
