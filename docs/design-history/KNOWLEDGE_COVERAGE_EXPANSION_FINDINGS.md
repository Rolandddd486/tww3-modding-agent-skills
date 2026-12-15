# Knowledge Coverage Expansion — findings (prototype)

> 2026-10-31. Question: what can the existing 65 mechanism records let an agent build, and which
> Composition Blueprints were missing? Inventory: [COVERAGE_MAP.md](../../knowledge/COVERAGE_MAP.md).
> Gaps: [GAPS.md](../../knowledge/GAPS.md).

## Evidence used this round

- All 65 records, read in full. None was changed, revalidated or re-baselined.
- Vanilla game **9.0.4.0** (Steam build 25961564), read-only:
  - the shipped database tables, read with `rpfm_cli` (bundle 4.7.109, binary 4.7.4) and schema
    `5d841c5`; 1598 of 1603 tables decode;
  - the English loc pack, the UI pack's file list and the shipped script pack.
  - The project RPFM Adapter reported a stale managed state, so `rpfm_cli` was used directly.
- Community sources, read-only:
  - Steam guides: two for WH3, several WH2-era;
  - CA's WH3 campaign script documentation;
  - one Workshop description.
  - The Total War Modding wiki refused every connection. Guide claims appear in the Blueprints only as
    labelled notes; they never set coverage.

## 1. How many feature families do the 65 records support?

**Twelve families have a Blueprint.** The four existing ones are campaign UI panel, pooled resource,
unique lord and unique hero. The eight added this round are:

- custom unit
- building chain
- technology tree
- mission
- character skill tree
- battle ability
- special recruitment pool
- playable faction start

Five further families have records but no Blueprint:

- magic item / ancillary (3 records)
- trait / character progression (3)
- faction-wide mechanics (3)
- diplomacy (3, mostly negative)
- travel network (2)

63 of 65 records are now cited by at least one Blueprint, against 31 before this round; 56 are
cited by at least one new Blueprint. The two uncited records are a narrow teleport mechanism and a
retired environment workaround.

## 2. Which records are reused at high value by several Blueprints?

| Owner | Blueprints | Why it travels |
|---|---|---|
| `mod-loc-precedence-and-language-neutral-text` | 11 | every feature has text |
| `paid-content-entitlement-gate` | 5 | every feature that grants vanilla content |
| `technology-carrier-skill-conditional-army-attribute` | 5 | the hidden-carrier-skill delivery shape |
| `true-recruitment-mission-objective` | 4 | missions, unit unlocks, character unlock chains |
| `agent-skill-to-parent-army-ability-or-attribute`, `character-ability-clone-vortex-and-summon`, `replacing-a-visible-skills-ability-save-safely`, `item-skill-display-grant-and-tooltip-layers` | 4 each | skill, ability and character features share them |
| `raw-startpos-byte-override` | 4 | every "present from the start" route meets it |
| `custom-unit-to-settlement-garrison-delivery`, `faction-mercenary-pool-entry-registration-and-stock`, `hidden-inherited-buildings-still-recruit` | 3 each | units, buildings and recruitment meet here |

The skill-delivery cluster serves lords, heroes, skill trees, technologies and abilities. It is the
densest reuse in the library.

## 3. Which new Blueprints are already useful?

| Blueprint | Rows | Covered · Partial · Donor-only · Unknown | Owners reused |
|---|---|---|---|
| Character Skill Tree | 18 | 8 · 8 · 1 · 1 | 15 |
| Battle Ability | 18 | 8 · 8 · 0 · 2 | 16 |
| Building Chain | 18 | 7 · 6 · 3 · 2 | 10 |
| Special Recruitment Pool | 15 | 6 · 5 · 2 · 2 | 3 |
| Custom Unit | 18 | 4 · 7 · 5 · 2 | 12 |

- **Character Skill Tree, Battle Ability and Building Chain** are useful now. Most rows route to an
  owner, and every remaining gap is named.
- **Special Recruitment Pool** rests on few owners, but one of them has seven components. That makes
  it the Blueprint that prevents the most concrete failures: a crash, a hidden-but-present entry,
  and a missing button.
- **Custom Unit** is useful mainly because it stops the commonest partial result: a unit that works
  in Custom Battle and nowhere else.

## 4. Which Blueprints are still knowledge-poor?

- **Playable Faction Start** (20 rows: 5 · 12 · 0 · 3).
  - Being selectable is `UNKNOWN`.
  - The start position is covered only as an unchanged third-party copy.
  - Every front-end row was observed inside a third-party front end.
- **Technology Tree** (16 rows: 4 · 6 · 4 · 2). The tree's own research semantics are donor-only:
  effects, prerequisites and cost.
- **Mission** (15 rows: 2 · 10 · 2 · 1). Ten rows are partial, because only two objective types and
  one script-owned condition are covered.

## 5. The largest gameplay/modding gaps

1. A mod unit recruited from a building (blocks two Blueprints).
2. What researching a technology does, and when it can be researched.
3. Building effects at ordinary scopes.
4. Stat effects from skills, and a lord's effects on his own army.
5. Making a faction selectable, and its start position.

A spot check of the source project's own validated paths found no owner for gaps 1–3 either: the
tables involved appear there only in records already migrated. These
need Discovery with runtime acceptance, not migration.

