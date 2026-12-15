# Blueprint: Campaign UI Panel (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md). Architecture: [`ARCHITECTURE_DIRECTION.md`](../../docs/design-history/ARCHITECTURE_DIRECTION.md) §8.
> This Blueprint is the composition authority for campaign panels; the
> [campaign-panel capability map](../../capability-maps/campaign-panel.md) is its precursor.

## Goal

The player can reach the panel from the intended entry, sees the intended content, can use its
controls where the design has any, and can close it — repeatedly, without leaving the UI in a wrong
state.

## Not this Blueprint

Changing what a *vanilla* panel shows
([native-panel-card-hiding-by-exact-component-id](../records/native-panel-card-hiding-by-exact-component-id.md));
a number or milestone display of a resource with no panel of its own (see the
[Pooled Resource](pooled-resource.md) Blueprint's presentation capabilities); campaign-select or
other front-end screens.

## Goal variants and dimensions

Kind: **component-specific variants**.

| Variant | What it is | Evidence |
|---|---|---|
| **Standalone** | its own panel, opened from a HUD entry | the verified mod route in [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md); vanilla shell [hunters-panel](../donors/hunters-panel.md) (candidate) |
| **Resource-bar widget** | a display living inside the campaign resource bar | the Total War Modding wiki's porting guide; [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) (candidate for this use — the current resource-bar layout does not name it) |

Modal pop-ups, selection screens and list or card panels have no evidence here yet.

**Composition interpretation**: the two variants are different components. A feature that has both
a resource-bar widget and a standalone panel evaluates each component in its own column; the
columns are not merged into one (prototype finding, 2026-10-31).

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement: Standalone | Requirement: Widget | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|---|
| Purpose and state ownership | what the panel shows or changes, and which system owns that state | `REQUIRED` | `REQUIRED` | none — the panel owner records content and meaning as target-specific | — | — | `UNKNOWN` | always, for a new panel's state |
| Entry / invocation | how the player opens it | `REQUIRED` | — | [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) A | [same record](../records/static-hud-entry-to-persistent-panel-lifecycle.md), negative 1–3 | [hud-management-round-buttons](../donors/hud-management-round-buttons.md) — `VERIFIED_REFERENCE` | `PARTIAL` — a static round-button entry in the management group only | any other entry: dynamic creation, another HUD region, a key, an event |
| Placement in the UI hierarchy | where it sits; which bounds and order apply | `REQUIRED` | `REQUIRED` | same record — beneath the campaign HUD | — | [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) — `CANDIDATE_REFERENCE` | `PARTIAL` — one parent | a different parent or provider |
| Visible shell / layout | the panel's own layout file and hierarchy | `REQUIRED` | `REQUIRED` | same record — built from the mod's own layout; contents target-specific | — | [hunters-panel](../donors/hunters-panel.md) — `CANDIDATE_REFERENCE`; [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) — `CANDIDATE_REFERENCE` | `PARTIAL` | a layout archetype no owner covers |
| Creation and lifecycle | created once and reused, or destroyed and recreated; one owner of visibility; every close path | `REQUIRED` | `REQUIREMENT_UNKNOWN` | same record — create once and retain, one visibility owner | — | — | `PARTIAL` — the retained model only | a destroy/recreate lifecycle, or a second visibility owner |
| Entry-state reconciliation | the entry's selected/normal state follows the panel's actual visibility | `CONDITIONAL — if the entry displays a selected state` | — | same record | — | — | `COVERED` | an entry of another type |
| Content and data binding | how the content is populated from its state | `CONDITIONAL — if the content changes with game state` | `CONDITIONAL — if the content changes with game state` | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md), [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) — resource-driven content only | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) negative 1; [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) negative 1–2 | [great-game-rituals-counter](../donors/great-game-rituals-counter.md) — `VERIFIED_REFERENCE`; [imperial-supplies-milestone-bar](../donors/imperial-supplies-milestone-bar.md) — `VERIFIED_REFERENCE` | `PARTIAL` — two resource bindings | no owner exists for the requested content-population model |
| Interaction | controls and what they do | `CONDITIONAL — if the panel has interactive controls` | `CONDITIONAL — if the widget has interactive controls` | none | — | — | `UNKNOWN` | any control whose event and effect route has no owner |
| Text and tooltips | titles, labels, tooltip text | `REQUIRED` | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | [script-tooltip-text-negative-routes](../records/script-tooltip-text-negative-routes.md) | — | `PARTIAL` | a text surface neither record covers |
| Modal behaviour | stays on top; closes with escape | `OPTIONAL` | — | [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) B | — | — | `COVERED` | a modal behaviour other than the verified branch |
| Coexistence with native panels | what happens when a native panel opens meanwhile | `CONDITIONAL — if the panel can stay open while native panels open` | — | none — one asymmetric observation, recorded as not a mechanism | — | — | `UNKNOWN` | the design requires a defined overlap rule |
| Panel state across save/load | reopening in the same state after a reload | `CONDITIONAL — if the panel's own state must persist` | `CONDITIONAL — if the widget's own state must persist` | none | — | — | `UNKNOWN` | the design requires it |
| Compatibility of a whole-file override | coexisting with other mods and surviving game updates | `CONDITIONAL — if the entry is added by overriding a vanilla layout file` | `CONDITIONAL — if the widget is added by overriding a vanilla layout file` | [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) dependencies; [game-update-compatibility-rebase](../records/game-update-compatibility-rebase.md) | — | [hud-management-round-buttons](../donors/hud-management-round-buttons.md) — `VERIFIED_REFERENCE` | `COVERED` | another mod touches the same file |
| Engine panel registration | using the game's own open/close events for panels | `REQUIREMENT_UNKNOWN` | — | none — recorded as unresearched | — | [hunters-panel](../donors/hunters-panel.md) — `CANDIDATE_REFERENCE` | `UNKNOWN` | the design needs native panel events |

