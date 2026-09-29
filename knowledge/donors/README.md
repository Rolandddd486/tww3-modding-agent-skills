# Vanilla donor / reference entries (prototype)

Navigation knowledge: **where vanilla demonstrates a capability, and what to inspect there**. See
[`../../ARCHITECTURE_DIRECTION.md`](../../ARCHITECTURE_DIRECTION.md) §9.

A donor entry is not a mechanism owner, not permission to copy, not a universal architecture, and
not proof that a custom implementation will work. What an inspection of a donor establishes becomes
mechanism knowledge in [`../records/`](../records/).

Every entry here was inspected on game **9.0.1.0** (Steam build 25546563) on 2026-09-28, reading the
installed data read-only with the `rpfm_cli` bundle labelled 4.7.109 (binary reports 4.7.4) and
schema `5d841c5`. Donor facts are version-sensitive; re-inspect current data before relying on one.
Nothing vanilla is reproduced — only keys, column names, counts and structural relationships.

Each entry records a **donor status**: `inspected` (the structure named was read in current data or
scripts) or `candidate` (relevance is plausible but a named link was not verified).

Only donors used by the first Blueprint prototypes exist here. There is no donor taxonomy.

| Donor | Status | Used by |
|---|---|---|
| [hud-management-round-buttons](hud-management-round-buttons.md) | inspected | Campaign UI Panel |
| [hunters-panel](hunters-panel.md) | candidate | Campaign UI Panel |
| [great-game-rituals-counter](great-game-rituals-counter.md) | inspected | Campaign UI Panel, Pooled Resource |
| [imperial-supplies-milestone-bar](imperial-supplies-milestone-bar.md) | inspected | Pooled Resource, Campaign UI Panel |
| [cathay-harmony-resource-widget](cathay-harmony-resource-widget.md) | inspected | Campaign UI Panel, Pooled Resource |
| [emp-progress-script-driven-resource](emp-progress-script-driven-resource.md) | inspected | Pooled Resource |
| [daemon-prince-god-points-threshold-unlocks](daemon-prince-god-points-threshold-unlocks.md) | inspected | Pooled Resource |
| [ogre-meat-unit-upkeep-cost](ogre-meat-unit-upkeep-cost.md) | inspected | Pooled Resource |
| [legendary-lord-subtype-profile](legendary-lord-subtype-profile.md) | inspected | Unique Lord |
| [legendary-character-unlock-framework](legendary-character-unlock-framework.md) | inspected | Unique Lord |
| [unique-agents-registry](unique-agents-registry.md) | inspected | Unique Lord, Pooled Resource |
