# Reuse decision record

Complete this before editing source for a non-trivial implementation. It is a working record, not a
published artifact.

```text
Request (observable behaviour):
Route: Blueprint <name>, variant <variant> / capability map / direct owner

Capability 1: <name>
- Causal dimensions that matter (source, target, scope/context, registration/identity, ownership,
  activation/gating, delivery, lifecycle/persistence, UI entry, synchronization, load/override):
- Explicitly not required (neighbouring capabilities):
- Owner record and component:
- Owner status and verified targets:
- Mechanism match: Exact / Related / Partial / Working workaround / No applicable path
- Material delta, if any:
- Mandatory companions being reused:
- Pattern applied, if any:
- Parameters being changed (owner-declared, or declared variable by the established pattern named above):
- Owner's explicitly-not-authorized items that touch this request:
- Known failed routes that apply:
- Target acceptance: runtime_pending / runtime_verified (with producer and observation)
- Acceptance test to run:

(repeat per capability)

Composite result
- Composite mechanism match:
- Composite target acceptance:
- Capabilities routed to Discovery, and the exact unresolved edge for each:
- Generator ownership: which generator owns each changed output:
- Structural diagnostics to run:
- Scope review: task-entry working-tree state recorded? changed files attributable?
- Runtime evidence producer for this task:
- Knowledge closure expected: new owner / extend owner / negative knowledge / none
```

Rules:

- Downgrade Exact to Related or Partial when any required component cannot be reused.
- Never claim reuse while omitting a mandatory companion.
- Record mechanism match and target acceptance as separate results, always.
- No entry in this record authorizes a feature-specific validator; see
  [`../workflow/shared/validation-model.md`](../workflow/shared/validation-model.md).
