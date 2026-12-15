# A building level adds a stat to every army of the faction

- **id**: `building-level-factionwide-force-stat`
- **Observable behaviour**: owning a particular building level gives every unit in every army of the
  faction more armour, including armies far from the building's province, and the higher tier's
  value replaces rather than adds to the lower tier's.
- **Authority state**: `active`

## Components

### A. Generic force stat at the factionwide building scope

- **status**: `runtime_verified`
- **verified targets**: one building line at two tiers
- **observation**: the user confirmed the armour change in game, with the higher tier giving its own
  total rather than an accumulated value. Producer: human tester.
- **validation date**: 2026-06-30
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. The same values from a faction-mechanic stage

- **status**: `static_only`
- **observation**: stage bundle rows carry matching values, but no stage runtime observation exists.
  Source and scope differ, so the building PASS does not transfer.

### C. Source check on the current build

- **status**: `static_only`
- **observation**: on the current build the armour effect and the factionwide building scope both
  still exist. Not observed at runtime on this build.
- **validation date**: 2026-09-28
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[static]  building level owned
[static]    -> building_effects_junction
[static]    -> wh_main_effect_force_stat_armour @ building_to_force_own_factionwide
[runtime]   -> units in the faction's forces, including remote ones, gain the stat
[static]  the effect has battle category and no unit-set bonus-value binding, so
          within the scope it applies to all units
```

## Mandatory companions

- A generic effect without a unit-set binding; no mod unit set is needed for "all units".
- The factionwide building scope.
- One row per level, carrying that level's total.
- Accept on battle or unit stats; a campaign tooltip may not show a battle stat.

## Parameterizable dimensions

- The building levels and their values.

## Applicability boundary

- One building line, single-player; measured on remote armies and different unit types.

## Not shown by this evidence (does not block reuse)

- Stage, technology or skill delivery of the same stat (component B and beyond).
- Damaged or ruined building behaviour, and stacking across several buildings.
- Other effects at this scope without their own observation: in another project context, an upkeep
  effect delivered directly from a building did not change remote armies (see the related record).

## Negative knowledge

1. **Attempt**: assume every armour effect needs a unit-set binding.
   **Observed**: a vanilla precedent and this runtime both show the generic effect working without
   one.
2. **Attempt**: judge the effect failed because the campaign tooltip did not show it.
   **Bounded conclusion**: a battle-category effect is judged on battle stats.

## Acceptance test for a new target

- With none, the lower and the higher tier: the stat differs by the intended totals.
- Remote armies and several unit types are affected.
- The higher tier does not accumulate on top of the lower.

## Dependencies and compatibility

- None beyond the effect and scope named.

## Provenance

Project runtime observation (human tester), project generator and DB source, project armour and scope
probes, a vanilla building used as precedent. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`scripted-factionwide-effect-bundle-reconcile`](scripted-factionwide-effect-bundle-reconcile.md) —
  a faction-wide effect that did **not** deliver from a building row in its context, and the scripted
  route that did.
