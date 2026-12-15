# Blueprint: Technology Tree (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad technology or technology-tree goal.

## Goal

Technologies the intended factions research in the technology panel: they sit on the right tab and
stay visible, are laid out and linked as designed, cost what they should, open in the intended
order, and — when researched — actually deliver what they promise, with icons, names and tooltips
that say so.

## Not this Blueprint

- One payload on one existing technology — "make this technology give a trait" — goes straight to its
  owner through the [knowledge index](../INDEX.md).
- The traits, abilities or skills a technology delivers: their own owners, or
  [Battle Ability](battle-ability.md).

## Goal variants and dimensions

Kind: **independently applicable dimensions**, each written as the condition on the rows it changes.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Own tab | the technologies get a tab of their own rather than joining an existing tree | independently applicable | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) |
| Payload kind | faction effects, a character trait, an army attribute, or a script reaction | independently applicable | payload rows below |
| Gated research | research needs a building, another technology or a script condition | independently applicable | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) |

**Composition interpretation**: each condition is evaluated on its own and the rows it makes
required add up. Every technology in the tree is checked against the payload rows separately.

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| **Tree structure** | | | | | | | |
| Who sees the tree | only the intended factions see and research it | `REQUIRED` | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) — node faction and node set match the player's UI context | — | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` | `PARTIAL` — one faction's panel | a tree shared by several factions, or a culture-wide tree |
| Nodes visible on a tab | the technologies appear and stay | `REQUIRED` | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) A | [same record](../records/technology-node-tab-junction-visibility.md) negative 1 | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` | `COVERED` | — |
| Layout | rows, columns and groups read as designed | `REQUIRED` | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) B | [same record](../records/technology-node-tab-junction-visibility.md) negative 2 | — | `COVERED` — axes and a compact group; the pixel offset is static only | a uniform pixel offset or extra parent links (component C) |
| Own tab | the tree has its own selectable tab | `CONDITIONAL — if the tree gets its own tab` | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) A | — | — | `COVERED` | — |
| Prerequisite links | a technology opens only after earlier ones | `CONDITIONAL — if a technology needs earlier ones` | none | — | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | no owner covers technology prerequisites |
| Research cost and time | research takes the intended effort | `REQUIRED` | none | — | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | no owner covers research cost |
| Research gated by a building, a technology or script | research opens only when a condition holds | `CONDITIONAL — if research is gated` | none | — | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` (building gate), `CANDIDATE_REFERENCE` (script lock) | `DONOR_ONLY` — the building gate | a script or technology gate |
| **What research delivers** | | | | | | | |
| Faction-wide effects | the technology's bonuses apply | `CONDITIONAL — if the technology gives faction effects` | none | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) negative 3 | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | no owner verifies that a mod technology's effects apply |
| A trait for a named character | research gives one character a visible trait | `CONDITIONAL — if the technology gives a character a trait` | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md) A | [same record](../records/technology-research-to-visible-character-trait.md) negative 1 | — | `COVERED` — the trait's own-character effects; its army-scoped branch is static only | army-scoped trait effects (component B) |
| An attribute or ability for an army | research gives one character's army a battle payload | `CONDITIONAL — if the technology gives an army a battle payload` | [technology-carrier-skill-conditional-army-attribute](../records/technology-carrier-skill-conditional-army-attribute.md) A; [army-characters-contact-phase…](../records/army-characters-contact-phase-via-unit-set-wrapper.md) A | [carrier owner](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1 | — | `PARTIAL` — one army, one attribute behind one health condition; one contact phase | other payloads; the character leaving, changing hands or being wounded |
| Research as a script trigger | research starts something in script | `CONDITIONAL — if research must start something else` | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md) — reconcile on completion and on load; [carrier owner](../records/technology-carrier-skill-conditional-army-attribute.md) — research check | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) negative 3 | — | `PARTIAL` — the two owners' reconcile shapes | any other consumer |
| An item on research | research grants an ancillary | `CONDITIONAL — if the technology grants an item` | none | — | — | `UNKNOWN` | this condition holds |
| **Presentation** | | | | | | | |
| Icons and text | each technology shows its icon, name and description | `REQUIRED` | [skill-and-technology-presentation-candidate](../records/skill-and-technology-presentation-candidate.md) (static only); [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | [presentation owner](../records/skill-and-technology-presentation-candidate.md) negative 1 | [slaanesh-technology-tree](../donors/slaanesh-technology-tree.md) — `VERIFIED_REFERENCE` | `PARTIAL` — static findings and text resolution | how a technology's icon and text actually render |
| The payload shown in the tooltip | the tooltip says what research gives | `CONDITIONAL — if the payload must show in the tooltip` | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md) A — a display-only effect line | — | — | `PARTIAL` — for a trait payload | any other payload |
| **Campaign context** | | | | | | | |
| AI research | AI factions research it | `CONDITIONAL — if AI factions research it` | none | — | — | `UNKNOWN` | this condition holds |
| Changing a released technology | existing saves keep working | `CONDITIONAL — if players may already have researched it` | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md) — its migration rule | [same record](../records/technology-research-to-visible-character-trait.md) negative 2 | — | `PARTIAL` — moving a payload from carrier skills to a trait | other changes to a released technology |

