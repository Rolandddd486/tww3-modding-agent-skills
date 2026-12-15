# Using the TWW3 Modding Kit

## The loop

| Step | Who | What happens |
|---|---|---|
| 1. Goal | you | describe what the player should see |
| 2. Route | agent | a broad goal opens its [Composition Blueprint](../knowledge/blueprints/README.md); a narrow one goes to its record in the [index](../knowledge/INDEX.md) |
| 3. Reuse | agent | proven mechanisms are reused with every part they need, within their stated limits |
| 4. Donors | agent | vanilla examples are inspected for parts that only a donor covers |
| 5. Discovery | agent | real unknowns are researched first: current game data, guides, then a small probe if needed |
| 6. Build | agent | the smallest change that keeps everything proven, written into your mod project |
| 7. Checks | agent | your pack tool's structural diagnostics; a review of exactly what changed |
| 8. Test | **you** | run the game and report what you saw |
| 9. Closure | agent | what was learned is written to `tww3-knowledge/`, including what failed |

The agent reports two separate results:

- **mechanism match**: whether a proven mechanism applies;
- **target acceptance**: whether *your* version passed in game.

"Exact, runtime pending" means the route is proven, but your target still needs your test.

## Things to ask

**Broad goals** start at a Blueprint:

- "Create a custom unit for my faction, recruitable from its barracks."
- "Make a three-level building chain that gives my armies more armour."
- "Add a technology tree tab for my faction."
- "Build a mission chain that ends with a hero joining me."
- "Give my faction a renown-style recruitment pool."
- "Make this faction playable."

Expect a first answer that lists the feature's parts and marks each one:

- **COVERED**: a record proves it;
- **PARTIAL**: proven only for some forms;
- **DONOR_ONLY**: only a vanilla example exists;
- **UNKNOWN**: nothing is known yet.

It then proposes what to investigate first. A good answer names the gap ("no record covers
recruitment from a mod building") rather than guessing an implementation.

**Narrow goals** go straight to one record:

- "Add this unit to a settlement garrison."
- "Give the army of this hero frenzy through a hidden skill."
- "Give my hero's army Slow Death (渐亡毒) attacks instead." This is the same route with a different
  payload: the agent should follow the
  [unit payload delivery pattern](../knowledge/patterns/unit-payload-delivery.md), not start from
  scratch.
- "My custom technology nodes flash and disappear — why?"

**Diagnosing** a failure: describe exactly what happened in game. After the first unexplained
failure, the agent stops guessing. It names what the failure disproved and investigates that edge
instead of trying variants.

## Reading a Blueprint

Each row of a Blueprint's matrix is one part of the feature and carries two independent judgements:

- **Requirement**: is this part needed for *your* goal? `REQUIRED`, `CONDITIONAL — <when>`,
  `OPTIONAL`, or a member of a group such as "at least one way to obtain the unit".
- **Coverage**: is it already known how to build it? COVERED, PARTIAL, DONOR_ONLY or UNKNOWN, as
  defined above.

A `REQUIRED` + `UNKNOWN` row is the most useful one: the feature needs it and nobody knows how yet,
so that is where research starts. The full reading guide is
[knowledge/blueprints/README.md](../knowledge/blueprints/README.md).

## Your in-game tests

When the agent asks you to test, it says what to look for. Report:

- what you saw, step by step, including anything that did not happen;
- the game version, and any other mods that were enabled;
- screenshots or log lines if you have them.

"It works" is not a test report. "The unit appears in the barracks at level 2, recruits, and fights
with its own ability" is. The agent never treats your silence or a new request as a pass. A failure
is useful too: it becomes negative knowledge, so nobody repeats it.

## Where knowledge goes

- The kit's library is read-only from your project's point of view; an update replaces it.
- Your project's findings go into `tww3-knowledge/records/`, listed in `tww3-knowledge/INDEX.md`, in
  the same [format](../schemas/knowledge-record.md). The agent writes them after each meaningful
  result, and only for knowledge another person could reuse or get wrong.
- If a finding would help everyone, it can be contributed back to the kit:
  [CONTRIBUTING.md](../CONTRIBUTING.md).

## What the kit will not do

- Claim a behaviour works without an in-game observation.
- Invent tables, keys, events, UI paths or engine behaviour. It says "unknown" and investigates.
- Copy another author's mod or the game's own files into your project, or download mods for you.
- Create persistent feature-specific validators. Structural checks belong to your pack tool;
  behaviour belongs to the game.
- Launch the game, or build and deploy packs on its own. It does those only with the tools and
  permissions you give it in `PROJECT.md`.
