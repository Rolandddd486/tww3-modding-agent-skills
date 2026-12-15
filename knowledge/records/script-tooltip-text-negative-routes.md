# Script-set tooltip text: routes that do not render

- **id**: `script-tooltip-text-negative-routes`
- **Observable behaviour**: a mod HUD element whose tooltip text is set from script shows readable,
  correctly formatted text — and does not show distorted glyphs or a literal template tag.
- **Authority state**: `active`
- **Primary value**: negative knowledge; the working replacement is still pending.

## Components

### A. An inline image of rendered text inside the tooltip

- **status**: `runtime_rejected`
- **verified targets**: one HUD element's tooltip
- **observation**: a stage name rendered as a small PNG and embedded inline in the tooltip text came out
  compressed and distorted, because the inline-image consumer scales it as an icon. Producer: human
  tester (screenshot).
- **validation date**: 2026-09-06
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. A native tooltip template referenced from the text

- **status**: `runtime_rejected`
- **observation**: a template reference placed in the text was displayed literally instead of the
  template's content. Publishing the script context and validating the layout statically did not make
  the template activate. Producer: human tester (screenshot).
- **validation date**: 2026-09-08

### C. A generic pooled-resource breakdown tooltip on a mod resource

- **status**: `runtime_rejected` (earlier observation in the same source)
- **observation**: the generic breakdown tooltip rendered placeholder title and instruction text,
  because the mod resource did not supply the context that tooltip requires.

### D. Literal text set from script

- **status**: `static_only` — the repair candidate
- **observation**: setting the complete tooltip as literal text from script, the route that had worked
  before, was restored; not yet re-observed.

## Causal chain

```text
[runtime] SetTooltipText with an inline PNG of text -> scaled as an icon -> distorted
[runtime] a template tag in the tooltip text -> shown literally
[runtime] the generic pooled-resource breakdown tooltip without its required
          context -> placeholder text
[static]  SetTooltipText(text, true) with the whole literal text -> the pending repair
```

## Mandatory companions

- Not applicable while the working route is pending.

## Parameterizable dimensions

- Not applicable.

## Applicability boundary

- One HUD element's script-set tooltip, single-player.

## Not shown by this evidence (does not block reuse)

- Mixed font sizes in a script tooltip: no route here achieved them.
- The literal-text repair as a pass (component D).

## Negative knowledge

1. **Attempt**: embed rendered text as an inline image to get a larger font.
   **Observed**: distorted glyphs (component A).
   **Bounded conclusion**: do not use raster text for mixed font sizes.
2. **Attempt**: reference a native tooltip template from the text.
   **Observed**: the tag rendered literally (component B).
   **Does not prove**: that templates can never be bound — only that this configuration did not
   activate one.
3. **Attempt**: reuse the generic pooled-resource breakdown tooltip.
   **Observed**: placeholder text without the required context (component C).

## Acceptance test for a new target

- The tooltip opens and closes normally, every section is populated with no raw tags, and values
  refresh.

## Dependencies and compatibility

- None beyond the tooltip APIs named.

## Provenance

Project runtime observation (human tester, screenshots), project UI and script source, inspection of
vanilla tooltip layouts and the game's script-context documentation. This record comes from the
private staging baseline: the frozen canonical commit does not contain the source file. Migration
details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`ability-tooltip-additional-effect-lines`](ability-tooltip-additional-effect-lines.md) — battle
  ability tooltips, where extra lines do render from data.
