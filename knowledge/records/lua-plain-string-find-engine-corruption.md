# Plain-mode `string.find` corrupts later engine calls

- **id**: `lua-plain-string-find-engine-corruption`
- **Observable behaviour**: after a mod script calls `string.find(s, pattern, init, true)` — the
  four-argument plain form — later engine interface calls in the same script return a **function
  value** instead of their result, and battle timers stop firing for the rest of the battle.
- **Authority state**: `active`
- **Primary value**: negative knowledge with an isolating A/B — it prevents hours of chasing the
  wrong subsystem.

## Components

### A. The failure, isolated by removing one call

- **status**: `runtime_verified`
- **verified targets**: one battle script, observed failing in three battles and passing once the
  call was removed
- **observation**: with the plain-form call present, a unit type query returned the same function
  value for every unit read after it, the battle time query returned a function, the engine's own
  logging timestamp printed as a function, and no battle timer fired afterwards — neither the native
  repeating timer nor the timer-manager one. The same script with the call replaced by an exact-key
  table lookup read every unit type correctly and ran both timer drivers to the end of the battle.
  Producer: human tester, with runtime logs from each attempt.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Corroboration from the game's own scripts

- **status**: `static_only`
- **observation**: the game's own script library keeps exactly this call commented out with a note
  about moving to a later Lua version, and every battle-side use of the function in the game's
  scripts passes two arguments only. This is corroboration, not a second observation.

### C. The engine-side mechanism

- **status**: `runtime_pending`
- **observation**: unknown. The rule rests on the observed failure plus the game's own avoidance; why
  the engine bindings degrade was never established.

### D. Corroboration on the current build

- **status**: `static_only`
- **observation**: the game's own library still keeps the four-argument call commented out with the
  same note about a later Lua version, and the battle manager's own calls still pass two arguments.
  The failure itself was deliberately not provoked again: re-running a call known to break a battle
  script adds risk and no public value.
- **validation date**: 2026-09-28
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[runtime] script calls string.find(s, pattern, init, true)
[runtime]   -> the next engine interface calls in the same script return function
                values instead of results (unit queries, battle time, the engine's
                own logging timestamp)
[runtime]   -> arithmetic on those values errors, or silently propagates
[runtime]   -> no battle timer fires for the rest of the battle
[runtime] remove the call (exact-key table lookup instead) -> every engine call
            returns correctly and both timer drivers run to the end
```

## Mandatory companions

- Match known keys by table lookup or equality. Where a substring test is genuinely needed, use the
  two-argument form with magic characters escaped, as the game's own scripts do.
- The rule applies to any mod script, battle or campaign: the failure was also observed outside a
  timer callback, in a phase callback.

## Parameterizable dimensions

- None. This is an avoidance rule.

## Applicability boundary

- Observed in one project's battle scripts. The avoidance rule is stated broadly because the game's
  own scripts avoid the same call, but only this project's observations are evidence.

## Not shown by this evidence (does not block reuse)

- Any claim about *why* the engine behaves this way, or about which Lua version or binding is
  responsible.
- Any claim that two-argument `string.find` is unsafe: it is used throughout the game's own scripts.

## Negative knowledge

1. **Attempt (diagnosis)**: explain the silence as a battle-timer-context problem, and suspect in
   turn an ability query, the timer manager, and in-tick enumeration.
   **Observed**: the breakage tracked the first plain-mode `string.find` call in every run, including
   one inside a phase callback where no timer was involved.
   **Bounded conclusion**: the three earlier suspicions are withdrawn; the trigger is the call.
   **Does not prove**: that those subsystems have no other problems — only that they did not cause
   this one.
2. **Attempt**: rely on error handling to surface the failure.
   **Observed**: no error line was produced; the engine calls simply returned the wrong kind of value
   and the timers stopped.
   **Bounded conclusion**: this failure is silent, so bracket first-time engine calls with logging.

## Acceptance test for a new target

- Remove the call and confirm, in the same scenario, that engine queries return values of the right
  type and that timers run to the end.
- Type-check engine returns in any script that must keep running for a whole battle.

## Dependencies and compatibility

- None beyond the game's Lua environment.

## Provenance

Project runtime observation (human tester, three failing runs and one passing run with logs),
inspection of the game's own script library. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`scripted-battle-milestone-friendly-buff`](scripted-battle-milestone-friendly-buff.md) — the
  battle script this was isolated in.
- [`passive-ability-activation-gating`](passive-ability-activation-gating.md) — the record whose
  earlier explanations this one replaced.
