# Donor: the Imperial Supplies milestone bar

- **Donor identity**: `ui/campaign ui/imperial_supplies.twui.xml`, the progress bar of one faction's
  supplies feature
- **Donor status**: `inspected`
- **Observable role**: a top-bar progress track with milestone nodes that change state as a
  resource rises
- **Relevant Blueprints**: [Pooled Resource](../blueprints/pooled-resource.md),
  [Campaign UI Panel](../blueprints/campaign-ui-panel.md)
- **Capability demonstrated**: **milestone presentation** of a pooled resource

## Why structurally relevant

It is a current vanilla example of the milestone-track archetype, and the one mod milestone route
that was verified started from this shell.

## Evidence actually inspected

- The layout file exists in the current UI pack. It contains the donor-bound progress-entry
  callback, and binds a pooled resource through `PooledResourceContext` (three references); which
  resource it binds was not recorded.
- The feature's campaign script does not reference this layout; it mentions imperial supplies only
  as a bonus value.
- Project evidence: that callback is hardwired to its own faction and produced only a capped
  fallback for another faction until replaced by generic position and state expressions.

## What an agent should inspect

- The shell's context list and the callbacks on its entries.
- Whether its nodes come from campaign-group pooled-resource effect records, as the verified mod
  route's nodes do — not checked for this donor.

## What appears reusable

- The context-list-driven node structure, once donor-specific callbacks are replaced.

## Tightly coupled to the vanilla feature

- The progress-entry callback bound to the donor faction's context.

## Related mechanism owners

- [pooled-resource-milestone-nodes](../records/pooled-resource-milestone-nodes.md)

## Explicitly not authorized

- Keeping the donor callback on a clone for another faction.

## Provenance

Current UI pack listing and the layout file itself; the feature's current campaign script; project
milestone record.
