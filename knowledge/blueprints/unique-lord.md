# Blueprint: Unique Lord (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. See
> [`../../ARCHITECTURE_DIRECTION.md`](../../ARCHITECTURE_DIRECTION.md) §8.

## Goal

A named, unique legendary lord that the player actually commands: it exists once, arrives through the
intended route, leads an army on the campaign map, fights as its own unit in battle, and shows its own
identity, appearance and skills.

**Not this Blueprint**: a generic, generated lord type; a unique **hero** (heroes add campaign-map
actions, and the library's verified unique-character route is a hero route — see the
[hero capability map](../../capability-maps/hero.md)); a battle unit with no campaign presence.

## Goal variants — how the lord is acquired

Exactly one is chosen per lord. Only variants with source support are listed.

| Variant | What happens | Evidence | Coverage |
|---|---|---|---|
| **Starting lord** | leads a faction from turn one | the library has one start-position-owned lord case ([faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) component C); vanilla start positions were not inspected | partly UNKNOWN — see traps; start positions cannot be edited safely by re-encoding ([raw-startpos-byte-override](../records/raw-startpos-byte-override.md)) |
| **Recruitable legendary lord** | appears among the faction's recruitable lords | current legendary-lord subtypes are `recruitable` with category `legendary_lords` ([legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md)) | how a legendary lord enters the recruit pool: UNKNOWN |
| **Unlocked or rewarded** | becomes available after a condition and a mission/dilemma chain | vanilla unlock framework ([legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md)) | donor-only for lords |
| **Scripted spawn** | appears through a direct script call | vanilla uses a unique-agent spawn and, for some lords, a general created with a force (same donor); the library's verified spawn is for heroes ([unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md)) | donor-only for lords |

A hero-to-lord promotion route has no source support here and is not described.

## Composition matrix

| Capability | Role in the complete feature | Requiredness | Known mechanism owner | Donor / reference | Current coverage | Discovery trigger |
|---|---|---|---|---|---|---|
| Battle-side representation | the lord's own unit, model, variants, animation and voice in battle | CORE | none | — (external unit guides; the wiki character guide assumes the unit already exists) | UNKNOWN | always, for a new character body |
| Campaign identity | a subtype that is unique, not generated, and sorted as a legendary lord | CORE | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) — hero route only | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md), [unique-agents-registry](../donors/unique-agents-registry.md) | donor-only for lords; covered for heroes | defining a lord's identity rather than a hero's |
| Faction availability | which factions may have this lord | CORE | none | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) (inspect its per-faction permission rows) | donor-only | always, until an owner exists |
| Acquisition route | one variant from the table above | CORE (exactly one) | hero spawn only ([unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md)) | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md), [unique-agents-registry](../donors/unique-agents-registry.md) | variant-dependent; no lord route verified | the chosen variant has no owner |
| Army leadership | the lord arrives with, or can raise and command, an army | CORE | none | [legendary-character-unlock-framework](../donors/legendary-character-unlock-framework.md) (a general created with a force) | donor-only | always, until an owner exists |
| Campaign appearance | the map model and art sets, fixed before the lord is created | CORE | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) (identity fixed before creation) | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md) | partially covered | an appearance change the owner does not cover |
| Card and porthole | the lord's own army-bar card and portrait | CORE | [character-card-portrait-by-art-set](../records/character-card-portrait-by-art-set.md) | — | covered, one character; version-sensitive format | a game update that changes the portrait format |
| Skill system | a node set bound to the subtype, a usable tree, acquisition | CORE | [character-skill-table-db-load-closure](../records/character-skill-table-db-load-closure.md), [skill-node-prerequisite-links](../records/skill-node-prerequisite-links.md), [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md), [replacing-a-visible-skills-ability-save-safely](../records/replacing-a-visible-skills-ability-save-safely.md) | — | edits inside a tree covered; a complete tree built from empty UNKNOWN | building a tree from empty |
| Name, title and description | the lord's text | CORE | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md); fixed identity before creation in [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) | — | covered | — |
| Immortality and lifecycle | wounds rather than death, recovery, replacement, confederation | CONDITIONAL — legendary lords are usually expected to survive defeat | [character-immortality-ui-and-authority-layers](../records/character-immortality-ui-and-authority-layers.md) (presentation and authority, one character) | — | immortality partially covered; wound, recovery and confederation UNKNOWN | the design requires a lifecycle beyond the verified immortality layers |
| Legendary-specific systems | loyalty, faction-leader role, the lord's own mechanics | CONDITIONAL | none | loyalty is scripted, per the wiki character guide; current donors show the loyalty indicator off | UNKNOWN | the design includes any of them |
| Traits | the lord's own traits | OPTIONAL | [character-native-trait-grant](../records/character-native-trait-grant.md), [technology-research-to-visible-character-trait](../records/technology-research-to-visible-character-trait.md), [count-driven-visible-trait-level](../records/count-driven-visible-trait-level.md) | — | covered for tested targets | a trait behaviour none of them covers |
| Items and mounts | the lord's items and mount | OPTIONAL | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md), [item-skill-display-grant-and-tooltip-layers](../records/item-skill-display-grant-and-tooltip-layers.md), [skill-to-ancillary-direct-equip](../records/skill-to-ancillary-direct-equip.md) | — | covered for tested targets | an item class none of them covers |
| Abilities and army effects | abilities and effects the lord brings to battle | OPTIONAL | [agent-skill-to-parent-army-ability-or-attribute](../records/agent-skill-to-parent-army-ability-or-attribute.md), [character-ability-clone-vortex-and-summon](../records/character-ability-clone-vortex-and-summon.md), [technology-carrier-skill-conditional-army-attribute](../records/technology-carrier-skill-conditional-army-attribute.md) | — | covered for tested targets | a consumer none of them covers |
| Paid-content dependency | the lord builds on DLC content | CONDITIONAL | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) | — | entitled path covered | a non-owning player must be handled |
| AI use of the lord | AI factions acquiring and using it sensibly | UNKNOWN | none | — | UNKNOWN | the design requires AI behaviour |

