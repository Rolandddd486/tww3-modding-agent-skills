# Capability map: campaign panel opened from a HUD entry

> Legacy routing view, kept for history; not used for routing. This capability map contains no
> mechanism authority.

> **Legacy precursor.** Composition authority for a campaign panel is now the
> [Campaign UI Panel Blueprint](../knowledge/blueprints/campaign-ui-panel.md); route a composite panel
> goal there. This map is kept as the Blueprint's precursor and is not maintained alongside it.

Labels: `MIGRATED_OWNER`, `KNOWN_SOURCE_NOT_MIGRATED`, `UNKNOWN` (as in the hero map).

| Capability | Coverage | Owner / note |
|---|---|---|
| HUD entry placement and mod identity (static, additive, inside an existing button group) | `MIGRATED_OWNER` | [static-hud-entry-to-persistent-panel-lifecycle](../knowledge/records/static-hud-entry-to-persistent-panel-lifecycle.md) |
| Click/event delivery filtered to the exact mod component | `MIGRATED_OWNER` | Same record. |
| Panel creation, parent, retention and reuse | `MIGRATED_OWNER` | Same record: create once beneath the HUD, retain, never destroy/recreate. |
| Open/close lifecycle with a single visibility owner, reconciled from actual visibility | `MIGRATED_OWNER` | Same record. |
| Optional modal branch: top-most plus one named escape callback | `MIGRATED_OWNER` | Same record, optional branch, verified on one target only. |
| Panel content, pagination, internal controls, gameplay meaning | `UNKNOWN` | Target-specific; the verified targets' content does not transfer. |
| A number badge on the mod HUD button | `MIGRATED_OWNER` | [hud-button-numeric-badge](../knowledge/records/hud-button-numeric-badge.md) — a template-added child on the same button, showing a pooled-resource total; spend, save/load and multiplayer are still pending there. |
| Other HUD art, tooltip, text and layout outside the reused button shell | `UNKNOWN` | No owner. |
| Engine-spawned milestone nodes elsewhere on the HUD | `MIGRATED_OWNER` (adjacent) | [pooled-resource-milestone-nodes](../knowledge/records/pooled-resource-milestone-nodes.md) — a different HUD surface, not this panel route. |
| Hiding or filtering entries inside a **native** panel | `MIGRATED_OWNER` (adjacent) | [native-panel-card-hiding-by-exact-component-id](../knowledge/records/native-panel-card-hiding-by-exact-component-id.md) — a different capability (native panel contents), useful when the goal touches native panels. |
| Cross-panel exclusion with a peer panel | `KNOWN_SOURCE_NOT_MIGRATED` (target-specific) | The source record has one observed, asymmetric exclusion for one target; it is not a generic mechanism. |
| Formal engine panel registration and named open/close events | `UNKNOWN` | No owner; explicitly unresearched in the source. |
| Dynamic HUD-entry creation, a different provider/parent/template, destroy-recreate, another ownership model | `UNKNOWN` | Material deltas from the migrated route; Discovery required. |
| Save/load of panel state | `UNKNOWN` | Not tested in the source evidence. |

## Coverage conclusion

**One known route is covered, now with two decorations on it; alternative panel architectures remain
UNKNOWN.** The migrated owner
describes a static, additive HUD entry whose panel is created once and retained beneath the campaign
HUD, with one visibility owner. It depends on a whole-file override of the campaign HUD layout, which
is patch-sensitive and can conflict with other mods touching that file.

If a request matches that route, reuse the owner and run its acceptance test for the new target. If
it needs a different provider, parent, template, entry ownership or registration model, that is a
material delta: treat it as UNKNOWN and use Discovery. Do not present this route as the universal way
to build campaign UI.
