# Blueprint: Unique Lord (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md). Architecture: [`ARCHITECTURE_DIRECTION.md`](../../docs/design-history/ARCHITECTURE_DIRECTION.md) §8.
> Composition authority for a broad unique-lord goal.

## Goal

A named, unique legendary lord that the player actually commands: it exists once, arrives through
the intended route, leads an army on the campaign map, fights as its own unit in battle, and shows
its own identity, appearance and skills.

## Not this Blueprint

A generic, generated lord type; a unique **hero** — heroes add campaign-map
actions, and the library's verified unique-character route is a hero route (see the
[Unique Hero Blueprint](unique-hero.md), used here for comparison only); a battle unit with no
campaign presence.

## Goal variants and dimensions

One goal; no variants or dimensions. How the lord is acquired is a choice among the four
acquisition rows of the matrix, not a variant.

**Composition interpretation**: not needed: one goal.

## Composition relations

None established. The four acquisition rows — starting lord, recruitable legendary lord, unlocked
or rewarded, scripted spawn — are alternatives the design chooses among. Whether a lord must arrive
by exactly one of them, or may arrive by several, is **OPEN**: an earlier version declared
`EXACTLY_ONE_OF(acquisition)` without any lord evidence for exclusivity, and that relation was
withdrawn on 2026-10-31. Each route carries its own written condition instead, and the open relation
is listed under Important UNKNOWNs. A hero-to-lord promotion route has no source support here and is
not listed.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| Battle-side representation | the lord's own unit, model, variants, animation and voice in battle | `REQUIRED` | none | — | — | `UNKNOWN` | always, for a new character body |
| Campaign identity | a unique, non-generated subtype | `REQUIRED` | none for lords — [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) is a hero route | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 2 (observed for a hero) | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) — `VERIFIED_REFERENCE`; [unique-agents-registry](../donors/unique-agents-registry.md) — `CONTRAST_REFERENCE` | `DONOR_ONLY` | always, until a lord identity owner exists |
| Recruitment category | how the lord is sorted among recruitable lords | `REQUIREMENT_UNKNOWN` | none | — | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | the design depends on how the lord is sorted |
| Faction availability | which factions may have this lord | `REQUIRED` | none | — | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) — `CANDIDATE_REFERENCE` (its per-faction rows were not inspected) | `UNKNOWN` | always, until an owner exists |
| Starting lord | leads a faction from turn one | `CONDITIONAL — if the design acquires the lord this way` | none | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) C; [raw-startpos-byte-override](../records/raw-startpos-byte-override.md) B | — (vanilla start positions were not inspected) | `UNKNOWN` | this route is chosen |
| Recruitable legendary lord | appears among the faction's recruitable lords | `CONDITIONAL — if the design acquires the lord this way` | none | — | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) — `CANDIDATE_REFERENCE` (subtypes are recruitable; how one enters the pool was not closed) | `UNKNOWN` | this route is chosen |
| Unlocked or rewarded | becomes available after a condition and a mission or dilemma chain | `CONDITIONAL — if the design acquires the lord this way` | none for lords; building blocks: [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md) | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (one dilemma handler; the framework's entries are heroes) | `DONOR_ONLY` | this route is chosen |
| Scripted spawn | appears through a direct script call | `CONDITIONAL — if the design acquires the lord this way` | none for lords — the verified spawn is a hero's | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 4 (observed for a hero) | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (one dilemma handler) | `DONOR_ONLY` | this route is chosen |
| Army leadership | the lord arrives with, or can raise and command, an army | `REQUIRED` | none | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (one handler: a general created with a force) | `DONOR_ONLY` | always, until an owner exists |
| Campaign appearance | map model and art sets, fixed before the lord is created | `REQUIRED` | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) — identity fixed before creation, for heroes | — | — | `PARTIAL` | an appearance route the hero owner does not cover |
| Card and porthole | the lord's own army-bar card and portrait | `REQUIRED` | [character-card-portrait-by-art-set](../records/character-card-portrait-by-art-set.md) | [same record](../records/character-card-portrait-by-art-set.md), negatives 1–5 | — | `COVERED` | a game update that changes the portrait format |
| Skill system | node set bound to the subtype, a usable tree, acquisition | `REQUIRED` | [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md), [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md), [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md), [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) | [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md) A; [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) A; [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md) negatives | — | `PARTIAL` — edits inside a tree; not a tree built from empty | building a tree from empty |
| Name, title and description | the lord's text, and its name fixed to the lord | `REQUIRED` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) — the text; none for fixing the name — the hero record fixes it through unique registration, which the inspected lords do not use | — | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) — `VERIFIED_REFERENCE` (one handler passes the name keys at creation) | `PARTIAL` — the text only | fixing the name to the lord |
| Immortality and lifecycle | wounds rather than death, recovery, replacement, confederation | `CONDITIONAL — if the lord must survive defeat` | [character-immortality-ui-and-authority-layers](../records/character-immortality-ui-and-authority-layers.md) — one character | — | — | `PARTIAL` — wound, recovery and confederation uncovered | the design needs a lifecycle beyond the verified immortality layers |
| Legendary-specific systems | loyalty, a faction-leader role, the lord's own mechanics | `CONDITIONAL — if the design includes any of them` | none | — | — | `UNKNOWN` | the design includes any of them |
| Traits | the lord's own traits | `OPTIONAL` | [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md), [count-driven-visible-trait-level](../records/count-driven-visible-trait-level.md); [character-native-trait-grant](../records/character-native-trait-grant.md) for a character in the campaign start data only | [count-driven-visible-trait-level](../records/count-driven-visible-trait-level.md) negatives | — | `PARTIAL` — traits through a technology or a count; a native trait only on a start-data character | a native trait on a lord created later, or a trait behaviour none of them covers |
| Items and mounts | the lord's items and mount | `OPTIONAL` | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md), [item-skill-display-grant-and-tooltip-layers](../records/item-skill-display-grant-and-tooltip-layers.md), [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) negative 1; [item-skill-display…](../records/item-skill-display-grant-and-tooltip-layers.md) negatives | — | `COVERED` | an item class none of them covers |
| Abilities and army effects | abilities and effects the lord brings to battle | `OPTIONAL` | [character-ability-clone-vortex-and-summon](../records/character-ability-clone-vortex-and-summon.md), [technology-carrier-skill-conditional-army-attribute](../records/technology-carrier-skill-conditional-army-attribute.md); [agent-skill-to-parent-army-ability-or-attribute](../records/agent-skill-to-parent-army-ability-or-attribute.md) covers an agent embedded in the army, not the army's own lord | — | — | `PARTIAL` — an army effect from the lord's own scope is not covered | an army effect from the lord's own scope, or a consumer none of them covers |
| Paid-content dependency | the lord builds on paid content | `CONDITIONAL — if the lord builds on paid content` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) | [same record](../records/paid-content-entitlement-gate.md) negatives | — | `PARTIAL` — the refusal path is static only | a non-owning player must be handled |
| AI use of the lord | AI factions acquiring and using it sensibly | `CONDITIONAL — if AI factions can acquire the lord` | none | — | — | `UNKNOWN` | this condition holds |

