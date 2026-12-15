# Pattern: battle scripts that watch units and fire abilities

> Established pattern. How a mod's battle script finds a unit, keeps watching it for the whole battle,
> and acts: firing an ability, spending Winds, or showing a status. Every call named here appears in a
> linked record that passed in game, in single-player battles of the player's own army.

## The structure

1. **Bind once, in the deployed phase.** Enumerate the player's army, match the unit you need by an
   exact key table, and cache its script unit. Enumerating inside a timer tick was part of two failed
   runs ([milestone](../records/scripted-battle-milestone-friendly-buff.md)).
2. **Poll with a repeating timer.**
   - Both the native repeating timer and the timer manager's repeating callback run for the whole
     battle.
   - Keep each tick small, type-check every value the engine returns, and count time in ticks.
3. **Read what you need**:
   - the unit's kill count: `unit:number_of_enemies_killed()`;
   - routing and shattering: `is_routing()`, `is_shattered()`;
   - an ability's on/off state: `common.get_context_value("CcoBattleUnit", tostring(unique_ui_id), "BattleAbilityList.At(i).IsActive")`;
   - a status on a unit, from its `ActiveEffectList` phase keys.

   Records: [toggle](../records/toggle-ability-with-scripted-winds-upkeep.md),
   [trial](../records/battle-designated-unit-trial.md).
4. **Act**:

   | To… | Call | Record |
   |---|---|---|
   | fire a hidden ability the character owns | perform it through the unit controller, then release control 500 ms later | [milestone](../records/scripted-battle-milestone-friendly-buff.md) |
   | switch an ability off | `disable_special_ability(key, true)`, then `(key, false)` 300 ms later | [toggle](../records/toggle-ability-with-scripted-winds-upkeep.md), [trial](../records/battle-designated-unit-trial.md) |
   | restore an ability's uses | `reset_ability_number_of_uses(key)`, then release control | [trial](../records/battle-designated-unit-trial.md) |
   | spend current Winds | `battle_army:modify_winds_of_magic_current(-n, true)`, whole points only | [toggle](../records/toggle-ability-with-scripted-winds-upkeep.md) |
   | mark a unit | `script_unit:add_ping_icon`, `remove_ping_icon` | [trial](../records/battle-designated-unit-trial.md) |
5. **Keep state per battle.** Thresholds that fire once each, using a fired and pending flag, and
   schedules that reset when switched off.

The ability a script fires is an ordinary ability that the character owns through an effect
([unit-payload-delivery](unit-payload-delivery.md)). Keep it hidden on the bar, not hidden in the
database, when its status must show on unit cards.

## What breaks it

| Mistake | What happens | Evidence |
|---|---|---|
| `string.find(s, p, init, true)` anywhere | engine calls return functions and every timer stops, with no error | [record](../records/lua-plain-string-find-engine-corruption.md) |
| An army ability fired from script without a position | nothing happens | [milestone](../records/scripted-battle-milestone-friendly-buff.md) negative 1 |
| A one-way kill gate used for a repeating trigger | it fires once, ever | [milestone](../records/scripted-battle-milestone-friendly-buff.md) negative 3 |
| A toggle left on at zero Winds | its payload runs for free | [toggle](../records/toggle-ability-with-scripted-winds-upkeep.md) negative 4 |
| Spending Winds through a phase field | it moves the reserve, not current Winds | [toggle](../records/toggle-ability-with-scripted-winds-upkeep.md) negative 1 |
| A status shown from a passive | it never reaches the unit card | [trial](../records/battle-designated-unit-trial.md) negative 1 |
| `disable_special_ability(true)` used as a lock | it hides the button instead | [trial](../records/battle-designated-unit-trial.md) negative 2 |

The Lua console works only on the campaign map, not in battle. A battle script must run on its own,
or be prepared from the campaign.
