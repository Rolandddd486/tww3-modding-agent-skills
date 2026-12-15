# A mod introduction shown through an existing event presentation

- **id**: `scripted-intro-event-card`
- **Observable behaviour**: at the start of a new campaign, a mod-written introduction card with its
  own title, subtitle and body appears after loading and dismisses natively.
- **Authority state**: `active`

## Components

### A. Stock event presentation selected by index, issued through the intervention queue

- **status**: `runtime_verified`
- **verified targets**: one faction, local single-player
- **observation**: the user confirmed the introduction appeared and closed; the log showed the issue,
  the visible project title a tenth of a second later, and dismissal. Producer: human tester, with a
  runtime log.
- **validation date**: 2026-09-05
- **baseline**: `unknown — the source did not state a game build for this observation`

### B. Private presentation registrations

- **status**: `runtime_rejected`, as a combination — the cause is **not** isolated
- **observation**: a private selector with its own companion rows, instant open and an empty image did
  not show. The passing candidate changed several things at once — stock selector and artwork, no
  picture hiding, and deferring a competing turn-one dilemma — so it does not establish which private
  condition failed, whether an empty image is the problem, or whether the index has a limit.

### C. Save/load no-repeat, link destinations, hover highlights

- **status**: `static_only`
- **observation**: structurally checked only.

## Causal chain

```text
[runtime] new campaign -> a saved pending flag
[runtime]   -> wait for loading-screen and cutscene clearance
[runtime]   -> native trigger_transient_intervention queue
[runtime]   -> show_message_event(title, subtitle, body, persistent = true, index)
[static]  the index selects an EVENT PRESENTATION, not just an image:
          campaign_group_member_criteria_values (value = index, member = a vanilla
          scripted-intro event) -> campaign_group_members -> campaign_groups
          -> event_feed_message_events (scripted persistent event, faction
          target, standard, instant open, stock auto-open filters)
[runtime]   -> the standard event card shows the mod text; native dismissal
               completes the intervention
[runtime] a short observation timeout releases the queue and keeps the flag
          pending rather than recording false success
```

## Mandatory companions

- Reuse the existing vanilla presentation rows unchanged; the mod's strings are call parameters.
- Issue through the transient-intervention queue after loading and cutscene clearance.
- Record success only on observing the visible title; on timeout, keep the pending flag.

## Parameterizable dimensions

- Title, subtitle and body text, preserving the native link parser.

## Applicability boundary

- Local single-player, one faction, the stock presentation for that faction's race.

## Not shown by this evidence (does not block reuse)

- A private selector, different artwork registration, a blank image, multiplayer, or altered event
  ownership: each is a material delta, and component B does not say which one fails.
- Link destinations, hover resolvers, and save/reload replay (component C).

## Negative knowledge

1. **Attempt**: issue the card directly during the opening dilemma, with auto-open suppression, and set
   a seen flag after the call.
   **Observed**: no card, and a false seen flag.
2. **Attempt**: issue it through the native queue with a type-0 presentation.
   **Observed**: delivered, but no visible card.
3. **Attempt**: a private selector with companion rows, instant open and an empty image.
   **Observed**: no card.
   **Does not prove**: any single cause — several material variables changed between this and the
   passing candidate. Do not repeat the failed combination, and do not cite either conjecture as a
   root cause.

## Acceptance test for a new target

- The card appears after loading, with the mod's title, and closes natively.
- A timeout leaves the flag pending instead of marking success.
- It does not reappear after a reload (observe this; it is not yet observed).

## Dependencies and compatibility

- The index-to-presentation mapping must be re-verified against current game data after an update.

## Provenance

Project runtime observation (human tester, with a runtime log), project script source, current
vanilla campaign-group and event-feed data inspection. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`native-faction-intro-minimal-definition`](native-faction-intro-minimal-definition.md) — the native
  intro that precedes it.
