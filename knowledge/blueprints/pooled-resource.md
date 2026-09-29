# Blueprint: Pooled Resource (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. See
> [`../../ARCHITECTURE_DIRECTION.md`](../../ARCHITECTURE_DIRECTION.md) §8.

## Goal

A resource that exists in the intended campaign context, changes the way the design says it should,
can be read correctly by whatever depends on it, survives saving and loading — and, only when the
goal asks for it, is shown to the player or consumed by other systems.

**Not this Blueprint**: the campaign panel that might show the resource (see
[Campaign UI Panel](campaign-ui-panel.md)); battle resources such as Winds of Magic, except where a
campaign resource converts into one.

## Goal variants

The composition is different for each; the matrix marks which capabilities each one needs.

| Variant | Meaning |
|---|---|
| **Internal** | a hidden value driving script or effects; the player never sees it directly |
| **Player-facing** | the player sees the value and understands why it changes |
| **With consumers** | something spends it, costs it, or unlocks at thresholds of it |

## Composition matrix

Requiredness is Blueprint completion semantics. `CORE` means no variant is complete without it.

### Resource core

| Capability | Role | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Definition | scope, bounds, income policy, whether factors persist, whether the AI ignores it | CORE | none | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) (faction scope) | donor-only | always, until an owner exists |
| Campaign attachment | which factions (or armies, provinces) have it, and the starting amount | CORE | none — [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) names the attachment only as a dependency | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) (one campaign group, starting amount 0) | donor-only | always, until an owner exists |
| Scope-specific behaviour | what a non-faction scope implies — for example a starting amount per new army or province | CONDITIONAL — non-faction scope | none | [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) (faction-province scope, reset on events) | donor-only | any non-faction scope |

### Mutation and delivery

| Capability | Role | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Factors | the named channels every change goes through, and what the player sees in a breakdown | CORE | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) (changes through a factor) | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) (four factors) | partially covered | a factor design the owner does not cover |
| At least one change source | the resource actually moves | CORE | see the two rows below | — | depends on the source chosen | — |
| Script-driven change | script adds or removes amounts through a factor | CONDITIONAL | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) | covered | — |
| Effect-driven change | effects bound to factors, carried by buildings, bundles, events | CONDITIONAL | none | none inspected — the script-driven donor binds no effects | UNKNOWN (the wiki guide describes it) | always, for this source |

### Observation and truth

| Capability | Role | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Reading the current value | anything that depends on the resource reads its real value | CORE | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) | covered for script reads | a reader other than faction-scope script |
| Truth held outside the resource | the resource mirrors a count owned elsewhere | CONDITIONAL — when the resource displays state another system owns | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) | — | covered | — |
| Save and load | value, and any mirrored truth, survive a reload | CORE | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) (a mirrored resource) | — | covered for the mirrored case | a resource whose persistence differs |

### Presentation — player-facing variant only

| Capability | Role | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Name, description and factor text | what the player reads | CONDITIONAL — player-facing | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | — | covered | — |
| The value on the HUD | the resource appears where the player expects it | CONDITIONAL — player-facing | none for a plain top-bar entry | [cathay-harmony-resource-widget](../donors/cathay-harmony-resource-widget.md) | UNKNOWN for a plain top-bar entry | always, for a plain top-bar entry |
| Milestone track | nodes that change state as thresholds are crossed | OPTIONAL | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) | [imperial-supplies-milestone-bar](../donors/imperial-supplies-milestone-bar.md) | covered for one 0–100 track | another scale or host |
| A count on an entry button | a number on the button of a feature that uses the resource | OPTIONAL | [hud-button-numeric-badge](../records/hud-button-numeric-badge.md) | [great-game-rituals-counter](../donors/great-game-rituals-counter.md) | covered for one badge | another host or parent |
| Feedback — sounds, celebration animations | extra feedback on changes | OPTIONAL | none | current data has tables for them; not inspected | UNKNOWN | the design asks for it |

### Consumers — with-consumers variant only

