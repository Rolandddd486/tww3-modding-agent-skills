# A switchable ability that spends current Winds while on

- **id**: `toggle-ability-with-scripted-winds-upkeep`
- **Observable behaviour**: the player switches one ability on and off; while it is on, a payload
  runs and the army's current Winds of Magic are spent every second on an escalating schedule; it
  cannot be switched on below a Winds threshold and switches itself off when current Winds run out.
- **Authority state**: `active`

## Components

### A. Toggle, state read, upkeep, gate and forced switch-off

- **status**: `runtime_verified`
- **verified targets**: one character in the local player's army, a probe series and then the formal
  ability
- **observation**: the toggle switched on and off; the script read its state every second, spent
  current Winds on schedule, refunded the activation cost, and switched the ability off at
  exhaustion, after which the next activation needed the threshold again and restarted the schedule.
  Producer: human tester, with battle logs.
- **validation date**: 2026-09-26
- **baseline**: game **Update 9.0**, as the source names these probes. **Attributed in
  current-version pilot 1**: every run from the second probe onward — the drain, the gate and
  refund, the forced switch-off and the formal ability, 2026-09-26 — was made on game 9.0.1.0 (Steam
  build 25546563); only the first probe run (2026-09-25) predates that build (method:
  [`CURRENT_VERSION_REVALIDATION.md`](../../provenance/CURRENT_VERSION_REVALIDATION.md)).

### B. Map-wide missile-reflection payload

- **status**: `runtime_verified`
- **observation**: the payload reached every enemy missile unit and an enemy commander with a
  missile weapon, but not melee units; shots were seen reflecting, and the phases were gone within two
  seconds of every switch-off. Enemy units arriving after activation were **not** observed.
- **validation date**: 2026-09-26
- **baseline**: game **Update 9.0**. **Attributed in current-version pilot 1**: the payload was
  introduced and observed only in runs made on game 9.0.1.0 (Steam build 25546563).

## Causal chain

```text
[runtime] a non-passive self ability with unlimited active time and a short
          recharge, no wind-up: the player toggles it by clicking
[runtime] state: each second read
          common.get_context_value("CcoBattleUnit", tostring(unique_ui_id),
            "BattleAbilityList.At(i).IsActive"),
          with i found by the ability's record key and re-checked on every read
[runtime] upkeep: battle_army:modify_winds_of_magic_current(-n, true) on the
          player's own army spends CURRENT Winds; the reserve is untouched
[runtime]   only whole points count; fractional rates need an accumulator
[runtime]   the value read right after the call is still the old one
[runtime] gate: unit_special_abilities.mana_cost = N refuses activation below N
[runtime]   the engine takes N on activation; adding N back in the same tick
            refunds it (net cost 0)
[runtime] forced switch-off at exhaustion: disable_special_ability(key, true),
          then (key, false) 300 ms later
```

## Mandatory companions

- The forced switch-off is required: left on at zero Winds, the payload runs for free.
- The escalation state lives in the script and resets on every off transition, manual or forced.
- The script's refund equals the database activation cost.
- A cost makes the UI present the ability as a spell; the source accepted that.
- Bind the caster once in the deployed-phase callback and poll with a repeating callback; never use
  plain-mode `string.find`.

## Parameterizable dimensions

- The payload, the threshold, the schedule and its rates.

## Applicability boundary

- One character in the local player's army, single-player. The upkeep is script behaviour: without
  the battle script the ability would run for free.

## Not shown by this evidence (does not block reuse)

- Allied armies, reinforcements, AI use, autoresolve and multiplayer.
- Enemy units arriving after activation (expected to be picked up by every-frame retargeting, not
  observed).

## Negative knowledge

1. **Attempt**: spend current Winds from a phase field.
   **Observed**: the reserve-depletion field moves the reserve, not current Winds; a negative regen
   field only freezes recharge.
   **Bounded conclusion**: no phase field spends current Winds; the script does.
2. **Attempt**: deduct fractional amounts per tick.
   **Observed**: nothing changed; only whole points count.
3. **Attempt**: switch this toggle off with `perform_special_ability` through the unit controller.
   **Observed**: refused every time with an "does not support this special ability" error, although
   the same call switched off a zero-cost hidden toggle on another unit.
   **Bounded conclusion**: the refusal is tied to this ability shape.
4. **Attempt**: leave the toggle on at zero Winds.
   **Observed**: the payload kept running at no cost.

## Acceptance test for a new target

- Activation is refused below the threshold, with no transient on-state.
- While on, current Winds fall on schedule and the reserve does not.
- At exhaustion the ability switches itself off, the payload ends, and the next activation restarts
  the schedule.

## Dependencies and compatibility

- The source notes `mana_cost` as the only field in the named update that blocks activation below a
  Winds amount, and no field that requires Winds without spending them.

## Provenance

Project runtime observation (human tester, a numbered probe series with battle logs), project battle
script and DB source, the game's published script documentation for the Winds call. Migration
details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`kill-charged-passive-winds-reserve`](kill-charged-passive-winds-reserve.md) — adding to the
  reserve instead of spending current Winds.
- [`battle-designated-unit-trial`](battle-designated-unit-trial.md) — the same disable/enable pattern
  to end an active ability.
