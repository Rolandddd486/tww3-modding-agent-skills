# TWW3 Modding Kit

Agent workflow skills and a knowledge library for **Total War: WARHAMMER III** modding. Install it
into Claude Code, Codex or another coding agent. When you ask for a feature, the agent:

- works out what a complete version of it needs;
- reuses mechanisms that were proven in the running game;
- shows you which vanilla structures to copy from;
- says plainly what nobody knows yet, and researches only that part.

[中文快速入门](README.zh-CN.md)

## What you get

- **Two workflow Skills.** [`twwh3-validated-path-reuse`](workflow/skills/twwh3-validated-path-reuse/SKILL.md)
  is the normal route for mechanic work. [`twwh3-mechanism-discovery`](workflow/skills/twwh3-mechanism-discovery/SKILL.md)
  closes a real unknown before anything is built.
- **66 mechanism records**, each bounded to what was actually observed, with its failed routes. See
  the [index](knowledge/INDEX.md).
- **A generalized pattern** for giving units any ability, attribute, on-hit state or stat through an
  effect, whatever the payload. It says which route is proven, at which scope, and what you may
  change. See [unit payload delivery](knowledge/patterns/unit-payload-delivery.md).
- **12 Composition Blueprints.** A Blueprint breaks a whole feature into the parts it needs and
  routes each part to a record, a vanilla example or "unknown". Blueprints exist for:
  - custom unit, building chain, technology tree, mission;
  - character skill tree, battle ability, special recruitment pool;
  - playable faction start, unique lord, unique hero;
  - campaign UI panel, pooled resource.

  See [the Blueprint list](knowledge/blueprints/README.md).
- **19 vanilla donor entries**: real game structures worth inspecting, with what is safe to
  generalise from them. See [donors](knowledge/donors/README.md).
- **Shared rules** for evidence, validation and recording what was learned:
  [`workflow/shared/`](workflow/shared/).
- **An installer**, [`install.py`](install.py), which puts the kit into your mod project and checks
  its own result.

## Quick start

**Claude Code, as a plugin.** Run inside a session. The first command adds this repository as a
plugin marketplace: use its GitHub `owner/repo`, its git URL, or a local folder path.

```text
/plugin marketplace add OWNER/REPO
/plugin install tww3-modding-kit@tww3-modding
```

**Any agent, into your mod project.** Use this for Claude Code, Codex or anything that reads
`AGENTS.md`.

```bash
git clone <this repository> tww3-kit-source
python tww3-kit-source/install.py --project "C:/path/to/your/mod"
```

The installer copies the kit to `<project>/tww3-kit/` and adds the two skills to `.claude/skills/`.
It writes a short instruction block into `AGENTS.md`, which `CLAUDE.md` imports. It also creates
`tww3-knowledge/` for your project's own records and a profile to fill in. Details and every other route are in
[docs/INSTALL.md](docs/INSTALL.md).

**Then just ask.** For example: *"Create a custom unit for my faction, recruitable from its
barracks."* The agent opens the [Custom Unit Blueprint](knowledge/blueprints/custom-unit.md) and
shows you:

- which parts are proven;
- which have only a vanilla example — here, recruitment from a building;
- what it will investigate before writing anything.

More examples are in [docs/USING.md](docs/USING.md).

## How it works

```text
your goal
  → Composition Blueprint (broad goal) or a single record (narrow goal)
  → proven mechanism records — reused within their stated limits
  → vanilla donor entries — what to inspect in the game's own data
  → UNKNOWN — discovery only for the parts nobody has closed
  → implementation in your mod project
  → structural checks (your pack tool, for example RPFM diagnostics)
  → your test in the running game — the only proof of behaviour
  → knowledge closure — what was learned goes into tww3-knowledge/
```

You keep one job the agent cannot do: **you run the game and say what you saw.** A build, a clean
diagnostics report or "it didn't crash" proves only itself. The agent reports two separate things:
whether the mechanism is reusable, and whether your target has passed in game.

## Requirements

- A coding agent:
  - Claude Code, for the plugin or the skills;
  - Codex, or another agent that reads `AGENTS.md`, for the instruction block.
- Python 3.8 or newer, only for `install.py`.
- For the modding itself: Total War: WARHAMMER III, and whatever pack tool you use (RPFM is the
  common one). The kit bundles no tools and requires no particular one. Your project's paths and
  tools go in `tww3-knowledge/PROJECT.md`.

## Repository layout

```text
workflow/skills/     the two Skills (canonical text)
workflow/shared/     rules both Skills follow: evidence, validation, knowledge closure, sources
knowledge/           INDEX.md, records/ (66), blueprints/ (12 + TEMPLATE.md), donors/ (19),
                     patterns/ (1), COVERAGE_MAP.md (what each record helps build),
                     GAPS.md (what is missing)
schemas/             the knowledge-record format and the reuse-decision record
capability-maps/     two early routing maps, kept for history
provenance/          where each record came from, and how it was rechecked
docs/                INSTALL.md, USING.md, design-history/ (how the kit was designed)
install.py           installer, checker and uninstaller
.claude-plugin/      Claude Code plugin and marketplace manifests
.claude/skills/      pointer skills, so Claude Code finds the Skills when you work inside this repo
AGENTS.md            instructions for agents working inside this repository
CONTRIBUTING.md      how to add or correct knowledge
```

## Evidence and limits

- Every record says what was observed, by whom, on which targets, and what it does **not** prove.
  `runtime_verified` covers the listed targets and contexts, nothing wider.
- The library comes from one mod project's work. Many original observations recorded no game
  version, and those records say `unknown`. Where a version is known it is Update 9.0 or 9.0.1. The
  vanilla donor entries were read on 9.0.1 and 9.0.4. Recheck against your game version before
  relying on a detail.
- No Blueprint is complete. The biggest gaps are listed in [knowledge/GAPS.md](knowledge/GAPS.md):
  - a mod unit recruited from a building;
  - what researching a technology does;
  - building and skill stat effects;
  - making a faction selectable.
- The kit does not build packs, launch the game or create validators. Agents following it never
  copy other authors' mods or the game's own files into your project.

## Contributing

Corrections and new knowledge are welcome. A record needs runtime evidence with a named producer,
and its limits stated. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Status

A prototype, not yet released. **No license has been chosen yet**, so no license file is included.
The design history is in [docs/design-history/](docs/design-history/).
