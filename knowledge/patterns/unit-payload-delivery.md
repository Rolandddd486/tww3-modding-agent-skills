# Pattern: giving units a state or an ability through an effect

> Established pattern. How any skill, trait, item, technology, building or bundle gives units a
> battle ability, an attribute, an on-hit state (a poison such as 渐亡毒), a state on themselves, or a
> stat. The payload is a parameter: frenzy, Slow Death or your own ability all go the same way. How
> the effect itself is attached and scoped is in [effect-delivery](effect-delivery.md).

## The structure

```text
carrier row ─► effect at a scope ─► consumer row ─► [wrapper: payload + unit set] ─► payload
 (who carries)  (who receives)     (what kind)       (which units, optional)          (what they get)
```

Make three choices:

- **What**: the payload kind decides the consumer family.
- **Who**: the recipients decide the scope.
- **Which units**: a filter means a unit-set family.

## Step 1 — the payload

| You want units to… | Payload |
|---|---|
| have a battle ability, active or passive | a unit ability (`unit_abilities` + `unit_special_abilities`) |
| carry a state on themselves — a buff, regeneration, a conditional attribute | a passive ability whose phase targets the unit itself |
| have an attribute (perfect vigour, cannot die, …) | a unit attribute |
| inflict a state on the enemies they hit (poison, Slow Death, …) | a contact phase. A unit can carry several contact states at once |
| inflict it **always**, as part of the unit itself | the same contact phase, set on the unit's own weapon — see the last two rows of step 2 |
| get a stat change | a stat bonus value |
| fire different ammunition | a missile weapon |

Reuse a vanilla payload as it is: [Slow Death](../donors/slow-death-contact-phase.md) is one. Or
build a copy of one with your changes:

- abilities: [clone](../records/character-ability-clone-vortex-and-summon.md);
- passives on a unit: [swap](../records/unit-set-ability-swap-by-effect.md);
- a passive whose phase grants an attribute: [carrier](../records/technology-carrier-skill-conditional-army-attribute.md);
- when a passive switches on and off: [gating](../records/passive-ability-activation-gating.md).

## Step 2 — the consumer family

| Payload | Filter | Consumer rows | Bonus value |
|---|---|---|---|
| ability | none | `effect_bonus_value_unit_ability_junctions` | `enable` (`disable` removes) |
| ability | unit set | `effect_bonus_value_unit_set_unit_ability_junctions` → `unit_set_unit_ability_junctions` (payload + unit set) | `enable`, `disable` |
| attribute | none | `effect_bonus_value_unit_attribute_junctions` | `enable` |
| attribute | unit set | `effect_bonus_value_unit_set_unit_attribute_junctions` → `unit_set_unit_attribute_junctions` | `enable` |
| contact state | the bearer's own attacks | `effect_bonus_value_special_ability_phase_record_junctions` | `active` |
| contact state | unit set | `effect_bonus_value_unit_set_special_ability_phase_junctions` → `unit_set_special_ability_phase_junctions` | `active` |
| stat | unit set | `effect_bonus_value_ids_unit_sets` | the stat's bonus value |
| ammunition | — | `effect_bonus_value_missile_weapon_junctions` | `enable` |
| a unit's built-in ability | — | `land_units_to_unit_abilites_junctions`, with no effect | — |
| a unit's built-in contact state, in melee | — | the `contact_phase` column of the unit's melee weapon (`melee_weapons`); copy the twin's weapon under your key and point the land unit at it | — |
| a unit's built-in contact state, on missiles | — | the `contact_stat_effect` column of its projectile (`projectiles`), the same way | — |

The wrapper rows of the unit-set families are your own: give them your own keys. Unit sets select by
caste, category, class or unit, with exclusions. `all_units` covers every unit class, commanders
included; `characters` covers lords and heroes.

## Step 3 — the scope

Use the scope of [effect-delivery](effect-delivery.md) step 2 for the recipients you want. The
families above are proven with mod-authored rows at these scopes:

