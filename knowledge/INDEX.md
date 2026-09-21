# Knowledge index

Routing only: no mechanism content. Authority lives in the record.

**Broad, composite goals start at a capability map**, which decomposes the goal and routes each
capability here or marks it unknown:

- [capability-maps/hero.md](../capability-maps/hero.md) — create or change a campaign hero
- [capability-maps/campaign-panel.md](../capability-maps/campaign-panel.md) — a campaign panel opened
  from a HUD entry

A narrow request whose capability is already explicit goes straight to its record below.

## How to read a row

Each row gives **domain → capability → observable behaviour**, then status and the link. Retrieve by
*capability* and *observable behaviour*, not by a single broad word: "skill", "UI" or "building" alone
will match several unrelated owners, which is expected and is why those columns exist.

Evidence status and authority state are independent axes
([`../workflow/shared/evidence-and-status.md`](../workflow/shared/evidence-and-status.md)). Status
below is the record's routing summary; the record itself holds per-component detail.

## Campaign systems

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Post-battle target identity recovery | After a battle, script can tell which character subtypes fought and on which side, including after a manual battle reloads the campaign | `runtime_verified`; one `runtime_rejected` route; `active` | [post-battle-target-identity-from-pending-battle-cache](records/post-battle-target-identity-from-pending-battle-cache.md) |
| Special recruitment pool registration and stock | A faction gains a special recruitment button, and pool entries are registered then incremented | `runtime_verified` (positive stock); `runtime_rejected` (zero-stock hiding); `runtime_pending` (first award, save/load); `active` | [faction-mercenary-pool-entry-registration-and-stock](records/faction-mercenary-pool-entry-registration-and-stock.md) |
| Pre-contact diplomacy observability | Attitude reads 0 between factions that have not met, even after a write; the values appear once contact exists | `runtime_verified`; `runtime_pending` (magnitude); `active` | [pre-contact-diplomatic-attitude-observability](records/pre-contact-diplomatic-attitude-observability.md) |

Lords and heroes are both characters; a broad "create a hero" goal starts at the hero capability map
above, which decomposes it into these capabilities and the ones nothing here covers.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Native trait grant on one character | A specific character displays an exclusive native trait with its effects | `runtime_verified` (one character); `active` | [character-native-trait-grant](records/character-native-trait-grant.md) |
| Immortality presentation plus engine authority | A character is immortal in gameplay and the skill panel shows it, with no dead duplicate node | `runtime_verified` (one character); `active` | [character-immortality-ui-and-authority-layers](records/character-immortality-ui-and-authority-layers.md) |
| Faction-scoped skill-branch substitution | One faction's characters see a replaced skill-tree branch while other factions sharing the subtype keep the vanilla one | `runtime_verified` ×2; `runtime_rejected` (start-position character); `static_only` (other factions); `active`, with one `superseded` component | [faction-scoped-skill-node-substitution](records/faction-scoped-skill-node-substitution.md) |
| Skill-table database load closure | The game loads its database and enters campaign instead of crashing after character-skill tables change | `runtime_verified` (load only); `active` | [character-skill-table-db-load-closure](records/character-skill-table-db-load-closure.md) |
| Skill-driven item equipping | Allocating an item skill puts the item straight into the character's equipment slot | `runtime_verified` for the combined configuration (script fallback never isolated); `runtime_pending` (legacy characters); `active` | [skill-to-ancillary-direct-equip](records/skill-to-ancillary-direct-equip.md) |

## Effects

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Parent-army ability or attribute delivery | A hero (or other embedded agent) allocates a skill and units in its parent army gain a named unit ability or attribute in battle | `runtime_verified` (two branches, one target each); `active` | [agent-skill-to-parent-army-ability-or-attribute](records/agent-skill-to-parent-army-ability-or-attribute.md) |
| Count-driven faction-wide effect reconcile | A faction-wide effect value tracks how many qualifying buildings are owned, without accumulating | `runtime_verified` (0/1/2); `runtime_pending` (removal, save/load); `runtime_rejected` (direct data route, context-bound); `active` | [scripted-factionwide-effect-bundle-reconcile](records/scripted-factionwide-effect-bundle-reconcile.md) |

## Buildings and units

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Building chain entry and upgrade topology | A custom multi-level building chain appears, does not crash the campaign, and upgrades tier by tier | `runtime_verified` (landmark reuse by one sentinel); `active` | [multi-level-building-chain-entry-and-upgrade-edges](records/multi-level-building-chain-entry-and-upgrade-edges.md) |
| Custom unit into a settlement garrison | A custom battle unit is usable in Custom Battle and appears in a settlement garrison without becoming recruitable | `runtime_verified`; `active` | [custom-unit-to-settlement-garrison-delivery](records/custom-unit-to-settlement-garrison-delivery.md) |

## UI

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Mod HUD entry to retained panel lifecycle | A mod HUD button opens and closes a retained mod panel, with button state following actual visibility | `runtime_verified` (two targets; modal branch one target); `active` | [static-hud-entry-to-persistent-panel-lifecycle](records/static-hud-entry-to-persistent-panel-lifecycle.md) |
| Hiding entries inside a native panel | Chosen inherited cards disappear from a native recruitment panel while mod cards stay visible | `runtime_verified` (first open); `runtime_pending` (later lifecycle); `active` | [native-panel-card-hiding-by-exact-component-id](records/native-panel-card-hiding-by-exact-component-id.md) |
| Campaign-select faction presentation | Campaign select shows a custom faction's description, effects and tooltips | `runtime_verified` **inside a third-party front-end context**; `active` | [frontend-campaign-select-faction-effects](records/frontend-campaign-select-faction-effects.md) |
| Skill/technology text and icon presentation | Where skill and technology description text and icons come from — assembled and statically checked, never observed in game | `static_only` throughout; `active` | [skill-and-technology-presentation-candidate](records/skill-and-technology-presentation-candidate.md) |

## Localisation

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Text override precedence between packs | Duplicate localisation keys resolve by loc file path order, and mod loc files apply in every client language | `runtime_verified` (tested surfaces); `active` | [mod-loc-precedence-and-language-neutral-text](records/mod-loc-precedence-and-language-neutral-text.md) |

## Tooling and environment

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Campaign-entry failure caused by the build environment | Packs that would not enter a campaign loaded again after an idle pack-tool service was stopped | `runtime_workaround`; **`retired_source`** (no successor) | [pack-tool-service-resource-pressure](records/pack-tool-service-resource-pressure.md) |

Not yet migrated: the source library contains further audited knowledge that this prototype
deliberately did not migrate. See
[`../provenance/MIGRATION_MANIFEST.md`](../provenance/MIGRATION_MANIFEST.md).
