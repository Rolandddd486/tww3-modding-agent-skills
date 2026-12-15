# Gameplay truth reconciled into a pooled-resource display value

- **id**: `pooled-resource-truth-and-view-reconcile`
- **Observable behaviour**: a campaign pooled resource shown in the top bar tracks a script-owned
  count exactly, does not drift when the same qualifying object is recorded twice, and still matches
  after a save and reload.
- **Authority state**: `active`

## Components

### A. Truth layer separate from the displayed resource

- **status**: `runtime_verified`
- **verified targets**: one counted object class, one 0–100 display resource, and one threshold table
  driving both a derived level and a batch route
- **observation**: recording the same object key twice did not increase the count; distinct keys did,
  and crossing each threshold produced the expected derived level; the displayed resource showed the
  mapped value in the top bar; a save and reload restored the count, the derived level and the
  displayed value together. Producer: human tester.
- **validation date**: 2026-05-27
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Target-minus-live delta on a persistent-factor resource

- **status**: `runtime_verified` as the working route, with the failing alternative observed
- **observation**: the sync reads the resource's live value and adds `target - live`. Adding the full
  target each turn on a resource with persistent factors accumulated instead of converging — observed
  in the source project as a value reaching 25 where 10 then 15 were intended.
- **validation date**: 2026-05-27
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[runtime] qualifying event -> record(object_key)
[runtime]   -> dedupe set keyed by a stable object key -> monotonic count
[runtime]   -> count and catalogue persisted as named values
[static]  pure count -> level derivation, shared with the batch resolver
[static]  pure count -> display-target mapping
[runtime]   -> read the live pooled-resource value
[runtime]   -> cm:faction_add_pooled_resource(resource, factor, target - live)
[runtime]   -> the pooled-resource UI context renders the new value
[runtime] first tick / load -> restore truth -> reconcile the view again
```

## Mandatory companions

- The truth state and the displayed resource stay separate; the UI value never decides which objects
  count. A display value can clamp or rescale, so it cannot carry counts beyond its own range.
- Dedupe on a stable object-key catalogue, never on the count alone.
- One threshold table serves both the derived level and any batch routing, so the two cannot drift.
- When the resource has persistent factors, reconcile with a target-minus-live delta.
- Both the record path and the first-tick/load path call the same sync, each isolated so a failure
  cannot leave truth and view disagreeing.

## Parameterizable dimensions

- The counted object class and its key semantics, the thresholds, the display range, and the
  resource/factor keys.

## Applicability boundary

- Single-player campaign, one faction owning the truth, a monotonic non-negative count, and a display
  resource whose scale the mapping controls.

## Not shown by this evidence (does not block reuse)

- Negative progress, a non-monotonic truth value, or several factions owning the same truth.
- Treating the pooled resource itself as the authoritative gameplay value.
- Any claim about how the resource behaves when spent by other systems: not tested here.

## Negative knowledge

1. **Attempt**: use the displayed pooled resource as the gameplay truth.
   **Observed**: display clamping and scaling lose information above the display range.
   **Bounded conclusion**: a display resource is a view; keep the count elsewhere.
   **Does not prove**: that pooled resources are unsuitable as truth for systems that need no range
   beyond the display.
2. **Attempt**: add the full target value each turn on a resource with persistent factors.
   **Observed**: values accumulated instead of converging.
   **Bounded conclusion**: reconcile a delta against the live value on such resources.
3. **Attempt (scope)**: export the whole script state table so other modules can read progress.
   **Observed**: it widened the mutation surface; the source project withdrew it in favour of narrow
   record and status helpers.
   **Bounded conclusion**: an interface decision, not an engine finding.

## Acceptance test for a new target

- Record the same key twice: the count must not move.
- Record distinct keys across every threshold: the derived level must change at the intended points.
- The displayed value must equal the mapped target exactly, and must not grow each turn.
- Save and reload: count, derived level and displayed value must all still agree.

## Dependencies and compatibility

- Requires the pooled-resource DB closure (resource, factor, factor junction, campaign-group faction
  binding and text) and a UI context bound to that resource.

## Provenance

Project runtime observation (human tester), project script and DB source. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`pooled-resource-milestone-nodes`](pooled-resource-milestone-nodes.md) — one way to display the
  same resource as milestone nodes.
- [`hud-button-numeric-badge`](hud-button-numeric-badge.md) — a different display of a pooled
  resource total, on a HUD button.
