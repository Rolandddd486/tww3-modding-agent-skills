# How many secondary slots a settlement shows: four separate layers

- **id**: `settlement-secondary-slot-count-layers`
- **Observable behaviour**: a settlement shows the intended number of active and next-tier-locked
  secondary building slots for its primary chain's tier — and a change to the primary chain moves that
  number in a predictable way.
- **Authority state**: `active`

## Components

### A. Per-tier unlock rows decide active secondary slots

- **status**: `runtime_verified` by an A/B in one settlement
- **verified targets**: one settlement on an unchanged start position, with a chain-wide fallback rate
  of five
- **observation**: with a tier-1-only mod primary the settlement showed five secondary slots; after
  tiers 2–5 were added it showed ten positions — five active and five locked for the next tier. The
  fallback is a per-tier rate, not a constant ceiling. A second settlement with a zero-rate isolated
  clone stayed at zero, while exact-level rows on a shared donor had overridden that donor's fallback.
  Producer: human tester.
- **validation date**: not stated in the source
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[static]  1. start_pos_regions.slot_cap: the region's hard MAXIMUM, not the current count
[runtime] 2. campaign_building_chain_slot_unlocks on the primary chain:
             an exact non-negative `level` row = the cumulative active total at that tier;
             `level = -1` = a chain-wide per-tier rate;
             with neither, the engine default is one per tier
[static]  3. slot records preallocated by the start position: their number is not the
             visible, active or intended capacity
[static]  4. slot templates, chain sets and permitted-chain rows decide WHAT may occupy
             a slot, not how many slots exist
```

## Mandatory companions

- Keep the four layers separate. When an unchanged start position plus a primary-chain change moves a
  settlement from N slots to M, diff the primary levels, upgrade edges and unlock rows first.
- For a fixed count per tier, write exact cumulative rows per tier rather than a rate.

## Parameterizable dimensions

- The per-tier totals.

## Applicability boundary

- Two settlements in one start-position context, single-player.

## Not shown by this evidence (does not block reuse)

- Treating the region cap, the preallocated slot records or slot-template routing as proof of current
  capacity.

## Negative knowledge

1. **Attempt**: read a chain-wide `-1` rate of five as "five slots".
   **Observed**: five per tier — ten positions once five tiers existed.
   **Bounded conclusion**: use exact cumulative rows for a fixed count.

## Acceptance test for a new target

- At each primary tier, the settlement shows the intended active and locked slots.

## Dependencies and compatibility

- The start position may preallocate more slot records than the UI exposes; that count is not
  meaningful by itself.

## Provenance

Project runtime A/B (human tester), project building tables, schema inspection of the unlock table.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`custom-primary-settlement-upgrade-tree`](custom-primary-settlement-upgrade-tree.md) — the primary
  chain these rows belong to.