Campaign-map actions are a hero concern
([unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md)) and are not part of
this Blueprint.

## Cross-capability dependencies

- Identity, appearance and text must exist **before** the lord is created; they are not patched on
  afterwards (verified for heroes).
- The skill system depends on the identity (a node set is bound to a subtype) and on the acquisition
  route: a start-position lord resolved a different skill set from recruited ones.
- Army leadership depends on the acquisition route.
- Battle representation is independent work that the campaign layers assume exists.

## Feature completeness criteria

A lord is complete for its goal when a tester observes, in the running game:

1. the lord arrives through the chosen route, once;
2. it leads an army on the campaign map and in battle, as its own unit;
3. its name, title, appearance, card and portrait are its own;
4. its skill tree opens, and skills can be learned as designed;
5. the conditional capabilities the design selected — survival, legendary systems, paid-content
   handling — behave as designed;
6. a second acquisition attempt does not create a second copy.

A battle unit, a subtype record, or a successful spawn call on its own is not completion.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| A battle unit exists, so the lord is "done" | the wiki character guide treats the campaign layer as separate work on top of the unit |
| A spawned character that joins an army but lacks a functional campaign foundation | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 1 (hero: no map actions without the complete foundation) |
| Treating the unique-hero route as the legendary-lord route | [legendary-lord-subtype-profile](../donors/legendary-lord-subtype-profile.md): none of five legendary lords is registered as a unique agent |
| Renaming or re-skinning a generic character after creation | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 2 |
| Assuming a faction-scoped skill set reaches a start-position lord | [faction-scoped-skill-node-substitution](../records/faction-scoped-skill-node-substitution.md) component C (rejected) |
| Inheriting a vanilla lord's mount node without its faction restriction: a dead node | [lord-mount-on-custom-subtype](../records/lord-mount-on-custom-subtype.md) |
| Taking an outdated Warhammer II table list as the current lord recipe | the wiki character guide is tagged outdated; the current subtype table has columns it does not list |
| Retesting in a save that already holds a broken copy | [unique-hero-foundation…](../records/unique-hero-foundation-and-map-actions.md) negative 4 |

## Important UNKNOWNs

- The battle-side representation chain.
- A lord's identity and faction-availability records, as a verified mod route.
- How a legendary lord enters the recruit pool; a verified lord acquisition route of any kind.
- A skill tree built from empty; wounds, recovery and confederation; AI use.

## What this Blueprint does not claim

- Any table chain as the universal lord recipe.
- That the unlock framework or a general-with-force spawn works for a new lord.

## Sources

Mechanism records and donor entries linked above; the [hero capability map](../../capability-maps/hero.md)
(used for decomposition, not copied); Total War Modding wiki *Tutorial:Custom Lords & Heroes* (tagged
Unfinished, Outdated, Warhammer 2 — composition concerns only).
