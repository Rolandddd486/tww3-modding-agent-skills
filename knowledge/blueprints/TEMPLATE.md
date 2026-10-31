# TEMPLATE — Composition Blueprint

> **TEMPLATE — do not treat as feature knowledge or routing authority.** This is the authoring
> template for a Composition Blueprint. It holds no knowledge about any feature and is never a
> routing target: agents route to an actual Blueprint listed in the [Blueprint README](README.md).
> It is a Markdown document shape, not a machine schema — nothing parses, validates or generates
> from it.

## How to use it

1. Copy everything below the line into `knowledge/blueprints/<feature>.md`.
2. Keep every section, in this order. A section that does not apply keeps its heading and says so
   (`None.`, `None found.`, `None evidenced yet.`).
3. Replace each `<placeholder>` and delete every `Author:` note.
4. Use the value meanings in the [Blueprint README](README.md). This template names the values and
   never redefines them.
5. Add the Blueprint to the README's table so that agents can reach it.

## Authoring rules

- **Composition, not recipe.** A Blueprint says what a complete feature must consider and where
  each capability's knowledge lives. It names no required table, callback, UI parent, registration
  or donor internals.
- **Zero knowledge is a valid start.** A new feature type may have mostly `REQUIRED` rows with
  `UNKNOWN` coverage. That Blueprint is still useful: it tells an agent what must be discovered.
  Never invent a mechanism, pick a speculative donor, downgrade an unknown or claim coverage to fill
  a table.
- **Partial composition is a valid state.** `REQUIREMENT_UNKNOWN`, an unresolved relation or an open
  dimension is allowed, provided Important UNKNOWNs lists it. Maturity of the composition and
  coverage of the knowledge are separate.
- **Authority stays with its owner.** Link the mechanism record for causal truth and negative
  knowledge, and the donor entry for what was inspected. Copy neither.
- **Flat document.** No inheritance, include, shared fragment or base Blueprint.

---

# Blueprint: <Feature name> (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad `<feature>` goal.

## Goal

`<The user-facing feature in the player's terms: what a tester sees when the whole feature works.>`

> Author: one paragraph. No table, key, callback or tool names.

## Not this Blueprint

`<Neighbouring goals this Blueprint does not cover, each with where it goes instead.>`

> Author: name at least a narrower mechanism goal (it goes to its owner through the knowledge index)
> and any related feature type that has its own Blueprint. A Blueprint is never an implementation
> recipe.

## Goal variants and dimensions

`<"One goal; no variants or dimensions." — or the table below.>`

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| `<name>` | `<what changes for the player>` | `<mutually exclusive · independently applicable · component-specific · unresolved>` | `<owner, donor or source>` |

**Composition interpretation**: `<how this Blueprint reads a concrete goal to which several variants
or dimensions apply, and its basis — or "not needed: one goal", or "OPEN: <what is not known>">`

> Author: list only dimensions that change which capabilities are required. A Blueprint may combine
> kinds; say so. Variant / goal-dimension composition rule: define when needed; no universal merge
> rule is currently established — do not assume one.

## Composition relations

`<"None." — or the table below.>`

| Group | Relation | Members | When it applies | Basis | Completion meaning |
|---|---|---|---|---|---|
| `<group>` | `<EXACTLY_ONE_OF · AT_LEAST_ONE_OF>` | `<member> · <member>` | `<condition, or "always">` | `<evidence, or the goal's own definition>` | `<what a tester sees when the group is complete>` |

> Author: declare a group only when its cardinality has a basis. A list of alternatives is not a
> cardinality. When the relation is unknown, declare no group: give each alternative
> `CONDITIONAL — if the design uses <it>` and list the open relation under Important UNKNOWNs.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| `<capability>` | `<what breaks if it is missing>` | `<REQUIRED · CONDITIONAL — <condition> · OPTIONAL · REQUIREMENT_UNKNOWN · — · IN GROUP <group>>` | `<owner link and component, or none>` | `<link to the owner's negative item, or —>` | `<donor link — STATUS, or —>` | `<COVERED · PARTIAL — <what is covered> · DONOR_ONLY · UNKNOWN>` | `<the knowledge gap, or —>` |

> Author: with mutually exclusive or component-specific variants, replace the one `Requirement`
> column with one `Requirement: <variant>` column per variant. Blueprints need not share a column
> count. Optional: bold grouping rows to separate capability families, and a short note after the
> table for a concern deliberately left out.

| Field | Holds | Never holds |
|---|---|---|
| Capability | a composition concern, in the feature's terms | a table, file or API name |
| Role in the complete feature | what the feature loses without it | an implementation step |
| Requirement | one value per concrete goal or variant | an evidence status |
| Mechanism authority | the owner, used only within its stated boundary | a restated causal chain; an owner outside its boundary |
| Known negative routes | links to the owner's negative knowledge | copied failure history |
| Donor reference (status) | an exemplar to inspect, with the status of that use | something to copy; a substitute for the owner |
| Coverage | whether knowledge can route the capability today | whether the capability is required |
| Discovery trigger | the knowledge gap that makes Discovery necessary | a guessed implementation target |

> Author: a good trigger names the gap — "no applicable owner covers acquisition through the
> requested recruitment surface". A bad one presumes the answer — "find the correct Lua callback".

## Cross-capability dependencies

- `<capability A must exist before capability B, and why — linking the owner for the reason>`

> Author: composition order and coupling only. Do not copy a mechanism's causal chain or state a
> mechanism fact beyond its inspected scope.

## Feature completeness criteria

A tester observes, in the running game:

1. `<an observable outcome of the whole feature>`

`<What is not completion on its own: for example a built pack, no crash, one DB row, a created
component.>`

> Author: outcomes of the whole user-facing feature, per variant where they differ.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| `<a way the feature looks finished but is not>` | `<owner negative item, donor fact, or composition knowledge>` |

> Author: only evidence-backed traps. No speculative failure modes. If none: `None evidenced yet.`

## Important UNKNOWNs

- Coverage `UNKNOWN`: `<capabilities>`, or none.
- Central `PARTIAL` gaps: `<optional>`.
- Requirement unknown: `<capabilities>`, or none found.
- Open relations and dimensions: `<unresolved groups, open composition interpretations>`, or none.

## What this Blueprint does not claim

- `<phrased for this feature: not a universal engine architecture, not a complete implementation
  recipe, not a current-version guarantee, not permission to copy donor internals>`

## Sources

`<Material sources by name and date; the game version and build of any vanilla inspection. Never
copied source bodies.>`
