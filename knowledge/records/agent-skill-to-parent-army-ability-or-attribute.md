# Agent skill grants an ability or attribute to the agent's parent army

- **id**: `agent-skill-to-parent-army-ability-or-attribute`
- **Observable behaviour**: when a campaign agent (hero) owns a particular skill, the units in the
  army that agent is embedded in gain a named unit ability or unit attribute in battle.
- **Authority state**: `active`

## Components

### A. Ability branch

- **status**: `runtime_verified`
- **verified targets**: one hero whose hidden auto-acquired skill granted a named frenzy-type unit
  ability to her parent army
- **observation**: units in that hero's parent army had the ability in battle. Producer: human
  tester.
- **validation date**: 2026-07-26
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Attribute branch

- **status**: `runtime_verified`
- **verified targets**: one hero whose hidden auto-acquired skill granted a named stamina-type unit
  attribute to her parent army
- **observation**: units in that hero's parent army had the attribute in battle. Producer: human
  tester.
- **validation date**: 2026-07-26
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

The two branches share the skill-effect attachment, the delivery scope and the observation boundary,
but their consumers are effect-kind-specific and are **not** interchangeable.

## Causal chain

```text
[static]  hero skill (here: hidden, auto-acquired) 
[static]    -> character_skill_level_to_effects junction
[runtime]   -> effect with a DIRECT consumer of the matching kind
                 ability branch:   wh3_dlc27_effect_ability_enable_frenzy_all
                                     -> direct unit-ability consumer -> wh_main_unit_passive_frenzy
                 attribute branch: wh2_dlc10_effect_attribute_enable_perfect_vigour
                                     -> direct unit-attribute consumer
[runtime]   @ scope agent_to_parent_army_own
[runtime]   -> units in the owning agent's parent army receive the ability/attribute
```

The direct consumer is the edge the runtime A/B isolated: a wrapper-style route through a unit-set
did not deliver, and replacing it with the direct consumer repaired the behaviour.

## Mandatory companions

- The direct consumer appropriate to the effect kind. An effect definition plus a skill junction does
  not establish delivery.
- The `agent_to_parent_army_own` scope for these exact routes.
- An independently closed skill-acquisition route (owned elsewhere); this record assumes the agent
  actually has the skill.

## Parameterizable dimensions

- The target agent and the source skill, once their own binding and acquisition are established.

## Applicability boundary

- Unit abilities and unit attributes that already exist as consumable game content.
- The agent must be embedded in the army under test.
- Verified on two agents, one per branch, by battle observation.

## Explicitly not authorized

- Numerical stat effects, army abilities, auras, scripted bundles, faction-wide effects, unit-set
  filtered delivery or any other scope — each is a material delta.
- Crossing branches (using the ability consumer for an attribute, or the reverse), or introducing a
  new effect/consumer pair, without new investigation.
- Persistence behaviour when the agent leaves, joins, is wounded or recovers; stacking with other
  sources. None was tested.
- Treating skill tooltip text or the presence of data rows as evidence of delivery.

## Negative knowledge

1. **Attempt**: deliver the ability through a unit-set wrapper route instead of the direct consumer.
   **Observed**: the expected ability was not delivered in battle; switching to the direct unit-ability
   consumer repaired it.
   **Bounded conclusion**: for this ability, the direct consumer is required; do not reintroduce the
   wrapper without new causal evidence.
   **Does not prove**: that unit-set routes are invalid for other effect kinds or purposes.
2. **Attempt**: accept tooltip or row presence as confirmation.
   **Observed**: neither shows whether battle units received the ability or attribute.
   **Bounded conclusion**: acceptance requires battle observation.

## Acceptance test for a new target

- The agent owns or acquires the intended source skill.
- Units in that agent's parent army have the exact ability/attribute **in battle**.
- A relevant non-target army or context does not have it.
- If the request includes embed/removal, save/load, wound/recovery or stacking, each is tested
  separately.

## Dependencies and compatibility

- The named effects belong to specific DLC content in the original evidence; verify the effect and
  its consumer exist in the target installation.

## Provenance

Project runtime observation (human tester), project design authority and implementation report,
current schema/readback inspection of the effect and consumer rows. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Note on identifiers

The effect and ability keys above are reproduced from the source record because they are causal. They
were not re-verified against a current installation during migration; confirm they still exist and
still carry a direct consumer of the matching kind before reuse.
