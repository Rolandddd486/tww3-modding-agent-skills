# Forcing a faction into vassalage, then confirming it with a real dilemma

- **id**: `forced-vassal-with-narrative-confirmation`
- **Observable behaviour**: when a condition is met, a surviving target faction becomes the player's
  vassal; a real two-option dilemma then acknowledges it, and neither option repeats the vassalage or
  any reward; follow-up events either proceed on their own or explicitly wait for that
  acknowledgement.
- **Authority state**: `active`

## Components

### A. Forced vassalage with a non-blocking narrative dilemma

- **status**: `runtime_verified`
- **verified targets**: one target faction
- **observation**: the target became the player's vassal; the dilemma appeared; neither choice
  repeated anything; an unrelated follow-up dilemma still appeared on the next turn without waiting.
  Producer: human tester.
- **validation date**: 2026-08-22
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Acknowledgement-gated continuation

- **status**: `runtime_verified` for one target
- **observation**: a hero choice, then vassalage, then a confirming dilemma, then a reinforcement
  dilemma — in that order — with each step shown once. Producer: human tester.
- **validation date**: 2026-08-22
- **not promoted**: twelve registered targets share the same route statically; the runtime result was
  not extended to each.

## Causal chain

```text
[runtime] authoritative completion -> a pending flag
[runtime]   -> drain at safe points after the event and UI stack (several triggers,
               idempotent)
[runtime]   -> target alive check (a destroyed target is skipped, never revived)
[runtime]   -> cm:force_diplomacy (vassal allowed) + cm:force_make_vassal
[runtime]   -> verify the target is in the PLAYER's vassal list
[runtime]   -> write resolved BEFORE any feedback
[runtime]   -> trigger the narrative dilemma once
[runtime]   -> either choice acknowledges identically
[runtime] non-blocking: independent routes read resolved and proceed
[runtime] ordered: the choice writes acknowledged and re-enters one idempotent
          consumer, which then offers the next step
```

## Mandatory companions

- Success means the exact target is in the player's vassal list; the target's own vassal flag does
  not show who its master is.
- Resolved is written before feedback: the dilemma is presentation, never the authority for the
  vassalage.
- When a gate on acknowledgement is required, it gates only what follows, through persisted offered
  and acknowledged flags and an idempotent consumer.
- Several drain triggers; once one succeeds, the others skip.

## Parameterizable dimensions

- The target faction, the dilemma keys and text, the safe triggers, and whether continuation is
  non-blocking or acknowledgement-gated.

## Applicability boundary

- One faction pair in single-player; the target is alive when drained.

## Not shown by this evidence (does not block reuse)

- Several masters, forced peace, revival, or territory transfer.
- Other faction pairs without their own check of cross-race diplomacy, war cleanup and the destroyed
  path.

## Negative knowledge

1. **Attempt**: drain with a single same-turn deferred callback.
   **Observed**: the log showed it scheduled, but the body never ran.
   **Bounded conclusion**: use several idempotent triggers, including turn start and load.
2. **Attempt**: use a message event instead of a dilemma.
   **Observed**: mechanically fine, but only an event-feed entry, not the required dilemma experience;
   kept as an error fallback.
3. **Attempt**: treat the target's own vassal flag as success.
   **Bounded conclusion**: it may be someone else's vassal; check the player's list.
4. **Attempt**: let two owners grant the follow-up steps.
   **Observed**: order inverted or steps repeated.
   **Bounded conclusion**: one consumer owns the sequence.

## Acceptance test for a new target

- The target appears in the player's vassal list.
- The dilemma appears once and neither choice repeats gameplay.
- Continuation follows the declared mode.
- Reloading inside the pending window recovers; after resolution nothing repeats.

## Dependencies and compatibility

- None beyond the diplomacy calls and dilemma data named.

## Provenance

Project runtime observation (human tester), project script and dilemma source, project research note.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
