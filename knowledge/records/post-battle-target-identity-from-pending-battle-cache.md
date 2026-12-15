# Post-battle target identity from the persisted pending-battle cache

- **id**: `post-battle-target-identity-from-pending-battle-cache`
- **Observable behaviour**: after a battle, a script can still tell which character subtypes fought
  and on which side, and can act on "the player defeated target X" for both auto-resolved and
  manually fought battles, including when the manual battle reloads the campaign.
- **Authority state**: `active`

## Components

### A. Post-battle identity rebuilt from the campaign manager's persisted cache

- **status**: `runtime_verified`
- **verified targets**: one legendary-lord target in an AI-attacker / player-defender manual battle
  that reloaded the campaign; plus the previously working auto-resolve path over a registry of twelve
  targets
- **observation**: before the fix, the manual battle produced no objective write after reload; after
  reading the persisted cache at battle completion, the same scenario set the defeat condition. Logs
  recorded the loading event, cache restore, and the battle-completion decision. Producer: human
  tester in the running game, confirmed the same day.
- **validation date**: 2026-09-16
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Two-flag one-shot completion gate

- **status**: `runtime_verified`
- **verified targets**: a twelve-target shared task chain; two specific targets additionally proved
  both completion orders, single-condition negative paths, and that defeating a non-target character
  does not pass the gate
- **observation**: reward fired once when both conditions were true, in either order, and never for
  single-condition or wrong-target cases. Producer: human tester.
- **validation date**: 2026-08-22
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### C. Runtime-only snapshot of pre-battle identity

- **status**: `runtime_rejected` (see negative knowledge)

## Causal chain

```text
[runtime] region ownership change event -> re-check the region's live owner -> condition A flag (persisted)
[static]  pre-battle event -> the campaign manager caches participants for its own purposes
[runtime] campaign manager saves that cache (attacker/defender participant entries) and restores it on load
[runtime] battle-completed event -> re-scan the restored cache
             -> per participant: character subtype via the family-member cqi getter
                (`character_details():character_subtype_key()`)
             -> plus embedded-character subtype strings carried in the cache
             -> plus which side the player was on
[runtime] player's own faction participated and won -> condition B flag (persisted)
[runtime] A && B && not yet rewarded -> one-shot completion -> reward
[static]  a visible engine mission may present the conditions, but never gates the reward
```

The cache is rebuilt on the next pre-battle event; the evidence records no post-battle clear.
Vanilla script that reads the same cache after a battle exists (defeated-legendary-lord traits and an
enemy-subtype query in a DLC script), which is how the route was identified.

## Mandatory companions

- Each condition has its **own persisted flag**; the completion gate reads flags, not live state.
- Ownership condition is written only after re-checking the region's **live owner**; the event
  argument alone is not treated as truth.
- Project-side per-battle tables are rebuilt or cleared at each pre-battle and battle-completion
  event so one battle cannot contaminate the next.
- The reward is one-shot and idempotent across reloads.

## Parameterizable dimensions

- The target subtype key, the region/ownership condition, the reward, and the follow-up step.
- The number of registered targets (the shared gate served twelve).

## Applicability boundary

- Player faction must participate and win; the evidence covers auto-resolve and a manual battle where
  the player was the defender.
- Single-player campaign.
- Targets in the verified set were immortal legendary lords.

## Not shown by this evidence (does not block reuse)

- Third-party, ally or AI-versus-AI defeats counting as the player's defeat.
- Siege, ambush and night battles — explicitly UNKNOWN in the source evidence, which notes that
  vanilla trait code narrows participant handling for some of these.
- Non-immortal targets; multiplayer.
- Extending the two targets' negative-path evidence (wrong character, single condition) to targets
  that were not individually tested.
- Treating static coverage of a target registry as per-target runtime acceptance.

## Negative knowledge

1. **Attempt**: store the pre-battle identification result in an ordinary runtime script table and
   consume it at battle completion.
   **Observed**: auto-resolve worked; after a manually fought battle the campaign script reloaded,
   the table was empty, and battle completion silently wrote nothing.
   **Bounded conclusion**: runtime script state does not survive a manual battle's campaign reload;
   post-battle identity must come from state the campaign manager persists.
   **Does not prove**: that pre-battle scanning is useless (it remains valid as a diagnostic), or
   anything about other script state that is explicitly saved.
2. **Attempt**: read the defeated character's subtype through a different method name on the
   post-battle character interface.
   **Observed**: returned a false value for the tested target, so the defeat was missed.
   **Bounded conclusion**: use the verified subtype-key getter on the cached family-member cqi.
   **Does not prove**: that the other interface is invalid for other purposes.
3. **Attempt**: use a visible engine mission of the "eliminate character in battle" family, scoped by
   faction, as the authoritative completion condition.
   **Observed**: it can complete when a different character of the same faction is defeated.
   **Bounded conclusion**: that mission form is acceptable as presentation only.
   **Does not prove**: that no engine mission can express a precise target condition.

## Acceptance test for a new target

- Both completion orders complete once, and only once.
- A single satisfied condition does not reward.
- Defeating a non-target character does not pass the gate.
- The target is defeated in a **manual** battle (including one where the player defends and the
  campaign reloads) and the condition is still written.
- Reward and follow-up survive save/load without repeating.

## Dependencies and compatibility

- Depends on the campaign manager's own save/restore of its pending-battle cache and on the
  subtype-key getter existing in the current game scripts; verify both before reuse.
- No third-party mod dependency in the migrated contract.

## Provenance

Project runtime observation (human tester, two dates), project script source, current vanilla script
inspection (campaign manager library and two vanilla consumers of the same cache). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
