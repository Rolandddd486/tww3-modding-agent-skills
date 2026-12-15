# Promoting an AI faction's stance does not make it join a war

- **id**: `ai-stance-promotion-does-not-recruit-allies`
- **Observable behaviour**: a script watches for an aggressor declaring war on a protected faction and
  then promotes a neighbouring AI faction's stance toward the aggressor to its most hostile level —
  expecting the neighbour to join in; it does not.
- **Authority state**: `active`
- **Primary value**: negative knowledge.

## Components

### A. One-shot reactive stance promotion

- **status**: `runtime_rejected`
- **verified targets**: one protected faction, one intended ally, two aggressors, two fresh campaigns
- **observation**: in both runs the trigger fired and the stance request executed, but the intended ally
  never went to war with either aggressor before the protected faction collapsed. In one run the ally
  was itself dead before turn 50. Producer: automated harness, two runs, one of which ran to its
  scheduled end.
- **validation date**: not stated in the source; both runs belong to the same
  benchmark round
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[runtime] observe a named aggressor proposing war against the protected faction
[runtime]   -> request the ally's stance toward that aggressor be promoted to the
               most hostile level (nothing else: no forced war, contact, peace,
               alliance, join-war, movement)
[runtime]   -> the ally does not join the war in either run
```

## Mandatory companions

- None: this record documents a route that did not work.

## Parameterizable dimensions

- None.

## Applicability boundary

- Two runs, one faction triple, one stance change. The protected faction's collapse cut both runs
  short of any late-game effect.

## Not shown by this evidence (does not block reuse)

- A general claim about AI diplomacy, or about stance changes in other contexts.
- Strengthening this into forced war, alliance or global hostility without renewed investigation.

## Negative knowledge

1. **Attempt**: make an AI faction a regional supporter by a one-shot stance promotion toward an
   aggressor.
   **Observed**: no natural war participation before the protected faction fell, in both runs.
   **Bounded conclusion**: do not reuse this as a support mechanism.
   **Does not prove**: that stance has no effect on AI war choices over longer horizons or in other
   configurations — two runs cannot show that.

## Acceptance test for a new target

- Not applicable. A future candidate needs a materially different causal edge and its own discovery.

## Dependencies and compatibility

- None.

## Provenance

Automated harness runtime observation (two fresh campaigns), project closure note. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
