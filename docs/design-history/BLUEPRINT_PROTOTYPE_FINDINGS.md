# Composition Blueprint prototype — findings

First Blueprints ([Campaign UI Panel](../../knowledge/blueprints/campaign-ui-panel.md),
[Unique Lord](../../knowledge/blueprints/unique-lord.md), [Pooled Resource](../../knowledge/blueprints/pooled-resource.md))
and the vanilla donor entries they use ([`knowledge/donors/`](../../knowledge/donors/README.md)), built
under [`ARCHITECTURE_DIRECTION.md`](ARCHITECTURE_DIRECTION.md). No mechanism record, workflow Skill,
schema, INDEX or capability map was changed.

Donor evidence was read from the installed game (9.0.1.0, Steam build 25546563) read-only, plus four
Total War Modding wiki pages. Nothing was built or run.

## Blueprint shape

**Fields all three ended up with**: goal; a "not this Blueprint" boundary; goal variants; a
composition matrix (capability · role · requiredness · mechanism owner · donor · coverage · Discovery
trigger); cross-capability dependencies; feature completeness criteria; incomplete-implementation
traps with their evidence; important UNKNOWNs; what the Blueprint does not claim; sources.

**Fields only one needed**:

- Pooled Resource split the matrix into groups (core, mutation, observation, presentation,
  consumers) and needed an extra **requiredness-by-variant** table, because the same capability is
  required for one variant and irrelevant for another.
- Unique Lord needed a coverage column on its **variants** table, because each acquisition route has
  different evidence.
- Campaign UI Panel needed explicit pointers to neighbouring Blueprints (resource displays, native
  panel edits) to stop scope creep.

**Template?** A shared template is visible. A formal schema is premature: variants were expressed
three different ways, and the requiredness vocabulary strained (below).

### Requiredness vocabulary — where it strained

`CORE / CONDITIONAL / OPTIONAL / UNKNOWN` covered most rows. Three cases did not fit cleanly, and
were handled with wording rather than new terms:

1. **Exactly one of** — a lord needs exactly one acquisition route ("CORE (exactly one)").
2. **At least one of** — a resource needs at least one change source (a `CORE` summary row over two
   `CONDITIONAL` alternatives).
3. **Varies by goal variant** — a separate table was clearer than trigger text in every row.

`UNKNOWN` is used both as a requiredness value and as a coverage value. That is readable, but the
word means two different things on the same row.

## Capability map relationship

**Campaign Panel map vs Blueprint.** Every capability row of the map reappears in the Blueprint,
except that the map's separate "click delivery to the exact mod component" row is folded into the
Blueprint's entry capability. The Blueprint adds what the map never had:

- the goal and its boundary;
- variants and requiredness;
- donors;
- Discovery triggers;
- dependencies;
- completeness criteria;
- traps.

The map keeps one thing of its own: a short coverage conclusion.

**Verdict**: the Blueprint is the natural upgrade of the routing-only map. Recommendation, not
executed: once the workflow routes composite panel goals to Blueprints, retire the Campaign Panel map
or reduce it to a pointer.

**Hero map for Unique Lord.** It helped decomposition — identity, appearance, skills, items, traits,
lifecycle. Copying it would have been **wrong**, though. Its identity route is the unique-agent
route, and current data shows none of five inspected legendary lords is registered as a unique agent.
It also lists map actions, which are a hero concern. **Recommendation**: keep the Hero map until a
Unique Hero Blueprint exists. Whether lord and hero share a core Blueprint stays open.

## Donor model

- **Entries**: 11, of which 10 are `inspected` and 1 is `candidate` (the Hunters panel — its link to
  its HUD button was not found).
- **Reuse across Blueprints**: 4 of 11 donors serve two Blueprints — the Great Game counter, the
  Imperial Supplies bar, the Harmony widget and the unique-agent registry. UI donors naturally serve
  both the Panel and Pooled Resource presentation.
- **Metadata**: the fields asked for were enough. One more was needed — a **donor status**
  (`inspected` or `candidate`). Without it, a plausible donor and a verified one looked the same.
- **Donor and mechanism authority overlap — observed, minor.** Two donor entries (Imperial Supplies,
  Great Game) paraphrase negative knowledge their mechanism owner already holds. They should link to
  it instead; the rule "a donor cites mechanism negatives, never restates them" needs writing down.
- **An unresolved boundary.** Inspecting donors produced facts about vanilla structure that routing
  depends on. For example, legendary lords are not unique agents, and no vanilla unit has a
  pooled-resource recruitment cost. These now live in donor entries. If they are to change routing
  decisions reliably, they may belong in mechanism knowledge (as negative or structural facts)
  instead. Where "vanilla structural facts" live is undecided.
