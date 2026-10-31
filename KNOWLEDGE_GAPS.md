# Knowledge Gaps (prototype)

> The gameplay and modding knowledge gaps that most limit what an agent can finish, drawn from the
> `UNKNOWN`, `DONOR_ONLY` and central `PARTIAL` rows of the twelve
> [Blueprints](knowledge/blueprints/README.md) on 2026-10-31. Ranked by feature impact. Version
> baselines, publication and schema questions are deliberately not listed here.
>
> Each gap names the Blueprint rows it blocks. "Donor-only" means vanilla shows a structure but no
> mechanism record covers it; Discovery starts there, at the donor named.

## HIGH — a common feature cannot be completed without it

### H1. A mod unit recruited from a building

- **Blocks**: [Custom Unit](knowledge/blueprints/custom-unit.md) — *Recruitment from a building*
  (`DONOR_ONLY`); [Building Chain](knowledge/blueprints/building-chain.md) — *Unit recruitment*
  (`DONOR_ONLY`).
- **What exists**: the garrison route and the military-group permission, proven for garrison delivery
  only ([custom-unit-to-settlement-garrison-delivery](knowledge/records/custom-unit-to-settlement-garrison-delivery.md)).
  Donors: [daemonettes-unit-footprint](knowledge/donors/daemonettes-unit-footprint.md) and
  [slaanesh-barracks-chain](knowledge/donors/slaanesh-barracks-chain.md).
- **Open**: whether building recruitment also needs the military-group permission. Vanilla has both
  for 803 of 804 units, but that co-occurrence was never tested.
- **Why HIGH**: this is the most ordinary way a player gets a unit, and both the "custom unit" and the
  "recruitment building" goals end here.

### H2. What researching a technology does, and when it can be researched

- **Blocks**: [Technology Tree](knowledge/blueprints/technology-tree.md) — *Faction-wide effects*,
  *Prerequisite links*, *Research cost and time*, *Research gated…* (all `DONOR_ONLY`).
- **What exists**: visibility and layout, plus two character-targeted payloads delivered by script.
  Donor: [slaanesh-technology-tree](knowledge/donors/slaanesh-technology-tree.md).
- **Open**: no owner shows that a mod technology's own effects apply. The visibility owner records a
  visible, researchable technology that did not trigger its route.
- **Why HIGH**: a tree whose technologies are visible but do nothing, or open in no order, is the
  partial result an agent would otherwise ship.

### H3. Building effects at the scopes buildings normally use

- **Blocks**: [Building Chain](knowledge/blueprints/building-chain.md) — *Effects* (`PARTIAL`).
- **What exists**: one generic stat at the faction-wide building scope, and one scripted bundle
  derived from a count. A direct building route for an upkeep effect did not deliver in one project
  context, and the cause was not isolated
  ([scripted-factionwide-effect-bundle-reconcile](knowledge/records/scripted-factionwide-effect-bundle-reconcile.md)
  negative 1).
- **Open**: province, region and local effects; income, growth and other common effect kinds.
- **Why HIGH**: most buildings exist for their effects.

### H4. Stat effects from character skills, and a lord's effects on his own army

- **Blocks**: [Character Skill Tree](knowledge/blueprints/character-skill-tree.md) — *Effects on the
  character* (`PARTIAL`, ability enabling only), *Effects on a lord's own army* (`DONOR_ONLY`);
  [Unique Lord](knowledge/blueprints/unique-lord.md) army effects (`PARTIAL`).
- **What exists**: ability enabling at the character's own scope; a hero's skill reaching its parent
  army; faction-scope seduction values. Donor: [azazel-skill-node-set](knowledge/donors/azazel-skill-node-set.md)
  (196 own-character and 66 own-army effect rows).
- **Why HIGH**: most skills in a tree are stat effects.

### H5. Making a faction selectable, and its start position

