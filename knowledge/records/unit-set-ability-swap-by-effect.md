# Replacing a land unit's built-in passive for a unit set through one effect

- **id**: `unit-set-ability-swap-by-effect`
- **Observable behaviour**: units that carry a vanilla passive on their land unit fight instead with a
  modified copy of it — here, the same passive with a cooldown. The swap comes from one effect that
  disables the original and enables the copy for a unit set of those units, delivered to their army by
  a hidden effect bundle.
- **Authority state**: `active`

## Components

### A. Disable the original and enable the copy through mod-authored unit-set ability rows

- **status**: `runtime_verified`
- **verified targets**: two vanilla rebirth-type passives on four carrier units in enemy set-piece
  battle armies, each passive replaced by a cooldown copy
- **observation**: in battle, the copy replaced the vanilla passive on the carrier units. Producer:
  human tester (the originating project's runtime pass of 2026-11-07).
- **validation date**: 2026-11-07
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. The vanilla precedent on a current build

- **status**: `static_only`
- **observation**: on the current build a vanilla alliance bundle applies, at `force_to_force_own`, an
  effect with two unit-set `disable` rows that switch off two land-unit passives. The unit-set ability
  family holds 45 `disable` rows in all.
- **validation date**: 2026-12-15
- **baseline**: game Steam build 27229048 (version label not established); tool `rpfm_cli` from the
  bundle published as 4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[static]  copy of the vanilla passive: unit_abilities + unit_special_abilities, new key and unique id,
          requires_effect_enabling = true, the original's deactivate flag, phase junctions and
          additional UI lines copied unchanged
[static]  a mod unit set naming the carrier land units
[static]  one mod effect with two rows in effect_bonus_value_unit_set_unit_ability_junctions:
            disable -> unit_set_unit_ability_junctions (unit set + the vanilla passive)
            enable  -> unit_set_unit_ability_junctions (unit set + the copy)
[static]  a hidden effect bundle carrying that effect at force_to_force_own,
          attached to the army through its set-piece army bundle
[runtime] in battle the carrier units have the copy and not the original
```

The individual edges were not isolated one by one. Only the end result was observed.

## Mandatory companions

- Both rows, `disable` for the original and `enable` for the copy, on the same unit set: the observed
  configuration. Removing the original any other way was not tested.
- The copy had `requires_effect_enabling = true` in the observed configuration; the other value was not
  tested on this route.
- Copy the original's phases, deactivate flag and UI lines unchanged, and change only the fields the
  design changes.
- Never edit the vanilla ability or its land-unit junction; the swap lives entirely in mod rows.

## Parameterizable dimensions

- The passive being replaced and the changed fields of its copy; the carrier units in the unit set;
  the effect and bundle keys.

## Applicability boundary

- Units of an army that receives a hidden force bundle at `force_to_force_own`; observed in enemy
  set-piece battle armies, single-player.

## Not shown by this evidence (does not block reuse)

- Delivery to a campaign army, or from any other carrier or scope (a skill, a technology, a hero's
  parent army): not observed.
- Active abilities, army abilities, or a unit set filtered by anything other than the carrier units.
- AI use beyond the battles observed; multiplayer.

## Negative knowledge

1. **Attempt (context)**: deliver an ability through a mod-authored unit-set pair from a hero's skill
   to its parent army
   ([agent-skill-to-parent-army…](agent-skill-to-parent-army-ability-or-attribute.md) negative 1).
   **Observed**: that earlier attempt did not deliver; its rows were not preserved.
   **Bounded conclusion**: a mod-authored pair is proven in this record's context only. The earlier
   failure stays unexplained, so the two results do not settle each other.

## Acceptance test for a new target

- In battle, the carrier units show the copy and not the original, and its changed field behaves as
  designed (for example, the cooldown).
- Units outside the unit set keep the original.
- If the delivery context differs (a campaign army, another carrier or scope), observe that context
  before claiming it.

## Dependencies and compatibility

- Depends on the vanilla passive and its land-unit junction as shipped. A game update that changes
  the original is not followed by the copy.

## Provenance

Project runtime observation (human tester), project source data, current vanilla inspection.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
