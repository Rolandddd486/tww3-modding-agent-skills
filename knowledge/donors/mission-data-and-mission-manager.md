# Donor: vanilla mission data and the script mission manager

- **Donor identity**: the shipped `missions` table with its option and payload junctions, and the
  campaign library `script/_lib/lib_campaign_mission_manager.lua`
- **Observable role**: every database-defined mission, and the library the game's own scripts use to
  build missions in script
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, shipped database tables
  (schema `5d841c5`) and the shipped script pack

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Mission](../blueprints/mission.md) | Mission definition | `VERIFIED_REFERENCE` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) | 3350 mission rows with title, description, image, icon and category fields |
| [Mission](../blueprints/mission.md) | An objective that expresses the condition | `VERIFIED_REFERENCE` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [spawned-enemy-force-exact-force-mission](../records/spawned-enemy-force-exact-force-mission.md) | the mission type names the objective; options set its target and count |
| [Mission](../blueprints/mission.md) | Building the mission in script | `VERIFIED_REFERENCE` | none | the library defines construction, objectives, conditions, payloads, issuer and trigger functions |
| [Mission](../blueprints/mission.md) | A script-owned condition | `VERIFIED_REFERENCE` | [post-battle-target-identity…](../records/post-battle-target-identity-from-pending-battle-cache.md) | the library has a scripted-objective function |
| [Mission](../blueprints/mission.md) | Reward | `VERIFIED_REFERENCE` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) | payload rows by kind and outcome |
| [Mission](../blueprints/mission.md) | Failure, expiry and cancellation | `VERIFIED_REFERENCE` | none | failure payloads, a mission-length option, and failure and cancellation callbacks |
| [Mission](../blueprints/mission.md) | Objective and reward wording | `VERIFIED_REFERENCE` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) | an override-text option names a loc key |
| [Mission](../blueprints/mission.md) | Issuer | `VERIFIED_REFERENCE` | none | 19 issuers with icons |
| [Mission](../blueprints/mission.md) | Exactly once, across save and load | `CANDIDATE_REFERENCE` | none | the library has a trigger-from-savegame function; its behaviour was not read |

## Why structurally relevant

"Make a mission" is easy to reduce to a mission row with text. The shipped data and library show
that a mission is also its objective type and options, its payloads per outcome, how it is issued,
and what happens on failure.

## Evidence actually inspected

- `missions`: 3350 rows. `mission_type` names the objective: `SCRIPTED` 554,
  `FIGHT_SET_PIECE_BATTLE` 547, `ENGAGE_FORCE` 355, `ELIMINATE_CHARACTER_IN_BATTLE` 315,
  `CAPTURE_REGIONS` 292, … `RECRUIT_UNIT` 82, `RECRUIT_N_UNITS_FROM` 15, `OWN_N_UNITS` 24.
- `cdir_events_mission_option_junctions`: 9080 rows on 2641 missions (key, option, value, target).
  On the 15 `RECRUIT_N_UNITS_FROM` missions the options include a unit set or a single unit, a count,
  an infinite length, override text, and `VAR_OBJECTIVE_EXCLUDE_EXISTING` on nine.
- `cdir_events_mission_payloads`: 3710 rows on 2318 missions, each with a status (`SUCCESS` or
  `FAILURE`). Kinds: `TREASURY` 1039, `EFFECT_BUNDLE` 838, `ADD_ANCILLARY` 773,
  `FACTION_POOLED_RESOURCE_TRANSACTION` 591, `TEXT_DISPLAY` 335, `DIPLOMATIC_STANDING` 91,
  `GIVE_TRAIT` 19, `ADD_MERCENARY_TO_FACTION_POOL` 5, `SPAWN_AGENT` 2 and a few others.
- `mission_issuers`: 19 issuers with an icon path.
- `lib_campaign_mission_manager.lua` defines `mission_manager:new(faction, mission key, success,
  failure, cancellation, nearing-expiry callbacks)`, `add_new_objective`, `add_condition`,
  `add_payload`, `set_mission_issuer`, `add_new_scripted_objective`, `trigger`,
  `trigger_from_string` and `trigger_from_savegame`. 65 shipped script files call
  `mission_manager:new`.

## What an agent should inspect

- A vanilla mission of the same objective type: its row, options and payloads.
- For a script-built mission: a shipped script that builds one with the library, and the library
  function bodies.

## What appears reusable

- Objective-type plus option shape; per-outcome payloads; the library's construction steps.

## Tightly coupled to the vanilla feature

- Each mission's own targets, unit sets, text and reward values.

## Explicitly not authorized

- Assuming an objective type means what its name suggests: the recruitment owner's negative 1 shows
  `OWN_N_UNITS` completing at once.
- Assuming a payload kind works for a mod target because vanilla uses it; only the reward routes in
  the owners were observed.

## Mechanism candidates

- None beyond the inspected rows.

## Provenance

Shipped 9.0.4 mission tables and the shipped campaign script library. Function names and counts
only; no script body is reproduced.