## 6. Did agent usefulness improve?

Yes. Before this round a broad "make a unit / building / technology tree / mission / skill tree /
ability / pool / playable faction" goal had no composition view, and only one record in two was
reachable from any Blueprint. Now each of those goals opens a matrix that does four things:

- names the capabilities a complete feature needs;
- routes 56 records to them;
- names a vanilla exemplar for 17 donor-only rows;
- lists the 15 unknown rows as Discovery targets.

The walkthrough below passed 11 of 12 goals.

### Agent usefulness walkthrough

| User goal | Route | Reused knowledge | Discovery gap | Result |
|---|---|---|---|---|
| Create a custom unit for my faction (broad) | index → [custom-unit](../../knowledge/blueprints/custom-unit.md) | garrison owner (identity, Custom Battle), text, paid-content, pool and grant owners; Daemonettes donor | recruitment from a building, card, stats: donor-only | PASS |
| Create a new technology tree (broad) | index → [technology-tree](../../knowledge/blueprints/technology-tree.md) | visibility, layout and tab owner; trait and carrier payload owners | effects, prerequisites, cost: donor-only | PASS |
| Create a building chain (broad) | index → [building-chain](../../knowledge/blueprints/building-chain.md), Secondary column | chain shape, edges, browser, availability owners | recruitment (donor-only), most effects | PASS |
| Make this faction playable (broad) | index → [playable-faction-start](../../knowledge/blueprints/playable-faction-start.md), Unlock column | 20 owners: intro, campaign-select presentation, text, start leader | being selectable and the start position: `UNKNOWN` / `PARTIAL` | PASS — the gap is stated, not hidden |
| Create a mission chain (broad) | index → [mission](../../knowledge/blueprints/mission.md) | recruitment and exact-force objectives, scripted condition, dilemma chain owners | other objective types; failure paths | PASS |
| Add this unit to a settlement garrison (narrow) | index → `custom-unit-to-settlement-garrison-delivery` directly | that owner, which links the permission-leak owner | other factions' garrisons | PASS — no Blueprint opened |
| Attach a trait to a character (narrow) | index → `character-native-trait-grant`, or `technology-research-to-visible-character-trait` when research grants it | the owner | traits from gameplay events | PASS |
| Give a hero's army an ability through a skill (narrow) | index → `agent-skill-to-parent-army-ability-or-attribute` directly | the owner's two branches | other unit sets or scopes | PASS |
| A custom unit recruitable from a new building (mixed) | [custom-unit](../../knowledge/blueprints/custom-unit.md) `campaign_entry` → [building-chain](../../knowledge/blueprints/building-chain.md) *Unit recruitment*; each links the other | identity, chain, browser owners; both donors | one gap, the same in both Blueprints (H1) | PASS |
| A pooled resource consumed by recruitment (mixed) | [pooled-resource](../../knowledge/blueprints/pooled-resource.md) consumers column; [custom-unit](../../knowledge/blueprints/custom-unit.md) cost row points there | truth and view owner; Ogre upkeep donor as contrast | recruitment cost: `UNKNOWN` | PASS |
| A legendary lord with a faction-only skill branch (mixed) | [unique-lord](../../knowledge/blueprints/unique-lord.md) skill row → [character-skill-tree](../../knowledge/blueprints/character-skill-tree.md), Edit column | faction-scoped substitution, load closure | the lord's own-army effects (H4) | PASS |
| Create a magic item (broad) | no Blueprint; the index's two item owners | skill-granted personal items only | equip closure, items from missions, drops or research — and no composition view | **ISSUE** |

The ISSUE is a missing Blueprint, not a routing fault. The index routes only the skill-delivery
part, so an agent could take skill delivery for the whole item feature. It is the clearest candidate
for a later Blueprint.

## 7. What is most worth adding next?

**Specific missing mechanisms** (gaps H1–H4), before more Blueprints:

- Each of them turns donor-only rows into covered rows in two or more Blueprints.
- The Blueprints already name the exact donor to start Discovery from.
- More Blueprints now would mostly add `UNKNOWN` rows: the remaining families have three records or
  fewer.
- More donors would not lift the gaps, because donor-only is already where they stand.
- Patterns are not yet needed by any route.

## MODEL NOTES

The existing Blueprint model expressed every feature without change. Recorded inconveniences:

1. **Community guide claims had no column.** They became a labelled note after the matrix and a
   Sources entry. That kept them out of coverage and authority, and needed no new value.
2. **A mixed goal spans two Blueprints** (a unit recruited from a building). Cross-links in
   *Cross-capability dependencies* were enough, and no merge rule was needed.
3. **Owners bound to a third-party environment** (the front-end and intro owners) fit as `PARTIAL`
   with the context written into the coverage cell. Six rows of the faction-start Blueprint read that
   way.
4. **Donor use rows and Blueprint rows must use the same capability name.** A first draft did not,
   and a scratch cross-check caught it. Statuses already agreed.

## Possible future pattern

Several Blueprints repeat one shape: a definition that loads and even shows, but stays inert until a
separate registration or delivery layer exists. Examples are a technology tab junction, a building-set
row, a pool's runtime registration and a unit's military permission.
