# Pre-contact diplomatic attitude is not observable

- **id**: `pre-contact-diplomatic-attitude-observability`
- **Observable behaviour**: between factions that have not met, a diplomatic attitude query returns
  `0` regardless of earlier writes; once contact is established, the previously written values become
  visible.
- **Authority state**: `active`
- **Primary value**: negative knowledge — it prevents reading `0` as "the write failed".

## Components

### A. Contact must be read from the met-factions list, not from attitude

- **status**: `runtime_verified`
- **verified targets**: 91 faction pairs (182 directions) in one fresh campaign, observed across two
  turns
- **observation**: before contact, all unmet directions read `0` while met directions were non-zero;
  after test-only contact discovery, all 182 directions were non-zero, and every one of the 172
  directions that had been unmet and zero immediately before became positive. Producer: automated
  harness run, reported as a completed probe with a PASS result.
- **validation date**: 2026-08-25
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Writes applied while unmet persist through contact

- **status**: `runtime_verified` for the turn-to-turn transition, without save/load
- **observation**: the same probe showed the pre-contact writes becoming visible after discovery.

### C. Magnitude / floor calibration

- **status**: `runtime_pending`
- **observation**: 178 of 182 post-contact directions were at least the intended floor. That shows
  observability and persistence, not that the calibration target is met. A later control run stopped
  on magnitude for one direction, which the source treats as correct behaviour rather than a contact
  problem.

## Causal chain

```text
[runtime] write attitude for a pair while the two factions are unmet
[runtime]   -> query attitude in an unmet direction -> 0 (regardless of the write)
[runtime]   -> query the faction's met list -> the pair is absent
[runtime] establish contact (test-only discovery in the probe)
[runtime]   -> the same direction now returns the accumulated non-zero value
```

## Mandatory companions

- Determine contact from actual met-list membership per direction; never infer it from a zero value,
  a sign or a magnitude.
- Keep observations directed: contact and attitude are queried per source direction even when the
  current results look symmetric.
- Count raw writes, query failures, observable met directions and excluded unmet directions
  separately in any telemetry.
- An empty set of met directions is a vacuously valid floor check only if the queries themselves
  succeeded.

## Parameterizable dimensions

- The faction set under observation and the write size class.

## Applicability boundary

- One fresh campaign, the listed pair set, one write API, contact exposed through a test-only
  discovery call after a safe callback. Persistence was proven across a turn transition, without
  save/load.

## Not shown by this evidence (does not block reuse)

- Permanent forced discovery in production gameplay.
- Save/load persistence, other diplomacy write APIs, or every faction/campaign context.
- Promoting the observed magnitudes to a calibration pass.
- Changing an existing write schedule on the strength of this observation: it is an observation and
  acceptance rule, not permission to alter event size, war/alliance handling or discovery state.

## Negative knowledge

1. **Attempt**: use the attitude value as a proxy for whether two factions have met, or for whether a
   write succeeded.
   **Observed**: unmet directions return `0` even when a write has been applied and later becomes
   visible.
   **Bounded conclusion**: `0` in an unmet direction carries no information about the write.
   **Does not prove**: anything about unmet behaviour after save/load, or about other diplomacy APIs.
2. **Attempt (tooling caveat)**: read the probe's exported table directly.
   **Observed**: the exporter rendered boolean false as `UNKNOWN`; the raw telemetry and conclusions
   used the real values.
   **Bounded conclusion**: an export defect, not part of the mechanism.

## Acceptance test for a new target

- For each direction: record met-list membership and attitude before the write, after the write, and
  after contact.
- Confirm unmet directions are excluded from any floor judgement rather than counted as failures.
- Report magnitude separately from observability.

## Dependencies and compatibility

- Uses current campaign script interfaces for met-lists, attitude reads and the diplomatic write; the
  contact-forcing call is test-only.

## Provenance

Automated harness runtime observation (one probe plus one control run), project mechanism-closure
report and its result tables. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
