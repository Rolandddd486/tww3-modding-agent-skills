# A native faction intro that completes without presentation

- **id**: `native-faction-intro-minimal-definition`
- **Observable behaviour**: a custom faction's native campaign intro runs to completion without a
  cutscene, advisor, camera pull, missing-definition error or duplicate intro, the faction's
  follow-up introduction appears, and the player regains normal control.
- **Authority state**: `active`

## Components

### A. A typed native intro definition with a camera and a positive duration

- **status**: `runtime_verified`
- **verified targets**: one custom faction, local single-player, in one campaign
- **observation**: the user confirmed it behaved normally; the log showed the native intro-finished
  event, the follow-up introduction visible and later dismissed, and no missing-definition or
  "another cutscene is running" errors. Producer: human tester, with a runtime log.
- **validation date**: 2026-09-05
- **baseline**: game build `unknown — the source did not state one`; the observation was made with a
  third-party faction-unlocker installed (see component B)

### B. Coexistence with a third-party unlocker that schedules its own starting zoom

- **status**: `runtime_verified` for the project faction only
- **observation**: the unlocker schedules its own starting zoom for unlocked local factions after the
  first tick. Setting its own opt-out before that callback, only when this faction is local, removed
  the unwanted camera motion. Another local faction keeping the unlocker's intro is supported only by
  source and stub checks.

## Causal chain

```text
[static]  a campaign-specific faction-intro data file, explicitly included in the pack
[runtime] native campaign start -> faction_intro:perform_intro
[runtime]   -> the campaign-directory script is loaded and merged
[runtime]   -> faction_intro_data:new -> setup_campaign_intro_cutscene
[runtime]   -> a native sequence with a POSITIVE duration and a gameplay-start camera
[runtime]   -> native completion events -> the follow-up introduction
```

## Mandatory companions

- A gameplay-start camera table and a positive duration, although the documentation describes a blank
  table as allowed.
- The complete native lifecycle: no dispatcher override, no error suppression, no fabricated
  completion event.
- A stable gameplay camera taken from the target settlement's display coordinates.
- Where a third-party unlocker also owns an intro effect, use that mod's own opt-out, scoped to this
  faction; never edit the third-party file.

## Parameterizable dimensions

- The faction, the camera position and framing, and the duration.

## Applicability boundary

- Local single-player, one campaign, one faction, one installed unlocker.

## Not shown by this evidence (does not block reuse)

- Other factions or campaigns, a different unlocker, camera ownership, multiplayer, or any added
  presentation.
- Loading a saved campaign, and other local factions' behaviour: source and stub support only.

## Negative knowledge

1. **Attempt**: a literally empty definition.
   **Observed**: the nil camera table was rejected by the validator before completion.
2. **Attempt**: a zero duration.
   **Observed**: zero means "wait for skip", not instant completion.
3. **Attempt**: an early camera-position snapshot without coordinating with the unlocker.
   **Observed**: unwanted camera motion and "another cutscene is running".
   **Bounded conclusion**: a passing stub of the native owner alone did not cover the second owner.

## Acceptance test for a new target

- The intro completes with no errors and no camera pull.
- The follow-up introduction appears and dismisses normally.
- The player has normal control afterwards.
- If an unlocker is installed: its intro still works for other factions.

## Dependencies and compatibility

- Depends on the native faction-intro scripts and, in the observed configuration, on a third-party
  faction unlocker's opt-out flag.

## Provenance

Project runtime observation (human tester, with a runtime log), project intro data and script source,
read-only inspection of the unlocker's opt-out. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`scripted-intro-event-card`](scripted-intro-event-card.md) — the follow-up introduction card.
- [`spawned-enemy-force-exact-force-mission`](spawned-enemy-force-exact-force-mission.md) — an opening
  mission that must wait for the intros.
