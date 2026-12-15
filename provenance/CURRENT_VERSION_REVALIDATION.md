# Current-version revalidation

> **History, not instructions.** This file records how the kit's knowledge was extracted from the
> project it came from. Paths, packs, commits and "awaiting" items here belong to that project;
> nothing in it is a task for you or your agent. See [README](README.md).

Planning and results record for re-checking selected public knowledge against the game as currently
installed. It adds applicability evidence; it never replaces historical evidence. Outcome labels in
this file (`CURRENT_RUNTIME_PASS`, `CURRENT_RUNTIME_FAIL`, `CURRENT_SOURCE_ONLY`,
`CURRENT_REVALIDATION_DEFERRED`, `CURRENT_REVALIDATION_BLOCKED`) are planning labels, not evidence
statuses. Priorities (P0/P1/P2) are planning order, not evidence.

## Pilot 1 — declared baseline

Established from direct local evidence on 2026-09-28. Nothing below was taken from dates, reports
or memory.

| Item | Value | Evidence |
|---|---|---|
| Game build / patch | **9.0.1.0**, Steam build **25546563** | `FileVersion` and `ProductVersion` of the game executable; `buildid` in the Steam app manifest |
| When that build was installed | 2026-09-26 05:35 (UTC−07:00) | executable write time; Steam manifest `LastUpdated` gives the same instant; no later update is recorded |
| What the build changed on disk | the vanilla database, script, UI and localisation packs were all rewritten at that instant | file write times of `db.pack`, `data_script.pack`, `ui3.pack`, `local_*.pack` |
| DLC context | `UNKNOWN` | the manifest lists one separate DLC depot by numeric id; DLC names and account entitlements are not established by local files |
| Packing / diagnostics tool | `rpfm_cli` from the bundle published as **4.7.109**; the binary reports its own version as **4.7.4** | bundle folder name; `rpfm_cli --version` |
| Schema | upstream commit **5d841c5** (2026-09-24) | the schema clone's head commit |
| Third-party dependencies | not used by any selected record | — |

**Source baselines**: prototype `4f3554e`; canonical `98923e69` (unchanged since the bulk migration);
staging `dec3478` (provenance only).

**Finding that shaped the pilot.** The source project describes its recent work as "Update 9.0", but a
9.0.1 hotfix was installed on 2026-09-26, two days after the project's Update 9.0 rebase, and the
project records never mention it. "Update 9.0" in the source therefore covers two builds.
Observations can be assigned to one of them only by comparing the time of each observation's own
runtime log with the executable's install time; the logs themselves carry no build identifier.

### How an observation is attributed to the current build

An observation counts as made on 9.0.1 only when all of these hold:

1. the frozen source record ties the observation to a named runtime log (or a probe whose log is
   named in a frozen source record);
2. that log file still exists in the game folder and its write time is after the 9.0.1 install;
3. Steam records no update after that install;
4. the component's source did not change between the observation and the frozen canonical commit, or
   the observation is the one the frozen commit records.

A date alone never attributes an observation. A user statement with no log is not attributed.

### Why new runtime tests are blocked in this pilot

- The deployed release pack predates the Update 9.0 rebase (2026-09-20).
- The deployed test pack (2026-09-27 16:41) was built after the frozen canonical commit, from a
  working tree with 24 uncommitted source changes in progress — including the technology script and
  ability tables that several selected records depend on. It cannot be tied to a commit.
- Producing a clean test pack from the frozen commit would overwrite the owner's in-progress test
  pack at the single authorised test target.

So new observations made now could not be tied to the frozen source. That breaks source/test
identity (stop condition 6). The pilot therefore did not request new runtime tests. It used only
observations the frozen source already records, attributed as above, plus current-source checks.

## Priority matrix

