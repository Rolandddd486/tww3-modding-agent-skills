---
name: twwh3-mechanism-discovery
description: "Find out how one Total War: WARHAMMER III mechanism works when the kit cannot say: a part of a wish that no pattern, record or vanilla structure covers, or a feature that failed its in-game test for a reason nobody can explain. Investigates only that part — the game's own data and scripts first, then guides — and ends with a buildable route or one small test that decides between explanations. Not for new values of a route the kit already covers; build those directly."
---

# Find out how one mechanism works

Links in this Skill are relative to the folder that contains this file. You arrive here from
[twwh3-validated-path-reuse](../twwh3-validated-path-reuse/SKILL.md) for **one part** of a wish.
Everything else keeps its proven route.

## When a part is not covered

1. **Say what the player should see** for this part, in one line.
2. **Find vanilla doing the same or something close.**
   - Search the game's data for an object with that behaviour, then search for its key in every table
     ([new-object-from-vanilla](../../../knowledge/patterns/new-object-from-vanilla.md)).
   - Read the game's own scripts when the behaviour is scripted. They are in the game's script pack;
     extract them with RPFM.
3. **Separate what makes it work from what is specific to that vanilla object.**
   - Keep the definition, its junctions, its scope, its registration, its script and its text.
   - Leave out the vanilla faction's own keys and unrelated rows.
4. **Read focused guides** if vanilla leaves a step unclear. Use the
   [external evidence rules](../../shared/external-evidence-and-donors.md): a guide tells you where to
   look; only the game proves it.
5. **Build the smallest version that keeps every part step 3 found necessary**, and hand it to the
   user for an in-game test.

## When a test failed for no known reason

1. **Write down exactly what happened**, and what that rules out.
2. **Compare your rows with a working vanilla or project example**, column by column. Look for the
   missing junction, the wrong scope, the missing registration, the script that never ran, the text
   key that does not exist.
3. **Do not change several things at once.** If two explanations remain, make one small test that
   gives a different result for each, and ask the user to run it.
4. **When the cause is found**, fix it, rebuild, and have the user test again.

## Afterwards

- Write what you learned as a record in the project's `tww3-knowledge/records/`
  ([knowledge closure](../../shared/knowledge-closure.md)):
  - the route that works;
  - and, just as useful, the route that failed and what it does not prove.
- If it would help everyone, tell the user it is worth contributing to the kit.

## Do not

- Invent table, column, event, API or UI names. Find them in the game's data or scripts.
- Copy a vanilla object wholesale without knowing which parts matter, or strip parts before knowing
  they do not.
- Treat a tooltip, a visible button, a spawned object, a built pack or "no crash" as proof of the
  behaviour.
- Download or install other authors' mods. Inspect only what the user already has.
