# Extra lines on an ability tooltip come from junction rows, not phase columns

- **id**: `ability-tooltip-additional-effect-lines`
- **Observable behaviour**: a battle ability's tooltip shows extra descriptive lines — such as
  "resurrects fallen models" — because the ability links to additional UI-effect records, not because
  a phase column is set; and a multi-phase ability's tooltip shows the combined duration of phases
  that really run in sequence.
- **Authority state**: `active`

## Components

### A. A resurrection line needs the additional-UI-effect junction

- **status**: `runtime_verified` for the tooltip line
- **verified targets**: one custom ability with a resurrecting phase
- **observation**: with `resurrect = true` on the phase and no UI rows, the engine drew the heal, stat
  and condition lines but no resurrection line. After two ability-level rows linking to the vanilla
  resurrection UI effects were added, the resurrection lines appeared. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Whether dead models actually revive

- **status**: `runtime_pending`
- **observation**: not separately reported. The missing line was a presentation gap; its presence
  proves presentation only.

### C. Phases run in sequence and the tooltip shows the total

- **status**: `runtime_verified`
- **verified targets**: the same ability, two phases (20 s then 1 s)
- **observation**: the ability ran phase 1 and then phase 2; the tooltip showed 21 s in total, and the
  second phase applied its effect at the 21st second. An earlier guess that the second phase might
  never run was withdrawn at the source. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### D. Where the resurrection lines come from in vanilla

- **status**: `static_only` — read from the shipped game data
- **observation**: every vanilla ability that shows a resurrection line uses a resurrecting phase and
  links, at ability level, to one of two vanilla resurrection UI effects; the phase-level UI-effect
  table has no resurrection rows.

## Causal chain

```text
[runtime] unit_abilities_to_additional_ui_effects_juncs (ability-level)
[runtime]   -> unit_abilities_additional_ui_effects (key, sort order, effect state)
[runtime]   -> its localised text
[runtime]   -> an extra line on the ability tooltip
[static]  the phase's resurrect column changes mechanics (excess healing can
          revive models), not the tooltip
```

## Mandatory companions

- Tooltip lines that describe what a phase does are authored as additional-UI-effect junctions; the
  phase's own columns do not generate them.
- Displayed numbers should be derived from the payload rows, so text and mechanics cannot drift.

## Parameterizable dimensions

- Which UI-effect records are linked, their order and state, and their text.

## Applicability boundary

- Battle ability tooltips; one custom ability observed.

## Not shown by this evidence (does not block reuse)

- Any claim that models actually revive (component B).
- Treating a tooltip line as evidence of a mechanic.

## Negative knowledge

1. **Attempt**: expect a resurrecting phase to produce its own tooltip line.
   **Observed**: no line appeared until the junction rows were added (component A).
   **Bounded conclusion**: absence of the line is a presentation gap, not proof resurrection is
   missing.

## Acceptance test for a new target

- The intended lines appear on the tooltip in the intended order.
- The mechanic the line describes is observed separately in battle.

## Dependencies and compatibility

- Links to vanilla UI-effect records; their keys must still exist in the current game.

## Provenance

Project runtime observation (human tester), project DB source, inspection of vanilla ability-level
and phase-level UI-effect rows. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`scripted-battle-milestone-friendly-buff`](scripted-battle-milestone-friendly-buff.md) — uses the
  same junction to describe a hidden payload on a visible shell.
- [`skill-and-technology-presentation-candidate`](skill-and-technology-presentation-candidate.md) —
  skill and technology text, the neighbouring presentation layer.
