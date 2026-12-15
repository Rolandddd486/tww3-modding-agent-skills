# Knowledge index

Where to look for anything this kit knows. A mod project that uses the kit keeps its own records in
the same format, indexed in `tww3-knowledge/INDEX.md`: read that index too.

**One kind of thing — the general routes.** Start at a [pattern](patterns/README.md):

- [new-object-from-vanilla](patterns/new-object-from-vanilla.md) — any new unit, building,
  technology, skill, ability, item, trait, mission or character
- [effect-delivery](patterns/effect-delivery.md) — any effect from a building, technology, skill,
  trait, item or bundle
- [unit-payload-delivery](patterns/unit-payload-delivery.md) — any ability, attribute, on-hit state or
  stat given to units
- [node-trees](patterns/node-trees.md) — skill trees and technology trees
- [campaign-script-lifecycle](patterns/campaign-script-lifecycle.md) — campaign scripts
- [battle-script-routines](patterns/battle-script-routines.md) — battle scripts

A new payload, unit, building, carrier or value for a pattern is a parameter, not an unknown.

**A whole feature** starts at its [Composition Blueprint](blueprints/README.md), which lists the parts
a complete version needs and routes each one to a pattern, a record, a vanilla donor or "unknown":

- [blueprints/campaign-ui-panel.md](blueprints/campaign-ui-panel.md) — a campaign panel the player
  opens, reads, uses and closes
- [blueprints/unique-lord.md](blueprints/unique-lord.md) — a named, unique legendary lord
- [blueprints/unique-hero.md](blueprints/unique-hero.md) — a named, unique hero with campaign-map
  actions
- [blueprints/pooled-resource.md](blueprints/pooled-resource.md) — a campaign resource, optionally
  shown to the player and consumed by other systems
- [blueprints/custom-unit.md](blueprints/custom-unit.md) — a new land unit the player fields
- [blueprints/building-chain.md](blueprints/building-chain.md) — a new building or building chain
- [blueprints/technology-tree.md](blueprints/technology-tree.md) — new technologies or a technology
  tree
- [blueprints/mission.md](blueprints/mission.md) — a campaign mission or mission chain
- [blueprints/character-skill-tree.md](blueprints/character-skill-tree.md) — a new skill tree, or a
  changed branch of one
- [blueprints/battle-ability.md](blueprints/battle-ability.md) — a new battle ability and how it
  reaches its carriers
- [blueprints/special-recruitment-pool.md](blueprints/special-recruitment-pool.md) — a faction's
  special recruitment button, panel and stock
- [blueprints/playable-faction-start.md](blueprints/playable-faction-start.md) — a faction the
  player can choose, and its campaign start

What the 66 records below can help build, feature by feature, is in
[`COVERAGE_MAP.md`](COVERAGE_MAP.md); the gaps that matter most are in
[`GAPS.md`](GAPS.md).

Where no Blueprint exists, a capability map would route the goal. Both current maps,
[hero](../capability-maps/hero.md) and [campaign panel](../capability-maps/campaign-panel.md), are
precursors of their Blueprints and are not maintained.

**The records below** are where each route was proven, with its failures. Open one for the detail of
a step.

**A narrow request whose capability is already explicit goes straight to its record below**, without
opening a Blueprint. A goal about one concern of a Blueprint feature that itself spans several
capabilities — how a unique hero is obtained, for example — starts at that Blueprint's row or group,
not at a single record.

## How to read a row

Each row gives **domain → capability → observable behaviour**, then status and the link. Retrieve by
*capability* and *observable behaviour*, not by a single broad word: "skill", "UI", "recruitment" or
"building" alone will match several unrelated owners, which is expected and is why those columns
exist.

Evidence status and authority state are independent axes
([`../workflow/shared/evidence-and-status.md`](../workflow/shared/evidence-and-status.md)). Status
below is the record's routing summary; the record itself holds per-component detail.

## Campaign systems

