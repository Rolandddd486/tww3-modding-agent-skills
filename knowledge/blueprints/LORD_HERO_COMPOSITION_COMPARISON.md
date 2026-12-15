# Lord / Hero composition comparison (analysis, prototype)

> An analysis document, **not** a Blueprint and not an authority. Composition authority stays in
> [Unique Lord](unique-lord.md) and [Unique Hero](unique-hero.md); mechanism authority stays in the
> [mechanism records](../records/). Written 2026-10-31, after the Unique Hero Blueprint was composed
> on its own.

## The rule this comparison applies

Two Blueprints sharing a concern shows only that a shared **composition vocabulary** may exist. It
does not show a shared DB chain, registration, acquisition, recruitment route, lifecycle, UI or
uniqueness mechanism. Each shared mechanism below has its own evidence.

| Category | Meaning here |
|---|---|
| `SHARED_CONCERN_SHARED_MECHANISM` | both need it, and the same canonical mechanism owner is applicable to both concerns within its stated applicability boundary |
| `SHARED_CONCERN_DIFFERENT_MECHANISM` | both need it, but the owner, its applicability or the route differs, with evidence |
| `LORD_SPECIFIC` | material only to the Lord Blueprint on current evidence |
| `HERO_SPECIFIC` | material only to the Hero Blueprint on current evidence |
| `UNKNOWN` | current evidence cannot classify it |

**Which side verified an owner.** The public records mostly say "one character". The
[migration manifest](../../provenance/MIGRATION_MANIFEST.md) names each record's source document,
and those names show the agent type: hero sources for most character records, a faction-leader
source for three. A shared mechanism here is therefore usually runtime-proven on **one** side only;
using it on the other side is a new target with its own acceptance test.

**What a shared mechanism does not mean.** `SHARED_CONCERN_SHARED_MECHANISM` says that one owner
applies to both concerns within its stated boundary. It does **not** say that the evidence is
equally strong for both, that the owner was runtime-verified on both lords and heroes, that the
implementation target is the same, or that the owner applies to every lord or hero. The mechanism
evidence itself is unchanged by this classification.

## Comparison