| Scope | Families proven with mod rows |
|---|---|
| `character_to_character_own` | ability, phase record, ammunition |
| `agent_to_parent_army_own` — the army a hero is in | ability, unit-set ability, unit-set attribute, unit-set phase, stat |
| `general_to_force_own` — a lord's own army | ability, unit-set ability, unit-set attribute, unit-set phase, stat |
| `faction_to_force_own_unseen` — every army, from a technology | unit-set attribute, unit-set phase, stat |
| `force_to_force_own` — the army carrying a bundle | unit-set ability (including a swap), stat |
| `character_to_force_own_unseen` | army abilities |

For a family and scope pair not in this table, copy a vanilla row of that family used at that scope.
The structure is the same, and your test confirms it.

## Step 4 — reuse or author

1. Search for the payload's key in its family's tables. If a vanilla effect already gives exactly
   that payload to the units you want, reuse the effect. Never edit it.
2. Otherwise make your own effect, its consumer row and, for a unit-set family, your own wrapper key.
3. Attach the effect to its carrier at the chosen scope ([effect-delivery](effect-delivery.md)).
4. Give the effect its description text, so the carrier's tooltip says what it does.

## What breaks it

| Mistake | What happens | Evidence |
|---|---|---|
| A scripted skill grant on a skill with no node row in the character's tree | nothing is granted, silently | [carrier](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1 |
| An engine value the game does not know | the database rejects the row | [db-load closure](../records/character-skill-table-db-load-closure.md) negative 1 |
| An auto-deactivate flag treated as a trigger | the passive is suppressed while the flag is true, active otherwise | [gating](../records/passive-ability-activation-gating.md) negative 1 |
| "Once per N kills" built from a kill-count gate | it fires once, ever; it needs a battle script | [gating](../records/passive-ability-activation-gating.md) negative 2 |
| A status meant to show on unit cards delivered as a passive | passive effects never reach the unit card | [trial](../records/battle-designated-unit-trial.md) negative 1 |
| Replacing a built-in passive with only an `enable` row for the copy | the proven swap also disables the original in the same effect; do both | [swap](../records/unit-set-ability-swap-by-effect.md) |

## Worked example: 渐亡毒 for a hero's army through a hidden skill

| Choice | Answer |
|---|---|
| Payload | the vanilla contact phase `wh2_dlc17_unit_contact_slow_death` ([donor](../donors/slow-death-contact-phase.md)) |
| Recipients | every unit of the hero's army → `agent_to_parent_army_own` |
| Filter | `all_units`, or a narrower set |
| Rows | your effect; one `effect_bonus_value_unit_set_special_ability_phase_junctions` row (`active`) → your key in `unit_set_special_ability_phase_junctions` naming Slow Death and the unit set; the skill's `character_skill_level_to_effects_junctions` row at `agent_to_parent_army_own`; the effect's description text |
| Carrier | a hidden skill, acquired the way the hero's other hidden skills are; scripted grants need a node in his own tree |
| Test in game | enemies hit by that army's units show 渐亡毒 and lose health over time; another army's units do not apply it |

For a lord's own army, use `general_to_force_own` instead. For a technology that covers every army,
use `faction_to_force_own_unseen` on the technology's effect row. Everything else stays the same.

## Evidence

- **Records** (runtime-verified, one target each):
  - [contact phase](../records/army-characters-contact-phase-via-unit-set-wrapper.md);
  - [agent-skill](../records/agent-skill-to-parent-army-ability-or-attribute.md);
  - [carrier](../records/technology-carrier-skill-conditional-army-attribute.md);
  - [clone](../records/character-ability-clone-vortex-and-summon.md);
  - [swap](../records/unit-set-ability-swap-by-effect.md);
  - [autoresolve](../records/faction-scoped-autoresolve-strength.md);
  - [garrison unit](../records/custom-unit-to-settlement-garrison-delivery.md) and
    [kill-charged passive](../records/kill-charged-passive-winds-reserve.md) (built-in abilities).
- **Released mod**: the scope table above lists the families its release data uses at each scope,
  from skills, traits, items, technologies and bundles. Its releases passed its owner's in-game test.
- **The user's own runtime knowledge** (2026-12-15): one unit can carry several contact states.
- **Vanilla census**, build 27229048: the families hold 5,632, 723, 64, 518, 46, 97, 9,635 and 256
  rows respectively. 329 of 1,281 melee weapons carry a `contact_phase`, and 278 of 1,093 projectiles
  a `contact_stat_effect`.
