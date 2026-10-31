# Knowledge Coverage Map (prototype)

> Inventory of what each of the 65 mechanism records lets an agent build. It is navigation, not
> authority: evidence, boundaries and negative knowledge stay in each
> [record](knowledge/records/). Built 2026-10-31. The "Existing Blueprint(s)" column was read from
> the Blueprints' own links on that date, not written by hand.

## How to read it

- **What capability it enables**: the record's capability in a few words. Its applicability boundary
  is in the record.
- **Relevant feature families**: the composite features the capability helps build; a record can
  serve several. Capitalised names have a Blueprint — Panel, Pooled Resource, Lord, Hero, Unit,
  Building, Technology, Mission, Skill Tree, Ability, Recruitment Pool, Faction Start. Lower-case names
  have none.
- **Existing Blueprint(s)**: the Blueprints that cite the record, as mechanism authority or as a known
  negative route.
- **Potential future Blueprint(s)**: a family without a Blueprint that the record would feed, or `—`.
  A record does not need a Blueprint: `— (narrow…)` and `— (cross-cutting)` are complete answers.

## Summary

- 65 of 65 records inventoried. 63 are cited by at least one Blueprint, 56 by at least one
  of the eight Blueprints added on 2026-10-31.
- Two records are cited by no Blueprint: `teleportation-movement-preservation`, a narrow standalone
  mechanism, and `pack-tool-service-resource-pressure`, a retired environment workaround. Both stay
  reachable through the [knowledge index](knowledge/INDEX.md).

### Records per feature family

A record counts once for each family it serves.

| Feature family | Records |
|---|---|
| Hero | 22 |
| Faction Start | 20 |
| Lord | 20 |
| Skill Tree | 16 |
| Ability | 14 |
| Unit | 13 |
| Building | 9 |
| Mission | 6 |
| Technology | 6 |
| cross-cutting (text, scripting, maintenance, HUD entry, skill payloads) | 6 |
| Panel | 5 |
| Pooled Resource | 3 |
| Recruitment Pool | 3 |
| diplomacy | 3 |
| faction-wide effects | 3 |
| item | 3 |
| trait | 3 |
| faction mechanic | 2 |
| travel network | 2 |

### Records cited by four or more Blueprints

| Mechanism owner | Blueprints | Which |
|---|---|---|
| [mod-loc-precedence-and-language-neutral-text](knowledge/records/mod-loc-precedence-and-language-neutral-text.md) | 11 | Panel · Pooled Resource · Lord · Hero · Unit · Building · Technology · Mission · Skill Tree · Ability · Faction Start |
| [paid-content-entitlement-gate](knowledge/records/paid-content-entitlement-gate.md) | 5 | Lord · Hero · Unit · Recruitment Pool · Faction Start |
| [technology-carrier-skill-conditional-army-attribute](knowledge/records/technology-carrier-skill-conditional-army-attribute.md) | 5 | Lord · Hero · Technology · Skill Tree · Ability |
| [agent-skill-to-parent-army-ability-or-attribute](knowledge/records/agent-skill-to-parent-army-ability-or-attribute.md) | 4 | Lord · Hero · Skill Tree · Ability |
| [character-ability-clone-vortex-and-summon](knowledge/records/character-ability-clone-vortex-and-summon.md) | 4 | Lord · Hero · Skill Tree · Ability |
| [character-immortality-ui-and-authority-layers](knowledge/records/character-immortality-ui-and-authority-layers.md) | 4 | Lord · Hero · Skill Tree · Faction Start |
| [item-skill-display-grant-and-tooltip-layers](knowledge/records/item-skill-display-grant-and-tooltip-layers.md) | 4 | Lord · Hero · Skill Tree · Ability |
| [raw-startpos-byte-override](knowledge/records/raw-startpos-byte-override.md) | 4 | Lord · Hero · Unit · Faction Start |
| [replacing-a-visible-skills-ability-save-safely](knowledge/records/replacing-a-visible-skills-ability-save-safely.md) | 4 | Lord · Hero · Skill Tree · Ability |
| [true-recruitment-mission-objective](knowledge/records/true-recruitment-mission-objective.md) | 4 | Lord · Hero · Unit · Mission |