Rows are grouped: state and rewards, recruitment and grants, then the opening sequence, then movement
and diplomacy.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Post-battle target identity recovery | After a battle, script can tell which character subtypes fought and on which side, including after a manual battle reloads the campaign | `runtime_verified`; one `runtime_rejected` route; `active` | [post-battle-target-identity-from-pending-battle-cache](records/post-battle-target-identity-from-pending-battle-cache.md) |
| Script-owned count mirrored into a pooled resource | A pooled resource tracks a deduplicated script count exactly, and still matches after a reload | `runtime_verified`; `active` | [pooled-resource-truth-and-view-reconcile](records/pooled-resource-truth-and-view-reconcile.md) |
| Special recruitment pool registration and stock | A faction gains a special recruitment button, and pool entries are registered then incremented | `runtime_verified` (positive stock, model-vs-card separation); `runtime_rejected` (zero-stock hiding; repeated singular add **crashed**); `runtime_pending` (first award, save/load); `static_only` (removal); `active` | [faction-mercenary-pool-entry-registration-and-stock](records/faction-mercenary-pool-entry-registration-and-stock.md) |
| Mission objective that counts new recruitment | A mission reads 0/N although the unit is already owned, advances only on a genuinely new recruitment, and pays once | `runtime_verified`; `static_only` (many-mission extension); `active` | [true-recruitment-mission-objective](records/true-recruitment-mission-objective.md) |
| One-shot unit grant at campaign start | A new campaign gives fixed units to an existing army on the first tick, and reloading does not repeat it | `runtime_verified`; `active` | [first-tick-one-shot-unit-grant](records/first-tick-one-shot-unit-grant.md) |
| Entitlement check before granting paid content | Paid characters, units and pool entries are granted only to an owning player; on an entitled account nothing changes | `runtime_verified` (entitled path); `static_only` (refusal path); `active` | [paid-content-entitlement-gate](records/paid-content-entitlement-gate.md) |
| Native faction intro without presentation | A custom faction's native intro completes with no cutscene, camera pull or errors, and control returns | `runtime_verified` (one faction, with a third-party unlocker installed); `active` | [native-faction-intro-minimal-definition](records/native-faction-intro-minimal-definition.md) |
| Opening enemy force with an exact-force mission | An enemy army appears at campaign start and a native mission asks to defeat exactly that army | `runtime_verified` (one opening; ordering on one client language); `static_only` (reload, loss, multiplayer); `active` | [spawned-enemy-force-exact-force-mission](records/spawned-enemy-force-exact-force-mission.md) |
| Fixed two-node teleportation route | Portal icons appear at both ends after a choice, the player travels through the network, and the route survives a reload | `runtime_verified` (one route; also under a third-party campaign key); `active` | [two-node-teleportation-route](records/two-node-teleportation-route.md) |
| Keeping movement through a teleport | A specific character arrives with the same share of movement she had before travelling | `runtime_verified` (one traversal); `runtime_pending` (failed travel, other characters); `active` | [teleportation-movement-preservation](records/teleportation-movement-preservation.md) |
| Forced vassal with a confirming dilemma | A surviving target becomes the player's vassal, then a real dilemma acknowledges it without repeating anything | `runtime_verified` (one target, both continuation modes); `active` | [forced-vassal-with-narrative-confirmation](records/forced-vassal-with-narrative-confirmation.md) |
| Pre-contact diplomacy observability | Attitude reads 0 between factions that have not met, even after a write; the values appear once contact exists | `runtime_verified`; `runtime_pending` (magnitude); `active` | [pre-contact-diplomatic-attitude-observability](records/pre-contact-diplomatic-attitude-observability.md) |
| AI stance promotion as war support | Promoting an AI faction's stance toward an aggressor does not make it join the war | `runtime_rejected` (two automated runs); `active` negative knowledge | [ai-stance-promotion-does-not-recruit-allies](records/ai-stance-promotion-does-not-recruit-allies.md) |

## Characters

