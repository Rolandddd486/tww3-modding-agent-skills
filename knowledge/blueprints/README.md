# Composition Blueprints

**Start here for a composite feature goal** — a request for a whole feature such as "make a campaign
UI panel", "create a legendary lord" or "add a pooled resource". A Blueprint says what a complete
version of that feature must consider, which parts are already covered by knowledge, which vanilla
structures are worth inspecting, and which parts are unknown. Only then does each capability go
through the ordinary reuse or Discovery workflow.

**Do not start here for a narrow mechanism goal** — "make this skill give the army an ability" names
one mechanism. Go straight to its owner through the [knowledge index](../INDEX.md).

| Blueprint | Composite goal |
|---|---|
| [campaign-ui-panel](campaign-ui-panel.md) | a campaign panel the player opens, reads, uses and closes |
| [unique-lord](unique-lord.md) | a named, unique legendary lord the player commands |
| [pooled-resource](pooled-resource.md) | a campaign resource, optionally shown to the player and consumed by other systems |
| [unique-hero](unique-hero.md) | a named, unique hero the player obtains, moves, embeds and uses for map actions |

[LORD_HERO_COMPOSITION_COMPARISON](LORD_HERO_COMPOSITION_COMPARISON.md) compares the two character
Blueprints. It is analysis, not a Blueprint.

Blueprints own **composition** only. Mechanism facts live in the [mechanism records](../records/);
vanilla exemplars live in the [donor entries](../donors/README.md). See
[`../../ARCHITECTURE_DIRECTION.md`](../../ARCHITECTURE_DIRECTION.md) §8.

## Reading a composition matrix

Each capability row carries two independent judgements.

### Requirement — is this capability needed for the goal?

Judged per **goal variant** (one column per variant when a Blueprint has several).

| Value | Meaning |
|---|---|
| `REQUIRED` | the variant is not complete without it |
| `CONDITIONAL — <condition>` | required only when the named condition holds; the condition is always written out |
| `OPTIONAL` | the variant is complete without it; add it only on request |
| `REQUIREMENT_UNKNOWN` | there is reason to think it matters, but the evidence cannot yet say whether the variant needs it |
| `—` | not part of this variant |

`REQUIREMENT_UNKNOWN` is about composition only. It never means "we don't know how to build it".

### Composition groups — choices between capabilities

Some requirements are about a set of capabilities, not one. They are declared once per Blueprint, as
a relation over rows, not as extra requirement values:

| Relation | Meaning |
|---|---|
| `EXACTLY_ONE_OF(group)` | the complete feature uses one member of the group, not several |
| `AT_LEAST_ONE_OF(group)` | the complete feature uses one or more members |

Members of a group carry the requirement `IN GROUP <group>` instead of their own value; the group
states when it applies.

### Coverage — do we already know how to build it?

| Value | Meaning |
|---|---|
| `COVERED` | a mechanism owner covers the capability as this Blueprint states it (a new target still needs its own acceptance test) |
| `PARTIAL` | a mechanism owner covers some forms, targets or variants; the Discovery trigger names what is not covered |
| `DONOR_ONLY` | no mechanism owner, but at least one donor is a `VERIFIED_REFERENCE` for this capability |
| `UNKNOWN` | no mechanism owner and no verified donor; a `CANDIDATE_REFERENCE` alone does not lift a row out of `UNKNOWN` |

Requirement and coverage are independent: `REQUIRED` with `UNKNOWN` coverage, and
`REQUIREMENT_UNKNOWN` with `DONOR_ONLY` coverage, are both legitimate.

Known failed routes are **not** a coverage value. They are listed in their own column and link to
the negative knowledge inside the mechanism owner.

### Donor references

Each donor link in a matrix carries the status of *that use* — the same donor can serve different
capabilities differently. See the [donor README](../donors/README.md).
