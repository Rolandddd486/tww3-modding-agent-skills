# Donor: the legendary-character unlock framework

- **Donor identity**: `script/campaign/wh3_main_legendary_characters.lua`
- **Donor status**: `inspected`
- **Observable role**: legendary characters that become available during a campaign, after a
  rank or turn condition and a chain of missions or dilemmas
- **Relevant Blueprints**: [Unique Lord](../blueprints/unique-lord.md)
- **Capability demonstrated**: the **unlock / reward acquisition route** for legendary characters

## Why structurally relevant

"The player earns the lord" is a common goal, and this is the current vanilla framework for it.

## Evidence actually inspected

- The file (about 3,000 lines) documents how to add a character: an entry with player and AI unlock
  conditions (for example a rank for the player, a turn for the AI), then a chain of missions and
  dilemmas.
- Delivery calls found: `cm:spawn_unique_agent(faction_cqi, subtype, true)` in general handlers, and
  `cm:create_force_with_general(...)` with the `general` agent type for some lords, which arrive with
  an army.

## What an agent should inspect

- The character-data entry format and the unlock-condition handlers.
- Which delivery a lord of the target's kind uses: a unique-agent spawn, or a general created with a
  force.

## What appears reusable

- The staged structure: condition → mission/dilemma chain → delivery.

## Tightly coupled to the vanilla feature

- Every vanilla character's missions, dilemmas and conditions.
- The framework itself is a vanilla script; a mod adding entries to it depends on its internals.

## Related mechanism owners

- [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) —
  a verified unique-agent spawn for heroes
- [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) and
  [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md)
  — mission and dilemma pieces a chain can use

## Explicitly not authorized

- Claiming a new lord works through either delivery call; no mod lord route is verified.

## Provenance

The current vanilla script, searched for its usage notes and delivery calls.
