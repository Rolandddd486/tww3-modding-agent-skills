# Pattern: campaign scripts that run once, keep their state and survive reloading

> Established pattern. How a mod's campaign script grants, tracks and shows things reliably. Every API
> named here appears in a linked record that passed in game.

## Where scripts live

| Script kind | Path inside the pack |
|---|---|
| campaign | `script/campaign/mod/<your_file>.lua` |
| campaign-select screen | `script/frontend/mod/<your_file>.lua` — a campaign script cannot reach this screen ([record](../records/campaign-select-starting-unit-preview.md)) |
| battle | `script/battle/mod/<your_file>.lua` — see [battle-script-routines](battle-script-routines.md) |

Give each file your prefix.

## The five rules

1. **One-shot actions keep a saved guard written only after the action succeeded.**
   - Restore the guard on load, so a reload does not repeat the action.
   - A guard written on an error path turns a failure into a permanent "already done"
     ([first-tick grant](../records/first-tick-one-shot-unit-grant.md)).
2. **State that must persist is reconciled, not accumulated.**
   - Keep the truth in your saved state.
   - On the first tick, on load, at turn start and on the event that changes it, compute the wanted
     result and apply only the difference: remove the old bundle then apply one, or add
     `target − live` to a pooled resource.

   Records:
   - [pooled resource](../records/pooled-resource-truth-and-view-reconcile.md);
   - [bundle reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md);
   - [technology → trait](../records/technology-research-to-visible-character-trait.md);
   - [trait level](../records/count-driven-visible-trait-level.md);
   - [autoresolve](../records/faction-scoped-autoresolve-strength.md).
3. **Anything the player must see goes through the intervention queue**, after the loading screen
   and the intro. That covers a mission popup, a message card or a dilemma.
   - Use `trigger_transient_intervention`; a mission that must follow the intro waits for the
     intro's finished event.
   - Issued too early, the mission exists but no popup shows
     ([opening mission](../records/spawned-enemy-force-exact-force-mission.md),
     [intro card](../records/scripted-intro-event-card.md)).
4. **Deferred work uses several idempotent triggers**: turn start, load and the event itself.
   - A single same-turn deferred callback was scheduled and never ran
     ([vassal](../records/forced-vassal-with-narrative-confirmation.md)).
   - State held only in script tables is lost when a manually fought battle reloads the campaign.
     After a battle, read the campaign manager's own saved pending-battle cache
     ([post-battle](../records/post-battle-target-identity-from-pending-battle-cache.md)).
5. **Identify a specific character by its persistent family-member id**, not by subtype, which
   other characters may share ([native trait](../records/character-native-trait-grant.md)).

## Calls proven in game

| To… | Call | Record |
|---|---|---|
| give units to an army | `cm:grant_units_to_character_by_position_from_faction` | [first-tick grant](../records/first-tick-one-shot-unit-grant.md) |
| add or remove a trait, or set its level | `cm:force_add_trait`, `cm:force_remove_trait`, `cm:force_add_trait_to_character_details` | [trait level](../records/count-driven-visible-trait-level.md), [native trait](../records/character-native-trait-grant.md) |
| give a skill without points | `cm:add_skill(character, skill, true, true)` — the skill needs a node in the character's own tree | [carrier](../records/technology-carrier-skill-conditional-army-attribute.md) |
| make a character immortal | `cm:set_character_immortality` | [immortality](../records/character-immortality-ui-and-authority-layers.md) |
| create a unique hero | `cm:spawn_unique_agent…`, through one creation function | [unique hero](../records/unique-hero-foundation-and-map-actions.md) |
| fill a special recruitment pool | `cm:add_unit_to_faction_mercenary_pool` once per unit, then `cm:add_units_to_faction_mercenary_pool` | [pool](../records/faction-mercenary-pool-entry-registration-and-stock.md) |
| issue a mission and pay on success | `cm:trigger_mission`, then a `MissionSucceeded` listener | [recruitment mission](../records/true-recruitment-mission-objective.md) |
| make a vassal | `cm:force_diplomacy`, `cm:force_make_vassal`, then check the player's vassal list | [vassal](../records/forced-vassal-with-narrative-confirmation.md) |
| apply a computed bundle | `create_new_custom_effect_bundle`, `add_effect`, `apply_custom_effect_bundle_to_faction` | [bundle reconcile](../records/scripted-factionwide-effect-bundle-reconcile.md) |
| change a pooled resource | `cm:faction_add_pooled_resource` | [pooled resource](../records/pooled-resource-truth-and-view-reconcile.md) |
| show a message card | `show_message_event`, inside the intervention queue | [intro card](../records/scripted-intro-event-card.md) |
| open a teleport route | `cm:teleportation_network_open_node`, for both ends | [route](../records/two-node-teleportation-route.md) |
| check a technology | `faction:has_technology(key)` | [carrier](../records/technology-carrier-skill-conditional-army-attribute.md) |
| tell which campaign is running | `cm:model():campaign_name_key()`, not `cm:get_campaign_name()` | [route](../records/two-node-teleportation-route.md) |

Before granting a paid DLC's characters or units, check that the player owns it
([paid content](../records/paid-content-entitlement-gate.md)).

## What breaks it

| Mistake | What happens | Evidence |
|---|---|---|
| `string.find(s, p, init, true)` anywhere in a script | later engine calls return functions and battle timers stop, silently | [record](../records/lua-plain-string-find-engine-corruption.md) |
| Calling the singular pool add again for an entry that exists | crash to desktop | [pool](../records/faction-mercenary-pool-entry-registration-and-stock.md) F |
| Walking a live native panel recursively from the UI root | native crash | [card hiding](../records/native-panel-card-hiding-by-exact-component-id.md) negative 1 |
| Re-adding a full value every turn | it accumulates | rule 2 |
| A popup issued on the first turn start | no popup | rule 3 |
