# Pattern: making any new game object from its vanilla twin

> Established pattern. The general method for a new unit, building, technology, skill, ability, item,
> trait, mission, character or effect. Mechanism details stay in the linked records.

## The method

1. **Find the vanilla twin**: the closest existing object of the same kind and role. For example, a
   daemonette-like infantry unit for a new infantry unit, or a barracks for a recruitment building.
2. **Find every place its key appears.**
   - Extract the game's tables to TSV, then search for the key's exact value in every table:
     ```bash
     rpfm_cli --game warhammer_3 pack extract -p "<game>/data/db.pack" -t <schema_wh3.ron> -F "db;<work folder>"
     ```
   - RPFM's own global search does the same job.
   - The [daemonettes donor](../donors/daemonettes-unit-footprint.md) shows what one unit's search
     returns: 41 table/column pairs.
3. **Keep only what the goal needs.** The feature's [Blueprint](../blueprints/README.md) lists the
   parts a complete version needs; the rest of the twin's rows are optional.
4. **Copy those rows into your own table files** under `source/db/<table>/<your_file>.tsv`.
   - Give every new key your prefix.
   - Keep the TSV's two header lines exactly as RPFM exported them; the second line's path must name
     your file.
   - Never edit a vanilla row. Never name a table file `data__`: it replaces the whole vanilla table.
5. **Close every reference.** Each key your rows point at must exist, in vanilla or in your files.
   - Give numeric ids from your own range, and never reuse an id.
   - No range is free by default: vanilla numeric keys run up to 2,147,195,279 in
     `building_units_allowed` alone. Search the vanilla export for every id you pick.
6. **Write the text.** Use the loc keys the twin uses: search the vanilla loc export for the twin's
   key.
   - Put them in your own `.loc.tsv`, each key once.
   - A mod's loc file shows in every client language
     ([mod-loc](../records/mod-loc-precedence-and-language-neutral-text.md)), so one file covers
     everyone. A second language ships as its own patch pack whose loc file names sort earlier.
7. **Build, then read the diagnostics** (`tww3-kit/tools/build_pack.py --diagnose`).
   - `InvalidReference` means a missing closure from step 5. Fix it before testing.
   - The known false positive is the land-unit historical description
     ([record](../records/rpfm-historical-description-false-positive.md)); the builder marks it.
8. **Test in game.** The object exists, shows its text, and does what it is for.

## What varies

Everything specific to the new object is a parameter: keys, names, numbers, text, art, and which of the
twin's optional rows you keep. The twin's structure is the part to keep.

## What breaks it

| Mistake | What happens | Evidence |
|---|---|---|
| A referenced row is missing, or a key field is empty | the database refuses the mod at startup, or the object silently does not appear; the loader's report names the table and its primary key | [db-load closure](../records/character-skill-table-db-load-closure.md) negatives 1, 2; guide G1 |
| A table file named `data__` | the vanilla table is replaced | guides G1, G2 |
| A vanilla row edited to scope a change | every faction that uses it changes too | [faction-scoped substitution](../records/faction-scoped-skill-node-substitution.md) negative 2 |
| An engine value the game does not know, such as a bonus-value id | the loader rejects the row | [db-load closure](../records/character-skill-table-db-load-closure.md) negative 1 |
| Text in one language file only | blank text in the other language | [mod-loc](../records/mod-loc-precedence-and-language-neutral-text.md) B |
| An older copy of a loc key in another file | the old text keeps winning | [mod-loc](../records/mod-loc-precedence-and-language-neutral-text.md) D |
| A banner item without its banner row | the database fails to load | [item skill](../records/item-skill-display-grant-and-tooltip-layers.md) F |
| A building chain whose lowest tier is not buildable | native crash when the campaign opens | [building chain](../records/multi-level-building-chain-entry-and-upgrade-edges.md) negative 1 |
| A start position decoded and re-encoded | crash before the first turn | [start position](../records/raw-startpos-byte-override.md) negative 1 |
| A diagnostics run or readback taken as proof the game loads | it is not; only the game loading is | [db-load closure](../records/character-skill-table-db-load-closure.md) negative 4 |

## Evidence

- **Records that cloned a vanilla twin and passed in game**:
  - a unit identity ([garrison unit](../records/custom-unit-to-settlement-garrison-delivery.md));
  - abilities ([clone](../records/character-ability-clone-vortex-and-summon.md),
    [swap](../records/unit-set-ability-swap-by-effect.md));
  - a mount and its battle entity chain ([mount](../records/lord-mount-on-custom-subtype.md));
  - a mission ([recruitment mission](../records/true-recruitment-mission-objective.md));
  - a hero foundation ([unique hero](../records/unique-hero-foundation-and-map-actions.md));
  - a building chain ([chain](../records/multi-level-building-chain-entry-and-upgrade-edges.md)).
- **A released mod built this way** ships its own rows in 190 tables, each under its own file
  name, and its release passed its owner's in-game test.
- **Community guides** recommend the same method: G1, *Creating Custom Units for WH3*, Steam guide
  3335345328; G2, Atlas of Bretonnia RPFM guide.
