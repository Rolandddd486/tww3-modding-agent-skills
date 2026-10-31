# Donor: where one vanilla playable faction appears

- **Donor identity**: the faction `wh3_main_sla_seducers_of_slaanesh` (led by N'Kari)
- **Observable role**: a faction the player can choose in both main campaigns
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, an exact-value search of every
  decodable table in the shipped `db.pack`, schema `5d841c5`

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Playable Faction Start](../blueprints/playable-faction-start.md) | Faction identity | `VERIFIED_REFERENCE` | none | one faction row, and 33 table/column pairs naming the faction |
| [Playable Faction Start](../blueprints/playable-faction-start.md) | Selectable on campaign select | `CANDIDATE_REFERENCE` | none | start-position faction rows mark it playable per campaign, but whether a mod's data change there reaches the shipped start position was not examined |
| [Playable Faction Start](../blueprints/playable-faction-start.md) | Leader card image | `VERIFIED_REFERENCE` | [campaign-select-card-images](../records/campaign-select-card-images.md) | each front-end leader row names a character image |
| [Playable Faction Start](../blueprints/playable-faction-start.md) | Description and faction effects | `VERIFIED_REFERENCE` | [frontend-campaign-select-faction-effects](../records/frontend-campaign-select-faction-effects.md) | two front-end leader rows naming the leader subtype, and one front-end faction row |
| [Playable Faction Start](../blueprints/playable-faction-start.md) | Paid content | `VERIFIED_REFERENCE` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) | one faction content-pack ownership row |

## Why structurally relevant

"Make this faction playable" often stops at one flag or one campaign-select entry. A vanilla playable
faction shows how many separate places name it: campaign data, front end, start-position input,
permissions, AI and presentation.

## Evidence actually inspected

- The key appears in 33 table/column pairs, among them `factions`, `frontend_factions`,
  `frontend_faction_leaders` (two rows, each naming the leader subtype and a character image path),
  `frontend_faction_groups_to_factions`, `start_pos_factions` (two rows), `faction_agent_permitted_subtypes`
  (19), `faction_ownership_content_pack_junctions`, custom loading screens, cinematic resources,
  technology and skill nodes keyed by faction, and AI construction values.
- `start_pos_factions` rows carry a campaign and a `playable` flag: this faction is playable in
  `wh3_main_combi` and `wh3_main_chaos`. Across the table, 109 of 560 Immortal Empires rows and 25 of
  265 Realm of Chaos rows are playable.
- The compiled start-position files themselves were not inspected in this round.

## What an agent should inspect

- The target faction's own footprint by the same search, and a playable faction of the same culture
  for comparison.
- How the start-position tables relate to the compiled start-position file, before editing either.

## What appears reusable

- The list of surfaces a playable faction touches.

## Tightly coupled to the vanilla feature

- The leader, its loading screens, videos and front-end group.

## Explicitly not authorized

- Assuming that setting a `playable` value in data makes a faction selectable: nothing here tests it,
  and the start-position owner shows that a re-encoded start position crashed
  ([raw-startpos-byte-override](../records/raw-startpos-byte-override.md) B).

## Mechanism candidates

- None beyond the inspected rows.

## Provenance

Exact-value search of the shipped 9.0.4 database tables. Nothing vanilla is reproduced beyond keys,
column names and counts.