**Other payloads.** The rows above are proven for particular abilities, attributes and states. To
give units a different one through the same routes, follow the
[unit payload delivery pattern](../patterns/unit-payload-delivery.md). It says which route is
proven with mod-authored rows at which scope, and which parts are parameters.

**Community guidance, for composition only.** CA's WH3 campaign script documentation (C3 in
Sources) describes script calls that lock a technology and its children, persisting in the save, and
that unlock it again. It also describes a call that updates the progress text of a script lock
reason, and says that call does **not** unlock the technology. A WH3 tech-tree mod (M1) reports
adding its technologies on a new tab, because they did not fit the revised vanilla tree. These are
source claims, not mechanism authority.

## Cross-capability dependencies

- Visibility needs the node set and faction to match the player's UI context before a tab junction
  can keep the node
  ([technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md)).
- A trait or army payload needs its own data closure first, and a reconcile that runs on load as well
  as on research
  ([technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md)).
- An army payload through a carrier skill needs the carrier's node row and node-set membership
  ([technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md)).

## Feature completeness criteria

A tester observes, in the running game:

1. The tab (if any) appears; every technology stays visible after switching tabs and reopening; the
   layout reads as designed.
2. Prerequisites and gates open technologies in the intended order; costs are as designed.
3. Researching each technology delivers its payload, observed on what the payload changes.
4. Only the intended factions see and research the tree.
5. Icons, names and tooltips are right in every language configuration the mod supports.
6. A save in which a technology is already researched gets its payload too, where that matters.

Not completion on its own: a visible, researchable technology; a tooltip line; rows that load.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| Nodes added without a tab junction flash once and vanish | [technology-node-tab-junction-visibility](../records/technology-node-tab-junction-visibility.md) negative 1 |
| Indent treated as the horizontal axis | [same record](../records/technology-node-tab-junction-visibility.md) negative 2 |
| A visible, researchable technology taken to deliver its route | [same record](../records/technology-node-tab-junction-visibility.md) negative 3 |
| The technology-to-trait junction pointed at the trait key | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md) negative 1 |
| A carrier skill granted with no node row | [technology-carrier-skill…](../records/technology-carrier-skill-conditional-army-attribute.md) negative 1 |
| Updating a script lock reason's text taken to unlock the technology | CA documentation C3 |
| Technology text audited in one language provider only | [skill-and-technology-presentation-candidate](../records/skill-and-technology-presentation-candidate.md) negative 1 |

## Important UNKNOWNs

- Coverage `UNKNOWN`: an item granted on research; AI research.
- Central `PARTIAL` gaps: faction-wide effects, prerequisites and research cost have no owner
  (donor-only); presentation is static only.
- Requirement unknown: none found.
- Open relations and dimensions: whether adding nodes to a shared culture tree reaches every faction
  of that culture — the donor tree is culture-keyed, and the owner covers one faction's panel only.

## What this Blueprint does not claim

- Not a list of technology tables to fill: the donor's layers are not a recipe.
- Not proof that a payload works because its node is visible.
- Not a current-version guarantee for any owner.

## Sources

Mechanism records linked above; donor entry
[slaanesh-technology-tree](../donors/slaanesh-technology-tree.md), inspected on game 9.0.4.0 (Steam
build 25961564), 2026-10-31.

External sources, read 2026-10-31 (source claims, not mechanism authority):

- C3 — CA, *Episodic scripting* (WH3 campaign script documentation), hosted at
  chadvandy.github.io/tw_modding_resources/WH3/campaign/episodic_scripting.html (page last updated
  2026-09-11).
- M1 — *Norscan Tech-Tree*, Steam Workshop item 2961310129 (WH3, 2023-04-12), its description only.
