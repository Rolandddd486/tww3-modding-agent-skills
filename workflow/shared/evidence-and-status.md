# Evidence discipline and status vocabulary

Shared by every Skill, knowledge record and capability map in this repository.
Read this before claiming that anything is known.

## Evidence discipline

- **Do not guess unknown architecture.** Table names, columns, API and event names, UI hierarchy
  paths, pack paths, key formats and engine behaviour are either supported by inspected evidence or
  unknown. Stop and report when required evidence is missing.
- **Runtime observation is the only evidence of behaviour.** A named behaviour is established when
  someone observes it in the running game and identifies what they saw.
- **Every non-runtime check proves only its own layer.** Source closure, schema conversion,
  structural diagnostics, packing, readback, generator self-checks, a visible UI element, a spawned
  object, a parsed log and "no crash" each prove exactly themselves. None of them promotes a
  behaviour claim.
- **Runtime results are bounded to what was observed.** A pass covers the tested targets, contexts
  and lifecycle steps. It does not extend to untested targets, other factions/cultures, other
  scopes, save/load, multiplayer or later game versions.
- **Failures are evidence too**, bounded the same way: a failed route constrains what it actually
  tested and nothing wider.
- **Conflicts downgrade authority.** When sources disagree, name the conflict, inspect the
  underlying evidence, prefer the most recent valid runtime evidence for behaviour, and reopen the
  affected edge instead of choosing the most convenient account.
- **Known failures remain binding** inside their evidence boundary. Do not retry a route that runtime
  disproved without new causal evidence explaining why the earlier failure no longer applies.
- **Record the producer of runtime evidence.** Every runtime claim names who produced it: a human
  tester, an automated harness, or another explicitly identified producer. Silence, a scope change,
  or a new request is never acceptance.

## Status vocabulary

Exactly these six values are used, at component level, in knowledge records.

| Status | Means | Does not mean |
|---|---|---|
| `runtime_verified` | The named observable behaviour has runtime evidence for the explicitly listed verified target(s), produced by a named producer on a stated date. | That every causal edge was isolated, that untested targets work, or that the mechanism generalizes. |
| `runtime_workaround` | The observed route works well enough to serve as a stable baseline, but one or more material causal edges remain unresolved. | Exact causal authority. It cannot be reused as if the unresolved edge were understood. |
| `runtime_pending` | The component is assembled or statically supported, but its named runtime acceptance has not happened. | Any behaviour claim. |
| `static_only` | Evidence is limited to source, schema, readback, structural diagnostics, tooling or other static inspection. | Any behaviour claim. |
| `runtime_rejected` | The attempted bounded route failed its named runtime behaviour. The record states what was attempted, what was observed, the bounded conclusion, and what is not disproven. | That every variant of the idea is impossible. |
| `superseded` | Retained for historical or provenance value; another identified owner or finding replaced its active authority. | That the content was wrong; only that it is no longer the authority. |

Rules:

- Status is recorded **per component**, not per file. A record may hold a `runtime_verified`
  component next to a `runtime_pending` or `runtime_rejected` one.
- Never change a status to make a record tidier. If the source evidence cannot be expressed with this
  vocabulary, record the gap rather than rounding the evidence up.
- A game/DLC/tool baseline is part of the evidence. When the original evidence did not establish one,
  write `unknown — original evidence did not establish a game-version baseline`. Never infer a game
  patch from a file date or from the current installation.
