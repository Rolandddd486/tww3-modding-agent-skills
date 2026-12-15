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

---

## Batch 2 stress-test findings

Batch 1 deliberately migrated clean knowledge. Batch 2 deliberately migrated difficult knowledge:
mixed statuses, a workaround, a pending path, static-only evidence, a retired record, a third-party
environment, and one source document holding many mechanisms. Total knowledge records: 18.

### Source stability

- `batch_2_staging_baseline`: `dec347807677a4e23ae4f880de131692830c793d` (clean).
- `batch_2_canonical_baseline`: `c4efcb7e775bdcea4e4937608f916d8c53911fb8`.
- The canonical project had already moved twice since Batch 1 (`0da29e2` → … → `c4efcb7`) before this
  batch started, which is exactly the hazard Batch 1 reported. Freezing removed it: every record was
  read with `git show <frozen commit>:<path>`, never from the live working tree.
- Two baseline effects appeared immediately, and both were useful rather than obstructive:
  - one selected source **no longer exists** at the canonical baseline (retired by the source
    project), so it was migrated from the staging baseline and recorded as superseded;
  - one selected source is **uncommitted** in the canonical project, so it has no deterministic
    canonical snapshot and was also taken from staging.
- No newer canonical content was adopted after the freeze.

### Status vocabulary

| Status | Exercised by a public record? | Worked cleanly? | Issue |
|---|---|---|---|
| `runtime_verified` | yes (8 of 10 records) | yes | none |
| `runtime_workaround` | yes (tool-service resource pressure) | yes | The distinction between "observed under one controlled change" and "causal path" was expressible, but it lives in prose inside the component's observation. A structured "unresolved edge" line would be clearer. |
| `runtime_pending` | yes (mercenary pool D, effect bundle B, direct equip B, attitude C) | yes | none |
| `static_only` | yes (presentation record; two components elsewhere) | yes | none |
| `runtime_rejected` | yes (mercenary zero-stock, direct data route, faction set for a start-position character) | yes | none |
| `superseded` | yes, twice, in two different senses | **partly** | See the ambiguity below. |

**Ambiguity found in `superseded`.** Two genuine cases appeared and they are not the same thing:

1. *Contract superseded by a better contract in the same record*: the shared-set disabling approach
   was replaced by faction-scoped substitution. The supersession field handled this exactly as
   intended.
2. *Record retired by the source project*: the tool-service record was deleted from the canonical
   project and its guidance folded into that project's internal governance. There is no public
   successor owner. Writing "superseded" here risks implying that another public record replaces it,
   which is false.

Recorded rather than patched: no new status was added. The second case was written as a supersession
note that explicitly says there is no active owner elsewhere. If a third such case appears, the
schema needs a distinction between "replaced by X" and "retired at source".

### Schema

- **10 of 10 records migrated with no schema change.** No field was added, renamed or removed.
- **Schema changes considered and rejected:**
  - *A `confound` field.* The direct-equip record needed to say "verified, but never isolated from a
    script fallback". A status qualifier plus a named confound line inside the component did the job.
    Rejected as premature: one case.
  - *A `producer` field at record level.* One record's evidence comes from an automated harness
    rather than a human tester. The component's observation line already carries the producer, as the
    evidence rules require. Rejected.
  - *A `retired_at_source` status.* See the ambiguity above; one occurrence is not enough.
- **Multi-mechanism split:** one source document produced three public records, with two claims folded
  in as components and three deliberately not migrated. The split was straightforward to justify and
  the manifest records each decision. Nothing in the schema resisted the split; the difficulty is
  editorial, not structural.
- **Still not cleanly representable:** the *relationship between records* from one source. Three
  records now share an origin and a character, and a reader of one has no structural way to see the
  other two. Cross-links are prose. This is the first real candidate for a future schema addition,
  and it will get worse as more multi-mechanism sources are split.

### Evidence boundaries

- **Portability confirmations:** 9 of 10 matched the audit's classification.
- **Substantive downgrade (1):** direct equip. The audit called it a portable component; migration
  demoted its claim to "verified for the combined configuration", because every test ran with a
  script fallback present. The mechanism may well be the junction alone, but the evidence does not
  say so.
- **Reclassification (1):** the presentation record was audited as project-only. Stripped of project
  content, its static observations (icon override path, icon sizes, description ownership, multiple
  localisation providers) are genuinely reusable. Its usefulness rose; its evidence did not.
