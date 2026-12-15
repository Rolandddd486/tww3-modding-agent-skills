# Idle pack-tool service resource pressure blocked campaign entry

- **id**: `pack-tool-service-resource-pressure`
- **Observable behaviour**: several known-good and new mod packs all failed to enter a campaign on one
  machine; after stopping an idle, long-running pack-tool server process, an unchanged pack entered
  the campaign normally.
- **Authority state**: `retired_source`
- **Primary value**: a troubleshooting sequence for "everything suddenly fails to load", not a
  mechanism.

## Components

### A. Releasing the idle service restored campaign entry

- **status**: `runtime_workaround`
- **verified targets**: one machine, one session; one byte-identical pack that had been failing
- **observation**: with the pack, launcher order and save path held fixed, stopping the idle
  server-mode instance of the pack tool was followed by successful game start and campaign entry,
  confirmed by the user. The process had accumulated roughly 83 GiB of private commit (not resident
  memory) across a multi-day session, while reporting no active clients.
- **validation date**: 2026-09-09
- **baseline**: pack tool version recorded (server mode, 5.0.6 line); game version
  `unknown — original evidence did not establish a game-version baseline`
- **unresolved edge**: no allocation or leak mechanism was identified, no threshold was established,
  and the failure was not reproduced deliberately. This is why the status is `runtime_workaround` and
  not a causal path.

## Causal chain

```text
[runtime] many packs (old known-good and new) fail to enter campaign on one machine
[static]  logs reach campaign UI creation with no attributable script error
[static]  the pack-tool server process shows very large private commit, no active clients
[runtime] stop that service (ownership-checked, idle only), everything else held constant
[runtime]   -> the unchanged pack starts and enters campaign
```

The link between the service's memory pressure and the failure is **observed correlation under one
controlled change**, not an isolated cause.

## Mandatory companions

- Hold the pack, mod order and save/test path fixed across the comparison; otherwise the observation
  proves nothing.
- Verify ownership and absence of active clients before stopping any tool service, and restore any
  configuration redirect it owned.
- Inspect private commit as well as resident memory; a small resident footprint can hide a large
  commit.

## Parameterizable dimensions

- None meaningful: this is a diagnostic sequence, not a construction.

## Applicability boundary

- One machine, one session, one tool version, one failing pack held byte-identical.

## Not shown by this evidence (does not block reuse)

- Claiming a leak, a memory threshold, or a general cause for load failures.
- Treating "retained backend sessions" as evidence of active human clients.
- Deleting caches or game configuration as a substitute step.
- Concluding anything about the gameplay correctness of whatever pack was being tested.

## Negative knowledge

1. **Attempt**: explain repeated campaign-entry failures by building further gameplay variants.
   **Observed**: a known-good historical pack failed the same way, so the variants were not the
   variable.
   **Bounded conclusion**: when both new and previously working packs fail together, check
   environment and resources before producing more candidates.
2. **Attempt**: read resident memory only.
   **Observed**: resident use was ~1.5 GiB while private commit was ~83 GiB.

## Acceptance test for a new target

There is no positive acceptance test: this is a diagnostic. The useful check is the controlled
comparison — hold the artifact and load order fixed, release the suspected environmental pressure,
and see whether the same artifact now loads.

## Dependencies and compatibility

- Specific to running a pack tool in a long-lived server mode alongside the game; irrelevant to
  workflows that do not.

## Provenance

Project runtime observation (human tester confirmation after the controlled change), process
inspection, project decision record. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Authority lifecycle

This record's authority state is `retired_source` (declared once, at the top).

- **Successor**: none. No public record replaces this one.

What ended is the **source lifecycle**, not the mechanism: the originating project deleted its own
copy of this record and folded the operational habit (release the long-running service once a
research round closes) into its internal governance. Nothing here was disproven, and nothing else in
this repository took over the subject.

The evidence status of component A is unchanged: `runtime_workaround`. If a future record ever
establishes the actual allocation mechanism, this record should change to `superseded` and name it.
