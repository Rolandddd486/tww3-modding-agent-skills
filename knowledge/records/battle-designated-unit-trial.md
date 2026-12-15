# Designating one friendly unit for a tracked in-battle trial

- **id**: `battle-designated-unit-trial`
- **Observable behaviour**: a character casts an ability on one friendly unit; that unit shows a
  status on its unit card and an overhead marker while a script tracks its kills and morale, and the
  trial ends in a battle-long reward for the unit or a battle-long penalty for the caster — without
  the designated unit ever owning an ability or being controlled by script.
- **Authority state**: `active`

## Components

### A. Designation, status, identification, tracking and ending

- **status**: `runtime_verified`
- **verified targets**: one caster in the local player's army, a series of probe runs with a test
  success line of 10 kills
- **observation**: across the probe series the status appeared on the designated unit's card, the
  script identified exactly the designated unit every time, ending the caster's ability removed the
  status within a second, the use could be restored, and the ping marker was added and removed.
  Producer: human tester, with battle logs from each probe.
- **validation date**: 2026-09-26
- **baseline**: game **Update 9.0**, as the source names these probes. **Attributed in
  current-version pilot 1**: the edges above were established in runs made on game 9.0.1.0 (Steam
  build 25546563) (from the third probe run onward, 2026-09-26); the first two runs (2026-09-25)
  predate that build and are not relied on (method:
  [`CURRENT_VERSION_REVALIDATION.md`](../../provenance/CURRENT_VERSION_REVALIDATION.md)).

### B. Battle-long outcomes

- **status**: `runtime_verified`
- **observation**: an outcome ability cast by the caster's controller on the designated unit (or on
  the caster) left a timed phase on its target after the ability was disabled, and it stayed until
  the battle ended. The caster's controller could cast on another friendly unit. Producer: human
  tester, with battle logs.
- **validation date**: 2026-09-26
- **baseline**: game **Update 9.0**; **attributed in current-version pilot 1** to game 9.0.1.0
  (Steam build 25546563) (runs made after that build was installed)

### C. The formal target's success path

- **status**: `runtime_verified`
- **observation**: at the real kill line the success status stayed to the end and the use returned
  after the cooldown. The formal failure and invalid-target paths were **not** observed.
- **validation date**: 2026-09-27
- **baseline**: game **Update 9.0**; **attributed in current-version pilot 1** to game 9.0.1.0
  (Steam build 25546563) by the formal run's own log

### D. A spell-mastery penalty as the failure outcome

- **status**: `runtime_verified` with a bonus present; the floor behaviour is inference
- **observation**: a multiplicative spell-mastery reduction lowered the caster's spell intensity when
  a positive mastery source was present. Without a bonus the tooltip stayed at 100 %, which the
  source reads as intensity not going below 100 % — an inference consistent with both runs, not an
  isolated finding. How the reduction combines with other mastery sources was not isolated.
- **validation date**: 2026-09-26
- **baseline**: game **Update 9.0**; **attributed in current-version pilot 1** to game 9.0.1.0
  (Steam build 25546563) (runs made after that build was installed)

## Causal chain

```text
[runtime] designation ability, caster-owned, enabled by the caster's skill effect:
          single friendly target, maintained every frame, active for the whole
          trial, one use; invalid on commanders and on already-breaking units
[runtime] its one phase (unlimited duration) is a NON-passive effect with a unit-card
          icon -> the target's status area lists it
[runtime] identify the unit each second: for each unit of the player's army,
          CcoBattleUnit(tostring(unique_ui_id)).ActiveEffectList(true).At(i)
            .PhaseRecordContext.Key == <phase>
[runtime] track: unit:number_of_enemies_killed() minus the value at designation;
          failure = is_routing() or is_shattered() or no men alive
[runtime] end the status: battle_unit:disable_special_ability(key, true) on the
          caster, then (key, false) 300 ms later
[runtime] restore the use: unitcontroller:reset_ability_number_of_uses(key),
          then release_control() 500 ms later
[runtime] outcome: enable a hidden-from-bar, non-hidden-in-DB caster ability,
          perform it on the target through the caster's controller, release, disable;
          its timed phase stays on the target until the battle ends
[runtime] marker: script_unit:add_ping_icon / remove_ping_icon
```

## Mandatory companions

- The designated unit never owns or casts anything, and its controller is never used.
- The trial status comes from the caster's every-frame maintained phase with unlimited duration, so
  ending the caster's ability ends the status.
- Outcome abilities are hidden from the bar at deployment and stay non-hidden in the database, so
  their phases show in the status area.
- Bind in the deployed-phase callback and poll with a repeating callback; never use plain-mode
  `string.find`.
- `is_valid_target()` is also false while a unit is hidden, so it is never a failure signal.

## Parameterizable dimensions

- The kill line, the outcome payloads and values, and any extra target filter.

## Applicability boundary

- One caster in the local player's army, one trial at a time, single-player.

## Not shown by this evidence (does not block reuse)

- Allied or AI casters, reinforcements, multiplayer, autoresolve and save/load inside a battle.
- The formal target's failure and invalid-target paths (component C).
- How spell mastery combines, or whether it floors at 100 % (component D).

## Negative knowledge

1. **Attempt**: show the status from a passive owned by every unit in the army.
   **Observed**: passive effects never reach the unit card.
2. **Attempt**: lock the caster's ability with `disable_special_ability(true)`.
   **Observed**: it hides the button instead; one use is the lock.
3. **Attempt**: give the status as a timed phase from a non-every-frame cast.
   **Observed**: disabling the caster's ability did not remove it.
   **Bounded conclusion**: timed non-maintained phases outlive their ability — useful for outcomes,
   wrong for a status that must end on demand.
4. **Attempt (rejected by design)**: give every candidate unit a hidden ability and perform it on the
   target through that unit's own controller.
   **Bounded conclusion**: rejected by the user; do not reuse.

## Acceptance test for a new target

- The status appears on exactly the designated unit, with the marker, and the caster's button shows
  unavailable.
- The script identifies the designated unit every time.
- Success and failure each remove the status and marker at once and apply their outcome until the
  battle ends — both paths observed.
- Invalid targets are refused.

## Dependencies and compatibility

- Uses battle context queries and unit-controller calls available in the named update; the context
  path is UI-context-dependent and should be re-checked after a game update.

## Provenance

Project runtime observation (human tester, a numbered probe series with battle logs), project battle
script and DB source, vanilla ability rows inspected as targeting donors (not copied). Migration
details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`scripted-battle-milestone-friendly-buff`](scripted-battle-milestone-friendly-buff.md) — the same
  bind-poll-perform scripting pattern for a map-wide buff.
- [`lua-plain-string-find-engine-corruption`](lua-plain-string-find-engine-corruption.md) — the
  scripting call to avoid.