- **Third-party dependency:** the campaign-select record was verified only with a front-end overhaul
  mod active. The data chain is vanilla-shaped and two vanilla factions use the same relationship, so
  the dependency is *believed environmental* — but it was never tested without that mod, and the
  record says so in those words.
- **Pending and static knowledge proved usable.** The presentation record carries no behaviour claim
  yet still tells a reader where skill text and icons come from and which trap to avoid. The mercenary
  record's pending component is what stops a reader assuming the button appears before any award.

### Version baseline

- Known baseline: **1 of 10** (the tool-service record pins the tool version, not the game version).
- Unknown baseline: **10 of 10 for the game version.** Across both batches: 18 records, 0 with a
  game-version baseline.
- **Is it blocking reuse?** Not for reading, but it is now clearly blocking *publication*: a public
  reader cannot tell whether a UI hierarchy, effect key or engine behaviour still applies. The fix is
  procedural — capture the baseline at observation time — and cannot be retrofitted honestly.

### Index

Routing defects found while adding 10 records: **3**.

1. *Missing route:* the index had no entry point for capability maps (found in Batch 1's walkthrough,
   fixed then; re-verified here).
2. *Ambiguous search terms:* "skill" now appears in five records (load closure, parent-army delivery,
   node substitution, direct equip, presentation). A narrow query for "skill" alone no longer lands
   on one owner. Mitigated by writing distinguishing terms per row, not by changing the schema.
3. *Capability-map inconsistency:* the hero map listed trait/immortality as not migrated after those
   records existed. Fixed by hand while updating the map.

All three were caught by reading, not by tooling. At 18 records the manual index is still workable but
the second defect is the scaling signal: term collisions, not row count, are what will break it.
Generated indexing is **not yet** justified; one more batch at this rate probably makes it so.

### Capability maps

- **Hero:** updated. Six capabilities now have migrated owners (load closure, parent-army delivery,
  trait, immortality, node substitution, direct equip). Its conclusion is unchanged and explicit:
  creating a hero end to end is still not covered, and none of the new owners creates a hero or a
  tree.
- **Campaign panel:** unchanged. Nothing in this batch touched panel architecture.
- **No third map was created.** Four of the new records (mercenary pool, effect bundle, campaign
  select, attitude) belong to domains with no map, and none of them needed one: each is a narrow
  capability reachable directly from the index. A map earns its place only when a goal is composite
  and its capabilities are scattered.

### Task Skills

**Still no.** The routing evidence did not change in their favour:

- the narrow walkthroughs continue to hit owners directly from the index;
- the hero map's coverage got *better* without becoming complete, so a "create a hero" Skill would
  still have to paper over three unknown capabilities;
- the new records are mostly single-capability, which is precisely what does not need orchestration.

What did appear is a weaker argument for something else: several records now share a source and a
subject, which is a knowledge-linking problem, not a task-Skill problem.

### Architecture verdict

| Layer | Verdict |
|---|---|
| Workflow Skills | **Stable.** Untouched this batch; nothing in the difficult sources needed a workflow change. |
| Shared rules | **Stable.** The evidence rules absorbed a harness producer and a workaround without amendment. |
| Status vocabulary | **Viable but needs more scale.** Six statuses covered every real case, with one genuine ambiguity in `superseded`. |
| Record schema | **Stable for single mechanisms; stressed across related records.** No field changes needed, but sibling records from one source have no structural relationship. |
| Knowledge owner granularity | **Viable but needs more scale.** The 3-way split worked; the judgement about what not to migrate (thin claims, project business, a different mechanism) was the hard part and is not yet guided by a rule. |
| INDEX | **Viable but needs more scale.** Three defects, all hand-fixed; term collisions are the first real scaling limit. |
| Capability maps | **Stable.** Coverage improved honestly; no new map needed. |
| Provenance | **Stable.** Frozen baselines removed the Batch 1 hazard outright, and the manifest absorbed splits, rejections and retired sources. |

**Biggest open risks after Batch 2:** no game-version baselines anywhere; no structural link between
records split from one source; and one unresolved semantic overload in `superseded`.

## Schema refinement after Batch 2

A narrow pass that changed representation only. No new knowledge record was migrated, no source
repository was read or modified, and no source fact from Batch 1 or Batch 2 was revised.

