# Skill-node prerequisites come only from links

- **id**: `skill-node-prerequisite-links`
- **Observable behaviour**: a skill node in a character's tree stays locked until its prerequisite
  nodes are learned — one specific parent, or any N of several — and renders correctly in the tree.
- **Authority state**: `active`

## Components

### A. A visible tier-0 node given a parent link

- **status**: `runtime_rejected`
- **verified targets**: one visible first-column node with a cross-row required parent
- **observation**: the node stayed purchasable although its required parent was unlearned. Producer:
  human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. A new row starting after the parent's tier, with required and subset-required links

- **status**: `runtime_verified`
- **verified targets**: one new row in one character's tree
- **observation**: a row placed below the endpoint and starting one tier after it, joined by a
  cross-row required link, gated correctly and rendered correctly; four parallel required children
  hung from that root; a final node with four subset-required parents and a required parent count of
  two unlocked after any two of them. Producer: human tester.
- **validation date**: 2026-09-23
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[static]  prerequisites are expressed ONLY by node links: REQUIRED or SUBSET_REQUIRED
          (there is no prerequisite without a connector)
[runtime] a visible node in the first tier is not gated by a parent link
[static]  vanilla never gives a visible first-tier node a real parent; the only
          such rows are self-references
[runtime] a node at a later tier with a cross-row REQUIRED parent is gated
[runtime] SUBSET_REQUIRED parents + required_num_parents = N unlock after any N
          (shape taken from a vanilla node that does the same)
```

## Mandatory companions

- Start a gated row at a tier after its parent's; a first-tier node cannot be gated.
- For "any N of several", use subset-required links and the node's required parent count.

## Parameterizable dimensions

- The parent and child nodes, the number of subset parents, and N.

## Applicability boundary

- One character tree, single-player. A new line may be added to only one of two node sets that share
  the parent node; vanilla does the same.

## Not shown by this evidence (does not block reuse)

- Any other link type or topology.
- Claims about AI purchasing behaviour.

## Negative knowledge

1. **Attempt**: gate a visible first-tier node with a parent link.
   **Observed**: the node stayed purchasable (component A).
   **Bounded conclusion**: move the gated row to a later tier.
   **Does not prove**: anything about hidden nodes.

## Acceptance test for a new target

- The gated node cannot be learned before its parents, and can be learned after.
- An any-N node unlocks after exactly N of its parents.
- The tree renders without overlapping or broken connectors.

## Dependencies and compatibility

- None beyond the skill-node tables.

## Provenance

Project runtime observation (human tester), inspection of vanilla node links and a vanilla donor for
the any-N shape. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`replacing-a-visible-skills-ability-save-safely`](replacing-a-visible-skills-ability-save-safely.md)
  — the other tree-editing finding from the same investigation.
- [`character-skill-table-db-load-closure`](character-skill-table-db-load-closure.md) — loading the
  edited tables at all.
