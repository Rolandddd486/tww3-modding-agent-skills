# Blueprint: Mission (prototype)

> Composition knowledge, not an implementation recipe. Mechanism facts live in the linked records;
> vanilla structure lives in the linked donor entries. How to read the matrix:
> [README](README.md).
> Composition authority for a broad mission or mission-chain goal.

## Goal

A campaign mission the player sees in the mission panel at the intended moment, with its own title,
description and objective wording. Its objective starts at the right value, advances only on the
intended condition and target, and it completes or fails as designed. It pays its reward exactly
once, survives saving and reloading, and leads to its next step when it is part of a chain.

## Not this Blueprint

- A dilemma or message on its own, with no mission: the owners named in the chain rows below.
- Hero or lord unlock chains as a whole: [Unique Hero](unique-hero.md), [Unique Lord](unique-lord.md).
- A narrow mechanism, such as "count only new recruitment", goes straight to its owner through the
  [knowledge index](../INDEX.md).

## Goal variants and dimensions

Kind: **independently applicable dimensions**, each written as the condition on the rows it changes.

| Variant or dimension | Meaning | Kind | Evidence |
|---|---|---|---|
| Objective kind | a native objective type counts it, or a script owns the condition | independently applicable | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md), [post-battle-target-identity…](../records/post-battle-target-identity-from-pending-battle-cache.md) |
| Built in script | the mission is assembled by the script mission manager rather than issued from its row alone | independently applicable | [mission donor](../donors/mission-data-and-mission-manager.md) |
| Part of a chain | the mission leads to, or follows, another step | independently applicable | [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md) |
| Can fail or expire | the mission has a failure, expiry or cancellation path | independently applicable | [mission donor](../donors/mission-data-and-mission-manager.md) |

**Composition interpretation**: each condition is evaluated on its own and the rows it makes
required add up. A chain is checked once per mission in it, plus the chain rows.

## Composition relations

None.

## Composition matrix

