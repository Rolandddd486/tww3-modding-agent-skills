# Blueprint: Pooled Resource (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md). Architecture: [`ARCHITECTURE_DIRECTION.md`](../../docs/design-history/ARCHITECTURE_DIRECTION.md) §8.
> Composition authority for a broad pooled-resource goal.

## Goal

A resource that exists in the intended campaign context, changes the way the design says it should,
can be read correctly by whatever depends on it, and survives saving and loading — and, only when the
goal asks for it, is shown to the player or consumed by other systems.

## Not this Blueprint

The campaign panel that might show the resource (see
[Campaign UI Panel](campaign-ui-panel.md)); battle resources such as Winds of Magic, except where a
campaign resource converts into one.

## Goal variants and dimensions

Kind: **Internal** and **Player-facing** are mutually exclusive by their definitions; **With
consumers** is independently applicable with either.

| Variant | Meaning |
|---|---|
| **Internal** | a hidden value driving script or effects; the player never sees it directly |
| **Player-facing** | the player sees the value and understands why it changes |
| **With consumers** | something spends it, costs it, or unlocks at thresholds of it; it may or may not also be shown |

**Composition interpretation**: a resource with consumers reads the With consumers column. Its
presentation rows carry the condition "if the player sees the resource", which is true for a
resource that is also player-facing and false for an internal one. This reading follows from this
Blueprint's own column definitions; it is not a general merge rule.

## Composition relations

| Group | Relation | Members | When it applies | Basis | Completion meaning |
|---|---|---|---|---|---|
| `change_source` | `AT_LEAST_ONE_OF` | script-driven change · effect-driven change | every variant | the goal's own definition: the resource changes the way the design says | every chosen source moves the resource as designed |
| `consumers` | `AT_LEAST_ONE_OF` | upkeep costs · recruitment costs · other costs · threshold unlocks · a character gated by the resource · mission objectives | the with-consumers variant only | that variant's own definition: something spends, costs or unlocks | every chosen consumer behaves as designed |

Neither group claims that any combination of its members was tested.

## Composition matrix

Requirement columns: **Int** = internal, **PF** = player-facing, **WC** = with consumers.

| Capability | Role in the complete feature | Requirement: Int | Requirement: PF | Requirement: WC | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|---|---|
| **Core** | | | | | | | | | |
| Definition | scope, bounds, income policy, whether factors persist, whether the AI ignores it | `REQUIRED` | `REQUIRED` | `REQUIRED` | none | — | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | always, until an owner exists |
| Campaign attachment | which factions (or armies, provinces) have it; its starting amount | `REQUIRED` | `REQUIRED` | `REQUIRED` | none — [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) names it only as a dependency | — | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | always, until an owner exists |
| Scope-specific behaviour | what a non-faction scope implies, such as an amount per new army or province | `CONDITIONAL — if the scope is not faction` | `CONDITIONAL — if the scope is not faction` | `CONDITIONAL — if the scope is not faction` | none | — | [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) — `VERIFIED_REFERENCE` (faction-province scope) | `DONOR_ONLY` | any non-faction scope |
| **Mutation** | | | | | | | | | |
| Factors | the named channels every change goes through, and the player-visible breakdown | `REQUIRED` | `REQUIRED` | `REQUIRED` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) — changes through a factor | — | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) — `VERIFIED_REFERENCE` | `PARTIAL` | a factor design the owner does not cover |
| Script-driven change | script adds or removes amounts through a factor | `IN GROUP change_source` | `IN GROUP change_source` | `IN GROUP change_source` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | [same record](../records/pooled-resource-truth-and-view-reconcile.md), negative 2 | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) — `VERIFIED_REFERENCE` | `COVERED` | — |
| Effect-driven change | effects bound to factors, carried by buildings, bundles, events | `IN GROUP change_source` | `IN GROUP change_source` | `IN GROUP change_source` | none | — | — (the inspected script-driven donor binds no effects) | `UNKNOWN` | this member is chosen |
| **Observation** | | | | | | | | | |
| Reading the current value | anything that depends on the resource reads its real value | `REQUIRED` | `REQUIRED` | `REQUIRED` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | — | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) — `VERIFIED_REFERENCE` | `PARTIAL` — faction-scope script reads | a reader other than faction-scope script |
| Truth held outside the resource | the resource mirrors a count owned elsewhere | `CONDITIONAL — if the resource mirrors state another system owns` | `CONDITIONAL — if the resource mirrors state another system owns` | `CONDITIONAL — if the resource mirrors state another system owns` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | [same record](../records/pooled-resource-truth-and-view-reconcile.md), negative 1 | — | `COVERED` | — |
| Save and load | the value, and any mirrored truth, survive a reload | `REQUIRED` | `REQUIRED` | `REQUIRED` | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) — mirrored case | — | — | `PARTIAL` | a resource whose persistence differs from the mirrored case |
| **Presentation** | | | | | | | | | |
| Name, description and factor text | what the player reads | — | `REQUIRED` | `CONDITIONAL — if the player sees the resource` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | — | — | `COVERED` | — |
| The value on the HUD | the resource appears where the player expects it | — | `REQUIRED` | `CONDITIONAL — if the player sees the resource` | none for a plain top-bar entry | — | [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) — `CANDIDATE_REFERENCE` | `UNKNOWN` | always, for a plain top-bar entry |
| Milestone track | nodes that change state as thresholds are crossed | — | `OPTIONAL` | `OPTIONAL` | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) | [same record](../records/pooled-resource-milestone-nodes.md), negatives 1–2 | [imperial-supplies-milestone-bar](../donors/imperial-supplies-milestone-bar.md) — `VERIFIED_REFERENCE` | `PARTIAL` — one 0–100 track | another scale or host |
| A count on an entry button | a number on the button of a feature that uses the resource | — | `OPTIONAL` | `OPTIONAL` | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) | [same record](../records/hud-button-numeric-badge.md), negative 1 | [great-game-rituals-counter](../donors/great-game-rituals-counter.md) — `VERIFIED_REFERENCE` | `COVERED` | another host or parent type |
| Feedback — sounds, celebration animations | extra feedback on changes | — | `OPTIONAL` | `OPTIONAL` | none | — | — (current data has tables for them; not inspected) | `UNKNOWN` | the design asks for it |
| **Consumers** | | | | | | | | | |
| Upkeep costs | units consume it as upkeep | — | — | `IN GROUP consumers` | none | — | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this member is chosen |
| Recruitment costs | units cost it to recruit | — | — | `IN GROUP consumers` | none | — | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md) — `CONTRAST_REFERENCE` (no vanilla recruitment-cost precedent) | `UNKNOWN` | this member is chosen |
| Other costs | rituals, technologies, buildings and more | — | — | `IN GROUP consumers` | none | — | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md) — `CANDIDATE_REFERENCE` (the shared cost route) | `UNKNOWN` | this member is chosen |
| Threshold unlocks | reaching amounts unlocks options | — | — | `IN GROUP consumers` | none for a gameplay unlock; [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) covers only display | — | [daemon-prince-god-points-threshold-unlocks](../donors/daemon-prince-god-points-threshold-unlocks.md) — `VERIFIED_REFERENCE` (data route); [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) — `VERIFIED_REFERENCE` (script-evaluated) | `DONOR_ONLY` | this member is chosen |
| A character gated by the resource | a unique character tied to the resource | — | — | `IN GROUP consumers` | none | — | [unique-agents-registry](../donors/unique-agents-registry.md) — `CANDIDATE_REFERENCE` (one junction; what it does was not examined) | `UNKNOWN` | this member is chosen |
| Mission objectives | a mission counts the resource | — | — | `IN GROUP consumers` | none | — | — (wiki excerpt only) | `UNKNOWN` | this member is chosen |
| **Other** | | | | | | | | | |
| AI handling | whether and how AI factions value it | `CONDITIONAL — if AI factions have the resource` | `CONDITIONAL — if AI factions have the resource` | `CONDITIONAL — if AI factions have the resource` | none | — | — | `UNKNOWN` | this condition holds |
| Other engine resource systems | constraints, conditions, distributions, scaled effects, transfers | `REQUIREMENT_UNKNOWN` | `REQUIREMENT_UNKNOWN` | `REQUIREMENT_UNKNOWN` | none | — | — (current data has these tables; roles not inspected) | `UNKNOWN` | the design touches any of them |

