# Knowledge index

Routing only: one line per record, no mechanism content. Authority lives in the record.

**Broad, composite goals start at a capability map**, which decomposes the goal and routes each
capability here or marks it unknown:

- [capability-maps/hero.md](../capability-maps/hero.md) — create or change a campaign hero
- [capability-maps/campaign-panel.md](../capability-maps/campaign-panel.md) — a campaign panel opened
  from a HUD entry

A narrow request whose capability is already explicit goes straight to the record below.

Status values are defined in
[`../workflow/shared/evidence-and-status.md`](../workflow/shared/evidence-and-status.md) and are
per-component; the column below shows the record's strongest component plus any weaker ones that
matter for routing.

| Record | Observable behaviour | Status | Domain / search terms |
|---|---|---|---|
| [post-battle-target-identity-from-pending-battle-cache](records/post-battle-target-identity-from-pending-battle-cache.md) | After a battle, script can tell which subtypes fought and on which side, including after a manual battle reloads the campaign | `runtime_verified` (+ one `runtime_rejected` route) | campaign script, battle events, defeat conditions, persisted state, mission gating |
| [multi-level-building-chain-entry-and-upgrade-edges](records/multi-level-building-chain-entry-and-upgrade-edges.md) | A custom multi-level building chain appears, does not crash the campaign, and upgrades tier by tier | `runtime_verified` (landmark reuse verified by one sentinel) | buildings, chains, upgrade junctions, availability sets, vanilla donor chains |
| [custom-unit-to-settlement-garrison-delivery](records/custom-unit-to-settlement-garrison-delivery.md) | A custom battle unit is usable in Custom Battle and appears in a settlement garrison without becoming recruitable | `runtime_verified` | units, armed citizenry, garrison, military permissions, custom battle |
| [agent-skill-to-parent-army-ability-or-attribute](records/agent-skill-to-parent-army-ability-or-attribute.md) | A hero skill gives units in that hero's parent army a named unit ability or attribute | `runtime_verified` (two branches, one target each) | heroes/agents, skills, effects, unit abilities, unit attributes, parent army scope |
| [mod-loc-precedence-and-language-neutral-text](records/mod-loc-precedence-and-language-neutral-text.md) | Duplicate localisation keys resolve by loc file path order, and mod loc files apply in every client language | `runtime_verified` (tested surfaces only) | localisation, loc precedence, translation patch, text delivery |
| [static-hud-entry-to-persistent-panel-lifecycle](records/static-hud-entry-to-persistent-panel-lifecycle.md) | A mod HUD button opens and closes a retained mod panel, with button state following actual visibility | `runtime_verified` (two targets; modal branch one target) | UI, campaign HUD, panel lifecycle, visibility ownership, escape/top-most |
| [native-panel-card-hiding-by-exact-component-id](records/native-panel-card-hiding-by-exact-component-id.md) | Chosen inherited cards disappear from a native recruitment panel while mod cards stay visible | `runtime_verified` for first open; `runtime_pending` for later lifecycle | UI, native panel, component id, card suppression, recruitment panel |
| [character-skill-table-db-load-closure](records/character-skill-table-db-load-closure.md) | The game loads its database and enters campaign instead of crashing after character-skill tables change | `runtime_verified` (load only); negative knowledge is the main value | database load, startup crash, character skills, orphan references, static-vs-runtime |
| [faction-mercenary-pool-entry-registration-and-stock](records/faction-mercenary-pool-entry-registration-and-stock.md) | A faction gains a special recruitment button, and pool entries are registered then incremented | `runtime_verified` (positive stock); `runtime_rejected` (zero-stock hiding); `runtime_pending` (first award, save/load); `static_only` (removal) | special recruitment, mercenary pool, reinforcement stock, singular vs plural add, dilemma grant |
| [scripted-factionwide-effect-bundle-reconcile](records/scripted-factionwide-effect-bundle-reconcile.md) | A faction-wide effect value tracks how many qualifying buildings are owned, without accumulating | `runtime_verified` (0/1/2 increases); `runtime_pending` (removal, save/load, stacking); `runtime_rejected` (direct data route, context-bound) | upkeep, custom effect bundle, building scanner, reconcile, non-accumulating |
| [skill-to-ancillary-direct-equip](records/skill-to-ancillary-direct-equip.md) | Allocating an item skill puts the item straight into the character's equipment slot | `runtime_verified` for the combined configuration (script fallback present, not isolated); `runtime_pending` (legacy characters) | item, ancillary, equipment slot, skill junction, direct equip |
| [frontend-campaign-select-faction-effects](records/frontend-campaign-select-faction-effects.md) | Campaign select shows a custom faction's description, effects and tooltips | `runtime_verified` **inside a third-party front-end context** | campaign select, front end, faction effects, starting general effects, tooltips |
| [pre-contact-diplomatic-attitude-observability](records/pre-contact-diplomatic-attitude-observability.md) | Attitude reads 0 between factions that have not met, even after a write; values appear after contact | `runtime_verified` (observability, persistence); `runtime_pending` (magnitude) | diplomacy, attitude, factions met, contact, telemetry, false negative |
| [pack-tool-service-resource-pressure](records/pack-tool-service-resource-pressure.md) | Packs that would not enter a campaign loaded again after an idle pack-tool service was stopped | `runtime_workaround`; `superseded` as an active project requirement | troubleshooting, campaign entry failure, tool service, memory pressure, environment |
| [skill-and-technology-presentation-candidate](records/skill-and-technology-presentation-candidate.md) | Where skill/technology description text and icons come from — assembled and statically checked, never observed in game | `static_only` throughout | presentation, skill icon, technology description, tooltip text, icon frame, localisation providers |
| [character-native-trait-grant](records/character-native-trait-grant.md) | A specific character displays an exclusive native trait with its effects | `runtime_verified` (one character) | trait, character panel, scripted grant, persistent identity |
| [character-immortality-ui-and-authority-layers](records/character-immortality-ui-and-authority-layers.md) | A character is immortal in gameplay and the skill panel shows it, with no dead duplicate node | `runtime_verified` (one character) | immortality, skill panel, engine authority vs presentation |
| [faction-scoped-skill-node-substitution](records/faction-scoped-skill-node-substitution.md) | One faction's characters see a replaced skill-tree branch while other factions sharing the subtype keep the vanilla one | `runtime_verified` (two routes); `runtime_rejected` (faction set for a start-position character); `static_only` (other factions); `superseded` (shared-set disabling) | skill tree, node set, faction gating, shared subtype, red line, node cells |

Not yet migrated: the source library contains further audited knowledge that this prototype
deliberately did not migrate. See
[`../provenance/MIGRATION_MANIFEST.md`](../provenance/MIGRATION_MANIFEST.md).
