# Migration manifest

> **History, not instructions.** This file records how the kit's knowledge was extracted from the
> project it came from. Paths, packs, commits and "awaiting" items here belong to that project;
> nothing in it is a task for you or your agent. See [README](README.md).

What this prototype took from which source, and what was removed on the way.

## Sources

| Logical source | What it is | State used |
|---|---|---|
| private staging source | A private repository holding source material and the generalization audit (workflow audit, portability matrix, architecture proposal) extracted from one mod project | commit `dec347807677a4e23ae4f880de131692830c793d` |
| canonical mod project | The living mod project that produced the knowledge | commit `0da29e2764dfbd400234c581c6afb060a514db90`, working tree carrying unrelated uncommitted work |

Both sources were read-only for this migration. Where a record differed between them, the canonical
project's newer version was used and the difference is noted below. Two pilot sources were newer in
the canonical project than in the staging copy.

The canonical project is actively developed: another session advanced it past the state recorded
above while this prototype was being written. Those later commits were unrelated to the migrated
records except for committing one finding that this migration had already taken from the working
tree.

## Workflow and schema

| Public item | Source | Source path | Source state | Audit classification | Transformation | Removed project/private material | Remaining provenance risk |
|---|---|---|---|---|---|---|---|
| `workflow/skills/twwh3-validated-path-reuse/SKILL.md` | private staging source | canonical reuse Skill | staging `dec3478` | mostly `KEEP_GENERIC` / `GENERALIZE` | Rewritten around two axes and match classes; shared rules moved out to `workflow/shared/`; one project incident section dropped | Curated course routing, project knowledge paths, project audit link, tool-vendor mandates, deployment rules, agent-product wording, implicit acceptance rule | None identified |
| `workflow/skills/twwh3-mechanism-discovery/SKILL.md` | private staging source | canonical discovery Skill | staging `dec3478` | mostly `KEEP_GENERIC` | Rewritten; shared rules referenced; layer accounting and probe discipline kept | Same as above, plus project-specific tooltip incident and project-first search paths | None identified |
| `workflow/shared/evidence-and-status.md` | private staging source | both Skills + recipe template + project rules | staging `dec3478` | `KEEP_GENERIC` + schema finding | De-duplicated into one document; status vocabulary normalized to six values | 14+ inconsistent status spellings, project status-log conventions | None identified |
| `workflow/shared/validation-model.md` | private staging source | project rules + both Skills | staging `dec3478` | `GENERALIZE` (validator ban kept absolute by user decision) | De-duplicated; tool-neutral wording; validator prohibition kept non-negotiable | Named local tooling, pinned versions, install paths, deployment authorizations | None identified |
| `workflow/shared/knowledge-closure.md` | private staging source | duplicated closure sections in both Skills | staging `dec3478` | `GENERALIZE` | De-duplicated into one document | Project library paths, curated-corpus promotion machinery | None identified |
| `workflow/shared/external-evidence-and-donors.md` | private staging source | discovery Skill reference file | staging `dec3478` | `GENERALIZE` | Source ordering made type-based; donor fallback kept | Named guide sites, curated course as privileged source, agent-product permission wording | None identified |
| `schemas/knowledge-record.md` | private staging source | audit schema findings + recipe template | staging `dec3478` | schema proposal | Implemented as a concrete record shape with per-component status | Project maintenance rules, routing labels, chronology fields | None identified |
| `schemas/reuse-decision-record.md` | private staging source | reuse Skill decision template | staging `dec3478` | `GENERALIZE` | Rewritten; two-axis result made explicit; validator line added | Project tool names, curated-corpus fields | None identified |

## Pilot knowledge records

| Public record | Source | Source path | Source state | Audit classification | Prototype classification | Transformation | Removed project/private material | Remaining provenance risk |
|---|---|---|---|---|---|---|---|---|
| `post-battle-target-identity-from-pending-battle-cache` | canonical mod project | `docs/validated_paths/campaign_systems/dual_condition_target_task.md` | canonical `0da29e2` (newer than the staging copy, which still prescribes the superseded runtime-table snapshot) | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | Extracted the identity-rebuild contract and the two-flag gate; dropped the project's panel refresh, reward chain and target registry | Project alias registry, panel/reward business, status-log line citations, commit ids, log file names | Depends on a campaign-manager cache behaviour that should be re-verified per game version |
| `multi-level-building-chain-entry-and-upgrade-edges` | canonical mod project | `docs/validated_paths/buildings/rooted_multilevel_building_chain.md` | canonical `0da29e2` (same as staging) | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | Kept root/edge/availability components and the census false-positive finding; dropped coverage-lifecycle policy, helper commands, chain names | Project chain and set keys, region names, helper command, generator name, status-log citations, removed validator names | Evidence environment included a third-party campaign overhaul; noted in the record |
| `custom-unit-to-settlement-garrison-delivery` | canonical mod project | `docs/validated_paths/campaign_systems/custom_battle_unit_to_campaign_garrison.md` | canonical `0da29e2` (same as staging) | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | Kept the delivery chain, separation of custom-battle access from campaign eligibility, and the cap observation with its unknown | Project unit keys, faction group key, building tier maps, priority values as requirements, removed validator names | None identified |
| `agent-skill-to-parent-army-ability-or-attribute` | canonical mod project | `docs/validated_paths/effects/hero_armywide_ability_attribute_delivery.md` | canonical `0da29e2` (same as staging) | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | Kept both branches, the scope, and the wrapper failure; character names replaced by role descriptions; effect keys retained as causal identifiers | Character names, project design-authority references | Effect keys not re-verified against a current installation; flagged inside the record |
| `mod-loc-precedence-and-language-neutral-text` | canonical mod project | `docs/validated_paths/tooling/localisation_translation_patch_and_loc_precedence.md` | canonical `0da29e2` (same as staging) | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | Kept precedence, language-neutrality and the patch architecture as a bounded contract; builder scripts described as roles only | Project pack names, patch prefix as a fixed value, builder paths, release checklist, project text-helper name | Tooling fact is tied to one pack-tool version; stated in the record |
| `static-hud-entry-to-persistent-panel-lifecycle` | canonical mod project | `docs/validated_paths/ui/project_owned_static_hud_persistent_panel_lifecycle.md` | canonical `0da29e2` (same as staging) | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | Kept the lifecycle contract, the optional modal branch and three rejected routes; described the whole-file override as a transformation only | Panel and button component ids, panel content, build hashes, checkpoint commit ids, peer-panel target details | Depends on a whole-file override of a game layout file; the override itself is game content and is never distributed |
| `native-panel-card-hiding-by-exact-component-id` | canonical mod project | `docs/validated_paths/ui/native_ror_exact_component_filter.md` | canonical `0da29e2` working tree, newer than the staging copy: it adds the recursive-traversal crash finding (committed in the canonical project during this round) | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | Kept the bounded lookup/hide component, its pending lifecycle, and four negative findings including the traversal crash; dropped the target registry of vanilla unit keys | Ten vanilla unit keys, project unit keys, pack hash, removed validator names, third-party donor reference | Hierarchy path and id derivation are patch-sensitive; stated in the record |
| `character-skill-table-db-load-closure` | canonical mod project | `docs/validated_paths/entities/corrupted_hero_skill_tree_db_load_closure.md` | canonical `0da29e2` (same as staging) | `PORTABLE_NEGATIVE_KNOWLEDGE` | `PORTABLE_NEGATIVE_KNOWLEDGE` | Kept the loader-rejection findings, the composite-identity reading, the protected-slice rule and the static-is-not-load finding | Character names, pack SHA-256, build/diagnostics paths, repair helper name, removed validator names | Consumer-id finding is tied to the schema of that date |