**Composition groups**: none. No capability here is a choice between alternatives.

## Cross-capability dependencies

- Content binding depends on state ownership: decide where the state lives before choosing how the
  panel shows it.
- Entry-state reconciliation depends on a single lifecycle owner; a second owner breaks it.
- A whole-file override couples the panel to the game version and to other mods.

## Feature completeness criteria

A tester observes, in the running game, for every variant:

1. the panel shows the intended content, and that content reflects the state it claims to show;
2. every control the design includes has its intended effect;
3. text is readable in the target language, with no raw keys or tags;
4. the conditional capabilities the design selected behave as designed.

**Standalone**, in addition:

5. it opens from the intended entry, and only from intended entries;
6. it closes by every intended close path, reopens, and repeats open/close without entry and panel
   getting out of step.

**Resource-bar widget**, in addition:

5. it appears in the resource bar where intended and stays in step with its state.

A built pack, no crash, a visible button or a created component is not completion.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| Treating created components as a panel — visibility does not prove layout, layout does not prove interaction, interaction does not prove who owns the state | Discovery workflow rule; [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) |
| Reusing a vanilla HUD button or identity for the mod entry | [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) negative knowledge |
| A layout child without its template relationship | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) negative knowledge |
| Keeping a donor's owner-bound callback on a cloned shell | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) negative knowledge |
| Walking the whole live UI tree to find components | [native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md) negative knowledge |
| Porting only a layout: the result still needs script and database work to mean anything | Total War Modding wiki, *Porting other faction's UI feature* |

## Important UNKNOWNs

- Coverage `UNKNOWN`: a new panel's state ownership and interaction; overlap with native panels;
  state across save/load; engine panel registration.
- Requirement unknown: whether a resource-bar widget needs a lifecycle of its own; whether a panel
  needs engine registration.
- Open relations and dimensions: none.

## What this Blueprint does not claim

- Any parent, template, callback or registration as a universal requirement.
- That the verified route is the only way to build a panel.

## Sources

Mechanism records and donor entries linked above; Total War Modding wiki *UI:Intro*, *Porting other
faction's UI feature* (2025-01-12) and *Tutorial:Context Viewer (Warhammer 3)*.
