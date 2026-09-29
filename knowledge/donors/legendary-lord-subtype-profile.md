# Donor: the legendary-lord subtype profile

- **Donor identity**: the `agent_subtypes` records of current legendary lords, for example
  `wh_main_emp_karl_franz`, `wh2_main_def_malekith`, `wh3_main_ksl_katarin`,
  `wh3_main_cth_miao_ying`, `wh3_dlc20_sla_azazel`
- **Donor status**: `inspected`
- **Observable role**: named, non-generated lords that exist once per campaign
- **Relevant Blueprints**: [Unique Lord](../blueprints/unique-lord.md)
- **Capability demonstrated**: **campaign identity** of a legendary lord

## Why structurally relevant

These are the current vanilla definition of "a legendary lord". The shape is consistent across five
lords spanning all three games and a later DLC.

## Evidence actually inspected

- All five: not auto-generated, shown in UI, recruitable, recruitment category `legendary_lords`,
  can gain experience, loyalty indicator not applicable, counts towards the agent cap, no cap value.
- **None** of the five is registered in `unique_agents`: that registry holds 63 records, of which 4
  are lords (see [unique-agents-registry](unique-agents-registry.md)).
- The current subtype table has columns an older wiki guide does not list (`recruitable`,
  `can_equip_ancillaries`, `cost`, recruitment button icons among them).

## What an agent should inspect

- The chosen donor lord's subtype record, its permitted-subtype rows per faction, its node set, art
  sets and text — for the same role as the target (faction leader or not, caster or not).
- The current recruitment category list for where a new lord would be sorted.

## What appears reusable

- The legendary-lord identity profile: unique, non-generated, sorted as a legendary lord.

## Tightly coupled to the vanilla feature

- Each lord's start position, faction, skill tree and unlock scripting.

## Related mechanism owners

- [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) —
  the verified **hero** route through `unique_agents`; the evidence here shows lords are usually not
  defined that way
- [character-card-portrait-by-art-set](../records/character-card-portrait-by-art-set.md)

## Explicitly not authorized

- Treating this profile as a complete lord: it is one capability.
- Treating the unique-hero route as the lord route.

## Provenance

Current `agent_subtypes`, `unique_agents` and recruitment category data.