### 1. Evidence status and authority state are now two axes

Batch 2 ended with one unresolved overload: `superseded` was sitting in a vocabulary that otherwise
answered "what was observed?", while actually answering "is this still the owner?". The two real
cases it had to cover were not the same thing, and neither was an evidence claim.

The vocabulary split in two:

- **Evidence status** (per component): `runtime_verified`, `runtime_workaround`, `runtime_pending`,
  `static_only`, `runtime_rejected`. Five values, `superseded` removed.
- **Authority state**: `active`, `superseded` (**must** name `superseded_by`), `retired_source`
  (the source lifecycle ended; nothing was disproven and no successor is asserted).

The axes are independent, and the combinations that forced the split are now expressible:

| Case | Evidence | Authority |
|---|---|---|
| Shared-set branch disabling | `runtime_verified` — it worked | `superseded` by components A and B of the same record |
| Pack-tool service workaround | `runtime_workaround` — unchanged | `retired_source`, successor **none** |
| Zero-stock pool hiding | `runtime_rejected` — it did not work | `active` — still the current, correct negative knowledge |

The third row is the one that proves the split was needed: a rejected route is live authority. Under
the old single vocabulary that sentence could not be written.

Resulting distribution across 18 records: 17 `active`, 1 `retired_source`, 0 whole records
`superseded` — supersession appeared only at component granularity, which was not predicted.

### 2. Related records

Batch 2 split one source into three records and the only way back between siblings was the
provenance manifest — a routing defect dressed as provenance. An optional `Related records` section
now exists, on five records. It opens with an explicit disclaimer that it is navigation and asserts
no dependency, which keeps it distinct from `Mandatory companions`. Nothing was promoted from
navigation to dependency in either direction.

### 3. INDEX routing metadata

The flat `Domain / search terms` column was replaced by domain sections plus a
**capability → observable behaviour → status → record** row shape.

Raw text matching barely moved, and that is the honest result: the words are still there. What
changed is whether a match is *decidable* without opening records.

| Query | Rows matched, before → after | Decidable from the INDEX alone? |
|---|---|---|
| `skill` | 6 → 6 | before: no — six comma-separated keyword lists. after: yes — six distinct capabilities under three domains |
| `hero skill` | 1 → 1 | after: routed by the hero capability map, which the INDEX header names first |
| `UI` | 2 rows tagged `UI` (3 further UI records untagged) → a 4-row UI section | before: no — three UI records could not be found by the word. after: yes; the immortality record stays under Characters because its subject is a character mechanism with a UI layer |
| `campaign panel` | 3 → 3 | partly: three different panel capabilities, distinguishable by behaviour but genuinely close |
| `recruitment` | 3 → 3 | yes — pool registration, card hiding in a recruitment panel, and a unit that is explicitly *not* recruitable |
| `building` | 2 → 2 | yes — chain topology versus counting owned buildings for an effect |
| `effect` | 3 → 3 | yes — delivery to an army, faction-wide reconcile, campaign-select presentation |
| `ancillary` | 1 → 1 | yes |
| `post-battle target` | 1 → 1 | yes |

Collisions before: 5 queries returned more than one row with no structural way to choose.
Collisions after: 1 query (`campaign panel`) still returns near-neighbours; the remaining four are
resolved by the capability column, not by fewer matches.

Unresolved: `UI` is a domain, not a capability, and four unrelated mechanisms live under it. A larger
set will need a second axis inside UI (entry point, panel lifecycle, in-panel content) rather than a
longer list. The INDEX stays manual; at this size a generator would hide that problem rather than
solve it.

### 4. Version and environment baseline

Component evidence now carries an environment baseline — game build/patch, required DLC, tool
version, third-party dependency and version — captured **at observation time**. Knowledge closure
requires it going forward.

Nothing was reconstructed. All 18 migrated records carry
`unknown — original evidence did not establish a game-version baseline`, because the frozen sources
recorded dates and tool versions but never a game version, and a date is not a version. The rule is
explicit that a baseline bounds evidence and never proves behaviour, and that an unknown baseline
stays unknown.

### 5. Walkthroughs

Five scenarios were traced through the repository as an agent would.

