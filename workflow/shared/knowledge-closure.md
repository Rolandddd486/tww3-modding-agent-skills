# Knowledge closure

What happens to knowledge after a runtime result, whether it passed or failed.

## Two questions

After non-trivial runtime work, answer both:

1. Did this result establish reusable mechanism knowledge that another agent could otherwise
   rediscover or get wrong?
2. Did it change a Blueprint's or capability map's coverage, owner routing, status boundary or
   cross-capability exclusion?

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

## Where knowledge is written

- **In a mod project that uses this kit**, write new and updated records into the project's own
  knowledge folder — by default `tww3-knowledge/` at the project root — using
  [`../../schemas/knowledge-record.md`](../../schemas/knowledge-record.md), and add a row to that
  folder's `INDEX.md`. Never edit the installed copy of the kit: an update replaces it.
- When a project result extends a kit record — a new verified target, a new negative route, a wider
  boundary earned by runtime evidence — write it as a project record that links the kit owner it
  extends, and tell the user it may be worth contributing to the kit.
- **When the working repository is the kit itself**, its own records are the owners; follow the kit's
  contribution guide.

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
- Update a Blueprint or capability map only after its owner is updated, and only for coverage,
  routing or boundary changes. Neither absorbs the owner's implementation or evidence narrative.

## Capture the environment baseline at observation time

Record the material environment **as it is known when the observation happens**. Reconstructing it
later is unreliable, and most historical knowledge in this repository has already lost it.

Capture, where each is material to the result:

- the game build or patch identifier in use;
- required DLC;
- the version of any tool whose behaviour is part of the evidence;
- any third-party mod present in the tested environment, with its version if known, and whether its
  presence was part of the test or merely incidental.

Rules:

- `unknown` is a valid entry and is preferable to a guess.
- A date is not a game version. A tool version is not a game version.
- Do not add version fields that are not material to the result.
- The baseline bounds the evidence; it never proves behaviour.
- Do not build a compatibility matrix or version database from these entries.

## Authority, not evidence, changes when an owner is replaced

When a new result replaces an existing owner's route, the old owner keeps the evidence status it
earned and changes **authority state** to `superseded`, naming the successor. When the originating
project simply retires an item with no successor, the authority state is `retired_source`. Neither is
an evidence downgrade, and neither means the mechanism was disproven.

## Keep the boundaries honest

When updating a record, preserve: observed outcome, causal edges actually proven, which edges are
runtime-supported versus static-supported, compensation or workarounds, unproven ownership or
lifecycle, mandatory companions, applicability boundary, explicitly not-authorized conclusions, and
the acceptance test a new target must pass.

Never widen a boundary because the mechanism "should" generalize, and never convert static evidence
into a runtime claim while editing.
