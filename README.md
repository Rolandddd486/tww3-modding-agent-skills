# TWW3 Modding Kit

Make **Total War: WARHAMMER III** mods by saying what you want. Install the kit into Claude Code,
Codex or another coding agent, then ask in plain words — *"give my lord's army 渐亡毒 attacks"*,
*"add a building that raises income in its province"*, *"make a unit my faction recruits from its
barracks"*. The agent:

- builds the feature with routes that are known to work;
- builds the mod pack;
- tells you what to check in game.

[中文说明](README.zh-CN.md)

## What is inside

- **Two workflow Skills**:
  - one that turns a wish into a working mod
    ([`twwh3-validated-path-reuse`](workflow/skills/twwh3-validated-path-reuse/SKILL.md));
  - one for the rare part nothing covers, or a test that fails for no known reason
    ([`twwh3-mechanism-discovery`](workflow/skills/twwh3-mechanism-discovery/SKILL.md)).
- **Six general routes** ([patterns](knowledge/patterns/README.md)):
  - new objects from their vanilla twin;
  - effects from any building, technology, skill, trait, item or bundle;
  - abilities, attributes and on-hit states given to units;
  - skill and technology trees;
  - campaign scripts;
  - battle scripts.

  A different unit, payload or number is just a parameter.
- **12 feature Blueprints**, each listing what a complete feature needs:
  - unit, building, technology tree, mission;
  - skill tree, battle ability, recruitment pool;
  - playable faction, lord, hero, campaign panel, pooled resource.
- **66 records** of what was proven in game, including what failed, plus 19 vanilla examples worth
  copying ([index](knowledge/INDEX.md)).
- **Tools**:
  - [`install.py`](install.py) puts the kit into your mod project;
  - [`tools/build_pack.py`](tools/build_pack.py) builds the `.pack` with RPFM, checks it, runs
    diagnostics, and can copy it into the game.

## Start

1. **Install the kit into your mod folder** (Python 3.8+). An empty folder is fine for a new mod.
   ```bash
   git clone https://github.com/Rolandddd486/tww3-modding-agent-skills.git tww3-kit-source
   python tww3-kit-source/install.py --project "D:/mods/my_mod"
   ```
   In Claude Code you can install it as a plugin instead:
   `/plugin marketplace add Rolandddd486/tww3-modding-agent-skills`, then `/plugin install tww3-modding-kit@tww3-modding`.
   Every option is in [docs/INSTALL.md](docs/INSTALL.md).
2. **Open the folder in your agent and make a wish.** On the first request the agent sets the
   project up. It finds the game folder itself and asks where RPFM is, if it cannot find it. See
   [docs/FIRST_MOD.md](docs/FIRST_MOD.md).
3. **Test in game** what the agent tells you to check, and report what you saw.

More about working this way: [docs/USING.md](docs/USING.md).

## What you need

- **Total War: WARHAMMER III**.
- **[RPFM](https://github.com/Frodo45127/rpfm/releases)**, the community pack tool. Download it once;
  the agent will not download tools for you.
- **Python 3.8 or newer**.
- **A coding agent**:
  - Claude Code reads the skills and `CLAUDE.md`;
  - Codex and others read `AGENTS.md`.

## What the agent will and will not do

- **It builds** with known routes and the game's own structures. It uses its own keys and file names,
  and never edits the game's files or its vanilla rows.
- **It asks** only what it cannot decide, such as which faction should get something.
- **It stops** only for things known to crash the game or stop the feature working. Those are listed
  in each pattern and in [knowledge/GAPS.md](knowledge/GAPS.md).
- **It never claims** something works before you have seen it work in game.
- **It never** downloads or copies other people's mods.

## Repository layout

```text
workflow/skills/     the two Skills
workflow/shared/     the rules they follow: evidence, validation, recording what was learned
knowledge/           INDEX.md, patterns/ (6), blueprints/ (12), records/ (66), donors/ (19),
                     COVERAGE_MAP.md, GAPS.md
schemas/             the record format
tools/               build_pack.py
docs/                INSTALL.md, FIRST_MOD.md, USING.md, design-history/
install.py           installer, checker, uninstaller
.claude-plugin/      Claude Code plugin and marketplace manifests
.claude/skills/      the Skills, for agents working inside this repository
AGENTS.md            instructions for agents working inside this repository
CONTRIBUTING.md      how to add knowledge
```

## Where the knowledge comes from

The routes come from three sources:

- a released WH3 mod, whose every release passed its author's in-game test;
- that mod's records of single tests, including the failures;
- the game's own data, read on build 27229048.

Where only a vanilla example exists, the kit says so and the agent copies it.

## Status

A prototype, not yet released. Licensed under the [MIT License](LICENSE). The license covers this
kit only, not the game's own content, and not the mods you make with it.