| Capability | Role in the complete feature | Requirement | Mechanism authority | Known negative routes | Donor reference (status) | Coverage | Discovery trigger |
|---|---|---|---|---|---|---|---|
| **Definition** | | | | | | | |
| Mission definition | the mission exists with its title, description, image and category | `REQUIRED` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) — a row cloned from a current vanilla mission of the same type | — | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `PARTIAL` — one objective type, cloned from a vanilla donor | a mission type with no current vanilla donor |
| An objective that expresses the condition | the objective means what the design means | `REQUIRED` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) A; [spawned-enemy-force-exact-force-mission](../records/spawned-enemy-force-exact-force-mission.md) A | [true-recruitment owner](../records/true-recruitment-mission-objective.md) negative 1; [post-battle owner](../records/post-battle-target-identity-from-pending-battle-cache.md) negative 3 | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `PARTIAL` — recruit N excluding units already owned; engage one exact force | any other objective type |
| A script-owned condition | script decides completion when no native objective fits | `CONDITIONAL — if no native objective expresses the condition` | [post-battle-target-identity…](../records/post-battle-target-identity-from-pending-battle-cache.md) A, B | [same record](../records/post-battle-target-identity-from-pending-battle-cache.md) negatives 1, 2 | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `PARTIAL` — defeat of a named target, with a region condition | any other script-owned condition |
| Building the mission in script | script assembles objectives and payloads | `CONDITIONAL — if the mission is built in script` | [spawned-enemy-force-exact-force-mission](../records/spawned-enemy-force-exact-force-mission.md) A — the mission manager triggers it inside an intervention | — | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `PARTIAL` — triggering through the manager; building objectives and payloads in script is donor-only | objectives or payloads built in script |
| **Issue** | | | | | | | |
| Issuing at the right moment | the popup shows when the player can see it | `REQUIRED` | [spawned-enemy-force-exact-force-mission](../records/spawned-enemy-force-exact-force-mission.md) A, B | [same record](../records/spawned-enemy-force-exact-force-mission.md) negatives 1, 2 | — | `COVERED` — at campaign start, after the intro, on one client language | issuing at another moment |
| The objective's target | the objective tracks exactly the intended force, character or unit | `CONDITIONAL — if the objective names a target` | [spawned-enemy-force-exact-force-mission](../records/spawned-enemy-force-exact-force-mission.md) A (an exact spawned force); [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) (one unit key) | [post-battle owner](../records/post-battle-target-identity-from-pending-battle-cache.md) negative 3 | — | `PARTIAL` — one spawned force; one unit key | other targets |
| **Outcome** | | | | | | | |
| Reward | the player receives what the mission promises | `CONDITIONAL — if the mission rewards the player` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) A (reward on the completion event); [spawned-enemy-force…](../records/spawned-enemy-force-exact-force-mission.md) A (an engine-owned reward) | [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) negative 3 (a dilemma payload for pool stock) | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `PARTIAL` — a scripted reward on completion; one engine-owned reward | any other payload kind |
| Exactly once, across save and load | nothing repeats or is lost after reloading | `REQUIRED` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) A; [post-battle-target-identity…](../records/post-battle-target-identity-from-pending-battle-cache.md) B | [post-battle owner](../records/post-battle-target-identity-from-pending-battle-cache.md) negative 1 | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `CANDIDATE_REFERENCE` | `PARTIAL` — one owner's reward and reload; reload of the spawned-force mission is static only | a script-built mission across reload |
| Failure, expiry and cancellation | the mission can end without success, as designed | `CONDITIONAL — if the mission can fail, expire or be cancelled` | none | — | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this condition holds; the spawned-force owner's loss paths are static only (component C) |
| Objective and reward wording | the player reads exactly what counts and what is paid | `REQUIRED` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) — objective text override; [mod-loc-precedence…](../records/mod-loc-precedence-and-language-neutral-text.md) | — | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `PARTIAL` — the owner's objective type | wording for other objective types |
| **Chain** | | | | | | | |
| Follow-up step | the next step appears once, in order | `CONDITIONAL — if the mission leads to a next step` | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) A; [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md) B | [forced-vassal owner](../records/forced-vassal-with-narrative-confirmation.md) negative 4 | — | `PARTIAL` — a follow-up offer next turn; one acknowledgement-gated sequence | longer chains |
| A choice step | the player chooses between options in the chain | `CONDITIONAL — if a choice is part of the chain` | [forced-vassal-with-narrative-confirmation](../records/forced-vassal-with-narrative-confirmation.md) A; [faction-mercenary-pool…](../records/faction-mercenary-pool-entry-registration-and-stock.md) (harmless payload, script handler) | [forced-vassal owner](../records/forced-vassal-with-narrative-confirmation.md) negatives 1, 2; [pool owner](../records/faction-mercenary-pool-entry-registration-and-stock.md) negatives 3, 6 | — | `PARTIAL` — two dilemma shapes | other choice payloads |
| A message card | a narrative message opens or closes a step | `OPTIONAL` | [scripted-intro-event-card](../records/scripted-intro-event-card.md) A | [same record](../records/scripted-intro-event-card.md) negatives 1–3 | — | `COVERED` — one faction's introduction | — |
| Issuer | the mission shows who issues it | `OPTIONAL` | none | — | [mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md) — `VERIFIED_REFERENCE` | `DONOR_ONLY` | this capability is chosen |
| Multiplayer | the mission works in a multiplayer campaign | `CONDITIONAL — if multiplayer is in scope` | none | — | — | `UNKNOWN` | this condition holds |

**Community guidance, for composition only.** CA's WH3 mission-manager documentation (C1 in
Sources) names three sources for an objective:

- objectives built from strings, with conditions;
- scripted objectives, which cannot be combined with database objectives;
- a mode that relies on the mission's option-junction records.

