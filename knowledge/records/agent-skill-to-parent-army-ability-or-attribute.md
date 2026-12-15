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

### C. Source check on the current build

- **status**: `static_only`
- **observation**: on the current build both consumer chains are present exactly as recorded — the
  frenzy effect's unit-set ability wrapper row (`enable`) leading to `all_units` and
  `wh_main_unit_passive_frenzy`, still with **no** direct unit-ability consumer for that effect, and the
  stamina effect's direct attribute consumer. The parent-army scope exists. Not observed at runtime on
  this build.
- **validation date**: 2026-09-28
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[static]  hero skill (here: hidden, auto-acquired)
[static]    -> character_skill_level_to_effects junction  @ agent_to_parent_army_own
[runtime]   -> effect joined to ITS OWN consumer chain, which differs per branch:
                 ability branch:   wh3_dlc27_effect_ability_enable_frenzy_all
                                     -> effect_bonus_value_unit_set_unit_ability_junctions
                                     -> wh3_dlc27_ability_enable_frenzy_all_units
                                     -> unit_set_unit_ability_junctions
                                     -> unit set -> wh_main_unit_passive_frenzy
                 attribute branch: wh2_dlc10_effect_attribute_enable_perfect_vigour
                                     -> effect_bonus_value_unit_attribute_junctions
                                     -> the attribute
[runtime]   -> units in the owning agent's parent army receive the ability/attribute
```

Every row in both consumer chains is a game-shipped row; the mod owns only the hidden skill and its
skill-to-effect junction. The two chains are **not** the same shape: the verified ability branch runs
through the game's own unit-set ability wrapper, and the verified attribute branch through a direct
consumer. No direct unit-ability consumer exists for this frenzy effect, in the shipped data or in
the mod.

## Mandatory companions

- The branch's own complete consumer chain, preserved exactly. An effect definition plus a skill
  junction does not establish delivery, and the two branches' chains are not interchangeable.
- The `agent_to_parent_army_own` scope for these exact routes.
- An independently closed skill-acquisition route (owned elsewhere); this record assumes the agent
  actually has the skill.

## Parameterizable dimensions

- The target agent and the source skill, once their own binding and acquisition are established.

## Applicability boundary

- Unit abilities and unit attributes that already exist as consumable game content.
- The agent must be embedded in the army under test.
- Verified on two agents, one per branch, by battle observation.

## Not shown by this evidence (does not block reuse)

- Numerical stat effects, army abilities, auras, scripted bundles, faction-wide effects, a different
  unit set, a mod-authored wrapper pair, or any other scope — each is a material delta.
- Crossing branches (using the ability consumer for an attribute, or the reverse), or introducing a
  new effect/consumer pair, without new investigation.
- Persistence behaviour when the agent leaves, joins, is wounded or recovers; stacking with other
  sources. None was tested.
- Treating skill tooltip text or the presence of data rows as evidence of delivery.

## Negative knowledge

1. **Attempt**: deliver the ability through a **mod-authored** unit-set ability/junction pair.
   **Observed**: an earlier attempt in the source project did not deliver; the exact rows were not
   preserved.
   **Bounded conclusion**: treat a mod-authored wrapper pair as unproven — neither disproven as a
   mechanism nor validated. The game's own wrapper rows are what the verified ability branch uses.
   **Does not prove**: that unit-set routes fail; the passing route is itself a unit-set wrapper.
   A mod-authored unit-set pair later passed in another context — a bundle on a set-piece army
   ([unit-set-ability-swap-by-effect](unit-set-ability-swap-by-effect.md)). This failure stays
   unexplained for its own context.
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

- **Other payloads**: to give units a different ability, attribute or on-hit state, see the
  [unit payload delivery pattern](../patterns/unit-payload-delivery.md). It does not widen this
  record's evidence.
- The named effects belong to specific DLC content in the original evidence; verify the effect and
  its consumer exist in the target installation.

## Provenance

Project runtime observation (human tester), project design authority and implementation report,
current schema/readback inspection of the effect and consumer rows. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Note on identifiers

The effect and ability keys above are reproduced from the source record because they are causal. They
were not re-verified against a current installation during migration; confirm they still exist and
still carry that branch's own consumer chain before reuse.

## Correction

Until the source withdrew it on 2026-09-21, this record's evidence stated that the ability branch's
unit-set wrapper route had *failed* and that a direct unit-ability consumer had repaired it. Both
statements are withdrawn at the source: the route that passed in battle **is** the game's unit-set
wrapper. The claim reached this library because the record was migrated from a baseline that predated
the withdrawal; it was corrected here against the later frozen baseline. The runtime evidence — two
heroes, one battle observation each, 2026-07-26 — is unchanged.

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).
- [`technology-research-to-visible-character-trait`](technology-research-to-visible-character-trait.md) — the route that replaced hidden carrier skills for one project's exclusive technologies.
