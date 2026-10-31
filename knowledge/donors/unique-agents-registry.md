# Donor: the unique-agent registry

- **Donor identity**: the tables `unique_agents`, `campaign_group_unique_agents` and
  `unique_agent_pooled_resource_junctions`, with the `agent_subtypes` records of the registered
  agents
- **Observable role**: characters that exist at most once and are spawned rather than generated —
  in vanilla, overwhelmingly heroes

## Uses

| Blueprint | Capability | Status | Mechanism authority | Why |
|---|---|---|---|---|
| [Unique Hero](../blueprints/unique-hero.md) | Campaign identity | `VERIFIED_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) | 59 of 63 registered agents are hero types, and their subtype profile was read |
| [Unique Hero](../blueprints/unique-hero.md) | Faction availability | `VERIFIED_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) — the campaign-group registration, for its verified faction | the campaign-group registrations and the per-faction permission rows of registered agents were counted |
| [Unique Hero](../blueprints/unique-hero.md) | Name, title and description | `VERIFIED_REFERENCE` | [mod-loc-precedence-and-language-neutral-text](../records/mod-loc-precedence-and-language-neutral-text.md); [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) | the registry rows carry the name fields |
| [Unique Hero](../blueprints/unique-hero.md) | Recruitable from the recruitment UI | `CANDIDATE_REFERENCE` | none | one registered agent is flagged as spawnable from the UI; how that reaches the player was not examined |
| [Unique Lord](../blueprints/unique-lord.md) | Campaign identity | `CONTRAST_REFERENCE` | [unique-hero-foundation-and-map-actions](../records/unique-hero-foundation-and-map-actions.md) — for heroes only; the contrast is its point | the registry is overwhelmingly heroes, and none of the five inspected legendary lords is in it: the verified hero route is not their identity route |
| [Pooled Resource](../blueprints/pooled-resource.md) | A character gated by the resource | `CANDIDATE_REFERENCE` | none | one unique agent is joined to a pooled resource; what that junction does was not examined |

## Why structurally relevant

It is the vanilla home of the identity the verified hero route uses, and it shows which characters
vanilla treats as unique agents — so it also tells an agent when that route does not fit a lord
request.

## Evidence actually inspected

First read on 9.0.1, re-read on **9.0.4.0** (Steam build 25961564), 2026-10-31:

- 63 unique agents: 33 champions, 9 wizards, 5 dignitaries, 4 spies, 4 engineers, 4 runesmiths and
  **4 generals**. Every row has spawn behaviour `FACTION_LEADER`; one can be spawned from the UI.
  What `FACTION_LEADER` means here was not examined.
- Each row carries name fields: forename and surname on all 63, clan name and other name on 43.
- The 59 non-general agents' subtypes: none auto-generated, all recruitable, **no** recruitment
  category, loyalty not applicable, a cap of 1 or −1.
- Campaign-group registrations: 122 rows on 9.0.1, 123 on 9.0.4, with base charges of 1 (106) or
  0 (17); 57 agents are registered in one to nine groups, 6 in none. The three groups checked are
  feature groups; two have a culture member criterion, and the third has no faction or culture
  criterion, so what defines its members was not established.
- 61 of the 63 registered subtypes also have per-faction permitted-subtype rows.
- Of 128 subtypes in the `legendary_lords` recruitment category, exactly one is registered here — a
  general. None of the five inspected legendary lords is.
- One junction joins a unique agent to a pooled resource (the Green Knight to Bretonnian chivalry).

## What an agent should inspect

- For a hero: a registered agent of the same agent type and role — its registry row, its
  campaign-group rows and their member criteria, and its per-faction permission rows.
- For a lord request: the four general rows, to see which kinds of lord vanilla does register here.
- For a resource-gated character: the single junction, and what reads it.

## What appears reusable

- For heroes: the registry row, its name fields and campaign-group registration, as the shape the
  mechanism authority builds on.

## Tightly coupled to the vanilla feature

- Each registered character's own acquisition script and campaign groups.

## Explicitly not authorized

- Presenting this registry as the legendary-lord route.
- Reading `spawn_behaviour` or base charges as understood: neither was examined.

## Provenance

Current unique-agent, campaign-group, campaign-group member, permitted-subtype, subtype and
resource-junction data.
