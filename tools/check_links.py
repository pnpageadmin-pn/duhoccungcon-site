#!/usr/bin/env python3
"""Check every internal href/src/srcset in docs/ resolves to a file. Also reports pages missing title/description."""
import re, sys, os
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).parent))
from lib import BASE_PATH

_root = Path(__file__).resolve().parent.parent
OUT = Path(os.environ['OUT']).resolve() if os.environ.get('OUT') else _root / 'docs'
bad, n, anchors_bad = {}, 0, []
ids = {}
files = list(OUT.rglob('*.html'))
for f in files:
    t = f.read_text()
    ids[f] = set(re.findall(r'\sid="([^"]+)"', t))

def strip_base(p):
    if BASE_PATH and (p == BASE_PATH or p.startswith(BASE_PATH + '/')):
        p = p[len(BASE_PATH):] or '/'
    return p

def resolve(u):
    p = unquote(u.split('#')[0].split('?')[0])
    if not p: return None
    p = strip_base(p)
    t = OUT / p.lstrip('/')
    if p.endswith('/'): t = t / 'index.html'
    return t

for f in files:
    t = f.read_text()
    refs = re.findall(r'(?:href|src)="(/[^"]*)"', t) + [s.strip().split(' ')[0] for ss in re.findall(r'srcset="([^"]+)"', t) for s in ss.split(',')]
    for u in refs:
        if u.startswith('//'): continue
        n += 1
        tgt = resolve(u)
        if tgt is None: continue
        if not tgt.exists(): bad.setdefault(u, []).append(str(f.relative_to(OUT)))
        elif '#' in u and tgt.suffix == '.html':
            a = u.split('#')[1]
            if a and a not in ids.get(tgt, set()): anchors_bad.append((u, str(f.relative_to(OUT))))
    if 'http-equiv="refresh"' not in t:
        if not re.search(r'<meta name="description" content="[^"]{20,}"', t) and '404' not in f.name and 'noindex' not in t:
            print('weak description:', f.relative_to(OUT))
print(f'checked {n} internal refs in {len(files)} html files; broken: {len(bad)}; broken anchors: {len(set(anchors_bad))}  BASE_PATH={BASE_PATH!r}')
for u, fs in sorted(bad.items()): print('  BROKEN', u, '<-', fs[:3])
for u, f in sorted(set(anchors_bad))[:20]: print('  ANCHOR', u, '<-', f)
sys.exit(1 if bad else 0)
