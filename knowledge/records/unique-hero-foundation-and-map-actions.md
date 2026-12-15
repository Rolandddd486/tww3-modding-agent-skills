# Unique campaign hero built on a complete hero foundation

- **id**: `unique-hero-foundation-and-map-actions`
- **Observable behaviour**: a custom unique hero spawns with a fixed name, title and appearance, shows
  a working skill panel, moves and embeds like a hero, and can actually perform campaign-map hero
  actions.
- **Authority state**: `active`

## Components

### A. Spawn, fixed identity and map actions

- **status**: `runtime_verified`
- **verified targets**: two heroes built from two different vanilla hero archetypes; one of them was
  also confirmed for fixed identity
- **observation**: both heroes spawned as fixed unique characters with the correct skill panel and
  executed campaign-map hero actions. Producer: human tester.
- **validation date**: 2026-06-12
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. A third target, and a shared spawn bridge for many heroes

- **status**: `static_only`
- **observation**: a third hero's foundation was rebuilt but its map actions were never confirmed in
  game, and a later bridge routing many heroes through one creation function was only closed
  statically.

### C. Defeat, wound and recovery of the same hero

- **status**: `runtime_pending`
- **observation**: no independent runtime observation exists. The design grants an auto-acquired
  wound-only immortality skill, but that is a design, not evidence.

## Causal chain

```text
[static]  custom hero agent subtype + unique_agents registration
[static]    + campaign_group_unique_agents registration
[static]    + fixed name, title and campaign art set established in the DB BEFORE creation
[static]  node set = a copy of the character's own tree, grafted with the COMPLETE
          foundation of a vanilla hero archetype:
            campaign_actions_dummy
            + a visible hero-action skill line (action scaling)
            + the archetype's other foundation nodes
[runtime] cm:spawn_unique_agent* through one creation function
[runtime]   -> fixed unique campaign character
[runtime]   -> skill panel, movement, army embed
[runtime]   -> campaign-map hero actions execute
```

## Mandatory companions

- `campaign_actions_dummy` **and** a visible hero-action line. The source reads the dummy as what
  provides the actions and the line as what scales them; without the complete foundation the hero
  spawned and embedded but had no map actions.
- Identity is created, not patched: a generic agent renamed or re-skinned after creation is not an
  equivalent.
- One creation function; every other entry point (missions, debug, panels) wraps it.
- Retests start from a save made **before** the first spawn. A save that already holds a broken
  instance of the same unique key cannot tell you whether a fix worked.

## Parameterizable dimensions

- The vanilla hero archetype used as the foundation donor, the subtype and unique-agent keys, the
  model and art set, and the fixed name and title.

## Applicability boundary

- Single-player campaign; two verified heroes, each built on a close vanilla hero archetype.

## Not shown by this evidence (does not block reuse)

- A complete hero: portraits, items, arbitrary skill effects, a complete from-scratch tree, battle
  assets, and the wound/recovery lifecycle are all outside this record.
- Any claim about wound and recovery (component C).
- Spawning through the generic or random-name agent APIs as an equivalent route.

## Negative knowledge

1. **Attempt**: build the hero's tree by trimming and adding to the original character's own node
   set, without grafting a complete hero foundation.
   **Observed**: the hero spawned and could join an army but had no campaign-map actions.
   **Bounded conclusion**: map actions need the complete hero foundation, including
   `campaign_actions_dummy`.
2. **Attempt**: create a generic agent and rename or re-skin it afterwards.
   **Observed**: rejected as a route; it does not produce the fixed unique identity the acceptance
   required.
3. **Attempt**: accept on model, name or spawn success.
   **Bounded conclusion**: none of these shows that the campaign agent works; a map action must
   execute.
4. **Attempt**: retest a fix in a save that already contains a broken instance of the same unique
   key.
   **Observed**: the second spawn fails for reasons unrelated to the fix.
   **Bounded conclusion**: use a clean pre-spawn save.

## Acceptance test for a new target

- From a clean pre-spawn save: one spawn succeeds, and a second is prevented for the right reason.
- Fixed identity, skill panel, movement and army embed all work.
- Hero-action buttons appear **and** at least one action executes.
- Defeat wounds rather than kills, and the same hero recovers — required, and still unobserved for
  every current target.

## Dependencies and compatibility

- Depends on a current vanilla hero archetype whose foundation nodes still exist.

## Provenance

Project runtime observation (human tester), project DB and script source, project status history.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`character-skill-table-db-load-closure`](character-skill-table-db-load-closure.md) — loading the
  tree tables without a crash.
- [`character-card-portrait-by-art-set`](character-card-portrait-by-art-set.md) — the campaign card
  and porthole, a separate presentation layer.
- [`paid-content-entitlement-gate`](paid-content-entitlement-gate.md) — checking ownership before
  granting a hero built on paid content.
