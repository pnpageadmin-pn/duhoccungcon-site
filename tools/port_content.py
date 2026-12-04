#!/usr/bin/env python3
"""One-time port: read the audited Hostinger pages and write clean JSON content + WebP images.
Output is committed under src/content and src/static/img so the build does not need the audit."""
import json, re, sys, unicodedata, html as H
from pathlib import Path
from urllib.parse import urlparse, unquote
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, '/workspace/duhoccungcon/tools')
from zyro import load, page_items
from sanitize import sanitize, TYPO
from routes import ARTICLES, PORTED, PAGES, NEWS_BASE, OLD_PAGES
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
RAW = Path('/workspace/duhoccungcon/audit/raw/pages')
ASSETS = Path('/workspace/duhoccungcon/audit/assets')
OUT_C = ROOT / 'src/content'
OUT_I = ROOT / 'src/static/img'
OUT_I.mkdir(parents=True, exist_ok=True)

IMAGES = {}  # id -> meta
asset_files = {p.name: p for p in ASSETS.iterdir()}

def img_id(fname):
    stem = Path(fname).stem
    stem = re.sub(r'-[A-Za-z0-9]{16}$', '', stem)
    stem = re.sub(r'[^a-z0-9]+', '-', stem.lower()).strip('-')[:60] or 'img'
    return stem

def convert(fname, alt, maxw=1200):
    fname = unquote(fname).split('?')[0]
    src = asset_files.get(fname)
    if not src: return None
    iid = img_id(fname)
    if iid in IMAGES and IMAGES[iid]['src'] != fname:
        iid = iid + '-' + re.sub(r'[^a-z0-9]', '', Path(fname).stem[-16:].lower())[:6]
    if iid not in IMAGES:
        im = Image.open(src); im.seek(0)
        im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
        w, h = im.size
        variants = []
        for tw in (640, maxw):
            if tw > w and variants: continue
            tw2 = min(tw, w)
            r = im if tw2 == w else im.resize((tw2, round(h * tw2 / w)), Image.LANCZOS)
            name = f'{iid}-{tw2}.webp'
            r.save(OUT_I / name, 'WEBP', quality=72, method=6)
            variants.append((tw2, name))
            if tw2 == w: break
        IMAGES[iid] = {'src': fname, 'w': w, 'h': h, 'variants': variants, 'alt': alt}
    elif alt and not IMAGES[iid]['alt']:
        IMAGES[iid]['alt'] = alt
    return iid

def zyro_fname(url):
    m = re.search(r'DYkXUiiGpLksAr1N/([^/?"\'\s]+)$', url.split('?')[0])
    return unquote(m.group(1)) if m else None

# old path -> new url (filled for articles first so links inside bodies can be rewritten)
OLDMAP = {}
def canon_path(key):
    t = (RAW / f'{key}.html').read_text(errors='replace')
    m = re.search(r'<link rel="canonical" href="([^"]+)"', t)
    return urlparse(m.group(1)).path.rstrip('/') or '/' if m else None

for vi_k, en_k, vi_s, en_s, cat in ARTICLES:
    for k, s, lang in ((vi_k, vi_s, 'vi'), (en_k, en_s, 'en')):
        if k and s:
            p = canon_path(k)
            if p: OLDMAP[p] = NEWS_BASE[lang] + s + '/'
for path, v in OLD_PAGES.items():
    if v: OLDMAP[path] = PAGES[v[0]][v[1]]
for pid, lang, k in PORTED:
    p = canon_path(k)
    if p: OLDMAP.setdefault(p, PAGES[pid][lang])

def rewrite_link(href):
    href = H.unescape(href).strip()
    if href.startswith(('mailto:', 'tel:', '#')): return href
    u = urlparse(href)
    if u.netloc and 'duhoccungcon' not in u.netloc:
        if 'p2padvisors' in u.netloc: return ''
        return href
    path = unquote(u.path).rstrip('/') or '/'
    if path == '/': return '/'
    if path in OLDMAP: return OLDMAP[path]
    return PAGES['news']['vi'] if path.startswith('/vi') else PAGES['news']['en']

STRIP_LINES = [r'📞\s*Contact Us:.*?(?=<|$)', r'🌐\s*www\.p2padvisors\.com', r'📧\s*contact@p2padvisors\.com\s*\|\|\s*US\.hotroduhoc@gmail\.com',
               r'📞\s*\+1 \(714\) 251-3679', r'contact@p2padvisors\.com', r'US\.hotroduhoc@gmail\.com', r'\+1 \(714\) 251-3679', r'www\.p2padvisors\.com']

