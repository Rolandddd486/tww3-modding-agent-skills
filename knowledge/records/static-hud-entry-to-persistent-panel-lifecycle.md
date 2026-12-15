# Static HUD entry to persistent campaign panel lifecycle

- **id**: `static-hud-entry-to-persistent-panel-lifecycle`
- **Observable behaviour**: a mod-owned button placed statically in the campaign HUD opens and closes
  a mod-owned panel that is created once and retained, and the button's visual state follows the
  panel's actual visibility across repeated open/close cycles.
- **Authority state**: `active`

## Components

### A. Static entry to retained panel, with one visibility owner

- **status**: `runtime_verified`
- **verified targets**: two mod panels — one full-content panel and one panel foundation
- **observation**: the exact button click entered the mod listener and the shared lifecycle owner;
  the panel was created once beneath the campaign HUD and reused; repeated open and close cycles
  worked; the button's selected/active state was reconciled from the panel's actual visibility; a mod
  close control and repeated reopen converged on the same owner. Producer: human tester, with a
  runtime log recording the click, requested and actual visibility, and button state.
- **validation date**: 2026-08-15
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Optional modal branch: top-most registration and one named escape callback

- **status**: `runtime_verified` for one of the two targets
- **verified targets**: the full-content panel only; the second target deliberately omits this branch
- **observation**: while visible, the panel registered top-most and acquired one named escape
  callback; the escape callback closed through the same visibility owner; hiding released both.
  Repeated cycles did not invert the state, and ordinary escape behaviour returned after release.
  Producer: human tester.
- **validation date**: 2026-08-15
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### C. Re-validated after a game update

- **status**: `runtime_verified`
- **verified targets**: both mod HUD entries and their panels, after the whole-file HUD override was
  regenerated for the update
- **observation**: the update changed the installed campaign HUD file substantially, adding new round
  buttons to the same button group, and the override generator refused its stale pin as designed.
  Re-auditing the anchor, its parent chain and both donor components showed them unchanged; the
  regenerated override kept every new game button and reproduced the mod insertions exactly. In the
  user's smoke test both mod buttons appeared and opened their panels, and the other HUD buttons
  remained. Producer: human tester.
- **validation date**: 2026-09-24
- **baseline**: game **Update 9.0 / Lords of the End Times**. This is the only component of this
  record with a known game baseline; components A and B remain `unknown`.

### D. Open/close lifecycle logged on the current build

- **status**: `runtime_verified` for the logged open/close cycle and state reconciliation only
- **verified targets**: one of the two mod panels, in four play sessions
- **observation**: the lifecycle owner's own log lines recorded, on each open, requested and actual
  visibility both true and the HUD button moved to its selected state, and on each close both false and
  the button returned to its normal state. Producer: the game's script log from sessions played by the
  human tester; there is no separate user statement about the HUD for these sessions.
- **validation date**: 2026-09-26 to 2026-09-27
- **baseline**: game 9.0.1.0 (Steam build 25546563), attributed by the logs' write times (method:
  [`CURRENT_VERSION_REVALIDATION.md`](../../provenance/CURRENT_VERSION_REVALIDATION.md)). The
  vanilla campaign HUD file this route overrides is byte-identical on this build to the file the
  override was generated from, and the route's source did not change between those sessions and the
  frozen canonical commit.
- **not covered**: creating the panel once and reusing it, the second panel, and the modal branch were
  not checked in these logs.

## Causal chain

```text
[static]  pinned current campaign-HUD layout provider (whole-file override generated from the
          installed game file, with fresh mod GUIDs and all other bytes unchanged)
[static]    -> additive mod-owned static sibling inside the HUD's management button group,
               reusing the shape of an existing round button
[runtime] -> click event filtered to that exact mod component identity
[runtime] -> mod listener -> mod open/toggle callback
[runtime] -> get-or-create the mod panel from the mod layout file beneath the campaign HUD
[runtime] -> retain and reuse that component instead of destroying and recreating it
[runtime] -> one shared visibility owner for every in-scope open/close path
[runtime] -> set visibility -> read ACTUAL visibility -> reconcile the HUD button state
[runtime] optional: visible -> register top-most + acquire one named escape callback
                      hidden  -> release both
```

