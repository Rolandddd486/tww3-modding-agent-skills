# Hiding cards in a native panel by exact component id

- **id**: `native-panel-card-hiding-by-exact-component-id`
- **Observable behaviour**: specific inherited cards disappear from a native recruitment-style panel
  while the mod's own cards stay visible, and the list reflows without empty slots.
- **Authority state**: `active`

## Components

### A. Bounded lookup and hide by exact component id

- **status**: `runtime_verified`
- **verified targets**: six inherited vanilla cards present in that runtime; three mod cards that had
  to stay visible
- **observation**: all six inherited cards were suppressed, the three mod cards remained visible at
  their stock, the list reflowed cleanly, and no mod card was hidden. Producer: human tester.
- **validation date**: 2026-07-16
- **baseline**: `unknown — original evidence did not establish a game-version baseline`
- **note**: four further optional targets were not generated in that runtime; their absence is
  neutral and proves nothing about them.

### B. Lifecycle coverage beyond the first open

- **status**: `runtime_pending`
- **verified targets**: none
- **observation**: close/reopen, recruitment-refresh and save/load UI lifecycles were not observed;
  neither was a runtime in which the four optional targets exist.

### C. Read-only classification before and after the filter

- **status**: `runtime_verified`
- **verified targets**: one faction's renown-style panel, six panel generations, ten pool entries
- **observation**: a read-only observer wrapped the filter and made no mutating calls. In every
  generation it recorded nine cards created visible before the filter and hidden by it, none created
  and left visible, and one entry present in the pool model whose card the panel never generated.
  Producer: human tester, with the observer's runtime log.
- **validation date**: 2026-09-20
- **baseline**: `unknown — the source did not state a game build for this observation`
- **bounds**: this validates the classification route only. It does not validate any mechanism that
  would stop the cards being created, and it does **not** promote component B: the source still
  lists close/reopen, refresh and save/load as pending.

## Causal chain

```text
[runtime] panel-opened event for the recruitment panel, or the panel's own refresh buttons
[runtime]   -> bounded short delay, then reacquire the panel and the exact known list container
                 (a fixed hierarchy path ending in the list box)
[runtime]   -> find the child by the complete component id
                 (here: "<main_unit_key>_mercenary")
[runtime]   -> verify the found component's own Id() equals that id
[runtime]   -> SetVisible(false) as the only mutation
[runtime]   -> optional single longer fallback attempt, only on panel/list failure,
                 a missing required target, or an exact-id failure
```

## Mandatory companions

- Lookup starts from the confirmed list container, never from the UI root.
- The complete component id is used, and the component's own id is verified before mutation.
- Components are reacquired on every panel generation and never cached.
- The attempt schedule stays finite (one short attempt plus at most one conditional fallback).
- Mod-owned cards are explicitly excluded from the suppression registry.

## Parameterizable dimensions

- The registry of target keys and their required/optional classification.
- The panel event used to trigger, within the same bounded schedule.

## Applicability boundary

- One faction's native renown-style recruitment panel, in a runtime where the six inherited cards
  were generated.
- The hierarchy path is part of the applicability condition and is patch-sensitive.

## Not shown by this evidence (does not block reuse)

- Any lifecycle claim beyond the first observed open (component B is pending).
- Inferring DLC ownership or entitlement from a card's absence.
- Selecting cards by position, text, image, price or rank instead of exact id.

## Negative knowledge

1. **Attempt**: recursively enumerate the live units panel with child-count/find traversal to discover
   the cards, even once, shortly after the panel event.
   **Observed**: native crash. Listener dispatch and the same delay schedule without traversal both
   passed. A script-level protected call did not make it safe.
   **Bounded conclusion**: do not perform root-wide recursive traversal of this live panel; reacquire
   a bounded known hierarchy and use exact ids.
   **Does not prove**: that all traversal anywhere in the UI crashes.
2. **Attempt**: compare a candidate card's direct parent address for equality as a safety guard.
   **Observed**: it rejected six valid exact-id cards and prevented every hide call.
   **Bounded conclusion**: parent-address equality is not a valid guard here.
3. **Attempt**: remove inherited cards by data instead — dedicated pool isolation, faction event
   restrictions, or registering with zero stock.
   **Observed**: pool isolation did not remove the cards; restrictions locked them but left them
   visible; zero-stock registration did not remove them.
   **Bounded conclusion**: these data routes do not remove an existing card from this panel.
   **Does not prove**: that they fail for other panels or other purposes.
4. **Attempt**: bind to the bare units-panel open event.
   **Observed**: it fired before the native cards existed.
   **Bounded conclusion**: use the specific panel event plus the bounded retry.

5. **Attempt (observation)**: treat a card's absence from the panel as the entry's absence from the
   pool.
   **Observed**: one entry existed in the pool model in every generation while its card was never
   generated (component C).
   **Bounded conclusion**: model presence and card generation are separate facts; observe the model
   directly.

## Acceptance test for a new target

- Every required inherited card is absent after the panel opens.
- The filter can hide a card faster than a person can reliably see it, so "I never saw it" is not
  evidence about whether the card was created. Where that distinction matters, log each target
  before and after the filter and classify it as never created, created then hidden, or created and
  not hidden.
- Every mod card remains visible with correct stock.
- The list reflows without gaps.
- The same result holds after close/reopen, after a recruitment refresh, and after save/load — each
  observed, not inferred (currently pending even for the original targets).

## Dependencies and compatibility

- Depends on the current UI hierarchy path and on component ids derived from unit keys; both can
  change with a game patch.
- The evidence came from a faction that inherits vanilla cards; a different faction or panel needs its
  own registry and verification.
- Where the inherited cards come from matters for whether a filter is needed at all. In the source
  project the game's own pool bindings never gave these cards to the faction, and the project added
  none; campaigns started from a third-party start position showed them, while campaigns started
  from two other start positions did not. That pool state is persisted in saves made on that start
  position. This is established from data inspection and per-start-position runtime counts, not
  from a separate causal test, and it is why the source keeps the filter as its stable route.

## Provenance

Project runtime observation (human tester), project script source, project probe reports. Migration
details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`faction-mercenary-pool-entry-registration-and-stock`](faction-mercenary-pool-entry-registration-and-stock.md)
  — the pool whose entries these cards display, including the crash boundary on repeated
  registration.
