# Capability map: campaign hero

> Legacy routing view, kept for history; not used for routing. This capability map contains no
> mechanism authority.

> **Legacy precursor.** Composition authority for a unique hero is now the
> [Unique Hero Blueprint](../knowledge/blueprints/unique-hero.md); route a composite hero goal there.
> A legendary or unique **lord** goal starts at the
> [Unique Lord Blueprint](../knowledge/blueprints/unique-lord.md). A narrow change to one capability of
> an existing hero goes straight to its owner in the [knowledge index](../knowledge/INDEX.md). This
> map is kept as the Blueprint's precursor and is not maintained alongside it.

It decomposes a broad "create or change a campaign hero" request into capabilities and points each at
an owner, or marks it unrouted. Authority, evidence and boundaries live in the knowledge records.

Labels:

- `MIGRATED_OWNER` — a record in this repository owns the capability, inside its own boundary.
- `KNOWN_SOURCE_NOT_MIGRATED` — the source library has an audited owner that this prototype did not
  migrate.
- `UNKNOWN` — no owner anywhere in the audited source; Discovery is required.

| Capability | Coverage | Owner / note |
|---|---|---|
| Battle unit, model, animation, voice, variants | `UNKNOWN` | No audited owner. Do not infer campaign completeness from a battle unit. |
| Restoring a vanilla lord's mount (and one form's mounted size/mass) | `MIGRATED_OWNER` | [lord-mount-on-custom-subtype](../knowledge/records/lord-mount-on-custom-subtype.md) — grant plus manual equip only; mounted combat and battle model are not covered. |
| Campaign subtype, art assignment, faction permission | `MIGRATED_OWNER` | [unique-hero-foundation-and-map-actions](../knowledge/records/unique-hero-foundation-and-map-actions.md) — two verified heroes. |
| Unique registration, spawn, fixed identity | `MIGRATED_OWNER` | Same record; a shared many-hero spawn bridge is static only. |
| Campaign movement, embed, map actions | `MIGRATED_OWNER` | Same record: without the complete hero foundation a hero spawns but has no map actions. |
| Skill-tree definition, topology, acquisition (complete, from empty) | `UNKNOWN` | The audited source explicitly has no owner for a complete from-scratch tree. |
| Skill-node prerequisites inside a tree | `MIGRATED_OWNER` | [skill-node-prerequisite-links](../knowledge/records/skill-node-prerequisite-links.md) — gating and any-N links, one tree. |
| Changing a released skill without breaking saves | `MIGRATED_OWNER` | [replacing-a-visible-skills-ability-save-safely](../knowledge/records/replacing-a-visible-skills-ability-save-safely.md) — one skill; the learn-time tooltip keeps the old card. |
| Skill-table database load closure | `MIGRATED_OWNER` | [character-skill-table-db-load-closure](../knowledge/records/character-skill-table-db-load-closure.md) — load only, never downstream behaviour. |
| Skill grants a unit ability/attribute to the parent army | `MIGRATED_OWNER` | [agent-skill-to-parent-army-ability-or-attribute](../knowledge/records/agent-skill-to-parent-army-ability-or-attribute.md) — two branches, one verified target each. |
| Skill or technology grants a conditional attribute or a contact effect to the hero's army | `MIGRATED_OWNER` | [technology-carrier-skill-conditional-army-attribute](../knowledge/records/technology-carrier-skill-conditional-army-attribute.md) and [army-characters-contact-phase-via-unit-set-wrapper](../knowledge/records/army-characters-contact-phase-via-unit-set-wrapper.md) — one target each; persistence when the hero leaves or is wounded is unobserved. |
| Upgraded or cloned character battle abilities | `MIGRATED_OWNER` | [character-ability-clone-vortex-and-summon](../knowledge/records/character-ability-clone-vortex-and-summon.md) — one character; AI use and autoresolve not covered. |
| Skill grants a numerical stat, aura, army ability or another consumer not listed above | `UNKNOWN` | No owner covers these; each is a material delta from the delivery records. |
| Skill grants a faction resource or capacity effect | `MIGRATED_OWNER` (one case) | [skill-seduction-budget-and-capacity](../knowledge/records/skill-seduction-budget-and-capacity.md) — the seduction budget and capacity only; other faction resources have no owner. |
| Replacing part of a shared subtype's skill tree for one faction | `MIGRATED_OWNER` | [faction-scoped-skill-node-substitution](../knowledge/records/faction-scoped-skill-node-substitution.md) — branch substitution only, not a from-scratch tree; gating is per faction, not per character. |
| Trait granted when the character's exclusive technology is researched | `MIGRATED_OWNER` | [technology-research-to-visible-character-trait](../knowledge/records/technology-research-to-visible-character-trait.md) — ten verified characters; the technology tooltip presentation comes with it. |
| Native trait on a specific character | `MIGRATED_OWNER` | [character-native-trait-grant](../knowledge/records/character-native-trait-grant.md) — one verified character. |
| Trait level that follows a script-maintained count | `MIGRATED_OWNER` | [count-driven-visible-trait-level](../knowledge/records/count-driven-visible-trait-level.md) — one character; downward changes covered only by a general confirmation. |
| Immortality: panel presentation plus engine authority | `MIGRATED_OWNER` | [character-immortality-ui-and-authority-layers](../knowledge/records/character-immortality-ui-and-authority-layers.md) — one verified character. |
| Portrait and army card presentation | `MIGRATED_OWNER` | [character-card-portrait-by-art-set](../knowledge/records/character-card-portrait-by-art-set.md) — one verified character; the binary portrait format is version-sensitive. |
| Items/artifacts: display, single grant, equipability, truthful tooltip | `MIGRATED_OWNER` | [item-skill-display-grant-and-tooltip-layers](../knowledge/records/item-skill-display-grant-and-tooltip-layers.md) — mixed status; what closed equipability is unknown. |
| Newly allocated skill directly equips its item | `MIGRATED_OWNER` | [skill-to-ancillary-direct-equip](../knowledge/records/skill-to-ancillary-direct-equip.md) — verified only with a script fallback also present; junction-only behaviour not isolated. |
| Granting a hero that belongs to paid game content | `MIGRATED_OWNER` | [paid-content-entitlement-gate](../knowledge/records/paid-content-entitlement-gate.md) — entitled path verified; the refusal path is static only, so a non-owner's experience is still unobserved. |
| Wound, recovery of the same unique hero, confederation, replacement, dedupe, save/load lifecycle | `UNKNOWN` | No closed owner in the audited source; spawn success is not lifecycle proof. |
| Mission, reward and other campaign-system integration | `MIGRATED_OWNER` (generic parts) / `KNOWN_SOURCE_NOT_MIGRATED` (project-only parts, deliberately) | Generic parts have owners: a shared post-battle gate ([post-battle-target-identity…](../knowledge/records/post-battle-target-identity-from-pending-battle-cache.md)), an ordered reward sequence after forced vassalage ([forced-vassal-with-narrative-confirmation](../knowledge/records/forced-vassal-with-narrative-confirmation.md)), and native mission objectives. The source project's own task, reward-ledger and elite systems are project-only and not migrated. None of these is hero creation. |

## Coverage conclusion

**Creating a hero end to end is still not covered.** Most capabilities now have migrated owners —
identity and spawn, map actions, card and porthole, mounts, traits, items, and edits inside an
existing tree — but three central ones still have no owner anywhere in the audited source: a complete
skill tree built from empty, the battle asset chain, and the wound/recovery lifecycle. Every owner
above is bounded to one to ten verified characters, and several carry pending or static-only
components.

A request to "create a unique hero" is therefore a composite request with real unknowns: route each
capability separately, send the unknown ones to Discovery, and keep every new target runtime pending
until its own acceptance test passes. More owners do not make the composite closer to covered; only
the three gaps would.
