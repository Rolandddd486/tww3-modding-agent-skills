# Technology grants a conditional attribute to a character's army

- **id**: `technology-carrier-skill-conditional-army-attribute`
- **Observable behaviour**: after a faction researches a technology, the units in one character's
  army gain a unit attribute only while an engine condition holds — here, while their health is above
  a threshold — and lose it when the condition stops holding; before the research, nothing happens.
- **Authority state**: `active`

## Components

### A. Technology → hidden carrier skill → direct ability consumer → conditional phase

- **status**: `runtime_verified`
- **verified targets**: one character's army, one attribute (`cannot_die`), one health-threshold flag
- **observation**: the user confirmed that before research the army had no effect from it; after
  research the army's units had the attribute while above the health threshold and lost it below.
  The research gate and the fact that completing research is what grants it held in the same run.
  Producer: human tester.
- **validation date**: 2026-09-21
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Persistence when the character leaves, changes hands or is wounded; stacking

- **status**: `runtime_pending`
- **observation**: none; the source explicitly marks both unobserved.

## Causal chain

```text
[runtime] technology researched -> faction:has_technology(tech) == true
[runtime]   -> cm:add_skill(character, carrier_skill, true, true)   (hidden carrier)
[static]  carrier node: points_on_creation 0, visible_in_ui false, present in BOTH
          character_skill_nodes and character_skill_node_set_items
[static]  character_skill_level_to_effects_junctions @ agent_to_parent_army_own
[static]    -> an effect of battle category
[static]    -> effect_bonus_value_unit_ability_junctions (enable)   -- DIRECT consumer
[static]    -> unit ability (requires_effect_enabling false, passive source type)
[static]    -> special ability (passive, buff_self)
[static]    -> special_ability_to_auto_deactivate_flags: an existing health flag
[static]    -> one phase (target self, unlimited duration, positive)
[static]    -> phase attribute effect: the attribute
[runtime] units in the character's army have the attribute while the condition holds
```

Only the end-to-end behaviour and the research gate were observed; the individual table edges were
not isolated one by one.

## Mandatory companions

- The carrier skill is granted **only** by script after the research check. Any points on creation
  would break "research is what grants it".
- The carrier needs both a node row and a node-set membership row. Without the node row the grant
  call silently did nothing on another character.
- The condition flag must be an existing value of the auto-deactivate flag enumeration; thresholds
  cannot be invented.
- The attribute must exist in the attribute table.
- The effect scope stays `agent_to_parent_army_own`.

## Parameterizable dimensions

- The character, the technology, the attribute, and the health flag — within the existing flag
  values.

## Applicability boundary

- Single-player campaign, one character's army, one attribute behind one health condition.

## Not shown by this evidence (does not block reuse)

- Unit-set filtered delivery, numerical stat effects, multi-phase abilities, enemy auras, and
  non-health condition flags.
- Persistence and stacking (component B).
- Treating this as the only consumer shape: the game's unit-set ability wrapper also delivers army
  abilities, and is not disproven by this record.

## Negative knowledge

1. **Attempt**: grant a carrier skill that has a node-set membership but no node row.
   **Observed**: the grant call silently had no effect.
   **Bounded conclusion**: a scripted skill grant needs a real node.
2. **Attempt (withdrawn at source)**: this record once listed the unit-set wrapper as a failed route.
   The source withdrew that on 2026-09-21; both consumer shapes work, and this record only has runtime
   authority for the direct one.

## Acceptance test for a new target

- Before research: the payload is absent from the army.
- After research: the payload is present while the condition holds.
- Crossing the condition in battle switches it on and off correctly.
- The character leaving the army, changing hands or being wounded is tested separately before it is
  claimed.

## Dependencies and compatibility

- **Other payloads**: to give units a different ability, attribute or on-hit state, see the
  [unit payload delivery pattern](../patterns/unit-payload-delivery.md). It does not widen this
  record's evidence.
- Three vanilla passives combine the same health flag with the same attribute, which shows the phase
  shape exists in the current data; they do not prove the technology delivery chain.

## Provenance

Project runtime observation (human tester), project DB and script source, schema-aware inspection of
the vanilla flag and attribute tables. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`agent-skill-to-parent-army-ability-or-attribute`](agent-skill-to-parent-army-ability-or-attribute.md)
  — the same parent-army scope with the game's own consumer chains, from an ordinary skill.
- [`army-characters-contact-phase-via-unit-set-wrapper`](army-characters-contact-phase-via-unit-set-wrapper.md)
  — the same carrier route delivering a contact phase to characters only.
- [`technology-research-to-visible-character-trait`](technology-research-to-visible-character-trait.md)
  — the route that later replaced hidden carrier skills for one project's technologies.
- [`passive-ability-activation-gating`](passive-ability-activation-gating.md) — what an auto-deactivate
  flag actually does.