def fix_text(h):
    h = unicodedata.normalize('NFC', h)
    for a, b in TYPO: h = h.replace(a, b)
    for pat in STRIP_LINES: h = re.sub(pat, '', h)
    h = h.replace('info@duhoccungcon.us', 'info@duhoccungcon.com')
    h = h.replace('Liên hệ tư vấn miễn phí', 'Liên hệ tư vấn')
    h = re.sub(r'để được tư vấn miễn phí!?', 'để được tư vấn', h)
    h = h.replace(' Liên hệ ngay để được tư vấn miễn phí!', ' Liên hệ ngay để được hỗ trợ.')
    h = h.replace('hướng dẫn miễn phí và tư vấn hỗ trợ tận tình', 'hướng dẫn và tư vấn hỗ trợ tận tình')
    h = h.replace('hướng dẫn miễn phí về quy trình', 'hướng dẫn về quy trình')

    # outdated fee line in reinstatement explainer -> neutral wording (flagged for owner)
    h = re.sub(r'Phí USCIS \(hiện tại khoảng \$370 \+ \$85 biometrics fee\)', 'Lệ phí nộp đơn theo biểu phí hiện hành của USCIS (kiểm tra tại uscis.gov/fees)', h)
    h = re.sub(r'USCIS (?:filing )?fees? \(currently (?:about|approximately) \$370 \+ \$85 biometrics fee\)', 'USCIS filing fee per the current USCIS fee schedule (see uscis.gov/fees)', h)
    h = re.sub(r'<a href="mailto:[^"@]*">[^<]*</a>', '', h)
    h = re.sub(r'(<br>\s*)*(📧\s*)?\|\|\s*(<br>\s*)*(?=</p>)', '', h)
    h = re.sub(r'(<br>\s*){3,}', '<br><br>', h)
    h = re.sub(r'(<br>\s*)+</p>', '</p>', h)
    h = re.sub(r'<p>\s*</p>', '', h)
    return h

def body_from_items(items, title, skip_img=None):
    parts, iframes, figs = [], [], []
    def img_cb(src, alt):
        f = zyro_fname(src)
        if not f: return ''
        iid = convert(f, alt or title)
        return f'[[IMG:{iid}]]' if iid else ''
    for it in items:
        k = it['kind']
        if k in ('text', 'embed'):
            raw = it['html']
            if 'lang-pill-container' in raw: continue
            h, ifr = sanitize(raw, link=rewrite_link, img=img_cb)
            iframes += ifr
            h = fix_text(h)
            if re.sub(r'<[^>]+>|\s', '', h): parts.append(h)
        elif k == 'image' and it.get('origin') == 'assets' and it.get('path'):
            if skip_img and it['path'] == skip_img: continue
            iid = convert(it['path'], it.get('alt') or '')
            if iid: parts.append(f'[[IMG:{iid}]]')
        elif k == 'gallery':
            ids = []
            for u, a in it['images']:
                f = zyro_fname(u) if u and u.startswith('http') else u
                if f and asset_files.get(f):
                    iid = convert(f, a or title)
                    if iid and iid not in ids: ids.append(iid)
            if ids: parts.append('[[GALLERY:' + ','.join(ids) + ']]')
        elif k == 'video' and it.get('src'):
            iframes.append(it['src'])
    body = '\n'.join(parts)
    videos = []
    for s in iframes:
        s = H.unescape(s)
        m = re.search(r'href=([^&]+)', s)
        url = unquote(m.group(1)) if 'facebook.com/plugins' in s and m else s
        if url and url not in videos: videos.append(url)
    return body, videos

