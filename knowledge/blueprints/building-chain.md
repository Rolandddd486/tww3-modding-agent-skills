# Blueprint: Building Chain (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad building or building-chain goal.

## Goal

A new building the player constructs in the intended settlements: it appears in the right place of
the construction browser, its lowest tier builds and each tier upgrades to the next, every level
shows its own name, icon and description, and it does what it is for — effects, recruitment or
garrison — without disturbing vanilla buildings or other factions.

## Not this Blueprint

- One building's single effect or one recruitment row on an existing building: a narrow goal goes to
  its owner through the [knowledge index](../INDEX.md). Recruitment from a building has no owner
  yet ([gap H1](../GAPS.md)), so that goal starts at Discovery.
- The units it recruits: [Custom Unit](custom-unit.md). A pooled resource it costs or produces:
  [Pooled Resource](pooled-resource.md).

## Goal variants and dimensions

Kind: **mutually exclusive variants** for the chain's role, plus **independently applicable
dimensions** written as conditions on rows.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Secondary | an ordinary building in a secondary slot | mutually exclusive | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md), [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) |
| Primary | a settlement's own primary chain | mutually exclusive | [custom-primary-settlement-upgrade-tree](../records/custom-primary-settlement-upgrade-tree.md) |
| Effects, recruitment, garrison, AI construction, pooled-resource cost | what the building does | independently applicable | rows below |

