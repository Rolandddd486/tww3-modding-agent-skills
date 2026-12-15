# Item skills: tooltip display, item delivery and item tooltip are separate layers

- **id**: `item-skill-display-grant-and-tooltip-layers`
- **Observable behaviour**: a character's item skill shows one "item gained" line in its tooltip,
  allocating it grants exactly one matching item, and the equipped item's own tooltip separates
  flavour prose, permanent effect lines and the item ability line — each from its own source.
- **Authority state**: `active`

## Components

### A. Item grant and skill-tooltip display

- **status**: `runtime_verified`
- **verified targets**: eleven item skills on five characters
- **observation**: each skill tooltip showed its item line, allocation granted the matching item, and
  the flavour descriptions displayed. Producer: human tester.
- **validation date**: not stated in the source; before the 2026-07-27 extension
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Display effect on a visible character scope

- **status**: `runtime_rejected`
- **observation**: with the display-only effect at `character_to_character_own`, the "item gained"
  line also appeared in the character's persistent campaign-effect list. Delivery and equipping still
  worked; the presentation was rejected. Producer: human tester.
- **validation date**: 2026-07-27

### C. Display effect on an unseen scope

- **status**: `static_only`
- **observation**: the repair moves the display effect to an unseen force scope, a shape vanilla
  character-skill junctions use. It was not observed in game.

### D. Equipped-item tooltip truth separation

- **status**: `runtime_verified`
- **verified targets**: the characters' equipped items
- **observation**: the item's colour text carried prose only, permanent green lines came from the
  item's own effects, and the item-ability line came from the description of the real ability-enable
  effect. Producer: human tester.
- **validation date**: 2026-07-29

### E. Equipability

- **status**: `runtime_verified` for the outcome; the cause is unknown
- **observation**: all implemented items became equippable on 2026-07-27. An inclusion-row-only
  candidate the day before had failed for eleven items. Which later change closed equipability was
  never identified.

### F. Banner items

- **status**: `runtime_rejected` for an incomplete registration; `runtime_verified` for pool delivery;
  `static_only` for target registration
- **observation**: banner items that cloned only the item and its effect bundle, or added only the
  item-type registration, crashed the database load naming the banner item as the first invalid
  record. With the banner table row added, the banners reached the global banner pool, but a
  `general`-only agent registration left them greyed out for a wizard-type character. Adding the
  wizard registration is static only.

## Causal chain

```text
Display (tooltip only)
[static]  item skill -> character_skill_level_to_effects_junctions
[static]    -> a display-only effect with NO bonus-value consumer, value 1,
               at an unseen scope
[runtime]   -> one "item gained" line in the skill tooltip

Delivery (personal items)
[runtime] one skill-allocation listener -> exact skill -> exact item
[runtime]   -> the item is added (exactly one copy)

Equipped-item tooltip
[runtime] item colour text: prose only
[runtime] permanent lines: the item's own effects
[runtime] item-ability line: effects_description of the REAL enable effect, whose
            effect_bonus_value_unit_ability_junctions row enables the ability

Banner items (a different terminal)
[runtime] ancillaries.provided_banner -> banners_tables row -> effect bundle
[runtime]   missing banners_tables row -> database load fails on the banner item
```

## Mandatory companions

- Display and delivery are separate. A display effect never grants anything, and nothing that grants
  is used for display.
- One delivery owner; a second allocation listener risks duplicates.
- For banner items, the banner table row and its effect bundle are part of the terminal and are
  required; they are not a dummy.
- Item colour text never restates values, uses, cooldowns or ability details; the engine generates
  those from the real effect and ability.

## Parameterizable dimensions

- The skill, item and effect keys, and all prose.

## Applicability boundary

- Single-player campaign, personal items and banners of the tested characters.

## Not shown by this evidence (does not block reuse)

- The unseen-scope display repair (component C) and the wizard banner registration (component F),
  both static only.
- Any claim about what closed equipability (component E).
- Treating display or grant success as evidence that an item can be equipped.

## Negative knowledge

1. **Attempt**: put the display-only effect on a visible character scope.
   **Observed**: the line polluted the character's persistent campaign-effect list (component B).
   **Bounded conclusion**: display-only item lines belong on an unseen scope.
2. **Attempt**: repair equipability with an included-subtype row alone.
   **Observed**: eleven items stayed unequippable.
   **Bounded conclusion**: equipability is a separate closure — ownership and faction fields, subtype,
   slot or caster compatibility, required-skill locks and equipped-effect scopes.
   **Does not prove**: which of these was missing.
3. **Attempt**: add a banner item without its banner table row, or with only item-type registration.
   **Observed**: the database failed to load, naming the banner item.
   **Bounded conclusion**: `provided_banner` must reference a real banner row.
4. **Attempt**: register a banner item for `general` only on a wizard-type character.
   **Observed**: the banner reached the pool but was greyed out for that character.
   **Bounded conclusion**: registration must match the character's agent type.
5. **Attempt**: make the item-ability line appear with a consumer-free dummy effect or a second
   ability.
   **Bounded conclusion**: the line comes from the real enable effect's description; a dummy is not an
   equivalent.

## Acceptance test for a new target

- The skill tooltip shows exactly one correctly named item line, and the character's persistent
  effect list does not.
- Allocating the skill grants exactly one matching item; save and reload do not duplicate it.
- The item can actually be equipped — observed, not inferred from the grant.
- The equipped item's tooltip separates prose, permanent lines and the ability line.
- For banners: the database loads, the banner reaches the pool, and it is usable by the character.

## Dependencies and compatibility

- None beyond the tables named; a banner item depends on the banner table's current shape.

## Provenance

Project runtime observation (human tester) across several fixed-pack runs, project DB and script
source, current schema inspection for the banner reference. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`skill-to-ancillary-direct-equip`](skill-to-ancillary-direct-equip.md) — equipping the item
  straight into the slot when the skill is gained.
