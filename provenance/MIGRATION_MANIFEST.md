# Migration manifest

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
