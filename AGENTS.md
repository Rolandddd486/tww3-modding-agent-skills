# Agent instructions — TWW3 modding kit

This repository is a kit for agents that help with Total War: WARHAMMER III modding: two workflow
Skills and a knowledge library. Agents work in it for two different reasons; tell them apart.

If this folder contains `.tww3-kit-install.json`, it is an installed copy inside a mod project. The
mod project is the folder around it: work there, follow that project's instructions, and do not edit
this copy, because an update replaces it.

## Modding work opened from inside this repository

- For non-trivial TWW3 mechanic work, read and follow
  `workflow/skills/twwh3-validated-path-reuse/SKILL.md` before editing anything. Use
  `workflow/skills/twwh3-mechanism-discovery/SKILL.md` only for an unresolved causal edge, conflicting
  evidence or unexplained runtime behaviour. Claude Code also finds both as pointer skills under
  `.claude/skills/`.
- A whole feature starts at its Blueprint (`knowledge/blueprints/README.md`); one kind of thing at its
  pattern (`knowledge/patterns/README.md`). `knowledge/INDEX.md` lists both.
- Mod files belong in the user's mod project, not in this repository. If the user has not said where
  that project is, ask. The kit can be installed there with `python install.py --project PATH`
  (`docs/INSTALL.md`).
- Behaviour is accepted only from an observation in the running game, naming who made it. Builds,
  diagnostics, readback and "no crash" prove only themselves. Never launch the game yourself unless the
  user asks.

## Maintaining the kit

- The records in `knowledge/records/` are the owners here. Follow `CONTRIBUTING.md` and
  `workflow/shared/knowledge-closure.md`.
- After any change, run `python install.py --self-check`: it checks links, the pointer skills and the
  plugin manifests. A Skill's name or description changes only in
  `workflow/skills/<name>/SKILL.md`; then run `python install.py --sync-pointers`.
- Do not create feature-specific validators (`workflow/shared/validation-model.md`).
- Do not reproduce vanilla game files, CA scripts or other authors' mods. Record keys, column names,
  counts and bounded conclusions only.
- UNKNOWN is a valid answer. Never invent a mechanism, a donor or coverage to fill a table.
