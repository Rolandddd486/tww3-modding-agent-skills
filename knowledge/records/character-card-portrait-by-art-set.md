# Character campaign card and porthole keyed by art set

- **id**: `character-card-portrait-by-art-set`
- **Observable behaviour**: a custom character whose model and identity already work shows its own
  image on the campaign army-bar card and in the large porthole, instead of a default or wrong
  portrait.
- **Authority state**: `active`

## Components

### A. Supplementary portrait-settings entry keyed by the art set

- **status**: `runtime_verified`
- **verified targets**: one character's production art sets; the bottom army-bar card and the large
  porthole, each checked separately
- **observation**: both images displayed correctly while name, title, model and skill panel stayed
  correct. Producer: human tester.
- **validation date**: 2026-06-05
- **baseline**: `unknown — original evidence did not establish a game-version baseline`. The route
  depends on the portrait-settings binary format version, which the source records as version 4.

### B. Further characters

- **status**: `static_only`
- **observation**: two further characters were wired the same way but not confirmed in game; a third
  has assets only.

## Causal chain

```text
[static]  campaign_character_art_sets -> the character's production art set key
[static]  a supplementary portrait-settings binary entry keyed by that EXACT art set
            (format version 4), copying a vanilla donor entry for the same model:
            donor camera/transform and variant fields preserved, only the key and
            the image path replaced
[static]    -> the same supplementary file shipped in BOTH the porthole and the unit
               portrait folders
[static]    -> an image at exactly the path the entry names
[runtime] the engine resolves the army-bar card and the porthole
```

Only the final behaviour was observed. The necessity of each upstream edge — both folders, for
instance — was taken from the donor structure and never isolated.

## Mandatory companions

- The entry key is the exact art set key — not the subtype.
- The donor entry must be for the same model, and its binary fields are kept as they are.
- Both portrait folders ship the file; image paths and names match the entry exactly.
- Vanilla default assets are never overwritten.

## Parameterizable dimensions

- The art set keys, the donor's variant subkey (only one that matches the donor), and the image paths.

## Applicability boundary

- Character campaign cards and portholes for one verified character, on the binary format version
  recorded above.

## Not shown by this evidence (does not block reuse)

- Regiment unit cards, 3D variants, the skill panel or the entity foundation.
- Any other portrait-settings format version: a game update that changes it invalidates the route.
- Inferring the porthole from the card or the card from the porthole — each is checked separately.

## Negative knowledge

1. **Attempt**: fix the character card through `unit_variants.unit_card` or a faction-specific
   override.
   **Observed**: those control the regiment card, not the character campaign card.
2. **Attempt**: place the image under the unit icon folder.
   **Observed**: not the character card path.
3. **Attempt**: set the card or portrait fields on the character art rows.
   **Observed**: empty in vanilla and ignored by the engine.
4. **Attempt**: use an older, subtype-keyed supplementary portrait file.
   **Observed**: no effect in the current game.
5. **Attempt**: build a custom uniform or variant mesh to get a card.
   **Observed**: an incomplete one broke the 3D model and actions; a card needs no custom model.

## Acceptance test for a new target

- The bottom army-bar card is correct for every production art set.
- The large porthole is correct, checked separately.
- Model, name and skill panel are unaffected.
- Every form or variant the character can switch to is checked.

## Dependencies and compatibility

- Version-sensitive binary format; the route must be re-checked after any game update that touches
  portrait settings.
- Image assets are the mod's own; nothing vanilla is copied or overwritten.

## Provenance

Project runtime observation (human tester), project portrait files and assets, project audit of the
vanilla entry used as donor (structure inspected, not reproduced). Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`unique-hero-foundation-and-map-actions`](unique-hero-foundation-and-map-actions.md) — the entity
  this card belongs to.
