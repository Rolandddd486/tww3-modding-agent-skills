# Knowledge gaps

> Only gaps that can stop a feature working, or crash the game. Untested details that cannot break
> anything — AI behaviour, multiplayer, how something looks — are deliberately not tracked. Updated
> 2026-12-15.

## Open

| Gap | What fails | What to do meanwhile |
|---|---|---|
| **Making a faction selectable, and changing its start position** | the faction cannot be chosen, or its start does not change. The only covered route reuses another provider's start position byte for byte; a re-encoded start position crashed | use an existing unlocker or start-position mod the user already has ([playable-faction-start](blueprints/playable-faction-start.md)) |
| **An item granted by a technology** | a community report says the item showed in the UI but never reached the item pool | grant the item by script on research ([campaign-script-lifecycle](patterns/campaign-script-lifecycle.md)) and test it |
| **A pooled resource as a recruitment cost** | no vanilla unit pays a pooled resource to recruit through the cost table, so that route may do nothing ([Ogre donor](donors/ogre-meat-unit-upkeep-cost.md)) | upkeep costs work; for recruitment, follow a scripted route and test it |
| **A projectile spell on a unit with no casting animation** | the spell casts nothing (guide G5) | copy a vanilla projectile spell from a unit that already casts one |
| **Removing an entry from a special recruitment pool** | no route is known; a zero stock still shows the card | design the pool so entries are never withdrawn |

## Closed on 2026-12-15

The originating mod's released data proves these routes. Each release passed its owner's in-game
test, so the routes moved into the patterns:

| Former gap | Now covered by | Released-mod evidence |
|---|---|---|
| A mod unit recruited from a building | [Custom Unit](blueprints/custom-unit.md), [new-object-from-vanilla](patterns/new-object-from-vanilla.md) | 68 building recruitment rows, 28 military-group permission rows |
| What researching a technology does | [effect-delivery](patterns/effect-delivery.md), [node-trees](patterns/node-trees.md) | 110 technology effect rows; node links, building gates, tabs and groups |
| Building effects at the usual scopes | [effect-delivery](patterns/effect-delivery.md) | 934 building effect rows over region, province, faction and building scopes |
| Skill stat effects, and a lord's effects on his own army | [effect-delivery](patterns/effect-delivery.md), [unit-payload-delivery](patterns/unit-payload-delivery.md) | 1,376 skill rows at the character's own scope, 147 at `general_to_force_own` |
| Two contact states on one unit | [unit-payload-delivery](patterns/unit-payload-delivery.md) | the user's own runtime knowledge |
