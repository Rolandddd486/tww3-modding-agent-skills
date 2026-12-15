# Validation model

Five responsibilities. Each concern has exactly one owner.

| Concern | Owner |
|---|---|
| 1. Unintended changes outside the requested task | Git changed-file and diff review against the task-entry working tree |
| 2. Structural correctness that pack/DB tooling reliably covers (schema, references, duplicates, paths) | Structural diagnostics of the built pack |
| 3. Construction integrity of a generator's own output | That generator, failing closed while it generates |
| 4. Whether gameplay, UI or campaign behaviour actually works | Runtime evidence |
| 5. An unknown or unexplained mechanism | Knowledge reuse, or Discovery |

## No persistent feature-specific validators

**The Agent MUST NOT create persistent feature-specific validators unless the user explicitly
requests a specific validator.**

This covers every form: a `validate_*.py` script, a differently named checker, a re-implementation of
game script logic in another language, a fixture, or a build-gate list of per-feature checks.

The Agent may **not** re-authorize itself on any of these grounds: a serious bug, a crash, regression
risk, a new character, a new technology, a UI defect, a newly validated path, or a feeling that an
invariant is important. There is no exception taxonomy. If a check seems necessary, it belongs to one
of the five responsibilities above, or it is knowledge that belongs in a knowledge record.

Custom checks never prove gameplay. A passing check proves only that the check passed.

## Scope protection

1. At task entry, record the working-tree state (`git status`) so pre-existing work is not mistaken
   for, or overwritten by, this task. If the project is not under version control, list the files
   you are about to change and their current state before editing, and suggest that the user start
   version control.
2. Before reporting completion, review the changed-file list and the diff against that entry state.
3. Every change must be attributable to the requested scope. Revert your own unrequested edits, and
   report anything else unexpected rather than silently keeping it.

No script is required for this; the review is the protection.

## Structural diagnostics

Structural checks belong to the pack/DB tooling that reliably supports them — in current practice,
RPFM Diagnostics or an equivalent. The workflow does not require any particular wrapper, adapter,
installation path or vendor configuration; the host project supplies its own tooling.

- Use the smallest targeted inspection of current game data, schema and scripts that answers the
  question, before building ad-hoc bulk exports.
- Treat a clear, attributable structural error as an explained failure: apply the smallest source
  fix, rebuild, re-run.
- When a diagnostic conflicts with current evidence, targets a runtime-proven path, may come from
  environment or schema state, or does not explain why a reference is invalid, first check the
  environment, then focused external evidence, then classify it as a real defect, a confirmed benign
  diagnostic (with the evidence that the data is valid), or unresolved.
- Interpret severity instead of chasing zero warnings. Never alter correct data, suppress a whole
  class of findings or build a large ignore list to obtain a clean report.

## Generator ownership

When a generator owns an output, it also owns that output's construction integrity: deterministic
output, required output present, input/output identity, and second-run idempotency, all failing
closed while generating. Do not hand-edit generator-owned output, and do not split those checks into
a separate validator. A generator self-check is never gameplay evidence.

## Runtime acceptance

Behaviour is accepted only by observing the named behaviour in the running game, with the producer of
that observation recorded (see `evidence-and-status.md`). Build success, structural PASS, readback
equality, a visible element, a spawned object or the absence of a crash are not substitutes.
