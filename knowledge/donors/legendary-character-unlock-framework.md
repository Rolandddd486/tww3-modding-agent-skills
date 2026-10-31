# Donor: the legendary-character unlock framework

- **Donor identity**: `script/campaign/wh3_main_legendary_characters.lua`
- **Observable role**: legendary characters that become available during a campaign — in the current
  script, almost all of them unique-agent heroes — after a starting-owner check, a rank or turn
  condition, or a chain of missions, rituals, buildings or dilemmas

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Unique Hero](../blueprints/unique-hero.md) | Unique creation | `VERIFIED_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) | every unlock path ends in one spawn function |
| [Unique Hero](../blueprints/unique-hero.md) | Faction availability | `VERIFIED_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) — for its verified faction | each character's eligible factions are computed before any unlock path is registered |
| [Unique Hero](../blueprints/unique-hero.md) | Duplicate prevention | `VERIFIED_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) | the spawn function checks a per-character spawned flag first |
| [Unique Hero](../blueprints/unique-hero.md) | Present from the campaign start | `VERIFIED_REFERENCE` | none for the start trigger | a character with a starting owner is spawned at a new game when that faction is human |
| [Unique Hero](../blueprints/unique-hero.md) | Unlocked through a condition and a chain | `VERIFIED_REFERENCE` | none for the chain; building blocks: [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md), [post-battle-target-identity-from-pending-battle-cache](../records/post-battle-target-identity-from-pending-battle-cache.md) | rank, quest, ritual, building, dilemma and mission-success paths were read |
| [Unique Hero](../blueprints/unique-hero.md) | AI acquisition | `VERIFIED_REFERENCE` | none | a separate AI path unlocks by turn or rank and gives the hero to an eligible AI faction |
| [Unique Hero](../blueprints/unique-hero.md) | Withdrawing competing unlock paths | `VERIFIED_REFERENCE` | none | other players' unlock missions are cancelled once the hero exists |
| [Unique Hero](../blueprints/unique-hero.md) | Acquisition state across save and load | `VERIFIED_REFERENCE` | none | the spawned flag, involved factions and eligible factions are saved and loaded |
| [Unique Hero](../blueprints/unique-hero.md) | Starting rank | `VERIFIED_REFERENCE` | none | the spawn event handler raises the hero to a configured rank |
| [Unique Hero](../blueprints/unique-hero.md) | Items and equipment | `VERIFIED_REFERENCE` | [item-skill-display-grant-and-tooltip-layers](../records/item-skill-display-grant-and-tooltip-layers.md) — for skill-delivered items only | configured items are given after the spawn event, by a different method for AI factions |
| [Unique Hero](../blueprints/unique-hero.md) | Paid-content dependency | `VERIFIED_REFERENCE` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) | eligible factions are filtered by content ownership |
| [Unique Lord](../blueprints/unique-lord.md) | Unlocked or rewarded | `VERIFIED_REFERENCE` | none for lords; building blocks: [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md) | one dilemma handler delivers a lord; the framework's character entries are heroes |
| [Unique Lord](../blueprints/unique-lord.md) | Scripted spawn | `VERIFIED_REFERENCE` | none for lords; the verified unique spawn is a hero's: [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) | that handler creates the lord by a direct script call |
| [Unique Lord](../blueprints/unique-lord.md) | Army leadership | `VERIFIED_REFERENCE` | none | that handler creates the lord as a general with a force |
| [Unique Lord](../blueprints/unique-lord.md) | Name, title and description | `VERIFIED_REFERENCE` | [mod-loc-precedence-and-language-neutral-text](../records/mod-loc-precedence-and-language-neutral-text.md) — for the text only | that handler passes the lord's name keys to the creation call |

## Why structurally relevant

"The player earns the character" is a common goal, and this is the current vanilla framework for it.
For heroes it is the main vanilla example; for lords it holds one special case.

## Evidence actually inspected

First read on 9.0.1, re-read on **9.0.4.0** (Steam build 25961564), 2026-10-31:

- The file (about 3,000 lines) documents how to add a character: an entry with player and AI unlock
  conditions, eligible cultures or factions, mission keys, and optional starting items, then a chain
  of missions and dilemmas. Its own notes call the delivered character "the Hero".
- Of the 29 subtypes its entries name, 28 are registered unique agents of hero types; the
  remaining one is a documentation example only.
- Hero delivery: one spawn function checks a spawned flag, then calls the unique-agent spawn
  functions (`cm:spawn_unique_agent`, or its at-character and at-region forms). A listener on the
  unique-agent spawn event then raises the rank, replenishes action points and gives items.
- Each character has one primary unlock condition — rank, ritual, building, mission or quest — and
  may add alternate unlock missions and a dilemma grant. A character with a human starting owner is
  spawned for it at a new game, and then no unlock path is set up. AI paths unlock by turn or rank.
- Eligible factions are computed per character from cultures or a faction override, filtered by
  content ownership. The spawned flag, involved factions and eligible factions are saved and loaded
  with the game. Other players' unlock missions are cancelled after the spawn.
- Lord delivery: one handler, on a dilemma choice, spawns two unique agents and creates a lord with
  `cm:create_force_with_general` and the `general` agent type, passing the lord's name keys and
  making it immortal.

## What an agent should inspect

- The character-data entry format, the eligible-factions computation and the spawn function.
- For a lord: the dilemma handler, as the one example of a lord delivered by this script.

## What appears reusable

- The staged structure: condition, then a mission or dilemma chain, then one creation function.
- Several entry points over one guarded creation function.

## Tightly coupled to the vanilla feature

- Every vanilla character's missions, dilemmas and conditions; a mod that adds entries to this vanilla
  script depends on its internals.

## Explicitly not authorized

- Claiming a new character works through either delivery call: the library verifies a mod hero's
  unique spawn, and no mod lord route.
- Treating this as the legendary-lord unlock framework: its lord case is one handler.

## Provenance

The current vanilla script, read for its usage notes, entry data, spawn, eligibility, save/load and
delivery calls; the current unique-agent data.
