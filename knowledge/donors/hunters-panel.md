# Donor: the Hunters panel (candidate)

- **Donor identity**: `ui/campaign ui/hunters_panel.twui.xml`, paired by name with the HUD button
  `button_hunters`
- **Donor status**: `candidate` — the panel file and the button both exist; the wiring between them
  was not found
- **Observable role**: a full feature panel belonging to one faction, reached from a management
  round button
- **Relevant Blueprints**: [Campaign UI Panel](../blueprints/campaign-ui-panel.md)
- **Capability demonstrated**: the **visible shell** of a standalone feature panel (candidate)

## Why structurally relevant

The standalone "open a feature panel from the HUD" archetype is what most "make a new campaign panel"
requests mean. This is a current vanilla example of that archetype's layout.

## Evidence actually inspected

- The layout file exists in the current UI pack.
- The feature's own campaign script (324 lines) contains no UI component calls and no panel
  creation. Whatever opens this panel is not in that script — plausibly engine-owned, but that was
  not verified.

## What an agent should inspect

- The panel's layout hierarchy (Context Viewer component tree while it is open), for how a
  standalone panel organises its shell, header, content area and close control.
- The events viewer while opening and closing it, to see what the engine reports.

## What appears reusable

- Layout organisation as a reference for a mod panel's own layout file — structure only.

## Tightly coupled to the vanilla feature

- Its open/close ownership: if the engine owns it, a mod cannot inherit that ownership, and the
  mod's panel needs a script lifecycle owner instead (the verified mod route has one).
- Its content bindings to its faction's data.

## Related mechanism owners

- [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md)
  — the mod route; it records formal engine panel registration as unresearched

## Explicitly not authorized

- Treating the name pairing as proof that the button opens this panel.
- Treating engine panel registration as available to mods.

## Provenance

File listing of the current UI pack; the feature's current campaign script, searched for UI calls.