| Scenario | Path taken | Result |
|---|---|---|
| A route was replaced by a better one | status doc → authority table → faction-scoped record, component D-hist | correct: successor named, evidence retained, explicitly contrasted with `runtime_rejected` |
| A workaround whose source project dropped it | INDEX tooling row → record → Authority lifecycle | correct: `retired_source`, "successor: none", and a statement that nothing was disproven |
| One of three records split from one source | any sibling → Related records | correct: all three cross-link, and the disclaimer stops the links reading as requirements |
| Ambiguous query `skill` | INDEX → Characters/Effects/UI sections | correct target chosen from the capability column without opening a record |
| Broad goal "create a hero" | INDEX header → hero capability map | unchanged and still correct: the map decomposes and marks what is not covered |

No walkthrough required a fix. Two small defects were found and repaired while tracing: the rewritten
INDEX had dropped the word "hero" from the parent-army row (restored, with a pointer to the hero map
under the Characters section), and two negative-knowledge entries used "superseded" as prose where it
now reads as a lifecycle state (reworded to "replaced").

### 6. Architecture conclusion

- **Does the schema now represent real knowledge lifecycles honestly?** Yes, for every case in the
  current 18. The split removed the one overload Batch 2 identified and did not introduce a new
  forced choice. The untested case is a record superseded by a *different* record; only a
  same-record, component-level supersession has occurred so far.
- **Is routing good enough to scale past ~20 records?** To roughly 40, yes. Past that, the
  single-level domain sections will collide — `UI` already shows the shape of that failure. The
  answer is a second axis within a domain, still manual.
- **What is still the weakest part?** Evidence provenance density. The baseline field is now
  required, but every existing record answers it `unknown`, so the schema's newest rule is untested
  against a real value. Until a record is migrated with a genuine baseline, forward compatibility of
  the evidence is asserted, not demonstrated.

## Final bounded stress batch

A migration stress test, not an architecture exercise: the question was whether the refined schema,
lifecycle model, manual routing and provenance discipline still hold at a higher knowledge density.

### Source baseline

- Staging frozen at `dec3478` — unchanged since Batch 2. The local clone from earlier batches no
  longer existed, so the private repository was re-cloned read-only to establish the freeze.
- Canonical frozen at `98923e69`. It had advanced from Batch 2's `c4efcb7` between batches; the new
  head was frozen at task start and every source read out of that commit. Neither source repository
  moved during the task, and neither was written.
- The frozen canonical baseline contains records that did not exist when the generalization audit
  was written. Five of the eleven migrated records come from those newer sources, so the audit
  classification was a starting point for six candidates and absent for five.

### Migration

- **Selected and migrated: 11.** Three pooled-resource records (script truth, milestone nodes, HUD
  badge), three campaign-grant records (first-tick grant, true-recruit mission, entitlement gate),
  one character record (technology-granted trait), two battle records (scripted milestone, native
  passive gating) and two environment records (game-update rebase, plain-mode `string.find`).
- **Downgraded: 1.** The milestone-node record dropped from causal contract to bounded component:
  its node position expression is derived from a 0–100 scale that was never retested.
- **Split: 1.** Only the vanilla semantics, re-arm rule, negative conclusion and withdrawn diagnosis
  were taken from the passive-ability source; its open investigation log, community-sourced items
  and per-target probes were left behind.
- **Not migrated: 5**, listed with reasons in the manifest. Two are clean and deliberately deferred.
- **Upgrades without new evidence: 0.**
- **Corrected: 1 existing record.** See *Lifecycle* below.

### Schema

- **Schema changes required: NO.** Eleven records, including three whose sources did not exist when
  the schema was designed, fit the existing shape.
- **One representational failure.** The passive-ability source's evidence class is "read from the
  shipped game data and its own scripts" — stronger than an untested mod construction, weaker than a
  runtime observation. The five-value vocabulary has no such value, so all three of its components
  were recorded as `static_only` with a prose qualifier.
  - *Material information at risk*: a reader cannot distinguish "nobody has run this" from "this is
    what the game's own data does", and those justify very different amounts of trust.
  - *Smallest possible correction*: one additional evidence status meaning "verified against shipped
    game data, not against running behaviour". It is **not** applied here. One case is not enough,
    and a status that is really a *source-of-evidence* axis may belong on the producer field
    instead, which would be a second axis rather than a sixth value.
- The `superseded_by` field accepted a pointer to a different record without change.

