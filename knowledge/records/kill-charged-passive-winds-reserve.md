# A kill-charged passive that adds to the army's Winds reserve

- **id**: `kill-charged-passive-winds-reserve`
- **Observable behaviour**: a unit gains a passive whose strength grows with its own kills up to a
  maximum and never decays during the battle; at each strength it adds to the army's Winds of Magic
  reserve every second.
- **Authority state**: `active`

## Components

### A. Culture-filtered delivery, kill-scaled intensity, reserve per second

- **status**: `runtime_verified`
- **verified targets**: one land unit type, delivered only inside armies of one culture; two
  batteries present, one of which scored kills
- **observation**: the passive was listed on both batteries; its intensity read back as kills divided
  by the maximum (0.02 → 0.10 → 0.20 at 8 → 30 → 65 kills), it was active from the first kill, and it
  added to the reserve every second, scaled by intensity, until the battle ended. The reserve never
  exceeded the battle's starting reserve. Producer: human tester, with a battle log.
- **validation date**: 2026-09-25
- **baseline**: game **Update 9.0** — the land-unit ability junction's culture column was used as it
  exists in that update. The observation's log predates the 9.0.1 hotfix, so it was made on the
  earlier build.

### B. Two carriers stacking

- **status**: `runtime_pending`
- **observation**: not observed; the second battery scored no kills.

### C. Source check on the current build

- **status**: `static_only`
- **observation**: on the current build the land-unit ability junction still carries the culture
  column, and the table decodes with the schema in use. Not observed at runtime on this build.
- **validation date**: 2026-09-28
- **baseline**: game 9.0.1.0 (Steam build 25546563); tool `rpfm_cli` from the bundle published as
  4.7.109 (the binary reports 4.7.4), schema 5d841c5.

## Causal chain

```text
[runtime] land_units_to_unit_abilites_junctions row with the CULTURE column set:
          the passive reaches that land unit only inside an army of that culture
[static]  a field-for-field clone of a vanilla kill-scaled passive:
          special_ability_intensity_settings (intensity_source kills_made,
          linear multiplier, a maximum, no decay) + intensity_based_activation
[runtime] intensity = kills / maximum, active from the first kill
[runtime] the self phase's mana_max_depletion_mod adds to the army's RESERVE per
          second, scaled by intensity
[runtime] the reserve is capped at the battle's starting reserve
```

## Mandatory companions

- The culture column on the land-unit ability junction, if delivery must stay within one culture.
- Intensity-based activation, or the passive does not switch on with the first kill.

## Parameterizable dimensions

- The land unit, the culture, the maximum kill count, and the per-second amount.

## Applicability boundary

- One unit type in one culture, single-player battle.

## Not shown by this evidence (does not block reuse)

- Stacking of the same phase on several carriers (component B).
- Culture-filtered delivery for other unit and culture pairs.
- A one-shot "N kills then effect" design: this mechanism is linear to a maximum, with no step.

## Negative knowledge

1. **Attempt (design confusion)**: treat a threshold-at-N-kills design as this mechanism.
   **Bounded conclusion**: kill-scaled intensity is continuous; a step at N is a different design.

## Acceptance test for a new target

- The passive appears only on the intended unit, inside the intended culture's armies.
- Intensity rises with the unit's kills and stays for the rest of the battle.
- The reserve rises accordingly and never exceeds its cap.
- If stacking matters, observe two carriers that both score kills.

## Dependencies and compatibility

- Relies on the culture column of the land-unit ability junction as present in the named update.

## Provenance

Project runtime observation (human tester, with a battle log), project DB source, a vanilla
kill-scaled passive used as a field-for-field donor (not copied). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`passive-ability-activation-gating`](passive-ability-activation-gating.md) — why kill-scaled
  intensity is continuous and never a re-trigger.
- [`toggle-ability-with-scripted-winds-upkeep`](toggle-ability-with-scripted-winds-upkeep.md) — the
  other Winds record: current Winds, not reserve.
