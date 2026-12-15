# Pattern: giving units a state or an ability through an effect

> Generalized pattern, **established** against
> [ARCHITECTURE_DIRECTION §10](../../docs/design-history/ARCHITECTURE_DIRECTION.md) (check at the
> end). It states the structure shared by the delivery owners linked below and which of its parts
> vary. Mechanism facts and runtime evidence stay in those owners. Using the pattern for a new state
> or ability is a **new target**: it still needs its own in-game acceptance. Every vanilla key and
> count here comes from game build 27229048: confirm a key in the user's installed data before using
> it.

## Use it when

A skill, trait, item, technology, building or effect bundle must give units something in battle:

- a battle ability, either an active one or a passive one;
- a unit attribute;
- a state they inflict on the enemies they hit (a poison such as Slow Death);
- a state on themselves;
- a stat change.

Use it whenever an owner proves the route for a *different* payload than yours, for example frenzy
when you want 渐亡毒.

## The shared structure

```text
carrier row            skill level · trait level · ancillary · technology · building level · effect bundle
  └─ effect, at a scope   ← WHO receives it (the character, a hero's army, every army, ...)
       └─ consumer row    ← WHAT reaches the units (one bonus-value junction family)
            └─ [wrapper row: payload + unit set]   ← WHICH units, in the unit-set families only
                 └─ payload   ability · attribute · contact phase · stat bonus value
```

The three choices are independent:

- the **payload kind** decides the family;
- the **recipients** decide the scope;
- a **filter** decides the unit set.

A unit's built-in abilities skip the effect entirely: they sit on its land unit (step 3, last row).

## Step 1 — name the payload

| You want units to… | Payload object | Note |
|---|---|---|
| have a battle ability (button or passive) | a unit ability with its special ability | |
| carry a **state on themselves** — a buff, regeneration, a conditional attribute | a passive ability whose phase targets the unit itself | proven for one shape only: a single phase granting an attribute while a health condition holds ([technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md) A). A phase that heals or changes stats on the unit itself has no owner. Switching rules: [passive-ability-activation-gating](../records/passive-ability-activation-gating.md) (static) |
| have an attribute (perfect vigour, cannot die, …) | a unit attribute | |
| **inflict a state on enemies they hit** (poison, Slow Death, …) | a contact phase | on the current build, every phase the effect families deliver is a contact phase ([donor](../donors/slow-death-contact-phase.md)) |
| get a stat change | a bonus value over a unit set, or a generic stat effect | |
| fire different ammunition | a missile-weapon junction | |

If the payload does not exist in vanilla, build it first by copying a vanilla ability or phase:

- [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md);
- [unit-set-ability-swap-by-effect](../records/unit-set-ability-swap-by-effect.md);
- [ability-tooltip-additional-effect-lines](../records/ability-tooltip-additional-effect-lines.md).

## Step 2 — choose who receives it (the effect scope)

| Recipients | Scope | Proven by, and for which payload |
|---|---|---|
| the character's own unit | `character_to_character_own` | abilities: [clone](../records/character-ability-clone-vortex-and-summon.md) A; [technology → trait](../records/technology-research-to-visible-character-trait.md) A |
| every unit in the army a hero is in | `agent_to_parent_army_own` | an ability: [agent-skill](../records/agent-skill-to-parent-army-ability-or-attribute.md) A (vanilla rows) and [technology carrier](../records/technology-carrier-skill-conditional-army-attribute.md) A (mod rows); an attribute: [agent-skill](../records/agent-skill-to-parent-army-ability-or-attribute.md) B (a vanilla effect); a contact phase: [contact phase](../records/army-characters-contact-phase-via-unit-set-wrapper.md) A (mod rows) |
| the units of an army that carries a bundle | `force_to_force_own` | an ability swap, from a bundle on a set-piece army: [swap](../records/unit-set-ability-swap-by-effect.md) A |
| the faction's armies | `faction_to_force_own` | a **stat** only — combat potential for autoresolve, from a bundle: [autoresolve](../records/faction-scoped-autoresolve-strength.md) A. No ability, attribute or state is proven here |
| the faction's armies, as vanilla technologies do it | `faction_to_force_own_unseen` | **none**. This is the scope most vanilla technology unit effects use; a technology's own effect rows have no owner ([gap H2](../GAPS.md)) |
| the faction's armies, from a building | `building_to_force_own_factionwide` | a **stat** only — a generic armour effect: [building stat](../records/building-level-factionwide-force-stat.md) A |
| a **lord's** own army | `general_to_force_own`, `general_to_force_own_unseen` | **none** — vanilla uses both often; no owner has proven them ([gap H4](../GAPS.md)) |

## Step 3 — pick the consumer family

Row counts are vanilla, from build 27229048. "Mod rows proven" says whether a mod-authored effect
and junction row in that family has passed in game.

