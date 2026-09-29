# Donor: the Hunters panel

- **Donor identity**: `ui/campaign ui/hunters_panel.twui.xml`, paired by name with the HUD button
  `button_hunters`
- **Observable role**: a full feature panel belonging to one faction

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Visible shell / layout | `CANDIDATE_REFERENCE` | [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md) — the mod panel is built from its own layout | the standalone panel's layout exists; the link from its HUD button to the panel was not found |
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Engine panel registration | `CANDIDATE_REFERENCE` | none — the mod panel route records engine registration as unresearched | its feature script contains no UI calls, which suggests — but does not show — that the engine owns its opening |

## Why structurally relevant

The standalone "open a feature panel from the HUD" archetype is what most panel requests mean; this
is a current vanilla layout of that archetype.

## Evidence actually inspected

- The layout file exists in the current UI pack.
- The feature's own campaign script (324 lines) has no UI component calls and creates no panel.

## What an agent should inspect

- The layout hierarchy (Context Viewer component tree while the panel is open) for how the shell,
  header, content area and close control are organised.
- The events viewer while opening and closing it.

## What appears reusable

- Layout organisation, as a reference for a mod panel's own layout — structure only.

## Tightly coupled to the vanilla feature

- Its open/close ownership, if the engine owns it; its bindings to its faction's data.

## Explicitly not authorized

- Treating the name pairing as proof that the button opens this panel.
- Treating engine panel registration as available to mods.

## Provenance

Current UI pack listing; the feature's current campaign script.
