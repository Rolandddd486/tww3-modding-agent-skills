# Upgraded character abilities by cloning: explosion vortex and summon

- **id**: `character-ability-clone-vortex-and-summon`
- **Observable behaviour**: one custom character has an upgraded copy of a vanilla explosion ability
  with its own damage and radius, and a summon that brings a normal unit onto the field a limited
  number of times and starts the battle already on cooldown.
- **Authority state**: `active`

## Components

### A. Explosion ability cloned with a new vortex

- **status**: `runtime_verified`
- **verified targets**: one character, one cloned explosion ability
- **observation**: the user confirmed the upgraded ability correct, including armour-piercing damage.
  Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Summon with limited uses and an initial cooldown

- **status**: `runtime_verified`
- **verified targets**: the same character, one summon
- **observation**: with the initial recharge equal to the recharge time, the summon was unavailable at
  battle start and usable once the cooldown ran out. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
Explosion
[static]  the vanilla ability has no phase junction and no projectile: ALL of its
          damage is the battle_vortexs row named by unit_special_abilities.vortex
[static]  clone unit_abilities + unit_special_abilities (new unique id), point
          `vortex` at a new battle_vortexs row
[runtime] damage 0 + damage_ap > 0 -> pure armour-piercing damage
[static]  goal_radius, expansion_speed, detonation_force, affects_allies
[static]  grant with a mod `enable` effect on a character skill
          (character_to_character_own); no land-unit ability junction row

Summon
[static]  unit_special_abilities.spawned_unit -> a normal land_units key
[static]  num_uses = uses; recharge_time = cooldown
[runtime] initial_recharge = seconds of cooldown ALREADY RUNNING at battle start
```

## Mandatory companions

- Keep `(goal_radius - start_radius) / expansion_speed` within the vortex duration, or it expires
  before reaching full size; almost all vanilla fixed vortices obey this.
- Knockback scales with `detonation_force` times `expansion_speed`; lower one when raising the other
  to keep knockback unchanged.
- `affects_allies = false` is the friendly-fire switch.
- Keep the vanilla additional UI lines of the donor ability on the clone.
- A normal (non-summoned) unit does not decay; say so in an additional UI line.

## Parameterizable dimensions

- Damage, armour-piercing damage, radius, expansion speed, knockback, friendly fire; the summoned
  unit, uses, recharge and initial recharge.

## Applicability boundary

- A character whose abilities come only from skill effects. A character whose base ability sits on
  its land unit needs the vanilla base disabled or superseded first.

## Not shown by this evidence (does not block reuse)

- Visual scaling: the shared visual effect is not scaled, so a larger radius looks smaller than its
  damage area.
- AI use and autoresolve of the clones.

## Negative knowledge

- None recorded at the source beyond the boundaries above.

## Acceptance test for a new target

- The clone deals the intended damage type over the intended area, and friendly fire behaves as set.
- The summon is unavailable at battle start for the intended time, then usable the intended number
  of times.
- The vanilla ability on other characters is unchanged.

## Dependencies and compatibility

- `initial_recharge` has no schema description; its meaning here comes from the runtime observation.

## Provenance

Project runtime observation (human tester), project DB source, vanilla vortex rows inspected for the
duration rule (not copied). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