TITLE_FIX = {
    'HỌC TIẾNG ANH ESL MIỄN PHÍ TẠI LANIER TECHNICAL COLLEGE': 'Học tiếng Anh ESL miễn phí tại Lanier Technical College',
    'FREE ESL CLASSES AT LANIER TECHNICAL COLLEGE': 'Free ESL Classes at Lanier Technical College',
    'VISA DU HỌC MỸ CÓ BỊ SIẾT KHÔNG?': 'Visa du học Mỹ có bị siết không?',
    'ĐÁNH THỨC GIẤC MƠ DU HỌC MỸ CÙNG CHƯƠNG TRÌNH UNIVERSITY TOUR': 'Đánh thức giấc mơ du học Mỹ cùng chương trình University Tour',
    'AWAKEN THE STUDY ABROAD DREAM: USA UNIVERSITY TOUR WITH PN EDUCATION SERVICES': 'Awaken the Study Abroad Dream: USA University Tour with PN Education Services',
    'CHƯƠNG TRÌNH CỬ NHÂN TẠI GEORGIA VỚI CHI PHÍ TỐI ƯU': 'Chương trình Cử nhân tại Georgia với chi phí tối ưu',
    'AFFORDABLE BACHELOR’S PROGRAMS IN GEORGIA': 'Affordable Bachelor’s Programs in Georgia',
    '🎓 CƠ HỘI DU HỌC CALIFORNIA: CHƯƠNG TRÌNH ĐẠI HỌC 4 NĂM – CHI PHÍ TỐI ƯU': 'Cơ hội du học California: Chương trình đại học 4 năm, chi phí tối ưu',
    'CALIFORNIA STUDY ABROAD OPPORTUNITY: 4-YEAR UNIVERSITY PROGRAM – OPTIMIZED COSTS': 'California Study Abroad Opportunity: 4-Year University Program, Optimized Costs',
    'APPROVAL HỒ SƠ REINSTATEMENT F-1 SAU GẦN 10 THÁNG OUT OF STATUS –': 'USCIS chấp thuận hồ sơ Reinstatement F-1 sau gần 10 tháng out of status',
    'USCIS APPROVES F-1 REINSTATEMENT CASE AFTER NEARLY 10 MONTHS OUT OF STATUS': 'USCIS Approves F-1 Reinstatement Case After Nearly 10 Months Out of Status',
    '🇺🇸🇺🇸 MINH BẠCH TỪ HỒ SƠ ĐẦU TIÊN - AN TÂM ĐẾN BƯỚC CUỐI CÙNG 🇺🇸🇺🇸': 'Minh bạch từ hồ sơ đầu tiên – An tâm đến bước cuối cùng',
    '🇱🇷TRANSFER HIGH SCHOOL TO COLLEGE OR UNIVERSITY🇱🇷': 'Chuyển tiếp từ High School lên College hoặc University',
    'TRÍCH LỤC HỒ SƠ DI TRÚ MỸ': 'Trích lục hồ sơ di trú Mỹ',
    'Những thay đổi & xu hướng xét duyệt visa Du Học trong năm năm 2026': 'Những thay đổi & xu hướng xét duyệt visa du học năm 2026',
    'Authorized recruitment partner of Troy University (USA': 'Authorized Recruitment Partner of Troy University (USA)',
    '🎓 Introduction Washington Heritage University (WHUVA)': 'Introducing Washington Heritage University (WHUVA)',
    'Getting a Driver’s License in the U.S': 'Getting a Driver’s License in the U.S.',
    'Helpful information for your journey': 'Helpful Information for Your Journey',
    'Tìm hiểu về các khóa học tiếng Anh ESL tại Mỹ: Học phí và miễn phí': 'Các khóa học tiếng Anh ESL tại Mỹ: Học phí và miễn phí',
    'Gởi và nhận thư qua bưu điện USPS ở Mỹ': 'Gửi và nhận thư qua bưu điện USPS ở Mỹ',
    'Impact on Family-Based Immigration Petition while portions of the government have gone into a shutdown.': 'Impact of a Partial Government Shutdown on Family-Based Immigration Petitions',
}
def clean_title(t):
    t = unicodedata.normalize('NFC', (t or '').strip())
    t = TITLE_FIX.get(t, t)
    t = re.sub(r'^[🎓⚠️\s]+', '', t)
    return t

def _norm(t):
    t = unicodedata.normalize('NFC', H.unescape(re.sub(r'<[^>]+>', '', t))).lower()
    return re.sub(r'[^\w]+', ' ', t).strip()
def drop_title_heading(body, title):
    m = re.match(r'^((?:\s*\[\[IMG:[^\]]+\]\])?\s*)<h[234]>(.*?)</h[234]>\s*', body, re.S)
    if m:
        a, b = _norm(m.group(2)), _norm(title)
        if a and (a in b or b in a or len(set(a.split()) & set(b.split())) >= 0.6 * len(set(a.split()))):
            return m.group(1) + body[m.end():]
    return body

