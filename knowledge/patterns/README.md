# Patterns — the general routes

A pattern is the general way to do one kind of thing, earned from several working records, a released
mod and the game's own data. It tells an agent what to build, which parts are parameters, and what
breaks it. A record shows one place the route was proven; the pattern says how to use it anywhere.

| Pattern | Use it to… |
|---|---|
| [new-object-from-vanilla](new-object-from-vanilla.md) | make any new unit, building, technology, skill, ability, item, trait, mission or character |
| [effect-delivery](effect-delivery.md) | give any effect from a building, technology, skill, trait, item or bundle, to the right receiver |
| [unit-payload-delivery](unit-payload-delivery.md) | give units an ability, an attribute, an on-hit state or a stat, whatever it is |
| [node-trees](node-trees.md) | build or change a skill tree or a technology tree |
| [campaign-script-lifecycle](campaign-script-lifecycle.md) | write campaign scripts that run once, keep state, survive reloading, and show things at the right moment |
| [battle-script-routines](battle-script-routines.md) | write battle scripts that watch units and fire abilities |

## How to use a pattern

- A new value of a pattern's parameter — a different payload, unit, building, carrier or number —
  is ordinary work. Build it and have it tested in game. It is not an unknown.
- "What breaks it" lists what is known to crash the game or stop the feature working. Respect those
  points; nothing else blocks you.
- A pattern links the records it comes from. Open a record when you need the detail of one step.

## What a pattern owns, and what it does not

| A pattern owns | A pattern does not own |
|---|---|
| the general route and its parameters | the runtime evidence — the [records](../records/) own it |
| what breaks it | donor internals — the [donor entries](../donors/README.md) own them |
| the evidence it was derived from | a feature's full list of parts — the [Blueprints](../blueprints/README.md) own it |

A pattern is established when it meets
[ARCHITECTURE_DIRECTION §10](../../docs/design-history/ARCHITECTURE_DIRECTION.md). When a record it
links changes, re-check the pattern in the same change.
