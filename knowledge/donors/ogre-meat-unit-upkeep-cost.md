# Donor: Ogre meat as a unit upkeep cost

- **Donor identity**: the resource cost `wh3_main_ogr_meat_upkeep`, used by 53 units through
  `main_unit_resource_costs_junctions`
- **Donor status**: `inspected`
- **Observable role**: units that consume a pooled resource as upkeep
- **Relevant Blueprints**: [Pooled Resource](../blueprints/pooled-resource.md)
- **Capability demonstrated**: a **data-driven cost consumer** of a pooled resource

## Why structurally relevant

"Units cost my resource" is a common request. Current data has a table route for it; this donor is
the only vanilla user of that route for units.

## Evidence actually inspected

- 53 units carry an **upkeep** resource cost; every one is this cost.
- The cost debits a pooled-resource **factor** (`wh3_main_ogr_meat_factor_army_upkeep`, −1 per unit,
  absolute), through `resource_cost_pooled_resource_junctions`.
- **No** vanilla unit carries a pooled-resource **recruitment** cost through this table.
- About 35 current tables reference resource costs — rituals, technologies, building levels, unit
  purchasable effects, teleportation node templates among them — so costs are a general route, not
  a unit-only one.
- How the upkeep factor connects to its army-level resource was not traced.

## What an agent should inspect

- The resource cost record, its pooled-resource junction, and the factor's link to its resource.
- For a recruitment cost: current script and UI evidence first — the Total War Modding wiki's unit
  cost guide (2023) builds recruitment costs with script-driven UI, and current data shows no vanilla
  recruitment-cost row to copy.

## What appears reusable

- Upkeep in a pooled resource, through a factor, for a roster of units.

## Tightly coupled to the vanilla feature

- The meat resource's military-force scope and its army economy.

## Related mechanism owners

- None. No mod route through resource costs is verified in the library.

## Explicitly not authorized

- Assuming the same table gives a recruitment cost.
- Assuming a faction-scope resource behaves like this military-force one.

## Provenance

Current unit resource cost, resource cost and cost-junction data; current schema references to
resource costs; Total War Modding wiki, *Tutorial:Pooled Resource Unit Costs* (2023-07-15).