## Candidates considered and not selected

| Candidate | Audit class | Why not selected now |
|---|---|---|
| `faction_pooled_resource_state_view` | `PORTABLE_CAUSAL_CONTRACT` | Clean and portable; dropped only to keep the pilot at eight while covering the campaign-panel routing test. First candidate for the next batch. |
| `campaign_select_faction_description_and_effects`, `campaign_select_isolated_lord_effect`, `campaign_select_card_image_specs`, `mixer_campaign_select_starting_unit_override` | component | All were verified with a third-party front-end layout active; they need re-verification or an explicit dependency statement first. |
| `corrupted_hero_portrait_v4` | `PORTABLE_CAUSAL_CONTRACT` | Strong, but one verified target and a version-sensitive binary format; wanted more domain spread first. |
| `precontact_diplomatic_attitude_observability`, `HELLEBRON…REJECTED` | `PORTABLE_NEGATIVE_KNOWLEDGE` | Good negative knowledge; one carries local result paths to strip, the other rests on two samples. |
| `dynamic_pooled_resource_milestones` | `PORTABLE_CAUSAL_CONTRACT` | Pattern attributed to third-party mods; attribution needs settling first. |
| `rpfm_server_resource_pressure`, `authoring_route_selection`, `mod_pack_build_and_load` | tooling / needs-more-evidence | Tooling-shaped; this prototype deliberately migrates no tooling layer. |
| Project-only records (benchmark harness, faction-specific elite/task systems, presentation record) | `PROJECT_ONLY` | Not public knowledge. |

## Removed by policy from every migrated item

Local absolute paths, account names, deployment destinations and authorizations, pack hashes, commit
ids as mechanism evidence, status-log line citations, removed validator names as active requirements,
internal research-export paths, task chronology, balance values, and the mod's own business
terminology. Commit ids appear in this manifest as migration provenance only.

Kept where causal: game table, column, API, event and effect key names, scopes, pack path patterns,
UI hierarchy roles. No bulk game content (rows, script bodies, layout files, decoded structures,
assets or packs) was copied.

## External sources

The eight pilot records rest on project runtime observation, project source, and inspection of
current game data. None of their published claims depends on an external third-party source, so no
`SOURCES.md` was created in this round.

## Batch 2 — schema/routing/provenance stress test

### Frozen source baselines

- `batch_2_staging_baseline`: private staging source, commit `dec347807677a4e23ae4f880de131692830c793d`
  (clean tree). Unchanged for the whole batch.
- `batch_2_canonical_baseline`: canonical mod project, commit `c4efcb7e775bdcea4e4937608f916d8c53911fb8`
  (its working tree carried unrelated uncommitted work, which was not used).

Every Batch 2 item was read from one of those two frozen commits. The canonical project is actively
developed and had already advanced between Batch 1 and this batch; newer canonical content was **not**
adopted after the freeze. Two batch-relevant cases:

- `tooling/rpfm_server_resource_pressure.md` no longer exists at the canonical baseline — the source
  project retired it. Migrated from the **staging** baseline, and recorded as `retired_source`
  (see the schema-refinement note below).
- `ui/custom_skill_technology_ability_presentation.md` is uncommitted in the canonical project, so it
  has no deterministic canonical snapshot. Migrated from the **staging** baseline.

### Migrated records

