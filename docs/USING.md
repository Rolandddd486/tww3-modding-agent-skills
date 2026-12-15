# Using the TWW3 Modding Kit

## How a wish becomes a mod

| Step | Who | What happens |
|---|---|---|
| 1. Wish | you | say what you want in game terms |
| 2. Route | agent | a whole feature opens its [Blueprint](../knowledge/blueprints/README.md); one kind of thing opens its [pattern](../knowledge/patterns/README.md) |
| 3. Build | agent | writes the tables, text and scripts into `source/`, copying the game's own structures |
| 4. Pack | agent | `tools/build_pack.py` builds the pack, checks it and runs diagnostics |
| 5. Test | **you** | play, and report what you saw |
| 6. Learn | agent | anything new and reusable goes into your project's `tww3-knowledge/` |

## Things to ask

- "Make a unit like Daemonettes but tougher, recruitable from my barracks."
- "Add a three-level building that gives my armies more armour."
- "Add a technology tab with four technologies that cut upkeep and speed up recruitment."
- "Give my lord's army 渐亡毒 attacks through one of his skills."
- "Give my hero a passive that makes his army regenerate in battle."
- "Make a mission chain that ends with a hero joining me."
- "My new technology flashes and disappears — fix it."

The agent asks only what it cannot decide, such as which faction or which lord. For everything else
it picks a sensible default and tells you which one.

## Your test

The agent tells you how to reach the feature and what should and should not happen. Report what you
saw, step by step, including what did not happen. Add the game version and any other mods that were
enabled.

"It works" is enough when it works. When it does not, the detail lets the agent find the cause,
rather than guessing.

## Where things are kept

- `source/` — your mod, the only thing that goes into the pack.
- `tww3-knowledge/PROJECT.md` — your mod's facts and rules: prefix, id range, where the game is, and
  whether the agent may copy the pack into the game.
- `tww3-project.json` — the builder's settings.
- `tww3-knowledge/records/` — what this project learned, in the same format as the kit's records.
  Anything useful to everyone can go back into the kit: [CONTRIBUTING.md](../CONTRIBUTING.md).
- `tww3-kit/` — the kit itself. An update replaces it, so never edit it.

## What the agent will not do

- Say something works before you have seen it work.
- Invent table, column, key, event or UI names.
- Edit the game's files or vanilla rows, or name a table file `data__`.
- Download or copy other people's mods.
- Create checker scripts for single features. The game and RPFM's diagnostics are the checks.
