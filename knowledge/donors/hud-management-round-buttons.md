# Donor: the campaign HUD's management round buttons

- **Donor identity**: the round buttons inside `button_group_management` in the vanilla campaign HUD
  layout (`ui/campaign ui/hud_campaign.twui.xml`), for example `button_hunters`
- **Observable role**: small round HUD buttons, each opening one faction feature

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Entry / invocation | `VERIFIED_REFERENCE` | [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md) | the group and its round buttons are present in the current layout; the verified mod entry took its shape from one of them |
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Compatibility of a whole-file override | `VERIFIED_REFERENCE` | [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md) (dependencies); [game-update-compatibility-rebase](../records/game-update-compatibility-rebase.md) | adding an entry here means overriding this vanilla file, whose contents changed in Update 9.0 |

## Why structurally relevant

A panel the player opens at will needs an entry that is present every turn. This group is the vanilla
home of exactly that kind of entry.

## Evidence actually inspected

- The current HUD layout contains `button_group_management` and `button_hunters`; the file is
  byte-identical on 9.0.1 to the file the verified mod route was generated from.
- Update 9.0 added about ten faction round buttons to the group (project rebase evidence).

## What an agent should inspect

- The group's children in the current layout, or live in the Context Viewer's component tree.
- One round button's definition — shape, states, tooltip wiring — as a shape reference.

## What appears reusable

- The round-button shape and its place in the group.

## Tightly coupled to the vanilla feature

- Each vanilla button's own identity and click routing; what goes wrong when they are reused is owned
  by the mechanism authority above.

## Explicitly not authorized

- Reusing a vanilla button's identity or click routing.
- Assuming a vanilla button opens its panel through script a mod can copy (see
  [hunters-panel](hunters-panel.md)).

## Provenance

Current HUD layout from the installed UI pack; project rebase record.
