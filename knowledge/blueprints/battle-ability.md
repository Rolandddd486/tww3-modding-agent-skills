# Blueprint: Battle Ability (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad battle-ability goal.

## Goal

An ability that exactly the intended units or characters have in battle. It shows on the ability bar
or in the passive list, activates under the intended conditions and no others, does in battle what it
says, respects its uses, cooldown and cost, and has a correct name, icon and tooltip.

## Not this Blueprint

- Delivering an **existing** ability through one route — "give this hero's army frenzy through a
  skill" — goes straight to its owner through the [knowledge index](../INDEX.md).
- Campaign-side effects with no battle ability: the Effects owners in the index.

## Goal variants and dimensions

Kind: **independently applicable dimensions**, each written as the condition on the rows it changes.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Activation kind | player-cast, passive with a condition, a toggle, or fired by script | independently applicable | activation rows below |
| Delivery | who carries the ability and how it reaches them | independently applicable | the `delivery` relation |
| Replaces an ability | the new ability replaces one players already have | independently applicable | [replacing-a-visible-skills-ability…](../records/replacing-a-visible-skills-ability-save-safely.md) |
| AI use | AI armies cast it | independently applicable | none |

**Composition interpretation**: each condition is evaluated on its own and the rows it makes
required add up. How delivery routes combine is stated by `delivery` below.

## Composition relations

| Group | Relation | Members | When it applies | Basis | Completion meaning |
|---|---|---|---|---|---|
| `delivery` | `AT_LEAST_ONE_OF` | intrinsic on a unit · from a character's skill · to an army from a character · from a technology · from an item | always | the goal's own definition (an ability no one carries is not in the game); several owners deliver abilities to the same battle at once | each chosen member puts the ability on exactly the intended carriers |

