# Blueprint: Unique Hero (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md). Architecture: [`ARCHITECTURE_DIRECTION.md`](../../docs/design-history/ARCHITECTURE_DIRECTION.md) §8.
>
> Composition authority for a broad unique-hero goal. The
> [hero capability map](../../capability-maps/hero.md) was an input and is now its precursor.

## Goal

A named hero the player actually uses: it exists at most once, reaches the player through the
intended routes, moves on the campaign map, embeds in armies, performs campaign-map hero actions,
fights as its own unit in battle, and shows its own identity, appearance and skills.

## Not this Blueprint

A generic, recruitable hero type; a legendary **lord**, which leads armies
rather than embedding in them (see [Unique Lord](unique-lord.md)); a battle unit with no campaign
agent; editing one capability of an existing hero — a narrow goal goes straight to its owner in the
[knowledge index](../INDEX.md).

## Goal variants and dimensions

Kind: **independently applicable dimensions**. A real unique-hero goal combines several of these at
once. In the vanilla unlock framework, one character definition can carry a starting owner, one
primary unlock condition with an alternate mission and a dilemma grant, an AI path and a
content-ownership filter. The unlock paths are set up only when a human starting owner has not
already received the hero. None of them is a variant column: each changes only a few rows.

| Dimension | Expressed as | Rows it changes |
|---|---|---|
| How the player obtains the hero | the `player_entry` group | the four entry members |
| AI factions can obtain the hero | `CONDITIONAL` | AI acquisition |
| Several players can unlock it | `CONDITIONAL` | withdrawing competing unlock paths |
| An entry point keeps state across turns | `CONDITIONAL` | acquisition state across save and load |
| The hero must survive defeat | `CONDITIONAL` | immortality, wound and recovery |
| The hero builds on paid content | `CONDITIONAL` | paid-content dependency |
| Mount, items, traits, army effects | `OPTIONAL` | their own rows |

**Not dimensions.** Campaign-map actions are always required: the owner's acceptance test needs an
action to execute, and a hero without them is the owner's first failure. Uniqueness is the premise of
this Blueprint. Embedding and independent movement are both part of one owned capability.

**Composition interpretation**: each dimension is the written condition on the rows it changes, and
every condition is evaluated on its own, so requirements add up row by row. How the entry members
combine is stated by the `player_entry` relation below.

## Composition relations

| Group | Relation | Members | When it applies | Basis | Completion meaning |
|---|---|---|---|---|---|
| `player_entry` | `AT_LEAST_ONE_OF` | present from the campaign start · unlocked through a condition and a chain · direct scripted grant · recruitable from the recruitment UI | always | the goal's own definition (the player obtains the hero), and evidence that entries combine: the owner's one creation function behind every entry point, and the vanilla framework's combined unlock paths | each chosen member delivers the hero, once |

