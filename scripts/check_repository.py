#!/usr/bin/env python3
"""Offline checks for portfolio navigation and static demo safety.

This is a targeted guardrail, not a replacement for full secret scanning,
manual screenshot review, or testing infrastructure in an authorized lab.
"""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MD_LINK = re.compile(r'!?\[[^\]\n]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)')
CSS_URL = re.compile(r'url\(\s*["\']?([^\s)"\']+)')
CREDENTIAL_PATTERNS = (
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'),
    re.compile(r'\bgh[pousr]_[A-Za-z0-9]{36,}\b'),
    re.compile(r'\bgithub_pat_[A-Za-z0-9_]{40,}\b'),
    re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),
)
BLOCKED_SUFFIX = {'.pem', '.key', '.pfx', '.pcap', '.pcapng', '.sqlite',
                  '.sqlite3', '.db', '.zip', '.bak'}
TEXT_SUFFIX = {'.md', '.txt', '.py', '.ps1', '.yaml', '.yml', '.html',
               '.css', '.csv', '.sql', '.conf', '.bat', '.svg'}


class DemoHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
        self.ids = set()
        self.duplicate_ids = []
        self.labels = []
        self.forms = []
        self.policy = ''

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if data.get('id'):
            if data['id'] in self.ids:
                self.duplicate_ids.append(data['id'])
            self.ids.add(data['id'])
        if tag == 'label' and data.get('for'):
            self.labels.append(data['for'])
        if tag == 'form':
            self.forms.append(data)
        if tag == 'meta' and data.get('http-equiv', '').lower() == 'content-security-policy':
            self.policy = data.get('content', '')
        for key in ('href', 'src'):
            if data.get(key):
                self.references.append(data[key])


def local_reference(root, source, target, ids=None):
    """Return an error for broken/escaping local paths; ignore remote URLs."""
    try:
        url = urlsplit(target)
    except ValueError:
        return 'invalid reference'
    if url.scheme or url.netloc:
        if url.scheme.lower() == 'javascript':
            return 'javascript reference is not allowed'
        return None
    if not url.path:
        if url.fragment and ids is not None and unquote(url.fragment) not in ids:
            return 'missing fragment'
        return None
    path = (source.parent / unquote(url.path)).resolve()
    if not path.is_relative_to(root.resolve()):
        return 'reference escapes repository'
    if not path.exists():
        return 'missing local file'
    if url.fragment and path.suffix == '.html' and path.is_file():
        parser = DemoHTML()
        parser.feed(path.read_text(encoding='utf-8'))
        if unquote(url.fragment) not in parser.ids:
            return 'missing HTML fragment'
    return None


def check(root):
    errors = []
    refs_checked = 0
    files = sorted(p for p in root.rglob('*') if p.is_file()
                   and not any(part in {'.git','__pycache__','.venv','venv'}
                               for part in p.relative_to(root).parts))
    for path in files:
        name = path.relative_to(root)
        if path.is_symlink():
            errors.append(f'{name}: symlinks require manual review')
            continue
        if (path.suffix.lower() in BLOCKED_SUFFIX or
                path.name == 'config.xml' or
                (path.name.startswith('.env') and path.name != '.env.example')):
            errors.append(f'{name}: restricted artifact')
        if path.suffix.lower() not in TEXT_SUFFIX:
            continue
        source = path.read_text(encoding='utf-8')
        for pattern in CREDENTIAL_PATTERNS:
            if pattern.search(source):
                errors.append(f'{name}: potential credential pattern (value withheld)')
        targets = []
        ids = None
        if path.suffix == '.md':
            # Skip fenced examples and inline code so example command syntax is not a URL.
            prose = re.sub(r'```.*?```', '', source, flags=re.S)
            targets.extend(MD_LINK.findall(prose))
        elif path.suffix == '.html':
            parser = DemoHTML()
            parser.feed(source)
            ids = parser.ids
            targets.extend(parser.references)
            targets.extend(CSS_URL.findall(source))
            for duplicate in parser.duplicate_ids:
                errors.append(f'{name}: duplicate HTML id {duplicate}')
            for label in parser.labels:
                if label not in ids:
                    errors.append(f'{name}: missing label target {label}')
            if parser.forms:
                directives = {d.strip() for d in parser.policy.split(';')}
                if "form-action 'none'" not in directives:
                    errors.append(f'{name}: static demo can submit data')
                for form in parser.forms:
                    if form.get('method', '').lower() != 'post':
                        errors.append(f'{name}: form must not default to GET')
        elif path.suffix == '.css':
            targets.extend(CSS_URL.findall(source))
        for target in targets:
            refs_checked += 1
            issue = local_reference(root, path, target, ids)
            if issue:
                errors.append(f'{name}: {issue}: {target}')
    readmes = sorted(root.glob('projects/*/*/README.md'))
    index_path = root / 'docs/project-index.md'
    if index_path.exists():
        index = index_path.read_text(encoding='utf-8')
        for readme in readmes:
            if '../' + readme.relative_to(root).as_posix() not in index:
                errors.append(f'{readme.relative_to(root)}: not linked from project index')
        actual = len(readmes)
        for document in [root / 'README.md', index_path]:
            match = re.search(r'(\d+) documented cases', document.read_text())
            if not match or int(match.group(1)) != actual:
                errors.append(f'{document.relative_to(root)}: documented case count mismatch')
    return errors, len(files), refs_checked, len(readmes)


def main():
    errors, files, references, cases = check(PROJECT_ROOT)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'PASS: {files} files reviewed for targeted checks; {references} references inspected; {cases} project READMEs indexed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