| Public owner | Public value | Version sensitivity | Historical evidence | Current source reconciled? | Runtime observable available now? | Dependency burden | Priority | Selected? |
|---|---|---|---|---|---|---|---|---|
| `technology-research-to-visible-character-trait` | high | high (junction, script reconcile, tooltip) | `runtime_verified`, ten characters | yes | yes — its own logs post-date 9.0.1 | none | P0 | yes |
| `toggle-ability-with-scripted-winds-upkeep` | high | high (battle APIs, Winds) | `runtime_verified` | yes | yes — most probe runs post-date 9.0.1 | none | P0 | yes |
| `battle-designated-unit-trial` | high | high (battle context queries, controller) | `runtime_verified` | yes | yes — most probe runs and the formal run post-date 9.0.1 | none | P0 | yes |
| `static-hud-entry-to-persistent-panel-lifecycle` | high (panel map) | high (whole-file UI override) | `runtime_verified` | yes | yes — lifecycle log lines in post-9.0.1 sessions | none | P0 | yes |
| `agent-skill-to-parent-army-ability-or-attribute` | high (hero map) | high (paid-content effect chains) | `runtime_verified` (corrected) | yes | no | none | P0 | yes |
| `lua-plain-string-find-engine-corruption` | high | medium (Lua environment) | `runtime_verified` negative | yes | not re-run by design (a crash probe) | none | P0 | yes |
| `game-update-compatibility-rebase` | high | defines the problem | `runtime_verified` | yes | yes — sessions on 9.0.1 | none | P0 | yes |
| `mod-loc-precedence-and-language-neutral-text` | high | high (every loc pack rewritten) | `runtime_verified` | yes | needs a new test | none | P0 | yes |
| `passive-ability-activation-gating` | high | high (vanilla data) | `static_only` | yes | n/a | none | P1 | yes |
| `building-level-factionwide-force-stat` | medium–high | medium | `runtime_verified` | yes | no | none | P1 | yes |
| `kill-charged-passive-winds-reserve` | medium | high (a column new in 9.0) | `runtime_verified` before 9.0.1 | yes | no | none | P1 | yes |
| `hud-button-numeric-badge` | medium | high (same UI override) | `runtime_verified` | yes | no log marker | none | P1 | yes |
| `unique-hero-foundation-and-map-actions` | high (hero map) | high | `runtime_verified`, two heroes | yes | needs a clean pre-spawn save and a new test | none | P1 | no — blocked on a new test |
| `faction-mercenary-pool-entry-registration-and-stock` | high | high | mixed | yes (corrected) | needs a new test | none | P1 | no — same |
| `post-battle-target-identity-from-pending-battle-cache` | high | high | `runtime_verified` | yes | needs a manual battle | none | P1 | no — same |
| `character-skill-table-db-load-closure` | high | high | `runtime_verified` (load) | yes | partly | none | P1 | no — its contract needs a controlled table change |
| `two-node-teleportation-route` | medium | medium | `runtime_verified` | yes | needs a new test; one component third-party | partly third-party | P1 | no |
| `paid-content-entitlement-gate` | high | high (ownership tables) | entitled path only | yes | needs an entitlement context | account context | P1 | no — `CURRENT_REVALIDATION_DEFERRED` |
| campaign-select records ×4 | medium | high | third-party front end | yes | — | third-party | P2 | no — `CURRENT_REVALIDATION_DEFERRED` |
| `native-faction-intro-minimal-definition` | medium | high | third-party unlocker present | yes | — | third-party | P2 | no — deferred |
| `raw-startpos-byte-override` | medium | high | third-party payload | yes | — | third-party | P2 | no — deferred |
| building and settlement records ×5 | medium | high (start position) | `runtime_verified` | yes | — | start-position context | P2 | no |

Twelve selected, covering six surfaces: characters, battle, UI, effects, environment and
localisation.

## Source reconciliation of the selected records

All twelve were reconciled against canonical `98923e69` during the bulk migration, and that commit is
still the canonical head: `CURRENT` 12. Two precision issues surfaced from the environment evidence
itself, not from the source:

1. **Tool identifier.** Records citing "RPFM CLI 4.7.109" name the bundle; the binary reports 4.7.4.
   Both identifiers are now recorded where the tool is a baseline.
