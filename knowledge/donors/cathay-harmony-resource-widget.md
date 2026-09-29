# Donor: the Cathay Harmony widget

- **Donor identity**: `ui/templates/harmony.twui.xml` and the WH3 resource bar layout
  `ui/campaign ui/hud_campaign_resource_bar_wh3.twui.xml`; the feature script
  `script/campaign/wh3_campaign_harmony.lua`
- **Donor status**: `inspected`
- **Observable role**: a resource display that lives inside the campaign resource bar rather than in
  its own panel
- **Relevant Blueprints**: [Campaign UI Panel](../blueprints/campaign-ui-panel.md),
  [Pooled Resource](../blueprints/pooled-resource.md)
- **Capability demonstrated**: the **resource-bar widget** archetype; a **faction-province-scope**
  resource

## Why structurally relevant

It is the donor the Total War Modding wiki's UI porting guide chose for a harmony-like mechanic,
because of what it represents, not its name. It is also a current example of a non-faction-scope
resource, which behaves differently from faction resources.

## Evidence actually inspected

- The template and resource-bar layouts exist in the current UI pack.
- The current script resets the resource's income on the faction province's pooled resource manager
  when a settlement is captured or a building completes.
- Current data: the province Harmony resource (`wh3_dlc24_cth_province_harmony`) has scope
  `FACTION_PROVINCE`, two factors and a campaign-group attachment; a faction-scope Harmony resource
  also exists, with no factors or attachment of its own.

## What an agent should inspect

- The template's hierarchy and where it is created inside the resource bar (wiki guide: copy the
  root and every related component, rebind resource and bundle names, regenerate identities).
- For a non-faction resource: which events refresh it, and at which scope it is read.

## What appears reusable

- The widget's structure inside the resource bar, once rebound to another resource.

## Tightly coupled to the vanilla feature

- The faction-province scope and its per-province reset behaviour; Cathay's own resource and
  effect names; layout callbacks the wiki guide notes are poorly understood.

## Related mechanism owners

- No mod route through this widget is verified in the library yet.

## Explicitly not authorized

- Treating a successful port as proof of a working resource: the wiki guide itself says the result
  still needs script and database work.

## Provenance

Current UI pack listing; the current feature script; current pooled-resource data; Total War
Modding wiki, *Porting other faction's UI feature* (2025-01-12).