### Distinct owners each Blueprint cites

| Blueprint | Owners cited |
|---|---|
| Panel | 7 |
| Pooled Resource | 4 |
| Lord | 21 |
| Hero | 23 |
| Unit | 12 |
| Building | 10 |
| Technology | 6 |
| Mission | 7 |
| Skill Tree | 15 |
| Ability | 16 |
| Recruitment Pool | 3 |
| Faction Start | 20 |

## Inventory

| Mechanism owner | What capability it enables | Relevant feature families | Existing Blueprint(s) | Potential future Blueprint(s) |
|---|---|---|---|---|
| [ability-tooltip-additional-effect-lines](knowledge/records/ability-tooltip-additional-effect-lines.md) | extra lines on a battle ability tooltip; the summed duration of phases run in sequence | Ability · Unit · Skill Tree | Ability | — |
| [agent-skill-to-parent-army-ability-or-attribute](knowledge/records/agent-skill-to-parent-army-ability-or-attribute.md) | a hero's skill gives the army it joins a named unit ability or attribute | Ability · Skill Tree · Hero · Technology | Lord · Hero · Skill Tree · Ability | — |
| [ai-stance-promotion-does-not-recruit-allies](knowledge/records/ai-stance-promotion-does-not-recruit-allies.md) | negative: promoting an AI faction's stance does not bring it into a war | diplomacy · Faction Start | Faction Start | — (narrow negative) |
| [army-characters-contact-phase-via-unit-set-wrapper](knowledge/records/army-characters-contact-phase-via-unit-set-wrapper.md) | every lord and hero of one army applies a contact effect | Ability · Technology · Skill Tree · Hero | Hero · Technology · Ability | — |
| [battle-designated-unit-trial](knowledge/records/battle-designated-unit-trial.md) | a script-tracked trial on one designated friendly unit, with battle-long outcomes | Ability | Ability | — |
| [building-level-factionwide-force-stat](knowledge/records/building-level-factionwide-force-stat.md) | a building level gives every army of the faction a stat | Building · faction-wide effects | Building | faction mechanic |
| [campaign-select-card-images](knowledge/records/campaign-select-card-images.md) | the faction leader's card image on campaign select | Faction Start | Faction Start | — |
| [campaign-select-isolated-lord-effect](knowledge/records/campaign-select-isolated-lord-effect.md) | one custom Lord Effect line on campaign select, with no gameplay change | Faction Start | Faction Start | — |
| [campaign-select-starting-unit-preview](knowledge/records/campaign-select-starting-unit-preview.md) | campaign select previews the real starting army (third-party helper) | Faction Start · Unit | Faction Start | — |
| [character-ability-clone-vortex-and-summon](knowledge/records/character-ability-clone-vortex-and-summon.md) | upgraded clones of a vanilla explosion and a summon on one character | Ability · Skill Tree · Lord · Hero | Lord · Hero · Skill Tree · Ability | — |
| [character-card-portrait-by-art-set](knowledge/records/character-card-portrait-by-art-set.md) | a custom character's campaign card and porthole image | Lord · Hero · Unit (contrast: not the unit card) | Lord · Hero · Unit | — |
| [character-immortality-ui-and-authority-layers](knowledge/records/character-immortality-ui-and-authority-layers.md) | immortality in gameplay and in the skill panel, as two layers | Lord · Hero · Skill Tree · Faction Start | Lord · Hero · Skill Tree · Faction Start | — |
| [character-native-trait-grant](knowledge/records/character-native-trait-grant.md) | a visible native trait on one named character | trait · Lord · Hero · Faction Start | Lord · Hero · Faction Start | trait / character progression |
| [character-skill-table-db-load-closure](knowledge/records/character-skill-table-db-load-closure.md) | character-skill tables the database loader accepts; static checks are not load evidence | Skill Tree · Lord · Hero · every skill-carried payload | Lord · Hero · Skill Tree | — |
| [count-driven-visible-trait-level](knowledge/records/count-driven-visible-trait-level.md) | a visible trait level that follows a script count up and down | trait · Lord · Hero · faction mechanic | Lord · Hero | trait / character progression |
| [custom-primary-settlement-upgrade-tree](knowledge/records/custom-primary-settlement-upgrade-tree.md) | a mod-owned primary settlement chain with a working upgrade tree | Building · Faction Start | Building | — |
| [custom-secondary-building-in-browser](knowledge/records/custom-secondary-building-in-browser.md) | a mod secondary chain offered in the construction browser | Building | Building | — |
| [custom-unit-to-settlement-garrison-delivery](knowledge/records/custom-unit-to-settlement-garrison-delivery.md) | a custom unit's identity closure, Custom Battle access and garrison delivery | Unit · Building · Ability | Unit · Building · Ability | — |
| [faction-mercenary-pool-entry-registration-and-stock](knowledge/records/faction-mercenary-pool-entry-registration-and-stock.md) | a faction's special recruitment pool: button, registration, stock | Recruitment Pool · Unit · Mission | Unit · Mission · Recruitment Pool | — |
| [faction-scoped-autoresolve-strength](knowledge/records/faction-scoped-autoresolve-strength.md) | one faction's autoresolve strength, from a bundle applied once | faction-wide effects · Faction Start | Faction Start | faction mechanic |
| [faction-scoped-skill-node-substitution](knowledge/records/faction-scoped-skill-node-substitution.md) | one faction sees a replaced branch on a shared subtype's tree | Skill Tree · Lord · Faction Start | Lord · Skill Tree · Faction Start | — |
| [first-tick-one-shot-unit-grant](knowledge/records/first-tick-one-shot-unit-grant.md) | fixed units granted to an existing army on the first tick, once | Unit · Faction Start | Unit · Faction Start | — |
| [forced-vassal-with-narrative-confirmation](knowledge/records/forced-vassal-with-narrative-confirmation.md) | forced vassalage confirmed by a real dilemma, with ordered continuation | Mission · diplomacy · Lord · Hero | Lord · Hero · Mission | — |
| [frontend-campaign-select-faction-effects](knowledge/records/frontend-campaign-select-faction-effects.md) | a faction's description and effect list on campaign select | Faction Start | Faction Start | — |
| [game-update-compatibility-rebase](knowledge/records/game-update-compatibility-rebase.md) | realigning every packed table after a game update | every feature (maintenance) | Panel | — (cross-cutting) |
| [hidden-inherited-buildings-still-recruit](knowledge/records/hidden-inherited-buildings-still-recruit.md) | buildings installed by the start position keep recruiting until removed | Building · Unit · Faction Start | Unit · Building · Faction Start | — |
| [hud-button-numeric-badge](knowledge/records/hud-button-numeric-badge.md) | a number badge on a mod HUD button | Panel · Pooled Resource | Panel · Pooled Resource | — |
| [item-skill-display-grant-and-tooltip-layers](knowledge/records/item-skill-display-grant-and-tooltip-layers.md) | item skills: tooltip line, item grant, item tooltip, banner items | item · Skill Tree · Lord · Hero · Ability | Lord · Hero · Skill Tree · Ability | magic item / ancillary |
| [kill-charged-passive-winds-reserve](knowledge/records/kill-charged-passive-winds-reserve.md) | a kill-scaled unit passive that feeds the Winds reserve, limited to one culture | Ability · Unit | Unit · Ability | — |
| [lord-mount-on-custom-subtype](knowledge/records/lord-mount-on-custom-subtype.md) | a vanilla lord's mount on a custom character; one form's larger mount | Lord · Hero · Skill Tree · item (mount) | Lord · Hero · Skill Tree | magic item / ancillary |
| [lua-plain-string-find-engine-corruption](knowledge/records/lua-plain-string-find-engine-corruption.md) | avoidance rule: plain-mode string.find breaks later engine calls | every scripted feature, battle scripts first | Ability | — (cross-cutting) |
| [mod-loc-precedence-and-language-neutral-text](knowledge/records/mod-loc-precedence-and-language-neutral-text.md) | which text wins between and inside packs; mod text has no language | every feature (text) | Panel · Pooled Resource · Lord · Hero · Unit · Building · Technology · Mission · Skill Tree · Ability · Faction Start | — (cross-cutting) |
| [multi-level-building-chain-entry-and-upgrade-edges](knowledge/records/multi-level-building-chain-entry-and-upgrade-edges.md) | a buildable lowest tier, explicit upgrade edges, donor chains in the availability set | Building | Building | — |
| [native-faction-intro-minimal-definition](knowledge/records/native-faction-intro-minimal-definition.md) | a faction's native intro that completes with no presentation | Faction Start | Faction Start | — |
| [native-panel-card-hiding-by-exact-component-id](knowledge/records/native-panel-card-hiding-by-exact-component-id.md) | hiding chosen cards in a native recruitment panel | Recruitment Pool · Panel · Faction Start | Panel · Recruitment Pool · Faction Start | — |
| [pack-tool-service-resource-pressure](knowledge/records/pack-tool-service-resource-pressure.md) | environment workaround: an idle pack-tool service blocked campaign entry | build environment (retired source) | none | — (cross-cutting, retired) |
| [paid-content-entitlement-gate](knowledge/records/paid-content-entitlement-gate.md) | an ownership check before granting paid content | Unit · Lord · Hero · Recruitment Pool · Faction Start | Lord · Hero · Unit · Recruitment Pool · Faction Start | — (cross-cutting) |
| [passive-ability-activation-gating](knowledge/records/passive-ability-activation-gating.md) | what auto-deactivate flags mean for a passive; what cannot be expressed | Ability | Ability | — |
| [pooled-resource-milestone-nodes](knowledge/records/pooled-resource-milestone-nodes.md) | engine-spawned milestone nodes along a pooled resource | Pooled Resource · Panel | Panel · Pooled Resource | — |
| [pooled-resource-truth-and-view-reconcile](knowledge/records/pooled-resource-truth-and-view-reconcile.md) | a script-owned count mirrored into a pooled resource | Pooled Resource | Pooled Resource | — |
| [post-battle-target-identity-from-pending-battle-cache](knowledge/records/post-battle-target-identity-from-pending-battle-cache.md) | who fought, read after a battle even across a manual-battle reload | Mission · Hero · Lord | Hero · Mission | — |
| [pre-contact-diplomatic-attitude-observability](knowledge/records/pre-contact-diplomatic-attitude-observability.md) | attitude reads 0 between factions that have not met | diplomacy · Faction Start | Faction Start | — (narrow) |
| [raw-startpos-byte-override](knowledge/records/raw-startpos-byte-override.md) | carrying another provider's start position byte for byte; re-encoding crashed | Faction Start · Unit · Lord · Hero | Lord · Hero · Unit · Faction Start | — |
| [replacing-a-visible-skills-ability-save-safely](knowledge/records/replacing-a-visible-skills-ability-save-safely.md) | changing a released skill's ability without breaking saves | Skill Tree · Ability · Lord · Hero | Lord · Hero · Skill Tree · Ability | — |
| [rpfm-historical-description-false-positive](knowledge/records/rpfm-historical-description-false-positive.md) | one known diagnostics false positive on unit text | Unit (diagnostics) | Unit | — (narrow tooling) |
| [script-tooltip-text-negative-routes](knowledge/records/script-tooltip-text-negative-routes.md) | negative: script tooltip routes that do not render | Panel | Panel | — |
| [scripted-battle-milestone-friendly-buff](knowledge/records/scripted-battle-milestone-friendly-buff.md) | a repeating kill milestone fires a map-wide friendly buff by script | Ability | Ability | — |
| [scripted-factionwide-effect-bundle-reconcile](knowledge/records/scripted-factionwide-effect-bundle-reconcile.md) | a faction-wide effect that tracks a count of owned buildings | Building · faction-wide effects | Building | faction mechanic |
| [scripted-intro-event-card](knowledge/records/scripted-intro-event-card.md) | a mod introduction card through an existing event presentation | Faction Start · Mission | Mission · Faction Start | — |
| [settlement-secondary-slot-count-layers](knowledge/records/settlement-secondary-slot-count-layers.md) | how many secondary slots a settlement shows per primary tier | Building | Building | — |
| [shared-special-primary-permission-leak](knowledge/records/shared-special-primary-permission-leak.md) | a garrison permission leaking through a shared special primary | Unit · Building | Unit · Building | — |
| [skill-and-technology-presentation-candidate](knowledge/records/skill-and-technology-presentation-candidate.md) | where skill, technology and ability text and icons come from (static only) | Skill Tree · Technology · Ability | Technology · Skill Tree · Ability | — |
| [skill-node-prerequisite-links](knowledge/records/skill-node-prerequisite-links.md) | skill-node prerequisites through links; first-tier nodes cannot be gated | Skill Tree · Lord · Hero | Lord · Hero · Skill Tree | — |
| [skill-seduction-budget-and-capacity](knowledge/records/skill-seduction-budget-and-capacity.md) | a skill raises a faction's seduction budget and capacity | Skill Tree · Hero · faction mechanic | Hero · Skill Tree | — (narrow) |
| [skill-to-ancillary-direct-equip](knowledge/records/skill-to-ancillary-direct-equip.md) | allocating an item skill equips the item | item · Skill Tree · Lord · Hero | Lord · Hero · Skill Tree | magic item / ancillary |
| [spawned-enemy-force-exact-force-mission](knowledge/records/spawned-enemy-force-exact-force-mission.md) | an opening enemy army and a native mission to defeat exactly it | Mission · Faction Start | Mission · Faction Start | — |
| [static-hud-entry-to-persistent-panel-lifecycle](knowledge/records/static-hud-entry-to-persistent-panel-lifecycle.md) | a mod HUD button that opens and closes a retained panel | Panel · any feature with a HUD entry | Panel | — |
| [technology-carrier-skill-conditional-army-attribute](knowledge/records/technology-carrier-skill-conditional-army-attribute.md) | research gives a character's army a conditional attribute through a hidden skill | Technology · Ability · Skill Tree · Lord · Hero | Lord · Hero · Technology · Skill Tree · Ability | — |
| [technology-node-tab-junction-visibility](knowledge/records/technology-node-tab-junction-visibility.md) | custom technology nodes that stay visible, and their layout | Technology | Technology | — |
| [technology-research-to-visible-character-trait](knowledge/records/technology-research-to-visible-character-trait.md) | research gives a named character a visible trait | Technology · trait · Lord · Hero | Lord · Hero · Technology | trait / character progression |
| [teleportation-movement-preservation](knowledge/records/teleportation-movement-preservation.md) | a character keeps its movement share through a teleport | travel network | none | — (narrow standalone) |
| [toggle-ability-with-scripted-winds-upkeep](knowledge/records/toggle-ability-with-scripted-winds-upkeep.md) | a toggle ability that spends current Winds while on | Ability | Ability | — |
| [true-recruitment-mission-objective](knowledge/records/true-recruitment-mission-objective.md) | a mission that counts only new recruitment and pays once | Mission · Unit · Lord · Hero | Lord · Hero · Unit · Mission | — |
| [two-node-teleportation-route](knowledge/records/two-node-teleportation-route.md) | a fixed two-node teleportation route, also under another campaign key | travel network · Faction Start | Faction Start | travel network (low priority) |
| [unique-hero-foundation-and-map-actions](knowledge/records/unique-hero-foundation-and-map-actions.md) | a unique hero with a fixed identity and working map actions | Hero · Lord (contrast) · Skill Tree | Lord · Hero · Skill Tree | — |