## Cross-capability dependencies

- Consumers may debit **factors** rather than the resource directly — the one inspected resource
  cost does so ([ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md), a mechanism
  candidate). Design factors before costs.
- A display of state owned elsewhere depends on the truth/view separation being in place.
- Scope decides almost everything downstream: who has the resource, how it is read, how it resets.

## Feature completeness criteria

Every variant — a tester observes:

1. the resource exists in the intended context with the intended starting amount;
2. each chosen change source moves it by the designed amount, through the designed factor;
3. the value is still correct after a save and reload.

**Player-facing**, in addition: the player can find the value and read why it changed.
**With consumers**, in addition: each chosen consumer spends, costs or unlocks exactly as designed,
and nothing happens when the resource is short.

One definition row, a pack that loads, or a number in a debug log is not completion.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| One definition row and nothing else | the wiki pooled-resource guide describes the resource as the centre of a web of records |
| Using the displayed value as the gameplay truth | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) negative knowledge |
| Adding the full target every turn on a resource with persistent factors | same record, negative knowledge |
| Treating presentation or consumers as mandatory for every resource | this Blueprint's variants |
| Taking the vanilla upkeep cost as proof a recruitment cost works | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md) — contrast reference |
| Trusting an older guide's "no table can do this" without checking current data | current data carries cost routes a 2023 guide predates |
| Keeping a milestone donor's owner-bound callback; empty milestone bundles | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) negative knowledge |

## Important UNKNOWNs

- Coverage `UNKNOWN`: effect-driven change; a plain HUD display; recruitment and other costs; a
  resource-gated character; mission objectives; feedback; AI handling; the other engine resource
  systems.
- Requirement unknown: whether the other engine resource systems matter for a given resource.
- Open relations and dimensions: none.

## What this Blueprint does not claim

- That any listed table is required for every resource.
- That a donor's route works for a new resource.

## Sources

Mechanism records and donor entries linked above; Total War Modding wiki *Tutorial:Pooled Resources
Updated* (2022-12-09), *Tutorial:Pooled Resource Unit Costs* (2023-07-15), and the
*Missions/Victory Conditions* search excerpt; current 9.0.1 data and schema for the tables and
references named.
