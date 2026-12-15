# Entitlement gate before granting paid game content

- **id**: `paid-content-entitlement-gate`
- **Observable behaviour**: a mod that directly gives the player characters, units or pool entries
  belonging to paid game content checks the player's ownership first, and on an entitled account
  every grant still happens exactly as before.
- **Authority state**: `active`

## Components

### A. Entitled path: gate in front of every grant

- **status**: `runtime_verified`
- **verified targets**: unique character spawns, reward and pool units, and completion-unlocked
  elite units — the mod's full set of direct grants
- **observation**: on a fully entitled account the gate reported every covered record as allowed and
  refused nothing; paid characters still spawned, paid units still entered the pool, and completion
  elites still registered and unlocked. Placing the gate before the grant call did not change spawn
  timing or identity, pool registration, or the elite lifecycle. Producer: human tester.
- **validation date**: 2026-09-14
- **baseline**: game ownership data as shipped at that date; the observation is bound to an account
  entitled to every product used. Game build: `unknown — the source did not state one`.

### B. Non-entitled refusal path

- **status**: `static_only`
- **observation**: none. No non-owning account was available, so the refusal behaviour is supported
  by source and structural checking only.

## Causal chain

```text
[static]  the game's ownership tables: unit-to-content-pack junctions ->
          content-pack requirements -> required products -> products
          (each product marked free or paid)
[static]  a build-time mapping from every grantable mod key to the product set
          its underlying game identity requires
[runtime] at each grant site: ask the campaign manager whether the faction has the
          product or is AI
[runtime]   -> allowed -> proceed to the grant API unchanged
[static]    -> refused -> return before the grant API; a reinforcement simply omits
                the unit
```

## Mandatory companions

- Ownership requirements come from the game's own ownership tables, never from key prefixes: a unit
  shipped with one DLC can be gated by a different product.
- Preserve the game's own logic: OR across content packs and requirement sets, AND within a set.
- A mod wrapper maps to the game identity it reuses — its underlying land unit, or its donor unit.
- Only paid content is gated; free and unowned-classified content keeps its behaviour.
- The gate fails closed on an unmapped key, an unavailable ownership API, or an internal error.
- The refusing check sits in the same function as the grant call, immediately before it.

## Parameterizable dimensions

- The grantable keys and their mapping to products; the grant sites.

## Applicability boundary

- Single-player campaign, direct grants to the human player's faction, on an account entitled to
  everything covered.

## Not shown by this evidence (does not block reuse)

- The non-entitled runtime path (component B).
- AI-only content, passive references, art, voice or UI, and engine-granted items that carry their
  own ownership rows.
- Any claim that the grant APIs enforce ownership themselves.

## Negative knowledge

1. **Attempt**: rely on the spawn or pool APIs to enforce entitlement.
   **Observed**: the game's own scripts check entitlement before these grants; the APIs do not.
   **Bounded conclusion**: the check belongs in the mod, before the call.
2. **Attempt**: infer entitlement from key prefixes, data presence or AI ownership.
   **Observed**: prefixes do not match requirements — one example unit ships in one DLC and requires
   a different product entirely.
   **Bounded conclusion**: read the ownership tables.
3. **Attempt (boundary)**: treat a non-owner receiving paid content as a passing test.
   **Bounded conclusion**: that outcome is the failure this gate exists to prevent.

## Acceptance test for a new target

- On an entitled account, every gated grant still happens, with unchanged timing and identity.
- Every grant call site is preceded, in the same function, by a refusing check of the right kind.
- An unmapped key or an unavailable ownership API refuses rather than proceeding.
- The non-entitled path needs its own observation on a non-owning account before it may be claimed.

## Dependencies and compatibility

- The mapping is derived from the game's shipped data and must be refreshed after a game patch.
- The source project generated and checked the mapping with its own build tooling; this record
  describes the causal requirement, not that tooling, and does not recommend recreating it.

## Provenance

Project runtime observation (human tester) on an entitled account, project script source, inspection
of the game's ownership tables, project release-dependency audit. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`first-tick-one-shot-unit-grant`](first-tick-one-shot-unit-grant.md) — a grant site this kind of
  gate protects.
- [`faction-mercenary-pool-entry-registration-and-stock`](faction-mercenary-pool-entry-registration-and-stock.md)
  — another grant site, with different APIs.
