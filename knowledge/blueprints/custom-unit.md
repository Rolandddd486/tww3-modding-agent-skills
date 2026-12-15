# Blueprint: Custom Unit (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad custom-unit goal.

## Goal

A new land unit the player actually fields: it fights in battle with its own identity, look and
abilities, shows its own card, name and description, and — when the goal includes the campaign —
reaches the intended faction through the intended route, and no one else. When asked, it also
appears in Custom Battle.

## Not this Blueprint

- A lord or hero: [Unique Lord](unique-lord.md), [Unique Hero](unique-hero.md).
- A special recruitment button and pool as a system: [Special Recruitment Pool](special-recruitment-pool.md).
- A battle ability as such: [Battle Ability](battle-ability.md).
- A narrow change to one existing unit — "add this unit to a garrison", "give this unit a passive" —
  goes straight to its owner through the [knowledge index](../INDEX.md).

## Goal variants and dimensions

Kind: **independently applicable dimensions**, each written as the condition on the rows it changes.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Used in campaign | the player obtains the unit in a campaign | independently applicable | [garrison owner](../records/custom-unit-to-settlement-garrison-delivery.md): Custom Battle and campaign access are separate layers |
| In Custom Battle | the unit is listed in Custom Battle | independently applicable | same owner |
| Own abilities | the unit carries abilities of its own | independently applicable | [daemonettes donor](../donors/daemonettes-unit-footprint.md) |
| Builds on paid content | the unit reuses a paid land unit or visuals | independently applicable | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) |

**Composition interpretation**: each condition is evaluated on its own and the rows it makes
required add up. How the campaign routes combine is stated by `campaign_entry` below.

## Composition relations

| Group | Relation | Members | When it applies | Basis | Completion meaning |
|---|---|---|---|---|---|
| `campaign_entry` | `AT_LEAST_ONE_OF` | recruitment from a building · settlement garrison · special recruitment pool · scripted grant to an army · starting army | the unit is used in campaign | the goal's own definition (the player obtains the unit), and the donor unit, which is reachable through building, allied, mercenary, garrison and rebellion rows at once | each chosen member delivers the unit to the intended faction, and to no other |

