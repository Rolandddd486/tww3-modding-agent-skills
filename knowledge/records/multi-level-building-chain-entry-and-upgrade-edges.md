# Multi-level building chain: buildable entry and explicit upgrade edges

- **id**: `multi-level-building-chain-entry-and-upgrade-edges`
- **Observable behaviour**: a custom multi-level secondary building chain appears as a construction
  candidate, the campaign opens without crashing, and each tier can be upgraded to the next.
- **Authority state**: `active`

## Components

### A. A multi-level chain needs a buildable lowest-tier entry

- **status**: `runtime_verified`
- **verified targets**: five project economy chains; the repaired chain was previously exposed with
  its lowest tier at tier 3 and no root
- **observation**: the rootless tier-3-only chain caused a native crash when the campaign opened; the
  same chain rebuilt as a complete rooted sequence appeared and did not crash. Identified by a
  runtime A/B between the rootless and rooted shapes. Producer: human tester.
- **validation date**: 2026-06-29 (candidate/source integration)
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Upgrades require an explicit edge per adjacent tier

- **status**: `runtime_verified`
- **verified targets**: the same project economy chains plus other non-town economy upgrades
- **observation**: chains were visible but could not upgrade until an explicit
  `building_upgrades_junction` row existed for every consecutive pair; the level ordinal alone did
  not create the graph. Producer: human tester.
- **validation date**: 2026-07-01
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### C. Reusing a vanilla donor chain requires membership in the faction's effective availability set

- **status**: `runtime_verified` for resource and port donor chains; `runtime_verified` for one
  landmark sentinel only
- **verified targets**: vanilla resource and port chains for a faction that owns a faction-specific
  building-chain availability set; one named landmark chain at one settlement as the landmark
  sentinel
- **observation**: before the repair the faction could not construct resource entries and could show
  transferred port levels with no legal next upgrade; after adding the exact donor chains to the
  faction's existing availability set, construction and upgrade worked. The landmark case was
  confirmed visible and buildable at one settlement. Producer: human tester.
- **validation date**: 2026-08-10 (resource/port), 2026-08-13 (landmark sentinel)
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

## Causal chain

```text
[static]  chain definition -> building_chains + building_levels (root/tier sequence)
[static]  building_instances + culture variants + effects + text
[runtime] explicit building_upgrades_junction row for EVERY consecutive tier pair
             -> without it: chain visible, upgrade impossible
[runtime] lowest exposed tier is a real buildable entry (root)
             -> without it: native crash on campaign open (A/B isolated)
[runtime] for a reused vanilla donor chain, and a faction that owns a faction-specific
          building-chain availability set:
             donor chain present in that availability set
               -> constructible entry level
               -> every adjacent vanilla upgrade edge
               -> eligible target level
[static]  location routing (slot template / chain-set membership) — presence only
```

Location routing is candidate-discovery evidence. It is not evidence of effective delivery: see
negative knowledge.

## Mandatory companions

- Culture/faction variant rows, effects and text for each tier, so the tier is displayable and
  constructible.
- The browser/availability closure that makes the chain a candidate at all (separate capability, not
  owned here).
- For donor reuse: the exact current donor chain, untouched — the repair adds membership, it does not
  clone vanilla chains or edges.

## Parameterizable dimensions

- Tier count, effects, cost and build time, superchain/category assignment.

## Applicability boundary

- Ordinary secondary (non-primary-settlement) chains.
- The verified environment included an installed third-party overhaul providing campaign start data;
  the source records this as an applicability condition for the census and landmark work.
- Landmark effective entry is verified by exactly one positive runtime sentinel plus static routing
  for the rest.

## Not shown by this evidence (does not block reuse)

- Rootless or exception chain shapes, alternate branches, or downgrades.
- Cloning a vanilla landmark, adding a landmark chain to a generic template, or inventing a landmark
  for a location that has none.
- Primary-settlement topology (a different capability).
- Treating the landmark sentinel as proof for the other statically routed landmark locations.

## Negative knowledge

1. **Attempt**: expose a multi-level chain whose lowest tier was tier 3 with no root.
   **Observed**: native crash when the campaign opened; the rooted rebuild of the same content did
   not crash.
   **Bounded conclusion**: for this chain shape, the missing buildable root was the crash cause, not
   its effects.
   **Does not prove**: that every rootless data shape crashes, or anything about landmark chains that
   are natively rootless.
2. **Attempt**: rely on the level ordinal to imply the upgrade graph.
   **Observed**: chains appeared but could not upgrade.
   **Bounded conclusion**: adjacent-tier edges are explicit data, not derived.
   **Does not prove**: anything about downgrade or branching edges, which were not tested.
3. **Attempt**: use a static census of location routing (a settlement template routed to a chain set
   containing a donor chain) as evidence that the faction could build those chains.
   **Observed**: every one of the 28 statically positive landmark locations was a false positive for
   effective delivery once the faction-specific availability set became effective.
   **Bounded conclusion**: route presence is not effective delivery; the faction's availability set is
   a separate mandatory layer.
   **Does not prove**: that the location classification itself was wrong.

## Acceptance test for a new target

- The lowest intended tier is a real construction candidate and the campaign opens without crashing.
- Each tier upgrades from the previous one.
- For donor reuse: the donor entry is constructible **and** has a legal next upgrade.
- Multiple chains enabled together still appear in the correct category and context.

## Dependencies and compatibility

- Verified in an environment with a third-party overhaul supplying campaign start data; re-verify
  without it before claiming vanilla-only applicability.
- Vanilla donor chains must exist in the current game data; the contract adds membership only.

## Provenance

Project runtime observation (human tester, four dates), project generator and source data, current
vanilla data inspection for donor chains and location routing. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
