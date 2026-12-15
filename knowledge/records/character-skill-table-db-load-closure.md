# Character-skill table closure and database-load rejection

- **id**: `character-skill-table-db-load-closure`
- **Observable behaviour**: the game loads its database and enters a campaign instead of crashing at
  startup, after a mod adds or changes character-skill tables.
- **Authority state**: `active`
- **Primary value**: negative knowledge. This record says which data defects the database loader
  rejects and which static checks fail to catch them.

## Components

### A. Load closure of the character-skill table family

- **status**: `runtime_verified` for one repaired pack
- **verified targets**: one fixed test pack
- **observation**: two successive candidates crashed at startup; after correcting invalid consumer
  ids and restoring one character's complete skill-tree slice, the user confirmed the pack no longer
  crashed and entered campaign. Producer: human tester.
- **validation date**: 2026-07-25
- **baseline**: current local game build used on that date; exact patch not recorded
- **note**: this proves database load and campaign entry only. It proves nothing about any skill's
  effect, ability, item or UI behaviour.

### B. Static checks as load evidence

- **status**: `runtime_rejected` — both crashing candidates passed schema conversion and full
  readback (see negative knowledge 4).

## Causal chain

```text
[static]  character_skills definition
[static]    -> character_skill_level_details
[static]    -> character_skill_level_to_effects_junctions
[static]    -> character_skill_nodes.character_skill_key
[static]    -> character_skill_node_set_items
[static]    -> character_skill_node_links
[static]    -> no duplicate (set, item) membership
[static]  schema-aware binary conversion -> readback -> structural diagnostics
[runtime] database loader accepts the pack -> campaign entry without crash
```

Every upstream edge here is structural. The single runtime edge is "the loader accepted it".

## Mandatory invariants (the closure the loader requires)

- Every mod skill referenced by level details, skill effects or mod nodes has exactly one matching
  `character_skills` definition.
- Vanilla skill references resolve against **current** vanilla keys, not a stale export.
- Each node-set membership is unique for its `(set, item)` pair.
- Node links resolve to nodes present in the effective mod/vanilla graph.
- A previously working character's tree is restored as one coherent multi-table slice: do not mix
  definitions from one topology with level details, effects, nodes or memberships from another.

A generator that emits these tables owns these invariants and should fail closed while generating.
Structural diagnostics cover reference-level problems. Neither is load acceptance.

## Parameterizable dimensions

- Subtype, skill and node keys, and the approved topology of the tree.

## Applicability boundary

- Mod-added or mod-changed character-skill tables for a campaign character.
- One verified repair on one build.

## Not shown by this evidence (does not block reuse)

- Any downstream claim: effects, scopes, abilities, item delivery, UI or battle behaviour.
- Attributing the crash to duplicate node-set membership alone: the duplicate was introduced in the
  same export as other defects and was never isolated.
- Assuming the same composite-identity interpretation for other table families.

## Negative knowledge

1. **Attempt**: use a non-vanilla consumer id in the bonus-value/unit-set table
   (`charge_bonus_mod`, `bonus_v_infantry`).
   **Observed**: the loader rejected the referencing rows. The verified ids are `charge_bonus` and
   `damage_vs_infantry`.
   **Bounded conclusion**: consumer ids must match existing engine-known values.
2. **Attempt**: delete a skill definition while keeping its level-detail rows.
   **Observed**: rejection naming the composite record `1<skill key>`.
   **Bounded conclusion**: the reported identity is the table's primary key (level + skill key)
   pointing at an orphan reference — not a malformed single field. Interpret loader reports through
   the named table's primary key.
3. **Attempt**: replace an already working character's tree with a freshly exported parity tree as a
   side effect of unrelated work.
   **Observed**: removed required mod skill definitions, replaced the designed topology and
   introduced a duplicate membership.
   **Bounded conclusion**: treat an already runtime-validated tree as a protected slice.
4. **Attempt**: treat successful schema conversion and full readback as evidence the pack will load.
   **Observed**: both crashing candidates passed those static layers.
   **Bounded conclusion**: static conversion and readback do not predict loader acceptance.
   **Does not prove**: that they are useless — they still catch other defects.

## Acceptance test for a new target

- The game starts and enters a campaign with the pack enabled.
- If startup still fails, read the loader's bad-mods report and interpret the named record through
  the identified table's primary key.
- Test each downstream skill behaviour separately; never infer it from the absence of a crash.

## Dependencies and compatibility

- The verified repair rebuilt a fixed test package that preserved its campaign start data byte for
  byte; if a project's test package includes such data, keep it unchanged while isolating data
  defects.

## Provenance

Project runtime observation (human tester), project failure audit and runtime baseline reports,
schema-aware readback comparison. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`faction-scoped-skill-node-substitution`](faction-scoped-skill-node-substitution.md) — touches the same skill tables, from the substitution side.
