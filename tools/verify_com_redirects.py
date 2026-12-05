#!/usr/bin/env python3
"""Verify the generated .htaccess redirect map for a production build.

usage: verify_com_redirects.py BUILD_DIR [OLD_URLS_FILE]

Checks: every RewriteRule/RewriteCond line parses (regex compiles), every 301 target exists in the
build, no redirect chains/loops, and (if OLD_URLS_FILE given, default redirects/old-builder-urls.txt)
every legacy Website Builder URL either has a 301 rule or is a real page, so none 404.
"""
import os, re, sys
from pathlib import Path
from urllib.parse import urlparse

build = Path(sys.argv[1])
root = Path(__file__).resolve().parent.parent
old_file = Path(sys.argv[2]) if len(sys.argv) > 2 else root / 'redirects/old-builder-urls.txt'
ht = (build / '.htaccess').read_text()

rules, errors = {}, []
for n, line in enumerate(ht.splitlines(), 1):
    s = line.strip()
    if s.startswith('RewriteRule '):
        parts = s.split()
        if len(parts) < 3: errors.append(f'line {n}: malformed {s}'); continue
        try: re.compile(parts[1])
        except re.error as ex: errors.append(f'line {n}: bad regex {parts[1]}: {ex}'); continue
        flags = parts[3] if len(parts) > 3 else ''
        m = re.fullmatch(r'\^(.*?)/\?\$', parts[1])
        if m and 'R=301' in flags:
            rules['/' + re.sub(r'\\(.)', r'\1', m.group(1))] = parts[2]
    elif s.startswith('RewriteCond '):
        parts = s.split()
        if len(parts) < 3: errors.append(f'line {n}: malformed {s}')
        else:
            try: re.compile(parts[2].lstrip('!'))
            except re.error:
                if not parts[2].startswith(('-', '!-', '=', '!=')): errors.append(f'line {n}: bad cond {s}')

def exists(path):
    path = path.split('#')[0].split('?')[0]
    p = build / path.lstrip('/')
    return p.is_file() or (p / 'index.html').is_file()

for src, dst in rules.items():
    if not exists(dst): errors.append(f'target missing: {src} -> {dst}')
    if dst.rstrip('/') in rules: errors.append(f'chain: {src} -> {dst} -> {rules[dst.rstrip("/")]}')
    if dst.startswith('/') is False and not dst.startswith('https://'): errors.append(f'odd target {dst}')
old = [urlparse(u).path.rstrip('/') or '/' for u in old_file.read_text().split()] if old_file.exists() else []
unmapped = [p for p in old if p != '/' and p not in rules and not exists(p)]
errors += [f'legacy URL would 404: {p}' for p in unmapped]
print(f'redirect rules: {len(rules)}  legacy URLs checked: {len(old)}  unmapped: {len(unmapped)}  errors: {len(errors)}')
for e in errors: print('  ', e)
sys.exit(1 if errors else 0)