- **Donors correct older guides.** Current data contradicted an older guide twice: it has
  resource-cost routes a 2023 guide said did not exist, and subtype columns a Warhammer II guide never
  listed. Current-data inspection has to come before any tutorial.

## Mechanism reuse

| | Campaign UI Panel | Unique Lord | Pooled Resource | Total |
|---|---:|---:|---:|---:|
| Capability rows | 14 | 16 | 23 | 53 |
| Covered | 6 | 6 | 6 | 18 |
| Partially covered | 3 | 3 | 3 | 9 |
| Donor-only | 0 | 4 | 6 | 10 |
| UNKNOWN | 5 | 3 | 8 | 16 |
| Distinct mechanism owners linked | 7 | 19 | 4 | **26 of 65** |

- **Strongest reuse**: Unique Lord. The character library is dense: skills, traits, items, mounts,
  abilities, card, immortality and paid-content gating all have owners.
- **Weakest**: Pooled Resource. The resource **core** — definition and attachment — has no mechanism
  owner at all, so every new resource still starts with bounded Discovery on its core. The Blueprint
  makes that visible instead of hiding it.
- Three owners serve two or more Blueprints (loc precedence, the HUD badge, milestone nodes).
- **No duplicate authority** was introduced by the Blueprints: they link, they do not restate causal
  chains. The only overlap is the donor paraphrase noted above.

## Pattern candidates — not created

Structures that recurred across the three Blueprints and their owners. None is checked against the
architecture's pattern rules yet.

1. **State separate from its view** — the panel's state ownership, the resource truth/view record,
   and the badge and milestone displays all show a presentation reading state owned elsewhere.
2. **Reconcile to a target from the observed actual** — panel visibility, resource deltas, the
   faction-wide bundle and the count-driven trait all compute a target and correct from the real
   current state.
3. **Create once, guarded** — unique spawn refusing a second copy, the one-shot grant, the
   once-only notice, the create-once panel.
4. **Clone a vanilla shell, strip what is bound to its owner** — the HUD button identity, the
   milestone callback, the badge's template relationship, the porting guide's regenerated identities.
