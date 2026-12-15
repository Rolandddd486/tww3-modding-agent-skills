# Contributing to the TWW3 Modding Kit

The kit is only as useful as its evidence is honest. A contribution that narrows a claim, records a
failed route or marks something `UNKNOWN` is as valuable as one that adds coverage.

## What can be contributed

| Contribution | Where | Rules |
|---|---|---|
| A new mechanism | `knowledge/records/<id>.md`, plus a row in [`knowledge/INDEX.md`](knowledge/INDEX.md) | [record format](schemas/knowledge-record.md) |
| A new verified target, failed route or tighter boundary for an existing mechanism | the existing record | [knowledge closure](workflow/shared/knowledge-closure.md): one owner per mechanism |
| A vanilla structure worth inspecting | `knowledge/donors/<name>.md`, plus a row in the [donor README](knowledge/donors/README.md) | per-use status; never restate a mechanism |
| A generalized pattern | `knowledge/patterns/<name>.md`, plus a row in the [pattern README](knowledge/patterns/README.md) and the index | only when ARCHITECTURE_DIRECTION §10 is met; otherwise mark it a candidate |
| A new Composition Blueprint | `knowledge/blueprints/<feature>.md`, from [TEMPLATE.md](knowledge/blueprints/TEMPLATE.md), plus a row in the [Blueprint README](knowledge/blueprints/README.md) and the index | composition only; link owners, never copy them |
| Coverage after any of the above | [COVERAGE_MAP.md](knowledge/COVERAGE_MAP.md) and [GAPS.md](knowledge/GAPS.md) | update the rows the change affects |
| A workflow improvement | `workflow/` | methodology only; a project's runtime finding belongs in a record |

## Evidence rules

All of them come from [evidence-and-status.md](workflow/shared/evidence-and-status.md):

- **Behaviour needs a runtime observation, with its producer named** — a human tester, an automated
  harness, or another named source. Builds, diagnostics, readback and "no crash" prove only
  themselves.
- **Bound every claim to what was observed**: the targets, the context and the lifecycle steps.
  Write down what the evidence does **not** prove.
- **Record failures**: the attempt, what was observed, the bounded conclusion, and what it does not
  prove.
- **Record the environment known at the time**: the game build, required DLC, any tool version that
  matters, and any third-party mod present. `unknown` is a valid entry; a date is not a version.
- **Keep evidence status and authority state separate**. A replaced route becomes `superseded`; it
  is not downgraded.

## Content rules

- Do not reproduce vanilla game files, CA scripts, or another author's mod, art or text. Record keys,
  column names, counts, relationships and bounded conclusions.
- Remove project-only detail that does not change the mechanism: your mod's keys, file paths, hashes
  and log line numbers.
- Do not add persistent feature-specific validators or checker scripts
  ([validation model](workflow/shared/validation-model.md)).
- Never invent coverage, a mechanism or a donor to make a table look complete.

## Before you submit

```bash
python install.py --self-check
```

It checks that every relative link resolves, that the pointer skills match the canonical Skills, and
that the plugin manifests parse.

If you changed a Skill's `name` or `description`, edit only
`workflow/skills/<name>/SKILL.md`, then run:

```bash
python install.py --sync-pointers
```

Keep files UTF-8 with LF line endings; `.gitattributes` enforces this on checkout.