| Payload | Filter | Consumer family | Bonus value | Vanilla rows | Mod rows proven | Owners |
|---|---|---|---|---|---|---|
| ability | none | `effect_bonus_value_unit_ability_junctions` | `enable` (also `disable`, cooldown and cost modifiers) | 5,632 | **yes**: at `agent_to_parent_army_own` and at `character_to_character_own` | [technology carrier](../records/technology-carrier-skill-conditional-army-attribute.md) A; [clone](../records/character-ability-clone-vortex-and-summon.md) A (see Evidence) |
| ability | unit set | `effect_bonus_value_unit_set_unit_ability_junctions` → `unit_set_unit_ability_junctions` | `enable`, `disable` | 723 | **yes**, at `force_to_force_own` from a bundle; one unexplained failure from a hero's skill | [swap](../records/unit-set-ability-swap-by-effect.md) A; [agent-skill](../records/agent-skill-to-parent-army-ability-or-attribute.md) A (vanilla rows), negative 1 |
| attribute | none | `effect_bonus_value_unit_attribute_junctions` | `enable`, `disable` | 64 | no — a vanilla effect only | [agent-skill](../records/agent-skill-to-parent-army-ability-or-attribute.md) B |
| attribute | unit set | `effect_bonus_value_unit_set_unit_attribute_junctions` → `unit_set_unit_attribute_junctions` | `enable` | 518 | no | — |
| contact phase | the bearer's own attacks | `effect_bonus_value_special_ability_phase_record_junctions` | `active` | 46 | no | — ([donor](../donors/slow-death-contact-phase.md)) |
| contact phase | unit set | `effect_bonus_value_unit_set_special_ability_phase_junctions` → `unit_set_special_ability_phase_junctions` | `active` | 97 | **yes**, at `agent_to_parent_army_own`, with a mod-owned junction key | [contact phase](../records/army-characters-contact-phase-via-unit-set-wrapper.md) A |
| stat | unit set | `effect_bonus_value_ids_unit_sets` | the stat's bonus value | 9,635 | yes, for combat potential from a bundle | [autoresolve](../records/faction-scoped-autoresolve-strength.md) A |
| stat | every unit in scope | a generic stat effect with no unit-set binding | — | — | yes, from a building | [building stat](../records/building-level-factionwide-force-stat.md) A |
| ammunition | — | `effect_bonus_value_missile_weapon_junctions` | `enable` | 256 | no | — |
| built-in ability | — | `land_units_to_unit_abilites_junctions` (no effect) | — | — | yes | [garrison unit](../records/custom-unit-to-settlement-garrison-delivery.md); [kill-charged passive](../records/kill-charged-passive-winds-reserve.md) A (limited to one culture) |

One payload can sit in several families at once. On the current build, frenzy is reached through the
unit-set family by one vanilla effect and through the direct family by three others.

## Step 4 — reuse vanilla, or author

1. **Search the payload's key** across its family's tables. If a vanilla effect already delivers
   exactly your payload to the units you want, reuse that effect at your scope. Never edit it. The
   verified frenzy route did this with the game's own effect and wrapper rows.
2. **Otherwise author** a mod effect and its consumer row. In a unit-set family, also author a
   mod-owned wrapper key that names the payload and the unit set. Classify the delivery edge by the
   table above:

   | Your family and scope | Match class for the delivery edge |
   |---|---|
   | mod rows proven in that family **at that scope** | the route is reused as proven; your payload, unit set and carrier are target parameters, and the target is runtime pending |
   | mod rows proven in that family at another scope, or only vanilla rows proven | **Related**: the scope or the mod authorship is the delta to investigate |
   | no runtime proof in that family | **No applicable path** for that edge: Discovery, starting from the family's vanilla rows of the same shape |

3. **Attach the effect to its carrier.** How the carrier itself is obtained is owned elsewhere:
   - a skill granted by script needs a node in the character's own tree
     ([replacing a released skill](../records/replacing-a-visible-skills-ability-save-safely.md) B,
     [skill-to-ancillary](../records/skill-to-ancillary-direct-equip.md) D);
   - a technology is proven only through a carrier skill or a trait that script grants to one
     character, so it reaches that character's army, not the whole faction. A technology's own effect
     rows reaching units have no owner ([gap H2](../GAPS.md));
   - an item, a building or a bundle has its own owner in the [index](../INDEX.md).

## What varies, and what does not

**Variable dimensions.** Inside a family proven with mod rows at the target scope, these are target
parameters, not material deltas:

- **the payload**: which ability, attribute or contact phase. Evidence: each family's vanilla rows
  name many different payloads in an identical row shape. The direct family has passed in game with
  several mod abilities, the unit-set phase family with one contact phase.
- **the unit set**, in the unit-set families. Vanilla unit sets select units by caste, category, class
  or unit, with exclusions. `all_units` covers all 18 unit classes, commanders included; `characters`
  covers lords and heroes. Proven so far: in the contact-phase family, the vanilla `characters` set (a
  mod unit set there is static only); in the ability family, a mod unit set (swap) and vanilla's own
  set in the frenzy route. A different set is part of the runtime-pending target.
- **the carrier**, but only among carriers proven at that scope: skills and traits at the character
  scopes, a script-granted carrier skill for a technology, bundles at the force and faction scopes, a
  building for a generic stat. Vanilla attaches the same effects through every carrier, but in this
  library a technology's own effect rows are unproven, and a direct building route for one campaign
  effect did not deliver in one context
  ([reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) negative 1). Any other
  carrier at a scope makes that edge Related.
