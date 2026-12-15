# Character immortality: allocated skill versus engine authority

- **id**: `character-immortality-ui-and-authority-layers`
- **Observable behaviour**: a character is immortal in gameplay **and** the skill panel shows that
  immortality, without a dead duplicate node.
- **Authority state**: `active`

## Components

### A. Two-layer immortality

- **status**: `runtime_verified`
- **verified targets**: one persistent faction leader character
- **observation**: the user confirmed the immortality presentation in game alongside the character's
  other verified features. Producer: human tester.
- **validation date**: 2026-08-31
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  presentation layer: a vanilla immortality skill
          (wh2_main_skill_all_immortality_lord) reached through a hidden,
          faction-gated node so that it is actually allocated
[runtime] authority layer: cm:set_character_immortality(<character>, true),
          reconciled separately
[static]  the inherited visible generic immortality node in that node set is disabled,
          so no dead duplicate remains
```

## Mandatory companions

- Both layers. The allocated skill is presentation; the scripted call is gameplay authority. They are
  separate responsibilities and one does not imply the other.
- The duplicate inherited node must be handled, or the panel shows an unusable second entry.

## Parameterizable dimensions

- The target character and the gating used to reach the hidden node.

## Applicability boundary

- One character on a shared subtype's node set, single-player.

## Not shown by this evidence (does not block reuse)

- Assuming the skill alone makes a character immortal, or that the scripted call alone displays
  anything.
- Wound, death, recovery or respawn behaviour: not tested here.
- Removing immortality later.

## Negative knowledge

1. **Attempt (boundary)**: treat the allocated immortality skill as the gameplay mechanism.
   **Bounded conclusion**: the source keeps engine immortality and its UI skill as separate
   responsibilities; nothing here shows the skill alone is authoritative.

## Acceptance test for a new target

- The character survives a lethal outcome as immortality intends (gameplay layer).
- The skill panel shows immortality once, with no dead duplicate node.

## Dependencies and compatibility

- Requires the scripted immortality API and the vanilla immortality skill to exist in the target
  version.

## Provenance

Project runtime observation (human tester), project script and data source. Split from a
multi-mechanism source record; see
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`character-native-trait-grant`](character-native-trait-grant.md) — same historical source: the same character's native trait route.
- [`faction-scoped-skill-node-substitution`](faction-scoped-skill-node-substitution.md) — same historical source, and the hidden node used here lives in that node set.
