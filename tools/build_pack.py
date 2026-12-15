#!/usr/bin/env python3
"""Build a Total War: WARHAMMER III mod pack from a project's source folder with RPFM's command line.

Standard library only. Python 3.8 or newer. Needs rpfm_cli and a WH3 schema (RPFM's own download).

  python build_pack.py --project PATH                 build build/<pack>.pack from PATH/source
  python build_pack.py --project PATH --diagnose      also run RPFM diagnostics
  python build_pack.py --project PATH --deploy        also copy the pack into the game's data folder
  python build_pack.py --find-game                    print the game's data folder

The source folder mirrors paths inside the pack:

  source/db/<table>/<file>.tsv        a DB table, as RPFM TSV (header line + "#<table>;<version>;db/<table>/<file>")
  source/text/db/<file>.loc.tsv       a loc file, as RPFM TSV (header line + "#Loc;1;text/db/<file>.loc")
  source/script/..., source/ui/...    any other file, copied to the same path

Settings come from PATH/tww3-project.json when present, and command-line options override them:
  {"pack_name": "my_mod", "rpfm_cli": "...", "schema": "...", "game_data": "...", "deps_cache": "..."}

The builder checks its own output and exits 1 on any problem: a TSV whose path line does not match its
location, a table file named data__ (it would replace the vanilla table), a file RPFM imported as binary
or failed to import, or a pack whose entry count differs from the source. Diagnostics errors exit 2.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

GAME_FOLDER = 'Total War WARHAMMER III'
BATCH_CHARS = 12000          # stay well below the Windows command-line limit


class Failure(Exception):
    pass


def say(msg=''):
    print(msg)


# --- settings -----------------------------------------------------------------------------------

def find_game_data():
    """The game's data folder, from Steam's library list, or None."""
    roots = []
    try:
        import winreg
        for hive, key in ((winreg.HKEY_CURRENT_USER, r'Software\Valve\Steam'),
                          (winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\WOW6432Node\Valve\Steam')):
            try:
                with winreg.OpenKey(hive, key) as k:
                    for name in ('SteamPath', 'InstallPath'):
                        try:
                            roots.append(Path(winreg.QueryValueEx(k, name)[0]))
                        except OSError:
                            pass
            except OSError:
                pass
    except ImportError:
        pass
    roots += [Path(r'C:\Program Files (x86)\Steam'), Path.home() / '.steam' / 'steam',
              Path.home() / '.local' / 'share' / 'Steam']
    libraries = []
    for root in roots:
        vdf = root / 'steamapps' / 'libraryfolders.vdf'
        if vdf.is_file():
            text = vdf.read_text(encoding='utf-8', errors='replace')
            libraries += [Path(p.replace('\\\\', '\\')) for p in re.findall(r'"path"\s+"([^"]+)"', text)]
        libraries.append(root)
    for lib in libraries:
        data = lib / 'steamapps' / 'common' / GAME_FOLDER / 'data'
        if data.is_dir():
            return data
    return None


def load_settings(args):
    project = Path(args.project).expanduser().resolve()
    if not project.is_dir():
        raise Failure(f'project folder does not exist: {project}')
    conf = {}
    conf_file = project / 'tww3-project.json'
    if conf_file.is_file():
        conf = json.loads(conf_file.read_text(encoding='utf-8'))
    s = {
        'project': project,
        'source': project / (args.source or conf.get('source_dir') or 'source'),
        'pack_name': args.pack_name or conf.get('pack_name'),
        'rpfm': args.rpfm or conf.get('rpfm_cli') or os.environ.get('RPFM_CLI'),
        'schema': args.schema or conf.get('schema') or os.environ.get('RPFM_SCHEMA'),
        'game_data': args.game_data or conf.get('game_data'),
        'deps': args.deps_cache or conf.get('deps_cache'),
    }
    if not s['pack_name']:
        raise Failure('no pack name: set "pack_name" in tww3-project.json or pass --pack-name')
    if not re.fullmatch(r'[a-z0-9_]+', s['pack_name']):
        raise Failure(f'pack name "{s["pack_name"]}": use lowercase letters, digits and underscores only')
    for key, what in (('rpfm', 'rpfm_cli executable'), ('schema', 'WH3 schema file (schema_wh3.ron)')):
        if not s[key] or not Path(s[key]).is_file():
            raise Failure(f'{what} not found ({s[key] or "not set"}): set it in tww3-project.json or pass '
                          f'--{"rpfm" if key == "rpfm" else "schema"}. See tww3-kit/docs/FIRST_MOD.md.')
    s['out'] = Path(args.out).resolve() if args.out else project / 'build' / f'{s["pack_name"]}.pack'
    return s


# --- source enumeration and its own checks -------------------------------------------------------

def tsv_target(path):
    """The in-pack path a TSV declares on its second line, without the extension rpfm adds."""
    lines = path.read_bytes().decode('utf-8-sig').split('\n')
    if len(lines) < 2 or not lines[1].startswith('#'):
        raise Failure(f'{path}: second line must be the RPFM metadata line "#<table>;<version>;<path>"')
    parts = lines[1].split('\t')[0].lstrip('#').split(';')
    if len(parts) < 3:
        raise Failure(f'{path}: metadata line "{lines[1].strip()}" is not "#<table>;<version>;<path>"')
    return parts[2].strip()


def enumerate_source(source, allow_data_core):
    if not source.is_dir():
        raise Failure(f'source folder does not exist: {source}')
    entries = []          # (file on disk, folder inside the pack ending with '/')
    problems = []
    for f in sorted(p for p in source.rglob('*') if p.is_file()):
        rel = f.relative_to(source).as_posix()
        if f.name.startswith('.'):
            continue
        folder = rel.rsplit('/', 1)[0] + '/' if '/' in rel else ''
        if f.suffix == '.tsv':
            expected = rel[:-len('.tsv')]
            declared = tsv_target(f)
            if declared != expected:
                problems.append(f'{rel}: its metadata line says "{declared}" but its location means "{expected}" '
                                '(RPFM uses the metadata path; make them the same)')
            if rel.startswith('db/') and Path(expected).name == 'data__' and not allow_data_core:
                problems.append(f'{rel}: a table file named data__ replaces the vanilla table; give it your own name')
        entries.append((f, folder))
    if problems:
        raise Failure('source problems:\n  ' + '\n  '.join(problems))
    if not entries:
        raise Failure(f'no files under {source}')
    return entries


# --- rpfm ---------------------------------------------------------------------------------------

def rpfm(s, *args):
    p = subprocess.run([s['rpfm'], '--game', 'warhammer_3', *args], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    return p.returncode, p.stdout + p.stderr


def build(s, entries):
    out = s['out']
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    rc, log = rpfm(s, 'pack', 'create', '--pack-path', str(out))
    if rc != 0:
        raise Failure('rpfm pack create failed:\n' + log[-2000:])
    batches, batch, size = [], [], 0
    for f, folder in entries:
        spec = f'{f};{folder}'
        if batch and size + len(spec) > BATCH_CHARS:
            batches.append(batch)
            batch, size = [], 0
        batch.append(spec)
        size += len(spec) + 16
    if batch:
        batches.append(batch)
    for batch in batches:
        cmd = ['pack', 'add', '--pack-path', str(out), '--tsv-to-binary', s['schema']]
        for spec in batch:
            cmd += ['--file-path', spec]
        rc, log = rpfm(s, *cmd)
        bad = [ln.strip() for ln in log.splitlines()
               if 'importing it as binary' in ln.lower() or 'failed to import' in ln.lower()]
        if rc != 0 or bad:
            raise Failure('rpfm could not import some files (check the table version in the metadata line and '
                          'the column names against a fresh vanilla export):\n  ' + '\n  '.join(bad or [log[-2000:]]))
    rc, log = rpfm(s, 'pack', 'set-file-type', '--pack-path', str(out), '--file-type', 'mod')
    if rc != 0:
        raise Failure('rpfm set-file-type failed:\n' + log[-2000:])
    rc, log = rpfm(s, 'pack', 'list', '--pack-path', str(out))
    listed = [ln for ln in log.splitlines() if '/' in ln and 'INFO' not in ln and 'WARN' not in ln]
    if rc != 0 or len(listed) != len(entries):
        raise Failure(f'the pack holds {len(listed)} entries but the source has {len(entries)}')
    return listed


# Severity of each RPFM 4.7.109 diagnostic, as RPFM classifies it; an unmapped type counts as an error.
LEVELS = {
    'DB': {'OutdatedTable': 'Error', 'InvalidReference': 'Error', 'EmptyRow': 'Warning', 'EmptyKeyField': 'Error',
           'EmptyKeyFields': 'Warning', 'DuplicatedCombinedKeys': 'Warning', 'NoReferenceTableFound': 'Info',
           'NoReferenceTableNorColumnFoundPak': 'Info', 'NoReferenceTableNorColumnFoundNoPak': 'Warning',
           'InvalidEscape': 'Warning', 'DuplicatedRow': 'Warning', 'InvalidLocKey': 'Error',
           'TableNameEndsInNumber': 'Error', 'TableNameHasSpace': 'Error', 'TableIsDataCoring': 'Warning',
           'FieldWithPathNotFound': 'Warning', 'BannedTable': 'Error', 'ValueCannotBeEmpty': 'Error',
           'AlteredTable': 'Error'},
    'Pack': {'InvalidPackName': 'Error', 'InvalidFileName': 'Error', 'MissingLocDataFileDetected': 'Warning',
             'FileITM': 'Warning', 'FileOverwrite': 'Info', 'FileDuplicated': 'Warning'},
    'Config': {'DependenciesCacheNotGenerated': 'Error', 'DependenciesCacheOutdated': 'Error',
               'DependenciesCacheCouldNotBeLoaded': 'Error', 'IncorrectGamePath': 'Error'},
    'Dependency': {'InvalidDependencyPackName': 'Error'},
    'Text': {'InvalidKey': 'Error'},
}
LEVELS['Loc'] = LEVELS['DB']


def known_false_positive(s, group, path, kind, columns, detail):
    """RPFM 4.7.109 misreads land_units historical_description_text (kit record
    rpfm-historical-description-false-positive): benign only when the real loc key exists once."""
    if not (group == 'DB' and kind == 'InvalidReference' and '/land_units_tables/' in (path or '')
            and columns == ['historical_description_text'] and detail):
        return False
    key = 'unit_description_historical_texts_text_' + str(detail[0])
    hits = sum(f.read_text(encoding='utf-8-sig', errors='replace').count(key + '\t')
               for f in (s['source'] / 'text').rglob('*.loc.tsv')) if (s['source'] / 'text').is_dir() else 0
    return hits == 1


def diagnose(s):
    if not s['deps'] or not Path(s['deps']).is_file():
        raise Failure('diagnostics need a dependencies cache. Generate one once (it reads the whole game, a few minutes):\n'
                      f'  "{s["rpfm"]}" --game warhammer_3 dependencies generate --pak-path <cache>.pak2 '
                      f'--game-path "<game folder>" --schema-path "{s["schema"]}"\n'
                      'then set "deps_cache" in tww3-project.json.')
    data = Path(s['game_data']) if s['game_data'] else find_game_data()
    if not data:
        raise Failure('game folder not found: set "game_data" in tww3-project.json or pass --game-data')
    rc, log = rpfm(s, 'pack', 'diagnose', '--game-path', str(data.parent), '--pak-path', s['deps'],
                   '--schema-path', s['schema'], '--pack-path', str(s['out']))
    start = log.find('{')
    try:
        report = json.loads(log[start:log.rfind('}') + 1]) if start >= 0 else None
    except ValueError:
        report = None
    if report is None:
        say(log[-3000:])
        raise Failure('could not read the diagnostics report')
    findings = []
    for result in report.get('results', []):
        for group, body in result.items():
            body = body if isinstance(body, dict) else {}
            for item in body.get('results', []) or []:
                rt = item.get('report_type')
                kind, detail = (rt, None) if isinstance(rt, str) else next(iter(rt.items()))
                columns = item.get('column_names', [])
                level = LEVELS.get(group, {}).get(kind, 'Error')
                if known_false_positive(s, group, body.get('path'), kind, columns, detail):
                    level = 'Known false positive'
                findings.append({'level': level, 'group': group, 'type': kind, 'path': body.get('path'),
                                 'columns': columns, 'detail': detail})
    report_file = s['out'].with_suffix('.diagnostics.json')
    report_file.write_text(json.dumps({'findings': findings, 'rpfm_report': report}, indent=1, ensure_ascii=False),
                           encoding='utf-8')
    counts = {}
    for f in findings:
        counts[f['level']] = counts.get(f['level'], 0) + 1
    say(f'Diagnostics: {counts or "no findings"}; full report: {report_file}')
    for f in [f for f in findings if f['level'] == 'Error'][:15]:
        say(f"  Error {f['type']} in {f['path']} {f['columns']}: {f['detail']}")
    return counts.get('Error', 0)


def deploy(s):
    data = Path(s['game_data']) if s['game_data'] else find_game_data()
    if not data or not data.is_dir():
        raise Failure('game data folder not found: set "game_data" in tww3-project.json or pass --game-data')
    target = data / s['out'].name
    shutil.copy2(s['out'], target)
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    if digest(s['out']) != digest(target):
        raise Failure(f'copy to {target} does not match the built pack')
    return target


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser(description='Build a WH3 mod pack from a project source folder.',
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument('--project', metavar='PATH', help='the mod project (default: current folder)', default='.')
    ap.add_argument('--source', metavar='DIR', help='source folder inside the project (default: source)')
    ap.add_argument('--pack-name', help='pack file name without .pack')
    ap.add_argument('--out', metavar='FILE', help='where to write the pack (default: build/<pack>.pack)')
    ap.add_argument('--rpfm', metavar='FILE', help='path to rpfm_cli')
    ap.add_argument('--schema', metavar='FILE', help='path to schema_wh3.ron')
    ap.add_argument('--game-data', metavar='DIR', help="the game's data folder (found through Steam if omitted)")
    ap.add_argument('--deps-cache', metavar='FILE', help='RPFM dependencies cache for diagnostics')
    ap.add_argument('--diagnose', action='store_true', help='run RPFM diagnostics after building')
    ap.add_argument('--deploy', action='store_true', help="copy the pack into the game's data folder")
    ap.add_argument('--allow-data-core', action='store_true', help='allow table files named data__')
    ap.add_argument('--find-game', action='store_true', help="print the game's data folder and stop")
    args = ap.parse_args(argv)
    try:
        if args.find_game:
            data = find_game_data()
            say(str(data) if data else 'not found')
            return 0 if data else 1
        s = load_settings(args)
        entries = enumerate_source(s['source'], args.allow_data_core)
        say(f'Building {s["out"]} from {len(entries)} files in {s["source"]}')
        build(s, entries)
        say(f'Built and checked: {s["out"]} ({len(entries)} entries)')
        errors = diagnose(s) if args.diagnose else 0
        if args.deploy:
            say(f'Copied to {deploy(s)} (SHA-256 matches)')
        if errors:
            say(f'Diagnostics reported {errors} error(s): read the report before testing in game.')
            return 2
        return 0
    except Failure as e:
        say(f'ERROR: {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