No combination of members is claimed to have been tested together.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| **Definition** | | | | | | | |
| Ability definition | the ability exists with its timings and targeting | `REQUIRED` | [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md) A, B — a clone of a vanilla ability | — | — | `PARTIAL` — clones of a vanilla explosion and a summon | an ability kind with no cloned vanilla precedent |
| Payload | what the ability does to its targets | `REQUIRED` | [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md) A (vortex damage); [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md) (an attribute phase); [toggle-ability…](../records/toggle-ability-with-scripted-winds-upkeep.md) B (a map-wide phase); [scripted-battle-milestone…](../records/scripted-battle-milestone-friendly-buff.md) (a map-wide friendly buff) | [toggle owner](../records/toggle-ability-with-scripted-winds-upkeep.md) negative 1 | — | `PARTIAL` — the payload shapes in these owners | projectiles, bombardments, other phase effects |
| **Activation** | | | | | | | |
| Passive gated by a battle condition | the passive switches with the condition | `CONDITIONAL — if a passive switches with a condition` | [passive-ability-activation-gating](../records/passive-ability-activation-gating.md) A, B (static only); [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md) A (one health flag, in game) | [gating owner](../records/passive-ability-activation-gating.md) negatives 1, 2 | — | `PARTIAL` — semantics read from shipped data; one health-flag passive observed | other flags observed in game |
| Strength that grows with kills | the passive scales with the carrier's kills | `CONDITIONAL — if the ability scales with kills` | [kill-charged-passive-winds-reserve](../records/kill-charged-passive-winds-reserve.md) A | [same record](../records/kill-charged-passive-winds-reserve.md) negative 1 | — | `COVERED` — one unit | stacking on several carriers |
| Uses, cooldown and starting cooldown | the ability is limited as designed | `CONDITIONAL — if uses or cooldowns are limited` | [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md) B | — | — | `COVERED` | — |
| Winds cost or upkeep | the ability costs Winds of Magic | `CONDITIONAL — if the ability costs Winds` | [toggle-ability-with-scripted-winds-upkeep](../records/toggle-ability-with-scripted-winds-upkeep.md) A | [same record](../records/toggle-ability-with-scripted-winds-upkeep.md) negatives 1–4 | — | `COVERED` — the player's own army | allied armies, AI use |
| Fired or tracked by script | script decides when the ability fires, or what follows it | `CONDITIONAL — if script drives the ability` | [scripted-battle-milestone…](../records/scripted-battle-milestone-friendly-buff.md) A; [battle-designated-unit-trial](../records/battle-designated-unit-trial.md) A–C; [lua-plain-string-find…](../records/lua-plain-string-find-engine-corruption.md) (avoidance rule) | [milestone owner](../records/scripted-battle-milestone-friendly-buff.md) negatives 1–3; [trial owner](../records/battle-designated-unit-trial.md) negatives 1–3 | — | `COVERED` — single-player, the player's own army | allied or AI casters, reinforcements, multiplayer |
| **Delivery** | | | | | | | |
| Intrinsic on a unit | the unit always has it | `IN GROUP delivery` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) (abilities on the land unit, not effect-enabled); [kill-charged-passive…](../records/kill-charged-passive-winds-reserve.md) A (limited to one culture) | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `COVERED` | — |
| From a character's skill | the character gains it with a skill | `IN GROUP delivery` | [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md) A (an enable effect at the character's own scope); [replacing-a-visible-skills-ability…](../records/replacing-a-visible-skills-ability-save-safely.md) B | [replacing owner](../records/replacing-a-visible-skills-ability-save-safely.md) negative 1 | — | `COVERED` — a character whose abilities come only from skill effects | a character whose base ability sits on its land unit |
| To an army from a character | units in a character's army gain it | `IN GROUP delivery` | [agent-skill-to-parent-army…](../records/agent-skill-to-parent-army-ability-or-attribute.md) A, B; [army-characters-contact-phase…](../records/army-characters-contact-phase-via-unit-set-wrapper.md) A | [agent-skill owner](../records/agent-skill-to-parent-army-ability-or-attribute.md) negative 1 | — | `PARTIAL` — a hero's parent army, two branches; one army's lords and heroes, one contact phase | other unit sets, scopes or consumers |
| From a technology | research gives it to an army | `IN GROUP delivery` | [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md) A | [same record](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1 | — | `PARTIAL` — one army, one attribute | other payloads; persistence when the character leaves |
| From an item | equipping an item gives it | `IN GROUP delivery` | [item-skill-display-grant…](../records/item-skill-display-grant-and-tooltip-layers.md) D — the item's ability line comes from the real enable effect | [same record](../records/item-skill-display-grant-and-tooltip-layers.md) negative 5 | — | `PARTIAL` — the equipped item's tooltip; the ability in battle is not separately observed | the ability cast in battle from an item |
| **Presentation** | | | | | | | |
| Tooltip lines | the tooltip says what the ability does | `REQUIRED` | [ability-tooltip-additional-effect-lines](../records/ability-tooltip-additional-effect-lines.md) A, C; [passive-ability-activation-gating](../records/passive-ability-activation-gating.md) (generated activation line); [scripted-battle-milestone…](../records/scripted-battle-milestone-friendly-buff.md) B (an effect-free shell) | [tooltip owner](../records/ability-tooltip-additional-effect-lines.md) negative 1 | — | `COVERED` — within the owners' boundaries | — |
| Icon | the ability is recognisable on the bar | `REQUIRED` | [skill-and-technology-presentation-candidate](../records/skill-and-technology-presentation-candidate.md) B (icon sizes, static only) | — | — | `PARTIAL` — static findings | how the icon actually renders |
| Name and description | the player reads what the ability is | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | — | — | `PARTIAL` — text resolution only | which text keys an ability needs |
| **Context** | | | | | | | |
| Removing the ability it replaces | the old ability is gone | `CONDITIONAL — if the ability replaces one` | [replacing-a-visible-skills-ability…](../records/replacing-a-visible-skills-ability-save-safely.md) B — a disable effect; [unit-set-ability-swap-by-effect](../records/unit-set-ability-swap-by-effect.md) A — a unit's built-in passive, from a bundle on an army | — | — | `COVERED` — abilities delivered through an effect, and a built-in passive replaced for a set-piece army | a built-in ability replaced in another context, such as a campaign army or a skill |
| AI use and autoresolve | AI armies use it, and autoresolve counts it | `CONDITIONAL — if AI should use it` | none | — | — | `UNKNOWN` | this condition holds |
| Visual effect scale | what the player sees matches the area | `OPTIONAL` | none — [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md) excludes visual scaling | — | — | `UNKNOWN` | this capability is chosen |

**Other payloads.** The rows above are proven for particular abilities, attributes and states. To
give units a different one through the same routes, follow the
[unit payload delivery pattern](../patterns/unit-payload-delivery.md). It says which route is
proven with mod-authored rows at which scope, and which parts are parameters.

**Community guidance, for composition only.** A WH2-era abilities guide (G5 in Sources) says the
following:

- a special ability's unique id must have nine digits or fewer, and a duplicate id stops **both**
  abilities working;
- a phase needs an icon at a fixed path, or a white square shows;
- a projectile spell on a unit with no casting animation casts nothing;
- army abilities are a separate table family.

These are guide claims, not mechanism authority.

## Cross-capability dependencies

- A delivery route needs its own consumer chain, branch by branch; one branch's chain does not carry
  another's ([agent-skill-to-parent-army…](../records/agent-skill-to-parent-army-ability-or-attribute.md)).
- An effect-enabled ability needs its enable effect and the ability to agree on effect enabling
  ([custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md),
  [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md)).
- A script-driven ability binds its carrier in the deployed phase and never uses plain-mode
  `string.find` ([lua-plain-string-find…](../records/lua-plain-string-find-engine-corruption.md)).

## Feature completeness criteria

A tester observes, in a running battle:

1. The ability is on exactly the intended carriers, and on no others.
2. It activates under its conditions and not otherwise; uses, cooldown and cost behave.
3. Its effect happens in battle — damage, buff, summon or revival — observed separately from the
   tooltip.
4. Its name, icon and tooltip are right.
5. If it replaces an ability, saves that had the old one still load and show the new one.

Not completion on its own: an ability row, a tooltip line, or a visible button.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| A tooltip line taken as the mechanic | [ability-tooltip-additional-effect-lines](../records/ability-tooltip-additional-effect-lines.md) negative 1, component B |
| An auto-deactivate flag treated as a trigger | [passive-ability-activation-gating](../records/passive-ability-activation-gating.md) negative 1 |
| "Once per N kills" built from a one-way kill gate | [same record](../records/passive-ability-activation-gating.md) negative 2; [scripted-battle-milestone…](../records/scripted-battle-milestone-friendly-buff.md) negative 3 |
| Current Winds spent from a phase field | [toggle-ability…](../records/toggle-ability-with-scripted-winds-upkeep.md) negative 1 |
| A toggle left on at zero Winds runs for free | [same record](../records/toggle-ability-with-scripted-winds-upkeep.md) negative 4 |
| An army ability fired from script without a position | [scripted-battle-milestone…](../records/scripted-battle-milestone-friendly-buff.md) negative 1 |
| Plain-mode `string.find` silently breaks the battle script | [lua-plain-string-find…](../records/lua-plain-string-find-engine-corruption.md) |
| A status shown from a passive never reaches the unit card | [battle-designated-unit-trial](../records/battle-designated-unit-trial.md) negative 1 |
| A duplicate special-ability unique id | guide G5 |

## Important UNKNOWNs

- Coverage `UNKNOWN`: AI use and autoresolve; visual effect scale.
- Central `PARTIAL` gaps: ability kinds beyond a cloned explosion and summon (projectiles,
  bombardments, lore spells); delivery from an item in battle; icon and text rendering.
- Requirement unknown: none found.
- Open relations and dimensions: combinations of delivery members are not claimed as tested.

## What this Blueprint does not claim

- Not an ability-table recipe.
- Not proof that an ability works because its tooltip or row is present.
- Not a current-version guarantee for any owner.

## Sources

Mechanism records linked above; donor entry
[daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md), inspected on game 9.0.4.0
(Steam build 25961564), 2026-10-31.

Community guide, read 2026-10-31 (guide claims, not mechanism authority):

- G5 — Cryswar, *Abilities* modding guide, Steam guide 1698960734 (WH2-era, updated 2021-08-06).
