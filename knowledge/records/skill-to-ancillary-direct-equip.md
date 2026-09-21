# Skill allocation equips its ancillary directly

- **id**: `skill-to-ancillary-direct-equip`
- **Observable behaviour**: allocating a character's item skill puts the matching ancillary into that
  character's equipment slot, rather than only into the faction pool.
- **Authority state**: `active`

## Components

### A. Direct-equip behaviour in the tested configuration

- **status**: `runtime_verified` **for the combined configuration only** (see the confound below)
- **verified targets**: two donor characters plus 21 migrated personal artifacts across nine
  characters
- **observation**: the user confirmed that each artifact automatically equips when its skill is
  allocated, and reported the empty-slot, occupied-slot, same-slot, reset and save/load batches as
  passed, with no duplication, loss or wrong-slot result. Producer: human tester, summary
  confirmation (no per-item log preserved).
- **validation date**: 2026-07-30
- **baseline**: `unknown — original evidence did not establish a game-version baseline`
- **confound**: every tested target carried **both** the level-1 junction **and** a shared script
  listener acting as an ownership fallback. The junction-only behaviour was never isolated.

### B. Already-skilled characters (legacy saves)

- **status**: `runtime_pending`
- **observation**: the junction fires on a **new** skill-level acquisition, so a character that
  already has the skill does not replay it. The project's first-tick reconciliation can restore a
  missing item to the faction pool, but direct equipment is not promised.

### C. Occupied-slot outcome

- **status**: `runtime_verified` as "no failure", but the specific outcome is unrecorded
- **observation**: two acceptable outcomes were defined in advance — the new item equips and the old
  returns to the pool, or the old stays equipped and the new enters the pool. The run reported no
  failure, but which of the two occurred was not recorded.

## Causal chain

```text
[static]  item skill at level 1
[static]    -> character_skill_level_to_ancillaries_junctions (skill, ancillary, level 1)
[static]    -> project ancillary defined in a personal-artifact slot/type
[static]    -> exact subtype inclusion for that ancillary
[static]    -> the skill is visible in that subtype's active node set
[static]    -> an unlock rank exists in the skill's level details
[runtime] allocating the skill -> the ancillary is equipped in the matching slot
             (observed with the fallback listener also present — see confound)
[runtime] a shared idempotent listener provides an ownership fallback and a duplicate guard
```

## Mandatory companions

- The exact existing ancillary and the exact existing skill at level 1.
- Exact, unchanged subtype permission for the ancillary.
- If a fallback listener is used, exactly one, idempotent, with a duplicate check that covers both
  equipped and pooled copies. Do not add a second listener.
- A direct row is not permission to change slot/type, required skills, ownership, effects, abilities
  or set membership.

## Parameterizable dimensions

- The skill, ancillary and subtype keys, within the same personal-item slot class.

## Applicability boundary

- Personal character items only, in single-player, for characters acquiring the skill anew.

## Explicitly not authorized

- Banners, followers, mounts, faction resources, traits, technologies and set effects. These may use
  the same junction table but are separate terminal systems.
- Claiming the junction alone produces direct equipping (component A confound).
- Legacy already-skilled characters (component B).
- A specific occupied-slot outcome (component C).

## Negative knowledge

1. **Attempt**: expect a character who already owns the skill to receive the item after the junction
   is added.
   **Observed**: native skill acquisition does not replay, so nothing is granted directly.
   **Bounded conclusion**: migrations need their own reconciliation path for existing saves.
2. **Attempt (boundary, not failure)**: treat "no failure reported" as proof of a particular
   occupied-slot behaviour.
   **Bounded conclusion**: both defined outcomes were acceptable, so the run does not identify which
   one the engine performs.

## Acceptance test for a new target

- Allocate the skill on a character that does **not** yet have it, and see the item appear in the
  correct slot.
- Test empty-slot, occupied-slot and same-slot-family cases, in more than one allocation order.
- Confirm no duplication, loss or wrong-slot placement, and record which occupied-slot outcome
  occurred.
- Reload and confirm the state persists.
- To isolate the mechanism: test once with the fallback listener disabled.

## Dependencies and compatibility

- The source project always ran the junction together with a script fallback; a reuser who omits the
  fallback is in untested territory.

## Provenance

Project runtime observation (human tester, summary confirmation), project source rows, generated
migration manifest. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
