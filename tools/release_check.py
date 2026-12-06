"""Release gate: search the repository (and optionally a built site) for terms that must not be published.

    python3 tools/release_check.py [path/to/built/site]

The terms are NOT stored in the repository. They are read from tools/release_terms.local.txt, which is
git-ignored. One term per line:

    plain text            case-insensitive substring
    re:<pattern>          case-insensitive regular expression
    allow:<text>          a line containing this text is never reported
    # comment

Exit status is 1 if any term is found, 2 if the terms file is missing.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TERMS = ROOT / 'tools' / 'release_terms.local.txt'


def load_terms():
    if not TERMS.exists():
        print(f'missing {TERMS.relative_to(ROOT)}: create it before releasing')
        sys.exit(2)
    patterns, allow = [], []
    for raw in TERMS.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('allow:'):
            allow.append(line[6:].lower())
        elif line.startswith('re:'):
            patterns.append((line, re.compile(line[3:].encode(), re.I)))
        else:
            patterns.append((line, re.compile(re.escape(line).encode(), re.I)))
    return patterns, allow


def repo_files():
    out = subprocess.run(['git', 'ls-files', '-co', '--exclude-standard', '-z'], cwd=ROOT,
                         capture_output=True, check=True).stdout
    return [ROOT / p for p in out.decode().split('\0') if p]


def scan(paths, patterns, allow):
    hits = 0
    for path in paths:
        if not path.is_file() or path == TERMS:
            continue
        data = path.read_bytes()
        for label, pattern in patterns:
            for m in pattern.finditer(data):
                start = data.rfind(b'\n', 0, m.start()) + 1
                end = data.find(b'\n', m.end())
                line = data[start:end if end != -1 else len(data)][:200].decode('utf-8', 'replace')
                if any(a in line.lower() for a in allow):
                    continue
                lineno = data.count(b'\n', 0, m.start()) + 1
                try:
                    shown = path.relative_to(ROOT)
                except ValueError:
                    shown = path
                print(f'{shown}:{lineno}: [{label}] {line.strip()}')
                hits += 1
    return hits


def main():
    patterns, allow = load_terms()
    paths = repo_files()
    for extra in sys.argv[1:]:
        paths += [p for p in Path(extra).rglob('*') if p.is_file()]
    hits = scan(paths, patterns, allow)
    print(f'{len(paths)} files scanned, {len(patterns)} terms, {hits} hits')
    sys.exit(1 if hits else 0)


if __name__ == '__main__':
    main()