### Lifecycle

- **Cross-record supersession: TESTED, and it worked.** A component of the passive-ability record —
  the earlier explanation of why a battle script fell silent — is `superseded`, and its
  `superseded_by` names the plain-mode `string.find` record, which is a *different owner*. The
  source states the withdrawal itself, so nothing was constructed. Reading it back: the evidence
  (runtime logs of the silence) is preserved, the explanation is marked dead, the successor is one
  click away, and the INDEX routes a reader to the successor while the history stays findable.
- **Retired-source behaviour** is unchanged and still has exactly one instance.
- **Negative active authority** grew: three of the eleven new records carry `runtime_rejected`
  components that are live guidance.
- **A genuine ambiguity was avoided rather than resolved.** The technology-trait record replaced
  hidden carrier skills as the delivery route for one project's exclusive technologies. It is
  tempting to mark the older skill-delivery record `superseded`. The canonical source still routes
  the skill route as active, so the correct answer was two `active` records and a related link. The
  model did not force the wrong call, but a less careful reader could have made it.
- **One cross-batch correctness defect, found by provenance discipline.** The Batch 1 parent-army
  record was migrated from a snapshot predating a source withdrawal, and it published a retracted
  claim: that the unit-set wrapper route had failed and a direct consumer had repaired it. The
  frozen Batch 3 baseline says the passing route *is* the game's unit-set wrapper. The record was
  corrected and carries a `Correction` section. This is the most important finding of the batch:
  **a public library built by batched migration needs a reconciliation pass, not only new batches.**

### Baseline

- **Real non-unknown baseline exercised: YES**, once. The game-update record carries a named game
  update, a named packing/diagnostics tool version, an upstream schema commit, and two third-party
  dependencies — one current at the observation, one explicitly not covered.
- It fit the schema cleanly and read naturally; no field had to be invented.
- Counts across 29 records: **known game baseline 1; unknown game baseline 28**; material tool
  baseline 1; material third-party dependency baselines 3 (one covered, one uncovered, one
  entitlement context). The entitlement record's baseline is an account-entitlement state rather
  than a version, which the free-text field absorbed without trouble.
- The rule against inference earned its place immediately: the technology-trait observation is dated
  three days after the project's own game-update rebase, so its game build is knowable by adjacency.
  It is still recorded as unknown, because the source did not state it.

### INDEX

- **Total records: 29.** Densities: Campaign systems 7, Characters 6, UI 6, Environment/scripting
  and tooling 3, Effects 2, Battle 2, Buildings and units 2, Localisation 1.
- One domain was added — **Battle** — because two new records describe mechanisms that live entirely
  inside a battle and were misfiling under Effects. The Effects section now says so in one line.
- **Routing defects found: 6**, all repaired:
  1. a stale claim in a migrated record (above) — a provenance defect, not an index one;
  2. the hero capability map went stale the moment two new owners landed (technology trait,
     entitlement gate) and still implied no coverage;
  3. the campaign-panel map listed "HUD art outside the reused button shell" as `UNKNOWN`, which the
     badge record contradicted;
  4. domain ambiguity between Effects and Battle for the campaign-skill record whose behaviour is
     observed in battle;
  5. term collision on "resource": pooled resources versus a build tool's memory pressure;
  6. near-neighbour pair on "database crash": a mod's own skill-table edits versus a game update.
- Plus one authoring slip caught in self-review: authority state written on a component instead of
  the record identity.
- Defects 4–6 were resolved by the existing structure — domain sections and the observable-behaviour
  column — without adding fields. Defects 2 and 3 were **manual synchronization failures**, and both
  were in capability maps, not in the INDEX.
- **Broad queries stayed honestly broad**: skill 6 rows, battle 6, recruitment 4, resource 4, effect
  3, panel 3, building 2, hero 1 plus the map. None of these should have a single owner and none
  does.
- **Narrow intents**, phrased as a user would: "show a charge count on my HUD button" → the badge
  record; "the hero should visibly have the technology she researched" → the trait record;
  "retrigger an ability every 120 kills" → the two Battle records, correctly, in the order
  native-limit then scripted-route; "the game updated and my mod crashes on the database screen" →
  the rebase record, with the skill-table record as a distinguishable neighbour; "don't hand DLC
  units to players who don't own them" → the entitlement gate. No misroutes.
