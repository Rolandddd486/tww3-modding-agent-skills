# Scripted battle milestone fires a map-wide friendly buff

- **id**: `scripted-battle-milestone-friendly-buff`
- **Observable behaviour**: when one character's own battle tally crosses a repeating threshold — here
  every 120 personal kills — a buff lands on every friendly unit on the field, with no button, no
  cursor movement and no visible loss of unit control.
- **Authority state**: `active`

## Components

### A. Bind, poll, perform: the working route

- **status**: `runtime_verified`
- **verified targets**: one character, one ability, one battle with three natural activations
- **observation**: the user confirmed natural threshold triggering worked three times in one battle,
  with no visible unit-card control loss and no spurious activation audio. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Presentation shell and its tooltip

- **status**: `runtime_verified`
- **verified targets**: the same ability's visible passive indicator
- **observation**: the user confirmed the tooltip from a screenshot: the native duration, range and
  affects lines read from the shell's own rows, and the extra description lines rendered.
  Producer: human tester.
- **validation date**: 2026-09-24
- **baseline**: `unknown — the source did not state a game build for this observation`

### C. Army-ability routes

- **status**: `runtime_rejected` for the scripted call; `runtime_verified` with a defect for the
  simulated click
- **observation**: calling the army-ability use API without a position produced no activation and
  was not counted by the campaign's post-battle usage query, while a manual click on the same
  ability worked and was counted. Simulating a click on the hidden ability button did work, but
  played extra activation audio; the source keeps it dormant as a fallback.

## Causal chain

```text
[runtime] bind ONCE in the deployed-phase callback: enumerate the local player's
          collections, match the character's battle unit by an EXACT key table,
          cache the script unit
[runtime] poll with a native repeating timer plus a timer-manager repeating
          callback (both proven to run the whole battle)
[runtime]   -> read only the unit's kill count, type-check it, keep a high-water
                mark, derive script time from tick counts
[runtime]   -> completed = floor(kills / N); fired/pending state makes each
                threshold fire exactly once, queueing any crossed while the buff runs
[runtime] perform a hidden, effect-enabled, ACTIVE unit ability owned by that
          character through the unit controller, then release control 500 ms later
[static]  payload shape: map-wide friendly targeting (unlimited range, affect self,
          unlimited friendly units, not owner-restricted), hidden in UI, with the
          buff length as the active time
[static]  ownership: the hidden ability is enabled by an effect the character
          already carries, so no visible node changes and old saves keep working
```

## Mandatory companions

- Bind in the deployed phase and cache handles; enumerating inside a timer tick was part of two
  failed runs.
- Never call plain-mode `string.find` anywhere in the script — see the related record; exact-key
  matching exists for that reason.
- Keep the tick minimal, type-check every engine return, and derive time from tick counts.
- Release unit control after performing the ability, or the player notices.
- The visible indicator must be an effect-free shell that can never self-activate, and its own rows
  must mirror the payload's, because the native tooltip lines are read from the shell, not the
  payload.

## Parameterizable dimensions

- The character and its exact unit keys, the tally and threshold, the payload phase and its stats,
  and all displayed text.

## Applicability boundary

- Single-player battle, the human player's own army, one character, fixed targets at activation time.

## Not shown by this evidence (does not block reuse)

- Allied AI armies, and units arriving after activation — expected not to inherit the buff, but not
  tested.
- Performing a **passive** ability through the unit controller: the probe for it was never run.
- Any claim about why the position-less army-ability call is ignored, or how far that generalises.

## Negative knowledge

1. **Attempt**: activate the effect as an army ability from script, without a position.
   **Observed**: no activation, and the campaign's post-battle usage query did not count it, while a
   manual click did.
   **Bounded conclusion**: for this ability on this army, that call did not deliver.
   **Does not prove**: that scripted player abilities are ignored in general — the game uses that
   call on script-driven generated-battle armies.
2. **Attempt**: simulate a click on the ability button with the slot hidden.
   **Observed**: it works, but plays extra activation audio.
   **Bounded conclusion**: usable as a fallback with a known presentation defect.
3. **Attempt**: use the native kill-count gate as the repeating trigger.
   **Observed**: it is monotonic, so it opens once and never re-triggers.
   **Bounded conclusion**: a one-way threshold cannot own a repeating cadence.

## Acceptance test for a new target

- The threshold fires from natural play, more than once in a battle.
- The buff reaches every friendly unit on the field at that moment.
- The player sees no control interruption and hears no activation audio that the design did not ask
  for.
- Both timer drivers are still running at the end of the battle.

## Dependencies and compatibility

- Depends on battle script access to the player's collections and unit controller, and on the
  ability and phase rows existing in the current game's tables.

## Provenance

Project runtime observation (human tester, several numbered attempts with battle logs and a tooltip
screenshot), project battle-script and DB source, vanilla ability rows inspected as payload
precedent. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`lua-plain-string-find-engine-corruption`](lua-plain-string-find-engine-corruption.md) — the
  scripting rule this route depends on avoiding.
- [`passive-ability-activation-gating`](passive-ability-activation-gating.md) — why the native gate
  cannot express a repeating cadence.