| Capability | Role | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Upkeep costs | units consume it as upkeep | CONDITIONAL | none | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md) | donor-only | always, until an owner exists |
| Recruitment costs | units cost it to recruit | CONDITIONAL | none | none — no vanilla unit has such a cost in current data; the wiki's unit-cost guide builds it with script-driven UI | UNKNOWN | always |
| Other costs | rituals, technologies, buildings and more reference resource costs in current data | CONDITIONAL | none | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md) (the cost route) | UNKNOWN | always |
| Threshold unlocks | reaching amounts unlocks options | CONDITIONAL | none for a gameplay unlock; [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) covers only display | [daemon-prince-god-points-threshold-unlocks](../donors/daemon-prince-god-points-threshold-unlocks.md) (data route); [emp-progress-script-driven-resource](../donors/emp-progress-script-driven-resource.md) (script-evaluated) | donor-only | always, for a gameplay unlock |
| A character gated by the resource | a unique character tied to the resource | CONDITIONAL | none | [unique-agents-registry](../donors/unique-agents-registry.md) (one vanilla case) | donor-only | always |
| Mission objectives | a mission counts the resource | CONDITIONAL | none | wiki excerpt only | UNKNOWN | always |

### Other

| Capability | Role | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| AI handling | whether and how AI factions value it | CONDITIONAL — AI factions have it | none | the definition's AI flag; current data has AI budget tables for resources, not inspected | UNKNOWN | the design needs AI behaviour |
| Other engine resource systems | constraints, conditions, distributions, scaled effects, transfers | UNKNOWN | none | current data has these tables; their roles were not inspected | UNKNOWN | the design touches any of them |

## Requiredness by variant

| Capability group | Internal | Player-facing | With consumers |
|---|---|---|---|
| Resource core; factors; one change source; reading; save/load | CORE | CORE | CORE |
| Text; the value on the HUD | not needed | required | required if the player spends it |
| Milestones, badge, feedback | not needed | optional | optional |
| Consumer rows | not needed | not needed | the ones the design names |

## Cross-capability dependencies

- Consumers debit **factors**, not the resource directly — in current data a resource cost points at
  a pooled-resource factor. Factor design comes before cost design.
- A display that shows state owned elsewhere depends on the truth/view separation being in place.
- Scope decides almost everything downstream: who has the resource, how it is read, how it resets.

## Feature completeness criteria

For every variant, a tester observes:

1. the resource exists in the intended context (the right factions, armies or provinces) with the
   intended starting amount;
2. each designed change source moves it by the designed amount, through the designed factor;
3. the value is still correct after a save and reload.

Player-facing, in addition: the player can find the value and read why it changed.
With consumers, in addition: each named consumer spends, costs or unlocks exactly as designed, and
nothing happens when the resource is short.

One definition row, a pack that loads, or a number in a debug log is not completion.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| One definition row and nothing else — no attachment, no factors, no source of change | the wiki pooled-resource guide describes the resource as the centre of a web of records |
| Using the displayed value as the gameplay truth, and losing information above its display range | [pooled-resource-truth-and-view-reconcile](../records/pooled-resource-truth-and-view-reconcile.md) negative 1 |
| Adding the full target every turn on a resource with persistent factors, so it accumulates | same record, negative 2 |
| Treating UI presentation or consumers as mandatory for every resource | this Blueprint's variants; the internal variant needs neither |
| Assuming a recruitment cost works like the vanilla upkeep cost | [ogre-meat-unit-upkeep-cost](../donors/ogre-meat-unit-upkeep-cost.md): no vanilla recruitment-cost row exists |
| Trusting a 2023 guide's "no table can do this" without checking current data | current data now carries resource-cost routes the guide predates |
| Keeping a milestone donor's faction-bound callback | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) |
| Empty milestone bundles, which the engine does not emit | same record |

## Important UNKNOWNs

- Effect-driven change sources, as a verified route.
- A plain top-bar display of a new resource.
- Recruitment costs, and every cost or unlock route as a verified mod route.
- AI handling; the other engine resource systems; non-faction scopes in practice.

## What this Blueprint does not claim

- That any listed table is required for every resource.
- That a donor's route works for a new resource.

## Sources

Mechanism records and donor entries linked above; Total War Modding wiki *Tutorial:Pooled Resources
Updated* (2022-12-09) for the composition shape, *Tutorial:Pooled Resource Unit Costs* (2023-07-15),
and the *Missions/Victory Conditions* search excerpt; current 9.0.1 data and schema for the tables
and references named.