def ny_date(iso):
    # Hostinger stores UTC timestamps; show the publish day in America/New_York
    if not iso: return ''
    from datetime import datetime
    from zoneinfo import ZoneInfo
    return datetime.fromisoformat(iso.replace('Z', '+00:00')).astimezone(ZoneInfo('America/New_York')).strftime('%Y-%m-%d')

def excerpt(body, n=170):
    t = re.sub(r'\[\[[^\]]+\]\]', ' ', body)
    t = H.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'\s+', ' ', t).strip()
    return (t[:n].rsplit(' ', 1)[0] + '…') if len(t) > n else t

all_j = json.load(open('/workspace/duhoccungcon/content-src/all.json'))

def port_source(key, lang):
    pd = load(RAW / f'{key}.html')
    cur, items = page_items(pd)
    # drop shared footer blocks
    fb = {it['block'] for it in items if it['kind'] == 'text' and ('OFFICES &amp; CONTACT' in it['html'] or 'Official U.S. Portals' in it['html'] or '"Together We Build The Future"' in H.unescape(it['html']) or '_______' in it['html'])}
    items = [i for i in items if i['block'] not in fb]
    meta = cur.get('meta') or {}
    title = clean_title(meta.get('title') or cur.get('name'))
    cover = None
    cp = cur.get('coverImagePath') or meta.get('ogImagePath')
    corigin = cur.get('coverImageOrigin') or meta.get('ogImageOrigin')
    if cp and corigin == 'assets' and not re.search(r'gemini|chatgpt', cp, re.I) and 'du-ha-c-ca1ng-con' not in cp and 'pn_immigration' not in cp and 'p2p' not in cp:
        cover = convert(cp, cur.get('coverImageAlt') or title)
    body, videos = body_from_items(items, title, skip_img=cp)
    desc = (meta.get('description') or '').strip()
    desc = H.unescape(fix_text(desc))
    for a, b in TYPO: desc = re.sub(a, b, desc) if hasattr(a, 'pattern') else desc.replace(a, b)
    body = drop_title_heading(body, title)
    if not desc or len(desc) < 50: desc = excerpt(body, 155)
    return {'title': title, 'description': desc, 'date': ny_date(cur.get('date')), 'cover': cover,
            'body': body, 'videos': videos, 'minutes': cur.get('minutesToRead'), 'old_path': canon_path(key), 'lang': lang}

