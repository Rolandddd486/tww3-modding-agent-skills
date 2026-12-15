# Donor: Daemonettes — where one vanilla land unit appears

- **Donor identity**: the main unit and land unit `wh3_main_sla_inf_daemonette_0`
- **Observable role**: an ordinary recruitable infantry unit of one culture, also reachable through
  several other campaign surfaces
- **Inspected**: game **9.0.4.0** (Steam build 25961564), 2026-10-31, an exact-value search of every
  decodable table in the shipped `db.pack` (1598 of 1603 tables decode with schema `5d841c5`), plus
  the English loc pack and the UI pack file list

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Custom Unit](../blueprints/custom-unit.md) | Unit identity closure | `VERIFIED_REFERENCE` | [custom-unit-to-settlement-garrison-delivery](../records/custom-unit-to-settlement-garrison-delivery.md) | one main unit, one land unit and one variant row, keyed alike |
| [Custom Unit](../blueprints/custom-unit.md) | Battle entity, weapons and stats | `VERIFIED_REFERENCE` | none | the land unit names its man entity, weapon, armour and category |
| [Custom Unit](../blueprints/custom-unit.md) | Unit card and UI images | `VERIFIED_REFERENCE` | none | the variant's card value names images that exist in four UI folders |
| [Custom Unit](../blueprints/custom-unit.md) | Name and descriptions | `VERIFIED_REFERENCE` | [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) for text resolution | the loc keys that name and describe the unit were found |
| [Custom Unit](../blueprints/custom-unit.md) | Campaign military eligibility | `VERIFIED_REFERENCE` | [custom-unit-to-settlement-garrison-delivery](../records/custom-unit-to-settlement-garrison-delivery.md) for the garrison route | seven military-group permission rows |
| [Custom Unit](../blueprints/custom-unit.md) | Recruitment from a building | `VERIFIED_REFERENCE` | none | 36 building-level rows name the unit |
| [Building Chain](../blueprints/building-chain.md) | Unit recruitment | `VERIFIED_REFERENCE` | none | 36 building-level rows name the unit |
| [Custom Unit](../blueprints/custom-unit.md) | Cost, upkeep, recruitment time and cap | `VERIFIED_REFERENCE` | none | the main unit row carries them |
| [Custom Unit](../blueprints/custom-unit.md) | Recruitment locked or unlocked by an effect | `VERIFIED_REFERENCE` | none | a per-unit `recruitment_disabled` effect exists |
| [Custom Unit](../blueprints/custom-unit.md) | Custom Battle availability | `VERIFIED_REFERENCE` | [custom-unit-to-settlement-garrison-delivery](../records/custom-unit-to-settlement-garrison-delivery.md) | three faction rows in the Custom Battle permission table |
| [Custom Unit](../blueprints/custom-unit.md) | Paid-content dependency | `VERIFIED_REFERENCE` | [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) | two content-pack ownership rows |
| [Custom Unit](../blueprints/custom-unit.md) | Intrinsic abilities | `VERIFIED_REFERENCE` | [custom-unit-to-settlement-garrison-delivery](../records/custom-unit-to-settlement-garrison-delivery.md) | two passives on the land unit, culture `*` |
| [Battle Ability](../blueprints/battle-ability.md) | Intrinsic on a unit | `VERIFIED_REFERENCE` | [custom-unit-to-settlement-garrison-delivery](../records/custom-unit-to-settlement-garrison-delivery.md) | two passives on the land unit, culture `*` |
| [Custom Unit](../blueprints/custom-unit.md) | AI use | `CANDIDATE_REFERENCE` | none | one military-generator quality row; its role was not examined |

## Why structurally relevant

Community guidance for a new unit is to start from a comparable vanilla unit and search for its key.
This entry is that search for one unit, so an agent can see how many separate surfaces one ordinary
unit touches before deciding which ones its own goal needs.

## Evidence actually inspected

- The key appears in 41 table/column pairs. Identity: `main_units` (unit, land unit),
  `land_units`, `unit_variants` (name, unit, card, variant) and `variants`.
- `main_units` carries recruitment cost 750, upkeep 200, create time 1, campaign cap −1, caste, tier,
  UI unit group, porthole camera, voice-over fields and a naval transport.
- `land_units` names the man entity, primary melee weapon, armour, category and class, and the short
  and long description text keys.
- `unit_variants.unit_card` equals the key; images with that name exist under `ui/units/icons/`,
  `ui/units/infopics/` and the daemonic progression icon folder. The image under
  `ui/units/minspec_portholes/` is named after the **main unit key**, not the card: the vanilla
  summoned Daemonettes reuse this card but ship their own porthole under their own key, and RPFM
  diagnostics expect `ui/units/minspec_portholes/<unit>.png`.
- English loc carries `land_units_onscreen_name_<key>` and `land_units_concealed_name_<key>`.
- `units_to_groupings_military_permissions`: seven military groups — the culture's own, the daemon
  culture's, and several characters' and factions' groups.
- `building_units_allowed`: 36 rows across settlement, barracks and other levels of several cultures;
  the table also has faction, condition and enabled columns.
- `units_custom_battle_permissions`: three factions, one marked campaign exclusive.
- `main_unit_ownership_content_pack_junctions`: two content packs.
- `effect_bonus_value_unit_record_junctions`: a `recruitment_disabled` effect named after the unit,
  a shared one for daemon-prince units, and a province mercenary capacity effect.
- `land_units_to_unit_abilites_junctions`: two passives with culture `*`.
- Also present: allied recruitment, mercenary unit groups, armed citizenry, rebellion units, set-piece
  battle armies, attrition immunity, unit sets, loading-screen quotes, UI bullet-point overrides.

## What an agent should inspect

- Search the donor unit's key across all tables, then decide per surface whether the goal needs it.
- Read the main unit, land unit and variant rows before writing a new identity.
- For campaign use, read the military-group permission rows and the building rows together.

## What appears reusable

- The identity row set and the separate UI image folders.

## Tightly coupled to the vanilla feature

- The daemon-prince, character and faction military groups, the rebellion and set-piece rows, and
  the culture's own building levels.

## Not shown by this donor

- Treating the 41 surfaces as a recipe. Most are optional for a new unit, and which ones a goal needs
  is the Blueprint's question.
- Inferring a recruitment rule from the co-occurrence below.

## Mechanism candidates

- **`MECHANISM CANDIDATE`**: on 9.0.4, of 2802 main units, 804 have `building_units_allowed` rows and
  803 of those also have `units_to_groupings_military_permissions` rows; the exception is a prologue
  unit. Scope: those two tables in that version. Whether the engine needs both to make a unit
  recruitable from a building was not tested.
- **`MECHANISM CANDIDATE`**: on 9.0.4, 177 main units have no `unit_variants` row. Scope: that table
  and that version; how those units are drawn was not examined.

## Provenance

Exact-value search of the shipped 9.0.4 database tables; English loc pack; UI pack file list.
Nothing vanilla is reproduced beyond keys, column names and counts.
