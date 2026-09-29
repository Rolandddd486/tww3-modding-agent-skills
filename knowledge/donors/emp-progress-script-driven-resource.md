# Donor: `emp_progress`, a script-driven faction resource

- **Donor identity**: the pooled resource `emp_progress` and the feature script
  `script/campaign/wh2_dlc13_wulfhart_imperial_reinforcement.lua`
- **Observable role**: a 0–100 faction progress value that rises and falls with campaign events and
  unlocks things at thresholds

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Pooled Resource](../blueprints/pooled-resource.md) | Definition | `VERIFIED_REFERENCE` | none | its definition record was read |
| [Pooled Resource](../blueprints/pooled-resource.md) | Campaign attachment | `VERIFIED_REFERENCE` | none — the resource record names it only as a dependency | its campaign-group attachment was read |
| [Pooled Resource](../blueprints/pooled-resource.md) | Factors | `VERIFIED_REFERENCE` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) — changes go through a factor | its factor junctions were read |
| [Pooled Resource](../blueprints/pooled-resource.md) | Script-driven change | `VERIFIED_REFERENCE` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | the script's add calls were read |
| [Pooled Resource](../blueprints/pooled-resource.md) | Reading the current value | `VERIFIED_REFERENCE` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | the script's reads were read |
| [Pooled Resource](../blueprints/pooled-resource.md) | Threshold unlocks | `VERIFIED_REFERENCE` | none for a gameplay unlock | the script evaluates its thresholds itself |

## Why structurally relevant

Many mod resources are moved by script rather than by effects. This donor is that shape, and its data
chain is small enough to read completely.

## Evidence actually inspected

- Definition: faction scope, range 0–100, end-of-round income, persistent factors, not ignored by AI.
- Attachment: one campaign group, starting amount 0.
- Four factors are joined to it; **no** effect is bound to any of them.
- No campaign-group pooled-resource effects exist for its group.
- The script reads it with `pooled_resource_manager():resource(key):value()`, changes it with
  `cm:faction_add_pooled_resource(faction, resource, factor, amount)` naming a factor each time, and
  compares it with its own threshold list.

## What an agent should inspect

- The four linked records — definition, factor junctions, campaign-group attachment and its member
  criteria.
- How the script chooses a factor per kind of change, and where it evaluates thresholds.

## What appears reusable

- A resource with factors but no effect hooks, when script owns every change.

## Tightly coupled to the vanilla feature

- Its factor names, thresholds and rewards.

## Explicitly not authorized

- Concluding that effect hooks are never needed: this donor simply has none.

## Provenance

Current pooled-resource, factor-junction, effect-junction and campaign-group data; the current
feature script.