| Public record | Frozen source | Source path | Audit class | Prototype class | Split? | Project material removed | CA-derived removed | Third-party removed | Unresolved provenance risk | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| `faction-mercenary-pool-entry-registration-and-stock` | canonical `c4efcb7` | `docs/validated_paths/campaign_systems/faction_mercenary_reinforcement_pool.md` | `PORTABLE_COMPONENT` (+ strong negative) | `PORTABLE_COMPONENT` | no | pool/unit/faction keys, project UI text, status-log citations, commit ids | none present | none present | none identified | Four component statuses in one record; the source's implicit acceptance is recorded as an explicit `runtime_pending` |
| `scripted-factionwide-effect-bundle-reconcile` | canonical `c4efcb7` | `docs/validated_paths/effects/dynamic_factionwide_upkeep_bundle.md` | `PORTABLE_COMPONENT` (+ negative) | `PORTABLE_COMPONENT` | no | building keys, balance values, status-log citations, removed validator name | none present | none present | the failed direct route's cause was never isolated; published as context-bound | Measured in-game values kept as evidence for the verified component |
| `skill-to-ancillary-direct-equip` | canonical `c4efcb7` | `docs/validated_paths/entities/personal_artifact_direct_equip.md` | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` **with an explicit confound** | no | character and item keys, migration manifest path, project batch narrative | none present | none present | junction-only behaviour never isolated from the script fallback | Substantive downgrade: the confound is now a status qualifier, not a footnote |
| `frontend-campaign-select-faction-effects` | canonical `c4efcb7` | `docs/validated_paths/ui/campaign_select_faction_description_and_effects.md` | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT`, third-party-context bound | no | leader/bundle/subtype keys, pack hash | vanilla icon file names kept (causal); no rows or assets | third-party mod named as environment and as one comparable donor; no content reproduced | dependency believed environmental but **not isolated** — never tested without that mod | Third-party stress case |
| `pre-contact-diplomatic-attitude-observability` | canonical `c4efcb7` | `docs/validated_paths/campaign_systems/precontact_diplomatic_attitude_observability.md` | `PORTABLE_NEGATIVE_KNOWLEDGE` | `PORTABLE_NEGATIVE_KNOWLEDGE` | no | target registry, local temp result-file paths, harness run ids | none present | none present | none identified | First migrated record whose producer is an automated harness |
| `pack-tool-service-resource-pressure` | staging `dec3478` | `docs/validated_paths/tooling/rpfm_server_resource_pressure.md` | `NEEDS_MORE_EVIDENCE` | tooling knowledge, `runtime_workaround` | no | pack hashes, process id, port, tool command, project paths | none present | none present | mechanism unresolved by design | Exercises `runtime_workaround` as evidence and `retired_source` as authority; retired at the canonical baseline |
| `skill-and-technology-presentation-candidate` | staging `dec3478` | `docs/validated_paths/ui/custom_skill_technology_ability_presentation.md` | `PROJECT_ONLY` | `static_only` knowledge, published with no behaviour claim | no | character/ability keys, pack hash, deployment target, checkpoint id, project design policy | vanilla icon dimensions and one vanilla layout role kept (causal); no assets | none present | none identified | Usefulness upgrade, not an evidence upgrade |
| `character-native-trait-grant` | canonical `c4efcb7` | `docs/validated_paths/entities/abaysha_native_trait_and_skill_tree.md` | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | **yes — split 1 of 3** | character name, faction key, project table paths | none present | none present | none identified | See split decision below |
| `character-immortality-ui-and-authority-layers` | canonical `c4efcb7` | same source | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | **yes — split 2 of 3** | character name, node-set key | vanilla immortality skill key kept (causal) | none present | none identified | See split decision below |
| `faction-scoped-skill-node-substitution` | canonical `c4efcb7` | same source | `PORTABLE_COMPONENT` (+ negative) | `PORTABLE_COMPONENT` (+ negative, + a superseded component) | **yes — split 3 of 3** | character/faction/node keys, generator and manifest names, checkpoint paths, pack hashes | vanilla subtype and precedent node keys kept (causal) | none present | none identified | Carries the batch's superseded contract, kept as a historical component with a named successor |

### Split decision for the multi-mechanism source

The source record for one character's trait and skill tree contains at least eight separable claims:

| Claim in the source | Outcome |
|---|---|
| Four-table native trait plus scripted grant, bound to persistent identity | public record 1 |
| Two-layer immortality (allocated skill plus engine call) | public record 2 |
| Faction-scoped node substitution: cloned set, same-cell gated nodes, superseded shared-set disabling, start-position failure | public record 3 |
| Personal node placement and the invisible out-of-range indent finding | folded into record 3 as a mandatory companion — it is a property of placing nodes in a live tree |
| Spell-line endpoint override on an existing node | **not migrated**: a single line of evidence with no separate acceptance test; it would be a thin record |
| Ward-save bundle scaled by embedded characters | **not migrated**: project business logic tied to that mod's own systems |
| Character-specific second title line (two rejected routes) | **not migrated**: a different mechanism (character naming/UI titles) driven by a cosmetic project requirement; the rejection is real but belongs to a naming record that does not exist yet |
| Cross-faction reachability of the vanilla branch | folded into record 3 as a `static_only` component |

The source file boundary was deliberately not preserved: it was one document because it described one
character, not because it described one mechanism.

### Candidates considered and rejected in Batch 2

| Candidate | Why rejected |
|---|---|
| `ui/native_campaign_introduction.md` | A genuine component plus four failed candidates, but the source states that several material variables changed at once, so the failure boundary is weak. Kept for a later batch where that ambiguity can be stated carefully. |
| `faction_pooled_resource_state_view` | Clean and portable, but this batch deliberately favoured difficult evidence. Still the obvious next clean migration. |
| `corrupted_hero_artifact_skill_display_and_grant` | Mixed status is useful, but the cause of one repair is unknown in the source and it overlaps the direct-equip record already migrated. |
| Remaining project-only records (benchmark harness, faction elite and task systems) | Not public knowledge. |

### Removed by policy from every Batch 2 item

Same rules as Batch 1: no local paths, account names, deployment targets, pack hashes, commit ids as
mechanism evidence, status-log citations, removed validator names, internal research paths, task
chronology, balance values or project business terminology. Real game identifiers were kept where
causal. No bulk game content and no third-party content were copied.

### External sources

No Batch 2 record depends on an external third-party source for a published claim. One record names a
third-party mod as the **environment** its evidence came from, and one names another mod as a
comparable donor that was inspected; neither reproduces content. `provenance/SOURCES.md` is therefore
still not needed.

## Schema refinement after Batch 2 (no new source material)

This pass changed how the existing 18 records are expressed. It read no new source material,
migrated no new record, and did not revisit the frozen baselines `dec3478` and `c4efcb7`; every
source fact above stands.

- Evidence status and authority state became two independent fields. `superseded` left the evidence
  vocabulary and became an authority state, so the two lifecycle cases in the table above are now
  distinguished: `pack-tool-service-resource-pressure` is `retired_source` with no successor, and
  `faction-scoped-skill-node-substitution` keeps a `superseded` **component** whose successor is
  named inside the record. Neither record's evidence changed.
- Every record gained an explicit `Authority state`. Seventeen are `active`, one is `retired_source`,
  and no whole record is `superseded`.
- Component evidence entries gained an environment baseline. For records migrated in Batch 1 and
  Batch 2 the baseline is `unknown`, because the frozen sources did not record a game version. No
  baseline was inferred from a date, a tool version or a current install; the rule applies forward.
- Five records gained a `Related records` navigation section, which asserts no dependency. The three
  records split from one source are cross-linked this way.

## Batch 3 — final bounded stress batch

### Frozen baselines

- Staging: `dec3478` (unchanged since Batch 2; the repository was re-read read-only for this batch).
- Canonical: `98923e69`. The canonical project advanced from Batch 2's `c4efcb7` between batches;
  this batch froze the new head at task start and read every source with `git show <commit>:<path>`.
  Neither source repository was written.

Every Batch 3 item was read from the canonical baseline. Nothing was taken from a working tree, and
no newer canonical commit was adopted after the freeze.

### Migrated records