| Composition concern | Unique Lord | Unique Hero | Concern relationship | Mechanism relationship | Evidence | Future abstraction candidate |
|---|---|---|---|---|---|---|
| Battle-side representation | `REQUIRED`, `UNKNOWN` | `REQUIRED`, `UNKNOWN` | shared | `UNKNOWN` | no owner on either side | shared vocabulary only |
| Campaign identity | `REQUIRED`, `DONOR_ONLY` | `REQUIRED`, `COVERED` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: unique registration ([unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md), two heroes); none of five inspected lords is registered; 1 of 128 `legendary_lords` subtypes is ([unique-agents-registry](../donors/unique-agents-registry.md), 9.0.4) | vocabulary only; the routes must stay separate |
| Recruitment category | `REQUIREMENT_UNKNOWN`, `DONOR_ONLY` | not a row | Lord only | `LORD_SPECIFIC` | the inspected lords use `legendary_lords`; the 59 registered non-general unique heroes have none (9.0.4) | — |
| Faction availability | `REQUIRED`, `UNKNOWN` | `REQUIRED`, `PARTIAL` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: the owner's chain includes campaign-group registration, which unregistered lords cannot have; both sides carry per-faction permitted-subtype rows in vanilla (five lords: 3–12 rows; 61 of 63 unique agents) | `MECHANISM CANDIDATE` for the permitted-subtype rows |
| Acquisition structure | no relation established (OPEN); four conditional routes | `AT_LEAST_ONE_OF(player_entry)`, four members over one creation function | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: one creation function behind every entry (owner), one character combines a primary unlock condition, an alternate mission, a dilemma grant and an AI path, with a starting owner that pre-empts them when human ([unlock framework](../donors/legendary-character-unlock-framework.md)); lord: an earlier `EXACTLY_ONE_OF` had no lord evidence and was withdrawn on 2026-10-31; the relation is open, and the lord's creation call differs (row below) | `PATTERN CANDIDATE` — several entries over one guarded creation (hero evidence only) |
| Starting presence | `CONDITIONAL`, `UNKNOWN` | `IN GROUP`, `DONOR_ONLY` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: spawned at a new game for its starting owner (framework); lord: a start-position character resolved a different skill set ([faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) C); a start-position file route meets [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) B on either side | the start-position negative is shared; the routes are not |
| Unlock through a condition and a chain | `CONDITIONAL`, `DONOR_ONLY` | `IN GROUP`, `DONOR_ONLY` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | the chain building blocks are agent-neutral mission and dilemma owners; the delivery differs — unique spawn for 28 framework entries, a general created with a force in one lord handler | `PATTERN CANDIDATE` — staged acquisition (existing candidate 5) |
| Scripted creation | `CONDITIONAL`, `DONOR_ONLY` | `REQUIRED`, `COVERED` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: `cm:spawn_unique_agent`, runtime-verified; lord: `cm:create_force_with_general`, one vanilla handler, static | — |
| Recruitment through the UI | `CONDITIONAL`, `UNKNOWN` | `IN GROUP`, `UNKNOWN` | shared | `UNKNOWN` | lord: subtypes flagged recruitable; hero: one registered agent flagged spawnable from the UI; neither route closed | — |
| Duplicate prevention | a completeness criterion only, no row | `REQUIRED`, `PARTIAL` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: a second spawn of the same unique key fails (owner negative 4), plus the framework's spawned flag; the registry route does not apply to the inspected lords | — |
| Army leadership | `REQUIRED`, `DONOR_ONLY` | not a row | Lord only | `LORD_SPECIFIC` | one framework handler creates a lord with a force | — |
| Movement and army embed | not a row | `REQUIRED`, `COVERED` | Hero only | `HERO_SPECIFIC` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A | — |
| Campaign-map actions | not a row | `REQUIRED`, `COVERED` | Hero only | `HERO_SPECIFIC` | same owner; without the complete hero foundation there are no actions (negative 1) | — |
| Skill-table load closure | inside the skill system | inside the skill system | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md) — boundary "a campaign character"; verified on a hero tree | shared mechanism, one side verified |
| Edits inside a tree | inside the skill system | inside the skill system | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md), [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) — "one character tree"; verified on a hero | shared mechanism, one side verified |
| Node-set foundation | inside the skill system | inside the skill system | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: the node set must carry a complete hero-action foundation (owner); lord: faction-scoped branch substitution on shared lord subtypes, which failed for a start-position lord ([faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md), lord-verified) | — |
| A skill tree built from empty | `UNKNOWN` | `UNKNOWN` | shared | `UNKNOWN` | no owner anywhere | — |
| Campaign appearance | `REQUIRED`, `PARTIAL` | `REQUIRED`, `COVERED` | shared | `UNKNOWN` | hero: the art set is fixed before creation as part of the unique identity; whether that step applies to an unregistered lord is not established | — |
| Card and porthole | `REQUIRED`, `COVERED` | `REQUIRED`, `COVERED` | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [character-card-portrait-by-art-set](../records/character-card-portrait-by-art-set.md) — keyed by art set, boundary "a character"; verified on one hero | shared mechanism, one side verified |
| Name and description text | inside the text row | inside the text row | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) — agent-neutral | shared mechanism |
| Fixing the name to the character | `PARTIAL` — no owner | `COVERED` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | hero: the registry rows carry the name fields; lord: one vanilla handler passes name keys to the creation call | `PATTERN CANDIDATE` — identity fixed at creation, not patched |
| Immortality, wound and recovery | `CONDITIONAL`, `PARTIAL` | `CONDITIONAL`, `PARTIAL` | shared | `UNKNOWN` | [character-immortality…](../records/character-immortality-ui-and-authority-layers.md) — one faction leader on a shared subtype's node set; the hero route's own design is `runtime_pending` (owner C) | — |
| Legendary-specific systems | `CONDITIONAL`, `UNKNOWN` | not a row | Lord only | `LORD_SPECIFIC` | the Lord Blueprint's loyalty and faction-leader concerns | — |
| Traits | `OPTIONAL`, `PARTIAL` | `OPTIONAL`, `PARTIAL` | shared | `SHARED_CONCERN_SHARED_MECHANISM` | technology-trait and count-trait owners are agent-neutral; the native-trait owner covers a start-data character only, on either side | shared mechanism, bounded |
| Items | `OPTIONAL`, `COVERED` | `OPTIONAL`, `PARTIAL` | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [item-skill-display…](../records/item-skill-display-grant-and-tooltip-layers.md) covers both, but its negative 4 makes the agent type a material parameter: a general-only registration greyed an item out for a wizard | shared mechanism, agent type as a parameter |
| Mount | `OPTIONAL`, `COVERED` (with items) | `OPTIONAL`, `PARTIAL` | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) — "a custom character based on a legendary lord"; verified on heroes | shared mechanism, one side verified |
| Army effects | `OPTIONAL`, `PARTIAL` | `OPTIONAL`, `COVERED` | shared | `SHARED_CONCERN_DIFFERENT_MECHANISM` | [agent-skill-to-parent-army…](../records/agent-skill-to-parent-army-ability-or-attribute.md) requires an agent embedded in the army and calls any other scope a material delta; a lord's own scope is such a delta | — |
| Paid-content dependency | `CONDITIONAL`, `PARTIAL` | `CONDITIONAL`, `PARTIAL` | shared | `SHARED_CONCERN_SHARED_MECHANISM` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) — direct grants of characters and units, agent-neutral | shared mechanism |
| AI acquisition and use | `CONDITIONAL`, `UNKNOWN` | `CONDITIONAL`, `DONOR_ONLY` (acquisition only) | shared | `UNKNOWN` | no owner on either side; the hero side has a vanilla AI path, the lord side has none inspected | — |
| Acquisition state across save and load | not a row | `CONDITIONAL`, `DONOR_ONLY` | Hero only | `HERO_SPECIFIC` | the framework saves its spawned flag and eligible factions; no lord evidence | — |
| Withdrawing competing unlock paths | not a row | `CONDITIONAL`, `DONOR_ONLY` | Hero only | `HERO_SPECIFIC` | the framework cancels other players' unlock missions | — |
| Starting rank | not a row | `OPTIONAL`, `DONOR_ONLY` | Hero only | `HERO_SPECIFIC` | the framework raises the spawned hero's rank | — |

