# Donor: the legendary-character unlock framework

- **Donor identity**: `script/campaign/wh3_main_legendary_characters.lua`
- **Observable role**: legendary characters that become available during a campaign, after a rank or
  turn condition and a chain of missions or dilemmas

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Unique Lord](../blueprints/unique-lord.md) | Unlocked or rewarded | `VERIFIED_REFERENCE` | none for lords; building blocks: [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md) | the framework's conditions, mission/dilemma chains and delivery were read |
| [Unique Lord](../blueprints/unique-lord.md) | Scripted spawn | `VERIFIED_REFERENCE` | none for lords; the verified unique spawn is a hero's: [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) | its delivery calls were read |
| [Unique Lord](../blueprints/unique-lord.md) | Army leadership | `VERIFIED_REFERENCE` | none | some lords are delivered as a general created with a force |

## Why structurally relevant

"The player earns the lord" is a common goal, and this is the current vanilla framework for it.

## Evidence actually inspected

- The file (about 3,000 lines) documents how to add a character: an entry with player and AI unlock
  conditions, then a chain of missions and dilemmas.
- Delivery calls found: `cm:spawn_unique_agent(faction_cqi, subtype, true)` in general handlers, and
  `cm:create_force_with_general(...)` with the `general` agent type for some lords.

## What an agent should inspect

- The character-data entry format and the unlock-condition handlers.
- Which delivery a lord of the target's kind uses.

## What appears reusable

- The staged structure: condition, then a mission or dilemma chain, then delivery.

## Tightly coupled to the vanilla feature

- Every vanilla character's missions, dilemmas and conditions; a mod that adds entries to this vanilla
  script depends on its internals.

## Explicitly not authorized

- Claiming a new lord works through either delivery call; no mod lord route is verified.

## Provenance

The current vanilla script, searched for its usage notes and delivery calls.
