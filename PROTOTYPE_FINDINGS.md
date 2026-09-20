# Prototype findings

What building this prototype actually exposed. Problems are recorded here, not smoothed over.

## Workflow

- **The generalized Skills keep the evidence discipline.** Two axes (mechanism match vs target
  acceptance), the five match classes, causal-path vs workaround, closure-first discovery, layer
  accounting, bounded early stop and the debugging escalation all survived generalization without
  needing project context.
- **De-duplication worked and shrank the text.** Rules that appeared in both source Skills — evidence
  labels, validation responsibilities, knowledge closure, donor handling — now exist once in
  `workflow/shared/`. The two Skills are roughly 130 and 140 lines against source Skills of ~550 and
  ~360. No rule had to be copied into both to stay understandable; short reference lines were enough.
- **Removing the curated course corpus, the vendor tooling mandate and deployment rules left no
  gap.** Each was either a project convenience or a project permission. The one thing that needed a
  replacement was the evidence-ranking slot the course occupied, now a plain type-ordered preference
  in `external-evidence-and-donors.md`.
- **Skill boundaries stayed clear**: reuse routes and classifies; discovery closes unknown edges.
  Escalation reads naturally because both Skills point at the same shared documents.
- **The validator prohibition needed no softening.** Written as an absolute with no exception
  taxonomy, it did not collide with any other workflow rule.
- **Open issue:** the shared documents are referenced by relative paths. That is fine in a repository
  but will need a different mechanism if Skills are ever distributed standalone to an agent runtime.

## Status and schema

- **All eight pilots fitted the six-value vocabulary** — but only because status is per component. At
  record level, at least four pilots would have been misrepresented: the building chain mixes a
  strong contract with a one-sentinel landmark extension; the native-panel record is verified for the
  first open and pending for every later lifecycle step; the database-load record is verified for
  loading and rejected as static evidence; the battle-identity record holds a verified contract next
  to a rejected earlier route. **Per-component status is mandatory, not optional.**
- **No status had to be added.** One case tested the edge: a design decision to reject a working
  route ("it works, but we chose otherwise"). That is not `runtime_rejected`; it was recorded as a
  note inside negative knowledge, flagged as a design preference rather than a failure. If more such
  cases appear, they need a distinct label rather than sharing the failure vocabulary.
- **Every pilot had to write `unknown — original evidence did not establish a game-version
  baseline`, except one** (which recorded only "current local build on that date"). This is the
  single biggest schema problem: eight records describing a live, patched game and not one usable
  version baseline. It cannot be fixed by migration — only by capturing the baseline at observation
  time in future work.
- **`explicitly not authorized` is the most valuable field.** Writing it forced explicit limits that
  the source often carried only implicitly: that a cap observation does not identify which cards
  survive, that landmark reuse rests on one sentinel, that lifecycle coverage is absent.
- **The `[runtime]` / `[static]` edge tagging worked and was uncomfortable in a useful way.** For
  most pilots the majority of the chain is `[static]`, with one or two runtime-isolated edges. The
  building and ability records are unusually strong because the project ran real A/B comparisons.
- **Provenance as categories, not bodies**, removed all local paths without losing meaning.

## Knowledge

- **Audit classifications held at migration**: six contracts, one component, one negative record.
  None had to be downgraded on closer reading — the audit's earlier downgrades (done while writing
  the matrix) appear to have absorbed the optimistic cases.
- **Source records often hold more than one mechanism.** The battle-identity source also contains a
  panel refresh contract and a reward-ordering chain; the building source also contains a runtime
  coverage-lifecycle policy; the garrison source also contains building topology. Splitting was
  necessary and easy to justify, but it means "one source file = one public record" will not hold as
  batches grow.
- **One migrated record is still noticeably project-shaped**: the static HUD panel lifecycle depends
  on a whole-file override of a game layout file. The contract is genuinely reusable, but any user
  must regenerate that override themselves, and mod compatibility is a real risk. It is published
  with that dependency stated rather than hidden.
- **Two records carry identifiers that were not re-verified** against a current installation (the
  effect keys in the ability/attribute record, and the table names throughout). They are causal, so
  they were kept, with the caveat written into the record.

## Routing

- **A gap appeared during the first walkthrough**: the knowledge index did not mention the capability
  maps at all, so a broad goal could enter the index and never find the decomposition. Fixed by
  adding a short routing header to `knowledge/INDEX.md`. This is exactly the kind of break that a
  manually maintained index invites.
- **Hero map:** expresses all three labels cleanly. Two capabilities have migrated owners, seven are
  `KNOWN_SOURCE_NOT_MIGRATED`, five are `UNKNOWN`. It states plainly that end-to-end hero creation is
  not covered.
- **Campaign panel map:** expresses one known architecture with migrated owners and marks
  alternatives UNKNOWN, including formal engine registration, other providers and save/load.
- **Do we need executable goal/task Skills yet?** **No — not justified by the prototype.** The
  capability maps plus the generic reuse Skill already produce the correct routing behaviour, and the
  coverage is too incomplete for any goal Skill to be honest. A goal Skill today would mostly restate
  the map while implying completeness.
- **Manual index is fine at eight records** but already required one hand fix; at roughly 20–30 it
  will need either a convention or a generation step. Not automated now, by instruction and by
  preference.

## Provenance and publication

- Scans found **no local paths, account names, deployment destinations, secrets or credentials** in
  committed content.
- No bulk game content: no vanilla rows, script bodies, layout files, decoded structures, assets or
  packs. Game table, column, event, effect and key names are kept where causal.
- No reproduced third-party content: community mods and external discussions appear, if at all, as
  bounded findings, and the pilot set was deliberately chosen to avoid records that quote others.
- `provenance/SOURCES.md` was **not** created: no pilot claim depends on an external source.
- **Remaining blockers for publication**: license and content policy (undecided); missing game/DLC
  version baselines; records whose evidence environment included a third-party overhaul or a
  whole-file game-file override; the unverified identifiers noted above.

## Architecture

| Proposed layer | Verdict from this prototype |
|---|---|
| Workflow / methodology | **Validated.** Generalizes cleanly and gets smaller when shared rules are written once. |
| Mechanism knowledge | **Validated**, provided status is per component and the "not authorized" field is mandatory. |
| Schemas | **Validated**, with one gap: no field forced a version baseline to exist in the first place. |
| Capability maps | **Validated**, with a routing fix needed so they are reachable from the index. |
| Provenance | **Validated at this size.** A single manifest was enough; a source registry was not needed yet. |
| Goal-oriented task Skills | **Deferred.** Not justified by current coverage. |
| Tooling layer | **Deferred.** Nothing in the migration required tool code; the workflow describes tool roles without depending on them. |
| Project-profile / configuration layer | **Not needed yet.** One sentence — the host project supplies its own permissions, paths, prefixes, commit policy and runtime-testing responsibility — covered every case. |
| Examples layer | **Not needed yet.** Nothing in the pilot set had to become an example to stay honest. |
| Validators, CI, generated index | **Not created**, by policy and because nothing needed them at this size. |

**Signs of overengineering to watch**: four shared documents for two Skills is close to the limit
where a reader must jump between files; if a third Skill does not appear, merging `knowledge-closure`
into the reuse Skill and keeping the other three may read better.

**Biggest real risks going into any next round**: missing version baselines, dependence on
third-party context in several audited records, and index maintenance once the record count grows.
