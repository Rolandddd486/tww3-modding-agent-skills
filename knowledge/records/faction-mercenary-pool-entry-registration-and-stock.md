# Faction mercenary pool: entry registration and stock increments

- **id**: `faction-mercenary-pool-entry-registration-and-stock`
- **Observable behaviour**: a faction gains a special paid-recruitment button and panel, and units
  registered into its mercenary pool can be recruited and later increased in stock.
- **Authority state**: `active`

## Components

### A. Runtime registration creates the visible entry (positive stock)

- **status**: `runtime_verified`
- **verified targets**: one faction pool; four unit controls, including cross-culture units
- **observation**: the special recruitment button appeared, the panel opened, and the seeded unit was
  recruitable. Producer: human tester.
- **validation date**: 2026-05-23
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Singular versus plural API split

- **status**: `runtime_verified`
- **verified targets**: the same units
- **observation**: an existing entry went from 1/10 to 2/10 and higher with the plural call; a fresh
  unit produced no visible entry until the singular call registered it first. Producer: human tester.
- **validation date**: 2026-05-23
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### C. Registering an entry with zero stock to hide it

- **status**: `runtime_rejected`
- **observation**: the zero-count registration still produced a visible `0/10` card. Producer: human
  tester (screenshot).
- **validation date**: 2026-09-09
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### D. First-award visibility with no seeded entry, and its save/load behaviour

- **status**: `runtime_pending`
- **observation**: none. After the zero-stock rejection, the source project removed the seed so the
  first genuine positive award owns entry creation. That production cleanup was accepted only
  implicitly (the user moved on to unrelated work without reporting a defect); button availability
  before any award is explicitly not promised, and save/load of this path was not observed.
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### E. Removing an already-registered entry

- **status**: `static_only`
- **observation**: no supported removal route was established. Existing saves may keep a previously
  registered zero-stock entry; absence must be confirmed in a fresh campaign.

## Causal chain

```text
[static]  mercenary pool + faction binding + unit groups + pool/group junctions + UI info/text
[runtime] first-tick or event-driven runtime instantiation
[runtime]   -> singular add (cm:add_unit_to_faction_mercenary_pool) registers a NEW entry
                 and its initial stock, and is the proven gate for a visible button
[runtime]   -> persisted per-unit registered state
[runtime] dilemma with a harmless TEXT_DISPLAY payload
[runtime]   -> choice event -> resolver -> add helper
[runtime]       -> unregistered unit: singular call
[runtime]       -> registered unit: plural add (cm:add_units_to_faction_mercenary_pool) increments
[runtime] paid recruitment panel consumes the stock
[static]  save/load -> registered-state restoration and one-time pool init
```

## Mandatory companions

- Static pool tables alone do not instantiate a runtime pool; at least one faction-level singular add
  is the proven gate for the visible button.
- The two calls are not interchangeable: singular registers, plural increments.
- Stock mutation happens in the script handler, not in the dilemma payload.
- The choice's idempotency flag is set only after the add helper reports success.
- Every grantable unit is included in the persisted candidate iteration, or the split breaks after a
  reload.

## Parameterizable dimensions

- Pool key, UI info and text, unit/group catalogue, choice mappings.

## Applicability boundary

- One faction's own special recruitment pool, seeded with positive stock, in single-player.
- Cross-culture units worked, but each unit's permissions were confirmed individually.

## Explicitly not authorized

- Province pools, raise-dead style features, or other recruitment sources.
- Claiming the button appears before any award (component D is pending).
- Any entry removal or save migration route (component E).
- Copying a removal API from another title in the series.

## Negative knowledge

1. **Attempt**: rely on static database pool rows alone.
   **Observed**: no button appeared, including for a vanilla-faction control.
   **Bounded conclusion**: runtime instantiation is required; the absence was not caused by
   cross-culture units, an empty pool, or a third-party mod.
2. **Attempt**: force display of an uninstantiated pool with the "allow empty pool access" flag.
   **Observed**: no effect.
3. **Attempt**: use the engine's add-mercenary dilemma payload to grant stock.
   **Observed**: a real four-option dilemma was refused issue; moving the grant into a script handler
   with a harmless display payload fixed it.
4. **Attempt**: call the plural add for a unit with no entry.
   **Observed**: no script error, but no visible entry.
5. **Attempt**: call the singular add again for an existing entry.
   **Observed**: visible stock did not increase.
6. **Attempt**: set the choice gate before the add succeeded.
   **Observed**: later forced choices were short-circuited.
7. **Attempt**: register with zero stock so nothing shows (component C).
   **Observed**: a visible `0/10` card.
   **Bounded conclusion**: zero stock is not an absent entry.
   **Does not prove**: that no removal route exists anywhere — only that none was found.

## Acceptance test for a new target

- The button appears and the panel opens with correct text.
- A new unit registers through the singular call and is recruitable.
- The same unit increments from N to N+amount through the plural call.
- After a reload, the plural path continues without re-registering or resetting.
- Each dilemma choice adds its intended unit and the gate is not set early.

## Dependencies and compatibility

- The behaviour of a pool created only by data versus by runtime call is engine behaviour; re-verify
  after a game update.
- No third-party mod dependency was established; a vanilla-faction control behaved the same way.

## Provenance

Project runtime observation (human tester, two dates plus one screenshot), project script source,
project research reports on recruitment UI registration. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).
- [`first-tick-one-shot-unit-grant`](first-tick-one-shot-unit-grant.md) — direct granting instead of a pool.
- [`true-recruitment-mission-objective`](true-recruitment-mission-objective.md) — a mission that counts recruitment, which is a different capability from owning a pool.
- [`paid-content-entitlement-gate`](paid-content-entitlement-gate.md) — what to check before a pool entry grants paid content.