Members combine: the owner routes every entry point through one creation function, and the vanilla
framework gives one character a primary unlock condition plus an alternate mission and a dilemma
grant. Not every combination is live at once: the framework skips the unlock paths when a human
starting owner already received the hero. Unique creation and duplicate prevention are separate
rows, required whichever members are chosen.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| Campaign identity | a hero subtype registered as a unique agent, with its fixed name, created rather than patched | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A | [same record](../records/unique-hero-foundation-and-map-actions.md) negative 2 | [unique-agents-registry](../donors/unique-agents-registry.md) — `VERIFIED_REFERENCE`; [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) — `CONTRAST_REFERENCE` | `COVERED` | an identity fixed by any route other than unique registration |
| Unique creation | one creation function that every entry point calls | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A — a mandatory companion | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `COVERED` | a creation route other than the unique spawn, or one creation function shared by several heroes ([unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) B, static only) |
| Faction availability | which factions may obtain the hero | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) — its chain includes the campaign-group registration, for the verified faction | — | [unique-agents-registry](../donors/unique-agents-registry.md) — `VERIFIED_REFERENCE`; [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `PARTIAL` — the verified faction only; the owner does not state the role of per-faction permission rows | any faction beyond the verified one |
| Duplicate prevention | a second acquisition does not create a second copy | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) — its acceptance test requires it | [same record](../records/unique-hero-foundation-and-map-actions.md) negative 4 | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `PARTIAL` — a second spawn of the same key failed (negative 4); prevention for the right reason is not recorded as observed | the design adds its own guard, or several entry points can fire |
| Present from the campaign start | the hero is there on turn one | `IN GROUP player_entry` | none for the start trigger | [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) B — for a start-position file route | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (spawned at a new game for its starting owner) | `DONOR_ONLY` | this member is chosen |
| Unlocked through a condition and a chain | a rank, quest, ritual, building or dilemma path ends in the hero | `IN GROUP player_entry` | none for the chain; building blocks: [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md), [post-battle-target-identity…](../records/post-battle-target-identity-from-pending-battle-cache.md) | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this member is chosen |
| Direct scripted grant | a reward, debug command or panel calls the creation function | `IN GROUP player_entry` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A | — | — | `COVERED` | — |
| Recruitable from the recruitment UI | the player recruits the hero like other agents | `IN GROUP player_entry` | none | — | [unique-agents-registry](../donors/unique-agents-registry.md) — `CANDIDATE_REFERENCE` (one unique agent is flagged as spawnable from the UI; how it reaches the player was not examined) | `UNKNOWN` | this member is chosen |
| AI acquisition | AI factions can obtain the hero | `CONDITIONAL — if AI factions can obtain the hero` | none | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (a separate AI unlock path) | `DONOR_ONLY` | this condition holds; how the AI then uses the hero is not covered anywhere |
| Withdrawing competing unlock paths | once the hero exists, other players' unlock paths close | `CONDITIONAL — if more than one player can unlock the hero` | none | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this condition holds |
| Acquisition state across save and load | a spawned flag, open chains and eligible factions survive reloading | `CONDITIONAL — if an entry point keeps state across turns` | none | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this condition holds |
| Movement and army embed | moves as an agent; joins and leaves armies | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A | — | — | `COVERED` | — |
| Campaign-map actions | hero actions appear and execute | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A — the complete foundation of a close vanilla hero archetype | [same record](../records/unique-hero-foundation-and-map-actions.md) negatives 1, 3 | — (the owner treats the archetype as a per-target parameter) | `COVERED` | custom actions, or no close vanilla hero archetype |
| Starting rank | the hero arrives at a designed rank | `OPTIONAL` | none | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this capability is chosen |
| Skill system | a node set carrying the hero foundation, a usable tree, skill acquisition | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) (node set), [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md), [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md), [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) | [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md) A; [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) A; [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md) negatives | — | `PARTIAL` — a copied tree grafted with a hero foundation, and edits inside it; not a tree built from empty | building a tree from empty |
| Campaign appearance | map model and art set, fixed before creation | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) A | [same record](../records/unique-hero-foundation-and-map-actions.md) negative 2 | — | `COVERED` | — |
| Card and porthole | the hero's own army-bar card and portrait | `REQUIRED` | [character-card-portrait-by-art-set](../records/character-card-portrait-by-art-set.md) | [same record](../records/character-card-portrait-by-art-set.md), negatives 1–5 | — | `COVERED` | a game update that changes the portrait format |
| Name, title and description | the hero's text | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md); fixed identity in [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) | — | [unique-agents-registry](../donors/unique-agents-registry.md) — `VERIFIED_REFERENCE` (the registry carries the name fields) | `COVERED` | — |
| Battle-side representation | the hero's own unit, model, variants, animation and voice | `REQUIRED` | none | — | — | `UNKNOWN` | always, for a new character body |
| Immortality, wound and recovery | defeat wounds rather than kills, and the same hero returns | `CONDITIONAL — if the hero must survive defeat` | [character-immortality-ui-and-authority-layers](../records/character-immortality-ui-and-authority-layers.md) — verified on one persistent faction leader, on a shared subtype's node set; [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) C — `runtime_pending` | — | — | `PARTIAL` — wound and recovery of the same hero are unobserved for every target; confederation and replacement uncovered | always, when this condition holds |
| Items and equipment | items learned through skills or given at spawn | `OPTIONAL` | [item-skill-display-grant-and-tooltip-layers](../records/item-skill-display-grant-and-tooltip-layers.md), [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) | [item-skill-display…](../records/item-skill-display-grant-and-tooltip-layers.md) negatives, including 4 (registration must match the agent type); [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) negatives | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (items given after the spawn) | `PARTIAL` — skill-delivered items; items given at spawn are donor only | an item class none of them covers |
| Mount | a mount the hero can learn and equip | `OPTIONAL` | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) | [same record](../records/lord-mount-on-custom-subtype.md) negative 1 | — | `PARTIAL` — a vanilla legendary lord's mount on a character based on that lord | any other mount source |
| Traits | the hero's own traits | `OPTIONAL` | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md), [count-driven-visible-trait-level](../records/count-driven-visible-trait-level.md); [character-native-trait-grant](../records/character-native-trait-grant.md) for a character in the campaign start data only | [count-driven-visible-trait-level](../records/count-driven-visible-trait-level.md) negatives | — | `PARTIAL` — traits through a technology or a count; a native trait only on a start-data character | a native trait on a hero created later, or a trait behaviour none of them covers |
| Abilities and army effects | what the hero gives its army or faction, or does in battle | `OPTIONAL` | [agent-skill-to-parent-army-ability-or-attribute](../records/agent-skill-to-parent-army-ability-or-attribute.md), [technology-carrier-skill-conditional-army-attribute](../records/technology-carrier-skill-conditional-army-attribute.md), [army-characters-contact-phase-via-unit-set-wrapper](../records/army-characters-contact-phase-via-unit-set-wrapper.md), [character-ability-clone-vortex-and-summon](../records/character-ability-clone-vortex-and-summon.md), [skill-seduction-budget-and-capacity](../records/skill-seduction-budget-and-capacity.md) (factions with the seduction mechanic) | — | — | `COVERED` | a consumer none of them covers — numerical stats, auras and army abilities among them |
| Paid-content dependency | the hero builds on paid content | `CONDITIONAL — if the hero builds on paid content` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) | [same record](../records/paid-content-entitlement-gate.md) negatives | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (eligible factions filtered by ownership) | `PARTIAL` — the refusal path is static only | a non-owning player must be handled |

