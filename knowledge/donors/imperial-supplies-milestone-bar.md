# Donor: the Imperial Supplies milestone bar

- **Donor identity**: `ui/campaign ui/imperial_supplies.twui.xml`, the progress bar of one faction's
  supplies feature
- **Observable role**: a progress track with milestone nodes that change state as a resource rises

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Pooled Resource](../blueprints/pooled-resource.md) | Milestone track | `VERIFIED_REFERENCE` | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) | the layout binds a pooled resource and carries the entry callback the verified mod route started from |
| [Campaign UI Panel](../blueprints/campaign-ui-panel.md) | Content and data binding | `VERIFIED_REFERENCE` | [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md) | resource-driven content inside a shell |

## Why structurally relevant

It is a current vanilla example of the milestone-track archetype, and the verified mod milestone
route started from this shell.

## Evidence actually inspected

- The layout exists in the current UI pack. It contains its progress-entry callback and binds a
  pooled resource through `PooledResourceContext` (three references); which resource was not
  recorded.
- The feature's campaign script does not reference this layout; it mentions imperial supplies only
  as a bonus value.

## What an agent should inspect

- The shell's context list and the callbacks on its entries — the mechanism authority says which one
  must not survive a clone, and why.
- Whether its nodes come from campaign-group pooled-resource effect records, as the verified mod
  route's nodes do — not checked for this donor.

## What appears reusable

- The context-list-driven node structure.

## Tightly coupled to the vanilla feature

- Its progress-entry callback, bound to the donor faction.

## Explicitly not authorized

- Keeping the donor's callback on a clone for another faction.

## Provenance

Current UI pack listing and the layout file; the feature's current campaign script.
