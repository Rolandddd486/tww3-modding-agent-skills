# TWW3 agent workflow and mechanism knowledge — prototype

A small, evidence-driven prototype: an agent workflow for Total War: WARHAMMER III modding, a set of
bounded mechanism knowledge records, and capability maps that route goals to owners and say plainly
where nothing is known.

## What this prototype tests

- an evidence-driven agent workflow, where runtime observation is the only proof of behaviour;
- bounded mechanism knowledge, per component, with explicit applicability limits;
- capability routing that can express UNKNOWN instead of filling gaps;
- separating **mechanism authority** from **target acceptance**;
- whether the workflow stays concise once shared rules are written once.

## Core model

```text
user goal
  ↓
capability decomposition (composite goal: its Composition Blueprint; narrow goal: the owner directly)
  ↓
applicable knowledge?
  ├─ yes → reuse the bounded contract (new target still needs acceptance)
  └─ no  → discovery
              ↓
implementation
  ↓
scope review + structural diagnostics
  ↓
runtime acceptance (by a named producer)
  ↓
knowledge closure
```

## Layout

```text
workflow/skills/     two skills: validated-path reuse, mechanism discovery
workflow/shared/     rules both skills use: evidence and status, validation model,
                     knowledge closure, external evidence and donors
schemas/             knowledge-record shape, reuse-decision record
knowledge/           routing INDEX.md plus records/ (65 records), blueprints/ (composition
                     for composite goals) and donors/ (vanilla reference entries)
capability-maps/     routing-only maps: hero; campaign panel (precursor of its Blueprint)
provenance/          migration manifest
PROTOTYPE_FINDINGS.md
```

## What it is not

- not a complete modding encyclopedia;
- not a complete hero, building or unit recipe library — creating a hero end to end is **not**
  covered, and the hero map says so;
- not a bundled toolchain: no tool implementations are included, and no particular tool is required;
- not a validator framework: agents must not create persistent feature-specific validators;
- not a final public release.

## Evidence boundaries

- `runtime_verified` is bounded to the listed verified targets, contexts and the observation that was
  actually made.
- Static evidence — source closure, schema conversion, structural diagnostics, packing, readback,
  generator self-checks, no crash — proves only itself.
- Capability maps route; they own no authority. Knowledge records own it.
- UNKNOWN is expected, explicit and preferable to a guess.
- Every runtime claim names who produced the observation.
- Evidence status (what was observed) and authority state (whether a record is still the active
  owner) are independent: a replaced route keeps the evidence it earned.

## Prototype status

- A clean, independent repository with its own history; no relationship to the private source
  repositories beyond the recorded migration.
- 65 knowledge records: three bounded prototype batches, then a controlled bulk migration that
  reconciled the earlier records against one frozen source state and gave every remaining source item
  an explicit disposition. The library deliberately includes difficult evidence: mixed statuses, a
  workaround, pending paths, static-only findings, knowledge bound to third-party environments, a
  route replaced by a record elsewhere in the library, and findings read from shipped game data
  rather than observed at runtime.
- Incomplete by design: several capabilities are marked `KNOWN_SOURCE_NOT_MIGRATED` or `UNKNOWN`.
- Not released. **License and public content policy are still under review**, so no license file is
  included yet.
- Known issues and open questions are in [`PROTOTYPE_FINDINGS.md`](PROTOTYPE_FINDINGS.md).
