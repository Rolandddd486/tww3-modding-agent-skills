# Faction and race card images on the campaign-select screen

- **id**: `campaign-select-card-images`
- **Observable behaviour**: a custom faction's leader card on the campaign-select screen shows its own
  image cleanly inside the card frame, rather than a distorted or clipped one.
- **Authority state**: `active`

## Components

### A. Faction card image

- **status**: `runtime_verified`
- **verified targets**: one faction card, with a user-supplied image at the slot's native size
- **observation**: the image rendered correctly in the card. Producer: human tester.
- **validation date**: 2026-09-15
- **baseline**: game build `unknown — the source did not state one`; the active campaign-select layout
  was a third-party front-end mod's

### B. Race card image geometry

- **status**: `static_only` — read from the active layout file; one runtime art attempt did not pass
- **observation**: the race card draws a wide image, scaled and docked to one side, under a frame that
  hides thin edge effects. The art attempt that failed was a thin edge glow, which the frame covered;
  the docking span itself was never measured in game.

## Causal chain

```text
Faction card
[static]  frontend_faction_leaders.character_image -> the image path
[runtime] FrontendFactionLeaderRecordContext.ImagePath -> the card
[static]  slot of 85 × 115, children clipped, the image stretched to the slot with
          no aspect preservation; a 5-pixel frame drawn on top; tints and a 2-pixel
          press shift applied to the image

Race card
[static]  a same-path race image in a mod pack overrides the vanilla one
[static]  drawn scaled into a clipped tile, docked right with an offset, under a frame
```

## Mandatory companions

- Ship the faction image at the slot's native size, and keep content inside the frame's inner margin.
  A square image is distorted, and any glow thinner than about six display pixels disappears under
  the frame.

## Parameterizable dimensions

- The image and its content.

## Applicability boundary

- One faction card, in the observed front-end context.

## Not shown by this evidence (does not block reuse)

- Race-card geometry as runtime fact (component B).
- Other front-end layouts: the active layout was the third-party mod's.

## Negative knowledge

1. **Attempt**: a thin glow along a card's edge.
   **Observed**: invisible under the frame (race card art attempt, not a pass).
   **Bounded conclusion**: keep meaningful content away from the frame.

## Acceptance test for a new target

- The card shows the image undistorted, with nothing important under the frame, in each button state.

## Dependencies and compatibility

- Front-end layout ownership may belong to a third-party mod; the geometry above is that layout's.

## Provenance

Project runtime observation (human tester), inspection of the active third-party and vanilla layout
files (not reproduced), project image specification. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`campaign-select-isolated-lord-effect`](campaign-select-isolated-lord-effect.md) — the Lord Effect
  line on the same screen.
