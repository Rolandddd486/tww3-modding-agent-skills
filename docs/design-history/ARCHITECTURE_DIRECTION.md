# TWW3 Agent Knowledge System — Architecture Direction

Status: architecture decision, 2026-09-28. Direction only — nothing in this file is implemented yet.

Evidence labels used throughout:

- **[S]** supported by an external source consulted for this decision (listed at the end);
- **[P]** supported by project evidence already owned by a mechanism record in this repository;
- **[D]** an architecture design decision made here;
- **[U]** unknown, or a question a future prototype must answer.

## 1. Problem We Are Solving

A capable general agent that receives a high-level Total War: WARHAMMER III request — "make a new
campaign panel", "add a legendary lord", "add a pooled resource" — tends to fail in predictable ways:

- **Implementation fixation.** It grabs the first mechanism it recognises (create a UI component, add
  a table row) and starts writing, without asking what else the feature needs.
- **Incomplete features.** It delivers one working mechanism and calls the feature done. This project
  has concrete instances: a hero that spawned and joined an army but had no campaign-map actions
  because its tree lacked the hero foundation [P]; a display resource used as gameplay truth that lost
  information above its range [P]; a copied vanilla HUD button that opened the mod's panel *and* the
  vanilla feature, creating two owners [P].
- **Wrong abstraction.** It treats a surface similarity as structural similarity — "this vanilla panel
  looks like what I want" — and copies the wrong thing.
- **Random plausible architecture.** It invents a route that sounds right, because nothing tells it
  which routes are known, which failed, and which are unknown.
- **Missing capabilities.** It never considers entry points, lifecycle, persistence, localisation,
  faction availability or AI behaviour, because nothing lists them.

The first three prototype phases built good answers to "how does this one mechanism work, and how
sure are we?". They did not answer the question that comes first: **"what does a complete version of
this feature consist of?"** That is the gap this direction closes.

## 2. Product Goal

**A knowledge and workflow system that lets a TWW3 modding agent turn a high-level feature request
into a complete, evidence-grounded implementation: compose what is known, locate what vanilla already
demonstrates, and discover only what is genuinely missing.** [D]

## 3. Core Knowledge Flow

```text
USER GOAL (observable, in the player's terms)
    │
    ▼
WORKFLOW ── narrow mechanism request? ──► go straight to the mechanism owner
    │
    │ composite feature
    ▼
COMPOSITION BLUEPRINT ── "what must a complete X consider?"
    │
    ▼
capability decomposition (required / conditional / optional, per the user's goal)
    │
    ▼
for each capability:
    ├─ mechanism knowledge   (a bounded, evidenced owner exists)
    ├─ generalized pattern   (an evidence-derived reusable structure exists)
    ├─ vanilla donor         (a comparable vanilla structure is worth inspecting)
    ├─ negative knowledge    (a tempting route is known to fail inside a boundary)
    └─ UNKNOWN
           │
           ▼
       DISCOVERY — only for the unknown capability or material delta
    │
    ▼
implementation / assembly
    │
    ▼
validation — against the complete observable goal, not only each mechanism
    │
    ▼
knowledge closure
    │
    ▼
new or extended mechanism knowledge (and negative knowledge)
    │
    ▼  only when justified by evidence
pattern / donor / blueprint knowledge improves
```

**Reuse first. Compose known capabilities. Discover only missing capabilities. Generalize after
evidence exists.** [D]

## 4. Knowledge Types

