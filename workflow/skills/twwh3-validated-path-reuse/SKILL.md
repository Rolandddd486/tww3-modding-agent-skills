---
name: twwh3-validated-path-reuse
description: "Route non-trivial Total War: Warhammer III mechanic work through capability decomposition, canonical knowledge owners, and separate target acceptance. Use when creating or substantially modifying an object, system or mechanic, adapting a working mechanism to a new source, target, scope, registration, ownership, lifecycle, UI entry, delivery, persistence or synchronization context, or diagnosing a repeated failure that has a runtime precedent. Reuse an Exact mechanism even when a new target is runtime pending; send only material causal deltas to Discovery. Do not use for text-only edits, documentation formatting, registration-preserving asset swaps, or numeric changes inside an already validated route."
---

# Reuse validated TWW3 paths

Links in this Skill are relative to the folder that contains this file.

Read first, and follow them as part of this Skill:

- [`../../shared/evidence-and-status.md`](../../shared/evidence-and-status.md) — evidence discipline and status vocabulary
- [`../../shared/validation-model.md`](../../shared/validation-model.md) — validation responsibilities, scope protection, validator prohibition
- [`../../shared/knowledge-closure.md`](../../shared/knowledge-closure.md) — what to record after a runtime result
- [`../../shared/external-evidence-and-donors.md`](../../shared/external-evidence-and-donors.md) — external sources and donor handling

## The rule

**Reuse only the causal contract that evidence actually proves; investigate every material delta.**

Ask first: *does a knowledge record own the exact causal edge this request needs?* A similar
player-visible result elsewhere is not architectural authority.

## Route the task

1. **State the observable request** and enumerate the capabilities it requires. For each, state the
   causal dimensions that matter: source, target, scope and context, registration and identity,
   ownership, activation and gating, delivery, lifecycle and persistence, UI entry and interaction,
   synchronization, load and override behaviour. Name neighbouring capabilities that are explicitly
   not required. If the request builds on something already in the user's project that no record
   describes — an existing skill, unit or effect — inspect it in the project before routing; if its
   files are not available to you, ask for them rather than assume how it was built.
2. **Read [`../../../knowledge/INDEX.md`](../../../knowledge/INDEX.md)**, the kit's library. When the
   host project keeps its own knowledge — by default `tww3-knowledge/` at the project root — also read
   its `INDEX.md`, and its `PROJECT.md` for the project's paths, tools, naming rules and who tests in
   game. Project records own the mechanisms they record exactly as kit records do; when the two
   disagree, treat it as an evidence conflict.
3. **For a composite feature goal**, open its Composition Blueprint
   ([`../../../knowledge/blueprints/README.md`](../../../knowledge/blueprints/README.md)) before any
   owner: choose the goal variant, then route each capability the Blueprint marks required for that
   variant, plus each composition group's chosen members. Where no Blueprint exists, use the
   applicable capability map. **For a narrow request whose capability is explicit**, go straight to
   the owner record. Open a Blueprint only for the rows of a carrier or part that is itself new — a
   new technology, a new skill. Blueprints and capability maps route; they carry no mechanism
   authority. A Blueprint's coverage value is not a match class; it tells you where to look.
   `COVERED` and `PARTIAL` name an owner whose boundary you still compare with your target (step 4).
   `DONOR_ONLY` and `UNKNOWN` mean no owner covers the capability as a whole, so it starts as **No
   applicable path**, with Discovery at the donor the Blueprint names. When a pattern classifies the
   specific edge more precisely — for example as Related, because its family is proven at another
   scope — the pattern's classification of that edge wins.
4. **For each capability**, find its match class (below). Open the owner and its mandatory related
   reading only — do not scan the whole library. When an owner proves the route for a different
   payload, target set, carrier or context than yours, read the
   [pattern](../../../knowledge/patterns/README.md) that abstracts it before classifying the change.
   A dimension the pattern lists as variable, with its evidence, is a target parameter, not a material
   delta. Delivering any ability, attribute, on-hit state or stat to units through an effect is
   covered by [`unit-payload-delivery`](../../../knowledge/patterns/unit-payload-delivery.md).