- **Generated INDEX justified: NOT YET.** The evidence points at the capability maps, not the index:
  two of the six defects were map desyncs, both caught by review, in one batch. One batch is not a
  repeated failure, and record count alone is not evidence. Revisit if a later batch produces map or
  index desyncs that survive review.

### Capability maps

- **Hero**: updated with two new owners (technology-granted trait, entitlement check before granting
  a paid hero) and a corrected count. The conclusion is unchanged and still honest — creating a hero
  end to end is **not** covered, and the three central gaps have no owner anywhere in the audited
  source.
- **Campaign panel**: updated with the badge as a covered decoration on the same route and the
  milestone nodes as an adjacent HUD surface. The conclusion is unchanged: one route is covered,
  alternative panel architectures remain `UNKNOWN`.
- **Third map needed: NO.** No broad composite goal recurred that the INDEX could not decompose. A
  candidate worth watching is "put a number or progress display on the campaign HUD", which now has
  three owners across two domains — but it is a narrow capability cluster, not a composite goal, and
  the related links already connect it.

### Executable task Skills

- **Justified: NO**, unchanged. Every narrow intent in this batch reached its owner through the
  INDEX, and the one composite goal reached the capability map. Nothing failed in a way a
  goal-specific executable Skill would have fixed; the workflow plus routing handled all eleven
  migrations and the correction.

### Architecture

Is the prototype architecture stable enough for controlled bulk knowledge migration? **YES**, with
one process condition.

Evidence for: the schema absorbed eleven records — five from sources written after the schema was
designed — with no change; the lifecycle model handled its first cross-record supersession exactly
as intended; the one representational gap is narrow, identified precisely, and does not block
migration; routing defects were real but all six were caught and repaired by ordinary review; and
broad-versus-narrow routing behaved correctly at 29 records.

The condition: batched migration from a moving source **produces stale public claims**, and this
batch found one. Bulk migration must include a reconciliation step that re-reads already-migrated
sources at the new baseline, not just an append of new records.

## Controlled bulk migration

The prototype's frozen architecture was used to migrate every remaining source item that had public
reuse value, starting with a reconciliation gate. Architecture was not redesigned.

### Baselines

- Staging `dec3478` and canonical `98923e69`, frozen at entry and unchanged at close. No newer source
  exists; no moving head was adopted. Two staging-only sources were read from staging because the
  frozen canonical commit does not contain them.

### Reconciliation gate (29 existing records)

- `CURRENT` 18, `PUBLIC_RECORD_NEEDS_CORRECTION` 1, `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` 9,
  `SOURCE_NO_LONGER_ACTIVE` 1, `UNRESOLVED` 0.
- The one correction was safety-relevant. The mercenary-pool record said that repeating the singular
  add for an existing entry "did not increase" stock — true, but read as harmless. A later
  observation in a **neighbouring** source file recorded the same call crashing the game. File-by-file
  reconciliation would have missed it; reading neighbours found it.
- Enrichments added components and bounded negatives to five records (loc precedence inside one pack,
  HUD re-validation on a named game update, read-only filter classification, scripted grants on
  hidden carrier nodes, the crash itself). No pending component was promoted: the card-hiding
  record's later lifecycles stay pending although six panel generations were logged, because the
  source still lists them as pending.

### Migration

- **36 new owners in four waves** (Characters 7, Effects/Battle 10, Campaign 7, UI/Buildings/Tooling
  12); library total **65**.
- **Splits**: one settlement source became four owners; one skill-tree source contributed two new
  owners beyond its existing one; three sources each contributed a second owner from a section added
  after their first migration. **Merges**: two (explosion + summon; mount + mounted stats).
- **Downgrades** stayed zero this phase; the audit classes held.
- **Inventory**: 47 items, every one with a disposition — migrated 32, already covered 3, deferred 1,
  project example 4, project only 5, provenance only 2, superseded 0, do-not-migrate 0, **not reviewed
  0**. The single deferral is a research-grade record whose invariants rest on community
  implementations with no project runtime use.

### Schema

- **Changed: NO.** No source needed a new field, status, lifecycle state or relation type.
- `vanilla data inspection → static_only + provenance` held in every case this phase (four records
  carry vanilla-data components). Qualifying the status line in prose was enough each time; it did
  not lose meaning material to reuse. The earlier concern stands as a watch item, not a failure.

