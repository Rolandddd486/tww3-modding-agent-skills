# Giving a custom character a vanilla legendary lord's mount

- **id**: `lord-mount-on-custom-subtype`
- **Observable behaviour**: a custom character based on a legendary lord learns that lord's mount
  skill at the vanilla rank without spending a point, receives the mount item, and the player can
  equip or switch it from the character panel.
- **Authority state**: `active`

## Components

### A. Cloned mount item plus a rank-gated skill

- **status**: `runtime_verified`
- **verified targets**: four mounts on three characters (ranks 4, 6, 11 and 15); earlier grant-and-equip
  results on two further characters are the foundation this reuses
- **observation**: each mount skill was learned automatically at its vanilla rank without spending a
  point; the item was granted but not equipped, and the player equipped or switched it from the
  character panel. Producer: human tester.
- **validation date**: 2026-09-20
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. One form's mounted size and mass

- **status**: `runtime_verified`
- **verified targets**: one ascended character form riding a larger, heavier copy of a vanilla mount
  while the vanilla character and the unascended form keep the originals
- **observation**: the battle used the copied mounted unit, and the user confirmed the size class and
  mass. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`
- **not isolated**: both the rider and the horse entity copies were set to the larger class, so which
  entity decides the class is unknown.

## Causal chain

```text
Mount item
[static]  vanilla mount items are restricted twice: ancillaries.faction_set (a
          race-exclusive set) and ancillaries_included_agent_subtypes (the
          vanilla subtype) — a custom subtype in another faction satisfies neither
[static]  -> clone the mount item with faction_set = all, keeping type, category
             mount and provided_bodyguard_unit, plus its info row
[static]  -> where the vanilla item's faction_set is already all, reuse it and add
             only the included-subtype row
[static]  character_skills row (vanilla icon; text by reference to the vanilla key)
[static]    -> character_skill_nodes + node_set_items membership
[static]    -> character_skill_level_details level 1 at the VANILLA unlock rank
               (the enforced gate; character_skills.unlocked_at_rank alone is not)
[static]    -> character_skill_level_to_effects_junctions -> the vanilla mount-enable effect
[static]    -> character_skill_level_to_ancillaries_junctions grant
               + ancillaries_required_skills + included-subtype row
[runtime] a reconcile on character selection and faction turn start learns the
            skill at rank (and back-fills existing saves)
[runtime]   -> the item is granted; the player equips it from the panel

Mounted size and mass for one form
[static]  size and mass live on battle_entities, reached through the mount item's
          provided_bodyguard_unit -> main_units -> land_units (man_entity, mount)
          -> mounts.entity
[static]  every record in that chain was shared with vanilla, so the whole chain
          is cloned for the one subtype, with its unit-variant, ability, mount-
          animation and unit-set companions
[runtime] the battle uses the cloned mounted unit with the new size and mass
```

## Mandatory companions

- Check `faction_set` before cloning: that restriction, not the subtype row, is what usually makes an
  inherited mount node dead.
- The rank gate lives in the skill's level details.
- One reconcile listener; do not add a second.
- A character's tree must reach each mount through exactly one node. Remove a dead inherited node by
  deleting its node-set membership; never hide a duplicate in the UI.
- For component B, a subtype-only mount skill and node replace the shared one in that subtype's set,
  and a migration that carries the old vanilla mount item over must remove it.

## Parameterizable dimensions

- The mount, its vanilla unlock rank, the subtype, and for component B the cloned chain's keys and the
  size and mass values.

## Applicability boundary

- Single-player campaign, custom subtypes in a faction the vanilla mounts are not restricted to.
- Proven behaviour is grant plus manual equip.

## Not shown by this evidence (does not block reuse)

- Battle model, voice, mounted combat performance and save/load of an equipped mount.
- Which entity decides the size class (component B).
- DLC ownership: a mount whose item belongs to paid content inherits that dependency.

## Negative knowledge

1. **Attempt**: inherit the vanilla lord's mount node unchanged on a custom subtype in another
   faction.
   **Observed**: a dead node — allocatable, but the mount can never be obtained.
   **Bounded conclusion**: the vanilla item's race-exclusive faction set and subtype restriction both
   block it.
2. **Attempt**: audit mount coverage from the included-subtype rows alone.
   **Observed**: a character whose tree still carried the inherited vanilla node showed the mount
   twice once the clone was added.
   **Bounded conclusion**: compare the vanilla tree's mounts, the mod's nodes and the item inclusions
   together; one mount, one node.
3. **Attempt**: rely on `character_skills.unlocked_at_rank` for the rank gate.
   **Bounded conclusion**: the enforced gate is the level-details row.

## Acceptance test for a new target

- The mount skill is learned at the vanilla rank without spending a point, including on an existing
  save.
- The item is granted, and the player can equip and switch it.
- The tree shows each mount once.
- For a changed form: the battle uses the cloned mounted unit, and the vanilla character and other
  forms keep theirs.

## Dependencies and compatibility

- Mounts from paid content carry that content's ownership requirement.
- The cloned chain in component B shadows vanilla records by copy; later game changes to the
  originals do not reach the copies.

## Provenance

Project runtime observation (human tester), project DB and script source, inspection of the vanilla
mount item restrictions. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`skill-to-ancillary-direct-equip`](skill-to-ancillary-direct-equip.md) — the same skill-to-item
  junction, used for personal items that equip themselves.
- [`paid-content-entitlement-gate`](paid-content-entitlement-gate.md) — ownership for paid mounts.
