# Donor: the unique-agent registry

- **Donor identity**: the tables `unique_agents`, `campaign_group_unique_agents` and
  `unique_agent_pooled_resource_junctions`
- **Donor status**: `inspected`
- **Observable role**: characters that exist at most once and are spawned by script or the engine,
  not generated
- **Relevant Blueprints**: [Unique Lord](../blueprints/unique-lord.md),
  [Pooled Resource](../blueprints/pooled-resource.md)
- **Capability demonstrated**: **unique registration and scripted spawn**; one case of a unique agent
  tied to a pooled resource

## Why structurally relevant

It shows which characters vanilla treats as unique agents — mostly heroes — and so tells an agent
when this route fits a lord request and when it does not.

## Evidence actually inspected

- 63 unique agents: 33 champions, 9 wizards, 5 dignitaries, 4 spies, 4 engineers, 4 runesmiths,
  **4 generals**.
- Every record has spawn behaviour `FACTION_LEADER`; one of 63 can be spawned from the UI.
- 122 campaign-group registrations with base charges.
- One unique agent is joined to a pooled resource (the Green Knight to Bretonnian chivalry).

## What an agent should inspect

- For a lord: the four general records, to see what kind of lord vanilla registers this way.
- For a resource-gated character: the single resource junction, and what reads it.

## What appears reusable

- The registry and campaign-group registration for a character that must exist once.

## Tightly coupled to the vanilla feature

- Each registered character's own acquisition script.

## Related mechanism owners

- [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md)
- [paid-content-entitlement-gate](../records/paid-content-entitlement-gate.md) — checking ownership
  before spawning a character built on paid content

## Explicitly not authorized

- Treating the registry as the standard legendary-lord route (see
  [legendary-lord-subtype-profile](legendary-lord-subtype-profile.md)).

## Provenance

Current unique-agent, campaign-group and resource-junction data.
