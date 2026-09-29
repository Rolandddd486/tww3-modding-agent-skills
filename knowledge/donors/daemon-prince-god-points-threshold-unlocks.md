# Donor: Daemon Prince god points and their threshold unlocks

- **Donor identity**: the four faction resources `wh3_main_dae_khorne_points`,
  `wh3_main_dae_nurgle_points`, `wh3_main_dae_slaanesh_points`, `wh3_main_dae_tzeentch_points`
- **Donor status**: `inspected`
- **Observable role**: devotion values that unlock options as they cross thresholds
- **Relevant Blueprints**: [Pooled Resource](../blueprints/pooled-resource.md)
- **Capability demonstrated**: a **data-driven threshold consumer** of a pooled resource

## Why structurally relevant

It is a current vanilla case where reaching a resource threshold unlocks something through data
rather than script — the other consumer shape, next to script-evaluated thresholds.

## Evidence actually inspected

- Current data joins each god-point resource to a campaign-operation unlock threshold record, and to a
  payload component of type `unlock_pooled_resource_operation_set`.
- These are four of only five rows in each of those two tables.

## What an agent should inspect

- The threshold-operation set records the payload unlocks, and what an operation set contains.
- Which payload delivers the unlock, and when.

## What appears reusable

- The existence of a data route for threshold-driven unlocks.

## Tightly coupled to the vanilla feature

- The Daemon Prince's devotion design and its operation sets.

## Related mechanism owners

- None. No mod route through threshold operation sets is verified in the library.

## Explicitly not authorized

- Any claim that this route works for a new resource; it is unexamined beyond the join.

## Provenance

Current campaign-operation unlock threshold and payload component data.
