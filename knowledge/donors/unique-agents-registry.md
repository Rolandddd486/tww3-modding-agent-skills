# Donor: the unique-agent registry

- **Donor identity**: the tables `unique_agents`, `campaign_group_unique_agents` and
  `unique_agent_pooled_resource_junctions`
- **Observable role**: characters that exist at most once and are spawned rather than generated

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Unique Lord](../blueprints/unique-lord.md) | Campaign identity | `CONTRAST_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) — for heroes only; the contrast is its point | the registry is overwhelmingly heroes, and none of five inspected legendary lords is in it: the verified hero route is not the legendary-lord identity route |
| [Pooled Resource](../blueprints/pooled-resource.md) | A character gated by the resource | `CANDIDATE_REFERENCE` | none | one unique agent is joined to a pooled resource; what that junction does was not examined |

## Why structurally relevant

It shows which characters vanilla treats as unique agents, and so tells an agent when this route
does not fit a lord request.

## Evidence actually inspected

- 63 unique agents: 33 champions, 9 wizards, 5 dignitaries, 4 spies, 4 engineers, 4 runesmiths and
  **4 generals**.
- Every record has spawn behaviour `FACTION_LEADER`; one of 63 can be spawned from the UI.
- 122 campaign-group registrations with base charges.
- One junction joins a unique agent to a pooled resource (the Green Knight to Bretonnian chivalry).

## What an agent should inspect

- For a lord request: the four general records, to see which kind of lord vanilla does register here.
- For a resource-gated character: the single junction, and what reads it.

## What appears reusable

- For heroes, see the mechanism authority. For lords, the value is the contrast.

## Tightly coupled to the vanilla feature

- Each registered character's own acquisition script.

## Explicitly not authorized

- Presenting this registry as the legendary-lord route.

## Provenance

Current unique-agent, campaign-group and resource-junction data.
