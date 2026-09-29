# Donor: Daemon Prince god points and their threshold unlocks

- **Donor identity**: the four faction resources `wh3_main_dae_khorne_points`,
  `wh3_main_dae_nurgle_points`, `wh3_main_dae_slaanesh_points`, `wh3_main_dae_tzeentch_points`
- **Observable role**: devotion values that unlock options as they cross thresholds

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Pooled Resource](../blueprints/pooled-resource.md) | Threshold unlocks | `VERIFIED_REFERENCE` | none for a gameplay unlock | current data joins each resource to an unlock-threshold record and to an unlock payload — a data route for threshold unlocks |

## Why structurally relevant

A current vanilla case where reaching a resource threshold unlocks something through data rather
than script — the other shape next to script-evaluated thresholds.

## Evidence actually inspected

- Each resource is joined to a campaign-operation unlock-threshold record and to a payload component
  of type `unlock_pooled_resource_operation_set`.
- They are four of only five rows in each of those two tables.
- What an operation set contains, and when the payload fires, were not examined.

## What an agent should inspect

- The threshold-operation sets the payload unlocks, and what they contain.
- Which payload delivers the unlock, and when.

## What appears reusable

- The existence of a data route for threshold unlocks.

## Tightly coupled to the vanilla feature

- The Daemon Prince's devotion design and operation sets.

## Explicitly not authorized

- Any claim that this route works for a new resource.

## Provenance

Current campaign-operation unlock-threshold and payload-component data.