5. **From each owner, extract**: observable behaviour; causal edges actually proven and which of them
   are runtime-supported versus static-supported; mandatory companions; applicability boundary;
   explicitly not-authorized conclusions; negative knowledge; parameterizable dimensions; the
   acceptance test for a new target.
6. **Record two independent results per capability**: `mechanism match` and `target acceptance`.
   Composite mechanism routing is Exact only when every required mechanism is Exact — even if one or
   more targets are runtime pending.

## Match classes

### Exact

A record owns the complete requested causal contract inside its applicability boundary.

- Reuse the complete route and every mandatory companion.
- Parameterize only the dimensions the owner declares parameterizable, or that an **established
  pattern** abstracting that owner lists as variable, with evidence. For those dimensions only, the
  pattern overrides the owner's general wording ("other phases, unit sets … not authorized"); every
  other limit of the owner still applies. Changing one of these dimensions does not downgrade the
  mechanism, and the new value is a runtime-pending target.
- The new target is `runtime_pending` until the owner's acceptance test passes. Do not add it to the
  owner's verified targets early.
- Do not reopen Discovery merely because the target is new.

### Related

The record covers the foundation, but the change introduces or may introduce a material causal
delta: a different registration or owner, consumer or junction type, scope or context, topology,
lifecycle, UI entry or interaction, persistence or synchronization contract, mandatory companion, or
unproven donor-specific structure.

- Reuse the verified foundation without redesign; investigate only the changed dimensions.
- A new target alone is not Related when every changed field is declared parameterizable and no
  causal dimension changes.

### Partial

Only part of the requested route or target is validated. Reuse the verified portion, preserve every
unresolved portion as unresolved, identify the evidence that would close it, and escalate only that
edge.

### Working workaround

Runtime proves the visible outcome, but the architecture depends on unresolved compensation or
ownership. Preserve the working baseline, reuse only the explicitly proven edges, and route any
decoupling, reproduction, port, extension, ownership change or sibling mechanism through Discovery
of the affected edge. Do not remove the workaround before its replacement earns its own runtime
proof.

### No applicable path

Do not invent, approximate or force an unrelated record onto the task. Identify the bounded reusable
components and every material unknown, then use Discovery before implementing.

## Freeze what is proven

- Preserve the full proven foundation, including mandatory companions — not only its visible data, script or UI layer.
- Treat proven invariants as frozen dependencies, not redesign opportunities.
- Treat object-specific keys, values, art, text and contexts as parameters only when the owner says
  so; otherwise they are possible material deltas.
- Read and enforce the owner's negative knowledge.
- Never generalize one target's pass beyond the behaviour the evidence supports.

## Record the decision

Before editing for a non-trivial implementation, complete
[`../../../schemas/reuse-decision-record.md`](../../../schemas/reuse-decision-record.md) and give it to
the user with your plan. Downgrade
Exact to Related or Partial when any required component cannot be reused; never claim reuse while
omitting a mandatory component.

When required capabilities still need Discovery, present the routing result first: what is reusable,
what only a donor shows, what is unknown, the Discovery you propose and the questions only the user
can answer. Then complete the decision record once Discovery has closed the route.

## Implement and stop

1. For Exact reuse, implement the complete reused foundation plus only declared target parameters.
   For every other class, close the material delta first, then implement the smallest
   closure-preserving change.
2. Follow the validation model: structural diagnostics for what they cover, generator ownership for
   generated output, changed-file and diff review for scope, runtime for behaviour. Create no
   feature-specific validator.
3. Run only the applicable generators, build, structural diagnostics, readback and the required
   runtime observation.
4. Report `mechanism match` and `target acceptance` separately, and name the producer of any runtime
   evidence. Exact plus runtime pending means reuse without Discovery plus the owner's acceptance
   test; it never means the target is already validated.
5. Stop expanding research when the requested behaviour has material causal closure, no unresolved
   edge can change implementation structure, companions are known, donor-specific complexity is
   separated from invariants, and the next action has a clear evidentiary basis.

After runtime, follow [`../../shared/knowledge-closure.md`](../../shared/knowledge-closure.md).

## When a runtime result fails

An explained, deterministic failure may receive its smallest direct fix. After the first
**unexplained** runtime failure, do not produce another variant from intuition: record the exact
failure and its proof boundary, identify the falsified hypothesis, reopen the affected closure, and
escalate to Discovery for that edge.