| Type | Owns | Does not own |
|---|---|---|
| **Workflow** | How the agent works: classifying the request, decomposing composites, routing each capability, when Discovery is justified, how to validate and close knowledge. Project-neutral procedure. | Any mechanism fact, table chain, donor or feature composition. Repository-specific build, Git, deployment or runner procedure (that belongs to the host project's own governance). |
| **Composition Blueprint** | For one user-facing feature type: what a complete version must consider — the goal definition, required / conditional / optional capabilities, the completion boundary, cross-capability dependencies, observable completeness criteria, and where each capability is covered (owner, pattern, donor family) or UNKNOWN. | How any capability is implemented. Table chains, registrations, scripts and UI structures belong to mechanism owners; a Blueprint links to them. |
| **Mechanism Knowledge** | One bounded WH3 mechanism or causal relationship: causal chain, mandatory companions, applicability, verified targets, parameterizable dimensions, acceptance test, dependencies, evidence per component, lifecycle. The single canonical authority for its facts. | Which features use it; whether a feature is complete; generalizations beyond its evidence. |
| **Generalized Pattern** | A reusable engineering structure earned from comparable evidence-supported implementations, vanilla donors or mechanism knowledge (§10): the common structure, variable dimensions, non-generalizable parts, applicability, the evidence it was derived from, known donors. | Any claim broader than its source evidence; the mechanism facts themselves (it links to their owners). |
| **Vanilla Donor / Reference** | Navigation to a vanilla object or system that demonstrates a capability: what role it plays, why it is structurally relevant, which layers are useful reference and which are coupled to its original faction or mechanic, where current evidence should be inspected, which mechanism records it supports. | Proof that a custom implementation will work; permission to copy it; CA data, script, layout or asset bodies. |
| **Negative Knowledge** | A route that was tried and failed inside a stated boundary, what was observed, and what it does not prove. Lives inside the mechanism owner it concerns [D]. | Universal impossibility claims. |
| **Evidence / Provenance metadata** | Why a piece of knowledge is trusted and how far it applies: evidence status per component, authority state, environment baseline, producer, source lineage, corrections. Attached to the knowledge it qualifies. | The purpose of the system. It is not an admission gate that knowledge must pass before it is useful. |
| **Routing / Index** | Finding things: which owner, Blueprint or pattern answers a query. A view over the knowledge. | Authority of any kind. |

**Blueprint versus Task Skill.** A Blueprint is *knowledge*: what a complete X consists of. A Task
Skill would be *executable orchestration*: how the agent carries out an X task. There is currently no
evidence that per-feature executable Skills are needed [P — every routing audit so far was handled by
the generic workflow plus maps]. If the generic workflow plus Blueprints, mechanism, pattern and donor
knowledge can orchestrate the agent, Task Skills may never be needed. The question stays open (§16);
none are created now [D].

## 5. Authority Model

Every fact has exactly one canonical owner. Other layers **link**; they never restate. [D]

| Question | Authority | Others may |
|---|---|---|
| How does this mechanism work, when does it apply, what failed? | the **mechanism** record | link to it, and name which capability it satisfies |
| What must a complete feature consider? | the **Blueprint** | cite mechanisms, patterns and donors per capability |
| What reusable structure recurs across mechanisms? | the **pattern** | be cited by Blueprints; never by mechanism records as proof |
| Where does vanilla demonstrate something comparable? | the **donor** entry (navigation) | be cited by Blueprints, patterns and Discovery as a place to look |
| How far can any of this be trusted? | the **evidence metadata** on the owning item | be summarised by routing, never re-decided there |

Guards against duplication:

- A Blueprint that needs a table chain links to the mechanism owner; it does not copy the chain.
- A pattern names its variable dimensions and links to the mechanisms it abstracts; if the mechanism
  changes, the pattern is re-checked, not silently diverged.
- A donor entry says *what to inspect*; the result of inspecting it becomes mechanism knowledge.
- Routing summaries (the INDEX today) are views. Their drift has already been observed four times
  [P — bulk migration audit]; the fix is derivation, not more copies (§16).

## 6. From Project Knowledge to General Knowledge

```text
PROJECT EXPERIENCE (a real implementation in some mod)
    ↓  observation with a named producer, bounded to what was seen
BOUNDED EVIDENCE
    ↓  knowledge closure
MECHANISM KNOWLEDGE (one bounded owner; project shell removed; UNKNOWN kept)
    ↓  compared with related mechanisms and vanilla donors
GENERALIZED PATTERN (only when the comparison earns it — §10)
    ↓
used by one or more BLUEPRINTS as a covered capability
```

Rules [D]:

1. Each step keeps the evidence boundary of the step below it. Nothing becomes broader by moving up.
2. A project-specific implementation never jumps straight to a pattern or a Blueprint requirement.
3. A Blueprint may list a capability as *required* on source-supported grounds before any mechanism
   owner exists; it then records the capability as UNKNOWN, not as solved.
4. Corrections flow downward too: a corrected mechanism triggers review of every pattern and Blueprint
   that cites it.

## 7. Agent Retrieval / Reuse Flow

**Narrow goal** — the request names one mechanism ("make this skill give the army Frenzy"):

1. state the observable behaviour;
2. find the mechanism owner; read its companions, boundary and negative knowledge;
3. classify the match (Exact, Related, Partial, workaround, none — the existing reuse workflow);
4. Discovery only for a material delta; implement; validate against the owner's acceptance test.

**Composite goal** — the request names a feature ("make a new legendary lord"):

1. state the observable goal and the player's intended experience;
2. find the Blueprint; if none exists, decompose from the workflow's capability dimensions and say
   that no Blueprint exists;
3. select capabilities from the user's goal: every *required* one, the *conditional* ones whose
   trigger the goal meets, and *optional* ones only on request;
4. for each capability, look up in order: mechanism owner → applicable pattern → vanilla donor family
   → negative knowledge; what remains is UNKNOWN;
5. Discovery per UNKNOWN capability — a bounded track, never a restart of the whole feature;
6. assemble, respecting cross-capability dependencies from the Blueprint;
7. validate the **complete** observable goal (the Blueprint's completeness criteria), plus each
   mechanism's own acceptance test;
8. knowledge closure; generalize only when §10 is met.

The host project's own governance (Git, build tools, diagnostics, deployment, runtime runners) stays
where it is. This flow does not replace it [D].

## 8. Blueprint Model

Semantic responsibilities of a Blueprint (not a schema) [D]:

1. **Goal definition** — what the feature is, in the player's terms, and what it is not.
2. **Completion boundary** — when the feature counts as complete for a stated goal, and which
   neighbouring features are out of scope.
3. **Capabilities** — each with a requirement, judged per goal variant:
   - *required*: without it the feature is not the feature;
   - *conditional*: required when the user's goal includes a stated trigger (e.g. "players can spend
     it");
   - *optional*: improves the feature; never assumed;
   - *requirement unknown*: whether the goal needs it is itself not established.
   "Exactly one of" and "at least one of" are relations over a named group of capabilities, not a
   requirement value.
4. **Coverage per capability** — a separate axis from requirement: covered, partial, donor only, or
   UNKNOWN (knowledge missing). The mechanism owner, known negative routes and donor references sit
   beside it; a negative route is not a coverage level. Refined 2026-09-29; exact values in
   [`knowledge/blueprints/README.md`](../../knowledge/blueprints/README.md).
5. **Cross-capability dependencies** — ordering and coupling ("the panel's content depends on where its
   data lives").
6. **Completeness observables** — what a tester sees when the whole feature works.
7. **Composition traps** — known ways a feature looks finished but is not, each linked to evidence.
8. **What the Blueprint does not claim** — especially implementation routes it has no evidence for.

A Blueprint may be useful with many UNKNOWN capabilities. UNKNOWN is a valid, honest state; a
Blueprint that hides it is worse than none.

## 9. Donor Model

A donor entry answers: *"which vanilla structure is the closest real example of this capability, and
what should I inspect there?"* [D]

It records:

- **identity** — the vanilla object or system, by key or name;
- **role** — which capability it demonstrates and which observable function it serves;
- **structural relevance** — why it matches: archetype, interaction model, content structure, scope,
  data source — never only its name or theme;
- **reference layers** — which parts are worth inspecting (definition, junctions, script entry, UI
  hierarchy, registration);
- **coupled layers** — which parts are tied to the donor's faction, campaign or mechanic and must not
  be carried over blindly;
- **where to inspect** — the kind of current evidence to read (tables, script, layout), so the agent
  checks the *current* game rather than a remembered one;
- **mechanism authority** — the mechanism record that owns each capability the donor is cited for;
  the donor links it and does not restate its causal contract or negative knowledge;
- **status per use** — for each capability it is cited for: a verified reference, a candidate
  reference, or a contrast reference (a similar-looking route that does not apply). Refined
  2026-09-29; see [`knowledge/donors/README.md`](../../knowledge/donors/README.md), which also says where a
  vanilla structural fact lives.

A donor does **not** prove that a custom implementation works, authorize copying, or generalize
anything. Its value is saving the agent from guessing where to look.

Evidence that donor-first work is how this is really done: the wiki's UI porting guide chooses a
vanilla feature by the mechanic it represents, copies its hierarchy and components, rebinds the data,
regenerates identities, and notes the feature still needs script and database work to be real [S].
This project repeatedly used donors the same way — a native counter label for a HUD badge, a vanilla
hero archetype for map actions, vanilla multi-level traits, vanilla milestone bars [P].

Today the workflow only knows *community* donors, and only for explaining failures [P —
`workflow/shared/external-evidence-and-donors.md`]. Vanilla donors as first-class navigation are
missing.

## 10. Pattern Model

A pattern may be abstracted when **all** hold [D]:

1. the structure is earned from comparable evidence-supported implementations, inspected vanilla
   donors or mechanism knowledge — never from inference alone. The exact promotion threshold (how
   many and what kind of instances) is **not fixed yet**; it should be informed by the Blueprint and
   Pattern prototypes (§16);
2. the shared structure can be stated without project-specific keys, values or business logic;
3. the variable dimensions are known from evidence, not assumed;
4. the non-generalizable parts are named;
5. the applicability boundary is no wider than the narrowest source instance;
6. contradicting instances or negative knowledge are accounted for.

A structure that meets fewer conditions can be recorded as a **candidate pattern**, clearly marked,
and must not be cited by a Blueprint as coverage.

Illustrative only — not established: "retained panel with one visibility owner", "reconcile a view
from script truth", "one-shot grant with a persisted guard" all *appear* in more than one record
today [P], but none has been checked against §10 yet.

## 11. Current Prototype Mapping

| Current asset | Future role | Decision | Notes |
|---|---|---|---|
| `knowledge/records/` (65) | **Mechanism Knowledge** library | Keep | The base layer. Records already carry negative knowledge and evidence per component. |
| `schemas/knowledge-record.md` | mechanism schema | Keep | Other knowledge types may need their own shapes; do not stretch this one to fit them. |
| `workflow/skills/twwh3-validated-path-reuse` | Workflow — the per-capability reuse step | Evolve later | Already decomposes capabilities and routes composites through maps; would point at Blueprints instead. Not edited now. |
| `workflow/skills/twwh3-mechanism-discovery` | Workflow — the bounded Discovery step | Keep | Its "one capability contract per track" rule is exactly the Blueprint-era behaviour. |
| `workflow/shared/evidence-and-status.md`, `knowledge-closure.md`, `validation-model.md` | Evidence metadata rules and closure procedure | Keep | Stay as confidence metadata, not the product centre. |
| `workflow/shared/external-evidence-and-donors.md` | Workflow rule for external and community evidence | Evolve later | Covers community donors only; vanilla donor knowledge becomes its own type. |
| `schemas/reuse-decision-record.md` | Workflow working record per task | Keep, evolve later | Could gain a Blueprint reference and a per-capability donor line. |
| `capability-maps/hero.md`, `campaign-panel.md` | **Precursors of Blueprints** | Evolve | Routing-only coverage tables; they already state UNKNOWN honestly. They lack goal definition, required/conditional/optional roles, completeness observables, donors and composition traps. |
| `knowledge/INDEX.md` | Routing / view | Keep; reconsider generation later | Proven useful; its duplicated status metadata drifts (§16). |
| `provenance/MIGRATION_MANIFEST.md` | Evidence lineage for migrated records | Keep | Stays provenance; not read during normal task work. |
| `provenance/CURRENT_VERSION_REVALIDATION.md` | Evidence metadata about the current build | Keep, pause | Useful history; revalidation stops being a work stream. Future revalidation happens incrementally when real work touches a record. |
| `PROTOTYPE_FINDINGS.md` | Project history of the prototype | Keep | Not user-facing knowledge. |
| `README.md` | Entry point | Evolve later | Describes the mechanism-and-workflow prototype; will need the Blueprint framing once Blueprints exist. |

## 12. Example: Campaign UI Panel

User: *"Make a new campaign UI panel."*

**The trap it prevents.** Creating components on the campaign map is not a panel. Visibility does not
prove layout; layout does not prove interaction; interaction does not prove business ownership [P —
Discovery workflow]. An agent that stops at "the component appears" has built a picture.

**Illustrative composition shape** (not yet a Blueprint):

| Capability | Role | Basis | Coverage today |
|---|---|---|---|
| Purpose and data ownership — what state the panel shows or changes, and who owns that state | required | [P] panel content and gameplay meaning are target-specific; [S] a ported UI still needs script and database work to mean anything | per target; often UNKNOWN |
| Entry point — how the player opens it | required | [P] static HUD entry record | one route covered (static HUD entry); dynamic creation and other entry types UNKNOWN |
| Placement in the UI hierarchy | required | [S] a parent decides position and visibility bounds; [P] panel created beneath the campaign HUD | covered for one parent; others UNKNOWN |
| Layout definition | required | [S] copy the donor's hierarchy and every component it lists, regenerate identities; an incomplete hierarchy crashes | donor-driven; see donors below |
| Creation and lifecycle — create once and retain, or destroy and recreate; one visibility owner; every close path | required | [P] static HUD lifecycle record | one model covered; destroy/recreate UNKNOWN |
| Data binding — which context or resource feeds the content | conditional (dynamic content) | [S] "not showing properly: check the database references"; [P] badge and milestone records | two bindings covered |
| Interaction — controls, callbacks, script | conditional (interactive panel) | [S] many layout callbacks are not understood; script usually does the work | per target |
| Modal behaviour — top-most, escape key | optional | [P] optional modal branch, one target | covered for one target |
| Coexistence with native panels | conditional | [P] one asymmetric observation, not a general mechanism | UNKNOWN |
| Save/load of panel state | conditional | — | UNKNOWN |
| Compatibility — whole-file overrides of shared vanilla layouts | conditional (if an override is used) | [P] patch- and mod-conflict-sensitive | known constraint |
| Text and tooltips | required | [P] script tooltip failure routes; loc precedence | partly covered |

**How donors help.** The agent chooses a vanilla structural donor by *panel archetype* (top-bar widget,
side panel, full-screen overlay), *interaction model* (read-only, actions, selection), *content
structure* (list, cards, tree, progress track) and *data source* (pooled resource, script state) —
the wiki example chose Cathay's Harmony UI because the new mechanic was harmony-like, not because of
a name [S]. The donor then says what to inspect and what is coupled to its faction.

**Discovery scope.** Only the capabilities marked UNKNOWN for this panel — for example a different
entry type or a destroy/recreate lifecycle — become bounded Discovery tracks. The covered entry,
placement and lifecycle are reused as they are.

## 13. Example: Unique Lord

User: *"Make a new legendary lord."*

**The trap it prevents.** A battle unit is not a campaign lord, and a spawned character is not a
working one. This project's own hero spawned and joined an army but had no map actions [P]; the
wiki's character guide starts by *assuming the unit already exists* and then adds a separate campaign
layer [S].

**Illustrative composition shape:**

| Capability | Role | Basis | Coverage today |
|---|---|---|---|
| Battle-side representation — unit, model, variants, animation, voice | required | [S] a prerequisite the character guide leaves to unit guides | UNKNOWN in this library |
| Campaign identity — subtype, agent type, generated or unique | required | [S] subtype definition; [P] unique registration and spawn | covered for heroes (two verified) |
| Campaign appearance — map model, art sets | required | [S] uniforms, art sets, arts | partly covered |
| Card and portrait | required | [P] card and porthole by art set (version-sensitive format) | covered, one character |
| Faction availability | required | [S] a permission per faction that may use the subtype | source-described; no owner yet |
| Creation route — recruitable, scripted spawn, or start position | required (one of) | [S] legendary characters are named and spawned by script; [P] unique spawn route; [P] a start-position character resolves a different skill set | scripted spawn covered; start-position route has negative knowledge |
| Skill system — node set binding, tree topology, acquisition | required | [S] node set per subtype; [P] load closure, prerequisite links, branch substitution | edits covered; a complete tree from empty is UNKNOWN |
| Traits, abilities, items, mounts | optional / conditional | [P] several owners | covered for tested targets |
| Name, title, description | required | [S] subtype text | covered by general loc knowledge |
| Lifecycle — wounds, death, recovery, confederation, replacement | conditional | [P] no closed owner anywhere | UNKNOWN |
| Legendary-specific systems — starting army, loyalty, faction leader role | conditional | [S] loyalty is scripted separately | UNKNOWN |
| Paid-content dependency — if built on a DLC character | conditional | [P] entitlement gate | entitled path covered |

Lord and hero share most capabilities but differ in places: map actions are a hero concern [P], while
recruitment category and army leadership are lord concerns [S]. One Blueprint per feature type, with
a clear shared core, is a question for the prototype (§16).

**Donors.** A vanilla legendary lord of the same race and role for the campaign layers; a separate
donor for the battle unit; donor choice by role (lord or hero, caster or melee, faction leader or
not), never by resemblance of name.

**Caution kept explicit.** The wiki's character guide is tagged outdated and Warhammer II. It supports
the *shape* of the composition, not a current table chain; concrete relationships come from mechanism
owners and current donor inspection [D].

## 14. Example: Pooled Resource

User: *"Make a new pooled resource."*

**The trap it prevents.** One row in the resource definition is not a resource. The wiki's guide
describes a resource at the centre of a web: definition, campaign attachment, factors, effect hooks,
and the modifiers that use them [S].

**Illustrative composition shape:**

| Capability | Role | Basis | Coverage today |
|---|---|---|---|
| Definition — scope, bounds, income policy, persistent factors | required | [S] | source-described; no owner yet |
| Attachment to the campaign — group, member, criteria, starting value | required | [S]; [P] campaign-group faction binding named as a companion | partly covered |
| Change channels — factors, factor junctions, effects, bonus-value junctions | required | [S]; [P] persistent factors need delta reconciliation | partly covered |
| Sources of change — buildings, bundles, events, script | required (at least one) | [S]; [P] scripted delta reconcile | covered for script |
| Script-owned truth mirrored into the resource | conditional (when the resource shows state owned elsewhere) | [P] truth/view record | covered |
| UI presentation — top bar, milestones, badge | conditional (when players must see it) | [S] "then consider how to represent it in the UI"; [P] milestone and badge records | partly covered |
| Consumers — spending it, costs, mission objectives, thresholds | conditional (when players use it) | [S] unit costs need script-driven UI; [S] missions can count a resource; [P] a resource spent by a panel choice | partly covered |
| AI handling | conditional | [S] the definition can make the AI ignore it | source-described |
| Per-scope behaviour — force, province, character resources | conditional | [S] non-faction scopes apply to every new army or province; some scopes are only "assumed" by the guide | mostly UNKNOWN |

This is where required, conditional and optional earn their place: a resource that only drives a
script needs no UI; a currency the player spends needs consumers; neither is universal.

## 15. What We Are Explicitly NOT Building

- **A regression-test platform.** Evidence is confidence metadata; re-testing is incremental and
  happens when real work touches a record.
- **An encyclopedia.** No attempt to catalogue every WH3 feature, table or system.
- **A giant task-Skill taxonomy.** No create-hero, create-panel, create-resource Skills without
  evidence that the generic workflow fails.
- **A feature-validator framework.** Unchanged: no persistent feature-specific validators.
- **Speculative universal recipes.** No Blueprint states a table chain as a universal requirement.
- **A copy of CA data.** No vanilla rows, script bodies, layout bodies or assets.
- **A tutorial corpus mirror.** External guides are cited for what they establish, never reproduced.
- **A migration of everything.** Project knowledge enters only when it is reusable.

## 16. Open Architecture Questions

| Question | Why it is open |
|---|---|
| Do capability maps become Blueprints, or do Blueprints replace them? | Maps already carry coverage and UNKNOWN; whether adding goals, roles, observables and traps turns one into the other, or needs a new shape, is untested. |
| When is a routing-only map ready to become a Blueprint? | Candidate threshold: a stated goal and completion boundary, every capability with a role, completeness observables, and at least one composition trap backed by evidence. Unvalidated. |
| Does a Blueprint need its own schema? | Two or three hand-written Blueprints should show whether a shared shape emerges. |
| What is the pattern promotion threshold in practice? | §10 is a rule on paper; no candidate has been tested against it. |
| What shape does donor metadata need? | §9 lists responsibilities; the minimum useful entry is unknown. |
| One Blueprint per feature, or a shared core plus variants (lord / hero)? | The lord–hero overlap is large but not total. |
| Should routing be generated from metadata? | Justified by observed drift; deferred as a separate tooling task, and it should wait until Blueprint and donor shapes settle. |
| Are executable Task Skills ever needed? | Only if the generic workflow plus Blueprints demonstrably fails to orchestrate a composite goal. |

## 17. Next Prototype

Build the first small Composition Blueprint prototypes — **Campaign UI Panel**, **Unique Lord** and
**Pooled Resource** — using the current mechanism records and inspected vanilla donors, without
changing the rest of the repository. The prototype should show:

1. whether a Blueprint makes an agent consider capabilities it would otherwise miss;
2. what shape Blueprints and donor entries actually need;
3. how capability maps relate to Blueprints in practice;
4. whether any pattern meets the §10 threshold when examined for real.

Not executed in this round.

## Sources consulted for this decision

Metadata and role only; nothing reproduced.

| Source | What it establishes here | Role |
|---|---|---|
| Total War Modding wiki, *Tutorial:Pooled Resources Updated* (Warhammer III, last edited 2022-12-09) | a pooled resource is a web of definition, campaign-group attachment, factors, effect hooks and modifiers; UI comes after; scope types | SOURCE for the composition shape in §14 |
| Total War Modding wiki, *Tutorial:Pooled Resource Unit Costs* (2023-07-15) | spending a resource as a unit cost needs script-driven UI | SOURCE for a conditional consumer capability |
| Total War Modding wiki, *Missions/Victory Conditions* (2022-09-23; read as the search excerpt only) | an objective type accumulates a pooled resource; the page itself is unsure whether force- or region-bound resources count | CORROBORATION, excerpt-level |
| Total War Modding wiki, *Tutorial:Custom Lords & Heroes* (tagged Unfinished, Outdated, Warhammer 2) | a character is a separate campaign layer on top of an existing unit; identity, appearance, skill set, faction permission, text, optional map actions, scripted spawning | SOURCE for the shape in §13 only; CONSTRAINT: not a current table chain |
| Total War Modding wiki, *UI:Intro* | UI components live in a parent hierarchy; parents set position and visibility bounds | SOURCE for placement concerns in §12 |
| Total War Modding wiki, *Porting other faction's UI feature* (2025-01-12) | donor-first UI work: pick a vanilla feature by the mechanic it represents, copy its full hierarchy, rebind data, regenerate identities; the result still needs script and database work | SOURCE for the donor model (§9) and §12 |
