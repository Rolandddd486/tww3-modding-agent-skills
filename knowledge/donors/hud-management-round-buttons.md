# Donor: the campaign HUD's management round buttons

- **Donor identity**: the round buttons inside `button_group_management` in the vanilla campaign HUD
  layout (`ui/campaign ui/hud_campaign.twui.xml`), for example `button_hunters`
- **Donor status**: `inspected`
- **Observable role**: small round HUD buttons, each opening one faction feature's panel
- **Relevant Blueprints**: [Campaign UI Panel](../blueprints/campaign-ui-panel.md)
- **Capability demonstrated**: a persistent, always-visible **entry point** for a feature panel

## Why structurally relevant

A mod panel that the player opens at will needs an entry that is present every turn. This group is
the vanilla home of exactly that kind of entry, and one mod route already verified an entry here by
reusing a round button's shape [see mechanism owner below].

## Evidence actually inspected

- The current HUD layout contains `button_group_management` and `button_hunters`; the file is
  byte-identical on 9.0.1 to the file the project's verified route was generated from.
- Update 9.0 added about ten faction round buttons to the same group (recorded in the project's
  rebase evidence), so the group's contents change with game updates.

## What an agent should inspect

- The group's children in the current HUD layout, or live in the Context Viewer's component tree.
- One round button's component definition (shape, states, tooltip wiring) as a shape donor only.

## What appears reusable

- The round-button **shape** and its placement inside the group.

## Tightly coupled to the vanilla feature

- Each vanilla button's identity and click behaviour belong to its own feature. A dormant vanilla
  identity can keep native behaviour outside its intended context, and copying a live vanilla button
  produced two owners for one click [negative knowledge in the mechanism owner].
- Adding to this group means editing a vanilla layout file that other mods may also edit.

## Related mechanism owners

- [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md)
- [hud-button-numeric-badge](../records/hud-button-numeric-badge.md)
- [game-update-compatibility-rebase](../records/game-update-compatibility-rebase.md) — the layout
  must be re-derived after updates

## Explicitly not authorized

- Reusing a vanilla button's identity or click routing.
- Assuming a button in this group opens its panel through script a mod can copy (see
  [hunters-panel](hunters-panel.md)).

## Provenance

Current HUD layout read from the installed UI pack; project rebase record for the Update 9.0
change.