### Lifecycle

- Cross-record supersession remains traceable (one instance). No new supersession was declared by any
  source, and none was constructed.
- **Watch item**: the technology-granted trait route replaced hidden carrier skills for one project's
  exclusive technologies, and one of those technologies has its own conditional-attribute record
  built on a carrier skill. The source still routes that record as active, so it stays `active` with
  a related link. If the source later withdraws it, it becomes the second cross-record supersession.
- `retired_source` still has one instance and is not read as invalid anywhere.
- Negative authority grew substantially: 16 records now carry a `runtime_rejected` component, three of
  them as their primary value.

### Baseline

- Known game baseline: **6 records** — all Update 9.0, all stated by their sources.
- Unknown game baseline: 59.
- Material tool baseline: 3 records (two RPFM versions: 4.7.109 and 5.0.3).
- Third-party-dependency-bound records: 8; account-entitlement context: 1.
- Inference was attempted three times during writing and caught before commit: two validation dates
  inferred from neighbouring sections or folder names, and one content-ownership claim inferred from
  an effect key's prefix. All three were removed.

### INDEX and maps

- **65 records**: Campaign systems 13, Characters 13, UI 12, Buildings and units 7, Effects 7,
  Battle 7, Environment/tooling 5, Localisation 1. No new domain was needed. Four domains now carry a
  one-line ordering note so a 7–13 row table stays scannable.
- **Routing defects during the phase: 7**, all repaired before the phase closed.
  - A map label outside the controlled vocabulary was drafted once and reverted before commit.
  - A neighbour trap: a context-bound building-effect failure sat next to a new building effect that
    works; a related link now stops the failure being generalised.
  - The UI domain claimed tooltips while three tooltip owners live elsewhere; a pointer was added.
  - **Four INDEX status summaries had drifted from their records** (see the manifest). Two had
    survived earlier reviews — one since Batch 1, one dropped by an earlier INDEX rewrite. The
    closing audit found them, not ordinary review.
  - Separately, map updates were needed in three of four waves; each was made in the same commit and
    none survived to a later wave, so they are counted as synchronization events, not defects.
- **Final routing audit, 23 natural-language goals** (broad, narrow, neighbouring, negative traps and
  deliberately uncovered goals): correct 18, honestly ambiguous 3, misroute 0, missing 2. The two
  missing routes are goals with no owner anywhere in the source (a new battle model; changing a unit's
  projectile), and the INDEX plus the hero map send both to Discovery rather than to a wrong owner.
  All five negative-route traps landed on the negative owner, including the repeated-registration
  crash that exists only because of the reconciliation correction.
- **Generated or metadata-driven INDEX: YES — justified for a later, dedicated tooling task.** The
  evidence is the kind the decision rule asks for: the same status metadata is maintained twice
  (record and INDEX row), and four of those duplicates drifted, two of them surviving several
  reviews. Record count is not the reason. Not implemented here.
- **Capability maps**: Hero now has 21 `MIGRATED_OWNER` rows and still correctly concludes that
  end-to-end hero creation is **not** covered — the three central gaps are unchanged. Campaign Panel
  gained one covered decoration and one adjacent owner; its single-route conclusion is unchanged.
- **Third map: candidate only, not justified.** "Build a faction's campaign opening" now spans intro,
  intro card, opening mission, one-shot grant and campaign-select presentation across three domains.
  It is a recurring composite, but the INDEX plus related links decompose it honestly today; record
  it and revisit if routing evidence says otherwise.

### Goal/task Skills

- **Justified: NO.** All eighteen correctly routed goals needed only the INDEX, one of two maps, and
  the generic workflow. No goal failed in a way an executable task Skill would have fixed.

### Architecture

| Layer | Verdict |
|---|---|
| Workflow | STABLE |
| Evidence status | STABLE — the vanilla-data watch item did not become a failure |
| Lifecycle | STABLE |
| Record schema | STABLE |
| Owner granularity | STABLE — splits and merges were decidable from the independence test each time |
| INDEX | NEEDS TARGETED REFINEMENT — duplicated status metadata drifts |
| Capability maps | STABLE at two maps |
| Provenance | STABLE — every public claim traces to one frozen commit, and the one safety correction was found through it |

## Current-version revalidation pilot 1

