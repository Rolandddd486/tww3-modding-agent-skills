# Replacing the ability behind a visible skill without breaking saves

- **id**: `replacing-a-visible-skills-ability-save-safely`
- **Observable behaviour**: a visible, purchasable skill that players may already have learned is
  changed to give a different battle ability, and saves that had learned it still show it learned,
  with its children unlocked.
- **Authority state**: `active`

## Components

### A. Repointing the visible node to a new skill key

- **status**: `runtime_rejected`
- **verified targets**: one visible node
- **observation**: an existing save showed the old investment as unlearned and the node's children
  locked. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Keep the shipped key; deliver and remove abilities through hidden skills

- **status**: `runtime_verified`, with a known presentation limitation
- **verified targets**: one visible skill on one character
- **observation**: in battle the character had the replacement ability and not the old one. The
  learn-time tooltip still shows the vanilla ability card, because the visible node keeps the vanilla
  skill key; the user accepted that in exchange for save safety. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[runtime] changing the skill key behind a visible, released node: existing saves show
            the investment as unlearned and the node's children locked
[static]  the source's reading: saves record learned skills by skill key
[static]  keep the shipped skill key on the visible node
[runtime] when that skill is learned: cm:add_skill(character, carrier, true, true)
            grants a hidden, zero-point carrier skill in the same node set, which
            enables the replacement ability
[runtime] a hidden auto-acquired skill carries a `disable` effect for the old ability
```

## Mandatory companions

- The carrier and the disabling skill live on hidden nodes in the character's own node set.
- The visible node's key never changes after release.

## Parameterizable dimensions

- The visible skill, the carrier skill, the replacement ability and the ability being removed.

## Applicability boundary

- One character, single-player, one replaced ability.

## Not shown by this evidence (does not block reuse)

- A matching learn-time tooltip: the tooltip still reflects the original skill key.
- Removing abilities that are not delivered through an effect that `disable` can override.

## Negative knowledge

1. **Attempt**: point a visible, released node at a new skill key to swap its ability.
   **Observed**: saves lost the investment and the node's children locked (component A).
   **Bounded conclusion**: a released skill key is part of save compatibility.

## Acceptance test for a new target

- Load a save that learned the skill before the change: it is still learned and its children stay
  unlocked.
- In battle, the replacement ability is present and the old one is absent.
- A fresh learn produces the same battle result.

## Dependencies and compatibility

- Depends on existing saves only in that it protects them; no other dependency.

## Provenance

Project runtime observation (human tester), project DB and script source. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`skill-node-prerequisite-links`](skill-node-prerequisite-links.md) — the other tree-editing finding
  from the same investigation.
- [`technology-research-to-visible-character-trait`](technology-research-to-visible-character-trait.md)
  — the same "keep the old rows, move only the effects" rule applied to a different delivery.