5. **Staged acquisition** — condition, then a mission or dilemma chain, then delivery (the vanilla
   unlock framework, with the library's mission and dilemma owners).

## Agent usefulness walkthrough

Each goal was traced from the Blueprint as an agent would read it.

| Goal | Result | Route followed | What the Blueprint prevented |
|---|---|---|---|
| "Make a new campaign panel" | **PASS, with a routing issue** | Blueprint → pick the standalone variant → entry and lifecycle reuse the verified owner, with the HUD round-button donor → placement and shell guided by donors → content: resource content reuses two owners, anything else hits its Discovery trigger → interaction is UNKNOWN, so Discovery for that capability only → completeness criteria | stopping at "the components appear"; copying a live vanilla button; walking the whole live UI tree; porting only a layout |
| "Make a new legendary lord" | **PASS** | Blueprint → choose one acquisition variant → identity: the donor shows lords are not unique agents, so the hero route is not reused blindly → battle representation is UNKNOWN, so Discovery → skills, card, traits, items and abilities reuse 19 owners → completeness criteria | "a battle unit is a lord"; the hero route taken as the lord route; an outdated Warhammer II table list taken as the recipe; retesting in a contaminated save |
| "Add a pooled resource" | **PASS** | Blueprint → choose the variant (internal, player-facing, with consumers) → core is donor-only, so bounded Discovery with a concrete donor → script change reuses its owner; effect-driven change is UNKNOWN → consumers route to their donors → completeness criteria | one definition row called a resource; UI or consumers assumed mandatory; a recruitment cost assumed to work like the vanilla upkeep cost |

**Routing issue common to all three**: nothing in the INDEX or the workflow Skills points to
`knowledge/blueprints/` yet — deliberately, since this round left them unchanged. A real agent
following today's workflow would reach the capability maps, not the Blueprints. The walkthroughs
assumed the agent opens the Blueprint directly.

In all three, the Blueprint made the agent see the whole composition before any implementation,
name the reusable owners, name concrete donors, and send only named gaps to Discovery. The
completeness criteria rejected every partial state tried: a spawned character, a visible button, a
defined resource.

## Verdicts

| Question | Answer |
|---|---|
| Does the Blueprint model work? | **YES** as a content model. Two refinements are needed: requiredness for exactly-one, at-least-one and per-variant cases, and routing that actually reaches Blueprints. |
| Does the donor model work? | **PARTIALLY**. Navigation value is clear and donors are reused across Blueprints. It needs a status field, a no-restating rule, and a decision on where vanilla structural facts live. |
| Formal Blueprint schema now? | **NOT YET** — the shape converged, but variants and group requiredness are still expressed three ways. |
| Pattern layer now? | **NOT YET** — five candidates, none tested against the promotion rules. |
| Task Skills now? | **NO** — the generic workflow plus a Blueprint handled all three goals. |

## Blueprint model refinement

Round of 2026-09-29, starting from `7ebd85d`. It addressed the four problems the prototype exposed
and nothing else. No mechanism record, mechanism schema, provenance or runtime record changed; no
new donor research was done beyond re-reading the current resource-bar layout to settle one existing
donor classification.

### Requiredness

The matrix semantics now live once, in [`knowledge/blueprints/README.md`](../../knowledge/blueprints/README.md),
and all three Blueprints follow them.

- **Requirement** is judged per goal variant: `REQUIRED`, `CONDITIONAL — <written condition>`,
  `OPTIONAL`, `REQUIREMENT_UNKNOWN`, or `—` (not part of the variant). A Blueprint with several
  variants has one requirement column per variant.
- **Exactly one** and **at least one** are relations over a named group of rows —
  `EXACTLY_ONE_OF(group)`, `AT_LEAST_ONE_OF(group)` — declared once per Blueprint. Members carry
  `IN GROUP <group>`; the group says when it applies.

| Blueprint | Variants | Rows | Groups |
|---|---|---|---|
| Campaign UI Panel | Standalone, Resource-bar widget | 14 | none |
| Unique Lord | one | 20 | `acquisition` — `EXACTLY_ONE_OF` starting lord, recruitable legendary lord, unlocked or rewarded, scripted spawn |
| Pooled Resource | Internal, Player-facing, With consumers | 22 | `change_source` — `AT_LEAST_ONE_OF` script-driven, effect-driven (every variant); `consumers` — `AT_LEAST_ONE_OF` six consumer rows (with consumers only) |

What the re-expression changed, beyond notation:

- The Unique Lord's four acquisition "variants" became one group, and the meta-row "acquisition route
  (exactly one)" disappeared into it. The recruitment category was split out of identity as its own
  row, `REQUIREMENT_UNKNOWN`: every inspected legendary lord uses `legendary_lords`, but the evidence
  does not say whether a new lord's goal is incomplete without it.
- "AI use of the lord" had `UNKNOWN` as its requiredness. It is now `CONDITIONAL — if AI factions can
  acquire the lord`, with `UNKNOWN` coverage — the uncertainty was about knowledge, not composition.
- The Pooled Resource's "at least one change source" meta-row became the `change_source` group.
- Genuine composition uncertainty is now visible as `REQUIREMENT_UNKNOWN`: the widget's lifecycle,
  engine panel registration, the lord's recruitment category, other engine resource systems.

Remaining strain: variants are not always mutually exclusive. A resource that is both shown and
consumed uses the with-consumers column, where presentation is `CONDITIONAL — if the player sees the
resource`. That works here, but the README does not yet say how to combine two variant columns in
general.

### Coverage

Coverage is a separate axis: `COVERED`, `PARTIAL`, `DONOR_ONLY` (needs at least one
`VERIFIED_REFERENCE`), `UNKNOWN` (no owner and no verified donor — knowledge missing, nothing else).
Known failed routes sit in their own column and link to the owner's negative knowledge; they are no
longer a coverage level. A `CANDIDATE_REFERENCE` alone never lifts a row out of `UNKNOWN`.

| Blueprint | `COVERED` | `PARTIAL` | `DONOR_ONLY` | `UNKNOWN` |
|---|---|---|---|---|
| Campaign UI Panel | 3 | 6 | 0 | 5 |
| Unique Lord | 5 | 4 | 5 | 6 |
| Pooled Resource | 4 | 4 | 5 | 9 |

The rule bit where intended: the lord's faction availability and recruitable route, and the
resource's value on the HUD, stay `UNKNOWN` even though a candidate donor is named for each.

### Donor boundary

- **Status is per use.** The file-level `inspected` / `candidate` status recorded above is replaced
  by a status for each Blueprint capability a donor is cited for: 31 uses across 11 donors — 20
  `VERIFIED_REFERENCE`, 9 `CANDIDATE_REFERENCE`, 2 `CONTRAST_REFERENCE`. Each Blueprint donor cell and
  the donor's own use row carry the same status (checked once for this round, not a standing check).
- **Rechecked uses.** The Hunters panel stays a candidate for both its uses (shell, engine
  registration): its button-to-panel link is still not found. The unique-agent registry is a
  **contrast** for lord identity — none of five legendary lords is in it — and a **candidate** for a
  resource-gated character (one junction, not examined). Ogre meat is verified for upkeep, a
  **contrast** for recruitment cost (no vanilla unit has one), a candidate for other costs. Cathay
  harmony is verified for faction-province scope but only a **candidate** for resource-bar placement,
  shell and HUD value: the current WH3 resource-bar layout contains no mention of it, so its
  placement could not be confirmed. The legendary-lord profile is verified for identity and
  recruitment category, a candidate for faction availability and the recruitable route.
- **No restating.** Each use now names its `Mechanism authority` (or `none`). Three entries had
  restated an owner's negative knowledge — the dormant-identity and double-click failures (HUD round
  buttons), the dropped template relationship (Great Game counter), the capped fallback of a cloned
  callback (Imperial Supplies). Each now points at the owner and says only what to inspect.
