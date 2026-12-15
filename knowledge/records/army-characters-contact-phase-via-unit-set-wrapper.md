# A contact effect for the lords and heroes of one army

- **id**: `army-characters-contact-phase-via-unit-set-wrapper`
- **Observable behaviour**: after a skill (here, granted by a technology) is gained, every lord and
  hero in one character's army — that character included — applies a vanilla contact effect with its
  attacks, while ordinary units and other armies do not.
- **Authority state**: `active`

## Components

### A. Mod-owned unit-set phase junction over a vanilla contact phase

- **status**: `runtime_verified`
- **verified targets**: one character's army, one vanilla contact phase, the vanilla `characters`
  unit set
- **observation**: the user confirmed the whole route correct. Producer: human tester.
- **validation date**: 2026-09-24
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. The same shape with a mod-owned unit set and a different contact phase

- **status**: `static_only`
- **observation**: the source uses the same wrapper shape for a second contact phase over a mod-owned
  unit set, with no separate runtime record.

## Causal chain

```text
[runtime] the character gains the skill (here: a technology's hidden carrier skill)
[static]  character_skill_level_to_effects_junctions -> a mod effect, level 1,
          scope agent_to_parent_army_own, value 1
[static]  effects: battle category
[static]  effect_bonus_value_unit_set_special_ability_phase_junctions
          (bonus_value_id active) -> a MOD-OWNED junction key
[static]  unit_set_special_ability_phase_junctions: that key = a vanilla contact
          phase + the vanilla unit set `characters`
[runtime] lords and heroes in that army apply the contact effect; others do not
```

## Mandatory companions

- `bonus_value_id active` and a mod-owned phase-junction key; vanilla wrapper rows are never edited.
- The vanilla `characters` unit set targets lords and heroes by caste; no mod unit set is needed for
  that.

## Parameterizable dimensions

- The source skill and the effect key. Changing the contact phase or the unit set changes the target
  and needs its own acceptance.

## Applicability boundary

- Single-player battle, one army, one contact phase, the characters unit set.

## Not shown by this evidence (does not block reuse)

- Other phases, unit sets, scopes or lifecycles.
- Any claim about a mod-authored **ability** wrapper pair: this record's junction table is the
  special-ability *phase* junction, not the unit-ability junction.

## Negative knowledge

- None recorded at the source for this route.

## Acceptance test for a new target

- Every lord and hero in the army applies the effect in battle.
- Ordinary units in the same army and units in other armies do not.

## Dependencies and compatibility

- **Other payloads**: to give units a different ability, attribute or on-hit state, see the
  [unit payload delivery pattern](../patterns/unit-payload-delivery.md). It does not widen this
  record's evidence.
- Depends on the vanilla contact phase and the vanilla `characters` unit set as shipped.

## Provenance

Project runtime observation (human tester), project DB and script source. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`agent-skill-to-parent-army-ability-or-attribute`](agent-skill-to-parent-army-ability-or-attribute.md)
  — the ability/attribute counterpart of this delivery.
- [`technology-carrier-skill-conditional-army-attribute`](technology-carrier-skill-conditional-army-attribute.md)
  — the technology carrier route this record reuses.
