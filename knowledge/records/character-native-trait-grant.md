# Granting a character a visible native trait

- **id**: `character-native-trait-grant`
- **Observable behaviour**: a specific campaign character displays an exclusive native trait in the
  character panel, with its effects applied.
- **Authority state**: `active`

## Components

### A. Four-table trait definition plus scripted grant

- **status**: `runtime_verified`
- **verified targets**: one persistent faction leader character
- **observation**: the user confirmed the trait visible in game with its intended effects. Producer:
  human tester.
- **validation date**: 2026-08-31
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  trait_info
[static]  + character_traits
[static]  + character_trait_levels
[static]  + trait_level_effects
[runtime] + cm:force_add_trait_to_character_details(<character>, <trait>, ...)
[runtime]   -> the trait is visible on that character with its effects
[runtime] identity: the character is resolved through its persistent family-member CQI,
          reconciled on campaign initialization
```

## Mandatory companions

- All four data tables plus the scripted grant form **one** delivery chain. Removing background
  skills, or adding a localisation-only label, does not create a visible native trait.
- Identity must be resolved by the persistent family-member CQI. Faction or subtype alone is not
  sufficient for identity-sensitive script effects, because the subtype may be shared.

## Parameterizable dimensions

- The trait key, its levels and effects, and the target character — provided identity is resolved the
  same way.

## Applicability boundary

- One named starting character that exists in the campaign start data, in single-player.

## Not shown by this evidence (does not block reuse)

- Traits acquired through gameplay events rather than a scripted grant.
- Any claim about characters whose identity cannot be pinned to a persistent family-member CQI.
- Trait removal, replacement or level progression: not tested.

## Negative knowledge

1. **Attempt**: create the "native trait" impression by removing inherited background skills.
   **Observed**: no visible native trait appears.
   **Bounded conclusion**: the trait tables plus the grant are required; background-skill cleanup is
   cosmetic in this respect.

## Acceptance test for a new target

- The trait is visible on the intended character in the character panel.
- Its effects are present where they should apply.
- The character was identified by persistent identity, not by subtype alone — verify no other
  character of the same subtype received it.

## Dependencies and compatibility

- Requires the scripted trait-grant API in the target game version.

## Provenance

Project runtime observation (human tester), project script and data source. Split from a
multi-mechanism source record; see
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`character-immortality-ui-and-authority-layers`](character-immortality-ui-and-authority-layers.md) — same historical source: the same character also carried a two-layer immortality route.
- [`faction-scoped-skill-node-substitution`](faction-scoped-skill-node-substitution.md) — same historical source: that character's skill-tree branch substitution.