Full plan, method and results: [`provenance/CURRENT_VERSION_REVALIDATION.md`](../../provenance/CURRENT_VERSION_REVALIDATION.md).

### Selection

Twelve records were chosen for public reuse value, sensitivity to game updates, strength of historical
evidence, presence in the capability maps, and whether they could be checked without a third-party
context. They cover six surfaces: characters, battle, UI, effects, environment and localisation.
Third-party-bound records and the entitlement refusal path were deferred rather than forced in.

### Current baseline

Game **9.0.1.0**, Steam build **25546563**, read from the executable and the Steam manifest; installed
2026-09-26 05:35 (UTC−07:00). DLC context is `UNKNOWN`. The tool is the `rpfm_cli` bundle published as
4.7.109, whose binary reports 4.7.4; the schema is at commit `5d841c5`.

### The finding that mattered most

The source project calls its current work "Update 9.0", but a **9.0.1 hotfix** was installed two days
after its Update 9.0 rebase and appears nowhere in its records. The hotfix rewrote the database, script,
UI and localisation packs. "Update 9.0" in the source therefore covers two builds, and the game's
logs carry no build identifier. Observations could be assigned to a build only by comparing each
log's write time with the executable's install time — a rule written down before any record was
changed, and applied only where a frozen source record names the log.

### Results

| Outcome | Selected items |
|---|---:|
| `CURRENT_RUNTIME_PASS` | 4 |
| `CURRENT_SOURCE_ONLY` | 7 |
| `CURRENT_RUNTIME_FAIL` | 0 |
| `CURRENT_REVALIDATION_DEFERRED` | 0 of the selected (7 dependency-bound records deferred outside the selection) |
| `CURRENT_REVALIDATION_BLOCKED` | 1 |

- **Runtime on 9.0.1** comes from observations the source already recorded, not from new tests. The
  technology-granted trait, the Winds toggle and the designated-unit trial were each observed in runs
  whose logs post-date the hotfix. The HUD panel's open/close lifecycle was found in the lifecycle
  owner's own log lines from four post-hotfix sessions. The route's source is unchanged since the
  rebase, and the vanilla HUD file is byte-identical to the one the override was generated from.
- **New runtime tests were blocked**: the canonical project was mid-development (24 uncommitted source
  files, several touching the selected records), the deployed test pack cannot be tied to a commit, and
  the deployed release pack predates the Update 9.0 rebase. Stop condition 6 applied to new
  observations, so none were requested.

### Drift

- **Unchanged on the checked surface**: every vanilla key, scope, flag, threshold and consumer row the
  selected records depend on; the campaign HUD file; the game's own `string.find` avoidance.
- **Same behaviour, changed route**: none found.
- **Historical positive now failing / historical negative now working**: none found — but the only
  negative record in the selection was deliberately not re-provoked, so this proves nothing about
  negatives generally.
- **Version-specific**: one record's runtime evidence (the kill-charged Winds reserve) turns out to
  predate the current build and now rests on a source check alone for 9.0.1.

### Schema

- **Changed: NO.** Current evidence fitted as ordinary components (a new source-check or
  re-observation component), or as an attribution appended to an existing baseline line when the
  historical observation itself ran on the current build. Every original baseline line was kept
  verbatim.
- **Representational note**: a component has one baseline field, so a historical observation that is
  later attributed to a newly identified build carries two statements in one field (the source's
  words and the attribution). This is readable at this scale, but a second pilot should watch whether
  it stays readable.

### INDEX and process

- Nine INDEX rows were edited by hand to keep status summaries in step with twelve records; the drift
  check after editing found none. This is the same duplicated-metadata cost that justified a generated
  INDEX, and it remains deferred to its own task.
- **Process defect found in my own review**: the removed-line filter used in earlier diff reviews
  skipped removed bullet lines. A corrected re-check of the whole bulk migration found exactly one
  removed bullet, and it was intentional, so nothing was lost; the filter is fixed for this and later
  reviews.

### Publication implications

The pilot **partially** reduced the gap. It fixed a current baseline from direct evidence, exposed a
build ambiguity the source project had not recorded, gave four records current-build runtime evidence,
and seven a current source check. But only 4 of 65 records now carry runtime evidence on the current
build, none of it from a new test, and the next step needs a test window in which the project's
source is committed and the deployed test pack matches it.
