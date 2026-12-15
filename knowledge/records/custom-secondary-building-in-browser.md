# A custom secondary building appears in the construction browser

- **id**: `custom-secondary-building-in-browser`
- **Observable behaviour**: a mod-owned ordinary secondary building chain appears as a candidate in
  the normal construction category browser of an existing settlement, without touching the primary
  building or the start position.
- **Authority state**: `active`

## Components

### A. The building-set recognition row, isolated by A/B

- **status**: `runtime_verified`
- **verified targets**: one probe chain in one browser category, in an existing settlement of one
  faction
- **observation**: with the full chain closure but no building-set row the chain was absent; adding
  only one by-chain row to the culture's infrastructure building set made it appear. Producer: human
  tester.
- **validation date**: 2026-06-26
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  building_chains (category + a browser-recognised superchain + encyclopedia)
[static]    -> building_levels (root and tiers) -> building_upgrades_junction
[static]    -> culture-keyed building_culture_variants with full UI fields
[static]    -> building_chain_set_items -> the generic minor secondary set
[static]    -> faction-specific chain availability rows
[runtime]   -> building_set_to_building_junctions: the chain -> the culture's
               infrastructure set, blank level, exclude = false
[runtime] the category browser shows the candidate
```

## Mandatory companions

- The by-chain building-set row — the A/B shows it is what was missing.
- A culture-keyed presentation variant; a single faction-keyed variant was not enough for the browser.
- A browser-recognised category and superchain.
- Keep the existing generic set and primary line.

## Parameterizable dimensions

- Chain and level keys, category, and a compatible donor for set membership, effects and text.

## Applicability boundary

- An ordinary secondary slot in one faction's existing settlements, single-player.

## Not shown by this evidence (does not block reuse)

- Custom primaries, special, resource or port slots, other cultures or start-position templates.
- Calling the building set the only construction permission: it is shown here only as the browser
  recognition layer.

## Negative knowledge

1. **Attempt**: a custom chain set plus a slot-template permit.
   **Observed**: at first recorded as working, then withdrawn: the vanilla candidates had been lost, and
   adding a second member cleared the list.
   **Bounded conclusion**: do not revive this architecture.
2. **Attempt**: chain-set items, faction availability, culture variant and a recognised superchain,
   without the building-set row.
   **Observed**: still absent.
3. **Attempt**: change only the superchain.
   **Observed**: not sufficient.

## Acceptance test for a new target

- The candidate appears in the right category.
- The A/B with and without the building-set row is explainable.
- Vanilla candidates in the same browser are unaffected.
- Tier upgrades are tested separately.

## Dependencies and compatibility

- Tied to the start position and settlement templates in use.

## Provenance

Project runtime A/B (human tester), project building tables, project probe record. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`multi-level-building-chain-entry-and-upgrade-edges`](multi-level-building-chain-entry-and-upgrade-edges.md)
  — making the chain's tiers upgrade.
- [`custom-primary-settlement-upgrade-tree`](custom-primary-settlement-upgrade-tree.md) — the primary
  building, which this route deliberately leaves alone.
