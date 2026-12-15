# Vanilla donor / reference entries (prototype)

Navigation knowledge: **where vanilla demonstrates a capability, and what to inspect there**. See
[`ARCHITECTURE_DIRECTION.md`](../../docs/design-history/ARCHITECTURE_DIRECTION.md) §9.

A donor entry is not a mechanism owner, not permission to copy, not a universal architecture, and
not proof that a custom implementation will work.

Every entry here was inspected on game **9.0.1.0** (Steam build 25546563), 2026-09-28, reading the
installed data read-only with the `rpfm_cli` bundle labelled 4.7.109 (binary reports 4.7.4) and
schema `5d841c5`. Three character entries were re-read on **9.0.4.0** (Steam build 25961564),
2026-10-31, with the same tool and schema; each says which facts carry which version. The seven
entries added for the 2026-10-31 Blueprints were inspected on **9.0.4.0** only, from the shipped
database, loc, UI and script packs. Donor facts are version-sensitive; re-inspect current data before
relying on one.
Nothing vanilla is reproduced — only keys, column names, counts and structural relationships.

## Status is per use, not per donor

A donor can serve several capabilities, with different strength for each. Each entry lists its
**uses**: which Blueprint capability it is cited for, the status of that use, and the mechanism
authority for that capability (`none` when no mechanism record owns it). A Blueprint row and the
donor's use row carry the same status.

| Status | Meaning |
|---|---|
| `VERIFIED_REFERENCE` | direct inspection confirms the donor demonstrates the capability it is cited for. The custom implementation is still unverified. |
| `CANDIDATE_REFERENCE` | structural relevance is plausible and partly evidenced, but a material link is not closed |
| `CONTRAST_REFERENCE` | direct evidence shows a similar-looking route does **not** apply, or two structures differ; it guards against wrong reuse and is not an implementation donor |

A `CANDIDATE_REFERENCE` alone does not give a Blueprint row `DONOR_ONLY` coverage.

## What a donor entry owns, and what it must not

A donor entry owns **donor-specific navigation and exemplar facts**: identity, observable role, the
capability shown, why it is structurally relevant, exactly what was inspected, where to inspect it,
what is coupled to its original faction or mechanic, and what cannot be generalised from it. It may
say "vanilla object X has this inspected structure".

**No restating.** A donor entry MUST NOT restate a mechanism's causal contract or negative knowledge
when a canonical mechanism owner already exists. It links the owner in the use's `Mechanism
authority` column and says only why the donor helps an agent inspect that mechanism.

## Where vanilla structural facts live

| Kind of fact | Home |
|---|---|
| true of this one donor ("X contains Y in the inspected structure") | the donor entry |
| a reusable WH3 relationship with its own applicability | a mechanism record |
| a variable structure supported by several donors or mechanisms | a future pattern candidate |

When a donor inspection turns up a fact that looks reusable beyond the donor, the entry records it as
a **`MECHANISM CANDIDATE`** for future knowledge closure, worded to the inspected scope — the
sample, the table and the game version — and never as a rule beyond it. The donor entry does not
grow into a mechanism owner, and no separate "vanilla facts" layer exists.

## Entries

Only donors used by the Blueprints exist here. There is no donor taxonomy.

| Donor | Uses (status) |
|---|---|
| [hud-management-round-buttons](hud-management-round-buttons.md) | panel entry, override compatibility (verified) |
| [hunters-panel](hunters-panel.md) | panel shell, engine registration (candidate) |
| [great-game-rituals-counter](great-game-rituals-counter.md) | panel content binding, resource count on a button (verified) |
| [imperial-supplies-milestone-bar](imperial-supplies-milestone-bar.md) | panel content binding, resource milestone track (verified) |
| [cathay-harmony-resource-widget](cathay-harmony-resource-widget.md) | resource scope behaviour (verified); panel placement and shell, resource HUD value (candidate) |
| [emp-progress-script-driven-resource](emp-progress-script-driven-resource.md) | resource core, factors, script change, reading, script thresholds (verified) |
| [daemon-prince-god-points-threshold-unlocks](daemon-prince-god-points-threshold-unlocks.md) | resource threshold unlocks (verified) |
| [ogre-meat-unit-upkeep-cost](ogre-meat-unit-upkeep-cost.md) | upkeep cost (verified); recruitment cost (contrast); other costs (candidate) |
| [legendary-lord-subtype-profile](legendary-lord-subtype-profile.md) | lord identity, recruitment category (verified); faction availability, recruitable route (candidate); hero identity (contrast) |
| [legendary-character-unlock-framework](legendary-character-unlock-framework.md) | hero creation, availability, duplicate guard, entry routes, AI path, save/load, rank, items, paid content (verified); lord unlock, spawn, army leadership, name (verified — one handler) |
| [unique-agents-registry](unique-agents-registry.md) | hero identity, availability, name (verified); hero UI recruitment (candidate); lord identity (contrast); resource-gated character (candidate) |
| [daemonettes-unit-footprint](daemonettes-unit-footprint.md) | unit identity, entity, card, text, military eligibility, building recruitment, costs, recruitment lock, Custom Battle, paid content, intrinsic abilities (verified); AI use (candidate) |
| [slaanesh-barracks-chain](slaanesh-barracks-chain.md) | chain, edges, browser, availability, slot, presentation, cost, tier requirement, recruitment, AI construction (verified); pooled-resource cost (candidate) |
| [slaanesh-technology-tree](slaanesh-technology-tree.md) | tree scoping, tab visibility, links, cost, building gate, effects, icons (verified); script lock (candidate) |
| [mission-data-and-mission-manager](mission-data-and-mission-manager.md) | definition, objective, script construction, scripted condition, reward, failure, wording, issuer (verified); save and load (candidate) |
| [azazel-skill-node-set](azazel-skill-node-set.md) | node set, cells, links, rank gate, character and own-army effects, hidden skills (verified) |
| [mercenary-pool-structure](mercenary-pool-structure.md) | pool data, registration, stock, rank restrictions, replenishment, unit acquisition (verified); panel text (candidate) |
| [slow-death-contact-phase](slow-death-contact-phase.md) | contact state for a unit set, on the bearer's attacks, on ammunition; ability payload (verified) |
| [playable-faction-footprint](playable-faction-footprint.md) | faction identity, leader card, description and effects, paid content (verified); selectable (candidate) |