(OUT_C / 'articles').mkdir(parents=True, exist_ok=True)
(OUT_C / 'ported').mkdir(parents=True, exist_ok=True)
index = []
for vi_k, en_k, vi_s, en_s, cat in ARTICLES:
    entry = {'cat': cat, 'vi': None, 'en': None}
    for k, s, lang in ((vi_k, vi_s, 'vi'), (en_k, en_s, 'en')):
        if not (k and s): continue
        d = port_source(k, lang); d['slug'] = s; d['cat'] = cat
        (OUT_C / 'articles' / f'{lang}--{s}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
        entry[lang] = s
    index.append(entry)
(OUT_C / 'articles' / '_index.json').write_text(json.dumps(index, ensure_ascii=False, indent=1))
for pid, lang, k in PORTED:
    d = port_source(k, lang); d['page'] = pid
    (OUT_C / 'ported' / f'{pid}--{lang}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))

# Hand-picked photos for designed pages (real site-owned photos), with written alt text.
PICKS = {
    'founder': ('phuong4-mnlqv51N68HVO1zE.png', 'Sandy Phương Nguyễn – Founder of Du Học Cùng Con'),
    'office': ('img_8376-ZfBD9QwoP1LAs1P2.JPG', 'Students in class at The English Island, Norcross campus'),
    'tei-lobby': ('img_7443-dD4mPG1WD9N3mWeZ.JPG', 'Reception area at The English Island, Norcross, GA'),
    'team-event': ('imgl0099-mnlqvlo1yxigKaax.jpg', 'Du Học Cùng Con at a partner event in the U.S.'),
    'seminar': ('imgl0264-mnlq9lWRqGTVjMP6.jpg', 'Speaker at the EB-3 seminar hosted with Azura Global'),
    'group': ('imgl0428-dWxBbBvJEDIblKyw.jpg', 'Group photo at the EB-3 seminar with Azura Global'),
    'visit': ('img_8575-yEb8ANym8Icj390q.jpg', 'Meeting with a partner school representative'),
    'classroom': ('banner_img_8086-F8LXgs3Djfxpj9fi.jpg', 'Students and staff during a study session'),
    'cert-wichita': ('screenshot-2025-12-08-123849---certificate-sI3gNIuR6wzlgR6R.png', 'Wichita State University authorization certificate for PN Immigration & Education Services LLC'),
    'cert-authrep': ('screenshot-2025-12-08-125445---authorized-repressenation-agUI3zL9EDibJ8Fa.png', 'Certificate of Authorized Representation for PN Immigration & Education Services LLC'),
    'cert-twc': ('screenshot-2025-12-08-142933-8d1byUBZV3NpKpqi.png', 'Certificate of Completion – Representative Training for Career Schools and Colleges'),
    'cert-uceda': ('uceda-YfsoRba4iq7LjHD0.png', 'UCEDA International authorized representative certificate'),
    'approval-reinstatement': ('reinstatement_approval-k7DRMEFmtTSsVAJk.png', 'USCIS F-1 reinstatement approval notice (personal details hidden)'),
    'approval-j1f1': ('news_j1_f1_approved-xNr2hz2PTcmnslfv.jpg', 'J-1 to F-1 change of status approval'),
    'approval-rfe': ('rfe_approved-XqaFz3hdeBIXCE7O.jpg', 'Marriage green card RFE approval'),
    'logo-troy': ('primary-troy-logo-stacked-XKYi9VX6Uvbrvl4f.png', 'Troy University logo'),
    'logo-wichita': ('wichita-YBgjPx0V36iKn7kl.jpg', 'Wichita State University logo'),
    'logo-calmu': ('calmu-AMqDOz07agsyaQBO.jpg', 'California Miramar University logo'),
    'logo-pagu': ('1-2iZGYAWntNgy4Jp6.png', 'Pacific American Global University logo'),
    'logo-whu': ('logo-YPtL6dTRK7U4JOeW.png', 'Washington Heritage University logo'),
    'logo-tei': ('tei-Yan04aNoQGTo3bVZ.jpg', 'The English Island logo'),
    'logo-sophia': ('sophialaw_vn-Yan0ppyxNDUgZrZo.png', 'Sophia Law Firm Vietnam logo'),
    'tei-banner': ('banner-english-island-en-f6JeP0VLC6ztslCl.jpg', 'Du Học Cùng Con supporting students at The English Island'),
}
picks = {}
for k, (f, alt) in PICKS.items():
    iid = convert(f, alt, maxw=1400)
    IMAGES[iid]['alt'] = alt
    picks[k] = iid
# brand assets: logo + icons (favicon, apple-touch, OG default)
ICONS = ROOT / 'src/static/icons'; ICONS.mkdir(parents=True, exist_ok=True)
logo = Image.open(ASSETS / 'new-logo_1-2B403XzrRXr152p5.png').convert('RGBA')
bg = Image.new('RGBA', logo.size, 'white'); bg.alpha_composite(logo)
bg.convert('RGB').save(OUT_I / 'logo.webp', 'WEBP', quality=90, method=6)
circ = Image.open(ASSETS / 'pn-circle-logo_no-background-0xOriFVUoTfzWevW.png').convert('RGBA')
for size, name in ((32, 'favicon-32.png'), (180, 'apple-touch-icon.png'), (512, 'icon-512.png')):
    c = Image.new('RGBA', (size, size), (255, 255, 255, 255 if size == 180 else 0))
    c.alpha_composite(circ.resize((size, size), Image.LANCZOS)); c.save(ICONS / name, optimize=True)
circ.resize((48, 48), Image.LANCZOS).save(ICONS / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
og = Image.new('RGB', (1200, 630), (247, 245, 240)); lg = bg.convert('RGB')
lw = 900; lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
og.paste(lg, ((1200 - lw) // 2, (630 - lg.height) // 2)); og.save(ICONS / 'og-default.jpg', quality=85, optimize=True)
(OUT_C / 'picks.json').write_text(json.dumps(picks, indent=1))
(OUT_C / 'images.json').write_text(json.dumps(IMAGES, ensure_ascii=False, indent=1))
(OUT_C / 'oldmap.json').write_text(json.dumps(OLDMAP, ensure_ascii=False, indent=1))
tot = sum((OUT_I / v[1]).stat().st_size for m in IMAGES.values() for v in m['variants'])
print('articles', sum(bool(e['vi']) + bool(e['en']) for e in index), 'ported', len(PORTED), 'images', len(IMAGES), 'webp MB', round(tot / 1e6, 2))
