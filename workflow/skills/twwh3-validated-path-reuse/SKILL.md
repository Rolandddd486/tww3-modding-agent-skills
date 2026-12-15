---
name: twwh3-validated-path-reuse
description: "Do Total War: WARHAMMER III modding work end to end from a plain request — a wish such as 'make a unit my faction recruits from its barracks', 'give my hero's army a poison', 'add a technology that cuts upkeep' or 'my new building does not show up'. Routes the request through the kit's Blueprints and patterns, builds it with proven routes and the game's own structures, builds the mod pack and hands the user a short in-game test. Use for creating or changing units, buildings, technologies, skills, abilities, items, traits, missions, characters, effects, UI or scripts in a WH3 mod, and for fixing a feature that does not work. Not for text-only edits."
---

# Do TWW3 modding work from a wish

Links in this Skill are relative to the folder that contains this file. The kit's library:
[`knowledge/INDEX.md`](../../../knowledge/INDEX.md), its
[Blueprints](../../../knowledge/blueprints/README.md) and its
[patterns](../../../knowledge/patterns/README.md).

The user says what they want; you build it. Ask only what you cannot decide yourself, stop only for
what would break the game, and let the user's in-game test be the judge.

## 0. Set up once per project

- **Read the project settings**: `tww3-knowledge/PROJECT.md` (the rules and facts) and
  `tww3-project.json` (what the builder needs). Fill in what you can find yourself:
  - the game folder: `python tww3-kit/tools/build_pack.py --find-game`;
  - the mod's existing files;
  - a pack name made from the project folder's name.

  Ask the user once for what you cannot find, usually where RPFM is installed. Write the answers into
  both files.
- **If the project has no mod yet**, create its layout and make a first build with one small change
  to prove the chain works: [docs/FIRST_MOD.md](../../../docs/FIRST_MOD.md).
- **Read the project's own knowledge**: `tww3-knowledge/INDEX.md`. Its records count as much as the
  kit's.

## 1. Understand the wish

- **Restate it in one line**, as what the player will see in game.
- **Questions**: ask only ones whose answer changes what you build and that have no sensible default
  — for example, which faction gets it. For everything else, choose a default and say what you chose.
- **If the wish builds on something already in the project**, such as an existing skill, read it there
  first. If those files are missing, ask for them.

## 2. Route it

- **A whole feature** — a unit, building, technology tree, mission, skill tree, ability, recruitment
  pool, playable faction, lord, hero, panel or resource — starts at its
  [Blueprint](../../../knowledge/blueprints/README.md). The Blueprint lists the parts a complete
  version needs; build all the ones the wish requires.
- **One kind of thing** — an effect, something given to units, a tree change, a script — goes to its
  [pattern](../../../knowledge/patterns/README.md). The pattern gives the route, its parameters and
  what breaks it; it links the records for detail.
- **How sure the route is**:

  | The kit says | Do this |
  |---|---|
  | a pattern or record covers it | build it that way. A new payload, unit, carrier or value is a parameter, not an unknown |
  | only a vanilla example (a donor, `DONOR_ONLY`) | copy that vanilla structure ([new-object-from-vanilla](../../../knowledge/patterns/new-object-from-vanilla.md)). Tell the user this part is a first use in this kit |
  | nothing, but vanilla does something similar | find that vanilla object, copy its structure, and build |
  | nothing, and nothing in vanilla is similar | use [twwh3-mechanism-discovery](../twwh3-mechanism-discovery/SKILL.md) for that one part |

## 3. Build it

- Put source files in the project's `source/` folder, which mirrors paths inside the pack:
  - `source/db/<table>/<your_file>.tsv` for tables;
  - `source/text/db/<your_file>.loc.tsv` for text;
  - `source/script/...` for scripts.
- Take table and column names from the game's own data: an RPFM TSV export, or the rows a pattern
  names. Never invent them.
- Use your prefix for new keys and your file names for tables. Never edit vanilla rows. Never name a
  table file `data__`.
- Respect every "What breaks it" row of the patterns you use. Nothing else blocks you.
- Write the text of everything the player sees. One loc file shows in every client language; a second
  language ships as its own patch pack
  ([mod-loc](../../../knowledge/records/mod-loc-precedence-and-language-neutral-text.md) C).

## 4. Check it

- Build the pack with `python tww3-kit/tools/build_pack.py --project .`. Add `--diagnose` when
  `deps_cache` is set.
  - Fix every diagnostics **Error** before handing the pack over; `InvalidReference` means a missing
    row or key.
  - Warnings do not block. `NoReferenceTableNorColumnFoundNoPak` on a value copied unchanged from a
    vanilla row is harmless: the table it points at is not in `db.pack`.
- Review what you changed: the git diff. If the project has no git, list the files before you change
  them, and suggest that the user start version control.

## 5. Hand it over

- **Deploying**: copy the pack into the game only if `PROJECT.md` allows it (`--deploy`). Otherwise
  tell the user where the pack is and to enable it in the launcher.
- **Give a short test**:
  - how to get to the feature;
  - what should happen;
  - what should not happen;
  - what to tell you if it does not.
- **Say plainly** that a built, checked pack is not yet a working feature: the user's test decides.

## 6. After the test

- **It works**: if the result is reusable knowledge — a new route or a new failure — write a short
  record in `tww3-knowledge/records/` ([knowledge closure](../../shared/knowledge-closure.md)).
  Otherwise just move on.
- **It fails, and you know why**: fix that cause and rebuild.
- **It fails, and you do not know why**: do not try variants at random. Use
  [twwh3-mechanism-discovery](../twwh3-mechanism-discovery/SKILL.md) for the part that failed.

## Rules that never bend

- Only the user's in-game observation proves that something works. A pack that builds, clean
  diagnostics or "no crash" prove only themselves.
- Never invent a table, column, key, event, API or UI path. Take it from the game's data, a pattern or
  a record, or say you need to look.
- Never create a feature-specific validator script ([validation model](../../shared/validation-model.md)).
- Never download, copy or install someone else's mod. Use only what the user has.
- Write only inside the project, plus the game's data folder when `PROJECT.md` allows deploying.
