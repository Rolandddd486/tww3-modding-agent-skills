# A custom primary settlement chain with a working upgrade tree

- **id**: `custom-primary-settlement-upgrade-tree`
- **Observable behaviour**: a settlement whose primary building is a mod-owned level shows the complete
  major or minor upgrade tree with its population-surplus requirement, and upgrades normally — while
  ordinary non-town buildings still upgrade too.
- **Authority state**: `active`

## Components

### A. Level-0 roots, explicit edges, and primary permission rows

- **status**: `runtime_verified`
- **verified targets**: the mod's major and minor settlement chains, with non-town economy controls
- **observation**: with hidden level-0 roots for both chains, their edges to tier 1, and three primary
  permission rows in the chain-set items, the settlement panel showed the full tree and the surplus
  requirement, and major, minor and economy upgrades all worked. Producer: human tester.
- **validation date**: 2026-07-01
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  major: hidden level 0 -> 1 -> 2 -> 3 -> 4 -> 5
[static]  minor: hidden level 0 -> 1 -> 2 -> 3
[static]    -> explicit building_upgrades_junction edges, root -> tier 1 included
[static]    -> culture/faction presentation variants (appearance only)
[runtime]   -> primary permission rows in building_chain_set_items for the exact chains
[runtime] the occupied mod level binds the panel to a valid tree
[runtime]   -> population-surplus gate -> the engine's upgrade action
```

## Mandatory companions

- Both level-0 roots and their root-to-tier-1 edges. Roots are invisible and belong to no economy set.
- Primary permission rows, kept in step with the exact mod chains. These were the final missing piece.
- Presentation variants are appearance only; they are not topology.
- Keep a non-town upgrade control in every test.

## Parameterizable dimensions

- Tier caps, presentation, effects and costs.

## Applicability boundary

- One faction's settlements in the source project's start-position context, single-player.

## Not shown by this evidence (does not block reuse)

- Other cultures, alternate primary lines, or native start-position assignment.
- Save/load of the tree binding.

## Negative knowledge

1. **Attempt**: install a visible mod level by script without level-0 roots.
   **Observed**: the level appeared, but the panel had no full tree and no surplus requirement.
2. **Attempt**: fix topology with culture-native or faction presentation variants.
   **Observed**: only appearance changed.
3. **Attempt**: replace the visible primary at runtime only.
   **Observed**: the building changed, but the secondary-candidate context and the tree stayed bound to
   the vanilla primary.
4. **Attempt**: believe ordinary main settlements have no permission table.
   **Observed**: overturned by a complete table audit; the missing primary permission rows were the
   final difference.
5. **Attempt**: swap slot templates by data on a generic culture-bound settlement.
   **Observed**: the occupied vanilla primary was not replaced.

## Acceptance test for a new target

- Major and minor trees both display in full.
- The surplus requirement and the next-tier requirement show.
- At least one real major and one real minor upgrade happen.
- A non-town upgrade control still works.

## Dependencies and compatibility

- Tied to the start position that supplies the settlements; see the related records for slot counts
  and inherited buildings.

## Provenance

Project runtime observation (human tester), project generator and building tables, project table
audits. Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`multi-level-building-chain-entry-and-upgrade-edges`](multi-level-building-chain-entry-and-upgrade-edges.md)
  — roots and edges for ordinary chains.
- [`settlement-secondary-slot-count-layers`](settlement-secondary-slot-count-layers.md) — how many
  secondary slots the primary chain opens.
- [`shared-special-primary-permission-leak`](shared-special-primary-permission-leak.md) and
  [`hidden-inherited-buildings-still-recruit`](hidden-inherited-buildings-still-recruit.md) — two
  recruitment side effects found in the same settlement work.
