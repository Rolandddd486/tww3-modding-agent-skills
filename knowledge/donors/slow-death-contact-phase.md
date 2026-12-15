# Donor: Slow Death (渐亡毒), one contact state reached three ways

- **Donor identity**: the contact phase `wh2_dlc17_unit_contact_slow_death` (Chinese client: 渐亡毒)
  and the vanilla effects that deliver it
- **Observable role**: an on-hit poison — enemies a unit hits take damage over time
- **Inspected**: game Steam build 27229048 (version label not established), 2026-12-15, an exact-value
  search of every decodable table in the shipped `db.pack` with `rpfm_cli` (bundle 4.7.109, binary
  4.7.4) and schema `5d841c5`, plus the Chinese loc pack

## Uses

| Blueprint or pattern | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Unit payload delivery](../patterns/unit-payload-delivery.md) | A contact state for a unit set of an army | `VERIFIED_REFERENCE` | [army-characters-contact-phase…](../records/army-characters-contact-phase-via-unit-set-wrapper.md) — proves mod rows in this family for another phase | vanilla rows: a technology gives Slow Death to one faction's spider units through the unit-set phase family. These vanilla rows are the donor, not the proven mod route |
| [Unit payload delivery](../patterns/unit-payload-delivery.md) | A contact state on the bearer's own attacks | `VERIFIED_REFERENCE` | none | four weapon items give it to their bearer through the phase-record family |
| [Unit payload delivery](../patterns/unit-payload-delivery.md) | A contact state carried by ammunition | `VERIFIED_REFERENCE` | none | an effect swaps missile weapons for poison ammunition |
| [Battle Ability](../blueprints/battle-ability.md) | Payload | `VERIFIED_REFERENCE` | none | a vanilla on-hit state ready to be delivered, with no new phase needed |

## Why structurally relevant

"Give my army 渐亡毒" looks like a new mechanic, but the state already exists in vanilla. What
changes is only who receives it and through which junction. One state reached three ways shows that
the delivery route, not the state, is what an agent has to choose.

## Evidence actually inspected

- The phase: `effect_type negative`, `affects_enemies true`, duration 15 s, health change every 2 s,
  damage 44 per tick, one entity at a time. Its loc name shows a poison icon and 渐亡毒.
- **Phase-record family.** `wh2_dlc17_effect_character_stat_enable_slow_death_attacks` has one
  `effect_bonus_value_special_ability_phase_record_junctions` row (`active` → the phase). It is used
  by four weapon ancillaries at `character_to_character_own` and by one effect bundle.
- **Unit-set phase family**, used for two vanilla deliveries:
  - Spiders:
    - `wh3_dlc24_effect_force_stat_enable_slow_death_attacks_ostankya_spiders` has one
      `effect_bonus_value_unit_set_special_ability_phase_junctions` row (`active`). It points at a
      junction key of the same name.
    - That key, in `unit_set_special_ability_phase_junctions`, pairs the phase with the unit set
      `wh3_dlc24_ostankya_spiders`.
    - A faction technology carries the effect at `faction_to_force_own_unseen`.
  - Tomb scorpions: a second key, `tomb_scorpion_slow_death`, pairs the phase with a tomb-scorpion
    unit set. An improved-poison effect uses it.
- **Missile-weapon family.** `wh2_dlc17_effect_projectile_poison_slow_death` has 15
  `effect_bonus_value_missile_weapon_junctions` rows (`enable`). Separately, 12 projectiles carry the
  phase natively as `contact_stat_effect`.
- One item ability's phase imbues units with it: `imbue_contact` on
  `wh3_main_item_abilities_alchemists_elixir_of_venom`.

## What an agent should inspect

- The phase row, then its consumer rows by searching the phase key across the junction tables.
- For a whole army or a filtered set of units: the unit-set phase rows and the unit set they name.

## What appears reusable

- The phase itself, unchanged, as the payload of a mod-authored unit-set phase row
  ([the pattern](../patterns/unit-payload-delivery.md), worked example).

## Tightly coupled to the vanilla feature

- The spider and scorpion unit sets and the faction technology that carries the spider effect.

## Explicitly not authorized

- Treating these vanilla deliveries as proof that a mod delivery of the same phase works. The mod
  route is proven for one other contact phase, and Slow Death through it is a new target.

## Mechanism candidates

- **`MECHANISM CANDIDATE`**: on build 27229048 every phase delivered through the two effect phase
  families affects enemies — 143 of 143 junction rows (46 phase-record, 97 unit-set) — and 26 of them
  also affect allies. Scope:
  those two families on that build. A state on the unit itself is delivered another way (through a
  passive ability), and this observation does not say the families could not carry one.

## Provenance

Exact-value search of the shipped database tables and the Chinese loc pack on build 27229048. Keys,
column names, counts and small numeric values only; nothing vanilla is reproduced.
