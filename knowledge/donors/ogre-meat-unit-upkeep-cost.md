# Donor: Ogre meat as a unit upkeep cost

- **Donor identity**: the resource cost `wh3_main_ogr_meat_upkeep`, used by 53 units through
  `main_unit_resource_costs_junctions`
- **Observable role**: units that consume a pooled resource as upkeep

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Pooled Resource](../blueprints/pooled-resource.md) | Upkeep costs | `VERIFIED_REFERENCE` | none | 53 units carry this upkeep cost, and its debit of a pooled-resource factor was traced |
| [Pooled Resource](../blueprints/pooled-resource.md) | Recruitment costs | `CONTRAST_REFERENCE` | none | no vanilla unit carries a pooled-resource **recruitment** cost through this table, so the upkeep precedent does not show that a recruitment cost works |
| [Pooled Resource](../blueprints/pooled-resource.md) | Other costs | `CANDIDATE_REFERENCE` | none | about 35 current tables reference resource costs; none of those other consumers was inspected |

## Why structurally relevant

"Units cost my resource" is a common request, and current data has a table route for it; this is the
only vanilla user of that route for units.

## Evidence actually inspected

- 53 units carry an **upkeep** resource cost; every one is this cost. None carries a recruitment
  resource cost.
- The cost debits a pooled-resource **factor** (`wh3_main_ogr_meat_factor_army_upkeep`, −1 per unit,
  absolute) through `resource_cost_pooled_resource_junctions`.
- About 35 current tables reference resource costs — rituals, technologies, building levels, unit
  purchasable effects and teleportation node templates among them.
- How the upkeep factor connects to its army-level resource was not traced.

## What an agent should inspect

- The cost record, its pooled-resource junction, and the factor's link to its resource.
- For a recruitment cost: current script and UI evidence first. The Total War Modding wiki's
  unit-cost guide (2023) builds one with script-driven UI.

## What appears reusable

- Upkeep in a pooled resource, through a factor.

## Tightly coupled to the vanilla feature

- The meat resource's military-force scope and its army economy.

## Explicitly not authorized

- Assuming the same table gives a recruitment cost.
- Assuming a faction-scope resource behaves like this military-force one.

## Mechanism candidates

- **`MECHANISM CANDIDATE`**: the one inspected cost, `wh3_main_ogr_meat_upkeep`, debits a
  pooled-resource **factor** through `resource_cost_pooled_resource_junctions`, and the 9.0.1 schema
  lets about 35 tables reference resource costs. Scope: that cost and that junction, plus schema
  references; whether other pooled-resource costs, or those consumer tables, work the same way was
  not inspected.
- **`MECHANISM CANDIDATE`** (negative): on 9.0.1, no vanilla unit carries a pooled-resource
  recruitment cost through `main_unit_resource_costs_junctions`. Scope: that table and that version.
  It says nothing about whether the engine can support one.

## Provenance

Current unit resource cost, resource cost and cost-junction data; current schema references to
resource costs; Total War Modding wiki, *Tutorial:Pooled Resource Unit Costs* (2023-07-15).
