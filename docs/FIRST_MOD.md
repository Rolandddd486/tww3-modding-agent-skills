# Your first mod, from nothing

This page is for an agent setting up a project for someone who has never made a Total War:
WARHAMMER III mod, and for that person. After it, every wish goes through the normal workflow.

## 1. What the user installs once

- **Total War: WARHAMMER III**, through Steam.
- **RPFM** (Rusted PackFile Manager), the community pack tool:
  - The user downloads it themselves from its releases page (https://github.com/Frodo45127/rpfm/releases)
    and unpacks it anywhere. The folder contains `rpfm_cli.exe`.
  - The user starts `rpfm_ui.exe` once and lets it download its schemas. Alternatively, ask before you
    run the following command, since it downloads files:
    ```bash
    rpfm_cli --game warhammer_3 schemas update --schema-path <folder>
    ```
  - On Windows the schema lands at
    `%APPDATA%\FrodoWazEre\rpfm\config\schemas\schema_wh3.ron`.
- **Python 3.8 or newer**, for the kit's tools.

An agent never downloads tools or mods on its own; it tells the user what to get.

## 2. The project

```text
my_mod/
  tww3-kit/                 the kit (installed by install.py)
  tww3-knowledge/           this project's own knowledge and PROJECT.md
  tww3-project.json         settings for the builder
  source/                   everything that goes into the pack, at its path inside the pack
    db/<table>/<my_file>.tsv
    text/db/<my_file>.loc.tsv
    script/campaign/mod/<my_file>.lua
  build/                    built packs (not source)
```

`tww3-project.json`:

```json
{
  "pack_name": "my_mod",
  "rpfm_cli": "C:/tools/rpfm/rpfm_cli.exe",
  "schema": "C:/Users/<you>/AppData/Roaming/FrodoWazEre/rpfm/config/schemas/schema_wh3.ron",
  "game_data": "C:/Program Files (x86)/Steam/steamapps/common/Total War WARHAMMER III/data",
  "deps_cache": ""
}
```

- **`pack_name`**: lowercase letters, digits and underscores; it becomes `build/<pack_name>.pack`.
- **`game_data`**: find it with `python tww3-kit/tools/build_pack.py --find-game`.

## 3. Vanilla tables to copy from

Export the game's tables as TSV once, outside `source/`, and refresh them after a game update:

```bash
rpfm_cli --game warhammer_3 pack extract -p "<game_data>/db.pack" -t "<schema>" -F "db;<project>/vanilla"
```

Export the game's text too, to find the loc keys and names of what you copy (pick your language's
pack, for example `local_cn.pack` or `local_en.pack`):

```bash
rpfm_cli --game warhammer_3 pack extract -p "<game_data>/local_en.pack" -t "<schema>" -F "text;<project>/vanilla"
```

To see a table's key columns and what each column refers to, search the table's name in
`schema_wh3.ron`. Diagnostics also report every reference that does not resolve.

Every new table file starts as a copy of the matching vanilla TSV's two header lines:

- **Line 1**: the column names.
- **Line 2**: `#<table>;<version>;db/<table>/<my_file>`. The last part must name your own file.

Then come your rows, tab-separated. Loc files use the header `key	text	tooltip` and
`#Loc;1;text/db/<my_file>.loc`.

## 4. Diagnostics (recommended)

Generate the dependencies cache once; it reads the whole game and takes a few minutes:

```bash
rpfm_cli --game warhammer_3 dependencies generate --pak-path "<project>/build/deps.pak2" --game-path "<game folder>" --schema-path "<schema>"
```

Set `deps_cache` to that file. Regenerate it after every game update.

Fix every **Error**. Warnings do not stop a build. `NoReferenceTableNorColumnFoundNoPak` on a value
copied unchanged from a vanilla row is harmless: the table it refers to is not in `db.pack`.

## 5. Build and test

```bash
python tww3-kit/tools/build_pack.py --project . --diagnose
```

The builder:

- checks the source;
- builds `build/<pack_name>.pack`;
- checks that every file went in;
- reports diagnostics errors, which must be fixed before testing.

To test:

- copy the pack into the game's `data` folder, or add `--deploy` when the user allows it;
- enable it in the game launcher's mod list;
- start a new campaign.

A first build with one small change — for example a text override of a faction's name — proves the
whole chain before real work starts.

## 6. Then make a wish

Ask for what you want in game terms, for example:

- "Give my faction a unit of Daemonettes that fight better, recruitable from the barracks."
- "Make my lord's skill give his army 渐亡毒 attacks."
- "Add a building that raises income in its province."

The agent follows the kit: it builds with known routes, builds the pack and tells you what to check.