2. **"Update 9.0".** Where a record's baseline says Update 9.0, the observation may predate or
   post-date the 9.0.1 hotfix. Each selected record's baseline now says which, by the attribution rule
   above.

## Pilot 1 — results

### Current-source checks performed

All read-only. Vanilla files were extracted from the installed 9.0.1 packs into a scratch folder
outside both repositories, and nothing vanilla was copied into this repository.

- The campaign HUD layout file in the UI pack is **byte-identical** to the Update 9.0 file the
  source project's HUD override was generated from.
- The game's script library still keeps the four-argument `string.find` call commented out with the
  same note; the battle manager's calls still pass two arguments.
- Fourteen vanilla tables named by the selected records decode as TSV with schema `5d841c5`, with no
  binary fallback. Every key, scope, flag and consumer row the selected records depend on is present
  as recorded, including the corrected parent-army frenzy chain: unit-set ability wrapper present,
  direct unit-ability consumer absent.

### Results

| Public owner / component | Historical evidence | Current source result | Runtime producer | Current runtime result | Current baseline recorded? | Outcome |
|---|---|---|---|---|---|---|
| `technology-research-to-visible-character-trait` A | `runtime_verified`, ten characters | junction table and scopes present | human tester + campaign and battle logs | the recorded observation itself ran on 9.0.1 | yes (attributed) | `CURRENT_RUNTIME_PASS` |
| same, B and C | `static_only` | present | — | not observed | yes | `CURRENT_SOURCE_ONLY` |
| `toggle-ability-with-scripted-winds-upkeep` A and B | `runtime_verified` | — | human tester + battle logs | every run after the first probe, and the formal ability, ran on 9.0.1 | yes (attributed) | `CURRENT_RUNTIME_PASS` |
| `battle-designated-unit-trial` A–D | `runtime_verified` (D partly inference) | — | human tester + battle logs | decisive runs and the formal success path ran on 9.0.1; the formal failure path is still unobserved | yes (attributed) | `CURRENT_RUNTIME_PASS` (D's inference unchanged) |
| `static-hud-entry-to-persistent-panel-lifecycle` new D | A–C `runtime_verified`, all before 9.0.1 | vanilla HUD byte-identical; route source unchanged | game script log from human-played sessions | open/close cycles with state reconciled from actual visibility, four sessions | yes | `CURRENT_RUNTIME_PASS` for the logged cycle only |
| `agent-skill-to-parent-army-ability-or-attribute` new C | `runtime_verified` (corrected) | both consumer chains present as recorded | — | not observed | yes | `CURRENT_SOURCE_ONLY` |
| `lua-plain-string-find-engine-corruption` new D | `runtime_verified` negative | vanilla corroboration persists | — | deliberately not re-provoked | yes | `CURRENT_SOURCE_ONLY` |
| `game-update-compatibility-rebase` new B | `runtime_verified` (Update 9.0) | HUD identical, checked tables decode | game script logs + human tester | the mod ran on the 9.0.1 hotfix without a rebase in the observed sessions; the procedure itself was not re-run | yes | `CURRENT_SOURCE_ONLY` for the procedure; hotfix observation recorded |
| `passive-ability-activation-gating` new E | `static_only` | flags, thresholds and donor gating unchanged | — | n/a | yes | `CURRENT_SOURCE_ONLY` |
| `building-level-factionwide-force-stat` new C | `runtime_verified` | effect and scope present | — | not observed | yes | `CURRENT_SOURCE_ONLY` |
| `kill-charged-passive-winds-reserve` new C | `runtime_verified`, before 9.0.1 | culture column present | — | not observed on 9.0.1 | yes | `CURRENT_SOURCE_ONLY` |
| `hud-button-numeric-badge` new C | `runtime_verified` | vanilla HUD byte-identical | — | no log marker | yes | `CURRENT_SOURCE_ONLY` |
| `mod-loc-precedence-and-language-neutral-text` | `runtime_verified` | every localisation pack rewritten by 9.0.1 | — | needs a new test | no | `CURRENT_REVALIDATION_BLOCKED` — source/test identity |

**Deferred, dependency context not selected**: the four campaign-select records, the native faction
intro, the raw start-position override, the third-party-campaign component of the teleportation route,
and the entitlement gate's refusal path.

### Precision corrections from environment evidence

- `rpfm-historical-description-false-positive` and `game-update-compatibility-rebase`: the tool is now
  recorded as the bundle published as 4.7.109, whose binary reports 4.7.4.
- `rpfm-historical-description-false-positive` B and `kill-charged-passive-winds-reserve` A: "Update
  9.0" is now marked as the build **before** the 9.0.1 hotfix, by the attribution rule.
- Every original baseline line was kept verbatim; the attribution was appended after it.

### Unblocking new runtime tests

New observations need a test pack whose source is a known commit. That needs the owner to choose
either a moment when the in-progress work is committed, or to allow a clean build of the frozen commit
at the fixed test target, which would replace the in-progress test pack. Neither was assumed here.

## Batch 2 — runtime revalidation on a frozen-source candidate

### Test source identity

| Item | Value |
|---|---|
| Frozen canonical commit | `98923e69dc45e952fdc03bbd5347e07092cd05bd` |
| Why this commit | still the canonical head at batch start; every candidate record was reconciled against it; it contains the committed state of the features the selected records describe. Later work exists only as uncommitted changes, which are deliberately excluded. |
| Source isolation | a detached git worktree at that commit, under the project's worktree convention; worktree status empty before the build. The owner's main working tree was not read for the build and not changed. |
| Build entry point | the project's canonical `tools/build_pack.py --pack-out <new path inside the worktree>`, which enumerates committed source only, runs the project's generators and the canonical RPFM Diagnostics gate, and does not touch the production pack or any test copy |
| Build inputs | the frozen worktree; `rpfm_cli` from the bundle labelled 4.7.109 (the binary reports 4.7.4); schema `5d841c5`; the shared diagnostics dependency cache (refreshed 2026-09-28 by the project's own tooling); the installed 9.0.1 game data (UI pack read by the HUD generator, which checks its pin); the locally installed third-party start-position mod as a Diagnostics dependency, exactly as every normal project build passes it; Python 3.14.4 |
| Game baseline | 9.0.1.0, Steam build 25546563 (re-read at batch start; unchanged) |

### Candidate identity

| Item | Value |
|---|---|
| Candidate | `se_slaanesh_expedition_cvr_98923e69.pack`, 34,009,172 bytes |
| SHA-256 | `BFE229115A1D1EF52099562A11EE7DB93BA0C86C876E5F1FA60E8AFAD5AD2C30` |
| Built from dirty state? | **No.** Worktree at the frozen commit with no tracked changes before or after the build; the build log shows every project path inside that worktree, and no builder script references the main checkout. |
| Build result | 301 entries (expected 301); canonical Diagnostics PASS — 0 blocking, 15 official errors all the known interpreted false positive; the HUD generator matched its vanilla pin and reproduced its pinned output on 9.0.1 |
| Deployment | a byte-identical copy (`se_slaanesh_expedition_cvr_test.pack`, same SHA-256) in the project's own build folder, which the owner's mod manager loads, following the project's rule for worktree builds. The game's data folder, the owner's in-progress test pack and the release pack were **not** touched. |
| Not bit-reproducible | two builds of the same commit differ in RPFM's per-conversion table headers, so identity rests on this candidate's recorded hash, not on rebuilding it |

### Status

**Awaiting human-tester observations.** No public record is changed by this batch until the tester
reports each observation explicitly. Silence, moving on, or an unrelated report is not a result.


### Selected observations

Each acceptance is taken from the public owner's own observable and acceptance test. Producer for
every item: **human tester**. Nothing is recorded as a pass without the tester's explicit report.

| # | Public owner / component | Historical evidence | Why selected | 9.0.1 observable acceptance | Dependency / context |
|---|---|---|---|---|---|
| 1 | `character-skill-table-db-load-closure` A | `runtime_verified` (load only) | high value; the candidate carries the full skill-table family; cheapest real observation | the game loads the candidate's database and enters a campaign — no database-error dialog | none |
| 2 | `native-faction-intro-minimal-definition` A | `runtime_verified`, one faction, unlocker present | version-sensitive native lifecycle; observed free in a new campaign | the faction's intro completes with no cutscene, no camera pull and no error; the follow-up introduction appears; normal control returns | the third-party faction unlocker installed (the observed context) |
| 3 | `scripted-intro-event-card` A | `runtime_verified` | event-presentation route changed data in 9.0.1 packs | the mod's introduction card appears after loading, with the mod's own title, and closes normally | same campaign |
| 4 | `spawned-enemy-force-exact-force-mission` A, B | `runtime_verified`; ordering on one client language | lifecycle and queue timing are update-sensitive | an enemy army appears near the start; a mission to defeat exactly that army shows **after** the intro; (optional) beating that army completes it | same campaign; note the client language |
| 5 | `true-recruitment-mission-objective` A | `runtime_verified` | the negative route it replaces (own-N-units) is a common trap | turn 1 shows 0/1 although Marauders are already owned; recruiting one **new** Marauder makes it 1/1; the reward arrives once; a reload does not repeat it | same campaign |
| 6 | `two-node-teleportation-route` A | `runtime_verified` (activation now through the Rift panel) | high public value; network and node APIs are update-sensitive | after choosing a destination in the Rift panel and ending the turn, portal icons appear at **both** ends; no teleport happens before that; the faction leader travels through; after a save and reload the route is still open and no completion notice repeats | same campaign |
| 7 | `teleportation-movement-preservation` A | `runtime_verified` (one traversal) | narrow, portable, and event-dependent | the faction leader, with part of her movement already spent, travels through the route and arrives with the same share of movement she had before entering | same campaign |
| 8 | `unique-hero-foundation-and-map-actions` A | `runtime_verified`, two heroes | first owner on the hero map; high value | from a save made **before** the spawn, one spawn succeeds with fixed name, title and appearance; the skill panel opens; the hero moves and joins an army; hero-action buttons appear **and** one action executes; a second spawn attempt is refused | none; the verified target (Miao Ying) is the one the command spawns |
| 9 | `native-panel-card-hiding-by-exact-component-id` A | `runtime_verified` (first open) | UI hierarchy is patch-sensitive; high public value | on first opening the faction's Regiments of Renown recruitment panel, inherited vanilla cards are absent, the mod's cards are visible, and the list has no gaps | the third-party start position that supplies the inherited cards (the observed context) |

### Not selected, with reason

| Record / component | Outcome | Reason |
|---|---|---|
| `faction-mercenary-pool-entry-registration-and-stock` F (repeated singular add) | `CURRENT_REVALIDATION_DEFERRED` | a known crash; reproducing it would need a probe and would risk the tester's session |
| other historical negative routes (own-N-units objective, first-tier node link, re-keyed skill, zero-stock entry, card-hiding traversal) | `CURRENT_REVALIDATION_DEFERRED` | each needs an implementation change or a crash probe to reproduce; the candidate is production source only |
| `mod-loc-precedence-and-language-neutral-text` | `CURRENT_REVALIDATION_BLOCKED` | source identity is now resolved, but no observable in the production candidate distinguishes precedence: the duplicate-key cases were removed from source, and the patch configuration is release-only by project governance |
| `skill-to-ancillary-direct-equip`, `faction-scoped-skill-node-substitution`, `pooled-resource-truth-and-view-reconcile`, `post-battle-target-identity-from-pending-battle-cache` | not selected this batch | each needs extra setup (skill points, a target battle with a manual reload, or counted corruptions) beyond one tester session |
| `paid-content-entitlement-gate` refusal path | `CURRENT_REVALIDATION_DEFERRED` | needs a non-entitled account |
