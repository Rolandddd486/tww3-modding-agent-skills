# One custom Lord Effect line on the campaign-select screen

- **id**: `campaign-select-isolated-lord-effect`
- **Observable behaviour**: the campaign-select screen shows one custom Lord Effect line for a faction's
  leader, without changing any real campaign skill or gameplay.
- **Authority state**: `active`

## Components

### A. A dedicated front-end dummy subtype carrying one display-only skill

- **status**: `runtime_verified`
- **verified targets**: one faction leader on the standard campaign-select screen, inside a
  third-party front-end context
- **observation**: the user confirmed the corrected candidate showed the intended line. Producer: human
  tester.
- **validation date**: not stated in the source; its evidence folder is dated 2026-09-04
- **baseline**: game build `unknown — the source did not state one`; observed with a third-party
  front-end mod installed, whose front-end dummy subtype definition this route follows

### B. A hidden node added to the leader's real, shared set

- **status**: `runtime_rejected`
- **observation**: the displayed Lord Effects did not change; the screen instead matched a vanilla
  innate skill's values. This disproves the candidate but does not establish how the engine selects
  skills for this list.

## Causal chain

```text
[static]  frontend_faction_leaders.agent_subtype_record = a mod front-end dummy subtype
[static]    -> character_skill_node_sets.agent_subtype_key -> a dedicated node set
[static]    -> character_skill_node_set_items -> one hidden node (faction-gated)
[static]    -> one background skill
[static]    -> character_skill_level_to_effects_junctions: level 1, general_to_force_own,
               value 1 -> a mod effect with NO gameplay consumer + its description text
[runtime] FrontendFactionLeaderRecordContext.SkillEffectList, sorted by priority
[runtime]   -> the campaign-select screen shows the line
```

## Mandatory companions

- A dedicated dummy subtype with no campaign creation, recruitment permission or start-position
  registration; the real leader and its campaign scripts stay independent.
- The same dummy also owns the faction-effect bundle through the starting-general effects row; keep
  that companion binding.
- The effect has no gameplay consumer.

## Parameterizable dimensions

- Leader, subtype, set, node, skill, effect and text keys, preserving every relationship and the
  isolation.

## Applicability boundary

- One leader on the standard campaign-select screen, in the observed front-end context.
- The accepted construction's field values are sufficient, not shown to be necessary.

## Not shown by this evidence (does not block reuse)

- Real campaign skills, arbitrary effect aggregation, faction intro, help or tours.
- Changing global vanilla skills or campaign gameplay to fix this display.

## Negative knowledge

1. **Attempt**: add a hidden background node to the real leader's shared node set.
   **Observed**: no change; the screen matched a vanilla innate skill (component B).
   **Bounded conclusion**: use an isolated dummy subtype.
   **Does not prove**: the engine's selection algorithm or start-position skill ownership.

## Acceptance test for a new target

- The intended line appears for the intended leader only.
- No real campaign skill or stat changes.

## Dependencies and compatibility

- Observed with a third-party front-end mod installed; not tested without it.

## Provenance

Project runtime observation (human tester), project DB and text source, read-only inspection of the
third-party front-end dummy definition. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`frontend-campaign-select-faction-effects`](frontend-campaign-select-faction-effects.md) — the
  faction description and effects on the same screen, owned by the same dummy.
- [`campaign-select-card-images`](campaign-select-card-images.md) — the card images on the same screen.
- [`campaign-select-starting-unit-preview`](campaign-select-starting-unit-preview.md) — the starting
  unit cards on the same screen.
