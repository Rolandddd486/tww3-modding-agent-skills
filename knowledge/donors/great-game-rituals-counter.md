# Donor: the Great Game rituals counter

- **Donor identity**: the native counter label `label_great_game_rituals_count` on a HUD round button,
  and its feature panel `ui/campaign ui/great_game_rituals.twui.xml`
- **Observable role**: a small number drawn on a round HUD button, showing a feature's count

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Content and data binding | `VERIFIED_REFERENCE` | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) | a native label whose text comes from game state, on the panel's own entry; the verified badge took its geometry from it |
| [Pooled Resource](../blueprints/pooled-resource.md) | A count on an entry button | `VERIFIED_REFERENCE` | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) | the same label as the vanilla shape of "a number on the feature's button" |

## Why structurally relevant

It is the vanilla form of "show a number on the button that opens the feature".

## Evidence actually inspected

- The label is present in the current HUD layout; the feature panel file is present in the current UI
  pack.
- The feature's current script changes its resources with `cm:faction_add_pooled_resource` and gates
  its behaviour on the faction having the feature.

## What an agent should inspect

- The label's definition: its relationship to the button, geometry, font, and the context query that
  feeds its text.
- In the Context Viewer, the parent button's child list — the mechanism authority explains why this
  list matters.

## What appears reusable

- The label as a shape and binding reference for a count on a mod button.

## Tightly coupled to the vanilla feature

- The ritual query, category and event the label listens to; the feature's own button.

## Explicitly not authorized

- Reusing the ritual context or events for a different resource without rebinding.

## Provenance

Current HUD layout and UI pack listing; the feature's current campaign script.
