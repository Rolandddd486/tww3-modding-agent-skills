# Composition Blueprints

**Start here for a composite feature goal** — a request for a whole feature such as "make a campaign
UI panel", "create a legendary lord" or "add a pooled resource". A Blueprint says what a complete
version of that feature must consider, which parts are already covered by knowledge, which vanilla
structures are worth inspecting, and which parts are unknown. Only then does each capability go
through the ordinary reuse or Discovery workflow.

**Do not start here for a narrow mechanism goal** — "make this skill give the army an ability" or
"add this unit to a garrison" names one mechanism. Go straight to its owner through the
[knowledge index](../INDEX.md).

| Blueprint | Composite goal |
|---|---|
| [campaign-ui-panel](campaign-ui-panel.md) | a campaign panel the player opens, reads, uses and closes |
| [unique-lord](unique-lord.md) | a named, unique legendary lord the player commands |
| [pooled-resource](pooled-resource.md) | a campaign resource, optionally shown to the player and consumed by other systems |
| [unique-hero](unique-hero.md) | a named, unique hero the player obtains, moves, embeds and uses for map actions |
| [custom-unit](custom-unit.md) | a new land unit the player fields in battle and, when asked, obtains in campaign |
| [building-chain](building-chain.md) | a new building the player constructs, upgrades and uses |
| [technology-tree](technology-tree.md) | technologies the intended factions research, with their effects |
| [mission](mission.md) | a campaign mission, alone or in a chain |
| [character-skill-tree](character-skill-tree.md) | a new skill tree, or a changed branch of an existing one |
| [battle-ability](battle-ability.md) | a new battle ability and the routes that put it on its carriers |
| [special-recruitment-pool](special-recruitment-pool.md) | a faction's special recruitment button, panel and stock |
| [playable-faction-start](playable-faction-start.md) | a faction the player can choose, and how its campaign opens |

[LORD_HERO_COMPOSITION_COMPARISON](LORD_HERO_COMPOSITION_COMPARISON.md) compares the two character
Blueprints. It is analysis, not a Blueprint.

**Writing a new Blueprint**: copy [TEMPLATE.md](TEMPLATE.md). It is an authoring template, not a
Blueprint and never a routing target, and it is a Markdown shape, not a machine schema. The value
meanings it uses are defined here, once.

See [`ARCHITECTURE_DIRECTION.md`](../../docs/design-history/ARCHITECTURE_DIRECTION.md) §8.

## What a Blueprint owns

| A Blueprint owns | A Blueprint does not own |
|---|---|
| the feature's composition: which capabilities a complete feature needs | mechanism causal truth — the [mechanism records](../records/) own it |
| requirement per capability and goal | DB relationships, Lua implementation, UI hierarchy, runtime contracts |
| composition relations between capabilities | donor internals — the [donor entries](../donors/README.md) own what was inspected |
| the completeness boundary of the whole feature | evidence history and status |
| routing each capability to an owner, a donor or Discovery | implementation routes |

A Blueprint is a flat document. There is no inheritance, no shared include and no base Blueprint.

## Reading a composition matrix

Each capability row carries two independent judgements, requirement and coverage, plus the routing
fields that support them.

### Requirement — is this capability needed for the goal?

Requirement is a composition property of **capability × concrete goal**: one column per variant when
a Blueprint has variants that need their own column. It is never an evidence status.

| Value | Meaning |
|---|---|
| `REQUIRED` | the goal (or variant) is not complete without it |
| `CONDITIONAL — <condition>` | required only when the named condition holds; the condition is always written out |
| `OPTIONAL` | the goal is complete without it; add it only on request |
| `REQUIREMENT_UNKNOWN` | there is reason to think it matters, but the evidence cannot yet say whether the goal needs it |
| `—` | not part of this variant |

`REQUIREMENT_UNKNOWN` is about composition only. It never means "we don't know how to build it".

### Goal variants and dimensions

List only dimensions that change which capabilities are required. Each Blueprint states which kind
it has, and may combine kinds if it says so:

| Kind | How it is written |
|---|---|
| none | one goal; no variant columns |
| mutually exclusive variants | a concrete goal is one of them; one requirement column each |
| independently applicable dimensions | several can apply at once; usually written as the condition on the rows each one changes |
| component-specific variants | each is a different component of the feature; a feature with several evaluates each column for its own component |
| unresolved | what is not known is listed under Important UNKNOWNs |

