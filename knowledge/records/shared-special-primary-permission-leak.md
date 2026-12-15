# A unit permission leaks through a shared special-settlement primary

- **id**: `shared-special-primary-permission-leak`
- **Observable behaviour**: after a mod grants a unit to a military group for its own garrison, that
  unit also appears in the garrisons of unrelated vanilla special settlements that share the same
  primary building; an isolated clone of that primary stops the leak.
- **Authority state**: `active`

## Components

### A. The leak and its repair

- **status**: `runtime_verified`
- **verified targets**: two families of special settlements whose occupied primary levels share one
  multi-group donor shape
- **observation**: mod wall units granted to one faction's military group became eligible inside two
  other cultures' settlement groups as well, producing the same unintended mix in both families; a
  faction-isolated clone of the special primary, binding only the owner's group, removed it.
  Producer: human tester, corroborated by current game-data inspection.
- **validation date**: not stated in the source
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[static]  an occupied special-primary level binds one armed-citizenry group per
          owner military grouping
[runtime] the engine filters those groups' members by
          units_to_groupings_military_permissions
[runtime]   -> a permission added for one mod garrison is global to that
               unit/military-group pair, not scoped to the mod's own group
[runtime] repair: clone the special primary for the faction, keeping levels, effects,
          presentation and upgrades, and bind only the owner's exact groups
```

## Mandatory companions

- Keep the global unit permission if the original custom garrison still needs it; fix the binding,
  not the permission.
- When adding a cross-culture permission, audit every shared multi-group special primary the owner
  can reach.

## Parameterizable dimensions

- The faction, the special primary, and the owner groups.

## Applicability boundary

- Two special-settlement families in one start-position context.

## Not shown by this evidence (does not block reuse)

- Deleting leaked units region by region.

## Negative knowledge

1. **Attempt**: scope a permission by adding it for one mod garrison group.
   **Observed**: it applied to every group that binds that military grouping.

## Acceptance test for a new target

- The mod's garrison still has its units.
- The shared vanilla settlements of other cultures no longer do.

## Dependencies and compatibility

- Depends on which vanilla special primaries the faction can occupy in the start position used.

## Provenance

Project runtime observation (human tester), current game-data inspection, project building tables.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`custom-unit-to-settlement-garrison-delivery`](custom-unit-to-settlement-garrison-delivery.md) — the
  garrison delivery whose permission leaked.
- [`hidden-inherited-buildings-still-recruit`](hidden-inherited-buildings-still-recruit.md) — the other
  recruitment side effect found in the same work.
