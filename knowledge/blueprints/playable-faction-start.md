# Blueprint: Playable Faction Start (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad "make this faction playable" or "add a playable faction" goal.

## Goal

The player can choose the faction on the campaign-select screen and sees its own presentation —
leader card, description, effects and starting units. The campaign then opens properly:
territory, leader and army as designed, an intro that completes and returns control, and opening
events. No leftovers from the start data that the design did not want, in every client language the
mod supports.

## Not this Blueprint

- Its legendary lord or heroes: [Unique Lord](unique-lord.md), [Unique Hero](unique-hero.md).
- Its opening missions as such: [Mission](mission.md).
- A faction-wide mechanic or resource: [Pooled Resource](pooled-resource.md),
  [Campaign UI Panel](campaign-ui-panel.md).
- One narrow change — "show this faction's starting units on campaign select" — goes straight to its
  owner through the [knowledge index](../INDEX.md).

## Goal variants and dimensions

Kind: **mutually exclusive variants**, plus **independently applicable dimensions** written as
conditions on rows.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Unlock | an existing faction that is not playable becomes playable | mutually exclusive | the front-end and intro owners: one faction, observed with a third-party unlocker and front end installed |
| New key | a faction key that does not exist in the game | mutually exclusive | none in the library; guides G2, G7 |
| Paid content, other campaigns, starting extras | conditions on rows | independently applicable | rows below |