- **Where vanilla facts live.** Donor-specific facts stay in the donor; reusable relationships go to
  a mechanism record, recorded meanwhile as a `MECHANISM CANDIDATE`; cross-donor structures are future
  pattern candidates. Three mechanism candidates were recorded, no records created: a legendary lord
  is a non-generated recruitable `legendary_lords` subtype and not a unique agent; a pooled-resource
  cost debits a factor through resource costs, which many tables consume; no vanilla unit has a
  pooled-resource recruitment cost on 9.0.1. Every inspected fact fitted one of those homes, so **no
  separate vanilla-facts layer** is needed.

### Routing

Composite goal → Blueprint → capabilities → reuse or Discovery. Narrow mechanism goal → owner
directly. Edits were one step or one line each: the reuse Skill's routing step, the reuse decision
record's `Route` line, the INDEX header and its Characters note, the top-level README's model and
layout, the two capability maps' headers, one phrase in the Discovery Skill ("the parent Blueprint or
capability map"), and the knowledge-closure rule that keeps a Blueprint's coverage current after its
owner changes.

| Test | Result | Route followed |
|---|---|---|
| A. "Make a new campaign panel" | **PASS** | README model → INDEX header → Blueprint README → Campaign UI Panel, Standalone → required rows route to the panel owner (entry, placement, shell, lifecycle — all `PARTIAL`) and the text owner; state ownership `UNKNOWN` → Discovery; conditional rows asked of the design. The legacy panel map is not opened. |
| B. "Make a new legendary lord" | **PASS** | INDEX header → Unique Lord (the hero map's header redirects a lord goal) → choose one `acquisition` member → identity is `DONOR_ONLY` with a verified profile and a **contrast** registry, so the hero route is not reused → battle representation and faction availability `UNKNOWN` → Discovery; skills, card, text, traits, items reuse owners. |
| C. "A resource the player sees and armies pay upkeep in" | **PASS** | INDEX header → Pooled Resource, with consumers → presentation required through its written condition → core `DONOR_ONLY` (emp_progress) → script change `COVERED` → HUD value `UNKNOWN` (harmony only a candidate) → Discovery → `consumers` group: upkeep `DONOR_ONLY` (Ogre meat verified); a recruitment cost would hit the contrast and go to Discovery. |
| D. "Make this Hero skill give its army an ability" | **PASS** | Narrow: the reuse Skill says go to the owner and not open a Blueprint → INDEX row → [agent-skill-to-parent-army-ability-or-attribute](../../knowledge/records/agent-skill-to-parent-army-ability-or-attribute.md). No Blueprint, no map. |

The routing issue common to all three earlier walkthroughs is closed: an agent following the
workflow now reaches the Blueprint without being told to.

### Capability maps

- **Campaign panel map**: marked legacy precursor; the Blueprint is the composition authority and the
  map is not maintained alongside it.
- **Hero map**: kept, since no Unique Hero Blueprint exists. Its header now sends lord goals to the
  Unique Lord Blueprint, which cites the hero map for comparison only.
- So for the panel family the answer to "do maps become Blueprints?" is yes. For heroes it is open
  until a Unique Hero Blueprint is tried.

### Schema decision

**NOT YET.** The semantic contract is now fixed in one place, and all three Blueprints follow it.
A formal template would mostly transcribe the README. Two things are still unsettled: how variants
combine, and whether shared character composition (lord and hero) wants a shared section. One more
Blueprint in an adjacent family should test both before the shape is frozen.

### Pattern decision

**NOT YET.** The five candidates above are unchanged; this round added no cross-donor evidence. The
donor rule now names where such evidence would go.

### Task Skill decision

**NO.** One routing step in the generic reuse Skill was enough for composite goals, and test D
shows narrow goals are untouched.

### Refinement verdicts

| Question | Answer |
|---|---|
| Blueprint composition | **STABLE** — three Blueprints re-expressed without changing an evidence-backed claim |
| Requiredness model | **STABLE**, with one open rule: combining variant columns |
| Coverage model | **STABLE** |
| Donor model | **STABLE** |
| Donor/mechanism authority | **STABLE** |
| Routing | **STABLE** — four walkthroughs pass |
| Capability-map relationship | **NEEDS MORE PROTOTYPING** — settled for panels, open for heroes |

## Unique Hero and the Lord/Hero comparison

Round of 2026-10-31, starting from `55b4edf`. It composed a Unique Hero Blueprint and compared it
with the Unique Lord Blueprint. No hero was implemented, no mechanism record changed, nothing ran in
game.

**Baseline.** The game had updated to **9.0.4.0** (Steam build 25961564) since the 9.0.1 donor
inspection. This round's vanilla reads — `agent_subtypes`, `unique_agents`, campaign groups,
permitted subtypes and the legendary-character script — were made on 9.0.4 with the same
`rpfm_cli` bundle and schema `5d841c5`, and are tagged 9.0.4 where recorded. The Total War Modding
wiki refused connections on 2026-10-31, so the wiki character guide is cited from the earlier
reading only.

### Mechanism candidates bounded first

The three candidates from the last round were re-worded to their inspected scope before use:

- **Legendary lord identity**: now "the five inspected legendary lords are not unique agents", with
  its scope stated. 9.0.4 data shows why the narrower wording matters: one of 128
  `legendary_lords` subtypes **is** a registered unique agent.
- **Pooled-resource cost and factor**: now bound to the one inspected cost and its junction, plus
  schema references.
- **No pooled-resource recruitment cost**: now bound to one table and 9.0.1, and states that it says
  nothing about what the engine supports.

### Unique Hero Blueprint

[`knowledge/blueprints/unique-hero.md`](../../knowledge/blueprints/unique-hero.md) — 25 capabilities.
Its rows came from the hero capability map, the hero owners, the 9.0.4 vanilla reads and the donors.
The Lord Blueprint was read with the other authorities at the start, but no row was taken from it:
the Hero Blueprint has rows the Lord lacks (unique creation, duplicate prevention, embed, map
actions, acquisition state, competing unlock paths, starting rank), drops the Lord's recruitment
category, and uses a different group relation.

| Axis | Values |
|---|---|
| Requirement | 11 `REQUIRED`, 4 `IN GROUP player_entry`, 5 `CONDITIONAL`, 5 `OPTIONAL`, 0 `REQUIREMENT_UNKNOWN` |
| Coverage | 9 `COVERED`, 8 `PARTIAL`, 6 `DONOR_ONLY`, 2 `UNKNOWN` |
| Group | `player_entry` — `AT_LEAST_ONE_OF` start presence, unlock chain, direct grant, UI recruitment |

It links 23 existing records — owners, chain building blocks and one record cited only for its
negative knowledge — without restating any of them. Donor uses: 14 verified, 1 candidate,
1 contrast, all in three existing donors. No new donor was needed.

**Acquisition is Hero-derived.** The owner routes every entry point through one creation function,
and the vanilla framework gives one character a primary unlock condition, an alternate mission, a
dilemma grant and an AI path; a human starting owner pre-empts them. So the members combine (`AT_LEAST_ONE_OF`), and unique creation and duplicate prevention
are their own required rows. Uniqueness does not depend on the entry chosen. UI recruitment is an
entry member whose only evidence is one flagged registry row, so it stays `UNKNOWN`.

### Variant composition

- **Overlapping goal dimensions: found.** One vanilla definition carries starting presence, an
  unlock chain with alternates, an AI path and a content-ownership filter, with starting presence
  pre-empting the unlocks when its owner is human. Survival after defeat combines with any of them.
- **Expressed without variant columns.** Each dimension changes only a few rows, so each became a
  written condition and every condition is evaluated on its own. Requirements accumulate without any
  merge rule.
- **The candidate rule — accumulate every applicable dimension's requirements except where a group
  defines alternatives — was tested on all three earlier Blueprints and does not hold for every
  one:**
  - *Unique Hero*: holds trivially; there are no variant columns.
  - *Pooled Resource*: internal and player-facing exclude each other by definition, so accumulating
    them contradicts. With consumers combines with either, and gives the same answer as its own
    column. The rule would need an exclusivity declaration and an order between requirement values,
    and the README defines neither.
  - *Campaign UI Panel*: a feature with both a widget and a standalone panel is two components.
    Merging their columns would lose which component needs what — the panel's lifecycle is
    `REQUIRED`, the widget's `REQUIREMENT_UNKNOWN`.
- **Decision: the merge rule stays OPEN**; the README is unchanged. Observed guidance, not adopted:
  use variant columns only when a dimension changes many rows at once and the variants exclude each
  other; otherwise write the dimension as a condition.

### Lord/Hero comparison

[`knowledge/blueprints/LORD_HERO_COMPOSITION_COMPARISON.md`](../../knowledge/blueprints/LORD_HERO_COMPOSITION_COMPARISON.md)
— 32 concerns. Analysis, not authority.

| Category | Count |
|---|---|
| `SHARED_CONCERN_SHARED_MECHANISM` | 8 |
| `SHARED_CONCERN_DIFFERENT_MECHANISM` | 10 |
| `LORD_SPECIFIC` | 3 |
| `HERO_SPECIFIC` | 5 |
| `UNKNOWN` | 6 |

The migration manifest's source names show which agent type each owner was proven on: most
character owners on heroes, three on a faction leader. None of the 8 shared mechanisms is
runtime-proven on both sides. The unique-agent registry stays verified for hero identity and a
contrast for lord identity.

**Shared Character Core: PARTIALLY.** The vocabulary is largely shared; mechanisms diverge on
identity, availability data, creation, the acquisition relation, the node-set foundation, name
fixing, army scope, map actions and army leadership. A shared core is not created.

### Corrections to the Unique Lord Blueprint

Each fixes an evidence-boundary error that the comparison exposed; no row was added for symmetry.

| Row | Was | Now | Why |
|---|---|---|---|
| Abilities and army effects | `COVERED` | `PARTIAL` | the parent-army owner requires an embedded agent and calls any other scope a material delta |
| Traits | `COVERED` | `PARTIAL` | the native-trait owner covers a character in the start data only (same fix in the Hero Blueprint) |
| Name, title and description | `COVERED` | `PARTIAL` | the fixed name came from the hero's registry route, which the inspected lords do not use |
| Unlock, spawn, army leadership | donor verified | verified, bounded | 28 of the framework's 29 entries are unique heroes; its lord case is one dilemma handler |
| Identity and spawn negatives | hero negatives | marked as observed for a hero | negative knowledge is also bounded by agent type |

Lord coverage is now 2 `COVERED`, 7 `PARTIAL`, 5 `DONOR_ONLY`, 6 `UNKNOWN`.

### Hero capability map

The map's rows are all expressed by the Blueprint. The static many-hero spawn bridge and the
explicit list of uncovered skill consumers were the only details to absorb. The Blueprint adds
requirements, the entry group, donors, Discovery triggers, dependencies, completeness and traps.
Its one over-claim — crediting the hero owner with faction permission — is reported, not repeated.
Map rows for editing an existing hero, such as faction-scoped branch substitution, are narrow goals
the INDEX already routes. **The map is now a legacy precursor** and is kept. Both capability maps
are now precursors.

### Routing walkthrough

| Test | Result | Route |
|---|---|---|
| 1. "Create a unique Hero." | **PASS** | INDEX header → Unique Hero → conditions and `player_entry` → owners, two donors, two `UNKNOWN`s to Discovery. The hero map's header redirects as well. |
| 2. "Create a unique Legendary Lord." | **PASS** | INDEX header → Unique Lord; the hero map's header also redirects a lord goal. |
| 3. "Give a Hero skill an army-wide ability." | **PASS** | Narrow: INDEX Effects row → [agent-skill-to-parent-army-ability-or-attribute](../../knowledge/records/agent-skill-to-parent-army-ability-or-attribute.md); no Blueprint. The owner's boundary then separates a unit ability on every unit (covered) from a single army ability (a material delta). |
| 4. "Make this unique Hero obtainable through a dilemma after a battle." | **ISSUE → fixed** | The request read as narrow, which would have skipped creation, duplicate prevention and saved state. One INDEX sentence now sends a goal about one Blueprint concern that spans several capabilities to that Blueprint's group. Route: Unique Hero → `player_entry` → the unlock-chain member (`DONOR_ONLY`, with the dilemma, post-battle and mission building blocks) plus the creation, duplicate and save-state rows. No acquisition architecture is chosen for the user. |

### Blueprint maturity

- **Structure converged.** All four Blueprints share one section order — goal, variants or
  dimensions, groups, matrix, dependencies, completeness, traps, UNKNOWNs, non-claims, sources — and
  the same matrix columns apart from the requirement column or columns.
- **Canonical Markdown template: YES, justified.** It would carry the variant-combination rule as an
  explicit open item.
- **Formal schema or validator: NO.**
- **Pattern layer: NOT YET.** Two candidates gained cross-source evidence: several entries over one
  guarded creation function, and identity fixed at creation. Neither has been tested against §10.
- **Task Skills: NO.** Four goals routed through the generic workflow, the Blueprints and the
  knowledge.

### Verdicts

| Area | Verdict |
|---|---|
| Unique Hero Blueprint | **STABLE** |
| Lord/Hero separation | **STABLE** |
| Variant semantics | **NEEDS MORE PROTOTYPING** — the merge rule is open |
| Blueprint model | **STABLE** |
| Donor model | **STABLE** |
| Routing | **STABLE** — one ambiguity found and closed with one INDEX sentence |
| Capability-map transition | **STABLE** — both maps are precursors |

### Residuals

- The top-level README's layout line still describes the capability maps as routing maps; it was
  outside this round's allowed files.
- The Lord's `EXACTLY_ONE_OF(acquisition)` is not drawn from inspected lord data. It was left
  unchanged: no lord evidence contradicts it.
- 9.0.4 shows per-faction permitted rows for the five inspected lords, which could lift the Lord's
  faction-availability donor from candidate to verified. Not applied: it is new evidence, not an
  error fix.
- The Lord Blueprint has no duplicate-prevention row; adding one for symmetry was out of scope.
- The reuse Skill's wording was not edited; the concern-level routing rule lives in the INDEX.

## Canonical Blueprint Markdown template

Round of 2026-10-31, starting from `c52a9b7`. It turned the structure the four Blueprints had
converged on into an authoring template,
[`knowledge/blueprints/TEMPLATE.md`](../../knowledge/blueprints/TEMPLATE.md). It is a Markdown document
shape, not a machine schema: no schema, validator, parser, linter or generator exists. No WH3
research was done, and no mechanism record, donor evidence or provenance changed.

### The Lord acquisition relation — audited first

`EXACTLY_ONE_OF(acquisition)` was an **architectural assumption**. Its first version (`7ebd85d`)
said "exactly one is chosen per lord" and cited evidence only that each route exists. The
architecture direction's §13 example listed creation routes as "required (one of)" as an
illustration, not as evidence. No existing record or donor shows that lord routes exclude each
other, and none shows that they combine. No bounded inspection could settle that without opening a
lord-system investigation, so none was started.

The group was withdrawn. The four routes now carry
`CONDITIONAL — if the design acquires the lord this way`, the Blueprint's relations section says
"None established" and why, and Important UNKNOWNs lists the open relation. `AT_LEAST_ONE_OF` was
not substituted: whether these four routes are even the complete list is not established. Coverage
did not change.

### Template structure

| Section | Status | Notes |
|---|---|---|
| header note | required | composition knowledge, not a recipe; which goal it is composition authority for |
| Goal | required | the player-facing feature |
| Not this Blueprint | required | now its own heading in all four; it was a bold paragraph inside Goal |
| Goal variants and dimensions | required | states its kind and a composition interpretation, or "one goal" |
| Composition relations | required | `None.` allowed; each group gives basis and completion meaning |
| Composition matrix | required | the eight fields; one requirement column per variant where needed |
| Cross-capability dependencies | required | composition order only |
| Feature completeness criteria | required | whole-feature outcomes; per-variant lists allowed |
| Common incomplete-implementation traps | required | evidence-backed only; `None evidenced yet.` allowed |
| Important UNKNOWNs | required | coverage gaps, requirement unknowns, open relations and dimensions |
| What this Blueprint does not claim | required | |
| Sources | required | with the game version of any vanilla inspection |

**Optional elements** the Blueprints actually use: bold grouping rows in the matrix (Pooled
Resource); a note after the matrix for a concern left out on purpose (Unique Lord); per-variant
completeness lists (Campaign UI Panel, Pooled Resource); a "not dimensions" paragraph and a
central-`PARTIAL` line (Unique Hero).

**Intentionally not standardized**: the number of requirement columns; the columns of the variants
table — the Hero's "Expressed as / Rows it changes" table is legitimately different from a variant
list; abbreviated variant labels with a legend (Pooled Resource). No "Related pattern candidates"
section was added: none of the four needs to route to a pattern candidate.

### Semantics

- **Requirement and coverage**: unchanged values. Clarified that requirement is a property of
  capability × concrete goal and never an evidence status, that coverage answers whether knowledge
  can route a capability, not whether it is required, and that `REQUIRED` + `UNKNOWN` is where
  Discovery starts.
- **Variants and dimensions**: five kinds — none, mutually exclusive, independently applicable,
  component-specific, unresolved. Each Blueprint now states its kind and how it reads a goal to
  which several apply: Panel is component-specific (columns are never merged); Lord has one goal;
  Pooled Resource has two exclusive variants plus one that applies with either (read the
  with-consumers column, with its presentation conditions true or false); Hero has independently
  applicable dimensions written as conditions. **The universal merge rule stays open**: "define when
  needed; no universal merge rule is currently established".
- **Relations**: `EXACTLY_ONE_OF` now means using two members is wrong or impossible, and it needs
  evidence that members exclude each other. `AT_LEAST_ONE_OF` means the feature is incomplete with
  none, and claims no tested combination. Every group states a basis and a completion meaning. A
  list of alternatives is not a cardinality.
- **Mechanism authority**: citing the same owner in two Blueprints means that it applies within its
  stated boundary. It does not mean equal evidence strength, runtime verification on both kinds of
  target, the same implementation target, or universal applicability. The same clarification is in
  the Lord/Hero comparison's definition of `SHARED_CONCERN_SHARED_MECHANISM`.
- **Ownership**: the README now states what a Blueprint owns (composition, requirement, relations,
  completeness, routing) and what it does not (mechanism truth, DB, Lua, UI hierarchy, runtime
  contracts, donor internals, evidence history), and that Blueprints are flat documents.
- **Zero-knowledge and partial Blueprints** are explicitly valid, with maturity and coverage kept as
  separate dimensions.

### Alignment of the four Blueprints

| Blueprint | Maps cleanly | Feature-specific extras kept | Changes made |
|---|---|---|---|
| Campaign UI Panel | yes | per-variant completeness lists | heading normalization; kind and interpretation; `Composition relations: None.`; open-state line |
| Unique Lord | yes | note that map actions are a hero concern | relation withdrawn and declared OPEN; four routes made `CONDITIONAL`; heading normalization; authority line |
| Pooled Resource | yes | bold grouping rows; abbreviated variant columns | kind and interpretation; group basis and completion meaning; column labels; authority line; one overbroad dependency bounded |
| Unique Hero | yes | dimension table; "not dimensions" paragraph | heading normalization; kind and interpretation; group basis and completion meaning |

All four now have the template's eleven sections in its order, and the same matrix fields. The
matrix column "Mechanism owner" became "Mechanism authority", matching the donor entries.

**One content issue surfaced while aligning**: Pooled Resource's dependencies said that in current
data "a resource cost points at a pooled-resource factor", restating as general the mechanism
candidate that the last round bounded to one inspected cost. It now says the one inspected cost does
so, and links the donor. No section resisted normalization.

### Routing walkthrough

| Goal | Result | Route |
|---|---|---|
| "I want a new campaign UI panel." | **PASS** | INDEX header → Blueprint README table → Campaign UI Panel (component-specific; the standalone column) |
| "I want a unique Hero." | **PASS** | INDEX header → Unique Hero |
| "I want a unique Lord." | **PASS** | INDEX header → Unique Lord; acquisition routes are conditions the design picks, and the open relation is visible |
| "A pooled resource shown on the UI and consumed by recruitment." | **PASS** | Pooled Resource → with-consumers column with "the player sees it" true → name and HUD value required (HUD value `UNKNOWN`) → `consumers` group → recruitment cost `UNKNOWN`, with the Ogre upkeep donor as a contrast → Discovery |
| "Give a Hero skill an army-wide ability." | **PASS** | narrow → INDEX Effects row → owner; no Blueprint |

No route reaches `TEMPLATE.md`: the README's Blueprint table lists only real Blueprints, and the
template appears only under "Writing a new Blueprint".

### Documentation drift fixed

The root README now describes Blueprints as the composition authority, the capability maps as legacy
precursors not used for routing, and lists the direction and findings documents. Both maps' first
header line no longer says "Routing only".

### Verdicts

| Area | Verdict |
|---|---|
| Blueprint template | **STABLE** |
| Requirement semantics | **STABLE** |
| Coverage semantics | **STABLE** |
| Variant semantics | **NEEDS MORE PROTOTYPING** — per-Blueprint interpretation works for four; no universal rule |
| Cardinality semantics | **STABLE** — basis now required; one unsupported relation withdrawn |
| Donor boundary | **STABLE** |
| Routing | **STABLE** |
| Capability-map transition | **STABLE** |

### Residuals

- The Lord acquisition relation is open, and so is whether its four routes are the complete list.
- The architecture direction's §13 still shows creation routes as "required (one of)". It is an
  illustrative example in a decision document, outside this round's allowed files.
- No universal variant-merge rule; each Blueprint interprets its own.
