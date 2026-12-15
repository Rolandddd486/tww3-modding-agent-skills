# Campaign-select starting-unit preview through a third-party override

- **id**: `campaign-select-starting-unit-preview`
- **Observable behaviour**: the campaign-select screen previews the faction's actual starting army —
  including units that script grants after the campaign starts — instead of only the units in the
  start position, and the real starting army is unchanged.
- **Authority state**: `active`

## Components

### A. An ordered unit list published through the third-party helper

- **status**: `runtime_verified`
- **verified targets**: one faction; eight ordered entries rendering as six distinct cards
- **observation**: the user confirmed the stale start-position preview was replaced by the intended
  cards, and a new campaign confirmed the actual starting army was unchanged. Producer: human tester.
- **validation date**: 2026-09-14
- **baseline**: game build `unknown — the source did not state one`; third-party dependency: the
  faction-unlocker mod that owns the campaign-select layout and this helper, as installed at that
  date (no version number recorded)

## Causal chain

```text
[static]  a front-end script under script/frontend/mod/
[runtime]   -> mixer_add_starting_unit_list_for_faction(faction_key, ordered_unit_list)
[runtime]   -> the third-party mod sets a script-object context
               (mixer_starting_unit_override)
[runtime]   -> its active campaign-select layout prefers the override over its
               start-position unit list
[runtime]   -> a Distinct projection renders unique cards in first-occurrence order
```

## Mandatory companions

- The exact campaign faction key the helper expects, and valid main-unit keys in army order.
- The script lives under the front-end script folder; a campaign script does not reach the front-end
  context.
- Call the helper only when it exists, so a missing or changed third-party mod degrades to no preview
  rather than a front-end error.
- The list mirrors the authoritative army; never change gameplay to match a preview. Keep duplicates
  that represent the real composition — the helper owns the distinct projection.

## Parameterizable dimensions

- The faction and the ordered unit list.

## Applicability boundary

- One faction, with the third-party faction unlocker installed and its campaign-select layout active.

## Not shown by this evidence (does not block reuse)

- Starting-army construction, lord-specific extra units, faction description or effects, intro, help,
  recruitment or saves.
- Any behaviour after the third-party helper name, context key, active layout, front-end load order
  or distinct/order behaviour changes.

## Negative knowledge

1. **Attempt**: rely on the third-party mod's default preview.
   **Observed**: it reflects only the compiled start-position force, so units granted by script after
   the campaign starts were missing.
2. **Attempt (scope)**: edit the start position, the first-tick grant, recruitment or lord setup to
   make the preview match.
   **Bounded conclusion**: unnecessary and unsafe for a presentation-only need.
3. **Attempt**: accept on pack presence and static layout inspection.
   **Bounded conclusion**: the visible cards must be observed on the real screen.

## Acceptance test for a new target

- The campaign-select screen shows the intended distinct cards in the intended order.
- A new campaign's starting army is unchanged.

## Dependencies and compatibility

- Entirely dependent on the third-party faction unlocker's public helper and layout; revalidate after
  any update of that mod.

## Provenance

Project runtime observation (human tester), project front-end script, read-only inspection of the
third-party helper and active layout (not reproduced). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`first-tick-one-shot-unit-grant`](first-tick-one-shot-unit-grant.md) — the kind of later grant the
  default preview cannot see.
- [`campaign-select-isolated-lord-effect`](campaign-select-isolated-lord-effect.md) — another element
  of the same screen.
