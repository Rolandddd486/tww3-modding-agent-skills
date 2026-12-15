# Mission objective that counts only newly recruited units

- **id**: `true-recruitment-mission-objective`
- **Observable behaviour**: a mission panel shows "recruit N of unit X" at 0/N even though the player
  already owns that unit, advances only when a new one is actually recruited, and pays its reward
  exactly once on completion.
- **Authority state**: `active`

## Components

### A. True-recruit objective and a completion-event reward

- **status**: `runtime_verified`
- **verified targets**: one mission for one unit type
- **observation**: the mission read 0/1 on the first turn although the starting army already
  contained that unit; recruiting a new one moved it to 1/1; the mission-succeeded listener granted
  the reward once with the intended text, and the follow-up offer appeared on the next player turn.
  Producer: human tester.
- **validation date**: 2026-05-19
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Extension to many missions issued from a mod panel

- **status**: `static_only`
- **observation**: none. The source project reuses the same objective, trigger, filtered completion
  event, ownership check and one-shot persistence for a larger set of missions issued from its own
  panel, and records that as implemented but not runtime-validated.

## Causal chain

```text
[static]  mission row cloned from a current vanilla recruit-mission donor
[static]    -> objective RECRUIT_N_UNITS_FROM with the target unit and the
                exclude-existing option
[static]    -> text override for the exact objective wording
[runtime] cm:trigger_mission
[runtime]   -> the engine counts only recruitment that happens after the trigger
[runtime] MissionSucceeded listener, filtered to this mission
[runtime]   -> one-shot reward grant + persisted completion turn
[runtime]   -> next player faction-turn-start -> follow-up offer
```

## Mandatory companions

- The true-recruit objective with exclude-existing. An "own N units" objective is not a substitute.
- The completion event is the only active reward path; no hidden polling.
- Reward, follow-up offer and completion turn are each idempotent and persisted.
- The player-visible text states the reward boundary.

## Parameterizable dimensions

- The unit, the count, the reward helper, the follow-up offer, and the vanilla donor mission.

## Applicability boundary

- Single-player campaign, one unit key per objective, a donor mission type that exists in the
  current game data.

## Not shown by this evidence (does not block reuse)

- Other mission types: a new type does not inherit this result and must be re-checked for option
  compatibility and objective semantics.
- Hero or subtype-specific recruitment, mixed unit sets, and mission-issued popups.

## Negative knowledge

1. **Attempt**: use an "own N units" objective to express recruitment.
   **Observed**: it completed on turn one because the starting army already contained the unit. The
   mechanism worked; the requested semantics did not.
   **Bounded conclusion**: a runtime PASS on the mechanism is not a PASS on the intended meaning.
2. **Attempt**: drive the same goal from hidden turn-start polling instead of a mission.
   **Observed**: mechanically possible, but it produces no formal mission panel; rejected on those
   grounds.
   **Bounded conclusion**: a presentation requirement, not an engine limit.
3. **Attempt (scope)**: introduce a unit-set objective variable for a single unit.
   **Bounded conclusion**: the donor-proven single-unit option covers it; adding a table was
   unnecessary.

## Acceptance test for a new target

- Units already owned at trigger time do not pre-complete the objective.
- A genuinely new recruitment advances the counter.
- The reward is granted exactly once.
- Save and reload do not repeat the reward, and the follow-up timing holds.

## Dependencies and compatibility

- Depends on a current vanilla donor mission type and on the mission and event DB closure matching
  the game's current schema.

## Provenance

Project runtime observation (human tester), project mission DB and script source, project comparison
and crash-triage documents. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`faction-mercenary-pool-entry-registration-and-stock`](faction-mercenary-pool-entry-registration-and-stock.md)
  — a recruitment *pool*, which is a different capability from a recruitment *objective*.
- [`post-battle-target-identity-from-pending-battle-cache`](post-battle-target-identity-from-pending-battle-cache.md)
  — the other one-shot gate in this library, driven by battle identity instead of recruitment.