The member list is what the knowledge covers today; it is not shown to be complete.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| **Battle identity** | | | | | | | |
| Unit identity closure | the unit exists as one main unit, land unit and variant | `REQUIRED` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) — mandatory companion | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — three garrison units that reuse vanilla visuals; the owner's route excludes recruitment buildings, so for any other route the identity is Related, not Exact | an identity built on new battle entities or new art |
| Battle entity, weapons and stats | how the unit fights | `REQUIRED` | [new-object-from-vanilla](../patterns/new-object-from-vanilla.md) — copy the twin's land-unit, entity and weapon rows | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `COVERED` — the released mod ships it for its own units | — |
| Appearance | what the unit looks like in battle | `REQUIRED` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) A — reused vanilla visuals | — | — | `PARTIAL` — reuse of vanilla visuals only | new or edited models, variants or textures |
| Intrinsic abilities | abilities the unit always has | `CONDITIONAL — if the unit has abilities of its own` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) (abilities on the land unit); [kill-charged-passive…](../records/kill-charged-passive-winds-reserve.md) A (limited to one culture's armies) | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `COVERED` | the ability itself: [Battle Ability](battle-ability.md) |
| **Presentation** | | | | | | | |
| Unit card and UI images | the card in recruitment, army and battle UI | `REQUIRED` | none | for a character's card: [character-card-portrait…](../records/character-card-portrait-by-art-set.md) negatives 1–2 | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | no owner covers a mod unit's card |
| Name and descriptions | what the player reads about the unit | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) A, D. Rows: `unit_description_short_texts` and `unit_description_historical_texts`, named by the land unit's description columns. Loc keys: `land_units_onscreen_name_<unit>`, `unit_description_short_texts_text_<x>`, `unit_description_historical_texts_text_<x>` | [same record](../records/mod-loc-precedence-and-language-neutral-text.md) negative 4 | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — text resolution; the unit's own key set is donor-only | which text keys a new unit needs and where each one shows |
| **Campaign entry** | | | | | | | |
| Campaign military eligibility | the faction's military groups may field the unit | `CONDITIONAL — if the unit is used in campaign` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) A; [shared-special-primary-permission-leak](../records/shared-special-primary-permission-leak.md) A | [garrison owner](../records/custom-unit-to-settlement-garrison-delivery.md) negative 1; [leak owner](../records/shared-special-primary-permission-leak.md) negative 1 | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — proven for garrison delivery | its role for any route other than the garrison |
| Recruitment from a building | the unit appears in the recruitment panel where a building allows it | `IN GROUP campaign_entry` | [new-object-from-vanilla](../patterns/new-object-from-vanilla.md): one `building_units_allowed` row per building level that recruits it, plus a `units_to_groupings_military_permissions` row for the faction's military group (`factions.military_group`; one group is often shared — 17 factions share `wh3_main_sla`). For one faction only, set the recruitment row's `faction` and `enabled = true`, as vanilla's 34 faction-only rows do | [hidden-inherited-buildings-still-recruit](../records/hidden-inherited-buildings-still-recruit.md) negative 1 (for removing recruitment) | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE`; [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `COVERED` — the released mod ships it (68 recruitment rows, 28 permission rows) | — |
| Settlement garrison | the unit defends a settlement | `IN GROUP campaign_entry` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) A, B | [shared-special-primary-permission-leak](../records/shared-special-primary-permission-leak.md) negative 1 | — | `COVERED` | a garrison of another faction or culture |
| Special recruitment pool | the unit is bought from a special pool | `IN GROUP campaign_entry` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A, B | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negatives 1, 4, 5 | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `VERIFIED_REFERENCE` | `PARTIAL` — one faction's own pool, positive stock | the pool as a whole: [Special Recruitment Pool](special-recruitment-pool.md) |
| Scripted grant to an army | the unit is added to an army by script | `IN GROUP campaign_entry` | [first-tick-one-shot-unit-grant](../records/first-tick-one-shot-unit-grant.md) A | [same record](../records/first-tick-one-shot-unit-grant.md) negatives 1, 2 | — | `PARTIAL` — a first-tick grant to an existing army | a grant at another time, or of cross-culture units |
| Starting army | the unit is in an army on turn one | `IN GROUP campaign_entry` | none | [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) B (a re-encoded start position) | — | `UNKNOWN` | this member is chosen |
| **Campaign properties** | | | | | | | |
| Cost, upkeep, recruitment time and cap | what the unit costs and how many may exist | `CONDITIONAL — if the unit is used in campaign` | none | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | a pooled-resource cost: [Pooled Resource](pooled-resource.md) |
| Recruitment locked or unlocked by an effect | recruitment opens only when a condition is met | `OPTIONAL` | none | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this capability is chosen |
| Recruitment counted by a mission | a mission advances only on new recruitment of the unit | `OPTIONAL` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) A | [same record](../records/true-recruitment-mission-objective.md) negative 1 | — | `COVERED` | — |
| Paid-content dependency | only owners of the content receive it | `CONDITIONAL — if the unit builds on paid content` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) A | [same record](../records/paid-content-entitlement-gate.md) negatives 1, 2 | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — direct script grants, entitled path only | the refusal path; recruitment from buildings and other indirect access, which the owner excludes |
| **Custom Battle** | | | | | | | |
| Custom Battle availability | the unit is listed for the intended factions | `CONDITIONAL — if the unit is in Custom Battle` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) A — a parallel access layer | — | [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `COVERED` | — |

**Community guidance, for composition only.** Two WH3 guides (G1, G2 in Sources) name the same
layers the donor search shows. They say a military-group permission enables the unit in campaign,
and that each building level that should recruit the unit needs its own recruitment row. They also
say a military-generator quality row gives the AI role. These are guide claims: they are not
mechanism authority, and coverage above does not rely on them. G1 recommends starting from a vanilla
unit's key, searched across tables, as the donor entry does.

## Cross-capability dependencies

- The identity closure comes before every campaign route and Custom Battle access.
- The garrison route needs the exact military-group permission first, and a reachable building level
  that owns the armed-citizenry binding
  ([garrison owner](../records/custom-unit-to-settlement-garrison-delivery.md) dependencies).
- Recruitment from a building needs that building to be constructible:
  [Building Chain](building-chain.md).
- A paid-content check sits in front of every direct grant of paid content
  ([paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md)).

## Feature completeness criteria

A tester observes, in the running game:

1. In battle, the unit fights with its intended entity, look and abilities.
2. Its card, name and descriptions show wherever the unit appears.
3. In campaign, the intended faction obtains it through each chosen route — and other factions,
   cultures and settlements do not.
4. When asked, Custom Battle lists it for the intended factions.
5. Any acquisition state survives a save and reload.

Not completion on its own: the unit in Custom Battle, rows that load, a clean diagnostics report, or
no crash.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| The unit works in Custom Battle, so it is taken to work in campaign | [garrison owner](../records/custom-unit-to-settlement-garrison-delivery.md) negative 1 |
| A permission added for one garrison also reaches other cultures' settlements | [shared-special-primary-permission-leak](../records/shared-special-primary-permission-leak.md) |
| A building hidden from construction is taken to stop recruiting | [hidden-inherited-buildings-still-recruit](../records/hidden-inherited-buildings-still-recruit.md) negative 1 |
| Pool rows alone are taken to create a pool | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 1 |
| A grant is accepted with test units that cannot be told apart on screen | [first-tick-one-shot-unit-grant](../records/first-tick-one-shot-unit-grant.md) negative 1 |
| An invalid-reference finding on the historical description is treated as real, or any other finding as this false positive | [rpfm-historical-description-false-positive](../records/rpfm-historical-description-false-positive.md) |
| Rewritten unit text does not show because an older copy sorts first | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) D |
| Buffs aimed at the twin's kind — a lord's skill, a technology — miss the new unit, because unit sets name units by key. Add the new key to the twin's unit sets (`unit_set_to_unit_junctions`) that should include it | [daemonettes donor](../donors/daemonettes-unit-footprint.md): 22 unit-set memberships |
| A table left with the default `data__` name replaces the vanilla table instead of adding to it | guides G1, G2 |
| A crash at launch or at campaign start without an error is read as a logic fault; G1 reports both from an empty field or a missing referenced row | guide G1 |

