# Rebasing a mod onto a game update

- **id**: `game-update-compatibility-rebase`
- **Observable behaviour**: after a game update breaks a mod — a database crash naming one of its
  tables, or a generator refusing because an installed game file changed — the mod loads, starts a
  campaign and plays again once every packed table is realigned with the updated game data.
- **Authority state**: `active`

## Components

### A. Full rebase procedure, proven on one update

- **status**: `runtime_verified`
- **verified targets**: one mod rebased onto one game update
- **observation**: the user's smoke test on the rebased build passed: no database crash, the
  campaign started from its third-party start position, two mod HUD entries worked, two turns ended
  normally, a battle loaded its battle script, and one character kept her abilities.
  Producer: human tester.
- **validation date**: 2026-09-24
- **baseline**: game **Update 9.0 / Lords of the End Times**; packing and diagnostics with the
  `rpfm_cli` bundle published as **4.7.109** (the binary reports its own version as 4.7.4) and
  upstream schema commit **5d841c5**; the third-party mod supplying
  the start position was current at that date, and a second third-party mod had **not** yet updated,
  so its configuration is not covered.

### B. A later hotfix of the same update, without a rebase

- **status**: `runtime_verified` for the observed sessions only
- **verified targets**: the rebased mod, on the next patch of the same update
- **observation**: two days after the rebase, a hotfix rewrote the game's database, script, UI and
  localisation packs. The mod was not rebased again. In sessions on the hotfix the mod's database
  loaded, campaigns started, a HUD entry opened and closed, and battles ran their scripts — recorded in
  the game's script logs, and in user-confirmed results for features tested in those sessions.
  Producer: the game's script logs and the human tester.
- **validation date**: 2026-09-26 to 2026-09-27
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5. On this build the vanilla campaign HUD file is
  byte-identical to the Update 9.0 file, and every table checked for the current-version pilot decodes
  with the unchanged schema.
- **does not show**: that the hotfix changed no table layout the mod uses — only the tables and
  features those sessions exercised were covered. The procedure itself was not re-run.

## Causal chain

```text
[runtime] symptom: the game's database-crash dialog names a mod table and a
          "first invalid record" — which can be a MISREAD of a valid row whose
          table layout no longer matches the game
[runtime] symptom: a generator fails closed because the installed game file it
          pins changed
[runtime] symptom: the local schema can no longer decode a game table
[static]  make the toolchain current first: the schema the build and the
          diagnostics read must cover the update
[static]  compare EVERY packed table against the updated game table, not only the
          one the crash named: table version and column header, per file
[static]  migrate each affected table by COLUMN NAME into the layout the updated
          game exports, failing if any value would be lost; fill a new column with
          the value the updated game uses, or the donor row's value for a clone
[static]  never change a mod key: saves store keys, so a structural migration
          keeps existing saves loadable
[static]  check references as a DELTA against what resolved before, not as an
          absolute missing-reference count
[static]  re-audit every game-derived asset: whole-file overrides, generator pins
          and captured data snapshots, removed script-library functions, hard-coded
          UI component ids, and text references
[runtime] build, gate, read back, deploy, then smoke test in game before release
```

## Mandatory companions

- Three distinct change classes appeared in this one update, and only the third is invisible without
  an updated schema: a version bump with new columns; a version bump with identical fields; and
  **the same version with a changed binary field order**. A pack built with the old schema is
  silently misaligned in the third case.
- A reference check is only meaningful as a delta: absolute missing-reference counts are dominated by
  tables that never ship in the game's main data pack.
- Compatibility work is not the moment to adopt new game content into a mod's captured snapshots; a
  new vanilla addition to a cloned tree is a design decision, not a migration step.
- The smoke test must cover database load, campaign start, the mod's own entry points, turns and a
  battle. Structural success is not evidence for the updated game.

## Parameterizable dimensions

- The update, the affected tables, and the mod's own asset inventory.

## Applicability boundary

- Proven once, for the update, tool version and schema named in the baseline above.
- The table change classes listed are the ones this update produced; another update can differ.
- Third-party dependencies are covered only as far as the smoke test observed them.

## Not shown by this evidence (does not block reuse)

- Fixing a database crash by deleting the reported row.
- Treating a pre-update pack, or a pre-update diagnostic count, as evidence for the updated game.
- Any claim that the same table classes, or the same procedure cost, apply to a future update.

## Negative knowledge

1. **Attempt**: trust the crash dialog's "first invalid record" as a bad key.
   **Observed**: it can be a misread of a valid row whose table layout changed.
   **Bounded conclusion**: look for the layout or reference change, not a bad row.
2. **Attempt**: rely on the table version marker to detect layout changes.
   **Observed**: several tables kept their version while their binary field order changed; only an
   updated schema revealed it.
   **Bounded conclusion**: compare against the updated game data, not against version numbers.
3. **Attempt**: read the absolute number of unresolved references as a health signal.
   **Observed**: dominated by tables that never live in the shipped data pack.
   **Bounded conclusion**: only the delta is informative.

## Acceptance test for a new target

- The game loads its database and the campaign starts.
- Every mod entry point the update could have touched still works.
- Two turns end and a battle loads.
- Old saves load, if the mod claims save compatibility.
- Each of these is a runtime observation; a clean build and clean diagnostics are not acceptance.

## Dependencies and compatibility

- Depends on a packing/diagnostics toolchain whose schema covers the update, and on read access to
  the updated game data for comparison.
- Third-party mods the mod depends on have their own update cycles; one uncovered dependency is
  enough to leave a configuration unverified.

## Provenance

Project runtime observation (human tester smoke test), project build and generator source, project
compatibility event record, comparison against the updated game data. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