**Composition interpretation**: a concrete goal is one chain role; read that column. The other
dimensions are conditions inside it and add up row by row. A goal that adds both a secondary and a
primary chain is two features.

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement: Secondary | Requirement: Primary | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|---|
| **Chain shape** | | | | | | | | |
| Chain and level definitions | the chain exists with a buildable lowest tier | `REQUIRED` | `REQUIRED` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) A; [custom-primary-settlement…](../records/custom-primary-settlement-upgrade-tree.md) A (hidden level-0 roots) | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 1; [custom-primary…](../records/custom-primary-settlement-upgrade-tree.md) negative 1 | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `COVERED` | branching chains, landmarks or ports |
| Upgrade edges | each tier upgrades to the next | `REQUIRED` | `REQUIRED` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) B; [custom-primary-settlement…](../records/custom-primary-settlement-upgrade-tree.md) A | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 2 | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `COVERED` | downgrade or branching edges |
| Construction candidate in the browser | the chain is offered in its category | `REQUIRED` | — | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) A | [same record](../records/custom-secondary-building-in-browser.md) negatives 1–3 | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `COVERED` — an ordinary secondary slot, one faction | special, resource or port slots; other cultures |
| Settlement tree and primary permission | the settlement panel shows the whole tree and upgrades | — | `REQUIRED` | [custom-primary-settlement…](../records/custom-primary-settlement-upgrade-tree.md) A | [same record](../records/custom-primary-settlement-upgrade-tree.md) negatives 2–5 | — | `COVERED` — one faction's settlements | other cultures; native start-position assignment |
| Secondary slots per primary tier | the settlement shows the intended slots | — | `REQUIRED` | [settlement-secondary-slot-count-layers](../records/settlement-secondary-slot-count-layers.md) A | [same record](../records/settlement-secondary-slot-count-layers.md) negative 1 | — | `COVERED` | — |
| Faction and culture availability | the intended factions may build it | `REQUIRED` | `REQUIRED` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) C; [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) (faction availability rows) | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 3 | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `PARTIAL` — one faction | other factions or cultures |
| Slot and location context | the chain is offered in the intended kind of slot | `REQUIRED` | `REQUIRED` | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md); [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) — location routing is presence only | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 3 | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `PARTIAL` — ordinary secondary slots | landmark, port or resource slots (one landmark sentinel only) |
| **Presentation** | | | | | | | | |
| Name, icon and description per level | the player can tell what each level is | `REQUIRED` | `REQUIRED` | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) — a culture-keyed variant with full UI fields; [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | — | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `PARTIAL` — the browser's variant row; the level's text keys are donor- and guide-only | which text keys each level needs |
| Campaign-map appearance | the settlement or building looks right on the map | `OPTIONAL` | `OPTIONAL` | none | [custom-primary-settlement…](../records/custom-primary-settlement-upgrade-tree.md) negative 2 (presentation variants are appearance only) | — | `UNKNOWN` | this capability is chosen |
| **Economy** | | | | | | | | |
| Construction cost, time and upkeep | what building and keeping it costs | `REQUIRED` | `REQUIRED` | [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) — cost and build time are parameters of the verified chains | — | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `PARTIAL` — as parameters of the verified chains | a pooled-resource cost (row below) |
| Settlement tier required by a level | a level waits for a settlement tier | `CONDITIONAL — if a level needs a settlement tier` | — | none | — | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this condition holds |
| Pooled-resource cost or effect | the building costs or produces a pooled resource | `CONDITIONAL — if the building costs or produces a pooled resource` | `CONDITIONAL — same` | none | — | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `CANDIDATE_REFERENCE` | `UNKNOWN` | this condition holds; see [Pooled Resource](pooled-resource.md) |
| **What it does** | | | | | | | | |
| Effects | the building's bonuses apply | `CONDITIONAL — if the building gives effects` | `CONDITIONAL — same` | [building-level-factionwide-force-stat](../records/building-level-factionwide-force-stat.md) A; [scripted-factionwide-effect-bundle-reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) A | [reconcile owner](../records/scripted-factionwide-effect-bundle-reconcile.md) negatives 1, 3; [force-stat owner](../records/building-level-factionwide-force-stat.md) negative 2 | — | `PARTIAL` — one generic stat at the faction-wide scope; one count-derived scripted bundle | any other effect or scope |
| Unit recruitment | the building makes units recruitable | `CONDITIONAL — if the building recruits units` | `CONDITIONAL — same` | none | [hidden-inherited-buildings-still-recruit](../records/hidden-inherited-buildings-still-recruit.md) negative 1 | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE`; [daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | no owner covers recruitment granted by a mod building |
| Garrison contribution | the building adds garrison units | `CONDITIONAL — if the building adds garrison units` | `CONDITIONAL — same` | [custom-unit-to-settlement-garrison…](../records/custom-unit-to-settlement-garrison-delivery.md) A | [shared-special-primary-permission-leak](../records/shared-special-primary-permission-leak.md) negative 1 | — | `COVERED` | — |
| Effect that scales with how many are owned | the bonus grows with the number of buildings | `OPTIONAL` | `OPTIONAL` | [scripted-factionwide-effect-bundle-reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) A | [same record](../records/scripted-factionwide-effect-bundle-reconcile.md) negatives 1–4 | — | `PARTIAL` — increasing counts only | demolition, region loss, save and load |
| **Campaign context** | | | | | | | | |
| AI construction | AI factions build it | `CONDITIONAL — if AI factions should build it` | `CONDITIONAL — same` | none | — | [slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this condition holds |
| Buildings the start position already installed | old buildings in existing settlements do not undercut the new chain | `CONDITIONAL — if the start position installs buildings the chain replaces` | `CONDITIONAL — same` | [hidden-inherited-buildings-still-recruit](../records/hidden-inherited-buildings-still-recruit.md) A | [same record](../records/hidden-inherited-buildings-still-recruit.md) negative 1 | — | `COVERED` — two regions | other start positions |

**Community guidance, for composition only.** A WH2-era buildings guide with one WH3 note (G3 in
Sources) says the following:

- levels are numbered from 0, and a chain numbered from 1 crashed when the building was selected;
- effects and recruitment need a row for every level;
- the AI never builds a custom building without the AI construction tables;
- WH3 moved slot permission to a different table.

These are guide claims, not mechanism authority, and coverage above does not rely on them.

## Cross-capability dependencies

- The browser candidate needs the whole chain closure first, and its tiers need their edges
  ([custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md),
  [multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md)).
- For a primary chain, the slot count follows the primary tiers and their unlock rows
  ([settlement-secondary-slot-count-layers](../records/settlement-secondary-slot-count-layers.md)).
- Unit recruitment needs the unit to be valid in campaign: [Custom Unit](custom-unit.md).
- A reused vanilla chain needs the faction's availability set, not a clone
  ([multi-level-building-chain…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) C).

## Feature completeness criteria

A tester observes, in the running game:

1. The chain is a construction candidate in the intended category and settlements, and nowhere
   else; vanilla candidates are unchanged.
2. The lowest tier builds, each tier upgrades to the next, and the campaign opens without a crash.
3. Every level shows its name, icon and description.
4. Its effects, recruitment and garrison are observed where they apply — effects on the stats they
   change, not on a tooltip.
5. For a primary chain: the full tree with its requirement, the intended slot counts per tier, and
   ordinary buildings still upgrading.
6. Other factions are unaffected, and AI factions build it when that was asked.

Not completion on its own: rows that load, an effect line in a tooltip, or a chain routed into a slot
template.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| A chain whose lowest exposed tier is not buildable | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 1 — native crash on campaign open |
| Tiers taken to upgrade because their levels are numbered | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 2 |
| A chain routed into a slot template taken as buildable | [multi-level…](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 3 |
| A custom chain set with a slot-template permit | [custom-secondary-building-in-browser](../records/custom-secondary-building-in-browser.md) negative 1 — vanilla candidates lost |
| An effect accepted from its tooltip | [scripted-factionwide-effect-bundle-reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) negative 3 |
| A presentation variant used to fix a settlement tree | [custom-primary-settlement…](../records/custom-primary-settlement-upgrade-tree.md) negative 2 |
| Restricting construction taken to remove an installed building | [hidden-inherited-buildings-still-recruit](../records/hidden-inherited-buildings-still-recruit.md) negative 1 |

## Important UNKNOWNs

- Coverage `UNKNOWN`: campaign-map appearance; pooled-resource cost or effect.
- Central `PARTIAL` gaps: recruitment from a mod building has no owner (donor-only); effects are
  covered for one stat at one scope and one scripted bundle; special, port, resource and landmark
  slots are not covered.
- Requirement unknown: whether AI construction values are needed for the AI to build the chain at all
  (guide G3 says so; not tested).
- Open relations and dimensions: other cultures and other start positions for every row.

## What this Blueprint does not claim

- Not a table list for a building: the donor's layers are not a recipe.
- Not proof that any owner applies outside its own faction, culture and start-position context.
- Not permission to clone vanilla chains where an owner says to add membership instead.

## Sources

Mechanism records linked above; donor entries
[slaanesh-barracks-chain](../donors/slaanesh-barracks-chain.md) and
[daemonettes-unit-footprint](../donors/daemonettes-unit-footprint.md), inspected on game 9.0.4.0 (Steam
build 25961564), 2026-10-31.

Community guide, read 2026-10-31 (guide claims, not mechanism authority):

- G3 — Cryswar, *Buildings* modding guide, Steam guide 1713877471 (WH2-era, updated 2022-09-11, one
  WH3 note).
