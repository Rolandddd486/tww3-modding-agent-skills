# Researching a technology gives a named character a visible trait

- **id**: `technology-research-to-visible-character-trait`
- **Observable behaviour**: researching a character's exclusive technology gives that character a
  visible trait named after the technology, whose effect lines say who gains what, and the
  technology's own tooltip lists that trait the way vanilla handmaiden technologies do.
- **Authority state**: `active`

## Components

### A. Trait grant on research, with technology-tooltip presentation

- **status**: `runtime_verified`
- **verified targets**: ten characters, each with one exclusive technology and one trait
- **observation**: the user confirmed the traits and their names display correctly; the campaign log
  recorded every trait added at the first tick with the add call and the read-back both true, and a
  battle log showed two of the characters' technology abilities present and bound while delivered
  only by the trait's own-character effects. Producer: human tester, with campaign and battle logs.
- **validation date**: 2026-09-27
- **baseline**: `unknown — the source did not state a game build for this observation`. **Attributed
  in current-version pilot 1**: game 9.0.1.0 (Steam build 25546563), because both of the
  observation's own logs were written after that build was installed and no later update is recorded
  (method: [`CURRENT_VERSION_REVALIDATION.md`](../../provenance/CURRENT_VERSION_REVALIDATION.md)).

### B. Army-wide trait effects

- **status**: `static_only`
- **observation**: the army-scoped effect variant is used by vanilla traits and carries the same
  effects the previously verified carrier skills carried, but it was not observed separately in this
  round.

### C. Ascension exception

- **status**: `static_only`
- **observation**: a character who is replaced by a new form on research gets no trait; her
  technology shows one display-only line in the vanilla ascension wording. Recorded as the intended
  shape, not as a separate runtime observation.

## Causal chain

```text
[static]  trait rows: character_traits + one character_trait_levels row +
          a trait_info row + trait_level_effects carrying the real effects
[static]  effects reuse the same keys and scopes a skill would carry:
          character_to_character_own for the character's own ability,
          agent_to_parent_army_own for her army
[runtime] technology researched (or already researched at load)
[runtime]   -> reconcile at first tick, faction turn start and technology-completed
[runtime]   -> cm:force_add_trait when the faction has the technology and the
                character does not yet have the trait
[runtime]   -> the trait is visible on the character with its effect lines
[static]  technology_character_traits_junctions links the trait LEVEL key to the
          technology node key
[static]  a display-only technology effect at an unseen faction scope carries the
          「gains the following trait」 line that renders the trait in the tooltip
[runtime] the technology tooltip shows the trait
```

## Mandatory companions

- The junction references the trait **level** key, not the trait key. Vanilla trait and level keys are
  usually identical, so this is easy to miss; using the trait key failed structural diagnostics with
  one invalid reference per row.
- Both the trait rows and the display-only technology effect are needed: one grants, the other makes
  the technology tooltip show it.
- The reconcile must run on load as well as on research, so existing saves gain the trait.
- Every ability an effect enables appears in the trait hover, so helper abilities need player-facing
  names.

## Parameterizable dimensions

- The character, the technology, the trait and level keys, the effects and their scopes, and all text.

## Applicability boundary

- Player-faction characters of the listed subtypes, in single-player. A character spawned later gets
  the trait at the next reconcile.

## Not shown by this evidence (does not block reuse)

- AI factions, multiplayer, and traits that must later be removed again.
- Treating this as a general replacement for skill-carried effects: it replaced hidden carrier skills
  for these technologies in one project, and the army-scoped branch was not separately observed.

## Negative knowledge

1. **Attempt**: point the technology-to-trait junction at the trait key.
   **Observed**: one invalid reference per row in structural diagnostics; the junction wants the
   trait level key.
   **Bounded conclusion**: a reference-shape rule for this junction.
2. **Attempt (migration)**: delete the old hidden carrier skill rows when moving their effects onto a
   trait.
   **Observed**: the source keeps the skill rows and removes only their effect rows, so saves that
   already learned the skill stay valid and nothing is granted twice.
   **Bounded conclusion**: a save-compatibility rule for replacing a delivery route.

## Acceptance test for a new target

- Research the technology: the trait appears on the intended character and on no one else.
- The trait's effect lines name who gains what, and hovering a line shows the ability.
- The technology tooltip lists the trait.
- Load an existing save where the technology is already researched: the reconcile adds the trait.
- Nothing is granted twice when the old carrier skill is still owned.

## Dependencies and compatibility

- The tooltip presentation follows a vanilla technology-to-trait pattern; the junction and the
  display-only effect must match the current game's tables.

## Provenance

Project runtime observation (human tester, with campaign and battle logs), project DB and script
source, a vanilla technology-to-trait implementation inspected as precedent (not copied). Migration
details: [`../../provenance/MIGRATION_MANIFEST.md`](../../provenance/MIGRATION_MANIFEST.md).

## Related records

Navigation only — none of these is required by this mechanism (see *Mandatory companions* for what is).

- [`character-native-trait-grant`](character-native-trait-grant.md) — the trait row shape this reuses.
- [`agent-skill-to-parent-army-ability-or-attribute`](agent-skill-to-parent-army-ability-or-attribute.md)
  — the skill-carried delivery this replaced for these technologies.
- [`skill-and-technology-presentation-candidate`](skill-and-technology-presentation-candidate.md) —
  the unobserved presentation notes for the same surfaces.
