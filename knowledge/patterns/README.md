# Generalized patterns

A pattern states a structure that recurs across several mechanism owners and vanilla data. It says
which parts of that structure vary, so an agent can carry a proven route to a new payload, target or
context without treating the change as an unknown.

| Pattern | Use it when |
|---|---|
| [unit-payload-delivery](unit-payload-delivery.md) | a skill, trait, item, technology, building or bundle must give units an ability, an attribute, a state or a stat — especially when an owner proves the route for a different one |

## What a pattern owns, and what it does not

| A pattern owns | A pattern does not own |
|---|---|
| the shared structure, in general terms | mechanism facts and runtime evidence — the [records](../records/) own them |
| its variable dimensions, each with its evidence | any claim wider than its narrowest source |
| what does not generalize | donor internals — the [donor entries](../donors/README.md) own them |
| the evidence it was derived from | a Blueprint's composition |

## Status

- **Established**: meets every condition of
  [ARCHITECTURE_DIRECTION §10](../../docs/design-history/ARCHITECTURE_DIRECTION.md). Workflow Skills
  and Blueprints may rely on its variable dimensions.
- **Candidate**: meets fewer conditions. It must say so at the top, and nothing may cite it as
  coverage.

A dimension that a pattern lists as variable, with its evidence, is a target parameter for the owners
the pattern abstracts. A new value of it still needs that owner's in-game acceptance test.

When an owner the pattern links changes, re-check the pattern in the same change.