Lords and heroes are both characters; a broad "create a unique hero" goal starts at the Unique Hero
Blueprint above, and a broad "create a legendary lord" goal at the Unique Lord Blueprint; each
decomposes it into these capabilities and the ones nothing here covers. Sharing a row here does not
make an owner apply to both: see each record's applicability boundary. Rows are grouped
in order: identity and appearance, the skill tree, traits, then items.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Unique hero with map actions | A custom unique hero spawns with a fixed identity, embeds, and actually performs campaign-map hero actions | `runtime_verified` (two heroes); `static_only` (third hero, shared bridge); `runtime_pending` (wound/recovery); `active` | [unique-hero-foundation-and-map-actions](records/unique-hero-foundation-and-map-actions.md) |
| Campaign card and porthole image | A custom character shows its own image on the army-bar card and in the large porthole | `runtime_verified` (one character, portrait format v4); `static_only` (others); `active` | [character-card-portrait-by-art-set](records/character-card-portrait-by-art-set.md) |
| A vanilla lord's mount on a custom character | The mount skill is learned at the vanilla rank and the player can equip the mount; one form rides a larger copy | `runtime_verified` (four mounts; one size/mass change); `active` | [lord-mount-on-custom-subtype](records/lord-mount-on-custom-subtype.md) |
| Immortality presentation plus engine authority | A character is immortal in gameplay and the skill panel shows it, with no dead duplicate node | `runtime_verified` (one character); `active` | [character-immortality-ui-and-authority-layers](records/character-immortality-ui-and-authority-layers.md) |
| Skill-table database load closure | The game loads its database and enters campaign instead of crashing after character-skill tables change | `runtime_verified` (load only); `runtime_rejected` (static checks as load evidence); `active` | [character-skill-table-db-load-closure](records/character-skill-table-db-load-closure.md) |
| Faction-scoped skill-branch substitution | One faction's characters see a replaced skill-tree branch while other factions sharing the subtype keep the vanilla one | `runtime_verified` ×2; `runtime_rejected` (start-position character); `static_only` (other factions); `active`, with one `superseded` component | [faction-scoped-skill-node-substitution](records/faction-scoped-skill-node-substitution.md) |
| Skill-node prerequisites | A node stays locked until one parent, or any N of several parents, is learned | `runtime_verified` (later-tier row, any-N); `runtime_rejected` (first-tier node with a parent); `active` | [skill-node-prerequisite-links](records/skill-node-prerequisite-links.md) |
| Changing a released skill without breaking saves | A visible skill gives a different battle ability, and old saves still show it learned | `runtime_verified` (one skill; tooltip limitation); `runtime_rejected` (repointing the key); `active` | [replacing-a-visible-skills-ability-save-safely](records/replacing-a-visible-skills-ability-save-safely.md) |
| Native trait grant on one character | A specific character displays an exclusive native trait with its effects | `runtime_verified` (one character); `active` | [character-native-trait-grant](records/character-native-trait-grant.md) |
| Trait granted by researching a technology | Researching a character's exclusive technology gives her a visible named trait, which the technology tooltip also lists | `runtime_verified` (ten characters, observed on 9.0.1); `static_only` (army-scoped branch, ascension case); `active` | [technology-research-to-visible-character-trait](records/technology-research-to-visible-character-trait.md) |
| Trait level that follows a count | A visible multi-level trait rises and falls with a script-maintained count, without event-feed spam | `runtime_verified` (one character, general confirmation); `runtime_rejected` (invisible bundles); `active` | [count-driven-visible-trait-level](records/count-driven-visible-trait-level.md) |
| Item skill: tooltip line, grant, item tooltip | An item skill shows one item line, grants one item, and the item's tooltip separates prose, effects and ability | `runtime_verified` (grant, item tooltip, equipability outcome); `runtime_rejected` (visible display scope, incomplete banner rows); `static_only` (unseen-scope repair); `active` | [item-skill-display-grant-and-tooltip-layers](records/item-skill-display-grant-and-tooltip-layers.md) |
| Skill-driven item equipping | Allocating an item skill puts the item straight into the character's equipment slot | `runtime_verified` for the combined configuration (script fallback never isolated) and for one scripted grant on a hidden carrier node; `runtime_rejected` (grant without a node in the recipient's tree, visible reusable nodes); `runtime_pending` (legacy characters); `active` | [skill-to-ancillary-direct-equip](records/skill-to-ancillary-direct-equip.md) |

## Effects

