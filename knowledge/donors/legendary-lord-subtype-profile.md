# Donor: the legendary-lord subtype profile

- **Donor identity**: the `agent_subtypes` records of current legendary lords, for example
  `wh_main_emp_karl_franz`, `wh2_main_def_malekith`, `wh3_main_ksl_katarin`,
  `wh3_main_cth_miao_ying`, `wh3_dlc20_sla_azazel`
- **Observable role**: named, non-generated lords that exist once per campaign

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Unique Lord](../blueprints/unique-lord.md) | Campaign identity | `VERIFIED_REFERENCE` | none — the verified unique-character route is a hero route | five legendary-lord subtype records were read |
| [Unique Lord](../blueprints/unique-lord.md) | Recruitment category | `VERIFIED_REFERENCE` | none | all five use the `legendary_lords` category |
| [Unique Lord](../blueprints/unique-lord.md) | Faction availability | `CANDIDATE_REFERENCE` | none | the per-faction permission table exists, but these lords' rows in it were not read |
| [Unique Lord](../blueprints/unique-lord.md) | Recruitable legendary lord | `CANDIDATE_REFERENCE` | none | the subtypes are marked recruitable; how one enters the recruit pool was not closed |
| [Unique Hero](../blueprints/unique-hero.md) | Campaign identity | `CONTRAST_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) — the hero route | the inspected lords and the registered unique heroes differ in recruitment category, the `show_in_ui` flag and unique registration, so this profile is not a hero's |

## Why structurally relevant

These are the current vanilla definition of "a legendary lord", consistent across five lords spanning
all three games and a later DLC.

## Evidence actually inspected

- All five: not auto-generated, shown in UI, recruitable, recruitment category `legendary_lords`, can
  gain experience, loyalty indicator not applicable, counts towards the agent cap, no cap value.
- None of the five is registered in `unique_agents` (see
  [unique-agents-registry](unique-agents-registry.md)).
- Re-read on **9.0.4.0** (Steam build 25961564), 2026-10-31: the five profiles are unchanged, and
  each lord has per-faction permitted-subtype rows (3 to 12). For contrast, the 59 registered
  non-general unique heroes have no recruitment category, and 55 of them have `show_in_ui` false.
  128 subtypes use the `legendary_lords` category; one of them, a general, is a registered unique
  agent.
- The current subtype table has columns an older wiki guide does not list (`recruitable`,
  `can_equip_ancillaries`, `cost`, recruitment button icons among them).

## What an agent should inspect

- The chosen donor lord's subtype record, per-faction permission rows, node set, art sets and text —
  for the same role as the target (faction leader or not, caster or not).
- The current recruitment category list.

## What appears reusable

- The legendary-lord identity profile.

## Tightly coupled to the vanilla feature

- Each lord's start position, faction, skill tree and unlock scripting.

## Explicitly not authorized

- Treating this profile as a complete lord.

## Mechanism candidates

- **`MECHANISM CANDIDATE`**: the five inspected legendary lords are non-generated, recruitable
  subtypes in the `legendary_lords` category and are not registered as unique agents, unlike the
  library's verified hero route. Scope: those five records and the registry, on 9.0.1 and 9.0.4. It
  is **not** a rule for every legendary lord — one `legendary_lords` subtype is a registered unique
  agent, and lords outside the sample were not inspected. Worth closing because it decides which
  identity route a new lord should follow.

## Provenance

Current `agent_subtypes`, `unique_agents` and recruitment-category data.