Campaign-map actions are a hero concern
([unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md)) and are not part of
this Blueprint.

## Cross-capability dependencies

- Identity, appearance and text must exist **before** the lord is created; they are not patched on
  afterwards (verified for heroes).
- The skill system depends on identity (a node set is bound to a subtype) and on the acquisition
  route chosen: a start-position lord resolved a different skill set from recruited ones.
- Army leadership depends on the acquisition route chosen.
- Battle representation is independent work that the campaign layers assume exists.

## Feature completeness criteria

A tester observes, in the running game:

1. the lord arrives through each acquisition route the design chose, once;
2. it leads an army on the campaign map and in battle, as its own unit;
3. its name, title, appearance, card and portrait are its own;
4. its skill tree opens, and skills can be learned as designed;
5. the conditional capabilities the design selected behave as designed;
6. a second acquisition attempt does not create a second copy.

A battle unit, a subtype record, or a successful spawn call on its own is not completion.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| A battle unit exists, so the lord is "done" | the wiki character guide treats the campaign layer as separate work on top of the unit |
| A spawned character without a functional campaign foundation | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative knowledge |
| Treating the unique-hero route as the legendary-lord route | [unique-agents-registry](../donors/unique-agents-registry.md) — contrast reference |
| Patching identity onto a generic character after creation | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative knowledge |
| Assuming a faction-scoped skill set reaches a start-position lord | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) C |
| Inheriting a vanilla lord's mount node without its restriction | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) negative knowledge |
| Taking an outdated Warhammer II table list as the current recipe | the wiki character guide is tagged outdated; the current subtype table has columns it does not list |

## Important UNKNOWNs

- Coverage `UNKNOWN`: battle representation; faction availability; the starting and recruitable
  acquisition routes; legendary-specific systems; AI use.
- Requirement unknown: whether the recruitment category matters for completeness.
- Open relations and dimensions: whether the acquisition routes exclude each other or can combine
  for one lord.

## What this Blueprint does not claim

- Any table chain as the universal lord recipe.
- That the unlock framework or a general-with-force spawn works for a new lord.

## Sources

Mechanism records and donor entries linked above; the [Unique Hero Blueprint](unique-hero.md) and
the [Lord/Hero comparison](LORD_HERO_COMPOSITION_COMPARISON.md) (comparison, not authority); Total
War Modding wiki *Tutorial:Custom Lords & Heroes* (tagged Unfinished, Outdated, Warhammer 2 —
composition concerns only).