Campaign-side delivery of effects: what grants them, at which scope, to whom. A mechanism that lives
entirely inside a battle is under **Battle** below. Rows are grouped by who receives the effect:
one army, then the whole faction.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Parent-army ability or attribute delivery | A hero (or other embedded agent) allocates a skill and units in its parent army gain a named unit ability or attribute in battle | `runtime_verified` (two branches, one target each); `static_only` (9.0.1 source check); `active` | [agent-skill-to-parent-army-ability-or-attribute](records/agent-skill-to-parent-army-ability-or-attribute.md) |
| Technology-granted conditional army attribute | After a technology is researched, a character's army has an attribute only while a health condition holds | `runtime_verified` (one army, one attribute); `runtime_pending` (leave/wound, stacking); `active` | [technology-carrier-skill-conditional-army-attribute](records/technology-carrier-skill-conditional-army-attribute.md) |
| Contact effect for an army's lords and heroes | Every lord and hero in one character's army applies a vanilla contact effect; ordinary units do not | `runtime_verified` (one phase, vanilla `characters` set); `static_only` (mod unit set); `active` | [army-characters-contact-phase-via-unit-set-wrapper](records/army-characters-contact-phase-via-unit-set-wrapper.md) |
| Swapping a land unit's built-in passive for a copy | One effect disables a vanilla passive and enables a modified copy for a unit set, delivered to an army by a bundle | `runtime_verified` (two passives, enemy set-piece armies); `static_only` (vanilla precedent); `active` | [unit-set-ability-swap-by-effect](records/unit-set-ability-swap-by-effect.md) |
| Building level gives every army a stat | Owning a building level gives every unit in every army of the faction more armour; higher tiers replace lower ones | `runtime_verified` (one building line); `static_only` (stage source); `active` | [building-level-factionwide-force-stat](records/building-level-factionwide-force-stat.md) |
| Count-driven faction-wide effect reconcile | A faction-wide effect value tracks how many qualifying buildings are owned, without accumulating | `runtime_verified` (0/1/2); `runtime_pending` (removal, save/load); `runtime_rejected` (direct data route, context-bound); `active` | [scripted-factionwide-effect-bundle-reconcile](records/scripted-factionwide-effect-bundle-reconcile.md) |
| Skill raises seduction budget and capacity | Allocating a skill raises the faction's unit-seduction budget and capacity | `runtime_verified` (one skill); `active` | [skill-seduction-budget-and-capacity](records/skill-seduction-budget-and-capacity.md) |
| One faction's autoresolve strength | One faction's autoresolved battles go better, with manual battles unchanged | `runtime_verified` (observed outcome, new campaign); `static_only` (old saves); `active` | [faction-scoped-autoresolve-strength](records/faction-scoped-autoresolve-strength.md) |

## Battle

Mechanisms that live inside a battle: abilities, their tooltips, and battle scripts.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Native gating of a passive ability | A passive turns itself on and off with a battle condition, and its tooltip shows that condition | `static_only` throughout (read from shipped game data); `active`, with one cross-record `superseded` component | [passive-ability-activation-gating](records/passive-ability-activation-gating.md) |
| Kill-charged passive feeding the Winds reserve | A unit's passive grows with its kills and adds to the army's Winds reserve every second | `runtime_verified` (one unit, before 9.0.1); `runtime_pending` (stacking); `static_only` (9.0.1 source check); `active` | [kill-charged-passive-winds-reserve](records/kill-charged-passive-winds-reserve.md) |
| Upgraded character abilities by cloning | A character has a stronger copy of a vanilla explosion, and a summon that starts on cooldown | `runtime_verified` (one character); `active` | [character-ability-clone-vortex-and-summon](records/character-ability-clone-vortex-and-summon.md) |
| Extra lines on an ability tooltip | An ability tooltip shows lines such as "resurrects models" from junction rows; multi-phase durations add up | `runtime_verified` (tooltip lines, phase sequence); `runtime_pending` (actual revival); `static_only` (vanilla pattern); `active` | [ability-tooltip-additional-effect-lines](records/ability-tooltip-additional-effect-lines.md) |
| Scripted milestone fires a friendly buff | A character's own kill tally crosses a repeating threshold and every friendly unit on the field is buffed, with no player input | `runtime_verified` (route and presentation); `runtime_rejected` (scripted army-ability call); `active` | [scripted-battle-milestone-friendly-buff](records/scripted-battle-milestone-friendly-buff.md) |
| Switchable ability that spends current Winds | While switched on, an ability spends the army's current Winds each second and switches itself off when they run out | `runtime_verified` (decisive runs on 9.0.1); `active` | [toggle-ability-with-scripted-winds-upkeep](records/toggle-ability-with-scripted-winds-upkeep.md) |
| Tracked trial on one designated unit | A caster marks one friendly unit; its kills and morale decide a battle-long reward or a penalty for the caster | `runtime_verified` (probe series and formal success path, on 9.0.1); failure path of the formal target unobserved; `active` | [battle-designated-unit-trial](records/battle-designated-unit-trial.md) |