**Composition interpretation**: a concrete goal is Unlock or New key; read that column. The
conditions add up row by row inside it.

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement: Unlock | Requirement: New key | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|---|
| **Faction and start** | | | | | | | | |
| Faction identity | the faction exists with its name, culture and flags | — | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) A — a faction display name override | — | [playable-faction-footprint](../donors/playable-faction-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — the display name's text only | a new faction key's records |
| Selectable on campaign select | the player can choose the faction | `REQUIRED` | `REQUIRED` | none — the owners' evidence ran with a third-party unlocker installed | [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) negative 1 | [playable-faction-footprint](../donors/playable-faction-footprint.md) — `CANDIDATE_REFERENCE` | `UNKNOWN` | no owner covers making a faction selectable without a third-party unlocker |
| Start-position content | territory, leader, starting army and buildings on turn one | `REQUIRED` | `REQUIRED` | [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) A — another provider's start position, unchanged | [same record](../records/raw-startpos-byte-override.md) negatives 1, 2 | — | `PARTIAL` — only an unchanged third-party start position | any edited or new start position |
| Unwanted inherited start content | inherited buildings, pool cards or trees do not undercut the design | `CONDITIONAL — if the start data installs content the design does not want` | `CONDITIONAL — same` | [hidden-inherited-buildings-still-recruit](../records/hidden-inherited-buildings-still-recruit.md) A; [native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md) A; [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) B | [hidden-inherited owner](../records/hidden-inherited-buildings-still-recruit.md) negative 1; [card-hiding owner](../records/native-panel-card-hiding-by-exact-component-id.md) negative 3 | — | `PARTIAL` — two regions; one panel's cards; one character's tree | other inherited content |
| Extra starting units by script | the starting army includes units the start data lacks | `OPTIONAL` | `OPTIONAL` | [first-tick-one-shot-unit-grant](../records/first-tick-one-shot-unit-grant.md) A | [same record](../records/first-tick-one-shot-unit-grant.md) negatives 1, 2 | — | `COVERED` | — |
| The starting leader's own features | a native trait, immortality or a changed tree | `OPTIONAL` | `OPTIONAL` | [character-native-trait-grant](../records/character-native-trait-grant.md) A; [character-immortality-ui…](../records/character-immortality-ui-and-authority-layers.md) A; [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) B | [trait owner](../records/character-native-trait-grant.md) negative 1 | — | `COVERED` — one start-position character | — |
| A faction-wide starting bonus | a permanent bundle from the first turn | `OPTIONAL` | `OPTIONAL` | [faction-scoped-autoresolve-strength](../records/faction-scoped-autoresolve-strength.md) A — one bundle applied once, only if absent | — | — | `PARTIAL` — one bundle on a new campaign; old saves static only | other bonuses; old saves |
| **Campaign select** | | | | | | | | |
| Leader card image | the card shows the faction's own image | `REQUIRED` | `REQUIRED` | [campaign-select-card-images](../records/campaign-select-card-images.md) A | [same record](../records/campaign-select-card-images.md) negative 1 | [playable-faction-footprint](../donors/playable-faction-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — inside a third-party front end | an unmodified front end |
| Description and faction effects | the screen says what the faction is and does | `REQUIRED` | `REQUIRED` | [frontend-campaign-select-faction-effects](../records/frontend-campaign-select-faction-effects.md) A, B | [same record](../records/frontend-campaign-select-faction-effects.md) negatives 1, 2 | [playable-faction-footprint](../donors/playable-faction-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — inside a third-party front end | an unmodified front end |
| Lord Effect line | one custom line for the leader | `OPTIONAL` | `OPTIONAL` | [campaign-select-isolated-lord-effect](../records/campaign-select-isolated-lord-effect.md) A | [same record](../records/campaign-select-isolated-lord-effect.md) negative 1 | — | `PARTIAL` — inside a third-party front end | an unmodified front end |
| Starting-unit preview | the screen shows the real starting army | `OPTIONAL` | `OPTIONAL` | [campaign-select-starting-unit-preview](../records/campaign-select-starting-unit-preview.md) A | [same record](../records/campaign-select-starting-unit-preview.md) negatives 1–3 | — | `PARTIAL` — through a third-party helper only | an unmodified front end |
| **Opening** | | | | | | | | |
| Native campaign intro | the intro completes and control returns | `REQUIRED` | `REQUIRED` | [native-faction-intro-minimal-definition](../records/native-faction-intro-minimal-definition.md) A, B | [same record](../records/native-faction-intro-minimal-definition.md) negatives 1–3 | — | `PARTIAL` — one faction, with a third-party unlocker installed | another faction, or no unlocker |
| Introduction card | a mod-written introduction appears and closes | `OPTIONAL` | `OPTIONAL` | [scripted-intro-event-card](../records/scripted-intro-event-card.md) A | [same record](../records/scripted-intro-event-card.md) negatives 1–3 | — | `COVERED` — one faction | — |
| Opening objectives | the first missions appear after the intro | `OPTIONAL` | `OPTIONAL` | [spawned-enemy-force-exact-force-mission](../records/spawned-enemy-force-exact-force-mission.md) A, B; see [Mission](mission.md) | [same record](../records/spawned-enemy-force-exact-force-mission.md) negatives 1, 2 | — | `COVERED` — one opening | other openings |
| Name and text in every client language | names and text show in each supported language | `REQUIRED` | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) A–D | [same record](../records/mod-loc-precedence-and-language-neutral-text.md) negatives 1, 2, 4 | — | `COVERED` — the tested surfaces | other surfaces |
| **Context** | | | | | | | | |
| Paid content | only owners receive paid characters, units or entries | `CONDITIONAL — if the start builds on paid content` | `CONDITIONAL — same` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) A | [same record](../records/paid-content-entitlement-gate.md) negatives 1, 2 | [playable-faction-footprint](../donors/playable-faction-footprint.md) — `VERIFIED_REFERENCE` | `PARTIAL` — the entitled path | the refusal path |
| Other or third-party campaigns | the faction's campaign-bound content works under another campaign key | `CONDITIONAL — if the faction must work in another campaign` | `CONDITIONAL — same` | [two-node-teleportation-route](../records/two-node-teleportation-route.md) B — campaign-bound rows, the model's campaign key | [same record](../records/two-node-teleportation-route.md) negatives 3, 4 | — | `PARTIAL` — one feature's campaign-bound rows | any other campaign-bound content |
| Diplomacy at the start | starting relations behave as designed | `OPTIONAL` | `OPTIONAL` | [pre-contact-diplomatic-attitude-observability](../records/pre-contact-diplomatic-attitude-observability.md) A | [same record](../records/pre-contact-diplomatic-attitude-observability.md) negative 1; [ai-stance-promotion…](../records/ai-stance-promotion-does-not-recruit-allies.md) negative 1 | — | `PARTIAL` — reading attitude; one rejected support route | setting starting relations |
| AI personality | the AI runs the faction when the player does not | — | `REQUIREMENT_UNKNOWN` | none | — | — | `UNKNOWN` | a new faction key's AI setup |
| Multiplayer | the faction works in a multiplayer campaign | `CONDITIONAL — if multiplayer is in scope` | `CONDITIONAL — same` | none | — | — | `UNKNOWN` | this condition holds |

**Community guidance, for composition only.** The following are source claims, not mechanism
authority:

