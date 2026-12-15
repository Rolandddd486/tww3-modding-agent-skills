# Skill, technology and ability presentation: static findings

- **id**: `skill-and-technology-presentation-candidate`
- **Observable behaviour**: *(not established)* — a candidate that reworks skill/technology
  description text and icon presentation was assembled and statically checked, but never observed in
  a running game.
- **Authority state**: `active`
- **Use**: current static evidence about where presentation comes from. **Not reuse authority for
  runtime appearance.**

## Components

### A. Presentation candidate (text and icons)

- **status**: `static_only`
- **verified targets**: none
- **observation**: none in game. The candidate changed 174 description keys (including both language
  providers), 34 base skill icons, 9 level-icon overrides and 6 ability icons, supplied six missing
  visible effect descriptions, and passed structural diagnostics and a packed readback comparison
  against source.
- **validation date**: assembled 2026-09-09; no runtime date
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Icon-size observations from current game assets

- **status**: `static_only`
- **observation**: inspected current vanilla assets showed a 59×59 battle ability icon, a 38×38
  passive battle icon, a 72×72 campaign skill icon, and a 28×28 icon frame already supplied by a
  vanilla unit-information layout around its ability icon. The size mismatch is what motivated the
  candidate; whether the frame composition renders as intended was never observed.

### C. Skill icon override path

- **status**: `static_only`
- **observation**: `character_skill_level_details.image_path` can override the base skill image, so a
  base-image change alone may not be what the game displays.

### D. Effect description ownership for an ability granted by a skill

- **status**: `static_only` for the description placement; the underlying delivery is owned elsewhere
- **observation**: the campaign effect had no `effects_description_<effect>` entry. The source
  concludes the text belongs on the real existing consumer effect, not in the skill's flavour text
  and not on a dummy effect or a second ability, and that both language providers must agree.

## Causal chain

```text
[static]  character subtype -> node set -> node -> skill
[static]    -> effect with an agent_to_parent_army_own scope
[static]    -> a REAL effect_bonus_value_unit_ability_junctions(enable) consumer
[static]    -> the unit passive ability -> its phase
[static]  the visible campaign line requires effects_description_<effect> in every language provider
[static]  character_skill_level_details.image_path can override the skill's base image
```

Everything here is static. The underlying parent-army delivery mechanism has its own owner:
[`agent-skill-to-parent-army-ability-or-attribute`](agent-skill-to-parent-army-ability-or-attribute.md).

## Mandatory companions

- Build inputs must include every language provider directory, not just the primary one; checking only
  one misses the actual strategic-technology text.
- Existing generators remain the owners of generated text and icon rows.

## Parameterizable dimensions

- Text content and icon assets, within the presentation contract the source project adopted.

## Applicability boundary

- Static structure only, in the source project's data at one point in time.

## Not shown by this evidence (does not block reuse)

- Any claim that a tooltip, icon frame or ability classification renders correctly. Nothing here was
  observed in game.
- Treating a file's existence or its pixel dimensions as proof of what the renderer does.
- Treating the ability's type label as a behaviour change: the source kept the underlying values
  identical and changed only the classification used for presentation.

## Negative knowledge

1. **Attempt**: check only the primary language provider directory when auditing localisation.
   **Observed**: it misses the actual strategic technology text, which lives in a second provider.
   **Bounded conclusion**: audit every provider that the build consumes.
2. **Attempt**: change a skill's base icon and expect the change to appear.
   **Observed (static)**: a level-details image path can override it.

## Acceptance test before this becomes reusable

- Observe, in game: the skill row's hover text, the effect description line on the real consumer, the
  ability's classification in its panel, and the small icon frame composition.
- Only then can any of these components move beyond `static_only`.

## Dependencies and compatibility

- Icon paths and sizes come from current game assets and change with the game version.

## Provenance

Project source and generated data, structural diagnostics and packed readback comparison, inspection
of current game assets through the project's tooling. No runtime evidence. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`agent-skill-to-parent-army-ability-or-attribute`](agent-skill-to-parent-army-ability-or-attribute.md) — owns the delivery mechanism whose description placement is discussed here.
