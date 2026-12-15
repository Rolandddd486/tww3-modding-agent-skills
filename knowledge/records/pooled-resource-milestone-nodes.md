# Engine-spawned milestone nodes for a pooled resource

- **id**: `pooled-resource-milestone-nodes`
- **Observable behaviour**: a pooled resource displays a row of milestone nodes positioned by value;
  as the resource rises, the active node moves forward, passed nodes render as reached and later
  nodes as not reached, each with mod-owned tooltip text.
- **Authority state**: `active`

## Components

### A. Campaign-group effect records rendered as positioned nodes

- **status**: `runtime_verified`
- **verified targets**: five nodes on one 0–100 resource, at 0/25/50/75/100
- **observation**: the expected records were emitted, each node sat at its lower bound, and raising
  the value through each threshold moved the current node forward while earlier nodes switched to
  reached and later ones stayed not reached; every tooltip showed mod text with no donor text left
  over. Producer: human tester, with a UI component dump per boundary value.
- **validation date**: 2026-05-27
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  campaign group + member + faction anchor
[static]    -> member pooled-resource criterion + numeric range per milestone
[static]    -> campaign_group_pooled_resource_effects (ABSOLUTE_VALUE)
[static]    -> one visible effect bundle per range, each with at least one
                effect_bundles_to_effects_junctions row, plus text
[runtime] CcoCampaignPooledResource.EffectList("ABSOLUTE_VALUE")
[runtime]   -> the engine spawns one group-pooled-resource effect record per range
[runtime]   -> a UI context list template instantiates one entry per record
[runtime]   -> position from the range's lower bound as a percentage
[runtime]   -> a generic conditional state setter compares the total with the bounds
[runtime]   -> current / reached / not-reached art and the bundle's tooltip
```

## Mandatory companions

- Every visible bundle needs at least one effect junction; bundles with no effects were not emitted
  at all.
- Numeric ranges must be complete, non-overlapping and cover the resource scale.
- A cloned vanilla shell must have its donor-specific entry callback removed and replaced by generic
  position and state expressions; the donor callback is bound to its own faction context.
- Nodes come from the context list. Static stand-in images are not an equivalent.

## Parameterizable dimensions

- The resource, the ranges, node text and icons, and where the shell is placed.

## Applicability boundary

- Single-player campaign top bar, one faction anchor, one 0–100 resource with five milestones.

## Not shown by this evidence (does not block reuse)

- Scales other than 0–100: the position expression is derived from that scale and was not retested.
- A different UI host or context path.
- Any gameplay effect: the milestone bundles carry text-only effects here.

## Negative knowledge

1. **Attempt**: keep the donor shell's hardwired progress-entry callback when cloning a vanilla
   milestone bar.
   **Observed**: it is bound to its own faction's context and produced only a capped fallback for a
   different faction.
   **Bounded conclusion**: replace it with generic position and state expressions.
2. **Attempt**: author milestone bundles with no effects.
   **Observed**: most such records were never emitted.
   **Bounded conclusion**: the engine needs at least one effect junction per visible bundle.
3. **Attempt**: reproduce the node visuals with static images instead of engine records.
   **Observed**: three rounds of cosmetic attempts did not match the engine-rendered nodes; the
   source project withdrew them.
   **Bounded conclusion**: for this presentation, the engine records are the mechanism.
4. **Attempt**: register nodes by applying an effect bundle to the faction from script.
   **Observed**: the binding comes from the campaign-group DB chain; no script apply is involved.
   **Bounded conclusion**: node registration is data-driven here.

## Acceptance test for a new target

- Every expected record is emitted.
- Each node sits at its own lower bound.
- States are correct immediately before and after each threshold.
- No donor text appears in any tooltip.
- After a reload the nodes rebuild with the correct states.

## Dependencies and compatibility

- Depends on a cloned vanilla top-bar shell and on the full campaign-group and effect-bundle DB
  closure; both are patch-sensitive.

## Provenance

Project runtime observation (human tester) with per-boundary UI dumps, project UI layout and DB
source, audits of vanilla and community donor implementations (inspected, not copied). Migration
details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`pooled-resource-truth-and-view-reconcile`](pooled-resource-truth-and-view-reconcile.md) — where
  the displayed value should come from.
- [`hud-button-numeric-badge`](hud-button-numeric-badge.md) — a numeric display of the same kind of
  resource.
