# A skill raises the faction's unit-seduction budget and capacity

- **id**: `skill-seduction-budget-and-capacity`
- **Observable behaviour**: once a character allocates a particular skill, the faction's budget for
  seducing enemy units rises and its seduction capacity increases by one.
- **Authority state**: `active`

## Components

### A. Two vanilla effects at two faction-level unseen scopes

- **status**: `runtime_verified`
- **verified targets**: one skill on one character
- **observation**: after allocation the faction's seduction budget and capacity changed by the
  configured amounts in game. Producer: human tester.
- **validation date**: 2026-06-05
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  custom skill -> character_skill_level_to_effects_junctions
[static]    -> wh3_main_effect_force_all_seduce_units_budget @ faction_to_force_own_unseen
[static]    -> wh3_dlc27_effect_sla_seduce_units_cap_increase @ faction_to_faction_own_unseen
[runtime] skill allocation -> the faction's seduction budget and capacity change
```

Only the end result was observed; the two effect edges were not tested separately.

## Mandatory companions

- Budget and capacity are two separate effects at two separate scopes.
- Capacity is a faction-level stat; it does not take a force or agent scope.

## Parameterizable dimensions

- The skill and node; the values, if a new balance test re-observes them.

## Applicability boundary

- Factions that have the seduction mechanic, single-player, one verified skill.

## Not shown by this evidence (does not block reuse)

- Stacking from several characters, other faction resources, army-local seduction, or effect
  semantics after a later game update.

## Negative knowledge

1. **Attempt (superseded draft)**: a smaller value at the agent's parent-army scope.
   **Observed**: superseded by the runtime-tested faction-scope configuration; it was not itself
   tested as a failure.
   **Bounded conclusion**: use the faction scopes above.
2. **Attempt**: change only the text.
   **Bounded conclusion**: text does not show that the budget or capacity changed.

## Acceptance test for a new target

- Record the faction's seduction budget and capacity before and after allocating the skill.
- Confirm no leak to other factions or scopes.

## Dependencies and compatibility

- Both effects are the game's own; re-check their semantics after a game update. Whether either
  requires particular game content was not established by the source.

## Provenance

Project runtime observation (human tester), project DB source, project research into the vanilla
seduction effects. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