C1 also says a persistent mission manager must be declared at the script root before the first tick
after loading.

The episodic-scripting documentation (C3) says `trigger_mission` sent through the command queue
always returns true, whether or not the mission fired. A WH2-era missions guide (G6) calls the option
junction table the most common source of mission problems.

These are source claims, not mechanism authority.

## Cross-capability dependencies

- The objective type comes first: it decides which options, targets and wording apply
  ([true-recruitment owner](../records/true-recruitment-mission-objective.md) — a new type is
  re-checked for option compatibility).
- A target force must exist, and its identity must be handed over, before the mission is issued
  ([spawned-enemy-force…](../records/spawned-enemy-force-exact-force-mission.md)).
- A reward and any follow-up are each persisted, so reloading does not repeat them.
- A choice step is presentation unless the design says otherwise: gameplay is resolved before the
  dilemma ([forced-vassal owner](../records/forced-vassal-with-narrative-confirmation.md)).

## Feature completeness criteria

A tester observes, in the running game:

1. The mission appears at the intended moment, with its title, description and objective wording.
2. The objective starts at the right value and advances only on the intended condition and target.
3. It completes on the intended target only, and the reward arrives exactly once.
4. Failure, expiry or cancellation behaves as designed, where the mission has one.
5. Saving and reloading before and after completion repeats nothing and loses nothing.
6. Follow-up steps appear once and in order.

Not completion on its own: a mission row, a popup, or a `true` return from the trigger call.

## Common incomplete-implementation traps

| Trap | Evidence |
|---|---|
| An "own N units" objective used for recruitment completes on turn one | [true-recruitment-mission-objective](../records/true-recruitment-mission-objective.md) negative 1 |
| Hidden turn-start polling used instead of a mission: no mission panel | [same record](../records/true-recruitment-mission-objective.md) negative 2 |
| A mission issued on the first turn start shows no popup | [spawned-enemy-force…](../records/spawned-enemy-force-exact-force-mission.md) negative 1 |
| The mission and the intro queued together, mission first | [same record](../records/spawned-enemy-force-exact-force-mission.md) negative 2 |
| A faction-scoped "eliminate character" mission completes for the wrong character | [post-battle-target-identity…](../records/post-battle-target-identity-from-pending-battle-cache.md) negative 3 |
| Pre-battle state kept in an ordinary script table is lost after a manual battle | [same record](../records/post-battle-target-identity-from-pending-battle-cache.md) negative 1 |
| The trigger call's return value taken as proof the mission fired | CA documentation C3 |

## Important UNKNOWNs

- Coverage `UNKNOWN`: multiplayer.
- Central `PARTIAL` gaps: only two native objective types and one script-owned condition are covered;
  failure, expiry and cancellation are donor-only; building objectives and payloads in script is
  donor-only.
- Requirement unknown: none found.
- Open relations and dimensions: how a database objective and a script-built mission combine — C1
  says scripted objectives cannot be combined with database ones; no owner tested either way.

## What this Blueprint does not claim

- Not a list of mission tables or library calls to use.
- Not proof that a payload kind works because vanilla uses it.
- Not a current-version guarantee for any owner.

## Sources

Mechanism records linked above; donor entry
[mission-data-and-mission-manager](../donors/mission-data-and-mission-manager.md), inspected on game
9.0.4.0 (Steam build 25961564), 2026-10-31.

External sources, read 2026-10-31 (source claims, not mechanism authority):

- C1 — CA, *mission_manager* (WH3 campaign script documentation),
  chadvandy.github.io/tw_modding_resources/WH3/campaign/mission_manager.html (last updated
  2026-09-11).
- C3 — CA, *Episodic scripting*, same site, episodic_scripting.html (last updated 2026-09-11).
- G6 — Cryswar, *Missions and Dilemmas* modding guide, Steam guide 2181698111 (WH2-era, 2020-07-29).
