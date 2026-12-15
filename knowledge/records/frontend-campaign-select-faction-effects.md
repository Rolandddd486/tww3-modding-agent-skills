# Campaign Select: faction description and faction effects

- **id**: `frontend-campaign-select-faction-effects`
- **Observable behaviour**: on the campaign selection screen, a custom faction shows its description
  text and a list of faction effects with working detail tooltips.
- **Authority state**: `active`

## Components

### A. Description and effect list rendering

- **status**: `runtime_verified` **within a third-party front-end context** (see dependencies)
- **verified targets**: one front-end leader entry of one custom faction, showing a description and
  five effects
- **observation**: the description was confirmed first; after replacing a failed registration route,
  the user confirmed the effects render normally in the standard campaign-select flow. Producer:
  human tester.
- **validation date**: 2026-09-04
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Detail tooltips

- **status**: `runtime_verified` in the same context
- **observation**: all five effect tooltips displayed correctly, using an additional-tooltip-details
  row per effect with a resolvable full icon path and its localisation key. Producer: human tester.

## Causal chain

```text
description:
[static]  frontend_faction_leaders.key
[runtime]   -> the front-end leader record's description context
[runtime]   -> frontend_faction_leaders_frontend_description_<leader key> localisation

effects:
[static]  frontend_faction_leaders.agent_subtype_record
[static]    -> faction_starting_general_effects.agent_subtype
[static]    -> effect_bundles
[static]    -> effect_bundles_to_effects_junctions
[static]    -> effects + effects_description_<effect> localisation
[runtime]   -> the campaign-select effect list renders them, ordered by effect priority

tooltips:
[static]  effects_additional_tooltip_details row per effect, full icon path
[static]    + effects_additional_tooltip_details_localised_description_<effect>
[runtime]   -> tooltip renders on hover
```

## Mandatory companions

- The front-end leader key owns the description's localisation identity.
- `agent_subtype_record` must resolve to the same subtype used by the starting-general-effects row.
- Every visible effect needs its description localisation; tooltips need the full icon path, not a
  bare icon name.
- The front-end subtype must own the target's bundle. It does **not** have to be the faction's actual
  campaign subtype; an isolated dummy front-end subtype was used and accepted.
- Effects used only as front-end prose must not be treated as campaign bonuses.

## Parameterizable dimensions

- Leader key, front-end subtype, bundle and effect keys, texts and icons.

## Applicability boundary

- One campaign, one custom faction, one leader entry.
- **Observed with a third-party campaign-select overhaul active**, which owns the front-end leader row
  and the campaign-select layout.

## Not shown by this evidence (does not block reuse)

- Generalizing the result to an unmodified game front end: the dependency below was never removed
  during testing.
- Faction intro, help/tours, movies, campaign start position or gameplay effects.
- Reusing a shared third-party dummy subtype: it risks leaking the presentation to unrelated factions
  and did not give the target its own identity.
- Treating the distinct lord-effect list route as a way to emulate faction effects.

## Negative knowledge

1. **Attempt**: register the effects through the dedicated front-end faction effect group and
   junction tables.
   **Observed**: no effects displayed.
   **Bounded conclusion**: for this contract those providers did not work; the
   starting-general-effects bundle route did.
   **Does not prove**: that those tables have no valid use anywhere.
2. **Attempt**: accept packing and readback success as evidence of front-end rendering.
   **Observed**: they proved nothing about the screen; only the standard player view did.

## Acceptance test for a new target

- Open campaign select as a player would, and see the description, every intended effect, and a
  working tooltip for each.
- Confirm no unrelated faction inherited the presentation.
- If the third-party front end is absent, treat the whole route as unverified and re-test.

## Dependencies and compatibility

- **Third-party dependency**: the tested environment ran a campaign-select overhaul mod that owns the
  front-end leader row and layout. The data chain (leader record → subtype → starting general
  effects → bundle → effects → localisation) is vanilla-shaped and corroborated by two vanilla
  factions using the same relationship, so the dependency is believed **environmental rather than
  causal** — but this was **not isolated**: no test was run without that mod.
- Tooltip icon paths point at current vanilla icon files; those paths can change between versions.

## Provenance

Project runtime observation (human tester), project source rows, current vanilla donor inspection
(two vanilla factions using the same relationship), and one third-party mod inspected as a comparable
donor. No third-party content is reproduced here. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
