# Knowledge closure

What happens to knowledge after a runtime result, whether it passed or failed.

## Two questions

After non-trivial runtime work, answer both:

1. Did this result establish reusable mechanism knowledge that another agent could otherwise
   rediscover or get wrong?
2. Did it change a capability map's coverage, owner routing, status boundary or cross-capability
   exclusion?

If the answer to (1) is no, record `No new reusable mechanism knowledge.` and do not create a record
just to log a test.

## Classify the result first

- `runtime_verified` — runtime evidence proves the reusable causal contract, its mandatory
  companions, its applicability boundary and its exclusions, for the listed targets.
- `runtime_workaround` — the observed outcome works, but through unresolved compensation, borrowed
  ownership, delayed correction, fallback repair or an unexplained initialization. Preserve it as a
  stable baseline; it does not grant authority over the unresolved edge.
- `runtime_rejected` — the bounded route failed its named behaviour. This is reusable negative
  knowledge, not waste.

A pass validates only the causal edges actually demonstrated, never every implementation detail that
happened to be present.

## Update the smallest canonical owner

- Find the existing owner of the mechanism and extend it when the result extends the same causal
  contract. Create a new record only for an independently reusable mechanism.
- Decide merge versus split by asking: does it explain the same behaviour or failure; must an
  implementer understand both together; can the mechanisms be implemented, reused and runtime-tested
  independently; would combining them force unrelated context? Prefer merge for the first two, split
  for either of the last two.
- Keep one owner per mechanism. Link between records instead of copying a route or failure history.
- Record negative knowledge under the mechanism it constrains, with its attempt, observation, bounded
  conclusion, and what it does not prove. Create a standalone negative record only when no positive
  owner exists.
- Update a capability map only after its owner is updated, and only for coverage, routing or boundary
  changes. A map never absorbs the owner's implementation or evidence narrative.

## Keep the boundaries honest

When updating a record, preserve: observed outcome, causal edges actually proven, which edges are
runtime-supported versus static-supported, compensation or workarounds, unproven ownership or
lifecycle, mandatory companions, applicability boundary, explicitly not-authorized conclusions, and
the acceptance test a new target must pass.

Never widen a boundary because the mechanism "should" generalize, and never convert static evidence
into a runtime claim while editing.