- A WH2-era Assembly Kit guide (G7 in Sources) builds a new faction through start-position tables
  compiled into a start position. It says the faction was nowhere near playable after the compile
  until gameplay, front-end and text data were added.
- A WH3 guide (G2) says a new faction needs an AI personality group or the game crashes, that copying
  content-pack ownership rows makes the game close at launch, and that two start-position mods do not
  combine.
- CA's faction-intro documentation (C5) says every playable faction needs an intro definition, even a
  blank one. The intro owner found a literally empty definition rejected (negative 1).

## Cross-capability dependencies

- Everything after selection depends on the start position the campaign actually loads; the only
  covered route keeps another provider's start position byte for byte
  ([raw-startpos-byte-override](../records/raw-startpos-byte-override.md)).
- The description and the faction effects share one front-end subtype binding
  ([frontend-campaign-select-faction-effects](../records/frontend-campaign-select-faction-effects.md));
  the Lord Effect line keeps that binding
  ([campaign-select-isolated-lord-effect](../records/campaign-select-isolated-lord-effect.md)).
- Opening missions and cards wait for the intro to finish
  ([spawned-enemy-force…](../records/spawned-enemy-force-exact-force-mission.md) B).

## Feature completeness criteria

A tester observes, in the running game:

1. The faction can be chosen on campaign select, with its card, description, effects and preview.
2. A new campaign opens with the intended territory, leader and army, and nothing unwanted inherited.
3. The intro completes, control returns, and the opening card and missions follow in order.
4. Names and text are right in each supported client language.
5. Other factions, and other factions' intros, are unaffected.
6. When the design says so: AI play, other campaigns, multiplayer — each observed on its own.

Not completion on its own: rows that load, packing and readback success, or a campaign-select screen
seen with a third-party front end when the mod must work without it.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| Packing and readback taken as front-end proof | [frontend-campaign-select-faction-effects](../records/frontend-campaign-select-faction-effects.md) negative 2 |
| The dedicated front-end faction-effect tables used for the effect list | [same record](../records/frontend-campaign-select-faction-effects.md) negative 1 |
| A hidden node in the leader's shared set used for the Lord Effect line | [campaign-select-isolated-lord-effect](../records/campaign-select-isolated-lord-effect.md) negative 1 |
| A literally empty intro, or a zero duration | [native-faction-intro-minimal-definition](../records/native-faction-intro-minimal-definition.md) negatives 1, 2 |
| A re-encoded start position | [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) negative 1 — crash before the first tick |
| A start-position test accepted without a proven load order | [same record](../records/raw-startpos-byte-override.md) negative 2 |
| The front end's default preview taken as the real army | [campaign-select-starting-unit-preview](../records/campaign-select-starting-unit-preview.md) negative 1 |
| A faction name override that loses to the vanilla loc file | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) A |
| Content-pack ownership rows copied into a new faction | guide G2 — the game closes at launch |

## Important UNKNOWNs

- Coverage `UNKNOWN`: selectable on campaign select; AI personality; multiplayer.
- Central `PARTIAL` gaps: start-position content beyond an unchanged third-party file; every
  campaign-select row and the intro, observed only with third-party front-end and unlocker mods
  installed.
- Requirement unknown: AI personality for a new faction key (a guide claim).
- Open relations and dimensions: the New key variant is almost entirely unknown to the library.
  Whether the front-end rows work without the third-party front end was never isolated.

## What this Blueprint does not claim

- Not a faction-creation recipe, and not a start-position editing route.
- Not that any front-end owner holds without the third-party front end it was observed with.
- Not a current-version guarantee for any owner.

## Sources

Mechanism records linked above; donor entry
[playable-faction-footprint](../donors/playable-faction-footprint.md), inspected on game 9.0.4.0
(Steam build 25961564), 2026-10-31.

External sources, read 2026-10-31 (source claims, not mechanism authority):

- G2 — Atlas of Bretonnia, *RPFM guide*, bretonia.dev/atelier/en/rpfm/ (WH3, revised for 9.0 and
  9.0.2; partly not observed in game by its authors).
- G7 — Cryswar, *Creating a New Faction*, Steam guide 1745518466 (WH2-era, Assembly Kit, updated
  2020-08-08).
- C5 — CA, *faction_intro* (WH3 campaign script documentation),
  chadvandy.github.io/tw_modding_resources/WH3/campaign/faction_intro.html (last updated 2026-09-11).
