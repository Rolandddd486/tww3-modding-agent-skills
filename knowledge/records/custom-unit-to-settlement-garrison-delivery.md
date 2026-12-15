# Custom battle unit delivered into a settlement garrison

- **id**: `custom-unit-to-settlement-garrison-delivery`
- **Observable behaviour**: a project-owned battle unit identity is usable in Custom Battle and also
  appears in a campaign settlement garrison, without becoming recruitable or a campaign agent.
- **Authority state**: `active`

## Components

### A. Battle identity to campaign garrison delivery

- **status**: `runtime_verified`
- **verified targets**: three project-owned caster units delivered through rooted "additional
  defence" armed-citizenry groups
- **observation**: the units loaded and fought with reused vanilla visuals and unit-owned spells; the
  same identities appeared in the settlement garrison, cast in a siege battle, and survived campaign
  save/load. Producer: human tester.
- **validation date**: 2026-08-09
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Garrison candidate overflow resolves to the displayed cap

- **status**: `runtime_verified` for the observed counts only
- **verified targets**: one maximum-tier settlement configuration producing 24 source candidates
- **observation**: the game resolved the garrison to 20 cards. Producer: human tester.
- **validation date**: 2026-08-09
- **baseline**: `unknown — original evidence did not establish a game-version baseline`
- **note**: the identities that survived the equal-priority cutoff were not preserved in a
  machine-readable record and are deliberately left unknown.

## Causal chain

```text
[static]  project main_units identity
[static]    -> project land_units identity
[static]    -> project unit_variants row (may reuse vanilla visuals)
[static]    -> land_units_to_unit_abilites_junctions
                 -> intrinsic abilities use requires_effect_enabling = false
[runtime] -> units_to_groupings_military_permissions (exact target military group)
[runtime] -> armed_citizenry_units_to_unit_groups_junctions
[runtime] -> building_level_armed_citizenry_junctions
[runtime] -> campaign settlement garrison delivery
[runtime] engine resolves more candidates than the display cap down to the cap
```

`units_custom_battle_permissions` is a parallel access layer for Custom Battle. It does not by itself
make a unit a valid campaign military identity.

## Mandatory companions

- The full `main_units` → `land_units` → `unit_variants` identity and visual closure.
- Abilities attached directly to the project land unit; every intended intrinsic ability has
  `requires_effect_enabling = false`.
- The exact target military-permission row before garrison delivery is expected.
- Exactly the intended armed-citizenry membership and building-level binding.
- Custom Battle access and campaign military eligibility asserted separately.

## Parameterizable dimensions

- Unit keys, donor visuals, ability package contents, target military group, armed-citizenry group
  and building level, priority value (the verified shape used one row per unit at a single priority).

## Applicability boundary

- Project-owned battle identities delivered into a settlement garrison through armed citizenry.
- Verified for the three named unit tiers in one faction, including save/load and siege casting.

## Not shown by this evidence (does not block reuse)

- Normal recruitment, recruitment buildings, campaign agents, hero capacity, skill trees, mercenary
  pools or reinforcement pools — none of these are part of this route.
- Retention of a specific card inside the cap: the surviving identities at the equal-priority cutoff
  are unknown and must not be inferred from priority analysis.
- Visual reuse for units other than the verified ones.

## Negative knowledge

1. **Attempt**: rely on Custom Battle permission to make the unit valid in campaign.
   **Observed**: it does not create campaign military eligibility.
   **Bounded conclusion**: the military-permission row and armed-citizenry chain are what deliver the
   unit to a garrison.
   **Does not prove**: anything about other campaign entry routes such as recruitment.
2. **Attempt (design rejection, not a failure)**: grant abilities to a vanilla garrison caster through
   building-level spell-enable effects.
   **Observed**: it works mechanically, but the project rejected it as the architecture because tier
   identity and spell progression should be carried by distinct unit identities.
   **Bounded conclusion**: this is a design preference recorded to explain the chosen route.
   **Does not prove**: that the effect-based route fails.

## Acceptance test for a new target

- The unit is usable in Custom Battle (if that access is wanted) **and**, separately, appears in the
  intended settlement garrison in campaign.
- Intrinsic abilities cast in an actual battle, including the battle type that matters (for example a
  siege).
- The garrison composition survives save/load.
- No recruitment entry, agent, hero-capacity or mercenary surface appears.

## Dependencies and compatibility

- Requires the building level that owns the armed-citizenry binding to exist and be reachable in the
  campaign (a separate building capability).
- Reused vanilla visuals depend on the current game's variant data.

## Provenance

Project runtime observation (human tester), project generators and source data, current vanilla donor
inspection. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
