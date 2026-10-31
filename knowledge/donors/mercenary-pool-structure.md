# Donor: vanilla mercenary pools and their script calls

- **Donor identity**: the shipped mercenary-pool tables, read through the Regiments of Renown pools,
  and the shipped campaign scripts that call the faction mercenary-pool functions (one of them, the
  High Elf dragon encounters script, registers its own pool entries)
- **Observable role**: faction-level special recruitment pools filled by data and by script
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, shipped database tables
  (schema `5d841c5`) and the shipped script pack

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Special Recruitment Pool](../blueprints/special-recruitment-pool.md) | Pool data closure | `VERIFIED_REFERENCE` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) | pools, groups, pool-to-group junctions and faction-to-set junctions all present |
| [Special Recruitment Pool](../blueprints/special-recruitment-pool.md) | Registering a new entry | `VERIFIED_REFERENCE` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A, B | a shipped script registers entries with the singular call and its full parameter list |
| [Custom Unit](../blueprints/custom-unit.md) | Special recruitment pool | `VERIFIED_REFERENCE` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A, B | the pool layers and both script calls are present in vanilla |
| [Special Recruitment Pool](../blueprints/special-recruitment-pool.md) | Increasing stock | `VERIFIED_REFERENCE` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) B | 14 shipped scripts use the plural call |
| [Special Recruitment Pool](../blueprints/special-recruitment-pool.md) | Rank restrictions | `VERIFIED_REFERENCE` | none | 310 character-level restriction rows |
| [Special Recruitment Pool](../blueprints/special-recruitment-pool.md) | Replenishment and caps | `VERIFIED_REFERENCE` | none | unit-group columns for replenish chance, maximum and per-turn replenishment |
| [Special Recruitment Pool](../blueprints/special-recruitment-pool.md) | Button and panel text | `CANDIDATE_REFERENCE` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A | pools name a UI recruitment info, but that table does not decode with the schema in use |

## Why structurally relevant

A special pool looks like a data feature, and vanilla has rich data for it. The owning record shows
that data alone produced no button for a mod faction; this entry shows the data and script surfaces
an agent should read in vanilla before building one.

## Evidence actually inspected

- `mercenary_pools`: 64 pools, each with a recruitment source and a UI recruitment info; the Regiments
  of Renown pools use the source `wh3_main_regiments_of_renown_pool` and the info `renown`.
- `mercenary_pool_to_groups_junctions`: 1100 rows, with initial unit count and faction, subculture
  and technology requirements.
- `mercenary_unit_groups`: 800 rows, with replenish chance, maximum count, partial replenishment,
  maximum replenishment per turn and UI order.
- `faction_to_mercenary_set_junctions`: 268 rows; several Slaanesh factions bind the culture's
  renown pool.
- `campaign_mercenary_unit_character_level_restrictions`: 310 rows (unit, faction override,
  character level).
- `ui_mercenary_recruitment_infos_tables` did not decode as a table with schema `5d841c5` on 9.0.4.
- Scripts: `cm:add_unit_to_faction_mercenary_pool` appears in 4 shipped campaign scripts — one passes
  faction, unit, group, count, replenish chance, cap and further arguments for each entry — and
  `cm:add_units_to_faction_mercenary_pool` (faction, unit, count) in 14.

## What an agent should inspect

- A vanilla pool of the wanted kind and its groups and faction binding.
- A shipped script that registers entries, for the singular call's full argument list.

## What appears reusable

- The data layers and the two script calls' shapes.

## Tightly coupled to the vanilla feature

- The renown pools' unit lists, rank restrictions and the factions bound to them.

## Explicitly not authorized

- Treating the data rows as what creates a mod faction's pool: the owner's negative 1 shows they did
  not.
- Repeating the singular call for an entry that exists: the owner's component F crashed the game.

## Mechanism candidates

- None beyond the inspected rows.

## Provenance

Shipped 9.0.4 mercenary-pool tables and shipped campaign scripts. Function names, argument roles and
counts only; no script body is reproduced.
