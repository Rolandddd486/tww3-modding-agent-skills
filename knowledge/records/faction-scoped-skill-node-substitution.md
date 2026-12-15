# Faction-scoped substitution of skill-tree nodes on a shared subtype

- **id**: `faction-scoped-skill-node-substitution`
- **Observable behaviour**: characters of one faction see a replaced branch of the skill tree, while
  characters of other factions that share the same subtype keep the original vanilla branch.
- **Authority state**: `active`

## Components

### A. Faction-keyed cloned node set — for characters recruited in game

- **status**: `runtime_verified`
- **verified targets**: five lord subtypes, each with a cloned node set keyed to one faction
- **observation**: newly recruited lords of all five subtypes showed the replaced branch correctly;
  the shared vanilla node set was left untouched. Producer: human tester.
- **validation date**: 2026-09-13
- **baseline**: `unknown — original evidence did not establish a game-version baseline`
- **shape**: the clone follows the pattern of a vanilla affinity set — it **omits** the generic nodes
  it replaces rather than disabling them, keeps a faction-local copy of the shared middle node, and
  adds the new nodes.

### B. Same-cell faction-gated nodes on the shared set — for a start-position character

- **status**: `runtime_verified`
- **verified targets**: one persistent starting leader
- **observation**: adding faction-gated node memberships in the **same cells** as the vanilla nodes,
  on the shared set, produced the correct branch for that character. No vanilla node was disabled, no
  shared row overwritten, no new connection added. Producer: human tester.
- **validation date**: 2026-09-13
- **baseline**: `unknown — original evidence did not establish a game-version baseline`
- **precedent**: the source cites three vanilla pairs where a faction- or character-specific node
  occupies the same cell as a generic one.

### C. Faction-keyed cloned node set — for that same start-position character

- **status**: `runtime_rejected`
- **observation**: the starting leader kept resolving the shared generic set and fell back to the
  vanilla branch, reproduced on turn 1 of a new campaign, while recruited characters did pick up the
  faction set.
- **bounded conclusion**: for a character owned by the campaign start data, faction-set selection did
  not apply. This is **not** evidence that faction-scoped node sets are unsupported in general —
  component A is the counter-example.

### D. Other factions sharing the subtype keep their vanilla branch

- **status**: `static_only`
- **observation**: reachability was checked statically across all affected entries; no per-faction
  runtime test was run.

## Causal chain

```text
recruited characters (component A):
[static]  clone the vanilla node set, keyed to the faction
[static]    = generic items − the replaced branch − the shared middle node
              + a faction-local copy of that middle node + the new nodes
[runtime] -> a newly recruited character of that subtype/faction resolves the faction set

start-position character (component B):
[static]  add faction-gated node memberships on the SHARED set, one per occupied cell,
          referencing the same node rows and connections
[runtime] -> the faction's character shows the substitute node in that cell;
             other factions' characters keep the vanilla node
```

## Mandatory companions

- The shared vanilla set must carry no disabling flag on the replaced branch and no overwrite of the
  shared middle node — that approach is superseded (see the authority lifecycle section).
- Each substitute node carries the faction key and sits in the same cell as the node it replaces.
- The faction set and the shared set reference the same node and connection rows.
- Node cells must be checked against the **active runtime tree**: a structurally valid but
  out-of-range indent silently hides a node.

## Parameterizable dimensions

- The faction key, the subtypes, the replaced branch contents and the new node keys.

## Applicability boundary

- One faction across five lord subtypes plus one start-position character, single-player.
- The characters share vanilla subtypes; this is data-level faction scoping, not per-character
  ownership.

## Not shown by this evidence (does not block reuse)

- Per-character exclusivity on a shared subtype: gating is by faction, so another character of the
  same subtype recruited by the same faction also sees the substitution.
- Specific unit values, veteran-tier filtering, old-save resets or a full save/load matrix: none was
  tested item by item.
- Any claim about the other factions' trees beyond the static reachability check (component D).
- Concluding from component C that faction node sets do not work; its scope is start-position
  characters only.

## Negative knowledge

1. **Attempt**: give a start-position character its branch through a faction-keyed cloned set
   (component C).
   **Observed**: it resolved the shared generic set instead.
   **Bounded conclusion**: use same-cell faction-gated nodes on the shared set for such characters.
   **Does not prove**: that faction sets fail for recruited characters — they work (component A).
2. **Attempt**: disable the replaced branch on the **shared** vanilla set and re-tier the shared
   middle node.
   **Observed**: it worked for the target faction but removed the vanilla branch from every other
   faction using that subtype.
   **Bounded conclusion**: never mutate a shared vanilla set to scope a change to one faction.
3. **Attempt**: place a node at a structurally valid but out-of-range indent.
   **Observed**: the node did not render at all.

## Acceptance test for a new target

- A newly recruited character of each affected subtype shows the substituted branch.
- A start-position character of that faction shows it too (if in scope).
- A character of another faction sharing the subtype still shows the vanilla branch — observed, not
  inferred.
- The substituted nodes are visible in their intended cells in the live tree.

## Dependencies and compatibility

- Depends on the vanilla node set, its cells and its connection rows in the target version.

## Provenance

Project runtime observation (human tester, two accepted candidates and one reproduced failure),
project generator and data source, vanilla precedent inspection. Split from a multi-mechanism source
record; see [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Authority lifecycle

- **Record authority state**: `active` — components A and B are the current routes.
- **One superseded component** is retained below for its evidence.

### D-hist. Disabling the replaced branch on the shared vanilla node set

- **evidence status**: `runtime_verified` (it worked for the target faction)
- **authority state**: `superseded`
- **superseded_by**: components A and B of this record
- **why**: withdrawn on 2026-09-13 because it stripped the vanilla branch from every other faction
  using that subtype. The evidence it earned stands; its authority does not. Do not reuse it.

This is the distinction the vocabulary draws: the route was replaced (`superseded`), not disproven
(`runtime_rejected`, which is what component C is) and not abandoned by a source project
(`retired_source`).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`character-native-trait-grant`](character-native-trait-grant.md) — same historical source.
- [`character-immortality-ui-and-authority-layers`](character-immortality-ui-and-authority-layers.md) — same historical source; its hidden immortality node sits in the same node set.
