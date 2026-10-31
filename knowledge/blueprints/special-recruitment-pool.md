# Blueprint: Special Recruitment Pool (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad goal of a faction-level special recruitment pool — a renown- or
> mercenary-style button, panel and stock.

## Goal

The faction has a special recruitment button that opens a panel of particular units with stock. The
player recruits from it, stock grows on the intended events, unwanted entries do not appear, and the
whole state survives saving and reloading — with paid content offered only to its owners.

## Not this Blueprint

- The units themselves: [Custom Unit](custom-unit.md).
- Ordinary building recruitment: [Custom Unit](custom-unit.md) and [Building Chain](building-chain.md).
- Province-level mercenary pools and raise-dead style recruitment: not covered by any owner here;
  they start at Discovery.
- One narrow step — "add one more of this unit to the pool" — goes straight to its owner through the
  [knowledge index](../INDEX.md).

## Goal variants and dimensions

Kind: **independently applicable dimensions**, each written as the condition on the rows it changes.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Stock from events | stock arrives through choices or rewards | independently applicable | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) |
| Starts empty | the pool exists before its first entry | independently applicable | same owner, component D |
| Inherited entries | the faction inherits entries it must not show | independently applicable | [native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md) |
| Entries withdrawn | entries must later be removed | independently applicable | same pool owner, component E |
| Cross-culture or paid units | entries from other cultures or paid content | independently applicable | pool owner; [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) |

**Composition interpretation**: each condition is evaluated on its own and the rows it makes
required add up.

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| **The pool** | | | | | | | |
| Pool data closure | the pool, its faction binding, unit groups and text exist | `REQUIRED` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) — static part of its chain | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 1 | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `VERIFIED_REFERENCE` | `COVERED` — one faction's own pool | other pool kinds |
| The pool appears for the faction | the button shows and the panel opens | `REQUIRED` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negatives 1, 2 | — | `COVERED` — with positive stock registered | the button before any entry exists |
| Button and panel text | the player reads what the pool is | `REQUIRED` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A — the panel opens with correct text | — | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `CANDIDATE_REFERENCE` | `COVERED` | — |
| **Entries and stock** | | | | | | | |
| Registering a new entry | a unit appears in the pool for the first time | `REQUIRED` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) A, B | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negatives 4, 5 | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `VERIFIED_REFERENCE` | `COVERED` | — |
| Increasing stock | an existing entry gains more units | `REQUIRED` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) B | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 5 (component F crashed) | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `VERIFIED_REFERENCE` | `COVERED` | — |
| Stock from choices or rewards | the intended event adds the intended unit, once | `CONDITIONAL — if stock comes from events` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) — dilemma with a harmless payload, script handler | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negatives 3, 6 | — | `COVERED` | other event kinds |
| Units from other cultures | foreign units are recruitable from the pool | `CONDITIONAL — if entries come from other cultures` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) — cross-culture units worked, each confirmed on its own | — | — | `PARTIAL` — per confirmed unit | every new foreign unit |
| Rank restrictions | an entry needs a character rank | `OPTIONAL` | none | — | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this capability is chosen |
| Replenishment and caps | stock refills or is capped by the pool itself | `OPTIONAL` | none | — | [mercenary-pool-structure](../donors/mercenary-pool-structure.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this capability is chosen |
| **Lifecycle** | | | | | | | |
| Pool before the first entry | the pool is usable before anything is awarded | `CONDITIONAL — if the pool starts empty` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) D (pending) | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 7 | — | `PARTIAL` — the first-award path is pending | the button before the first award, and its save and load |
| State across save and load | registration and stock continue after reloading | `REQUIRED` | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) — persisted registered state | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 6 | — | `PARTIAL` — the stock-increase path after reload; the first-award path is pending | save and load of the first-award path |
| Removing an entry | a withdrawn unit no longer shows | `CONDITIONAL — if entries must be withdrawn` | none — the owner's component E found no supported route | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 7 | — | `UNKNOWN` | this condition holds |
| **Panel content** | | | | | | | |
| Hiding inherited entries | inherited cards do not show, the mod's cards do | `CONDITIONAL — if the faction inherits entries it must not show` | [native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md) A, C | [same record](../records/native-panel-card-hiding-by-exact-component-id.md) negatives 1–5 | — | `PARTIAL` — the first panel open; later lifecycle pending | close and reopen, refresh, save and load |
| Paid content | paid units are offered only to owners | `CONDITIONAL — if entries come from paid content` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) A | [same record](../records/paid-content-entitlement-gate.md) negatives 1, 2 | — | `PARTIAL` — the entitled path | the refusal path |
| AI use | AI factions recruit from the pool | `CONDITIONAL — if AI factions use it` | none | — | — | `UNKNOWN` | this condition holds |

**Community guidance, for composition only.** CA's WH3 episodic-scripting documentation (C3 in
Sources) gives the full argument list of the singular registration call. It also says the plural call
works only for a unit already in the pool, which agrees with the owner's component B. These are
source claims, not mechanism authority.

## Cross-capability dependencies

- Data closure first, then one singular registration per entry, then plural increments only
  ([faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md)).
- An event grant's idempotency flag is written only after the add helper reports success (same
  owner).
- Hiding inherited cards needs a known list container and exact ids, re-acquired on every panel
  generation ([native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md)).
- Paid entries are checked in the same function, before the call that adds them
  ([paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md)).

## Feature completeness criteria

A tester observes, in the running game:

1. The button appears and the panel opens with its own text.
2. The intended entries show with the intended stock, and recruiting consumes it.
3. Each intended event adds its unit, once.
4. Unwanted entries are absent — checked against the pool model, not only against the cards shown.
5. After a reload, increments continue without re-registering or resetting.
6. Paid entries reach only owners.

Not completion on its own: pool rows that load, a visible card, or a stock number seen once.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| Pool rows alone taken to create the pool | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 1 |
| The singular add repeated for an existing entry — a crash | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 5, component F |
| The plural add used for a unit with no entry | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 4 |
| The engine's add-mercenary dilemma payload used to grant stock | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 3 |
| Zero stock used to hide an entry | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 7 |
| A missing card taken as a missing entry | [same record](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 8 |
| Walking the live panel recursively to find cards — a crash | [native-panel-card-hiding…](../records/native-panel-card-hiding-by-exact-component-id.md) negative 1 |
| Hiding on the bare units-panel event, before the cards exist | [same record](../records/native-panel-card-hiding-by-exact-component-id.md) negative 4 |

## Important UNKNOWNs

- Coverage `UNKNOWN`: removing an entry; AI use.
- Central `PARTIAL` gaps: the pool before its first entry, and its save and load; hiding beyond the
  first panel open.
- Requirement unknown: none found.
- Open relations and dimensions: why vanilla pools exist for vanilla factions while data rows alone
  gave a mod faction none — the panel-hiding owner records a start-position-dependent pool state, and
  this was not isolated.

## What this Blueprint does not claim

- Not a pool recipe, and not a removal route.
- Not a claim about province pools, raise-dead features or other titles' APIs.
- Not a current-version guarantee for any owner.

## Sources

Mechanism records linked above; donor entry
[mercenary-pool-structure](../donors/mercenary-pool-structure.md), inspected on game 9.0.4.0 (Steam
build 25961564), 2026-10-31.

External source, read 2026-10-31 (source claims, not mechanism authority):

- C3 — CA, *Episodic scripting* (WH3 campaign script documentation),
  chadvandy.github.io/tw_modding_resources/WH3/campaign/episodic_scripting.html (last updated
  2026-09-11).