## Important UNKNOWNs

Only what could stop the feature working is listed.

- The starting army: it is part of the start position, which this kit can only reuse unchanged
  ([playable-faction-start](playable-faction-start.md)).
- A unit card for a new unit has no record. Copy the twin's card setup ([daemonettes donor](../donors/daemonettes-unit-footprint.md)).

## What this Blueprint does not claim

- Not a list of tables a unit needs: the donor's 41 surfaces are not a recipe.
- Not a current-version guarantee for any owner; each new unit has its own acceptance test.
- Not permission to copy vanilla unit records beyond what an owner allows.

## Sources

Mechanism records linked above; donor entries
[daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md),
[slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) and
[mercenary-pool-structure](../donors/mercenary-pool-structure.md), inspected on game 9.0.4.0 (Steam
build 25961564), 2026-10-31.

Community guides, read 2026-10-31 (guide claims, not mechanism authority):

- G1 — Casualfield, *Creating Custom Units for WH3*, Steam guide 3335345328 (WH3; posted 2024-09-21).
- G2 — Atlas of Bretonnia, *RPFM guide*, bretonia.dev/atelier/en/rpfm/ (WH3, revised for 9.0 and
  9.0.2; the site says much of it was not observed in game).

The Total War Modding wiki (tw-modding.com) refused every connection on 2026-10-31 and was not read.
