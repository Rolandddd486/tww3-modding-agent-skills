# Blueprint: Character Skill Tree (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad skill-tree goal: a new tree, or a changed branch of one.

## Goal

A character's skill tree that the intended characters — and only they — see and spend points in.
Each node sits in its cell, locks and prerequisites behave as designed, every skill actually does what
it says where it applies, and icons and text read correctly. The game still loads, and saves that
learned earlier versions still work.

## Not this Blueprint

- A whole unique character: [Unique Hero](unique-hero.md), [Unique Lord](unique-lord.md) — their skill
  rows route here when the tree is the open part.
- One skill's one effect — "make this skill give the army an ability" — goes straight to its owner
  through the [knowledge index](../INDEX.md).
- The abilities skills enable: [Battle Ability](battle-ability.md).

## Goal variants and dimensions

Kind: **mutually exclusive variants**, plus **independently applicable dimensions** written as
conditions on rows.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| New | a tree for a new or copied subtype | mutually exclusive | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) (a copied tree) |
| Edit | a changed branch of an existing subtype's tree | mutually exclusive | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) |
| Shared subtype, start-position character, released skills, item skills, AI use | conditions on rows | independently applicable | rows below |

**Composition interpretation**: a concrete goal is New or Edit; read that column. The conditions add
up row by row inside it.

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement: New | Requirement: Edit | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|---|
| **The tree** | | | | | | | | |
| Node set bound to the character | the intended characters get this tree | `REQUIRED` | `CONDITIONAL — if the edit uses a cloned set` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) (a copied tree); [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) A (a faction-keyed clone) | [faction-scoped owner](../records/faction-scoped-skill-node-substitution.md) negative 1 | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `PARTIAL` — copied trees and a faction-keyed clone | a tree built from empty |
| Database load closure | the game loads and enters a campaign | `REQUIRED` | `REQUIRED` | [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md) A | [same record](../records/character-skill-table-db-load-closure.md) negatives 1–4 | — | `COVERED` — load only | — |
| Nodes placed in cells | each node shows where it is meant to | `REQUIRED` | `REQUIRED` | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) — cells checked against the live tree | [same record](../records/faction-scoped-skill-node-substitution.md) negative 3 | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `PARTIAL` — the owner's substituted cells | new layouts; the special indents the donor uses |
| Prerequisite links | a node stays locked until its parents are learned | `CONDITIONAL — if nodes are gated` | `CONDITIONAL — same` | [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md) B | [same record](../records/skill-node-prerequisite-links.md) A | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `COVERED` — later-tier rows and any-N parents | other link types or topologies |
| Rank gate | a skill opens at a character rank | `CONDITIONAL — if a skill opens at a rank` | `CONDITIONAL — same` | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) A — the level-details rank is the enforced gate | [same record](../records/lord-mount-on-custom-subtype.md) negative 3 | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `PARTIAL` — rank-gated mount skills learned by a reconcile | ordinary rank-gated skills bought with points |
| **What skills do** | | | | | | | | |
| Effects on the character | the skill changes the character | `REQUIRED` | `REQUIRED` | [character-ability-clone…](../records/character-ability-clone-vortex-and-summon.md) — an enable effect at the character's own scope | — | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `PARTIAL` — enabling an ability | stat and other character effects have no owner |
| Effects on a lord's own army | a lord's skill changes the army he leads | `CONDITIONAL — if a lord's skill affects his army` | `CONDITIONAL — same` | none | — | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | no owner covers a lord's own-army effect |
| Effects on a hero's parent army | a hero's skill changes the army the hero joins | `CONDITIONAL — if a hero's skill affects its army` | `CONDITIONAL — same` | [agent-skill-to-parent-army…](../records/agent-skill-to-parent-army-ability-or-attribute.md) A, B | [same record](../records/agent-skill-to-parent-army-ability-or-attribute.md) negatives 1, 2 | — | `PARTIAL` — one ability branch and one attribute branch | other effects or consumers |
| Faction-level effects | a skill changes a faction value | `CONDITIONAL — if a skill changes faction values` | `CONDITIONAL — same` | [skill-seduction-budget-and-capacity](../records/skill-seduction-budget-and-capacity.md) A | [same record](../records/skill-seduction-budget-and-capacity.md) negative 1 | — | `PARTIAL` — seduction budget and capacity | other faction values |
| Item-granting skills | a skill gives and equips an item | `CONDITIONAL — if a skill gives an item` | `CONDITIONAL — same` | [item-skill-display-grant…](../records/item-skill-display-grant-and-tooltip-layers.md) A, D; [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) A, D | [item owner](../records/item-skill-display-grant-and-tooltip-layers.md) negatives 1–5; [equip owner](../records/skill-to-ancillary-direct-equip.md) negatives 1–4 | — | `PARTIAL` — personal items, with an unisolated equip confound | characters who already own the skill; banners for other agent types |
| Hidden or automatic skills | a skill is granted without the player spending points | `CONDITIONAL — if skills are granted by script or automatically` | `CONDITIONAL — same` | [replacing-a-visible-skills-ability…](../records/replacing-a-visible-skills-ability-save-safely.md) B; [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md); [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) D | [carrier owner](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1; [equip owner](../records/skill-to-ancillary-direct-equip.md) negatives 3, 4 | [azazel-skill-node-set](../donors/azazel-skill-node-set.md) — `VERIFIED_REFERENCE` | `COVERED` — hidden, zero-point nodes in the character's own set | — |
| **Scope and saves** | | | | | | | | |
| One faction only, on a shared subtype | other factions with the subtype keep their tree | — | `CONDITIONAL — if other factions share the subtype` | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) A, B | [same record](../records/faction-scoped-skill-node-substitution.md) negatives 1, 2 | — | `COVERED` — the other factions' trees statically only (component D) | other factions' trees observed in game |
| A start-position character's tree | a character from the start data sees the tree | `CONDITIONAL — if a start-position character must see it` | `CONDITIONAL — same` | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) B | [same record](../records/faction-scoped-skill-node-substitution.md) negative 1 | — | `COVERED` — one character | — |
| Changing a released skill | saves that learned it keep it | — | `CONDITIONAL — if players may already have learned it` | [replacing-a-visible-skills-ability…](../records/replacing-a-visible-skills-ability-save-safely.md) B | [same record](../records/replacing-a-visible-skills-ability-save-safely.md) negative 1 | — | `COVERED` — one skill; its learn-time tooltip still shows the old ability | a matching learn-time tooltip |
| Duplicate inherited nodes | the tree shows each skill once | `CONDITIONAL — if an inherited node duplicates a new one` | `CONDITIONAL — same` | [character-immortality-ui…](../records/character-immortality-ui-and-authority-layers.md); [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) — one mount, one node | [lord-mount owner](../records/lord-mount-on-custom-subtype.md) negative 2 | — | `COVERED` — within the owners' boundaries | — |
| **Presentation** | | | | | | | | |
| Icons and text | each skill shows its icon, name and description | `REQUIRED` | `REQUIRED` | [skill-and-technology-presentation-candidate](../records/skill-and-technology-presentation-candidate.md) (static only); [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | [presentation owner](../records/skill-and-technology-presentation-candidate.md) negative 2 | — | `PARTIAL` — static findings and text resolution | how skill icons and text actually render |
| Immortality shown and enforced | the character is immortal and the panel shows it | `OPTIONAL` | `OPTIONAL` | [character-immortality-ui…](../records/character-immortality-ui-and-authority-layers.md) A | [same record](../records/character-immortality-ui-and-authority-layers.md) negative 1 | — | `COVERED` | — |
| **AI** | | | | | | | | |
| AI skill choices | AI characters spend points in the tree sensibly | `CONDITIONAL — if AI characters use the tree` | `CONDITIONAL — same` | none | — | — | `UNKNOWN` | this condition holds |

**Other payloads.** The rows above are proven for particular abilities, attributes and states. To
give units a different one through the same routes, follow the
[unit payload delivery pattern](../patterns/unit-payload-delivery.md). It says which route is
proven with mod-authored rows at which scope, and which parts are parameters.

**Community guidance, for composition only.** A WH2-era skills guide (G4 in Sources) says the
following:

- a tier must be unique within an indent, or one of the skills does not appear;
- a skill-lock table needs a row in each direction;
- effects need a row per level.

A 2024 comment on G4, and guide G2, say that since update 5.0 skills placed above tier 48 do not
display. The WH2 guides also say a faction leader's node set had to be in the start position; that
was not checked for WH3.

These are guide claims, not mechanism authority.

## Cross-capability dependencies

- Every table change keeps the load closure: one definition per referenced skill, current vanilla
  references, unique memberships, resolvable links
  ([character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md)).
- A scripted or automatic grant needs a real node in the recipient's own active set
  ([skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) D,
  [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md)).
- An effect's delivery has its own consumer chain; the skill junction alone does not deliver it
  ([agent-skill-to-parent-army…](../records/agent-skill-to-parent-army-ability-or-attribute.md)).

## Feature completeness criteria

A tester observes, in the running game:

1. The game loads and enters a campaign.
2. The intended characters — and no others — show the tree, each node in its cell, each skill once.
3. Locks, prerequisites and rank gates behave as designed.
4. Each skill's effect is observed on what it changes, in campaign or battle — not on its tooltip.
5. Saves that learned earlier versions keep their skills; start-position characters in scope see the
   change.
6. Icons, names and descriptions read correctly.

Not completion on its own: a clean static check or readback, a tooltip line, or a visible node.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| Static conversion and readback taken as load evidence | [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md) negative 4 |
| A consumer id the engine does not know | [same record](../records/character-skill-table-db-load-closure.md) negative 1 |
| A first-tier node given a parent stays purchasable | [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md) A |
| A released node pointed at a new skill key: saves lose the investment | [replacing-a-visible-skills-ability…](../records/replacing-a-visible-skills-ability-save-safely.md) negative 1 |
| A shared vanilla set changed to scope a branch to one faction | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) negative 2 |
| A node at an out-of-range indent does not render | [same record](../records/faction-scoped-skill-node-substitution.md) negative 3 |
| A reward skill on a visible zero-cost node is bought again and again | [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) negative 4 |
| An inherited vanilla mount node on a custom subtype is dead | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) negative 1 |
| Tooltip text or data rows taken as delivery | [agent-skill-to-parent-army…](../records/agent-skill-to-parent-army-ability-or-attribute.md) negative 2 |
| Two skills in one indent and tier: one does not appear | guide G4 |

## Important UNKNOWNs

- Coverage `UNKNOWN`: AI skill choices.
- Central `PARTIAL` gaps: a tree built from empty; stat effects on the character; a lord's own-army
  effects (donor-only); rendering of icons and text.
- Requirement unknown: none found.
- Open relations and dimensions: whether a WH3 faction leader's node set must come from the start
  data (a WH2 guide claim; the owners cover a start-position character by same-cell gating only).

## What this Blueprint does not claim

- Not a skill-table recipe, and not the donor tree as a template.
- Not proof that a skill works because its tooltip or row is present.
- Not a current-version guarantee for any owner.

## Sources

Mechanism records linked above; donor entry [azazel-skill-node-set](../donors/azazel-skill-node-set.md),
inspected on game 9.0.4.0 (Steam build 25961564), 2026-10-31.

Community guides, read 2026-10-31 (guide claims, not mechanism authority):

- G2 — Atlas of Bretonnia, *RPFM guide*, bretonia.dev/atelier/en/rpfm/ (WH3, revised for 9.0 and
  9.0.2; partly not observed in game by its authors).
- G4 — Cryswar, *Character Skills* modding guide, Steam guide 1696051257 (WH2-era, updated
  2020-12-17; later comments with WH3 notes).
