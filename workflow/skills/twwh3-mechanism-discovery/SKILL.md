---
name: twwh3-mechanism-discovery
description: "Establish material causal closure for a declared Total War: Warhammer III capability contract before minimizing the implementation. Use when no knowledge record applies to a capability, when a Related, Partial or working-workaround route leaves a material causal edge unresolved, when evidence conflicts, or when runtime behaviour remains unexplained. Preserve neighbouring Exact mechanisms, consume evidence at its real granularity, and use discriminating probes only for bounded unresolved edges. Do not use merely because an Exact mechanism has a new, runtime-pending target."
---

# Discover unknown TWW3 mechanisms

Links in this Skill are relative to the folder that contains this file.

Read first, and follow them as part of this Skill:

- [`../../shared/evidence-and-status.md`](../../shared/evidence-and-status.md)
- [`../../shared/validation-model.md`](../../shared/validation-model.md)
- [`../../shared/knowledge-closure.md`](../../shared/knowledge-closure.md)
- [`../../shared/external-evidence-and-donors.md`](../../shared/external-evidence-and-donors.md)

Entry point: the decision produced by
[`../twwh3-validated-path-reuse/SKILL.md`](../twwh3-validated-path-reuse/SKILL.md), or, failing that,
[`../../../knowledge/INDEX.md`](../../../knowledge/INDEX.md) to establish the match boundary first.

## Governing principle

**Research completely. Implement minimally.**

Closure comes before minimality. A plausible or likely-runnable route is not closure. This does not
mean exhaustive research: source counts are not a stopping rule. One donor can close a mechanism;
several sources can still leave a registration, ownership, context, lifecycle, delivery or UI edge
unresolved.

## Unit of work

The research unit is **one declared capability contract**, not a broad object label such as "Hero",
"building" or "UI". Record the parent Blueprint or capability map when one applies, the capability's observable
behaviour and causal boundary, and the neighbouring capabilities that are explicitly not required. A
composite request may open several bounded tracks while leaving Exact capabilities untouched.

Keep composition explicit. A structural contract (for example, a usable skill tree) owns definitions,
topology, acquisition, presentation and mandatory registration; it does not absorb the internals of
downstream effect or item consumers. Conversely, a contract declared as "skill → army-wide effect"
includes both acquisition and delivery. File or table adjacency does not set the boundary.

Preserve every verified invariant and failed-route exclusion while working. Related and Partial are
not permission to redesign a settled foundation.

## Phase 1 — material causal closure

Define the requested observable behaviour and recover the complete causal structure that produces it.

1. Inspect relevant existing knowledge — the kit's library, including its
   [patterns](../../../knowledge/patterns/README.md), and, when the host project keeps one, its own
   knowledge folder (by default `tww3-knowledge/`) — and the matched record, if any.
2. Freeze any validated foundation and name the exact unknown delta.
3. Consume focused external guidance for what it actually supplies (see the shared external-evidence
   document).
4. Inspect current game data, schema, scripts, UI definitions and text with the smallest targeted
   query that answers the question. Broad bulk export is a fallback, not the default.
5. Inspect enough donor evidence to separate mechanism invariants from donor-specific or incidental
   structure.
6. Account for every plausibly material causal layer as `VERIFIED RELEVANT`, `CHECKED — NOT INVOLVED`,
   `NOT APPLICABLE` with a reason, or `UNRESOLVED`:
   definition; associations and junctions; activation and gating; delivery and application; scope and
   context; script and events; persistence and lifecycle; registration and identity; UI and
   presentation; load, build and override behaviour.
7. If a critical edge is still unresolved, continue focused discovery or design a discriminating
   probe once the analysis has narrowed the edge.

For data mechanisms, do not stop at a definition row: determine whether junctions, ownership, scope,
consumers, registration, script support and text are material. For UI mechanisms, visual similarity
is weak evidence: account for hierarchy, parent and container ownership, templates, reference
closure, context, callbacks, interaction state, runtime registration, lifecycle and synchronization.
Component visibility does not prove layout; layout does not prove interaction; interaction does not
prove business ownership.

Record the requested behaviour, the authority of any validated foundation, the unknown delta,
material layers, source roles, donor invariants, unresolved edges, and the required runtime
observation.

## Phase 2 — evidence-backed reduction

Begin only when the behaviour has material closure, no unresolved edge can change implementation
structure, companions are known, and donor-specific complexity is separated from invariants.

For every donor, guide, vanilla or project layer you omit, record why: donor-specific,
presentation-only, not applicable, replaced by an independently understood equivalent, or otherwise
unnecessary. This is evidence-backed reduction, not speculative minimalism. Then implement the
smallest change that preserves the established closure.

Use a bounded early stop per capability once you can state its `PROVEN` edges, `UNRESOLVED` edges,
exact `REUSE AUTHORITY` and what remains `NOT AUTHORIZED`.

## After an unexplained runtime failure

Do not implement another variant from intuition. First:

1. record the exact failure and its proof boundary;
2. identify the hypothesis falsified or weakened;
3. reopen the affected closure and the known failed routes;
4. re-read focused external guidance that can inform that edge;
5. inspect targeted current game data, schema, script, UI and text evidence;
6. generate materially different hypotheses while ambiguity remains;
7. choose evidence or a discriminating probe that separates them.

If a suspected layer already matches a confirmed working reference and runtime still fails, record
what was compared, mark that layer checked for this hypothesis, freeze speculative edits to it, and
expand to adjacent layers. Recreating rows, renaming keys, changing values blindly or changing
several layers at once is not progress.

## Discriminating probes

Use a probe only after analysis narrows the problem to a specific unresolved edge. State the stable
baseline, the exact delta, the competing explanations, the observation expected under each, and the
conclusion boundary. Prefer one causal change at a time. Do not implement a broad speculative patch
when a smaller probe can separate missing-junction, gating, delivery, scope, script, registration,
lifecycle or stale-output hypotheses.

## Prohibited shortcuts

- Assuming one table, callback, donor row or tutorial controls the whole mechanism.
- Copying the first vanilla or community example without checking hardwired context and companions.
- Inventing keys, tables, scopes, events, callbacks or relationships.
- Reducing a donor before proving its relevant route.
- Broadening a partial result, or overwriting a validated route with generic advice.
- Presenting unknown causal links as settled, or using a tooltip, visible component, spawn, parse,
  build or no-crash result as proof of the requested behaviour.

## Close out

Record the recommended next action: reuse, more discovery, minimal implementation, discriminating
probe, runtime validation, or blocked. After a runtime result, follow
[`../../shared/knowledge-closure.md`](../../shared/knowledge-closure.md) — including for failures,
which are recorded as bounded negative knowledge.
