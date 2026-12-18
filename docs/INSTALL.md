# Installing the TWW3 Modding Kit

Pick one route. All of them give your agent the same two Skills and the same knowledge library.

| Route | Best for | Needs |
|---|---|---|
| [A. Claude Code plugin](#a-claude-code-plugin) | Claude Code in every project, updated with one command | Claude Code |
| [B. Installer into your mod project](#b-installer-into-your-mod-project) | Claude Code, Codex or any agent, with the kit and your project knowledge in the project itself | Python 3.8+ |
| [C. Personal Claude Code skills](#c-personal-claude-code-skills) | Claude Code everywhere, reading the kit from one clone on disk | Python 3.8+ |
| [D. Manual](#d-manual-no-python) | No Python available | a file manager |

Routes B and D also give your project a place for its own knowledge (`tww3-knowledge/`). With routes
A and C you can add that folder yourself: [your project's own knowledge](#your-projects-own-knowledge).

## A. Claude Code plugin

The repository is both a plugin and a marketplace that lists it. Inside a Claude Code session:

```text
/plugin marketplace add Rolandddd486/tww3-modding-agent-skills
/plugin install tww3-modding-kit@tww3-modding
```

`Rolandddd486/tww3-modding-agent-skills` is this repository on GitHub; for a fork, use its own `OWNER/REPO`. Instead, you can give a git URL
(`https://host/path.git`) or a local folder (`./path/to/kit`; on Windows `C:\path\to\kit` also works).

From a shell, the same commands are `claude plugin marketplace add Rolandddd486/tww3-modding-agent-skills` and
`claude plugin install tww3-modding-kit@tww3-modding`.

- **Using it**: the Skills are namespaced, as `/tww3-modding-kit:twwh3-validated-path-reuse` and
  `/tww3-modding-kit:twwh3-mechanism-discovery`. Claude also uses them on its own when a request
  matches their descriptions.
- **Update**: `claude plugin update tww3-modding-kit@tww3-modding`, or **Update now** under
  `/plugin` → Installed.
  - No plugin version is pinned, so an update follows the repository's latest commit.
  - A marketplace added from a local folder loads in place: your edits appear in the next session.
- **Remove**: `claude plugin uninstall tww3-modding-kit@tww3-modding`.
- **Permissions**: the plugin is copied into Claude Code's plugin cache under your user folder.
  Depending on your permission mode, Claude may ask before it first reads kit files there.

Claude Code's own documentation covers plugins in full: https://code.claude.com/docs/en/plugins/install.md

## B. Installer into your mod project

```bash
git clone https://github.com/Rolandddd486/tww3-modding-agent-skills.git tww3-kit-source
python tww3-kit-source/install.py --project "C:/path/to/your/mod"
```

What it writes, all inside the project:

| Path | What | On update | On uninstall |
|---|---|---|---|
| `tww3-kit/` | a copy of the kit, plus an install stamp | replaced | removed |
| `.claude/skills/twwh3-*/SKILL.md` | pointer skills that Claude Code discovers | replaced | removed |
| `AGENTS.md` | a marked `tww3-kit` block; the rest of the file is untouched | block replaced | block removed |
| `CLAUDE.md` | if there is none: a new one that only imports `@AGENTS.md`. If one exists without that import: the same block as `AGENTS.md`. If it already imports `AGENTS.md`: nothing | block replaced | block removed (a file left empty is deleted) |
| `tww3-knowledge/INDEX.md`, `PROJECT.md`, `records/` | your project's own knowledge and profile | never touched | kept |
| `tww3-project.json`, `source/` | the builder's settings (pack name from the folder name; game folder and RPFM schema found if present) and your mod's source folder | never touched | kept |

Why `CLAUDE.md` gets an import rather than a copy: recent Claude Code versions read `AGENTS.md`
only when there is no `CLAUDE.md`, and older ones do not read it at all. A `CLAUDE.md` that imports
`AGENTS.md` works on every version, and keeps the whole of your `AGENTS.md` visible to Claude Code.

**Commands**

```bash
python tww3-kit-source/install.py --project PATH              # install, or update after git pull
python tww3-kit-source/install.py --project PATH --check      # check an existing install
python tww3-kit-source/install.py --project PATH --uninstall  # remove it; tww3-knowledge/ is kept
python tww3-kit-source/install.py --project PATH --dry-run    # show what would change
```

**Options**

| Option | Effect |
|---|---|
| `--kit-dir DIR` | put the kit somewhere other than `tww3-kit/` |
| `--knowledge-dir DIR` | put your project's knowledge somewhere other than `tww3-knowledge/` |
| `--no-agent-files` | leave `AGENTS.md` and `CLAUDE.md` untouched |
| `--no-project-knowledge` | do not create the project knowledge folder |
| `--force` | replace a `tww3-kit/` folder or skill file that the installer did not create |

**Kit cloned inside the project.** If you clone the kit straight into the project, for example as
`<project>/tww3-kit`, run its `install.py --project <project>`. The installer then uses the clone in
place instead of copying it, and you update with `git pull` in the clone. Uninstalling leaves the
clone alone.

**Safety.**

- The installer refuses to overwrite a folder or skill file it did not create, unless you pass
  `--force`.
- It never edits text outside its own marked block.
- It checks its own result before saying it succeeded, and exits with status 1 if anything is
  missing.

Whether to commit `tww3-kit/` to your project's repository is your choice. Committing it gives
collaborators the same kit version.

## C. Personal Claude Code skills

```bash
git clone https://github.com/Rolandddd486/tww3-modding-agent-skills.git tww3-kit
python tww3-kit/install.py --user
```

This writes the two pointer skills to `~/.claude/skills/`. They point at the clone by absolute path,
so keep the clone where it is and update it with `git pull`. To remove them:
`python tww3-kit/install.py --user --uninstall`. Use `--claude-home PATH` if your Claude Code
configuration lives elsewhere.

## D. Manual (no Python)

1. Copy this repository into your project as `tww3-kit/`, without `.git/`.
2. For each Skill — `twwh3-validated-path-reuse` and `twwh3-mechanism-discovery` — create
   `<project>/.claude/skills/<name>/SKILL.md`. Copy the frontmatter (the `name` and `description`
   lines between the `---` lines) from `tww3-kit/workflow/skills/<name>/SKILL.md`, then add one
   instruction: *Read `../../../tww3-kit/workflow/skills/<name>/SKILL.md` in full and follow it.*
3. For Codex or another agent, add a short section to your `AGENTS.md`. Name the two Skill files and
   the two starting points: `tww3-kit/knowledge/blueprints/README.md` for broad goals and
   `tww3-kit/knowledge/INDEX.md` for narrow ones. Route B writes the same section for you.

## Your project's own knowledge

What you learn in your own project belongs to your project, not to the installed kit, because an
update replaces the kit. The workflow therefore looks for a folder in your project, by default
`tww3-knowledge/`, containing:

- `INDEX.md` — your records, in the same table format as [the kit's index](../knowledge/INDEX.md);
- `records/` — records in the [knowledge-record format](../schemas/knowledge-record.md);
- `PROJECT.md` — your project profile:
  - your mod and pack names, key prefix and id range;
  - your game folder;
  - your pack tool and how you run diagnostics;
  - who tests in game.

  Agents read it before they touch anything. Fill it in once; `unknown` is fine where you do not know.

Route B creates these files. With routes A and C, create them yourself. `INDEX.md` needs only the same
four-column table header as the kit's index.

## After installing

1. Fill in `tww3-knowledge/PROJECT.md`.
2. Start a new agent session in your project, so the skills are picked up.
3. Ask a broad question, for example *"What would a complete custom unit for my faction need, and
   what is still unknown?"* The agent should open the Custom Unit Blueprint and answer from it.

## Troubleshooting

| Symptom | Check |
|---|---|
| The project is not a git repository | The kit works without git, but the agent then lists files before changing them. Version control makes every change reviewable. |
| The skills do not appear in Claude Code | Start a new session. For route B, run `install.py --project PATH --check`. |
| Claude Code ignores the `AGENTS.md` block | Make sure `CLAUDE.md` contains the line `@AGENTS.md` or the tww3-kit block; `install.py --check` reports it. |
| Codex does not follow the kit | Confirm the `tww3-kit` block is in the `AGENTS.md` at your project root. |
| `--check` reports broken links or missing files | Run the install command again. If it fails again, report it: it is a packaging bug. |
| `install.py` refuses to overwrite something | It found a file it did not create. Move it, or rerun with `--force` if replacing it is intended. |