## Buildings and units

Rows are grouped: primary settlement, secondary buildings, then units and recruitment side effects.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Custom primary settlement with a working tree | A mod-owned primary shows the full major/minor upgrade tree with its surplus requirement and upgrades normally | `runtime_verified`; `active` | [custom-primary-settlement-upgrade-tree](records/custom-primary-settlement-upgrade-tree.md) |
| How many secondary slots a settlement shows | A settlement shows the intended active and locked secondary slots per primary tier | `runtime_verified` (A/B in one settlement); `active` | [settlement-secondary-slot-count-layers](records/settlement-secondary-slot-count-layers.md) |
| Custom secondary building in the construction browser | A mod secondary chain appears as a candidate in the normal category browser | `runtime_verified` (A/B, one chain); `active` | [custom-secondary-building-in-browser](records/custom-secondary-building-in-browser.md) |
| Building chain entry and upgrade topology | A custom multi-level building chain appears, does not crash the campaign, and upgrades tier by tier | `runtime_verified` (landmark reuse by one sentinel); `active` | [multi-level-building-chain-entry-and-upgrade-edges](records/multi-level-building-chain-entry-and-upgrade-edges.md) |
| Custom unit into a settlement garrison | A custom battle unit is usable in Custom Battle and appears in a settlement garrison without becoming recruitable | `runtime_verified`; `active` | [custom-unit-to-settlement-garrison-delivery](records/custom-unit-to-settlement-garrison-delivery.md) |
| A unit permission leaking into other settlements | A mod garrison unit also appears in unrelated special settlements sharing the same primary; an isolated clone stops it | `runtime_verified`; `active` | [shared-special-primary-permission-leak](records/shared-special-primary-permission-leak.md) |
| Hidden inherited buildings still recruiting | Units keep appearing in recruitment from start-position buildings hidden from construction, until the exact instances are removed | `runtime_verified`; `active` | [hidden-inherited-buildings-still-recruit](records/hidden-inherited-buildings-still-recruit.md) |

## UI

Six unrelated capability families live here: getting **into** a panel and its **lifecycle**; numbers
or nodes on the **HUD**; what is **shown inside** a native panel; the **technology panel**; the
**campaign-select** front end; and **text and tooltips**. Read the capability column rather than the
domain name. Tooltips are split by what owns them: battle-ability tooltips are under **Battle**, item
tooltips under **Characters**, and script-set HUD tooltips here.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Mod HUD entry to retained panel lifecycle | A mod HUD button opens and closes a retained mod panel, with button state following actual visibility | `runtime_verified` (two targets; modal branch one target; re-validated on Update 9.0; open/close lifecycle logged on 9.0.1); `active` | [static-hud-entry-to-persistent-panel-lifecycle](records/static-hud-entry-to-persistent-panel-lifecycle.md) |
| Number badge on a HUD button | A small number on a mod HUD button shows a pooled-resource total and updates itself | `runtime_verified` (one badge); `runtime_pending` (spend, save/load, multiplayer); `static_only` (9.0.1 source check); `active` | [hud-button-numeric-badge](records/hud-button-numeric-badge.md) |
| Milestone nodes along a pooled resource | A row of nodes positioned by value changes state as the resource rises | `runtime_verified` (five nodes, one 0–100 resource); `active` | [pooled-resource-milestone-nodes](records/pooled-resource-milestone-nodes.md) |
| Hiding entries inside a native panel | Chosen inherited cards disappear from a native recruitment panel while mod cards stay visible | `runtime_verified` (first open; read-only pre/post-filter classification); `runtime_pending` (later lifecycle); `active` | [native-panel-card-hiding-by-exact-component-id](records/native-panel-card-hiding-by-exact-component-id.md) |
| Mod introduction card at campaign start | A mod-written introduction card appears after loading, through an existing event presentation, and dismisses natively | `runtime_verified` (one faction); `runtime_rejected` (private registration, cause not isolated); `static_only` (reload, links); `active` | [scripted-intro-event-card](records/scripted-intro-event-card.md) |
| Custom technology nodes that stay visible | A faction's custom technology nodes stay on their own tab instead of flashing once and vanishing | `runtime_verified` (visibility, axes, compact group); `static_only` (pixel offset); `active` | [technology-node-tab-junction-visibility](records/technology-node-tab-junction-visibility.md) |
| Campaign-select faction presentation | Campaign select shows a custom faction's description, effects and tooltips | `runtime_verified` **inside a third-party front-end context**; `active` | [frontend-campaign-select-faction-effects](records/frontend-campaign-select-faction-effects.md) |
| Campaign-select Lord Effect line | One custom Lord Effect line shows for a faction leader on campaign select, with no gameplay change | `runtime_verified` (one leader, third-party front end); `runtime_rejected` (hidden node in the shared set); `active` | [campaign-select-isolated-lord-effect](records/campaign-select-isolated-lord-effect.md) |
| Campaign-select card images | A faction's leader card shows its own image cleanly inside the frame | `runtime_verified` (faction card); `static_only` (race card geometry); `active` | [campaign-select-card-images](records/campaign-select-card-images.md) |
| Campaign-select starting-unit preview | Campaign select previews the real starting army, including units granted later by script | `runtime_verified` (one faction, through a third-party helper); `active` | [campaign-select-starting-unit-preview](records/campaign-select-starting-unit-preview.md) |
| Skill/technology text and icon presentation | Where skill and technology description text and icons come from — assembled and statically checked, never observed in game | `static_only` throughout; `active` | [skill-and-technology-presentation-candidate](records/skill-and-technology-presentation-candidate.md) |
| Script-set tooltip text that fails to render | A script tooltip shows distorted glyphs or a literal template tag instead of text | `runtime_rejected` ×3; `static_only` (literal-text repair); `active` negative knowledge | [script-tooltip-text-negative-routes](records/script-tooltip-text-negative-routes.md) |

