#!/usr/bin/env python3
"""Find code entry points and update a capability map without rewriting its viewer."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ASSETS = Path(__file__).resolve().parents[1] / 'assets' / 'capability-map'
SOURCE_EXTENSIONS = {'.ts', '.tsx', '.js', '.jsx', '.vue', '.svelte', '.py', '.rb',
                     '.go', '.rs', '.java', '.kt', '.cs', '.swift', '.dart', '.php'}
ENTRY_NAME = re.compile(r'^(page|layout|routes?|router|navigation|screen|view|controller|'
                        r'actions?|handlers?|main|app|index|manage|urls|program)([._-]|$)', re.I)
ENTRY_DIRS = {'app', 'pages', 'routes', 'screens', 'controllers', 'features'}
IGNORED_DIRS = {'node_modules', 'dist', 'build', '.next', 'vendor', 'coverage',
                'fixtures', 'mocks', 'tests', '__tests__', 'generated'}


def load(file):
    return json.loads(file.read_text(encoding='utf-8'))


def json_text(data):
    return json.dumps(data, indent=4, ensure_ascii=False) + '\n'


def scan(args):
    listed = subprocess.check_output(
        ['git', '-C', str(args.repo), 'ls-files', '-z', '--cached', '--others', '--exclude-standard']
    )
    focus = set(re.findall(r'[a-z0-9]+', args.focus.lower()))
    candidates = []
    for raw in set(listed.split(b'\0')):
        if not raw:
            continue
        path = Path(os.fsdecode(raw))
        parts = {part.lower() for part in path.parts}
        basename = path.name.lower()
        if parts & IGNORED_DIRS or re.search(r'(^test_|[._-](test|spec)\.)', basename):
            continue
        if basename in {'agents.md', 'package.json', 'pyproject.toml', 'cargo.toml',
                        'gemfile', 'pubspec.yaml', 'go.mod', 'readme.md'} and len(path.parts) == 1:
            score = 17
        elif path.suffix in SOURCE_EXTENSIONS:
            score = 12 * bool(ENTRY_NAME.match(path.stem))
            score += 7 * bool(parts & ENTRY_DIRS)
            score += 4 * (bool(parts & {'api', 'server', 'services'}) or 'route' in basename)
            if score == 0 and not focus:
                continue
        else:
            continue
        words = set(re.findall(r'[A-Z]?[a-z]+|[A-Z]+|\d+', path.as_posix()))
        tokens = {word.lower().removesuffix('s') for word in words}
        matches = tokens & {word.removesuffix('s') for word in focus}
        if score == 0 and not matches:
            continue
        score += 14 * len(matches)
        candidates.append((-score, len(path.parts), path.as_posix()))
    for _, _, path in sorted(candidates)[:args.limit]:
        print(path)


def initialize(args):
    args.directory.mkdir(parents=True, exist_ok=True)
    names = ('capability-map.html', 'capability-map.schema.json', 'capability-map.json')
    conflicts = [name for name in names if (args.directory / name).exists()]
    if conflicts:
        raise ValueError('Existing artifacts: ' + ', '.join(conflicts))
    for name in names[:2]:
        shutil.copyfile(ASSETS / name, args.directory / name)
    (args.directory / names[2]).write_text(json_text({
        '$schema': './capability-map.schema.json',
        'title': args.title,
        'capabilities': {},
        'roadmap': [],
    }), encoding='utf-8')
    print(args.directory / names[2])


def path_parts(path):
    return [part.replace('~1', '/').replace('~0', '~') for part in path.strip('/').split('/') if part]


def node_at(data, names):
    node = {'children': data['capabilities']}
    for name in names:
        node = node['children'][name]
    return node


def show(args):
    node = node_at(load(args.map), path_parts(args.path))
    if args.summary and 'children' in node:
        node = {key: value for key, value in node.items() if key != 'children'} | {
            'children': list(node['children'])
        }
    print(json_text(node), end='')


def validate_schema(map_file, schema):
    local_ajv = shutil.which('node') and subprocess.run(
        ['node', '-e', 'require.resolve("ajv")'], capture_output=True
    ).returncode == 0
    if local_ajv:
        js = '''
const fs = require('node:fs');
const Ajv = require('ajv');
const validate = new Ajv({ allErrors: true }).compile(JSON.parse(fs.readFileSync(process.argv[1])));
if (!validate(JSON.parse(fs.readFileSync(process.argv[2])))) {
    console.error(JSON.stringify(validate.errors, null, 2));
    process.exit(1);
}
'''
        command = ['node', '-e', js, str(schema), str(map_file)]
    elif shutil.which('npx'):
        command = ['npx', '--yes', '--package=ajv-cli', 'ajv', 'validate', '--spec=draft7',
                   '-s', str(schema), '-d', str(map_file)]
    else:
        raise ValueError('Node with Ajv, or npm with npx, is required for schema validation.')
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL)


def check_evidence(node, sources):
    count = 0
    for item in node.get('evidence', []):
        root = sources.get(item['source'])
        if root is None:
            continue
        relative = Path(item['path'])
        target = (root / relative).resolve()
        if relative.is_absolute() or not target.is_relative_to(root) or not target.is_file():
            raise ValueError(f"Evidence path unavailable: {item['source']}/{relative}")
        if 'line' in item:
            with target.open('rb') as file:
                if not any(line_no == item['line'] for line_no, _ in enumerate(file, 1)):
                    raise ValueError(f"Evidence line unavailable: {item['source']}/{relative}:{item['line']}")
        count += 1
    for child in node.get('children', {}).values():
        count += check_evidence(child, sources)
    return count


def sources_from(args):
    sources = {}
    for source in args.source:
        label, separator, directory = source.partition('=')
        if not label or not separator or not directory:
            raise ValueError('Use --source NAME=/path/to/repository.')
        root = Path(directory).resolve()
        if not root.is_dir():
            raise ValueError(f'Source directory unavailable: {root}')
        sources[label] = root
    return sources


def check_roadmap(data):
    ids = set()
    for item in data.get('roadmap', []):
        if item['id'] in ids:
            raise ValueError(f"Duplicate roadmap ID: {item['id']}")
        ids.add(item['id'])
        try:
            anchor = node_at(data, item['anchor'])
        except KeyError as error:
            raise ValueError(f"Missing roadmap anchor for {item['id']}: {item['anchor']}") from error
        if item['horizon'] == 'today' and ('children' in anchor or not anchor.get('evidence')):
            raise ValueError(f"Implemented roadmap item must anchor to an evidence-backed leaf: {item['id']}")


def check(args):
    validate_schema(args.map, args.map.with_name('capability-map.schema.json'))
    data = load(args.map)
    check_roadmap(data)
    count = check_evidence({'children': data['capabilities']}, sources_from(args))
    print(f'Schema valid. Verified {count} source references against supplied repositories.')


def replace(args):
    names = path_parts(args.path)
    if not names:
        raise ValueError('Specify one capability to add or replace, such as /Artist.')
    original = args.map.read_bytes()
    data = json.loads(original)
    parent = node_at(data, names[:-1])
    node = load(args.node)
    parent['children'][names[-1]] = node
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.json',
                                     dir=args.map.parent, delete=False) as file:
        temporary = Path(file.name)
        file.write(json_text(data))
    try:
        validate_schema(temporary, args.map.with_name('capability-map.schema.json'))
        check_roadmap(data)
        count = check_evidence(node, sources_from(args))
        if args.map.read_bytes() != original:
            raise ValueError('The map changed during validation. Read the target branch again before retrying.')
        temporary.chmod(args.map.stat().st_mode & 0o777)
        temporary.replace(args.map)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Updated {args.path}. Verified {count} source references against supplied repositories.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    scanner = commands.add_parser('scan', help='shortlist entry points without reading source contents')
    scanner.add_argument('repo', type=Path)
    scanner.add_argument('--focus', default='')
    scanner.add_argument('--limit', type=int, choices=range(1, 61), metavar='1–60', default=20)
    scanner.set_defaults(run=scan)
    initializer = commands.add_parser('init', help='copy the viewer and schema and create an empty map')
    initializer.add_argument('directory', type=Path)
    initializer.add_argument('--title', required=True)
    initializer.set_defaults(run=initialize)
    viewer = commands.add_parser('show', help='print one map branch')
    viewer.add_argument('map', type=Path)
    viewer.add_argument('path', nargs='?', default='/')
    viewer.add_argument('--summary', action='store_true')
    viewer.set_defaults(run=show)
    checker = commands.add_parser('check', help='validate the map and supplied source references')
    checker.add_argument('map', type=Path)
    checker.add_argument('--source', action='append', default=[], metavar='NAME=ROOT')
    checker.set_defaults(run=check)
    updater = commands.add_parser('replace', help='validate and replace one capability without changing siblings')
    updater.add_argument('map', type=Path)
    updater.add_argument('path')
    updater.add_argument('node', type=Path)
    updater.add_argument('--source', action='append', default=[], metavar='NAME=ROOT')
    updater.set_defaults(run=replace)

    args = parser.parse_args()
    try:
        args.run(args)
    except (KeyError, OSError, TypeError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
