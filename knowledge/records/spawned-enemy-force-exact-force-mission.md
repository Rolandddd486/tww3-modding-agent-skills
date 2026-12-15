# A spawned enemy force with a native mission to defeat exactly that force

- **id**: `spawned-enemy-force-exact-force-mission`
- **Observable behaviour**: at the start of a new campaign an enemy army appears near the player, and
  a native mission asks the player to defeat exactly that army; the mission panel shows after the
  opening screens and completes when that army is beaten.
- **Authority state**: `active`

## Components

### A. Spawn, identity hand-off, and a queued exact-force mission

- **status**: `runtime_verified`
- **verified targets**: one enemy force in one faction's opening
- **observation**: the user reported testing complete; the log confirmed the spawn, the saved force
  and character identities, the mission issued after the UI was ready, and mission success. The popup
  itself is accepted from the user's transition; the log shows queueing and issue, not pixels.
  Producer: human tester, with a runtime log.
- **validation date**: 2026-09-09
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Ordering after the campaign intro

- **status**: `runtime_verified` on one client language
- **observation**: with the mission waiting for the intro's finished event, the English client showed
  the intro first and the mission second. The other client language was not separately reported.
- **validation date**: 2026-09-15

### C. Save/reload no-repeat, loss paths, multiplayer

- **status**: `static_only`
- **observation**: covered by lifecycle checks on their declared branches only.

## Causal chain

```text
[runtime] spawn an ordinary native lord and units near an anchor (pathfinding),
          at war with the player; save the force and character ids in the spawn
          callback
[static]  a scoped bundle keeps the force in place and upkeep-free
[static]  mission row: native ENGAGE_FORCE objective on the exact saved force id,
          requires victory, armies only
[runtime] wait for loading dismissal and intro/cutscene clearance
[runtime]   -> trigger_transient_intervention -> the mission manager triggers inside
               it -> the queue completes after the native short show-event timing
[runtime] defeating that force -> MissionSucceeded
```

## Mandatory companions

- The force identity handed off from the spawn callback, not re-derived later.
- The mission waits for UI readiness. The default whitelist being true is not sufficient when the
  mission is issued too early.
- The objective and reward stay engine-owned: no duplicate script reward, no fabricated message, no
  re-issue of an accepted mission to force a popup, no second enemy.
- One-shot state: spawned, requested, completed. A missing already-spawned target never respawns.

## Parameterizable dimensions

- The enemy faction, lord and units, region and anchor, mission and payload — after their references
  are closed.

## Applicability boundary

- New single-player campaigns only; old saves without the enabling flag skip.

## Not shown by this evidence (does not block reuse)

- Multiplayer, wrong-enemy or loss gameplay, save/reload no-repeat and treasury delta (component C).
- The other client language for the ordering (component B).

## Negative knowledge

1. **Attempt**: issue the mission immediately at the first turn start.
   **Observed**: no popup, although the army and the mission existed.
   **Bounded conclusion**: issue through the intervention queue after UI readiness.
2. **Attempt**: let the intro and the mission queue at the same moment.
   **Observed**: both interventions queued together with the mission first.
   **Bounded conclusion**: make the mission wait for the intro's finished event.

## Acceptance test for a new target

- The force spawns once, at the intended place, at war with the player.
- The mission popup shows after the opening screens and targets that force.
- Beating that force completes the mission; nothing is granted twice.
- A reload does not respawn or reissue.

## Dependencies and compatibility

- None beyond the native mission and intervention systems named.

## Provenance

Project runtime observation (human tester, with a runtime log), project script, mission and text
source, project decision records. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`native-faction-intro-minimal-definition`](native-faction-intro-minimal-definition.md) — the intro
  the mission waits for.
- [`true-recruitment-mission-objective`](true-recruitment-mission-objective.md) — another native
  objective whose meaning had to be chosen carefully.
