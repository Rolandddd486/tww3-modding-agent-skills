# Scripted faction-wide effect bundle reconciled from a building count

- **id**: `scripted-factionwide-effect-bundle-reconcile`
- **Observable behaviour**: the faction-wide value of an effect (here: army upkeep) changes with the
  number of qualifying buildings the faction owns, without accumulating across turns.
- **Authority state**: `active`

## Components

### A. Count-derived custom bundle, applied by remove-create-apply

- **status**: `runtime_verified`
- **verified targets**: one building line at three tiers, measured at 0, 1 and 2 qualifying buildings
- **observation**: the measured upkeep of an out-of-province army moved 2060 → 1957 → 1855, matching
  the expected −5% per qualifying building, with logs showing count, desired value and successful
  remove/create/apply. Producer: human tester.
- **validation date**: 2026-07-07
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Demolition, region loss, save/load reconciliation, stacking with other sources

- **status**: `runtime_pending`
- **observation**: none; listed by the source as partially validated behaviours.

### C. Direct data-driven route for the same effect and scope

- **status**: `runtime_rejected` in the tested context (see negative knowledge)

## Causal chain

```text
[runtime] trigger: building completed, turn boundary, or a load-safe point
[runtime]   -> iterate owned region slots/buildings
[runtime]   -> count EXACT owned level keys (only the qualifying tiers)
[runtime]   -> desired = qualifying_count * per-building value
[runtime]   -> remove the previously applied custom faction bundle
[runtime]   -> create_new_custom_effect_bundle
[runtime]   -> add_effect(wh_main_effect_force_all_campaign_upkeep,
                          faction_to_force_own, desired)
[runtime]   -> apply_custom_effect_bundle_to_faction
[static]  the building's own data row may keep a display-only effect
```

## Mandatory companions

- The scanner counts exact **owned level keys**; a chain or tooltip presence is not an owned level.
- Exactly one bundle at a time: remove the old, create one, apply one. Never stack history.
- Gameplay value lives only in the scripted bundle when this route is used; the data row stays
  display-only.
- The scope is `faction_to_force_own` and the value is the count-derived total, not a per-source
  increment.

## Parameterizable dimensions

- The qualifying level set, the per-source value, and the effect/scope pair.

## Applicability boundary

- One faction's own armies, measured on remote (out-of-province) armies.
- Increasing counts 0 → 1 → 2 only.

## Not shown by this evidence (does not block reuse)

- Decreasing counts through demolition or region loss, save/load reconciliation, or stacking with
  other effect sources (component B).
- Other effect types or scopes.
- Treating a tooltip as mechanical proof.

## Negative knowledge

1. **Attempt**: deliver the same effect and scope directly from the building's effects junction.
   **Observed**: remote-army upkeep did not change and no native effect text appeared, in this
   project's runtime context.
   **Bounded conclusion**: in that context the direct data route did not deliver; the scripted
   reconcile did.
   **Does not prove**: that this effect can never be delivered from a building — the cause was never
   isolated, so treat it as context-bound.
2. **Attempt**: an earlier scope change to a faction-wide building scope.
   **Observed**: supported only by static reasoning; it never became the successful route.
3. **Attempt**: accept a tier tooltip as evidence.
   **Observed**: the first run logged count = 0 and never created a bundle; the tooltip was
   display-only.
4. **Attempt**: match the chain key or a wrong runtime key in the scanner.
   **Observed**: qualifying count stayed 0.

## Acceptance test for a new target

- Measure the actual cost/benefit on the affected units at 0, 1 and 2 sources.
- Confirm the scanner count equals the owned exact levels.
- Confirm no duplicate bundles accumulate across turns.
- Test demolition, region loss and save/load separately before claiming them.

## Dependencies and compatibility

- Requires the campaign manager's custom effect bundle API in the target game version.

## Provenance

Project runtime observation (human tester) with measured in-game values, project script source,
project audit sections covering the failed direct route. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`building-level-factionwide-force-stat`](building-level-factionwide-force-stat.md) — a building row that **did** deliver a different effect (armour) at a different, factionwide building scope; the failure recorded here does not generalise to every building effect.
