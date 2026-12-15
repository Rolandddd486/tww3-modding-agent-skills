# Knowledge record schema

Every file under `knowledge/records/` follows this shape. Sections that do not apply are omitted with
a one-line reason rather than padded.

Evidence status and authority state come from
[`../workflow/shared/evidence-and-status.md`](../workflow/shared/evidence-and-status.md). They are
separate axes: evidence status is recorded **per component**; authority state is recorded once per
record, or per component when they genuinely differ.

## 1. Identity

- `id`: stable, lowercase, hyphenated, descriptive of the mechanism — not of a project object, unless
  that object *is* the applicability boundary.
- `title`.
- **Observable behaviour**: one sentence, phrased so someone could observe it in a running game.

## 2. Components

One or more independently bounded components. Each states:

- name;
- `status`;
- verified targets (the exact objects observed, or `none`);
- observation (what was actually seen, and by which producer: human tester, automated harness, or
  another named producer);
- validation date;
- **environment baseline** — the material environment actually known at observation time: game
  build/patch identifier, required DLC, materially relevant tool version, and materially relevant
  third-party dependency and its version. Omit what is not material; write
  `unknown — original evidence did not establish a game-version baseline` for anything that was never
  captured. Never infer a version from a date, a tool version or the current installation.

## 3. Causal chain

The ordered edges — tables, columns, APIs, events, UI paths — that the evidence supports. Each edge is
tagged:

- `[runtime]` — the edge itself was demonstrated by runtime observation or isolated by a runtime A/B;
- `[static]` — supported by source, schema, readback or structural inspection only.

A runtime pass on the final behaviour does **not** make every upstream edge `[runtime]`. Where
ownership of an edge was never isolated, say so in the record.

## 4. Mandatory companions

Relationships whose absence would break the verified closure. Something that merely happened to exist
in the original project is not a mandatory companion; say when a companion's necessity was not
isolated.

## 5. Parameterizable dimensions

What may change while the route stays the same — typically keys, target objects, values, text. The
[patterns](../knowledge/patterns/README.md) widen this for whole families of records: a payload,
carrier or unit a pattern lists as a parameter is one, here too.

## 6. Applicability boundary

Where the route was observed: target type, scope, context. This is where it was proven, not a fence.
Reusing the route for another target is ordinary work: build it and have it tested in game.

## 7. Not shown by this evidence (does not block reuse)

What this record's evidence does not cover, so that nobody claims it as proven. It is information, not
a prohibition: only the negative knowledge below lists what is known to break.

## 8. Negative knowledge

Each entry: attempted route; observed result; bounded conclusion; what it does **not** prove. Never
write "X is broken" when the evidence covers one configuration.

## 9. Acceptance test for a new target

The observations a new target must produce, phrased as named behaviour. Build success, structural
PASS, readback equality and absence of a crash are never acceptance.

## 10. Dependencies and compatibility

Only materially relevant items: DLC, third-party mod context, whole-file overrides of game files,
startpos dependence, save/load dependence, tool or version dependence that is causal to the evidence.

## 11. Provenance

Evidence *categories*, not evidence bodies: project runtime observation, project source, current
vanilla/schema inspection, structural diagnostics, maintained guide, community implementation,
external discussion. When an external source is material to a published claim, route to a
`provenance/SOURCES.md` entry recording its metadata and evidence role — that file is created the
first time such a source is needed; no pilot record currently requires one.

## 12. Authority state

One of `active`, `superseded` or `retired_source`, per the shared evidence document. Stated once per
record, or per component when they differ.

- `superseded` **requires** `superseded_by:` naming the successor record or component.
- `retired_source` states what ended at the source, and explicitly asserts no successor.
- Authority state never changes an evidence status. A replaced route keeps the evidence it earned.

## 13. Related records (optional)

Navigation only. A related-record link means "you may also want this"; it does **not** mean the other
record is needed for this mechanism. Anything materially required belongs in *Mandatory companions*
(section 4) instead.

Typical uses: records split from one historical source, or a neighbouring capability an implementer
usually meets next. Omit the section when it adds nothing — do not link every record that shares an
origin.

## Not part of a knowledge record

Local paths, machine or account names, deployment destinations, build hashes, private commit SHAs as
mechanism evidence, status-log line numbers, validator names as active requirements, task
chronology, project balance values, and project-specific business terminology. Migration provenance
belongs in [`../provenance/MIGRATION_MANIFEST.md`](../provenance/MIGRATION_MANIFEST.md).

Real game identifiers are kept when they are causal: table and column names, API and event names,
effect keys and scopes, pack path patterns, UI hierarchy routes. Bulk game content is never copied:
no vanilla rows, script bodies, full layout files, decoded structures, assets or packs.
