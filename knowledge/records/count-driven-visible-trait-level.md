# A visible trait whose level tracks a script-owned count

- **id**: `count-driven-visible-trait-level`
- **Observable behaviour**: a character shows a visible multi-level trait whose level follows a count
  the script maintains — here, how many qualifying characters are embedded in her army — going up and
  down without flooding the event feed.
- **Authority state**: `active`

## Components

### A. Remove-then-add with explicit points, under event-feed suppression

- **status**: `runtime_verified`
- **verified targets**: one character, one six-level trait
- **observation**: the user confirmed the dynamic trait worked: the visible trait was present and
  tracked the embedded count. Producer: human tester.
- **validation date**: 2026-09-22
- **baseline**: `unknown — the source did not state a game build for this observation`
- **bounds**: the level going **down** when a character leaves, wound and convalescence, and save/load
  were covered only by that general confirmation, not by separate observations.

### B. The same bonus as invisible character effect bundles

- **status**: `runtime_rejected`
- **verified targets**: six mutually exclusive invisible character bundles carrying the same stat
- **observation**: reported absent in runtime. The cause was not isolated; the user chose the visible
  trait instead, which also makes the value legible.
- **validation date**: 2026-09-22

## Causal chain

```text
[static]  trait shape copied from a vanilla multi-level trait:
          character_traits (no_going_back_level = 1, hidden = false)
          + one character_trait_levels row per level, threshold_points = level
          + trait_level_effects per level + a trait_info row
[static]  no level 0: at a count of zero the trait is simply absent
[runtime] on each relevant event: suppress the traits/ancillaries event feed
[runtime]   -> cm:force_remove_trait(character, trait)   (clears every point)
[runtime]   -> cm:force_add_trait(character, trait, false, N)   (exactly N points)
[runtime]   -> re-enable the feed shortly after
[static]  events: there is no "character joins a force" event; embedding is caught
          by movement-finished filtered to the qualifying subtypes, together with
          leaves-force, convalesced-or-killed, created, character-turn-start and
          faction-turn-start (which also covers loading)
```

## Mandatory companions

- Remove, then add with an explicit point count. The source reads this as the only proven way to make
  a visible trait level go down as well as up; `no_going_back_level` does not block the removal.
- Suppress the trait event feed across the swap, or a per-turn reconcile floods the player with gain
  and loss messages.
- A `trait_info` row per trait; without it structural diagnostics fail the trait reference.

## Parameterizable dimensions

- The counted condition, the number of levels, the effects per level, and the reconcile events.

## Applicability boundary

- One character in single-player; the count is maintained by script and reconciled on events.

## Not shown by this evidence (does not block reuse)

- Separately observed downward changes, wound/convalescence behaviour and save/load (component A
  bounds).
- Any explanation of why the invisible bundles were absent (component B).

## Negative knowledge

1. **Attempt**: deliver a count-scaled character stat through invisible, mutually exclusive effect
   bundles.
   **Observed**: absent in runtime (component B).
   **Bounded conclusion**: in this context the bundles did not deliver; the visible trait did.
   **Does not prove**: that character-scope bundles cannot carry this stat.
2. **Attempt**: listen for a character joining a military force.
   **Observed**: no such event exists in the game's script interface.
   **Bounded conclusion**: infer embedding from movement-finished plus the other events listed.

## Acceptance test for a new target

- The trait level equals the count after each change, in both directions — observed separately.
- No gain or loss messages appear on routine reconciles.
- The level is correct after a save and reload.
- At a count of zero the trait is absent.

## Dependencies and compatibility

- The remove-and-add pattern follows a vanilla script that maintains its own multi-level trait the
  same way.

## Provenance

Project runtime observation (human tester), project DB and script source, a vanilla multi-level trait
and its script inspected as donor (not copied). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`character-native-trait-grant`](character-native-trait-grant.md) — a fixed trait granted once.
- [`technology-research-to-visible-character-trait`](technology-research-to-visible-character-trait.md)
  — a fixed trait granted by research.
- [`pooled-resource-truth-and-view-reconcile`](pooled-resource-truth-and-view-reconcile.md) — the same
  reconcile-to-a-target idea applied to a pooled resource.
