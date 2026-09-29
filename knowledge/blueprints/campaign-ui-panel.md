# Blueprint: Campaign UI Panel (prototype)

> Composition knowledge, not an implementation recipe. It says what a complete panel must consider
> and where each consideration is covered. Mechanism facts live in the linked records; vanilla
> structure lives in the linked donor entries. See
> [`../../ARCHITECTURE_DIRECTION.md`](../../ARCHITECTURE_DIRECTION.md) §8.

## Goal

The player can reach the panel from the intended entry, sees the intended content, can use its
controls where the design has any, and can close it — repeatedly, without leaving the UI in a wrong
state.

**Not this Blueprint**: changing what a *vanilla* panel shows
([native-panel-card-hiding-by-exact-component-id](../records/native-panel-card-hiding-by-exact-component-id.md));
a number or milestone display of a resource with no panel of its own (see the
[Pooled Resource](pooled-resource.md) Blueprint's presentation capability); campaign-select or other
front-end screens.

## Goal variants

Only variants current evidence shows:

| Variant | What it is | Evidence |
|---|---|---|
| **Standalone feature panel** | its own panel, opened from a HUD entry | the mod route in [static-hud-entry-to-persistent-panel-lifecycle](../records/static-hud-entry-to-persistent-panel-lifecycle.md); vanilla archetype [hunters-panel](../donors/hunters-panel.md) (candidate) |
| **Resource-bar widget** | a display living inside the campaign resource bar | vanilla [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md); wiki porting guide |

Other archetypes — modal pop-ups, selection screens, list or card panels — are plausible but have no
evidence here yet; treat them as UNKNOWN variants.

## Composition matrix

Requiredness is Blueprint completion semantics, not an engine rule. `CORE` means the goal above
cannot honestly be called complete without it.

| Capability | Role in the complete feature | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Purpose and state ownership | what the panel shows or changes, and which system owns that state | CORE | none — the panel owner records content and meaning as target-specific | — | UNKNOWN per target | the target's state has no owner, or two systems would own it |
| Entry / invocation | how the player opens it | CORE (standalone) | [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) A | [hud-management-round-buttons](../donors/hud-management-round-buttons.md) | covered for a static round-button entry in the management group | the requested entry is anything else: dynamic creation, another HUD region, a key, an event |
| Placement in the UI hierarchy | where the panel sits, which bounds and order apply | CORE | same record — created beneath the campaign HUD | [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) for resource-bar placement | covered for one parent | a different parent or provider |
| Visible shell / layout | the panel's own layout file and hierarchy | CORE | same record (panel built from the mod's own layout) — layout contents are target-specific | [hunters-panel](../donors/hunters-panel.md) (candidate), [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) | partially covered; layout authoring is donor-guided | a layout archetype no donor or owner covers |
| Creation and lifecycle | created once and reused, or destroyed and recreated; one owner of visibility; every close path | CORE | same record — create-once-and-retain, one visibility owner | — | covered for the retained model | a destroy/recreate lifecycle, or a second visibility owner |
| Entry-state reconciliation | the entry's selected/normal state follows the panel's actual visibility | CONDITIONAL — when the entry shows state | same record | — | covered; re-observed on 9.0.1 through the lifecycle log | an entry that is not the verified button |
| Content and data binding | how the content is populated from its state | CONDITIONAL — dynamic content | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md), [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) — resource-driven content only | [great-game-rituals-counter](../donors/great-game-rituals-counter.md), [imperial-supplies-milestone-bar](../donors/imperial-supplies-milestone-bar.md) | covered for two resource bindings; other population models UNKNOWN | no applicable owner exists for the requested content-population model |
| Interaction | controls and what they do | CONDITIONAL — interactive panel | none | — (the wiki porting guide notes layout callbacks are poorly understood and script usually does the work) | UNKNOWN | any control whose event and effect route has no owner |
| Text and tooltips | titles, labels, tooltip text | CORE | [mod-loc-precedence-and-language-neutral-text](../records/mod-loc-precedence-and-language-neutral-text.md); negative routes in [script-tooltip-text-negative-routes](../records/script-tooltip-text-negative-routes.md) | — | partially covered | a text surface neither record covers |
| Modal behaviour | stays on top, closes with escape | OPTIONAL | same panel record, branch B (one target) | — | covered for one target | a modal behaviour other than the verified branch |
| Coexistence with native panels | what happens when a native panel opens while this one is open | CONDITIONAL — when the panel can overlap native panels | none — one asymmetric observation, recorded as not a general mechanism | — | UNKNOWN | the design requires a defined overlap rule |
| Panel state across save/load | reopening in the same state after a reload | CONDITIONAL — when state is meant to persist | none | — | UNKNOWN | the design requires it |
| Compatibility of a whole-file override | coexisting with other mods and surviving game updates | CONDITIONAL — when an entry is added by overriding a vanilla layout file | [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) dependencies; [game-update-compatibility-rebase](../records/game-update-compatibility-rebase.md) | [hud-management-round-buttons](../donors/hud-management-round-buttons.md) | covered as a known constraint | another mod touches the same file |
| Engine panel registration | using the game's own open/close events for panels | UNKNOWN | none — recorded as unresearched | [hunters-panel](../donors/hunters-panel.md) suggests vanilla panels may be engine-owned | UNKNOWN | the design needs native panel events |

## Cross-capability dependencies

- Content binding depends on state ownership: decide where the state lives before choosing how the
  panel shows it.
- Entry-state reconciliation depends on a single lifecycle owner; a second owner breaks it.
- A whole-file override for the entry couples the panel to the game version and to other mods.

## Feature completeness criteria

A panel is complete for its goal when a tester observes, in the running game:

1. the panel opens from the intended entry, and only from the intended entries;
2. it shows the intended content, and that content reflects the state it claims to show;
3. every control the design includes has its intended effect;
4. it closes by every intended close path, reopens, and repeats open/close without the entry or panel
   getting out of step;
5. text is readable in the target language, with no raw keys or tags;
6. the conditional capabilities the design selected — persistence, coexistence, modal behaviour —
   behave as designed.

A built pack, no crash, a visible button or a created component is not completion.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| Treating created components as a panel — visibility does not prove layout, layout does not prove interaction, interaction does not prove who owns the state | Discovery workflow rule; [static-hud-entry…](../records/static-hud-entry-to-persistent-panel-lifecycle.md) |
| Copying a live vanilla HUD button: its original click keeps working, so two owners react to one entry | negative knowledge in the panel record |
| Reusing a dormant vanilla identity for the mod entry | negative knowledge in the panel record |
| Adding a child to the layout hierarchy without its template-child relationship: it exists but never appears | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) |
| Keeping a donor's faction-bound callback on a cloned shell | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) |
| Walking the whole live panel tree to find components — crashed a native panel even inside a protected call | [native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md) |
| Porting only the layout: the wiki guide notes the result still needs script and database work to mean anything | Total War Modding wiki, *Porting other faction's UI feature* |

## Important UNKNOWNs

- Where the state lives, and how interactive controls act on it, for any new panel.
- Entry types other than a static round button; panels destroyed and recreated.
- Engine panel registration; overlap with native panels; state across save/load.

## What this Blueprint does not claim

- Any parent, template, callback or registration as a universal requirement.
- That the verified route is the only way to build a panel.

## Sources

Mechanism records and donor entries linked above; Total War Modding wiki *UI:Intro*, *Porting other
faction's UI feature* (2025-01-12) and *Tutorial:Context Viewer (Warhammer 3)* — the in-game
component tree and events viewer are the inspection tools for panel donors.
