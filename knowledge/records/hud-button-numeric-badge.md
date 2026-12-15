# Numeric badge on a mod HUD button

- **id**: `hud-button-numeric-badge`
- **Observable behaviour**: a mod-owned round HUD button carries a small number badge that shows a
  pooled resource total and updates when the total changes, without affecting the button's click
  behaviour.
- **Authority state**: `active`

## Components

### A. Template child plus a native text context query

- **status**: `runtime_verified`
- **verified targets**: one badge on one mod HUD button, for one pooled resource
- **observation**: the user confirmed the badge shows the correct number after the second revision
  and authorised closure. The PASS covers badge creation and the correct visible number.
  Producer: human tester.
- **validation date**: 2026-09-06
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Spend, save/load and multiplayer behaviour

- **status**: `runtime_pending`
- **observation**: none. The source explicitly declined to claim these matrices.

### C. Source check on the current build

- **status**: `static_only`
- **observation**: the vanilla campaign HUD file that holds both the button's parent and the native
  counter used as the badge's donor is byte-identical on the current build to the file the override was
  generated from. The badge writes no log line, so no runtime observation on this build exists.
- **validation date**: 2026-09-28
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[static]  pinned campaign-HUD provider -> the mod's own round button instance
[static]    -> a hierarchy child with a matching fresh GUID definition
[static]    -> user properties marking it a dynamic child of that button
[runtime] the engine attaches it as a template-added child (child list count 1, as on the
            native donor) rather than as an ordinary hierarchy child
[runtime] a text-label context queries the faction's pooled-resource total for the key,
            guarded by a context-validity test that falls back to 0
[runtime] the pooled-resource transaction event plus the native constant-update property
            refresh the label; no script text setter remains
[static]  geometry, font, image and docking are inherited from a native counter label
```

## Mandatory companions

- The dynamic-child metadata, not just the hierarchy entry: without it the child exists in the
  layout but the engine reports no template child and the badge does not appear.
- A fresh child identity and GUID, under the exact existing mod parent.
- A pooled-resource key with a valid faction total context, and the validity guard.
- The badge stays non-interactive, so the button keeps its existing click and lifecycle owner.

## Parameterizable dimensions

- The child identity, the parent button, the resource key, and the inherited geometry donor.

## Applicability boundary

- Single-player campaign HUD; one badge, one button, one resource.

## Not shown by this evidence (does not block reuse)

- New button lifecycles, arbitrary donor templates, gameplay resource grants, or the untested
  lifecycle matrices in component B.
- Isolated sufficiency of either half of the repair: the PASS covers attachment metadata and the
  native text context together.

## Negative knowledge

1. **Attempt**: emit the child's hierarchy and definition but drop the dynamic-child metadata.
   **Observed**: the parent reported no template children where the native counterpart reported one,
   and the badge did not render.
   **Bounded conclusion**: a template-added child is not an ordinary hierarchy child.
   **Does not prove**: that the metadata alone is sufficient — it was restored together with the
   native text context.
2. **Attempt**: repair an absent child by adjusting only its text or geometry.
   **Observed**: no effect; the child was not attached at all.
   **Bounded conclusion**: check attachment before styling.

## Acceptance test for a new target

- The parent reports the badge as a template child, as the native donor does.
- The number shown equals the faction's current total for that resource.
- Changing the total updates the badge without script intervention.
- The button's click behaviour is unchanged.

## Dependencies and compatibility

- Depends on a whole-file override of the campaign HUD layout, shared with the button itself: patch-
  and mod-compatibility-sensitive. The override is generated from the installed game file and is not
  distributable; only the transformation is described here.

## Provenance

Project runtime observation (human tester), project generator and layout source, comparison with a
native counter component (inspected, not copied). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`static-hud-entry-to-persistent-panel-lifecycle`](static-hud-entry-to-persistent-panel-lifecycle.md)
  — the button and HUD override this badge sits on.
- [`pooled-resource-truth-and-view-reconcile`](pooled-resource-truth-and-view-reconcile.md) — where
  the displayed total comes from.