## Counts

| Category | Count |
|---|---|
| `SHARED_CONCERN_SHARED_MECHANISM` | 8 |
| `SHARED_CONCERN_DIFFERENT_MECHANISM` | 10 |
| `LORD_SPECIFIC` | 3 |
| `HERO_SPECIFIC` | 5 |
| `UNKNOWN` | 6 |

None of the 8 shared mechanisms is runtime-proven on both sides; most were proven on heroes. Only
two — loc text and the paid-content gate — have no step that depends on the agent type.

## Asymmetries kept on purpose

- **The unique-agent registry** is a `VERIFIED_REFERENCE` for hero identity and a
  `CONTRAST_REFERENCE` for lord identity. A shared "character identity" row would hide that.
- **The unlock framework** is the main vanilla hero example and holds one lord handler. For lords
  it is bounded to that handler.
- **Acquisition relations are not known to match**: the hero's members combine, over one guarded
  creation function; the lord's relation is open, because the exclusivity once declared for it had
  no lord evidence.
- **Army relationship**: a lord leads an army; a hero embeds in one. Effects scoped to an embedded
  agent's parent army do not carry over to a lord.

## Does a shared Lord/Hero composition core hold?

**PARTIALLY.**

- **Candidate shared concerns** — as vocabulary: battle representation, campaign identity, faction
  availability, acquisition, duplicate prevention, the skill system, appearance, card and porthole,
  text, immortality and lifecycle, traits, items, mount, army effects, paid content, AI.
- **Genuinely shared mechanism owners**: loc text precedence; the paid-content gate; skill-table load
  closure, prerequisite links and save-safe skill replacement; the card and porthole by art set; the
  technology and count trait routes; the item owner with agent type as a parameter; the mount owner.
- **Material divergence**: identity and registration, faction-availability data, the creation call,
  the acquisition relation, the node-set foundation, how the name is fixed, army scope, map actions,
  army leadership.
- **Abstraction risks**: one shared identity row would erase the registry asymmetry; one
  acquisition group would force the hero's evidenced relation onto lord routes whose relation is
  open; "shared mechanism" would read as runtime-proven on both sides when it is proven on one.

No shared core, character Blueprint, inheritance or schema fragment is created.

## Candidates recorded, not promoted

- **`PATTERN CANDIDATE` — several entry points over one guarded creation function.** Hero owner plus
  vanilla framework. Variable: which entries, where the guard lives, how eligibility is computed. Not
  generalisable: the lord delivery differs. Overlaps existing candidates 3 and 5 in the
  [findings](../../docs/design-history/BLUEPRINT_PROTOTYPE_FINDINGS.md).
- **`PATTERN CANDIDATE` — identity fixed at creation, not patched.** Hero owner (runtime, negative 2)
  and one vanilla lord handler (static). Variable: where the fixed fields live. Not generalisable:
  the registry route is hero-only.
- **`MECHANISM CANDIDATE` — per-faction permitted-subtype rows on both sides.** Present for the five
  inspected lords and 61 of 63 unique agents on 9.0.4; what they control was not tested.

## Findings that touch other documents

- The hero capability map credited the hero owner with "faction permission", but the owner's chain
  names only the campaign-group registration. Reported, not changed: the map is now a precursor.
- Corrections made to the Unique Lord Blueprint, each an evidence-boundary error this comparison
  exposed: army effects (embedded-agent scope), traits (start-data-only native trait), name fixing
  (hero registry route), the framework citations (one lord handler), and two hero negatives marked
  as observed for a hero.