## Mandatory companions

- One shared visibility owner: every close input (button, in-panel control, peer-panel event, escape)
  must converge on it rather than becoming a second lifecycle owner.
- Reconciliation reads the panel's actual visibility, not the requested value or a separate flag.
- The panel is created once and retained; destroy/recreate is a different lifecycle.
- The whole-file HUD provider must be regenerated against the installed game file, verifying that
  only the declared insertions changed.

## Parameterizable dimensions

- Fresh, internally consistent mod component identity and GUID inventory.
- Listener and callback names bound to that entry.
- Mod panel component id and layout path, still created beneath the same HUD owner and retained.
- Art, tooltip, text and panel content/controls.
- Close-input identities, provided they converge on the same visibility owner.

## Applicability boundary

- Single-player campaign HUD; two verified mod targets.
- Requires the pinned HUD provider and the exact parent hierarchy that was observed.

## Not shown by this evidence (does not block reuse)

- A different HUD provider, parent hierarchy, donor template, panel parent, event type, or
  visibility/state ownership model. Each is a material delta.
- Dynamic entry creation instead of a static entry; destroy/recreate lifecycles.
- Formal engine campaign-panel registration and its named open/close events — not researched.
- Panel content, pagination, internal controls and their gameplay meaning: target-specific, not
  inherited from the verified targets.
- Treating the peer-panel exclusion observed for one target as a general mutual-exclusion mechanism;
  the observed coexistence was asymmetric.

## Negative knowledge

1. **Attempt**: copy a live vanilla HUD button component at runtime and suppress the original's
   behaviour.
   **Observed**: usable historically, but it produced dual ownership — the inherited button still
   opened the vanilla feature while mod script opened the mod panel, requiring ongoing suppression.
   **Bounded conclusion**: replaced by the additive static entry; do not restore it here.
   **Does not prove**: that every runtime component copy is invalid.
2. **Attempt**: create the button externally with a component-creation call instead of defining it in
   the HUD layout.
   **Observed**: produced a wrong-sized, non-interactive object in this route.
   **Bounded conclusion**: retired for this route.
   **Does not prove**: that component creation fails in every context.
3. **Attempt**: reuse a dormant vanilla feature identity for the mod button.
   **Observed**: dormant identities can retain native feature behaviour outside their intended
   context.
   **Bounded conclusion**: give the mod entry a fresh identity.

4. **Attempt (maintenance)**: keep shipping a HUD override generated from the previous game version.
   **Observed**: the stale override lacked every button the update added to the same group.
   **Bounded conclusion**: a whole-file override hides new game content until it is regenerated; the
   pin failing closed is what caught it.

## Acceptance test for a new target

- The exact mod click identity enters the mod listener.
- The panel is created once, then reused on later opens.
- Every requested close path closes it through the same owner.
- The HUD button state matches actual panel visibility after repeated cycles.
- If the modal branch is requested: escape closes the panel, ownership is released on hide, and
  ordinary escape behaviour returns afterwards.

## Dependencies and compatibility

- Depends on a whole-file override of the campaign HUD layout: patch-sensitive, and likely to
  conflict with other mods that modify the same file. The override itself is generated from the
  installed game file and is **not** distributable; only the transformation is described here.
- Verified in single-player; save/load of panel state was not tested.

## Provenance

Project runtime observation (human tester, one date, two targets, with a runtime log), project
generator that performs the pinned whole-file transformation, project layout and script source.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).
- [`hud-button-numeric-badge`](hud-button-numeric-badge.md) — adding a number badge to the same button.
