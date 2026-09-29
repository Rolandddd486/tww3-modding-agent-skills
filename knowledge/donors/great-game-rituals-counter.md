# Donor: the Great Game rituals counter

- **Donor identity**: the native counter label `label_great_game_rituals_count` on a HUD round
  button, with its feature panel `ui/campaign ui/great_game_rituals.twui.xml`
- **Donor status**: `inspected`
- **Observable role**: a small number drawn on a round HUD button showing a feature's count
- **Relevant Blueprints**: [Campaign UI Panel](../blueprints/campaign-ui-panel.md),
  [Pooled Resource](../blueprints/pooled-resource.md)
- **Capability demonstrated**: a **numeric indicator attached to an entry**; a template-added child
  of a button

## Why structurally relevant

It is the vanilla shape of "show a number on the button that opens the feature" — useful both as a
panel entry decoration and as a pooled-resource presentation. One mod route used it as its geometry
donor and was verified.

## Evidence actually inspected

- The counter label is present in the current HUD layout; the feature panel file is present in the
  current UI pack.
- The feature's current script changes its resources with `cm:faction_add_pooled_resource` and
  gates behaviour on the faction having the feature.

## What an agent should inspect

- The label's component definition: its template-child relationship to the button, geometry, font
  and the context query that feeds its text.
- In the Context Viewer: the parent button's child list (a template-added child shows there; a
  hierarchy-only copy did not).

## What appears reusable

- The template-child relationship and the native context-driven text label.

## Tightly coupled to the vanilla feature

- The ritual query, category and event the label listens to; the feature's own button.

## Related mechanism owners

- [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) — verified reuse, including the
  failure when the template-child metadata was dropped

## Explicitly not authorized

- Reusing the ritual context or events for a different resource without rebinding.

## Provenance

Current HUD layout and UI pack listing; the feature's current campaign script; project badge
record.
