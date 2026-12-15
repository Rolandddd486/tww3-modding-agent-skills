# A known false positive in RPFM 4.7.109 diagnostics

- **id**: `rpfm-historical-description-false-positive`
- **Observable behaviour**: RPFM 4.7.109's diagnostics report an invalid reference on
  `land_units_tables.historical_description_text` for units whose historical description text exists
  and displays correctly.
- **Authority state**: `active`

## Components

### A. The mismatch between the stored value and the text key

- **status**: `static_only` — a tool-behaviour finding, checked against project text source
- **verified targets**: every custom unit row with a historical description in one project
- **observation**: the database column stores a suffix `X`, while the text that owns it is
  `unit_description_historical_texts_text_X`. RPFM 4.7.109 checks the column against the wrong key
  shape and reports `DB.InvalidReference`.
- **validation date**: not stated in the source
- **baseline**: tool `rpfm_cli` from the bundle published as **4.7.109** (the binary reports its own
  version as 4.7.4); game build unknown

### B. Re-checked after a game update

- **status**: `static_only`
- **observation**: after the schema was advanced for the update, the same findings were re-checked
  against the updated data and still met every condition below.
- **validation date**: 2026-09-24
- **baseline**: game **Update 9.0**, before the 9.0.1 hotfix; the same `rpfm_cli` bundle with
  upstream schema **5d841c5**

## Causal chain

```text
[static]  land_units_tables.historical_description_text stores suffix X
[static]  the owning text key is unit_description_historical_texts_text_X
[static]  RPFM 4.7.109 reports DB.InvalidReference for the column
```

## Mandatory companions

A finding may be treated as this false positive only when every condition holds:

- the table is exactly the mod's `land_units_tables`;
- the column is exactly `historical_description_text`;
- the diagnostic is exactly `InvalidReference`;
- the transformed text key exists exactly once in the mod's text source.

Anything else stays a real error.

## Parameterizable dimensions

- None.

## Applicability boundary

- RPFM CLI 4.7.109 only.

## Not shown by this evidence (does not block reuse)

- Short descriptions, other text fields, other tables, or any other invalid reference.
- Ignoring a whole diagnostic family, or editing runtime-proven data to reach zero findings.

## Negative knowledge

1. **Attempt**: treat the diagnostics process's exit code as cleanliness.
   **Bounded conclusion**: parse the report itself; the exit code is not the result.
2. **Attempt**: trust diagnostics after a game update with the old schema.
   **Observed**: the old schema cannot decode changed tables, does not flag bumped versions, and cannot
   see a same-version field-order change at all.
   **Bounded conclusion**: advance the schema first; see the game-update record.

## Acceptance test for a new target

- Not a behaviour; for each reported finding, check the four conditions and confirm the text displays
  in game.

## Dependencies and compatibility

- Specific to one tool version; re-check on any RPFM upgrade.

## Provenance

Project structural diagnostics and project text source; the tool's own report-level implementation at
its release commit. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`game-update-compatibility-rebase`](game-update-compatibility-rebase.md) — why the schema must cover
  an update before diagnostics mean anything.