- **Blocks**: [Playable Faction Start](knowledge/blueprints/playable-faction-start.md) — *Selectable on
  campaign select* (`UNKNOWN`) and *Start-position content* (`PARTIAL`: an unchanged third-party file
  only); [Custom Unit](knowledge/blueprints/custom-unit.md) — *Starting army* (`UNKNOWN`);
  [Unique Lord](knowledge/blueprints/unique-lord.md) — starting acquisition (`UNKNOWN`).
- **What exists**: a byte-identical copy of another provider's start position wins its path; a
  re-encoded copy crashed ([raw-startpos-byte-override](knowledge/records/raw-startpos-byte-override.md)).
  Every campaign-select and intro owner was observed only with third-party front-end and unlocker mods
  installed. Donor: [playable-faction-footprint](knowledge/donors/playable-faction-footprint.md).
- **Why HIGH**: every "make this faction playable" goal and every "starts with…" design depends on
  it.

## MEDIUM — only some variants are affected

| Gap | Blocks | Current state |
|---|---|---|
| M1. AI use of mod content | AI rows of Unit, Building, Technology, Skill Tree, Ability, Recruitment Pool, Lord, Pooled Resource | `UNKNOWN` everywhere except AI construction (`DONOR_ONLY`) |
| M2. Ability kinds beyond a cloned explosion and summon | [Battle Ability](knowledge/blueprints/battle-ability.md) — *Ability definition*, *Payload* | `PARTIAL`; projectiles, bombardments and lore spells have no owner |
| M3. Other mission objective types, native payloads, failure and expiry | [Mission](knowledge/blueprints/mission.md) — objective, reward, failure rows | two objective types and a scripted reward covered; the rest `DONOR_ONLY` |
| M4. A unit's battle entity, stats, new art and card | [Custom Unit](knowledge/blueprints/custom-unit.md) — entity, appearance, card rows | `DONOR_ONLY` / `PARTIAL` (vanilla visuals reused only) |
| M5. Item equipability and items obtained outside skills | item rows of the skill, hero and lord Blueprints; *An item on research* | equip outcome verified, cause unknown; mission, drop and technology routes `UNKNOWN` |
| M6. Removing a pool entry; a pool before its first entry | [Special Recruitment Pool](knowledge/blueprints/special-recruitment-pool.md) | removal `UNKNOWN`; first-award path pending |
| M7. Battle representation of a unique character | [Unique Lord](knowledge/blueprints/unique-lord.md), [Unique Hero](knowledge/blueprints/unique-hero.md) | `UNKNOWN` |
| M8. A unique hero's wound and recovery | [Unique Hero](knowledge/blueprints/unique-hero.md) | `PARTIAL` (pending) |
| M9. Availability beyond the one verified faction or culture | Building availability, Technology *Who sees the tree*, Hero and Lord availability | `PARTIAL` / `UNKNOWN` |
| M10. A pooled resource as a cost | [Pooled Resource](knowledge/blueprints/pooled-resource.md) recruitment and other costs; Building *Pooled-resource cost* | `UNKNOWN` (upkeep cost `DONOR_ONLY`) |
| M11. A campaign panel's own state and save/load | [Campaign UI Panel](knowledge/blueprints/campaign-ui-panel.md) | `UNKNOWN` |

## LOW — enhancements and rarer paths

- Rendering of skill, technology and ability icons and text: static findings only
  ([skill-and-technology-presentation-candidate](knowledge/records/skill-and-technology-presentation-candidate.md)).
- Campaign-map appearance of buildings; the visual scale of an ability's effect.
- Multiplayer, for every Blueprint that lists it.
- Script-locked technologies (a `CANDIDATE_REFERENCE`), and items granted by technologies.
- Port, resource and landmark building slots beyond one landmark sentinel.
- Setting starting diplomatic relations.

## Reading the list

- Gaps H1–H4 sit inside features where the library is otherwise strong; one owner each would turn a
  donor-only row into a covered one for several Blueprints at once. H1 alone unblocks two.
- H5 is different: the faction-start feature is mostly unknown below its presentation, so it needs
  Discovery rather than one missing owner.
