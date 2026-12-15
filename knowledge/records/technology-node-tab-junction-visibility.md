# Custom technology nodes stay visible only with a tab junction

- **id**: `technology-node-tab-junction-visibility`
- **Observable behaviour**: a faction's custom technology nodes appear on their own technology tab and
  stay visible across tab switches, instead of flashing for one frame and disappearing; the nodes lay
  out on the intended rows and columns.
- **Authority state**: `active`

## Components

### A. One tab junction per visible node

- **status**: `runtime_verified`
- **verified targets**: one faction's custom tabs, groups and nodes
- **observation**: without the tab-to-node junction, nodes showed only while the panel first built and
  vanished after the tab's final filter; with one junction row per visible node, they stayed.
  Producer: human tester.
- **validation date**: 2026-06-16
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Axis orientation and compact group layout

- **status**: `runtime_verified`
- **observation**: `indent` is the vertical axis and `tier` the horizontal one; a compact 2×2 diamond
  group with visible links rendered on the strategic page with sensible spacing. Large separations
  fragment the page. Producer: human tester.
- **validation date**: 2026-08-13
- **baseline**: `unknown — the source did not state a game build for this observation`

### C. A uniform pixel offset and extra parent links

- **status**: `static_only`
- **observation**: a later candidate shifted all nodes with one pixel offset and added parent links;
  implemented, not observed.

## Causal chain

```text
[static]  technologies -> technology_nodes (faction, node set, indent, tier)
[static]    -> optional custom technology_ui_groups + group-node boundary junction
[static]    -> technology_ui_tabs
[runtime]   -> technology_ui_tabs_to_technology_nodes_junctions: one row per visible node
[runtime]   -> the selected tab's final filter keeps the node
[runtime] indent = vertical position, tier = horizontal position
```

## Mandatory companions

- Every visible custom node has its exact tab junction; the node set and the junction set are equal.
- The node's faction and node set match the player faction's UI context.
- A horizontal group shares one indent band with different tier ranges.

## Parameterizable dimensions

- Tab and group keys, sort and tier offsets, node layout.

## Applicability boundary

- One faction's technology panel, single-player.

## Not shown by this evidence (does not block reuse)

- Technology effects, costs, research gates or completion listeners: visibility and layout only.
- The pixel offset and added links (component C).

## Negative knowledge

1. **Attempt**: add technology, node and group rows without the tab junction.
   **Observed**: a one-frame flash, then removal by the final filter.
2. **Attempt**: treat `indent` as the horizontal axis.
   **Observed**: same-tier nodes with different indents stacked vertically.
3. **Attempt**: infer a gameplay route from a technology being visible and researchable.
   **Observed**: in the source project a visible, researchable technology completed without triggering
   the route it was meant to open.
   **Bounded conclusion**: visibility says nothing about effects.

## Acceptance test for a new target

- The custom tab appears and can be selected.
- Every node stays visible after switching tabs and reopening the panel.
- Groups are not clipped or stacked; layout follows the intended axes.
- Effects, costs and gates are tested separately.

## Dependencies and compatibility

- Technology UI tables are version-sensitive; re-check after a game update.

## Provenance

Project runtime observation (human tester), project technology UI DB source and generators.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`technology-research-to-visible-character-trait`](technology-research-to-visible-character-trait.md)
  — what a researched technology can actually grant, which visibility does not show.
