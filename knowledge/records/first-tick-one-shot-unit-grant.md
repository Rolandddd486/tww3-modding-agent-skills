# One-shot unit grant on the first campaign tick

- **id**: `first-tick-one-shot-unit-grant`
- **Observable behaviour**: a new campaign gives a fixed set of units to an existing character's army
  on the first tick, and reloading the save does not grant them again.
- **Authority state**: `active`

## Components

### A. First-tick grant with a persisted one-shot guard

- **status**: `runtime_verified`
- **verified targets**: two high-visibility monster units granted to one faction's starting character
- **observation**: the units appeared in the target army at the start of a new campaign, and saving
  and reloading did not increase their number. Producer: human tester.
- **validation date**: 2026-05-18
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[runtime] first tick -> faction gate (the intended faction only)
[runtime]   -> resolve the target character and position
[runtime]   -> cm:grant_units_to_character_by_position_from_faction
[runtime]   -> only after the grant path actually ran: write a persistent named-value guard
[runtime] save/load callbacks restore the guard -> later first ticks skip the grant
```

## Mandatory companions

- The faction gate, a nil/error guard around the grant, the one-shot state and its save/load
  persistence are all required; the source treats them as inseparable.
- Write the guard only after the grant path has run. Writing it on an error path silently converts a
  failure into a permanent "already granted".
- The receiving army must have capacity.

## Parameterizable dimensions

- The unit list, the target-character resolver, the faction, and the state key.

## Applicability boundary

- Single-player campaign start, a faction that already has a character and army at turn one.

## Not shown by this evidence (does not block reuse)

- Cross-culture units, factions with no existing character, or delivery into a recruitment pool
  instead of an army — each was left for separate investigation.
- Any claim about paid-content entitlement: granting units the player may not own is a separate
  concern.

## Negative knowledge

1. **Attempt**: accept the mechanism using low-visibility test units.
   **Observed**: the mechanism worked, but the granted units could not be told apart from the
   starting army, so the run was not a usable acceptance signal.
   **Bounded conclusion**: choose acceptance objects that are unambiguous on screen.
   **Does not prove**: anything about the grant API itself.
2. **Attempt**: refactor the working grant into a loader-function wrapper.
   **Observed**: it broke the working grant lifecycle and was withdrawn.
   **Bounded conclusion**: the registration shape was part of what worked.

## Acceptance test for a new target

- The difference before and after the first tick is unambiguous on screen.
- Save and reload: the unit count does not increase.
- A non-target faction receives nothing.
- An induced failure does not write the guard.

## Dependencies and compatibility

- Depends on the campaign manager's grant API and on a save/load callback mechanism for the guard.

## Provenance

Project runtime observation (human tester), project script source and phase documentation.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`faction-mercenary-pool-entry-registration-and-stock`](faction-mercenary-pool-entry-registration-and-stock.md)
  — the other delivery shape: a recruitment pool the player buys from, not a direct grant.
- [`paid-content-entitlement-gate`](paid-content-entitlement-gate.md) — what to check before granting
  content the player may not own.
