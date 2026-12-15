# Hidden buildings inherited from the start position still recruit

- **id**: `hidden-inherited-buildings-still-recruit`
- **Observable behaviour**: a faction's recruitment panel stops offering vanilla units that come from
  buildings the start position installed — even though those buildings were already hidden from
  construction.
- **Authority state**: `active`

## Components

### A. Removing the exact inherited instances

- **status**: `runtime_verified`
- **verified targets**: two regions whose start position installed vanilla recruitment buildings
- **observation**: restricting construction had not removed the installed levels, and because local
  recruitment is province-wide the hidden instances kept contributing their units. Removing only those
  exact inherited levels while the faction owned the regions stopped it, and legally constructed
  higher-tier buildings still granted their units. Producer: human tester.
- **validation date**: not stated in the source
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[runtime] construction availability and physical settlement contents are separate
[runtime]   -> an unavailable or hidden installed building remains a recruitment source
[runtime]   -> recruitment is the province-wide union of installed buildings
[runtime] repair: temporarily reveal only the exact restricted levels so the slot
          interface exposes them, remove the inherited instance, restore the
          restriction, record per-region completion for existing saves
```

## Mandatory companions

- Trace physical slot contents and the province-wide recruitment union before adding any data
  suppression.
- When the bad source is an inherited installed instance, remove that exact instance. When it is a
  mod-owned positive grant, remove the grant from its canonical source.
- Leave the vanilla recruitment grants untouched, so legally built buildings still work.

## Parameterizable dimensions

- The regions and the exact inherited levels.

## Applicability boundary

- Two regions in one start-position context, while owned by the faction.

## Not shown by this evidence (does not block reuse)

- Suppressing recruitment by editing vanilla grants.

## Negative knowledge

1. **Attempt**: restrict construction of the unwanted buildings.
   **Observed**: the already-installed levels kept recruiting.
   **Bounded conclusion**: hidden is not absent.

## Acceptance test for a new target

- The unwanted units no longer appear in the province's recruitment.
- A legally constructed building still grants its units.
- Existing saves are repaired once per region.

## Dependencies and compatibility

- Depends on what the start position installed.

## Provenance

Project runtime observation (human tester), project script and building source. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`shared-special-primary-permission-leak`](shared-special-primary-permission-leak.md) — the other
  recruitment side effect found in the same work.
