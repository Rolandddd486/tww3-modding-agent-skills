# Passive ability activation gating and re-arm

- **id**: `passive-ability-activation-gating`
- **Observable behaviour**: a passive unit ability turns itself on and off during battle according to
  a battle condition — below a health threshold, while in melee, after a kill count — and the
  ability's tooltip shows that condition as a generated line.
- **Authority state**: `active`
- **Primary value**: the semantics of the gate, and the bounded negative conclusion that one common
  design is not natively expressible.

## Components

### A. Auto-deactivate flags are suppression conditions, not triggers

- **status**: `static_only` — read from the shipped game data and its own scripts, not from a runtime
  observation this record owns. It is stronger than an untested mod construction and weaker than a
  runtime PASS; the vocabulary here has no separate value for it (see the migration manifest).
- **verified targets**: the game's own passive abilities that carry these flags
- **observation**: a flag suppresses the ability while it is TRUE and lets it act when it goes FALSE.
  The player-facing green activation line is generated from the flag's inverse description, so the
  condition and the stat lines must never be hand-written into the tooltip. Producer: inspection of
  the current shipped game data, recovered from a full export and re-checked against the installed
  data pack.
- **validation date**: 2026-09-22
- **baseline**: the game data installed at that date, cross-checked against a slightly newer full
  export; no game build identifier was recorded.

### B. The re-arm rule

- **status**: `static_only` (same basis as component A)
- **observation**: a passive re-arms if and only if its deactivate condition is **non-monotonic**;
  the recharge time then spaces the repeats. Every shipped example with a non-monotonic flag
  (health above a threshold, moving, out of melee) repeats, while every shipped example with a
  monotonic kill-count flag either stays on permanently or is a deliberate one-shot. The game ships
  no row combining a monotonic gate with a finite active time and unlimited uses.

### C. "One activation per new N kills" is not natively expressible

- **status**: `static_only` (negative conclusion, same basis)
- **observation**: kill counts never decrease, so a kill gate is one-way; ability phases run once and
  stop or rest in a final unlimited phase; and the intensity setting that scales with kills is
  continuous scaling, never a discrete re-trigger. The only shipped shapes are "permanent after N
  kills" and "one timed burst at N kills". What a monotonic gate does with a finite active time and
  unlimited uses is unknown — the game ships no such row and it was never tested.

### D-hist. Earlier explanation of the battle-script silence

- **evidence status**: `static_only` — an inference drawn from runtime logs, never isolated by a test
  of its own
- **authority state**: `superseded`
- **superseded_by**: [`lua-plain-string-find-engine-corruption`](lua-plain-string-find-engine-corruption.md)
- **why**: while a scripted repeat cadence was being investigated, the silence of every battle timer
  was attributed in turn to an ability query, to the timer manager and to enumeration inside a timer
  tick. A later run isolated a single scripting call as the trigger, including outside any timer
  context, and the source withdrew all three suspicions. They are kept here so the same subsystems
  are not suspected again; the successor is a **different record**, not a better component of this
  one.

### E. Current build data

- **status**: `static_only`
- **observation**: on the current build the three kill-count flags are still valid deactivate flags,
  the kill-count thresholds are unchanged from the values the source recorded, the other flags named
  here still exist, and the vanilla rebirth passive is still gated by its above-10 %-health flag. This
  refreshes the data basis of components A–C; it adds no runtime observation.
- **validation date**: 2026-09-28
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[static] unit_special_abilities.passive = true
[static]   + special_ability_to_auto_deactivate_flags (deactivate_flag, ability)
[static]       -> deactivate_flag references the invalid-usage flag table
[static]   + num_uses / active_time / recharge_time on the ability
[static]   + phase junctions (ordered) -> ability phases -> attribute or stat effects
[static] the engine suppresses the ability while the flag is TRUE
[static] the engine generates the activation line from the flag's inverse description
[static] the ordered phases run once and stop, or rest in a final unlimited phase
```

## Mandatory companions

- Never hand-write the activation condition or the stat lines into the tooltip: the engine generates
  both from the flag and from the phase's stat effects.
- Kill-count thresholds are global game key-values. Changing them edits shipped data for every user
  of it, which is out of scope for a mod that means to stay compatible.
- If a design needs a repeating cadence on a monotonic condition, it needs script assistance; no
  combination of these rows expresses it.

## Parameterizable dimensions

- The flag, the phases and their effects, the active and recharge times, and the uses count — within
  the shapes the shipped data demonstrates.

## Applicability boundary

- Battle passive abilities. This record owns the semantics only; any mod target using them has its
  own runtime acceptance.

## Not shown by this evidence (does not block reuse)

- Any runtime claim about a mod ability built from these rows: component A is not a runtime PASS.
- The untested combination in component C.
- Active abilities, army abilities, spells and campaign effects.

## Negative knowledge

1. **Attempt**: treat an auto-deactivate flag as a trigger.
   **Observed**: it is a continuously evaluated suppression condition; the ability acts when the flag
   is false.
   **Bounded conclusion**: read the flag's inverse description to know what the player will see.
2. **Attempt**: express "fire once per new N kills" with a monotonic kill gate plus a finite active
   time and unlimited uses.
   **Observed**: the game ships no such row; kill gates are one-way and phases do not loop.
   **Bounded conclusion**: not natively expressible; script assistance is required.
   **Does not prove**: what the engine would do with such a row — that is unknown, not disproven.
3. **Attempt (diagnosis, withdrawn)**: see component D-hist.

## Acceptance test for a new target

- The ability is suppressed and released at the intended condition, observed in battle.
- The generated activation line reads as intended for the chosen flag.
- If repetition is required, observe more than one activation in one battle; the shipped shapes make
  a single activation the default outcome.

## Dependencies and compatibility

- Reads current shipped game tables; flag availability and key-value thresholds are game-version
  dependent.

## Provenance

Inspection of the current shipped game data and the game's own scripts, plus the project's own
runtime investigation logs for the withdrawn component. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`scripted-battle-milestone-friendly-buff`](scripted-battle-milestone-friendly-buff.md) — the
  scripted route taken once the native cadence proved impossible.
- [`lua-plain-string-find-engine-corruption`](lua-plain-string-find-engine-corruption.md) — the
  successor to component D-hist.
