# A fixed two-node teleportation route

- **id**: `two-node-teleportation-route`
- **Observable behaviour**: after a player-triggered choice, portal icons appear at both ends of a fixed
  route, the player can travel through it using the game's own teleportation network, and the route
  is still open after a reload.
- **Authority state**: `active`

## Components

### A. Network, template and two nodes, both opened by one helper

- **status**: `runtime_verified`
- **verified targets**: one source node and one destination node on one mod network
- **observation**: both icons showed; the choice opened both nodes; the player travelled through the
  network; the open state was re-applied after a reload; a completion notice fired once, only after
  the route had actually opened. Producer: human tester.
- **validation date**: 2026-08-22
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. The same route under a third-party campaign with its own campaign key

- **status**: `runtime_verified` for the delivered test plan as a whole
- **verified targets**: the mod's rift network under Immortal Empires Expanded, whose campaign key is
  `cr_combi_expanded`
- **observation**: the user reported the test plan passed: vanilla-campaign regression plus, under the
  third-party campaign, the source icon on turn one, route opening, travel, re-opening after a reload
  and movement preservation. Individual items were not reported separately. Producer: human tester.
- **validation date**: 2026-09-19
- **baseline**: game build `unknown — the source did not state one`; third-party dependency:
  Immortal Empires Expanded as of 2026-07-23 (the source pins a pack identity, not a published
  version number)

## Causal chain

```text
Base route
[static]  teleportation network + node template + source node + destination node
[runtime] activation (here: a dilemma choice) -> one route helper
[runtime]   -> cm:teleportation_network_open_node(source)
[runtime]   -> cm:teleportation_network_open_node(destination)
[runtime]   -> the engine renders both icons and handles travel
[runtime] route-open state persisted -> re-opened on first tick after load

Another campaign key
[static]  teleportation_networks.campaign is ONE foreign key to a campaign name:
          a network exists only in the campaign it names
[runtime] under the third-party campaign the model's campaign key is its own
          (cm:model():campaign_name_key()), while cm:get_campaign_name() still
          returns the vanilla name, because the mod reuses that script folder
[runtime] looking up the base network there returns a null interface
[runtime] a sibling network naming the third-party campaign, with sibling nodes at
          the same coordinates and the same template, resolved at the one open
          call site by the model's campaign key, opens and travels
```

## Mandatory companions

- A travelable route has two opened nodes; a destination icon alone is not a route.
- Every caller goes through the one open helper; nothing else opens nodes.
- Reloads re-open both nodes from persisted state.
- A completion notice sits after the real open succeeds, deduplicated per destination; it never fires
  from a research click or a pending state.
- For another campaign key: every consumer of the **network** key must resolve it per campaign, not
  only the opener. Saved route state keeps the base keys.
- The sibling rows ship in a separate compatibility pack. Inside the main mod the campaign reference
  dangles when the third-party mod is absent, and structural diagnostics block it; a placeholder
  campaign row would register a phantom campaign and collide with the third-party mod's own.

## Parameterizable dimensions

- Node keys, coordinates, the activation, its cost and the completion text.

## Applicability boundary

- Single-player. Coordinates were reusable under the third-party campaign because it keeps the vanilla
  map origin and only widens the map; a different map mod needs its own check.

## Not shown by this evidence (does not block reuse)

- New template visuals, single-node special behaviour, or other campaigns without their own sibling
  and test.
- Multiplayer under the third-party campaign, and runtime safety of a dangling campaign reference.
- Treating dormant catalogue nodes as validated destinations.

## Negative knowledge

1. **Attempt**: an interactable campaign marker plus an area-entered listener plus a scripted teleport.
   **Observed**: the marker stayed invisible across several test rounds.
   **Bounded conclusion**: visible portals use the teleportation-network family.
2. **Attempt**: a single node.
   **Observed**: only a destination, with no travelable source; corrected before testing.
3. **Attempt**: ship the sibling network rows inside the main mod.
   **Observed**: exactly one blocking invalid reference on the campaign column whenever the third-party
   mod is absent.
   **Bounded conclusion**: campaign-bound rows belong in a compatibility pack.
4. **Attempt**: use the script campaign name to detect the third-party campaign.
   **Observed**: it still returns the vanilla name there.
   **Bounded conclusion**: use the model's campaign key.

## Acceptance test for a new target

- Both icons appear; no teleport happens before the choice.
- The player travels through the network.
- After a reload the route is still open and the notice does not repeat.
- Under another campaign key: the same, in that campaign.

## Dependencies and compatibility

- The cross-campaign component depends on the named third-party campaign and ships as a separate
  pack that requires it.

## Provenance

Project runtime observation (human tester), project DB and script source, a user runtime probe of the
null network lookup, inspection of the third-party campaign's campaign and node data (read-only, not
reproduced). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`teleportation-movement-preservation`](teleportation-movement-preservation.md) — keeping a
  character's remaining movement through the route.
