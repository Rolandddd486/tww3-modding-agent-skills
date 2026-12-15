# Raising one faction's autoresolve strength

- **id**: `faction-scoped-autoresolve-strength`
- **Observable behaviour**: one faction's autoresolved battles go visibly better, without changing any
  manual-battle stat.
- **Authority state**: `active`

## Components

### A. Hidden combat-potential effects on a whitelisted unit set

- **status**: `runtime_verified` for the observed outcome
- **verified targets**: one faction, in a new campaign
- **observation**: the user reported the autoresolve test passed and a new-campaign smoke test
  passed. That confirms the observed outcome, not a measured casualty ratio, and not every member or
  exclusion of the unit set individually. Producer: human tester.
- **validation date**: 2026-09-09
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Old saves

- **status**: `static_only`
- **observation**: the first-tick and turn-start reconcile would apply the bundle to an existing save,
  but only a new campaign was confirmed.

## Causal chain

```text
[static]  two hidden effects using the native combat_potential_melee_mod and
          combat_potential_ranged_mod consumers through
          effect_bonus_value_ids_unit_sets, each over an explicit unit-set whitelist
[static]  both at faction_to_force_own, in one permanent effect bundle
[runtime] first tick and faction turn start: apply the bundle to the living faction
          only if it is absent — never reapply or accumulate
[runtime] the faction's autoresolve results improve
```

## Mandatory companions

- Apply once, idempotently; reapplying each turn would accumulate.
- An explicit whitelist of units: membership is what scopes the bonus to the faction's own units and
  keeps foreign or duplicate units out.
- The bonus is per combat-potential component; it is not a combined percentage and not a win-chance
  change.

## Parameterizable dimensions

- The faction, the unit whitelist and the values.

## Applicability boundary

- One faction, single-player, new campaign.

## Not shown by this evidence (does not block reuse)

- A measured ratio, per-unit or foreign-faction exclusions tested one by one, or old-save behaviour.
- New consumers or other scopes.
- Community global autoresolve modifiers: this is a different mechanism.

## Negative knowledge

- None recorded at the source.

## Acceptance test for a new target

- Autoresolve outcomes improve for the faction and not for others.
- Manual-battle stats are unchanged.
- The bundle exists once after several turns and after a reload.

## Dependencies and compatibility

- The whitelist is built from current game membership and paid-content coverage; it must be rebuilt
  when the game adds units.

## Provenance

Project runtime observation (human tester), project DB and script source, current vanilla membership
and consumer inspection. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