| Public owner | Frozen source | Audit class then | Prototype class now | Split / downgrade | Project material removed | Notes |
|---|---|---|---|---|---|---|
| `pooled-resource-truth-and-view-reconcile` | `campaign_systems/faction_pooled_resource_state_view.md` | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | no | resource/factor keys, counted object class, thresholds, commit ids, status-log line citations | The audit's "obvious next clean migration"; kept as a contract because truth/view separation, stable-key dedupe and delta reconciliation were all exercised |
| `pooled-resource-milestone-nodes` | `ui/dynamic_pooled_resource_milestones.md` | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_COMPONENT` | **downgraded** | resource keys, node text, shell path, donor audit paths | Downgraded: the position expression is derived from a 0–100 scale and other scales were never retested |
| `hud-button-numeric-badge` | `ui/native_round_button_resource_badge.md` | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | component ids, resource key, generator name, accepted pack and HUD hashes | Depends on the same whole-file HUD override as the panel record; the override is never shipped |
| `first-tick-one-shot-unit-grant` | `campaign_systems/initial_scripted_reinforcement.md` | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | unit keys, faction key, script and document paths, commit id | Chosen for vocabulary collision with the mercenary-pool record |
| `true-recruitment-mission-objective` | `campaign_systems/formal_recruit_mission_reward.md` | `PORTABLE_CAUSAL_CONTRACT` (base) | `PORTABLE_CAUSAL_CONTRACT` | no | mission/unit keys, reward resource, panel business, status-log citations, commit ids | The source's own extension section is carried as an explicit `static_only` component rather than dropped |
| `technology-research-to-visible-character-trait` | `ui/exclusive_technology_trait_presentation.md` | not in the audit (created after it) | `PORTABLE_CAUSAL_CONTRACT` | no | character and technology keys, script table names, design-rule and implementation-record paths, log ids, project text | Newest source in the library; carries the batch's only ten-target runtime observation |
| `paid-content-entitlement-gate` | `campaign_systems/dlc_ownership_grant_gate.md` | not in the audit (created after it) | `PORTABLE_CAUSAL_CONTRACT` (entitled path) | no | validator name and command, snapshot paths, pack hash, deployment target, project registry names, audit section numbers | The source's build-time validator is described as a project detail only; this library does not recommend recreating it |
| `game-update-compatibility-rebase` | `tooling/game_update_compatibility_rebase.md` | not in the audit (created after it) | `TOOLING_KNOWLEDGE` → published as portable procedure | no | generator and manifest file names, project table names, build candidate hash, event-record path, third-party mod names | **The library's first record with a real environment baseline** |
| `lua-plain-string-find-engine-corruption` | `tooling/wh3_lua_plain_string_find.md` | not in the audit (created after it) | `PORTABLE_NEGATIVE_KNOWLEDGE` | no | script paths, log file names, project unit keys, remaining-occurrence list | Isolated by a genuine A/B; the game's own commented-out call is corroboration, not a second observation |
| `scripted-battle-milestone-friendly-buff` | `effects/scripted_battle_milestone_unit_ability.md` | not in the audit (created after it) | `PORTABLE_COMPONENT` | no | character and ability keys, script path, log ids, project value tables | Keeps the rejected and defective routes as components rather than footnotes |
| `passive-ability-activation-gating` | `effects/passive_ability_activation_gate_and_rearm.md` | not in the audit (created after it) | `PORTABLE_CAUSAL_CONTRACT` (semantics) + negative | **split**: only the vanilla semantics, the re-arm rule, the negative conclusion and the withdrawn diagnosis were taken; the source's large open investigation log, community-sourced items and per-target probes were not | project probe chronology, log ids, community-sourced claims, unresolved project-target state | Carries the batch's cross-record supersession, and the batch's one schema representation failure |

### Correction to a Batch 1 record

`agent-skill-to-parent-army-ability-or-attribute` was migrated in Batch 1 from a canonical snapshot
that predated a source withdrawal made on 2026-09-21. It therefore published a claim the source had
retracted: that the ability branch's unit-set wrapper route had failed and a direct unit-ability
consumer had repaired it. At the frozen Batch 3 baseline the source states the opposite — the route
that passed **is** the game's own unit-set wrapper, and no direct consumer exists for that effect.

The record's causal chain, mandatory companions, negative knowledge and "not authorized" list were
corrected against the frozen baseline, and a `Correction` section records what was withdrawn and
why. The runtime evidence itself (two heroes, one observation each, 2026-07-26) is unchanged. This
is a cross-batch reconciliation of one record against this batch's frozen baseline, not adoption of
newer canonical content generally.

### Candidates considered and not migrated

| Candidate | Why not |
|---|---|
| `ui/campaign_select_isolated_lord_effect.md` | A clean neighbour of an already-migrated record, but it would add a third record bound to the same third-party front-end host without testing anything the batch does not already test. Deferred, not rejected. |
| `ui/campaign_select_card_image_specs.md` | Same cluster; its second component is evidence-thin (one attempt that did not pass) and its geometry is host-specific. |
| `effects/technology_gated_conditional_unit_attribute.md` | A genuine neighbour — technology → hidden carrier skill → **direct** unit-ability consumer — and the clearest contrast with the corrected parent-army record. Left for bulk migration to keep this batch's size honest; noted here because it is the first candidate a reader of the corrected record will want. |
| `entities/corrupted_hero_entity_foundation.md` | Would improve the hero map, but the source is explicit that generality beyond two objects and the wound/recovery lifecycle are unproven; migrating it risks reading like hero-creation coverage. |
| The open investigation half of `passive_ability_activation_gate_and_rearm.md` | Live, unresolved project debugging with community-sourced items; not public knowledge. |

### Removed by policy from every Batch 3 item

Same rules as earlier batches. In addition: one source names a build-time validator as a release
gate; the validator name and command were removed and the causal requirement kept, because this
library forbids recommending persistent feature validators. One source records accepted pack and
file hashes; all were removed. Third-party mods are named only where they bound the evidence, with
no content reproduced.

## Bulk migration — reconciliation against the frozen baseline

### Frozen bulk-migration baselines

- `bulk_staging_baseline`: `dec3478` — unchanged since Batch 2, clean.
- `bulk_canonical_baseline`: `98923e69` — the same commit Batch 3 froze. The canonical project did
  not advance between Batch 3 and this phase; its uncommitted working tree is the owner's own work
  and was never read.

Every existing record was re-read against these two commits before any new record was migrated.
Records migrated in Batch 3 were read from `98923e69` itself and are current by construction.

### Classification of the 29 existing records

| Public record | Migrated from | Source change since migration | Classification | Action |
|---|---|---|---|---|
| `post-battle-target-identity-from-pending-battle-cache` | canonical `0da29e2` | none | `CURRENT` | — |
| `multi-level-building-chain-entry-and-upgrade-edges` | canonical `0da29e2` | none | `CURRENT` | — |
| `custom-unit-to-settlement-garrison-delivery` | canonical `0da29e2` | none | `CURRENT` | — |
| `agent-skill-to-parent-army-ability-or-attribute` | canonical `0da29e2` | withdrawn consumer-chain claim | `CURRENT` (corrected in Batch 3 against this same baseline) | — |
| `mod-loc-precedence-and-language-neutral-text` | canonical `0da29e2` | new runtime observation: path-order precedence also governs duplicate keys inside one pack | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | enriched: component D, negative item 4 |
| `static-hud-entry-to-persistent-panel-lifecycle` | canonical `0da29e2` | runtime re-validation after Update 9.0, with generator re-audit | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | enriched: component C (known game baseline), negative item 4 |
| `native-panel-card-hiding-by-exact-component-id` | canonical `0da29e2` working tree | read-only pre/post-filter observer runtime PASS; acceptance design revised; origin of inherited cards established; source still lists later lifecycles as pending | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | enriched: component C, acceptance note, dependency note, negative item 5; component B deliberately **not** promoted |
| `character-skill-table-db-load-closure` | canonical `0da29e2` | two new runtime findings about skill-tree topology and save safety | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | none here; the findings are a different mechanism and go to the inventory |
| `faction-mercenary-pool-entry-registration-and-stock` | canonical `c4efcb7` | own source unchanged; a neighbouring source recorded a crash on the repeated singular add and a model/card separation | `PUBLIC_RECORD_NEEDS_CORRECTION` | corrected: components F and G, negative item 5 bounded, item 8 added, `Correction` section |
| `scripted-factionwide-effect-bundle-reconcile` | canonical `c4efcb7` | none | `CURRENT` | — |
| `skill-to-ancillary-direct-equip` | canonical `c4efcb7` | scripted grant on a hidden carrier node runtime PASS; two rejected configurations | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | enriched: component D, negative items 3–4; component A's confound kept |
| `frontend-campaign-select-faction-effects` | canonical `c4efcb7` | none | `CURRENT` | — |
| `pre-contact-diplomatic-attitude-observability` | canonical `c4efcb7` | none | `CURRENT` | — |
| `pack-tool-service-resource-pressure` | staging `dec3478` | source still absent at canonical | `SOURCE_NO_LONGER_ACTIVE` | none; already `retired_source` (see note) |
| `skill-and-technology-presentation-candidate` | staging `dec3478` | now committed at canonical; adds a runtime-verified ability-tooltip section | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | none here; the new section is a different capability and goes to the inventory |
| `character-native-trait-grant` | canonical `c4efcb7` | only an unmigrated section changed (a failed effect-bundle route replaced by a dynamic trait) | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | none; the dynamic trait goes to the inventory |
| `character-immortality-ui-and-authority-layers` | canonical `c4efcb7` | same | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | none |
| `faction-scoped-skill-node-substitution` | canonical `c4efcb7` | same | `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` | none |
| the eleven Batch 3 records | canonical `98923e69` | — | `CURRENT` | — |

Totals: `CURRENT` 18, `PUBLIC_RECORD_NEEDS_CORRECTION` 1, `SOURCE_CHANGED_BUT_PUBLIC_CONTRACT_UNCHANGED` 9,
`SOURCE_NO_LONGER_ACTIVE` 1, `UNRESOLVED` 0.

### Why the one correction was a correction

The mercenary-pool record said that repeating the singular add for an existing entry "did not
increase" stock. That was true for its test, but a reader would take it as harmless. The frozen
baseline records the same repeated call crashing the game on a game-shipped entry whose card existed.
The source for that observation is a neighbouring record (`ui/native_ror_exact_component_filter.md`),
not the pool record itself — reconciliation by source file alone would have missed it.

### Notes

- `pack-tool-service-resource-pressure`: at the frozen baseline the project's governance file records
  a second, different symptom attributed to the same idle service (an allocation failure during
  dependency generation). Governance is not a knowledge owner and the mechanism is still unexplained,
  so this is recorded here as provenance only; the public record stays `retired_source`.
- The Batch 1 card-hiding record had been migrated from a working-tree copy; every claim it carries is
  present in the committed frozen baseline, so it is now fully traceable to a commit.
- Enrichments add components and bounded negative items; none upgrades an existing component's
  evidence status.

## Bulk migration — Wave 1: Characters

All sources read at canonical `98923e69`. Existing Characters owners were reconciled against the same
commit immediately before this wave (see the reconciliation section above); none needed a further
change.

| Public owner | Source path | Source evidence status | Audit class | Public class | Split / merge | Project shell removed | CA / third-party body removed | Lifecycle | Unresolved provenance risk |
|---|---|---|---|---|---|---|---|---|---|
| `unique-hero-foundation-and-map-actions` | `entities/corrupted_hero_entity_foundation.md` | `runtime_verified` (2 heroes); partial third; many-hero bridge static; wound/recovery unproven | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | hero names, donor archetype names, alias registry, script and validator names, commit ids, status-log citations | none present | `active` | "the dummy provides actions, the line scales them" is the source's reading, not an isolated A/B |
| `item-skill-display-grant-and-tooltip-layers` | `entities/corrupted_hero_artifact_skill_display_and_grant.md` | mixed: grant, item tooltip, equipability outcome verified; display scope rejected; unseen repair and wizard banner registration static | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | **split**: the direct-equip section already has its own owner and was not duplicated | item and skill keys, listener name, pack hash, character names | none present | `active` | the cause of the equipability fix is unknown at the source |
| `character-card-portrait-by-art-set` | `ui/corrupted_hero_portrait_v4.md` | `runtime_verified` (one character); two wired, one asset-only | `PORTABLE_CAUSAL_CONTRACT` (bounded) | `PORTABLE_CAUSAL_CONTRACT` (bounded, one object) | no | file names, asset paths, audit file names, commit ids | the donor entry's byte layout and size are **not** reproduced; only the rule "keep the donor fields, replace key and image path" | `active` | version-sensitive binary format |
| `lord-mount-on-custom-subtype` | `entities/corrupted_hero_mount_restoration.md` | `runtime_verified` (four mounts; one size/mass change) | not in the audit (created after it) | `PORTABLE_COMPONENT` | **merge**: the mounted size/mass section kept as component B because it continues the same item-to-unit chain | subtype and item keys, debug table name, character names | none present | `active` | which entity decides the size class was not isolated |
| `skill-node-prerequisite-links` | `entities/corrupted_hero_skill_tree_db_load_closure.md` (failed-route additions) | one rejected shape, one verified shape | not in the audit (added after it) | `PORTABLE_COMPONENT` | **split** from a record whose public owner is the database-load closure | character names, run labels | the vanilla any-N donor node is named in the source; the public record describes the shape only | `active` | — |
| `replacing-a-visible-skills-ability-save-safely` | same source, same additions | one rejected route, one verified route with a tooltip limitation | not in the audit | `PORTABLE_COMPONENT` | **split**, as above | character and ability names, run labels | none present | `active` | "saves record skills by key" is the source's interpretation of the observation |
| `count-driven-visible-trait-level` | `entities/abaysha_native_trait_and_skill_tree.md` (2026-09-22 section) | `runtime_verified` (general confirmation); invisible bundles rejected | not in the audit (section added after it) | `PORTABLE_COMPONENT` | **split**: a fourth public owner from a source that already produced three | character, trait and bundle keys, stat values | a vanilla script's four-line update pattern is described, not reproduced | `active` | downward level change never separately observed |

### Deferred from this wave

- `effects/corrupted_hero_seduction_edict.md` — moved to the effects wave, where its faction-scope
  finding sits with the other effect-scope records.

## Bulk migration — Wave 2: Effects and Battle

All sources read at canonical `98923e69`. Existing Effects and Battle owners were reconciled before
the wave; one (`scripted-factionwide-effect-bundle-reconcile`) gained a related link so its
context-bound failure is not read as "building rows never deliver faction-wide effects".

| Public owner | Source path | Source evidence status | Audit class | Public class | Split / merge | Project shell removed | CA / third-party body removed | Baseline carried | Unresolved provenance risk |
|---|---|---|---|---|---|---|---|---|---|
| `technology-carrier-skill-conditional-army-attribute` | `effects/technology_gated_conditional_unit_attribute.md` | `runtime_verified` (one army); persistence and stacking unobserved | not in the audit | `PORTABLE_COMPONENT` | no | character, technology and ability keys, ID-range rule, design-spec paths, research economy values | vanilla donor passives named in the source are described, not listed | unknown | the table-by-table chain was not isolated edge by edge |
| `army-characters-contact-phase-via-unit-set-wrapper` | `effects/hero_army_characters_contact_effect.md` | `runtime_verified` (one phase, vanilla set); second instance static | not in the audit | `PORTABLE_COMPONENT` | no | character, effect, junction and unit-set keys, script table names | none present | unknown | — |
| `character-ability-clone-vortex-and-summon` | `effects/character_ability_upgrade_clone.md` | `runtime_verified` (one character, two abilities) | not in the audit | `PORTABLE_COMPONENT` | **merge** of two sections (explosion, summon) sharing one character and one skill-effect grant | character and ability keys, damage and cooldown values | vanilla ability and vortex precedents described, not reproduced | unknown | `initial_recharge` meaning rests on one observation |
| `battle-designated-unit-trial` | `effects/battle_designated_unit_trial.md` | `runtime_verified` (probe series + formal success path); formal failure path unobserved | not in the audit | `PORTABLE_COMPONENT` | no | probe and ability keys, log ids, probe labels, kill-line values, audit paths | vanilla targeting donors described, not reproduced | **Update 9.0** (named by the source) | spell-mastery floor is the source's inference |
| `kill-charged-passive-winds-reserve` | `effects/kill_charged_unit_winds_reserve.md` | `runtime_verified` (one unit type); stacking unobserved | not in the audit | `PORTABLE_COMPONENT` | no | unit, culture and probe keys, test values, log ids | a vanilla kill-scaled passive used as donor is described, not reproduced | **Update 9.0** (named by the source) | — |
| `toggle-ability-with-scripted-winds-upkeep` | `effects/player_toggle_scripted_winds_upkeep.md` | `runtime_verified` (probe series + formal ability) | not in the audit | `PORTABLE_COMPONENT` | no | character, ability and technology keys, schedule values, log ids | the game's script documentation is cited as a category only | **Update 9.0** (named by the source) | — |
| `ability-tooltip-additional-effect-lines` | `ui/custom_skill_technology_ability_presentation.md` (2026-09-22 section) | tooltip lines and phase sequence `runtime_verified`; actual revival pending; vanilla pattern static | `PROJECT_ONLY` (whole record) | `PORTABLE_COMPONENT` for this section | **split**: a second public owner from a source whose earlier part already has a `static_only` owner | ability keys, heal and fatigue values | the vanilla UI-effect keys and counts are summarised, not listed | unknown | — |
| `skill-seduction-budget-and-capacity` | `effects/corrupted_hero_seduction_edict.md` | `runtime_verified` (one skill) | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | skill key, character name, balance values, validator name, audit paths | none present | unknown | a claim that the capacity effect is paid content was drafted from its key prefix during migration and **removed** before commit |
| `building-level-factionwide-force-stat` | `effects/building_factionwide_armour.md` | `runtime_verified` (one building line); stage source partial | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | no | building keys and values, generator and validator names, probe paths | none present | unknown | — |
| `faction-scoped-autoresolve-strength` | `effects/faction_scoped_slaanesh_autoresolve.md` | `runtime_verified` (observed outcome); old saves static | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | faction and unit-set keys, whitelist size and contents, values, pack hash, file paths | none present | unknown | the whitelist was structurally checked, not member-by-member |

## Bulk migration — Wave 3: Campaign systems

All sources read at canonical `98923e69`. Existing Campaign-systems owners were reconciled before the
wave (the mercenary-pool correction is in the reconciliation commit).

| Public owner | Source path | Source evidence status | Audit class | Public class | Split / merge | Project shell removed | CA / third-party body removed | Baseline carried | Unresolved provenance risk |
|---|---|---|---|---|---|---|---|---|---|
| `two-node-teleportation-route` | `campaign_systems/two_node_teleportation_network.md` | `runtime_verified` (one route); cross-campaign extension `runtime_verified` as a plan | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | no | node, network and helper names, region names, test and compat pack hashes, node counts | the third-party campaign's node data is summarised (origin kept, map widened), not reproduced | game unknown; third-party dependency pinned by date, not version | individual plan items not reported separately |
| `teleportation-movement-preservation` | `campaign_systems/teleportation_network_movement_preservation.md` | `runtime_verified` (one traversal) | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | character and network keys, script owner path | none present | unknown | — |
| `forced-vassal-with-narrative-confirmation` | `campaign_systems/vassalization_narrative_dilemma.md` | `runtime_verified` (one target, both modes); twelve-target route static | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | faction names, dilemma keys, script owners, commit ids, status-log citations | none present | unknown | — |
| `native-faction-intro-minimal-definition` | `campaign_systems/content_free_faction_intro.md` | `runtime_verified` (one faction, third-party unlocker present) | `PORTABLE_COMPONENT` (+ negative) | `PORTABLE_COMPONENT`, third-party-context bound | no | faction key, file path, camera coordinates, package hash, log line numbers, design-document path | the unlocker's opt-out is named by role, not reproduced; the unlocker is not named in the record | unknown | other local factions under the unlocker: stub only |
| `scripted-intro-event-card` | `ui/native_campaign_introduction.md` | `runtime_verified` (one faction); failed combination with unisolated cause | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | faction key, presentation index value, private selector id, candidate hash, log line numbers | the vanilla event-feed row fields are summarised, not reproduced | unknown | the failure boundary is weak **by the source's own statement**, and is published as weak — this is why Batch 2 deferred it |
| `spawned-enemy-force-exact-force-mission` | `campaign_systems/starting_rift_enemy_mission.md` | `runtime_verified` (one opening); ordering on one client language; reload/loss/MP static | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | faction, lord, unit and mission keys, coordinates, ids, payload amount, decision-record paths | none present | unknown | the popup is accepted from the user's transition, not from pixels |
| `ai-stance-promotion-does-not-recruit-allies` | `HELLEBRON_NAGGAROND_REACTIVE_PROXY_V1_REJECTED.md` | `runtime_rejected` (two automated runs) | `PORTABLE_NEGATIVE_KNOWLEDGE` | `PORTABLE_NEGATIVE_KNOWLEDGE` | no | faction and character names, candidate labels, turn-by-turn chronology | none present | unknown | n = 2; the source gives no date for the runs |

### Dispositions without migration (campaign sources)

| Source | Disposition | Reason |
|---|---|---|
| `campaign_systems/native_ror_nine_custom_elite_foundation.md` | `PROJECT_ONLY` | Project elite roster and lifecycle. Every portable negative it lists is already owned by the mercenary-pool and card-hiding records. |
| `campaign_systems/native_ror_miao_task_glory_reward_path.md` | `PROJECT_ONLY` | Project task and Glory business; its portable negatives are already owned elsewhere. |
| `campaign_systems/per_target_glory_potential.md` | `PROJECT_ONLY` | Project balance and progression. |
| `campaign_systems/ai_survival_benchmark_observer_control.md` | `PROJECT_ONLY` | Test-harness policy. |
| `campaign_systems/ai_ecology_observation_telemetry.md` | `PROJECT_EXAMPLE_ONLY` | A harness's read-only markers; the examples layer is not established. |
| `campaign_systems/per_unit_state_via_unit_purchasable_effects.md` | `DEFER_NEEDS_MORE_EVIDENCE` | Research grade with no project runtime use; key invariants rest on community implementations. Migrate when a runtime target exists. |

## Bulk migration — Wave 4: UI, buildings and tooling

Sources read at canonical `98923e69`, except `ui/desire_stage_tooltip.md`, which the frozen canonical
commit does not contain; it was read from staging `dec3478` (it exists in the canonical working tree
only, which was not read). Existing UI, buildings and tooling owners were reconciled before the wave.

| Public owner | Frozen source | Source path | Source evidence status | Audit class | Public class | Split / merge | Project shell removed | CA / third-party body removed | Baseline carried | Unresolved provenance risk |
|---|---|---|---|---|---|---|---|---|---|---|
| `technology-node-tab-junction-visibility` | canonical `98923e69` | `ui/custom_technology_tab_visibility.md` | `runtime_verified` (visibility, axes, compact group); later offset static | `PORTABLE_CAUSAL_CONTRACT` | `PORTABLE_CAUSAL_CONTRACT` | no | faction and group names, node counts, generator and validator names, evidence paths | none present | unknown | — |
| `campaign-select-isolated-lord-effect` | canonical `98923e69` | `ui/campaign_select_isolated_lord_effect.md` | `runtime_verified` (one leader); shared-set node rejected | `PORTABLE_COMPONENT` (+ negative) | `PORTABLE_COMPONENT`, third-party-context bound | no | leader, subtype, set, node, skill and effect keys, displayed text, pack hash | third-party front-end dummy definition named by role only | game unknown; third-party front end present | the source gives no date; the record cites its evidence folder date |
| `campaign-select-card-images` | canonical `98923e69` | `ui/campaign_select_card_image_specs.md` | faction card `runtime_verified`; race card layout evidence only | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | faction, file paths, spec paths, a named third-party mod that overrides a race image | the third-party layout's numbers kept only where they bound the image; no layout body | game unknown; third-party layout active | — |
| `campaign-select-starting-unit-preview` | canonical `98923e69` | `ui/mixer_campaign_select_starting_unit_override.md` | `runtime_verified` (one faction) | `PORTABLE_COMPONENT` (third-party integration) | `PORTABLE_COMPONENT` (third-party integration) | no | the ordered unit list, faction key, script path, pack hash | the third-party helper and context **names** are kept because they are causal; no code or layout reproduced | game unknown; third-party mod as installed at that date | entirely dependent on a third-party API |
| `script-tooltip-text-negative-routes` | **staging `dec3478`** | `ui/desire_stage_tooltip.md` | two runtime failures, one earlier failure, repair pending | `PORTABLE_NEGATIVE_KNOWLEDGE` | `PORTABLE_NEGATIVE_KNOWLEDGE` | no | resource, stage and file names, thresholds, balance values | vanilla tooltip layouts described, not reproduced | unknown | a newer canonical copy may exist in the working tree; not adopted |
| `custom-primary-settlement-upgrade-tree` | canonical `98923e69` | `buildings/custom_primary_settlement_upgrade_tree.md` (main section) | `runtime_verified` | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | **split 1 of 4** | chain keys, region names, generator and validator names, status-log citations | none present | unknown | — |
| `settlement-secondary-slot-count-layers` | canonical `98923e69` | same source (slot-layer section) | runtime A/B | same | `PORTABLE_COMPONENT` | **split 2 of 4** | settlement and chain names, values | none present | unknown | the section gives no date |
| `shared-special-primary-permission-leak` | canonical `98923e69` | same source (permission-leak section) | runtime + current game data | same | `PORTABLE_COMPONENT` (+ negative) | **split 3 of 4** | culture and settlement names, group keys | none present | unknown | the section gives no date |
| `hidden-inherited-buildings-still-recruit` | canonical `98923e69` | same source (inherited-buildings section) | runtime-passed repair | same | `PORTABLE_COMPONENT` (+ negative) | **split 4 of 4** | region names, building levels | none present | unknown | the section gives no date |
| `custom-secondary-building-in-browser` | canonical `98923e69` | `buildings/custom_secondary_building_browser.md` | `runtime_verified` (A/B) | `PORTABLE_COMPONENT` | `PORTABLE_COMPONENT` | no | chain and set keys, probe name, status-log citations, commit ids | none present | unknown | — |
| `raw-startpos-byte-override` | canonical `98923e69` | `tooling/raw_startpos_override.md` | raw override `runtime_verified`; zero-edit re-encode rejected | `PORTABLE_NEGATIVE_KNOWLEDGE` | `PORTABLE_NEGATIVE_KNOWLEDGE` (+ narrow positive control) | no | payload size and hash, provider name, diagnostics paths | the third-party payload is never reproduced | game unknown; **tool RPFM 5.0.3** for the rejected component | redistribution of a third-party start position is a licensing question, flagged not answered |
| `rpfm-historical-description-false-positive` | canonical `98923e69` | `tooling/rpfm_diagnostics_gate.md` (benign-diagnostic and update sections) | static tool finding; re-checked on Update 9.0 | `TOOLING_KNOWLEDGE` | `TOOLING_KNOWLEDGE` | **split**: the gate procedure itself is project tooling and was not migrated | wrapper name, cache paths, executable and config hashes, counts | none present | **tool RPFM CLI 4.7.109**; **Update 9.0** for the re-check | — |

### Dispositions without migration (UI, buildings, tooling, packages)

| Source | Frozen source | Disposition | Reason |
|---|---|---|---|
| `buildings/paired_economic_building_routes.md` | canonical | `PROJECT_EXAMPLE_ONLY` | The whole arrangement passed, but field minimality is unproven and the content is project balance; the examples layer is not established. |
| `tooling/authoring_route_selection.md` | staging `dec3478` | `ALREADY_COVERED` | Generator ownership is already public workflow (`workflow/shared/validation-model.md`); the rest is specific to the source project's own adapter tooling. |
| `tooling/mod_pack_build_and_load.md` | canonical | `PROJECT_EXAMPLE_ONLY` | Path conventions are basic and partly covered by the localisation record; the rest is the project's build procedure. |
| `tooling/unattended_campaign_runner_and_window_minimize.md` | canonical | `PROJECT_EXAMPLE_ONLY` | A test harness; a public runtime harness is explicitly out of scope. |
| `tooling/rpfm_diagnostics_gate.md` (gate procedure) | canonical | `PROJECT_ONLY` | Project tool implementation; only its version-bounded tool fact was migrated. |
| `packages/hero.md`, `packages/campaign_panel.md` | canonical | `ALREADY_COVERED` | Routing documents whose public equivalents are the two capability maps. |
| `INDEX.md`, `RECIPE_TEMPLATE.md` | canonical | `PROVENANCE_ONLY` | Source routing and template, not knowledge. |
| `effects/passive_ability_activation_gate_and_rearm.md` (open investigation half) | canonical | `PROJECT_ONLY` | Live project debugging and community-sourced claims; the migrated half is already public. |

## Bulk migration — closing inventory and reconciliation summary

### Whole-library reconciliation at close

Both frozen baselines were re-checked at the end of the phase: canonical is still at `98923e69` and
staging at `dec3478`, so no newer source exists for any record. All 65 public records trace to one of
those two commits; 62 trace to canonical `98923e69` or to an earlier canonical commit whose content
for that record is unchanged at `98923e69`, and three (`pack-tool-service-resource-pressure`,
`skill-and-technology-presentation-candidate`, `script-tooltip-text-negative-routes`) were taken from
staging `dec3478`. The public library is therefore a projection of one frozen source state, not an
accumulation of different ones.

### Every source file has a disposition

70 source files were considered: the 67 files under `docs/validated_paths/` at canonical `98923e69`
and three files that exist only at staging `dec3478`. 27 had been migrated before this phase. The
remaining 43 files, plus 4 fragments of previously migrated files that the frozen baseline had
extended, form the 47-item bulk inventory:

| Disposition | Items |
|---|---:|
| `MIGRATED` (36 new public owners) | 32 |
| `ALREADY_COVERED` | 3 |
| `DEFER_NEEDS_MORE_EVIDENCE` | 1 |
| `PROJECT_EXAMPLE_ONLY` | 4 |
| `PROJECT_ONLY` | 5 |
| `PROVENANCE_ONLY` | 2 |
| `SUPERSEDED_BY_PUBLIC_OWNER` | 0 |
| `DO_NOT_MIGRATE` | 0 |
| not reviewed | **0** |

The per-item reasons are in the wave sections above.

### Index-summary drift found by the closing audit

A read-only comparison of each INDEX row's status summary with the record's own component statuses
found four rows that omitted a status the record carries. All four were corrected in the closing
commit:

| Record | Missing from its INDEX row | When the drift entered |
|---|---|---|
| `character-skill-table-db-load-closure` | `runtime_rejected` (static checks as load evidence) | Batch 1; survived three later batches |
| `faction-mercenary-pool-entry-registration-and-stock` | `static_only` (removal) | present in Batch 2, **dropped** by the Batch 2 refinement's INDEX rewrite |
| `skill-to-ancillary-direct-equip` | `runtime_rejected` (two scripted-grant configurations) | this phase's reconciliation |
| `ability-tooltip-additional-effect-lines` | `static_only` (vanilla pattern) | this phase's Wave 2 |

## Addition after packaging (2026-12-15)

One owner was added from the originating project's later validated knowledge, to close a gap the
unit payload delivery pattern depends on.

| Public owner | Source | Source evidence status | Project shell removed | Baseline carried | Unresolved provenance risk |
|---|---|---|---|---|---|
| `unit-set-ability-swap-by-effect` | `effects/character_ability_upgrade_clone.md`, section on land-unit passives swapped through unit sets (runtime pass 2026-11-07) | `runtime_verified` (enemy set-piece armies) | campaign, army, unit-set and effect keys, cooldown values, test-pack ids | unknown | the edges were not isolated; delivery to a campaign army not observed |