## Cross-capability dependencies

- Identity, appearance and name are fixed **before** creation; nothing is patched on afterwards.
- Every entry member calls the one creation function. Duplicate prevention does not depend on which
  members were chosen.
- Map actions depend on the skill system: the node set must carry the complete hero foundation.
- Faction availability comes before every entry member: the vanilla framework computes a character's
  eligible factions before it registers any unlock path.
- Items given at spawn depend on the spawn event; the vanilla framework handles the human and AI
  cases differently.
- An ownership check comes before any grant built on paid content.

## Feature completeness criteria

A tester observes, starting from a save made before the first spawn:

1. the hero arrives through each chosen entry member, once;
2. a second attempt — the same member again, another member, or another eligible faction — does not
   create a second copy;
3. it moves, embeds in an army, and at least one campaign-map action executes;
4. its name, title, appearance, card and portrait are its own;
5. its skill tree opens, and skills can be learned as designed;
6. it fights as its own unit in battle;
7. each conditional capability the design selected behaves as designed — for example, defeat wounds
   it and the same hero returns.

None of these is completion on its own: a battle unit; a subtype or unique-agent row; a successful
spawn; a portrait; skill tables that load; a unique registration.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| A battle unit exists, so the hero is "done" | the wiki character guide treats the campaign layer as separate work on top of the unit |
| The hero spawns and embeds, but has no map actions | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 1 |
| Accepting on model, name or spawn success | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 3 |
| Patching identity onto a generic agent after creation | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 2 |
| Skill tables load, so the skill system works | [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md) — load only, never downstream behaviour |
| A unique registration, so acquisition and lifecycle are done | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) C is pending; the vanilla framework keeps its own spawned flag, eligible factions and unlock listeners beyond the registry |
| Retesting in a save that already holds a broken instance | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 4 |
| An item registered for the wrong agent type | [item-skill-display…](../records/item-skill-display-grant-and-tooltip-layers.md) negative 4 |
| Building the hero on the legendary-lord identity profile | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) — contrast reference |
| Taking an outdated Warhammer II table list as the current recipe | the wiki character guide is tagged outdated |

## Important UNKNOWNs

- Coverage `UNKNOWN`: battle representation; recruitment from the UI.
- Central `PARTIAL` gaps: wound and recovery of the same hero; a skill tree from empty;
  availability beyond the verified faction, including what per-faction permission rows do.
- Requirement unknown: none found.
- Open relations and dimensions: none.

## What this Blueprint does not claim

- That a mod can add entries to the vanilla unlock framework safely: such entries depend on vanilla
  script internals.
- That unique registration alone controls which factions can obtain the hero.
- Any table chain as the universal hero recipe.

## Sources

Mechanism records and donor entries linked above; the [hero capability map](../../capability-maps/hero.md)
(input, not authority). Vanilla data and script were read on **9.0.4.0** (Steam build 25961564),
2026-10-31. Total War Modding wiki *Tutorial:Custom Lords & Heroes* (tagged Unfinished, Outdated,
Warhammer 2 — composition concerns only; unreachable on 2026-10-31, so the earlier reading was used).
