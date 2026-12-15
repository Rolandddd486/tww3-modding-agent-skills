# Mod text files are language-neutral and resolve by path order

- **id**: `mod-loc-precedence-and-language-neutral-text`
- **Observable behaviour**: when two loaded packs define the same localisation key, the value shown in
  game comes from the earlier-sorting localisation file path; and a mod's localisation file is applied
  in every client language, because mod loc files carry no language identity.
- **Authority state**: `active`

## Components

### A. Duplicate localisation keys resolve by loc file path order

- **status**: `runtime_verified`
- **verified targets**: a faction display name defined both by vanilla and by a mod, observed in two
  client languages
- **observation**: the vanilla English `text/db/factions__.loc` beat the mod's
  `text/db/<mod>.loc` (the English name stayed the vanilla one), while the vanilla Chinese
  `text/localisation__.loc` lost to the same mod file. Moving the mod key into a file whose path
  sorts earlier (`text/db/!!!!<name>.loc`) fixed the English case. Producer: human tester.
- **validation date**: 2026-09-15
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### B. Mod loc files have no language identity

- **status**: `runtime_verified`
- **verified targets**: one pack containing the same key in two files named for two languages
- **observation**: both clients showed the first-sorted value; text provided only in one language
  rendered blank in the other client. Producer: human tester.
- **validation date**: 2026-09-15
- **baseline**: `unknown — original evidence did not establish a game-version baseline`

### C. Separate localisation-only patch pack overriding a base mod

- **status**: `runtime_verified` for the observed surfaces, in two client configurations
- **verified targets**: a translation patch whose loc paths carry a sorting prefix, over a base mod in
  another language; the tested surfaces were a panel title, an instruction line, twelve destination
  titles with state tooltips, another panel's text and page tooltips, and one console-triggered flow
- **observation**: the patched client showed the patch language on every tested surface; the base
  client without the patch showed the base language. Producer: human tester.
- **validation date**: 2026-09-15
- **baseline**: `unknown — original evidence did not establish a game-version baseline`
- **note**: this is consistent with component A rather than an independent isolation of the rule.

### D. The same rule applies to duplicate keys inside one pack

- **status**: `runtime_verified`
- **verified targets**: six keys that existed in more than one loc file inside the same mod pack
- **observation**: rewritten text in one loc file did not show, because older copies of the same
  keys in other loc files of the same pack sorted first and won; deleting the losing copies so each
  key existed once per language tree made the new text appear. Producer: human tester.
- **validation date**: 2026-09-22
- **baseline**: `unknown — the source did not state a game build for this observation`

## Causal chain

```text
[static]  source text table -> pack entry text/db/<name>.loc
[runtime] two packs define the same key
             -> the engine resolves to the earlier-sorting loc file path
             -> a sorting prefix on the patch path therefore wins over the base mod
[runtime] a mod loc file applies in every client language (no language identity)
[static]  player-facing script text resolved at runtime from localisation keys,
          rather than written into layout attributes, works in every configuration
```

## Mandatory companions

- The overriding file must contain the same keys (same key set and order as the base for a full
  translation patch).
- Script-facing text is resolved through localisation lookups at runtime; project layout files leave
  the text attribute blank (see negative knowledge 2).

## Parameterizable dimensions

- The sorting prefix, the file names, the language, and which keys the patch carries.

## Applicability boundary

- Local single-player, the tested surfaces, two client configurations.
- Not independently observed: patch placed before versus after the base mod in a mod manager
  (path precedence predicts independence, but it was not tested); every remaining surface of the
  project's own release checklist; multiplayer.

## Not shown by this evidence (does not block reuse)

- Claiming load-order independence, or precedence behaviour for surfaces that were not observed.
- Treating this as a general statement about every text consumer in the game.

## Negative knowledge

1. **Attempt**: put a conditional language expression inside an ordinary loc value so one key could
   serve two languages.
   **Observed**: the expression was displayed literally by the tested consumers (a front-end faction
   name and an effect description).
   **Bounded conclusion**: loc values are not an expression language for those consumers.
   **Does not prove**: that no consumer anywhere evaluates such expressions.
2. **Attempt**: write a localisation reference directly into a layout file's text/tooltip attribute.
   **Observed**: shown literally, and some titles went blank in both clients. Vanilla layout text is
   parsed through generated layout-text localisation entries instead.
   **Bounded conclusion**: do not put localisation references in layout text attributes; resolve them
   in script or use the generated layout-text keys.
   **Does not prove**: anything about other attributes or other layout systems.
3. **Attempt**: ship one gameplay pack per language.
   **Observed**: replaced in practice by the patch architecture once components A and B were
   understood.
   **Bounded conclusion**: a separate localisation-only patch is the simpler delivery.

4. **Attempt**: rewrite a key's text in one loc file while older copies of the key remain in other loc
   files of the same pack.
   **Observed**: the earlier-sorting copy kept winning, so the change looked partly applied
   (component D).
   **Bounded conclusion**: before rewriting a key, search every loc file for it; keep one copy per
   language tree.

## Acceptance test for a new target

- In the base configuration, the base language appears on the named surfaces.
- With the patch enabled, the patch language appears on the same surfaces.
- A key that exists in both packs resolves to the intended provider.
- Text that is resolved by script appears correctly in both configurations.

## Dependencies and compatibility

- Tooling fact observed with one pack tool version: a `pack add --tsv-to-binary` import places the
  loc file at the path named inside the TSV header line, not at the requested destination, so headers
  must be staged before adding. Re-verify against the tool version in use.
- Literal escape sequences in loc values that are consumed by script may be reported as warnings by
  structural diagnostics; the original evidence treats these as benign for script-read keys only.

## Provenance

Project runtime observation (human tester, one date, two client configurations), project build
tooling behaviour, project discovery probe. Migration details:
[`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).
