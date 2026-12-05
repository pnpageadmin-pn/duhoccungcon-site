#!/usr/bin/env python3
"""SEO/GEO + content-rule validation of a built site. Usage: OUT=<dir> python3 tools/validate_seo.py"""
import os, re, json, sys, html as H
from pathlib import Path
from collections import defaultdict
from urllib.parse import urlparse, unquote
OUT = Path(os.environ.get('OUT') or Path(__file__).resolve().parent.parent / 'docs')
titles, descs = defaultdict(list), defaultdict(list)
issues = defaultdict(list)
rules = [(r'dịch vụ du học(?! sinh)', 'dịch vụ du học'), (r'100\s?%', '100%'), (r'\+84|\(84\)', '+84'), (r'non-attorney', 'non-attorney'),
         (r'[Hh]otline', 'Hotline'), (r'youtube\.com|instagram\.com', 'youtube/instagram'), (r'tư vấn miễn phí|free consultation', 'free consultation'),
         (r'\d+\s*năm kinh nghiệm|\d+\+? years of experience', 'years of experience'),
         (r'mang theo giấy tờ đến|đến văn phòng (?:của )?chúng tôi|ghé văn phòng|visit our office|bring (?:your )?documents to (?:us|our)', 'in-person wording')]
pages = 0
for f in sorted(OUT.rglob('*.html')):
    t = f.read_text(); rel = '/' + str(f.relative_to(OUT)).replace('index.html', '')
    if 'http-equiv="refresh"' in t: continue
    pages += 1
    m = re.search(r'<title>(.*?)</title>', t, re.S); title = H.unescape(m.group(1)) if m else ''
    d = re.search(r'<meta name="description" content="([^"]*)"', t); desc = H.unescape(d.group(1)) if d else ''
    is404 = '404' in f.name
    if not is404:
        titles[title].append(rel); descs[desc].append(rel)
        if len(title) > 65: issues['title>65'].append(f'{rel} ({len(title)})')
        if not desc: issues['no description'].append(rel)
        elif len(desc) > 165: issues['desc>165'].append(f'{rel} ({len(desc)})')
        if '<link rel="canonical"' not in t: issues['no canonical'].append(rel)
        if 'hreflang="x-default"' not in t: issues['no hreflang x-default'].append(rel)
    # Every built page (including 404) must have a valid, existing JPG/PNG og:image.
    def _meta(prop):
        m = re.search(r'<meta[^>]*(?:property|name)="%s"[^>]*content="([^"]*)"' % re.escape(prop), t)
        if not m:
            m = re.search(r'<meta[^>]*content="([^"]*)"[^>]*(?:property|name)="%s"' % re.escape(prop), t)
        return m.group(1) if m else ''
    og = _meta('og:image')
    tw = _meta('twitter:image')
    card = _meta('twitter:card')
    if not og or not tw:
        issues['no og/twitter image'].append(rel)
    else:
        if not _meta('og:image:secure_url'):
            issues['og:image missing secure_url'].append(rel)
        if not _meta('og:image:width') or not _meta('og:image:height'):
            issues['og:image missing width/height'].append(rel)
        if not _meta('og:image:type'):
            issues['og:image missing type'].append(rel)
        if not _meta('og:image:alt'):
            issues['og:image missing alt'].append(rel)
        if card != 'summary_large_image':
            issues['twitter:card not summary_large_image'].append(f'{rel} ({card!r})')
        if tw != og:
            issues['twitter:image != og:image'].append(rel)
        for label, url in (('og:image', og), ('twitter:image', tw), ('og:image:secure_url', _meta('og:image:secure_url') or og)):
            if not url:
                continue
            if not url.startswith('https://'):
                issues['og/twitter image not absolute https'].append(f'{rel}: {label}={url}')
                continue
            parsed = urlparse(url)
            path = unquote(parsed.path).lstrip('/')
            ext = Path(path).suffix.lower()
            if ext not in ('.jpg', '.jpeg', '.png'):
                issues['og/twitter image not jpg/png'].append(f'{rel}: {label}={url}')
            local = OUT / path
            if not local.is_file():
                issues['og/twitter image file missing'].append(f'{rel}: {label} -> {path}')
    h1 = len(re.findall(r'<h1[\s>]', t))
    if h1 != 1: issues['h1 != 1'].append(f'{rel} ({h1})')
    for im in re.findall(r'<img\b[^>]*>', t):
        a = re.search(r'\salt="([^"]*)"', im)
        if not a or not a.group(1).strip(): issues['img without alt'].append(f'{rel}: {im[:90]}')
    for js in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try: json.loads(js)
        except Exception as ex: issues['bad JSON-LD'].append(f'{rel}: {ex}')
    if '"FAQPage"' not in t and 'class="faq' in t and 'faq-item' in t: issues['FAQ without FAQPage'].append(rel)
    vis = re.sub(r'<script.*?</script>', '', t, flags=re.S)
    for pat, name in rules:
        for mm in re.finditer(pat, vis):
            ctx = re.sub(r'<[^>]+>', '', vis[max(0, mm.start() - 60):mm.end() + 40]).replace('\n', ' ')
            issues['rule: ' + name].append(f'{rel}: …{ctx}…')
    for a in re.findall(r'<a\b[^>]*>(.*?)</a>', t, re.S):
        txt = re.sub(r'<[^>]+>', '', a).strip().lower()
        if txt in ('click here', 'bấm vào đây', 'here', 'tại đây', 'link'): issues['vague link text'].append(rel)
for k, v in titles.items():
    if len(v) > 1: issues['duplicate title'].append(f'{k!r}: {v}')
for k, v in descs.items():
    if len(v) > 1 and k: issues['duplicate description'].append(f'{k[:60]!r}: {v}')
print(f'pages checked: {pages}')
for k in sorted(issues):
    print(f'\n## {k}: {len(issues[k])}')
    for x in issues[k][:40]: print('  ', x)
# Fail the build only on share-preview / image issues; other SEO notes stay warnings.
fatal = [k for k in issues if k.startswith('og') or k.startswith('twitter') or k == 'no og/twitter image']
if fatal:
    print('FATAL:', ', '.join(f'{k} ({len(issues[k])})' for k in fatal), file=sys.stderr)
    sys.exit(1)
