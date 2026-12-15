# Overriding a start position with raw, byte-identical bytes

- **id**: `raw-startpos-byte-override`
- **Observable behaviour**: a mod pack that carries another provider's campaign start-position file,
  unchanged byte for byte, wins the same path and the new campaign reaches the map — while a
  decoded-and-re-encoded copy of the same file crashes before the first tick.
- **Authority state**: `active`
- **Primary value**: negative knowledge about re-encoding, with a narrow positive control.

## Components

### A. Raw payload in a mod pack, winning a proven load order

- **status**: `runtime_verified`
- **verified targets**: one third-party start-position payload, one campaign path, one proven load
  order
- **observation**: the pack carrying the raw, never-decoded payload overrode the same path under the
  proven order, and a new campaign reached the map without a crash. Producer: human tester.
- **validation date**: 2026-06-26
- **baseline**: game build `unknown — the source did not state one`; the payload came from a named
  third-party start-position provider as it was at that date

### B. Zero-edit decode and re-encode with one tool version

- **status**: `runtime_rejected`
- **observation**: a zero-edit decode and re-encode through **RPFM 5.0.3**'s server produced an identical
  decoded tree hash, but the output grew from about 12 MB to about 49 MB; under the proven winning
  order both the zero-edit pack and a four-field edit crashed before the first tick. An earlier
  zero-edit pass was withdrawn because its load order had not been proven.
- **validation date**: not stated in the source
- **baseline**: tool **RPFM 5.0.3** (server); game build unknown

## Causal chain

```text
[static]  trusted provider pack -> the start-position entry
[static]    -> raw extraction, no semantic decode or re-encode
[static]    -> pin size and byte hash
[static]    -> raw add to the mod pack at the identical campaign path
[runtime]   -> the mod pack wins the duplicate path under a PROVEN load order
[runtime]   -> new campaign loads natively -> first map and turn
```

## Mandatory companions

- Byte identity, not decoded-tree identity.
- A provable load order: identical visuals with zero edits do not show which provider won the path.
- Refuse to continue silently when the provider or version drifts; re-pin first.

## Parameterizable dimensions

- The campaign path, the controlled provider set and the output pack.

## Applicability boundary

- One payload, one path, one load order, single-player new campaigns.

## Not shown by this evidence (does not block reuse)

- Editing start-position values, any re-encoding, compression or semantic patch.
- Using a raw-override pass as evidence that custom references inside a start position work: the raw
  payload contains no custom values.

## Negative knowledge

1. **Attempt**: decode and re-encode a start position with zero edits using RPFM 5.0.3.
   **Observed**: same decoded tree, very different bytes, crash before the first tick (component B).
   **Bounded conclusion**: a semantic round-trip is not binary compatibility for that tool version.
   **Does not prove**: anything about other tool versions or serializers — each needs its own
   zero-edit, winning-order runtime test.
2. **Attempt**: accept a zero-edit test without a proven load order.
   **Observed**: withdrawn once the order was examined.

## Acceptance test for a new target

- The pack's entry hash equals the source's.
- The mod provider demonstrably wins the path.
- A new campaign reaches the map and completes a turn.

## Dependencies and compatibility

- Depends on the provider's payload and on game updates that change the start-position format;
  re-pin on either.
- A third-party start position may not be redistributable; that is a licensing question this record
  does not answer.

## Provenance

Project runtime observation (human tester), project compatibility record and preserved hash evidence.
Migration details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
