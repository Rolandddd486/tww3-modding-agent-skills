# Donor: the Cathay Harmony widget and resource

- **Donor identity**: `ui/templates/harmony.twui.xml`; the resource `wh3_dlc24_cth_province_harmony`;
  the feature script `script/campaign/wh3_campaign_harmony.lua`
- **Observable role**: Cathay's harmony display and its per-province resource

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Pooled Resource](../blueprints/pooled-resource.md) | Scope-specific behaviour | `VERIFIED_REFERENCE` | none | the resource's scope, factors, attachment and event-driven resets were all inspected |
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Placement in the UI hierarchy | `CANDIDATE_REFERENCE` | none for the resource bar | the wiki's porting guide places the widget in the resource bar, but the current WH3 resource-bar layout does not name it, so where it is attached was not confirmed |
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Visible shell / layout | `CANDIDATE_REFERENCE` | none for the resource bar | the template exists; its placement is the same open question |
| [Pooled Resource](../blueprints/pooled-resource.md) | The value on the HUD | `CANDIDATE_REFERENCE` | none for the resource bar | same open question |

## Why structurally relevant

The Total War Modding wiki's UI porting guide chose it for a harmony-like mechanic because of what it
represents, not its name. It is also a current non-faction-scope resource, which behaves differently
from faction resources.

## Evidence actually inspected

- The template exists in the current UI pack. The current WH3 resource-bar layout
  (`ui/campaign ui/hud_campaign_resource_bar_wh3.twui.xml`) contains no mention of harmony.
- Current data: `wh3_dlc24_cth_province_harmony` has scope `FACTION_PROVINCE`, two factors and a
  campaign-group attachment; a faction-scope harmony resource also exists, with no factors or
  attachment of its own.
- The current script resets the resource's income on the faction province's pooled resource manager
  when a settlement is captured or a building completes.

## What an agent should inspect

- Where the template is created and attached at runtime (Context Viewer), before relying on it for
  placement. The wiki guide's porting steps — copy the root and every related component, rebind
  resource and bundle names, regenerate identities — apply once that is known.
- For a non-faction resource: which events refresh it, and at which scope it is read.

## What appears reusable

- The event-driven refresh of a faction-province resource, as a reference.

## Tightly coupled to the vanilla feature

- Its faction-province scope and per-province reset; Cathay's own resource and effect names; layout
  callbacks the wiki guide notes are poorly understood.

## Explicitly not authorized

- Treating a successful port as a working resource — the wiki guide says the result still needs
  script and database work.

## Provenance

Current UI pack listing and the current resource-bar layout; the current feature script; current
pooled-resource data; Total War Modding wiki, *Porting other faction's UI feature* (2025-01-12).
