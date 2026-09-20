# External evidence and donors

How to consume sources outside this repository's knowledge records.

## Source types

No source type is privileged by name. Prefer, in rough order, the source most likely to describe the
current game:

1. current modding documentation for the game;
2. maintained technical guides and tutorials;
3. targeted inspection of current game data, schema, scripts and UI definitions;
4. maintained community implementations that solve the same mechanism;
5. older or informal discussion, clearly labelled as such.

External sources guide discovery. They never establish current behaviour in the running game; only
runtime evidence does.

A curated tutorial corpus, if a host project maintains one, is an optional project convenience. It
does not outrank targeted inspection of current game data, and this workflow does not depend on one.

## Consume evidence, do not cite it

For every materially relevant source, be able to state concisely:

1. what it establishes;
2. which evidence is being used;
3. its role in the next action — `SOURCE`, `CORROBORATION`, `CONSTRAINT`,
   `CONTRADICTION / CORRECTION`, or `NO MATERIAL COVERAGE`;
4. which important edge it does not support.

Preserve granularity. If a guide documents one field, API, junction, constraint or partial example,
record only that. Do not reconstruct a full architecture from a source that does not contain one, and
do not claim influence merely because a source appears in a list. Independent agreement is valid
corroboration; research need not overturn the prior hypothesis to be useful.

## Community donors

Use donor implementations when an unexplained runtime failure needs structural evidence:

1. identify one to three implementations of the same or closest causal mechanism;
2. rank them by mechanism similarity, never by popularity or theme;
3. inspect only the closure that matters — the relevant data rows, script, UI, registration and
   lifecycle;
4. treat what you find as structural implementation evidence only. A donor's apparent success is not
   evidence about the current game or about your project;
5. understand a donor's full relevant closure before reducing it: companion data, registration,
   ownership, scripts, native lifecycle, UI hierarchy and context, hardcoded keys, campaign
   assumptions, synchronization;
6. do not copy a donor wholesale, and do not remove donor structure before establishing which parts
   are causal.

Do not acquire third-party content on your own initiative: no subscribing, downloading, cloning,
installing or copying another author's mod or package. Inspect what the user already has, and report
any candidate you could not inspect so the user can decide.

Respect other authors' work when recording findings: keep names, keys, relationships and bounded
conclusions; do not reproduce their content.
