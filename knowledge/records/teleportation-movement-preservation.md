# Keeping remaining movement through a teleportation network

- **id**: `teleportation-movement-preservation`
- **Observable behaviour**: a specific character who travels through a teleportation network arrives
  with the same share of campaign movement she had left before travelling, rather than the reduced
  amount the network normally leaves.
- **Authority state**: `active`

## Components

### A. Snapshot on interaction start, restore on successful completion

- **status**: `runtime_verified`
- **verified targets**: one character, one successful traversal of one network
- **observation**: the user confirmed remaining movement was usable after travelling. Producer: human
  tester.
- **validation date**: 2026-08-31
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. The network gate resolved per campaign

- **status**: `runtime_verified` as part of a combined test plan
- **observation**: under a third-party campaign with its own network key, a constant network gate
  classified the sibling network as unrelated and preservation silently stopped; resolving the gate
  per campaign was part of the plan the user reported as passed. Producer: human tester.
- **validation date**: 2026-09-19
- **baseline**: see the related teleportation-route record

### C. Failed or cancelled travel, repeated travel, other characters

- **status**: `runtime_pending`
- **observation**: only one successful traversal was observed. Failed or cancelled movement, repeated
  traversal, ordinary-lord isolation, forces with embedded heroes, hostile territory and a full
  percentage matrix remain open.

## Causal chain

```text
[static]  bind the character's persistent identity (family-member id) after
          validating the subtype
[runtime] TeleportationNetworkCharacterInteractionStarted: require that identity
          and the network key; snapshot action_points_remaining_percent() and the turn
[runtime] TeleportationNetworkMoveCompleted: consume the snapshot FIRST, then
          require the same identity, network, turn, and success() == true
[runtime] after a short callback:
          cm:replenish_action_points("character_cqi:<cqi>", snapshot / 100)
```

## Mandatory companions

- Gate on both identity and network; faction, subtype or agent type alone is not enough.
- Consume the snapshot before validating, so a failed or mismatched completion cannot reuse it.
- The snapshot turn must equal the completion turn.
- Use the fractional restore. The one-argument overload fully replenishes, which is a different
  capability.
- Do not modify the network, its node costs or ordinary lords' behaviour to deliver this.

## Parameterizable dimensions

- The character identity and the network key (resolved per campaign where needed).

## Applicability boundary

- One character, one network, single-player.

## Not shown by this evidence (does not block reuse)

- Full replenishment, other networks, generic teleport systems, and every case in component C.

## Negative knowledge

1. **Attempt**: keep the network gate as a constant when another campaign uses a sibling network.
   **Observed**: preservation silently stopped.
   **Bounded conclusion**: every consumer of the network key resolves it per campaign.

## Acceptance test for a new target

- After one successful traversal, the character's remaining movement equals the pre-travel share.
- Movement spent before travelling is not refunded.
- Other characters travelling the same network are unaffected.
- A failed or cancelled travel does not restore anything.

## Dependencies and compatibility

- None beyond the network events and the campaign-manager call named.

## Provenance

Project runtime observation (human tester), project script source. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`two-node-teleportation-route`](two-node-teleportation-route.md) — the route this character travels.