- **the effect key** and its text.

**Fixed.** Changing any of these is a material delta:

- the consumer family;
- the bonus value;
- a scope outside the proven pairs;
- editing vanilla rows.

## Not generalizable — unknown or unproven

- **Two contact states on one unit**, or a new contact state on a unit that already has one: unknown.
  A WH2-era guide claims a unit holds one contact phase at a time; this was not checked.
- **Missile hits**: whether a contact phase delivered through the unit-set phase family applies to
  them is unknown. Vanilla ammunition carries its contact state on the projectile itself.
- **States on the unit itself through the phase families**: every phase vanilla delivers there affects
  enemies, so a self state goes through a passive ability (step 1).
- **What happens over time**: the character carrying the effect leaving, joining or being wounded;
  several carriers stacking; save and load — untested in every family.
- **Other contexts**: a lord's own army (`general_to_force_own`), AI use, autoresolve, multiplayer.
- **Families with no mod proof**: attributes (both families), the phase-record family and ammunition.

## Negative knowledge to respect

- A mod-authored unit-set ability pair from a hero's skill did not deliver once, and the cause is
  unknown ([agent-skill](../records/agent-skill-to-parent-army-ability-or-attribute.md) negative 1).
  Tooltip or row presence is not delivery (negative 2).
- A scripted skill grant on a carrier with no node row silently does nothing
  ([technology carrier](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1).
- Invisible character effect bundles carrying a stat were absent at runtime; the cause was not
  isolated ([count-driven trait](../records/count-driven-visible-trait-level.md) negative 1).
- An auto-deactivate flag suppresses a passive; it does not trigger it
  ([gating](../records/passive-ability-activation-gating.md) negative 1).

## Worked example: 渐亡毒 (Slow Death) for a hero's army through a hidden skill

| Choice | Answer |
|---|---|
| Payload | the vanilla contact phase `wh2_dlc17_unit_contact_slow_death`, unchanged ([donor](../donors/slow-death-contact-phase.md)) |
| Recipients | every unit in the hero's army → `agent_to_parent_army_own` |
| Filter | a unit set covering the intended units — vanilla `all_units` for everyone, or a narrower set. The owner proved `characters`; any other set is part of the new target |
| Family | unit-set contact phase: a mod effect, one `effect_bonus_value_unit_set_special_ability_phase_junctions` row (`active`), and a mod-owned key in `unit_set_special_ability_phase_junctions` naming Slow Death and the unit set |
| Carrier | a hidden skill acquired the same way as the hero's existing frenzy skill — automatically, or by script on a node in the hero's own tree. If that skill is not recorded, inspect it in the project first |
| Match | Exact: the family is proven with mod rows at this scope ([contact phase](../records/army-characters-contact-phase-via-unit-set-wrapper.md) A), and the payload and unit set are this pattern's declared parameters. Record them in the reuse decision record as pattern-declared. Slow Death with its unit set is a runtime-pending target |
| In-game acceptance | enemies hit by that army's units show the Slow Death state and lose health over time; other armies' units do not apply it; ranged units and units that already have a contact state are checked separately |

For frenzy, or any other ability, for the same army: use the direct ability family with a mod effect
(proven at this scope), or reuse a vanilla effect that already delivers that ability.

## Evidence this pattern was derived from

- **Mechanism owners**, linked above, with their own runtime evidence and boundaries.
- **Vanilla census**:
  - game Steam build 27229048, version label not established;
  - read 2026-12-15 with `rpfm_cli` (bundle 4.7.109, binary 4.7.4), schema `5d841c5`;
  - row counts of every family above;
  - the scopes and carriers at which vanilla effects in each family are used;
  - the `requires_effect_enabling` values of enabled abilities. Both values occur among
    effect-enabled abilities, so the flag is not what decides whether an `enable` row works.
- **Where the clone owner's rows sit**: its mod `enable` rows are in the direct ability family in its
  source data, checked in the originating project on 2026-12-15. The public record names the effect
  and scope, not the table.
- **Donors**: [slow-death-contact-phase](../donors/slow-death-contact-phase.md),
  [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) (built-in passives).

## Check against ARCHITECTURE_DIRECTION §10

| Condition | Met by |
|---|---|
| 1. Earned from evidence-supported instances, not inference | 10 delivery owners with runtime evidence, covering seven routes (six effect routes plus built-in abilities) and five scopes, plus the vanilla census |
| 2. Stated without project-specific keys or business logic | only vanilla keys and table names appear |
| 3. Variable dimensions known from evidence | each dimension names its vanilla and runtime support above |
| 4. Non-generalizable parts named | the "Not generalizable" section |
| 5. Boundary no wider than the narrowest source | a new payload is always a runtime-pending target; unproven families and scopes are marked unproven |
| 6. Contradicting instances and negative knowledge accounted for | the unexplained unit-set failure, the absent invisible bundles, and the flag semantics are listed |