## Localisation

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Text override precedence between packs | Duplicate localisation keys resolve by loc file path order, and mod loc files apply in every client language | `runtime_verified` (tested surfaces, between packs and inside one pack); `active` | [mod-loc-precedence-and-language-neutral-text](records/mod-loc-precedence-and-language-neutral-text.md) |

## Environment, scripting and tooling

Knowledge about the environment a mod is built and run in, rather than about a game mechanic.

| Capability | Observable behaviour | Status | Record |
|---|---|---|---|
| Rebasing a mod onto a game update | A mod broken by a game update loads and plays again after every packed table is realigned with the updated data | `runtime_verified` (one update; the mod also ran on the next hotfix without a rebase); `active` — real environment baselines | [game-update-compatibility-rebase](records/game-update-compatibility-rebase.md) |
| A scripting call that corrupts engine returns | After one plain-mode `string.find`, engine calls return function values and battle timers stop for the rest of the battle | `runtime_verified` (isolated by A/B); `static_only` (corroboration); `runtime_pending` (mechanism); `active` | [lua-plain-string-find-engine-corruption](records/lua-plain-string-find-engine-corruption.md) |
| Overriding a start position byte for byte | A mod pack carrying another provider's start position unchanged wins the path; a re-encoded copy crashes | `runtime_verified` (raw); `runtime_rejected` (RPFM 5.0.3 zero-edit re-encode); `active` | [raw-startpos-byte-override](records/raw-startpos-byte-override.md) |
| A known diagnostics false positive | RPFM 4.7.109 reports an invalid reference on unit historical descriptions that are actually fine | `static_only` (tool behaviour, rpfm_cli bundle 4.7.109 / binary 4.7.4; re-checked on Update 9.0 before 9.0.1); `active` | [rpfm-historical-description-false-positive](records/rpfm-historical-description-false-positive.md) |
| Campaign-entry failure caused by the build environment | Packs that would not enter a campaign loaded again after an idle pack-tool service was stopped | `runtime_workaround`; **`retired_source`** (no successor) | [pack-tool-service-resource-pressure](records/pack-tool-service-resource-pressure.md) |

Not yet migrated: the source library contains further audited knowledge that this prototype
deliberately did not migrate. See
[`../provenance/MIGRATION_MANIFEST.md`](../provenance/MIGRATION_MANIFEST.md).
