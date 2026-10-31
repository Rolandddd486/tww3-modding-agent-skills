# TWW3 agent workflow and mechanism knowledge — prototype

A small, evidence-driven prototype: an agent workflow for Total War: WARHAMMER III modding, a set of
bounded mechanism knowledge records, and Composition Blueprints that decompose composite goals,
route each capability to an owner and say plainly where nothing is known.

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
knowledge/           routing INDEX.md plus records/ (65 records), blueprints/ (12 Blueprints
                     for composite goals, plus an authoring TEMPLATE.md) and donors/
                     (vanilla reference entries)
capability-maps/     legacy precursors of the hero and campaign-panel Blueprints; not used
                     for routing
provenance/          migration manifest
KNOWLEDGE_COVERAGE_MAP.md   what each record helps build, feature by feature
KNOWLEDGE_GAPS.md           the gameplay knowledge gaps that limit the most features
ARCHITECTURE_DIRECTION.md, PROTOTYPE_FINDINGS.md, BLUEPRINT_PROTOTYPE_FINDINGS.md,
KNOWLEDGE_COVERAGE_EXPANSION_FINDINGS.md
```

## Feature coverage

Twelve Composition Blueprints route broad goals: campaign UI panel, pooled resource, unique lord,
unique hero, custom unit, building chain, technology tree, mission, character skill tree, battle
ability, special recruitment pool and playable faction start. Each says which capabilities existing
records cover, which only a vanilla donor shows, and which are unknown. None is complete. The largest
gaps are listed in [`KNOWLEDGE_GAPS.md`](KNOWLEDGE_GAPS.md): a mod unit recruited from a building,
what researching a technology does, building and skill stat effects, and making a faction selectable.

## What it is not

- not a complete modding encyclopedia;
- not a complete hero, building or unit recipe library — no Blueprint is fully covered, and each
  says where knowledge stops;
- not a bundled toolchain: no tool implementations are included, and no particular tool is required;
- not a validator framework: agents must not create persistent feature-specific validators;
- not a final public release.

## Evidence boundaries

- `runtime_verified` is bounded to the listed verified targets, contexts and the observation that was
  actually made.
- Static evidence — source closure, schema conversion, structural diagnostics, packing, readback,
  generator self-checks, no crash — proves only itself.
- Blueprints own composition for the feature types they cover, and the capability maps are their
  legacy precursors. Neither owns mechanism authority: knowledge records own it.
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