**Variant / goal-dimension composition rule: define when needed; no universal merge rule is
currently established.** When several variants or dimensions apply to one concrete goal, the
Blueprint itself states how to read them, with its basis. Simple accumulation was tested on the
first four Blueprints and does not hold for all of them.

### Composition relations — choices between capabilities

Some requirements are about a set of capabilities, not one. They are declared once per Blueprint, as
a relation over rows, not as extra requirement values:

| Relation | Meaning |
|---|---|
| `EXACTLY_ONE_OF(group)` | the complete feature uses one member of the group, not several — using two is wrong or impossible |
| `AT_LEAST_ONE_OF(group)` | the complete feature is incomplete with none of the members; it may use several, without claiming that any combination was tested |

Members of a group carry the requirement `IN GROUP <group>` instead of their own value. Each group
states its name, when it applies, its members, its **basis** — the evidence, or the goal's own
definition, that supports the cardinality — and what completing it means.

These are not universal feature rules. **A list of alternatives is not a cardinality.** When the
relation between alternatives has no basis, declare no group: give each alternative
`CONDITIONAL — if the design uses <it>`, and record the open relation under Important UNKNOWNs.
`EXACTLY_ONE_OF` in particular needs evidence that the members exclude each other.

### Coverage — do we already know how to build it?

Coverage answers whether reusable knowledge can already route this capability. It does not answer
whether the capability is required.

| Value | Meaning |
|---|---|
| `COVERED` | a record or an established [pattern](../patterns/README.md) covers it, or the released mod the kit comes from ships the route. Build it; a new target still needs its in-game test |
| `PARTIAL` | a record or pattern covers some forms; for the rest, copy a vanilla object that does it |
| `DONOR_ONLY` | no record or pattern, but a vanilla donor shows the structure: copy it ([new-object-from-vanilla](../patterns/new-object-from-vanilla.md)) |
| `UNKNOWN` | nothing in the kit covers it: find a vanilla object that does it, or use the discovery skill for that part |

Requirement and coverage are independent: `REQUIRED` with `UNKNOWN` coverage, and
`REQUIREMENT_UNKNOWN` with `DONOR_ONLY` coverage, are both legitimate. `REQUIRED` with `UNKNOWN` is
one of the most useful rows a Blueprint has: the feature must solve it and the library does not know
how. That is exactly where Discovery starts.

### Mechanism authority

A link to the owning record, and its component when one applies, used only within the owner's own
applicability boundary — or `none`. The Blueprint never restates the owner's causal chain.

Citing an owner — or citing the same owner in two Blueprints — means that the owner is applicable to
the capability **within its stated applicability boundary**. It does not mean:

- identical evidence strength for the new use;
- runtime verification on that kind of target;
- the same implementation target;
- applicability to every feature of that type.

### Known negative routes

Links to the negative knowledge inside the owning mechanism record — never copied failure history.
A known negative route is **not** a coverage value, and it can change routing even when coverage is
`PARTIAL` or `UNKNOWN`: it tells the agent which route not to try.

### Donor references

Each donor link carries the status of *that use* — `VERIFIED_REFERENCE`, `CANDIDATE_REFERENCE` or
`CONTRAST_REFERENCE`, defined in the [donor README](../donors/README.md). The column answers
"which evidence-supported exemplar helps an agent inspect this capability", never "what should be
copied". A donor never replaces mechanism authority.

### Discovery trigger

The exact unresolved knowledge gap that makes Discovery necessary for this capability — for example,
"no applicable owner covers acquisition through the requested recruitment surface". It describes the
gap, never a guessed implementation target such as "find the correct Lua callback".

### Blueprint maturity and coverage

These are two separate dimensions. Coverage says how much reusable knowledge exists for each
capability. Maturity says how well the composition itself is understood: open requirements, open
relations and unresolved dimensions. A Blueprint can be useful with most rows `REQUIRED` and
`UNKNOWN`, and with parts of its composition still open, provided both are listed under Important
UNKNOWNs. Unknowns are never downgraded, and coverage is never invented to fill a table.
