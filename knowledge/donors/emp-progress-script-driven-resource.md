# Donor: `emp_progress`, a script-driven faction resource

- **Donor identity**: the pooled resource `emp_progress` and the feature script
  `script/campaign/wh2_dlc13_wulfhart_imperial_reinforcement.lua`
- **Donor status**: `inspected`
- **Observable role**: a 0–100 faction progress value that rises and falls with campaign events and
  unlocks things at thresholds
- **Relevant Blueprints**: [Pooled Resource](../blueprints/pooled-resource.md)
- **Capability demonstrated**: the **resource core** (definition, attachment, factors) of a
  **script-driven** resource, with script observation and script-evaluated thresholds

## Why structurally relevant

Many mod resources are moved by script rather than by effects. This donor is exactly that shape, and
its data chain is small enough to read completely.

## Evidence actually inspected

- Definition: faction scope, range 0–100, end-of-round income, persistent factors, not ignored by AI.
- Attachment: one campaign group, starting amount 0.
- Four factors are joined to it — and **no** effect is bound to any of them.
- No campaign-group pooled-resource effects exist for its group; thresholds are evaluated in script.
- Script reads it with `pooled_resource_manager():resource(key):value()` and changes it with
  `cm:faction_add_pooled_resource(faction, resource, factor, amount)`, naming a factor on every
  change.

## What an agent should inspect

- The four linked records: definition, factor junctions, campaign-group attachment and its member
  criteria.
- How the script chooses factors, and where it evaluates thresholds.

## What appears reusable

- A resource that needs no effect hooks when script owns every change.
- One factor per kind of change, so the resource's breakdown stays meaningful.

## Tightly coupled to the vanilla feature

- Its factor names, thresholds and rewards belong to the faction's feature.

## Related mechanism owners

- [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md)
  — the same add API, and why persistent factors need a delta

## Explicitly not authorized

- Concluding that effect hooks are never needed: this donor simply has none.

## Provenance

Current pooled-resource, factor-junction, effect-junction and campaign-group data; the current
feature script.
