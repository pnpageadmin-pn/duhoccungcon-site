#!/usr/bin/env python3
"""Static site build for duhoccungcon.

Default output: docs/ (GitHub Pages preview). Override with OUT=.

Env:
  BASE_PATH      Project subpath, e.g. /duhoccungcon-site (default '').
  SITE_ORIGIN or BASE_URL   Public origin, e.g. https://duhoccungcon.us
                            or later https://duhoccungcon.com or https://www.duhoccungcon.com
  NOINDEX        1 = meta robots noindex + robots.txt Disallow (default 1 if BASE_PATH else 0)
  WRITE_CNAME    1 = write CNAME (default 1 if BASE_PATH is empty)
  WRITE_HTACCESS 1 = write Apache/LiteSpeed .htaccess (default 1 if BASE_PATH is empty)
  OUT            Output directory (default <repo>/docs)
"""
import json, re, shutil, hashlib, sys, os, html as H
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xesc
sys.path.insert(0, str(Path(__file__).parent))
from lib import *
from routes import PAGES, NEWS_BASE, OLD_PAGES, PORTED, NEWS_CATS, NEWS_CAT_ORDER, ARTICLE_CATS, ARTICLE_SERVICE, FEATURED_CASES, FEATURED_SUMMARIES, HTACCESS_ONLY_REDIRECTS
import pages_main, pages_services, pages_students, pages_contact, pages_family, pages_redesign
import pages_programs_content
from pages_programs import PROGRAMS, PROGRAM_PIDS
from pages_base import hero, sec

CNAME = 'duhoccungcon.us'
_truthy = ('1', 'true', 'yes', 'on')
WRITE_CNAME = os.environ.get('WRITE_CNAME', '0' if BASE_PATH else '1').lower() in _truthy
NOINDEX_ALL = os.environ.get('NOINDEX', '1' if BASE_PATH else '0').lower() in _truthy
# .com cutover: serve every legacy redirect from .htaccess only (no noindex meta-refresh stubs) and
# 301 any leftover legacy /vi/* URL to the Vietnamese news index instead of a 404.
HTACCESS_ONLY_ALL = os.environ.get('HTACCESS_ONLY_ALL', '0').lower() in _truthy
LEGACY_FALLBACK = os.environ.get('LEGACY_FALLBACK', '0').lower() in _truthy
WRITE_HTACCESS = os.environ.get('WRITE_HTACCESS', '0' if BASE_PATH else '1').lower() in _truthy
_origin = (os.environ.get('SITE_ORIGIN') or os.environ.get('BASE_URL') or '').rstrip('/')
if _origin:
    if BASE_PATH and _origin.endswith(BASE_PATH):
        SITE_ORIGIN = _origin[:-len(BASE_PATH)] or _origin
    else:
        SITE_ORIGIN = _origin
else:
    SITE_ORIGIN = 'https://pnpageadmin-pn.github.io' if BASE_PATH else 'https://duhoccungcon.us'
BASE_URL = SITE_ORIGIN + BASE_PATH
CANONICAL_HOST = urlparse(BASE_URL).hostname or 'duhoccungcon.us'

def _resolve_out():
    raw = os.environ.get('OUT')
    out = Path(raw).resolve() if raw else (ROOT / 'docs')
    if out in (ROOT, Path('/')):
        raise SystemExit(f'Refusing to use {out} as OUT')
    return out

OUT = _resolve_out()
SRC = ROOT / 'src'
LOGO_V = hashlib.sha1((SRC / 'static/img/logo.svg').read_bytes()).hexdigest()[:8]

def brand_logo(lazy=False):
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    return (f'<img src="/assets/img/logo.svg?v={LOGO_V}" width="417" height="139" '
            f'alt="{brand_alt()}" {load}>')

import datetime as _dt
BUILD_DATE = os.environ.get('BUILD_DATE') or _dt.date.today().isoformat()

CAT = {'case': ('Câu chuyện hồ sơ', 'Case stories'), 'study': ('Du học', 'Study in the U.S.'), 'immigration': ('Di trú', 'Immigration'),
       'news': ('Tin tức', 'News'), 'life': ('Cuộc sống tại Mỹ', 'Life in the U.S.')}

# ------------------------------------------------------------------ assets
def prepare_assets():
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / 'assets/css').mkdir(parents=True)
    (OUT / 'assets/js').mkdir(parents=True)
    shutil.copytree(SRC / 'static/img', OUT / 'assets/img')
    shutil.copytree(SRC / 'static/fonts', OUT / 'assets/fonts', ignore=shutil.ignore_patterns('*.css'))
    css = (SRC / 'static/fonts/fonts.css').read_text() + '\n' + (SRC / 'static/css/site.css').read_text()
    if BASE_PATH:
        css = css.replace('url(/assets/', f'url({BASE_PATH}/assets/')
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\n\s*', '\n', css)
    js = (SRC / 'static/js/site.js').read_text()
    (OUT / 'assets/css/site.css').write_text(css); (OUT / 'assets/js/site.js').write_text(js)
    for f in (SRC / 'static/icons').iterdir(): shutil.copy(f, OUT / ('favicon.ico' if f.name == 'favicon.ico' else 'assets/' + f.name))
    from make_brand_images import write_brand_images
    write_brand_images(
        logo_path=SRC / 'brand/pn-round-logo.jpg',
        og_path=OUT / 'assets/og-default.jpg',
        icon512=OUT / 'assets/icon-512.png',
        apple=OUT / 'assets/apple-touch-icon.png',
        fav32=OUT / 'assets/favicon-32.png',
        favico=OUT / 'favicon.ico',
    )
    if WRITE_CNAME:
        (OUT / 'CNAME').write_text(CNAME + '\n')
    if BASE_PATH or WRITE_CNAME:
        (OUT / '.nojekyll').write_text('')
    h = lambda s: hashlib.sha1(s.encode()).hexdigest()[:8]
    return h(css), h(js)

def file_ver(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:8]

def asset_url(rel: str) -> str:
    """Absolute URL with content-hash cache bust. rel is e.g. assets/og-default.jpg."""
    return f'{BASE_URL}/{rel}?v={file_ver(OUT / rel)}'

def root_asset(rel: str) -> str:
    return f'/{rel}?v={file_ver(OUT / rel)}'

def _to_rgb(im):
    from PIL import Image
    if im.mode == 'RGB':
        return im
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        bg = Image.new('RGB', im.size, 'white')
        rgba = im.convert('RGBA')
        bg.paste(rgba, mask=rgba.split()[-1])
        return bg
    return im.convert('RGB')

_OG_CACHE = {}

def ensure_og_jpeg(iid):
    """Return (relpath, width, height, mime) for a JPG/PNG OG image, converting WebP heroes if needed."""
    if iid in _OG_CACHE:
        return _OG_CACHE[iid]
    from PIL import Image
    meta = IMAGES[iid]
    src_name = meta['variants'][-1][1]
    src_path = OUT / 'assets/img' / src_name
    if not src_path.is_file():
        src_path = SRC / 'static/img' / src_name
    ext = Path(src_name).suffix.lower()
    if ext in ('.jpg', '.jpeg', '.png'):
        with Image.open(src_path) as im:
            w, h = im.size
        mime = 'image/png' if ext == '.png' else 'image/jpeg'
        rec = (f'assets/img/{src_name}', w, h, mime)
        _OG_CACHE[iid] = rec
        return rec
    with Image.open(src_path) as im:
        rgb = _to_rgb(im)
        w, h = rgb.size
        if w > 1200:
            h = max(1, round(h * 1200 / w))
            w = 1200
            rgb = rgb.resize((w, h), Image.Resampling.LANCZOS)
        out_name = f'{iid}-og.jpg'
        dest = OUT / 'assets/img' / out_name
        dest.parent.mkdir(parents=True, exist_ok=True)
        rgb.save(dest, 'JPEG', quality=85, optimize=True, progressive=True)
    rec = (f'assets/img/{out_name}', w, h, 'image/jpeg')
    _OG_CACHE[iid] = rec
    return rec

def og_spec(iid=None):
    if iid and iid in IMAGES:
        rel, w, h, mime = ensure_og_jpeg(iid)
        alt = IMAGES[iid].get('alt') or brand_alt()
    elif iid and (SRC / 'static/img' / f'{iid}.jpg').is_file():  # pre-made 1200x630 share images
        from PIL import Image
        with Image.open(SRC / 'static/img' / f'{iid}.jpg') as im:
            w, h = im.size
        rel, mime = f'assets/img/{iid}.jpg', 'image/jpeg'
        alt = OG_ALT.get(iid, brand_alt())
    else:
        rel, w, h, mime = 'assets/og-default.jpg', 1200, 630, 'image/jpeg'
        alt = brand_alt()
    return asset_url(rel), w, h, mime, alt

OG_ALT = {'year-review-2026-og': 'Students and staff during a study session', 'news-sjres213-og': 'Thượng viện Mỹ không tiến hành S.J.Res.213, du học sinh vẫn lưu trú theo D/S', 'news-eoir26-appeal-og': 'Kháng cáo Tòa Di trú: từ 17/12/2026 chỉ còn 10 ngày nộp EOIR-26', 'news-holiday-2027-og': 'Merry Christmas & Happy New Year 2027 – Du Học Cùng Con', 'news-partner-holiday-2027-og': 'Merry Christmas & Happy New Year 2027 – Season’s Greetings to Our Partner Schools from PN Immigration & Education Services LLC (Du Học Cùng Con)'}

def logo_jsonld():
    return {'@type': 'ImageObject', 'url': asset_url('assets/icon-512.png'), 'width': 512, 'height': 512}

# ------------------------------------------------------------------ layout
FAMILY_IDS = {'family', 'n400', 'i94', 'translation', 'i130'}
STUDENT_IDS = {'student', 'transfer', 'reinstatement', 'hardship'}
PROGRAM_IDS = {'programs', 'partners', 'tei', 'withchild'} | set(PROGRAM_PIDS)
CONTACT_IDS = {'contact', 'forms'}

NAV = {
 'vi': [('about', 'Giới thiệu'), ('programs', 'Chương trình học'), ('student', 'Hỗ Trợ Du Học Sinh'), ('family', 'Bảo lãnh & Thẻ xanh'), ('qa', 'Hỏi đáp'), ('news', 'Tin tức'), ('contact', 'Liên hệ')],
 'en': [('about', 'About'), ('programs', 'Programs'), ('student', 'Student Services'), ('family', 'Sponsorship & Green Card'), ('qa', 'Q&A'), ('news', 'News'), ('contact', 'Contact')],
}
SUB = {
 'vi': {
    'programs': [(pid, vi) for pid, vi, en in PROGRAMS],  # WB-15: 8-item dropdown, owner's order
    'student': [('student', 'Tổng quan hỗ trợ du học sinh'), ('transfer', 'Chuyển trường F-1'), ('reinstatement', 'Khôi phục tình trạng F-1'), ('hardship', 'Giấy phép làm việc khó khăn tài chính')],
    'family': [('family', 'Tổng quan bảo lãnh thân nhân'), ('i130', 'Đơn I-130 (Bảo lãnh người thân)'), ('n400', 'Thi quốc tịch (N-400)'), ('i94', 'Gia hạn I-94'), ('translation', 'Dịch thuật giấy tờ')],
    'contact': [('contact', 'Liên hệ & đặt lịch hẹn'), ('forms', 'Biểu mẫu hồ sơ')],
 },
 'en': {
    'programs': [(pid, en) for pid, vi, en in PROGRAMS],
    'student': [('student', 'Student services overview'), ('transfer', 'F-1 school transfer'), ('reinstatement', 'F-1 reinstatement'), ('hardship', 'Economic hardship work permit')],
    'family': [('family', 'Family sponsorship overview'), ('i130', 'Petition for Alien Relative (I-130)'), ('n400', 'Naturalization (N-400)'), ('i94', 'I-94 extension'), ('translation', 'Document translation')],
    'contact': [('contact', 'Contact & book an appointment'), ('forms', 'Forms')],
 },
}

def header(lang, path, alt_path, section):
    vi = lang == 'vi'
    section_pid = next((p for p, v in PAGES.items() if v.get(lang) == path), None)
    items = []
    for pid, label in NAV[lang]:
        href = NEWS_BASE[lang] if pid == 'news' else url(pid, lang)
        if pid == 'family':
            current = section in FAMILY_IDS
        elif pid == 'student':
            current = section in STUDENT_IDS
        elif pid == 'programs':
            current = section in PROGRAM_IDS
        elif pid == 'contact':
            current = section in CONTACT_IDS
        else:
            current = section == pid
        cur = ' aria-current="page"' if current else ''
        if pid in SUB[lang]:
            sub = ''.join(f'<li{" class=\"sub-flag\"" if s == "p_companion" else ""}><a href="{url(s, lang)}"{" aria-current=\"page\"" if s == section_pid else ""}>{e(l)}</a></li>' for s, l in SUB[lang][pid] if lang in PAGES.get(s, {}))
            tog = f'<button type="button" class="sub-toggle" aria-expanded="{"true" if current else "false"}" aria-label="{e(T(lang, "Mở menu con: ", "Open submenu: ") + label)}"><span aria-hidden="true"></span></button>'
            items.append(f'<li class="has-sub{" sub-open" if current else ""}"><a href="{href}"{cur}>{label}<span class="caret" aria-hidden="true"></span></a>{tog}<ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    other = 'en' if vi else 'vi'
    alt = alt_path or url('home', other)
    flag_vn = '<svg class="flag" viewBox="0 0 30 20" width="18" height="12" aria-hidden="true" focusable="false"><rect width="30" height="20" fill="#DA251D"/><polygon points="15,3.2 17.05,9.55 23.8,9.55 18.35,13.45 20.4,19.8 15,15.9 9.6,19.8 11.65,13.45 6.2,9.55 12.95,9.55" fill="#FF0"/></svg>'
    flag_us = '<svg class="flag" viewBox="0 0 30 20" width="18" height="12" aria-hidden="true" focusable="false"><rect width="30" height="20" fill="#BF0A30"/><rect y="1.54" width="30" height="1.54" fill="#fff"/><rect y="4.62" width="30" height="1.54" fill="#fff"/><rect y="7.69" width="30" height="1.54" fill="#fff"/><rect y="10.77" width="30" height="1.54" fill="#fff"/><rect y="13.85" width="30" height="1.54" fill="#fff"/><rect y="16.92" width="30" height="1.54" fill="#fff"/><rect width="12" height="10.77" fill="#002868"/></svg>'
    lang_sw = (f'<span class="on" aria-current="true">{flag_vn}<span class="lang-label">VI</span></span><a href="{alt}" hreflang="en" lang="en">{flag_us}<span class="lang-label">EN</span></a>' if vi else f'<a href="{alt}" hreflang="vi" lang="vi">{flag_vn}<span class="lang-label">VI</span></a><span class="on" aria-current="true">{flag_us}<span class="lang-label">EN</span></span>')
    hint = (f'<div class="lang-hint" hidden><div class="wrap"><span>View this site in English?</span><a href="{alt}">English version →</a><button type="button" aria-label="Close">✕</button></div></div>' if vi else
            f'<div class="lang-hint" hidden><div class="wrap"><span>Xem trang bằng tiếng Việt?</span><a href="{alt}">Phiên bản tiếng Việt →</a><button type="button" aria-label="Đóng">✕</button></div></div>')
    return f'''<a class="skip" href="#main">{"Bỏ qua đến nội dung" if vi else "Skip to content"}</a>
{hint}
<div class="topbar"><div class="wrap"><span class="tb-note">{"Đăng ký hoạt động tại Georgia · Hỗ trợ trên toàn nước Mỹ" if vi else "Registered in Georgia · Nationwide support"}</span>
<a class="tel" href="tel:{C["office_tel"]}">{icon("phone")} Office {C["office"]}</a>
<a href="{C["wa_link_office"]}" target="_blank" rel="noopener">{icon("wa")} WhatsApp</a>
<a href="{C["zalo_link"]}" target="_blank" rel="noopener" data-copy="{C["msg1"]}" data-copy-msg="{"Đã sao chép số Zalo " if vi else "Zalo number copied: "}{C["msg1"]}">{icon("zalo")} Zalo</a>
<a href="mailto:{C["email"]}">{icon("mail")} {C["email"]}</a>
<div class="lang lang-top" role="group" aria-label="Language">{lang_sw}</div></div></div>
<header class="site-header"><div class="wrap">
<a class="brand" href="{url("home", lang)}" aria-label="{brand_alt()}">{brand_logo()}</a>
<nav class="nav" id="nav" aria-label="{"Điều hướng chính" if vi else "Main navigation"}"><ul>{"".join(items)}</ul></nav>
<div class="lang lang-m" role="group" aria-label="Language">{lang_sw}</div>
<a class="btn btn-primary hdr-cta" href="{cta_href(lang)}">{cta_label(lang)}</a>
<button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span><span></span><span></span></button>
</div></header>'''

def _foot_col(title, links):
    return f'<div><h3>{e(title)}</h3><ul>' + ''.join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in links) + '</ul></div>'

def footer(lang):
    vi = lang == 'vi'
    info = [
        (url('about', lang), T(lang, 'Giới thiệu', 'About us')),
        (url('qa', lang), T(lang, 'Hỏi đáp', 'Q&A')),
        (url('reviews', lang), T(lang, 'Đánh giá', 'Reviews')),
        (NEWS_BASE[lang], T(lang, 'Tin tức', 'News')),
        (url('contact', lang), T(lang, 'Liên hệ', 'Contact')),
        (url('forms', lang), T(lang, 'Biểu mẫu hồ sơ', 'Forms')),
    ]
    fam = []
    for pid, label in SUB[lang]['family']:
        if lang in PAGES.get(pid, {}):
            fam.append((url(pid, lang), label))
    stu = []
    for pid, label in SUB[lang]['student']:
        if lang in PAGES.get(pid, {}):
            stu.append((url(pid, lang), label))
    progs = [(url('programs', lang), T(lang, 'Tất cả chương trình học', 'All programs'))] + [(url(pid, lang), label) for pid, label in SUB[lang]['programs'] if lang in PAGES.get(pid, {})]
    thanks = T(lang, 'Cảm ơn bạn đã đăng ký bản tin Du Học Cùng Con.', 'Thank you for subscribing to the Du Hoc Cung Con newsletter.')
    nl_title = T(lang, 'Nhận bản tin Du Học Cùng Con', 'Get the Du Hoc Cung Con newsletter')
    nl_btn = T(lang, 'Đăng ký', 'Subscribe')
    newsletter = f'''<div class="newsletter">
<h3>{e(nl_title)}</h3>
<form class="newsletter-form" action="https://formsubmit.co/info@duhoccungcon.com" method="POST" data-thanks="{e(thanks)}">
<input type="hidden" name="_subject" value="Newsletter signup">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_template" value="table">
<div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
<label class="visually-hidden" for="nl-email-{lang}">Email</label>
<input id="nl-email-{lang}" type="email" name="email" required placeholder="Email" autocomplete="email">
<button class="btn btn-primary" type="submit" data-sending="{e(T(lang, 'Đang gửi…', 'Sending…'))}" data-label="{e(nl_btn)}">{e(nl_btn)}</button>
</form></div>'''
    mid = 'SMS / Zalo / Viber / WhatsApp'
    band = f'''<div class="foot-band">
<a class="foot-badge" href="{url("home", lang)}" aria-label="{brand_alt()}">{brand_logo(lazy=True)}</a>
<div class="foot-band-info">
<div>{icon("building")}<span>{C["addr1"]}<br>{C["addr2"]}</span></div>
<div>{icon("phone")}<span>Office {office_link()}<br>
<span class="msg-line">{icon("sms")} {icon("zalo")} {icon("viber")} {icon("wa")} {mid}:
<a class="tel" href="tel:{C["msg1_tel"]}">{C["msg1"]}</a> · <a class="tel" href="tel:{C["msg2_tel"]}">{C["msg2"]}</a></span></span></div>
</div>
<div class="foot-social">
<a href="{C["fb"]}" target="_blank" rel="noopener" aria-label="Facebook">{icon("fb")}</a>
<a href="{C["messenger"]}" target="_blank" rel="noopener" aria-label="Messenger">{icon("messenger")}</a>
</div></div>'''
    legal = f'''<div class="legal-block">
<p class="disclaimer">{DISCLAIMER[lang]}</p>
<p class="disclaimer compliance">{COMPLIANCE[lang]}</p>
<p><strong>{e(C["company"])}</strong> — {T(lang, "đăng ký hoạt động tại Georgia (hỗ trợ trên toàn nước Mỹ)", "Registered in Georgia, serving clients nationwide")}. Email: <a href="mailto:{C["email"]}">{C["email"]}</a>. Office: {office_link("tel")}.</p>
</div>'''
    return f'''<footer class="site-footer">
<div class="wrap">{band}
<div class="foot-main">
<p class="foot-tagline">{T(lang, "Đồng hành hôm nay – Kiến tạo tương lai", "Together today – Building tomorrow")}</p>
<div class="foot-cols">
{_foot_col(T(lang, "Thông tin", "Information"), info)}
{_foot_col(T(lang, "Chương trình học", "Programs"), progs)}
{_foot_col(T(lang, "Hỗ trợ du học sinh", "Student services"), stu)}
{_foot_col(T(lang, "Bảo lãnh & Thẻ xanh", "Sponsorship & Green Card"), fam)}
{newsletter}
</div>
{legal}
</div></div>
<div class="foot-bottom"><div class="wrap">
<span>© 2021–2026 {e(C["company"])}. {T(lang, "Bảo lưu mọi quyền.", "All rights reserved.")}</span>
<span><a href="{url("privacy", lang)}">{T(lang, "Chính sách bảo mật", "Privacy Policy")}</a> · <a href="{url("terms", lang)}">{T(lang, "Điều khoản sử dụng", "Terms of Use")}</a></span>
</div></div>
</footer>
{dock_html(lang)}'''

def org_jsonld():
    d = {
        '@context': 'https://schema.org',
        '@type': ['ProfessionalService', 'LocalBusiness'],
        'name': C['brand'],
        'legalName': C['company'],
        'alternateName': ['Du Học Cùng Con', 'Du Hoc Cung Con', 'PN Immigration & Education Services'],
        'url': BASE_URL + '/',
        'logo': logo_jsonld(),
        'image': BASE_URL + '/assets/img/logo.webp',
        'telephone': C['office_tel'],
        'email': C['email'],
        'address': {'@type': 'PostalAddress', 'streetAddress': C['addr1'], 'addressLocality': 'Atlanta', 'addressRegion': 'GA', 'postalCode': '30350', 'addressCountry': 'US'},
        'areaServed': {'@type': 'Country', 'name': 'United States'},
        'knowsLanguage': ['vi', 'en'],
        'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'customer service', 'telephone': C['office_tel'], 'email': C['email'], 'areaServed': 'US', 'availableLanguage': ['Vietnamese', 'English']}],
        'sameAs': [C['fb']],
        'description': 'Immigration document preparation and F-1 international student support. Registered in Georgia, serving clients nationwide.',
    }
    d['@id'] = BASE_URL + '/#organization'
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'

def website_jsonld(lang):
    d = {'@context': 'https://schema.org', '@type': 'WebSite', '@id': BASE_URL + '/#website', 'url': BASE_URL + url('home', lang),
         'name': 'Du Học Cùng Con', 'alternateName': C['brand'], 'inLanguage': lang, 'publisher': {'@id': BASE_URL + '/#organization'}}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'

def breadcrumb_jsonld(body, path):
    m = re.search(r'<nav class="crumbs"[^>]*>(.*?)</nav>', body, flags=re.S)
    if not m:
        return ''
    items = []
    for part in m.group(1).split(' > '):
        a = re.match(r'\s*<a href="([^"]+)">(.*?)</a>\s*$', part, flags=re.S)
        if a:
            u, name = a.group(1), a.group(2)
        else:
            u, name = path, part
        name = H.unescape(re.sub(r'<[^>]+>', '', name)).strip()
        if name in ('TRANG CHỦ', 'HOME'):
            name = 'Trang chủ' if name == 'TRANG CHỦ' else 'Home'
        items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': name, 'item': BASE_URL + u})
    if len(items) < 2:
        return ''
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}, ensure_ascii=False) + '</script>'

PAGES_OUT = []   # (path, lang, alt_path, noindex)
PAGE_META = {}
TITLE_OVERRIDES = {  # SEO: keep <title> around 60 characters (WB-4)
    '/bao-lanh-than-nhan/': 'Bảo lãnh thân nhân tại Mỹ: I-130, I-485, N-400 | Du Học Cùng Con',
    '/chuong-trinh-hoc/': 'Chương trình học tại Mỹ: ESL, đại học | Du Học Cùng Con',
    '/don-i-130/': 'Đơn I-130 bảo lãnh người thân | Du Học Cùng Con',
    '/chuyen-truong-f1/': 'Chuyển trường F-1 tại Mỹ (SEVIS) | Du Học Cùng Con',
    '/giay-phep-lam-viec-kho-khan-tai-chinh/': 'Giấy phép làm việc khó khăn tài chính F-1 | Du Học Cùng Con',
    '/gioi-thieu/': 'Giới thiệu Du Học Cùng Con | PN Immigration & Education Services',
    '/the-english-island/': 'The English Island Georgia: tuyển sinh ESL | Du Học Cùng Con',
    '/dich-vu/': 'Dịch vụ hồ sơ di trú & hỗ trợ Du Học Sinh | Du Học Cùng Con',
    '/en/n-400/': 'Naturalization (Form N-400) Preparation | Du Hoc Cung Con',
    '/en/economic-hardship-work-permit/': 'F-1 Economic Hardship Work Permit (I-765) | Du Hoc Cung Con',
    '/en/about/': 'About Du Hoc Cung Con | PN Immigration & Education Services',
    '/en/i-94-extension/': 'I-94 Extension (Form I-539) | Du Hoc Cung Con',
    '/en/i-130/': 'Form I-130 Petition Preparation | Du Hoc Cung Con',
    '/en/document-translation/': 'Document Translation for USCIS & Schools | Du Hoc Cung Con',
    '/en/the-english-island/': 'The English Island, Atlanta & Norcross GA | Du Hoc Cung Con',
    '/en/family-sponsorship/': 'Family Sponsorship: I-130, I-485, N-400 | Du Hoc Cung Con',
    '/en/student-services/': 'International Student Support in the U.S. | Du Hoc Cung Con',
}

def _seo_title(path, title):
    if path in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[path]
    for suf in (' | Du Học Cùng Con', ' | Du Hoc Cung Con'):
        if len(title) > 65 and title.endswith(suf):
            return title[:-len(suf)]
    return title

def _seo_desc(desc, n=160):
    desc = re.sub(r'\s+', ' ', H.unescape(desc or '')).strip()
    if len(desc) <= n:
        return desc
    cut = desc[:n - 1].rsplit(' ', 1)[0].rstrip(',;:–—-')
    return cut + '…'

def render(path, lang, page, alt_path=None, section=None, extra_head=''):
    title, desc = _seo_title(path, page['title']), _seo_desc(page.get('desc') or '')
    h1m = re.search(r'<h1[^>]*>(.*?)</h1>', page['body'], flags=re.S)
    alt_fallback = H.unescape(re.sub(r'<[^>]+>', '', h1m.group(1))).strip() if h1m else title
    page = dict(page, body=page['body'].replace(' alt=""', f' alt="{e(alt_fallback)}"'))
    og_url, og_w, og_h, og_mime, og_alt = og_spec(page.get('og'))
    alts = ''
    if alt_path:
        v, en = (path, alt_path) if lang == 'vi' else (alt_path, path)
        alts = f'<link rel="alternate" hreflang="vi" href="{BASE_URL}{v}"><link rel="alternate" hreflang="en" href="{BASE_URL}{en}"><link rel="alternate" hreflang="x-default" href="{BASE_URL}{v}">'
    else:
        alts = f'<link rel="alternate" hreflang="{lang}" href="{BASE_URL}{path}"><link rel="alternate" hreflang="x-default" href="{BASE_URL}{path}">'
    noindex = True if NOINDEX_ALL else page.get('noindex')
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex else ''
    extra = extra_head + (page.get('ld') or '') + breadcrumb_jsonld(page['body'], path)
    doc = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{BASE_URL}{path}">{alts}
<meta property="og:type" content="{page.get("og_type", "website")}"><meta property="og:site_name" content="Du Học Cùng Con"><meta property="og:locale" content="{"vi_VN" if lang == "vi" else "en_US"}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{BASE_URL}{path}"><meta property="og:image" content="{og_url}">
<meta property="og:image:secure_url" content="{og_url}">
<meta property="og:image:type" content="{og_mime}"><meta property="og:image:width" content="{og_w}"><meta property="og:image:height" content="{og_h}">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{og_url}"><meta name="twitter:image:alt" content="{e(og_alt)}"><meta name="theme-color" content="#002868">
<link rel="icon" href="{root_asset("favicon.ico")}" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{root_asset("assets/favicon-32.png")}"><link rel="apple-touch-icon" href="{root_asset("assets/apple-touch-icon.png")}">
<link rel="preload" href="/assets/fonts/bvp-400-{"vietnamese" if lang == "vi" else "latin"}.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="/assets/css/site.css?v={CSS_V}">{extra}
<script src="/assets/js/site.js?v={JS_V}" defer></script></head>
<body id="top">{header(lang, path, alt_path, section)}
<main id="main">{page["body"]}</main>
{footer(lang)}</body></html>'''
    out = OUT / path.lstrip('/') / 'index.html' if path.endswith('/') else OUT / path.lstrip('/')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(prefix_html(doc))
    PAGES_OUT.append((path, lang, alt_path, noindex))
    PAGE_META[path] = {'title': title, 'desc': desc, 'lang': lang, 'lastmod': page.get('lastmod')}

# ------------------------------------------------------------------ rich text / articles / news
def _rewrite_copy(body):
    """Sitewide wording and contact fixes applied to ported/article HTML."""
    # Longer phrases first
    reps = [
        ('dịch vụ du học sinh', 'dịch vụ hỗ trợ Du Học Sinh tại Mỹ'),
        ('Dịch vụ du học sinh', 'Dịch vụ hỗ trợ Du Học Sinh tại Mỹ'),
        ('dịch vụ du học', 'dịch vụ hỗ trợ Du Học Sinh tại Mỹ'),
        ('Dịch vụ du học', 'Dịch vụ hỗ trợ Du Học Sinh tại Mỹ'),
        ('study abroad services', 'support services for international students in the U.S.'),
        ('Study abroad services', 'Support services for international students in the U.S.'),
        ('Đặt lịch tư vấn', 'Đặt lịch hẹn'),
        ('đặt lịch tư vấn', 'đặt lịch hẹn'),
        ('Book a consultation', 'Book an appointment'),
        ('book a consultation', 'book an appointment'),
        ('Liên hệ tư vấn miễn phí', 'Liên hệ đặt lịch hẹn'),
        ('liên hệ tư vấn miễn phí', 'liên hệ đặt lịch hẹn'),
        ('Hotline', 'Office'),
        ('hotline', 'Office'),
        # WB-18: remove "tư vấn" from article copy (our own service wording)
        ('Tư vấn duy trì visa đúng luật', 'Hỗ trợ duy trì visa đúng luật'),
        ('Tư vấn lộ trình phù hợp', 'Hỗ trợ lộ trình phù hợp'),
        ('đội ngũ tư vấn phải bắt đầu', 'đội ngũ hỗ trợ phải bắt đầu'),
        ('bạn nên tìm <strong>đơn vị tư vấn du học chuyên môn</strong> để được hỗ trợ đúng cách', 'bạn nên tìm <strong>đơn vị hỗ trợ du học có chuyên môn</strong> để được hỗ trợ đúng cách'),
        ('để được tư vấn và đánh giá trường hợp cụ thể', 'để được hỗ trợ và xem xét trường hợp cụ thể'),
        ('phụ huynh cần được tư vấn cụ thể để xây dựng lộ trình phù hợp', 'phụ huynh cần được hỗ trợ cụ thể để xây dựng lộ trình phù hợp'),
        ('để được tư vấn chi tiế</p>', 'để được hỗ trợ chi tiết</p>'),
        ('<p>Tư vấn chọn ngành, chọn trường phù hợp tại bang Georgia.</p>', '<p>Hỗ trợ chọn ngành, chọn trường phù hợp tại bang Georgia.</p>'),
        ('Đăng ký rà soát hồ sơ &amp; tư vấn dịch vụ:', 'Đăng ký rà soát hồ sơ &amp; hỗ trợ dịch vụ:'),
        ('Theo kinh nghiệm tư vấn của PN:', 'Theo kinh nghiệm hỗ trợ của PN:'),
        ('<p>Tư vấn duy trì visa đúng luật &amp; bền vững</p>', '<p>Hỗ trợ duy trì visa đúng luật &amp; bền vững</p>'),
        ('<em>Tư vấn 1–1 theo từng hồ sơ cụ thể</em>', '<em>Hỗ trợ 1–1 theo từng hồ sơ cụ thể</em>'),
        ('để nhận tư vấn lộ trình chi tiết và hướng dẫn làm hồ sơ nhận học bổng', 'để được hỗ trợ xây dựng lộ trình chi tiết và hướng dẫn làm hồ sơ nhận học bổng'),
        ('được đội ngũ của chúng tôi tư vấn, hướng dẫn chi tiết từng bước', 'được đội ngũ của chúng tôi hỗ trợ, hướng dẫn chi tiết từng bước'),
        ('📩 Đăng ký tư vấn ngay', '📩 Đăng ký đặt lịch hẹn ngay'),
        ('<p>Tư vấn lộ trình phù hợp</p>', '<p>Hỗ trợ lộ trình phù hợp</p>'),
        ('cùng quy trình tư vấn – hồ sơ du học chuyên nghiệp', 'cùng quy trình hỗ trợ hồ sơ du học chuyên nghiệp'),
        ('để được tư vấn chi tiết về chương trình học', 'để được hỗ trợ chi tiết về chương trình học'),
        ('trong việc tư vấn tuyển sinh, xét duyệt hồ sơ', 'trong việc hỗ trợ tuyển sinh, xét duyệt hồ sơ'),
        ('Thông tin liên hệ tư vấn dịch vụ sinh viên:', 'Thông tin liên hệ hỗ trợ dịch vụ sinh viên:'),
        ('cần được tư vấn giải pháp tối ưu', 'cần được hỗ trợ tìm giải pháp tối ưu'),
        ('trung thực và được tư vấn bài bản', 'trung thực và được hướng dẫn bài bản'),
    ]
    for a, b in reps:
        body = body.replace(a, b)
    # Office number replacements (do not touch TEI campus numbers 678-324 / 404-973)
    phone_pats = [
        (r'\+1\s*\(678\)\s*696[-\s]*6868', '+1 (470) 760-6398'),
        (r'\(678\)\s*696[-\s]*6868', '(470) 760-6398'),
        (r'678[-\s]*696[-\s]*6868', '470-760-6398'),
        (r'tel:\+?1?6786966868', 'tel:+14707606398'),
        (r'16786966868', '14707606398'),
        # Former office number (replaced Dec 2026)
        (r'\+1\s*\(470\)\s*915[-\s]*1674', '+1 (470) 760-6398'),
        (r'\(470\)\s*915[-\s]*1674', '(470) 760-6398'),
        (r'470[-\s]*915[-\s]*1674', '470-760-6398'),
        (r'tel:\+?1?4709151674', 'tel:+14707606398'),
        (r'14709151674', '14707606398'),
    ]
    for pat, repl in phone_pats:
        body = re.sub(pat, repl, body)
    # Vietnam phone — remove in chrome; in articles replace with office (item 9)
    vn_pats = [
        r'\+84\s*938[-\s]*553[-\s]*499',
        r'\(84\)\s*938[-\s]*553[-\s]*499',
        r'84\s*938[-\s]*553[-\s]*499',
        r'0\s*938[-\s]*553[-\s]*499',
        r'0938[-\s]*553[-\s]*499',
        r'84938553499',
    ]
    for pat in vn_pats:
        body = re.sub(pat, '+1 (470) 760-6398', body)
    body = body.replace('cần thời thêm thời gian', 'cần thêm thời gian')
    body = re.sub(r'\bP2P\b', 'Du Học Cùng Con', body)
    # Brand: bare company name in running copy -> Du Học Cùng Con (keep LLC in legal phrases)
    body = re.sub(r'PN Immigration &amp; Education Services(?! LLC)', 'Du Học Cùng Con', body)
    body = re.sub(r'PN Immigration & Education Services(?! LLC)', 'Du Học Cùng Con', body)
    body = re.sub(r'để được tư vấn miễn phí!?', 'để được hướng dẫn', body)
    return body

def fig(iid, caption=None):
    if iid not in IMAGES: return ''
    portrait = IMAGES[iid]['h'] > IMAGES[iid]['w'] * 1.2  # tall screenshots: keep readable width on desktop
    if portrait:
        return f'<figure class="pg-fig-portrait">{img(iid, sizes="(min-width: 600px) 560px, 100vw")}</figure>'
    return f'<figure>{img(iid, sizes="(min-width: 820px) 780px, 100vw")}</figure>'
def gallery(ids):
    return '<div class="gallery">' + ''.join(img(i, sizes="(min-width: 700px) 260px, 50vw") for i in ids if i in IMAGES) + '</div>'
def _promote(m):
    inner = m.group(1).strip()
    txt = re.sub(r'</?strong>', '', inner)
    if '<' in txt or len(txt) < 6: return m.group(0)
    up = sum(c.isupper() for c in txt) / max(1, sum(c.isalpha() for c in txt))
    limit = 130 if up > .7 else 90
    if re.search(r'@|\+1|\+84|LLC|Office|Hotline|WhatsApp|Zalo|Email|^\d{3,}|GA \d{5}', txt): return m.group(0)
    if len(txt) > limit or txt[-1] in '.,;:!?…"”)' or txt[0] in '✅👉•-–*' : return m.group(0)
    return f'<h3>{txt}</h3>'
def rich(body):
    body = re.sub(r'<p>((?:(?!</p>).){1,200})</p>', _promote, body)
    body = re.sub(r'\[\[IMG:([^\]]+)\]\]', lambda m: fig(m.group(1)), body)
    body = re.sub(r'\[\[GALLERY:([^\]]+)\]\]', lambda m: gallery(m.group(1).split(',')), body)
    body = re.sub(r'\(currently around <strong>\$370 \+ \$85 biometrics fee</strong>\)', '(see the current USCIS fee schedule at <a href="https://www.uscis.gov/forms/filing-fees" target="_blank" rel="noopener">uscis.gov</a>)', body)
    body = body.replace('uscis.gov/fees)', '<a href="https://www.uscis.gov/forms/filing-fees" target="_blank" rel="noopener">uscis.gov</a>)')
    body = _rewrite_copy(body)
    return body
def video_links(vids, lang):
    out = []
    for v in vids:
        m = re.search(r'youtube\.com/embed/([\w-]+)', v)
        u = f'https://www.youtube.com/watch?v={m.group(1)}' if m else v
        if not u.startswith('http'): continue
        out.append(f'<a class="btn btn-outline" href="{e(u)}" target="_blank" rel="noopener">▶ {"Xem video" if lang == "vi" else "Watch video"} ↗</a>')
    return f'<div class="video-links">{"".join(out)}</div>' if out else ''

PORTED_META = {
 ('parents', 'vi'): ('Bảo lãnh cha mẹ đi Mỹ (diện IR-5)', 'Thông tin về hồ sơ bảo lãnh cha mẹ (IR-5) cho công dân Mỹ từ 21 tuổi: quy trình, giấy tờ cần chuẩn bị và cách Du Học Cùng Con hỗ trợ.'),
 ('siblings', 'vi'): ('Bảo lãnh anh chị em định cư Mỹ (diện F4)', 'Thông tin về hồ sơ bảo lãnh anh chị em ruột (F4) và gia đình đi kèm: quy trình, giấy tờ và cách Du Học Cùng Con hỗ trợ.'),
 ('marriage', 'vi'): ('Bảo lãnh vợ chồng, hôn phu/hôn thê', 'Thông tin về hồ sơ bảo lãnh kết hôn và hôn phu/hôn thê (K-1): các diện, quy trình và cách Du Học Cùng Con hỗ trợ.'),
 ('n400', 'vi'): ('Thi quốc tịch Mỹ và đơn N-400', 'Quy trình thi quốc tịch Mỹ, cách điền đơn N-400 và các câu hỏi thường gặp.'),
 ('i94', 'vi'): ('Gia hạn I-94: cách gia hạn lưu trú ở Mỹ', 'Thông tin về gia hạn I-94 và những điều cần biết để duy trì thời gian lưu trú hợp pháp tại Mỹ.'),
 ('translation', 'vi'): ('Dịch thuật giấy tờ sang tiếng Anh', 'Dịch thuật giấy tờ sang tiếng Anh theo yêu cầu của sở di trú Mỹ (USCIS) và hệ thống trường học tại Mỹ.'),
 ('withchild', 'vi'): ('Du học cùng con tại Mỹ', 'Chương trình du học cùng con: phụ huynh và con cùng sang Mỹ học tập, các lựa chọn trường và hỗ trợ của Du Học Cùng Con.'),
 ('records', 'vi'): ('Trích lục hồ sơ di trú Mỹ (FOIA)', 'Trích lục hồ sơ di trú Mỹ: kiểm tra lịch sử nộp đơn, minh bạch và phòng tránh lừa đảo di trú.'),
 ('records', 'en'): ('U.S. immigration record retrieval (FOIA)', 'Request a copy of your U.S. immigration file to verify your filing history, stay transparent, and protect against immigration fraud.'),
 ('reinstatement', 'vi'): ('Khôi phục tình trạng F-1 (Reinstatement)', 'Khôi phục tình trạng F-1 cho du học sinh tại Mỹ bị chấm dứt SEVIS: điều kiện, hồ sơ I-539 và quy trình.'),
 ('reinstatement', 'en'): ('F-1 status reinstatement', 'F-1 reinstatement for students in the U.S. whose SEVIS record was terminated: eligibility, Form I-539 packet, and process.'),
 ('i130', 'en'): ('Petition for Alien Relative (Form I-130)', 'Form I-130 petitions by U.S. citizens and permanent residents for a spouse, parents or children.'),
}

def _service_faq(pid, lang):
    from faqs import FAQS
    items = FAQS(lang).get(pid) or []
    return items

def ported_page(pid, lang):
    d = json.load(open(SRC / f'content/ported/{pid}--{lang}.json'))
    title, desc = PORTED_META[(pid, lang)]
    vi = lang == 'vi'
    parent = 'family' if pid in FAMILY_IDS else 'student'
    crumbs = [(T(lang, 'Bảo lãnh thân nhân', 'Family sponsorship') if parent == 'family' else T(lang, 'Hỗ trợ du học sinh', 'Student services'), url(parent, lang)), (title, None)]
    body = hero(lang, title, '', crumbs)
    html_body = rich(d['body'])
    faqs = _service_faq(pid, lang)
    faq_html = sec(faq_block(lang, faqs), narrow=True) if faqs else ''
    body += sec(geo_p(lang) + f'<div class="prose">{html_body}</div>{video_links(d["videos"], lang)}', narrow=True)
    body += faq_html
    body += cta_band(lang)
    ld = faq_ld(faqs)
    return {'title': f'{title} | {"Du Học Cùng Con" if vi else "Du Hoc Cung Con"}', 'desc': desc, 'body': body, 'ld': ld}

def _article_key(ent):
    return ent.get('vi') or ent.get('en')

def load_articles():
    idx = json.load(open(SRC / 'content/articles/_index.json'))
    arts = {'vi': [], 'en': []}
    for ent in idx:
        key = _article_key(ent)
        cat = ARTICLE_CATS.get(key) or ARTICLE_CATS.get(ent.get('en') or '') or ent.get('cat') or 'student'
        for lang in ('vi', 'en'):
            s = ent[lang]
            if not s: continue
            d = json.load(open(SRC / f'content/articles/{lang}--{s}.json'))
            other = 'en' if lang == 'vi' else 'vi'
            d['alt'] = NEWS_BASE[other] + ent[other] + '/' if ent[other] else None
            d['url'] = NEWS_BASE[lang] + s + '/'
            d['cat'] = cat
            d['key'] = key
            d['vi_slug'] = ent.get('vi')
            d['en_slug'] = ent.get('en')
            arts[lang].append(d)
    for lang in arts: arts[lang].sort(key=lambda a: a['date'] or '0000', reverse=True)
    return arts

def fmt_date(dt, lang):
    if not dt: return ''
    y, m, d = dt.split('-')
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return f'{int(d):02d}/{m}/{y}' if lang == 'vi' else f'{months[int(m) - 1]} {int(d)}, {y}'

def _cat_label(cat, lang):
    info = NEWS_CATS.get(cat)
    if not info:
        return cat
    return info[lang]

def _cat_url(cat, lang):
    return PAGES[NEWS_CATS[cat]['id']][lang]

def _excerpt(text, n=150):
    text = (text or '').strip()
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(' ', 1)[0]
    return cut + '…'

def post_card(a, lang, pinned=False):
    cat = _cat_label(a['cat'], lang)
    badge = f'<span class="pin-badge">{icon("ghim")}<span>{T(lang, "Nổi bật", "Featured")}</span></span>' if pinned else ''
    if a.get('cover') and a['cover'] in IMAGES:
        sq = ' is-contain' if IMAGES[a['cover']].get('contain') else ''
        th = f'<div class="thumb{sq}">{badge}{img(a["cover"], sizes="(min-width: 1000px) 360px, (min-width: 700px) 50vw, 100vw")}</div>'
    else:
        th = f'<div class="thumb type">{badge}<span>{e(cat)}</span></div>'
    return f'''<a class="post" href="{a["url"]}" data-cat="{a["cat"]}">{th}<div class="body"><span class="cat">{e(cat)}</span><h3>{e(a["title"])}</h3><p>{e(_excerpt(a.get("description") or ""))}</p><div class="meta"><span>{fmt_date(a["date"], lang)}</span></div></div></a>'''

FEATURED_NEWS_FALLBACK = 6

def load_featured_news():
    path = SRC / 'content/featured-news.json'
    if not path.exists():
        return {'vi': [], 'en': []}
    try:
        data = json.load(open(path))
    except Exception:
        return {'vi': [], 'en': []}
    if not isinstance(data, dict):
        return {'vi': [], 'en': []}
    return data

def featured_articles(lang, arts):
    """Return pinned articles for the news index.

    If featured-news.json lists slugs for this language, show exactly those
    (valid slugs only, in listed order) — no padding. If the list is empty
    or missing, fall back to the newest FEATURED_NEWS_FALLBACK articles so
    the section is not blank before pins are chosen.
    """
    pins = load_featured_news().get(lang) or []
    if not isinstance(pins, list):
        pins = []
    by_slug = {}
    for a in arts[lang]:
        for key in (a.get('slug'), a.get('vi_slug'), a.get('en_slug')):
            if key:
                by_slug.setdefault(key, a)
    selected, seen = [], set()
    for slug in pins:
        if not isinstance(slug, str) or not slug.strip():
            continue
        a = by_slug.get(slug.strip())
        if a and a['url'] not in seen:
            selected.append(a)
            seen.add(a['url'])
    if not pins:
        for a in arts[lang]:
            if a['url'] in seen:
                continue
            selected.append(a)
            seen.add(a['url'])
            if len(selected) >= FEATURED_NEWS_FALLBACK:
                break
    return selected

def featured_news_html(lang, arts):
    items = featured_articles(lang, arts)
    if not items:
        return ''
    vi = lang == 'vi'
    h = 'Tin tức nổi bật' if vi else 'Featured news'
    hid = 'tin-tuc-noi-bat' if vi else 'featured-news'
    cards = ''.join(post_card(a, lang, pinned=True) for a in items)
    return (f'<section class="section featured-news" aria-labelledby="{hid}">'
            f'<div class="wrap"><h2 id="{hid}">{e(h)}</h2>'
            f'<div class="fn-grid" data-count="{len(items)}">{cards}</div></div></section>')

def _article_service_pid(a):
    for key in (a.get('vi_slug'), a.get('key'), a.get('en_slug'), a.get('slug')):
        if key and key in ARTICLE_SERVICE:
            return ARTICLE_SERVICE[key]
    cat = a.get('cat')
    if cat == 'family' or cat == 'success' and False:
        return 'family'
    if cat == 'schools':
        return 'partners'
    if cat == 'success':
        # default: family unless it looks student-related — mapping should have caught featured ones
        return 'family'
    return 'student'

def case_card(a, lang, summary=None):
    cat = _cat_label(a['cat'], lang)
    summary = summary or _excerpt(a.get('description') or '', 110)
    if a.get('cover') and a['cover'] in IMAGES:
        media = img(a['cover'], sizes='(min-width: 1100px) 280px, (min-width: 640px) 45vw, 100vw')
        if IMAGES[a['cover']].get('contain'):
            media = f'<span class="case-media-contain">{media}</span>'
    else:
        media = f'<span class="thumb type" style="display:flex;align-items:center;justify-content:center;height:100%">{e(cat)}</span>'
    hover = T(lang, 'Đọc câu chuyện →', 'Read the story →')
    more = T(lang, 'Xem hồ sơ →', 'View case →')
    return f'''<a class="case-card reveal" href="{a["url"]}">
<div class="case-media">{media}<span class="case-hover"><span>{e(hover)}</span><span class="arrow">→</span></span></div>
<div class="case-body"><span class="cat">{e(cat)}</span><h3>{e(a["title"])}</h3><p>{e(summary)}</p><span class="more">{e(more)}</span></div>
</a>'''

def featured_cases_html(lang, arts):
    cards = []
    by_slug = {a.get('vi_slug') or a.get('slug'): a for a in arts[lang]}
    # also index en slugs
    for a in arts[lang]:
        if a.get('en_slug'):
            by_slug.setdefault(a['en_slug'], a)
        by_slug.setdefault(a.get('slug'), a)
    for slug in FEATURED_CASES:
        a = by_slug.get(slug)
        if not a:
            continue
        summ = (FEATURED_SUMMARIES.get(slug) or {}).get(lang)
        cards.append(case_card(a, lang, summ))
    if not cards:
        return ''
    title = T(lang, 'Hồ sơ điển hình', 'Featured Cases')
    lead = T(lang, 'Một số hồ sơ đã được cơ quan có thẩm quyền chấp thuận — câu chuyện từ các bài viết của Du Học Cùng Con.',
             'A selection of cases approved by the competent authorities — stories from Du Hoc Cung Con articles.')
    return f'''<section class="section alt has-map"><div class="wrap">
<div class="intro-split"><div>{eyebrow(title)}<h2>{e(title)}</h2></div><p class="lead">{e(lead)}</p></div>
<div class="cases">{''.join(cards)}</div>
</div></section>'''

def article_page(a, lang, arts):
    vi = lang == 'vi'
    cat = _cat_label(a['cat'], lang)
    cat_u = _cat_url(a['cat'], lang) if a['cat'] in NEWS_CATS else NEWS_BASE[lang]
    meta = f'<div class="article-meta"><span>{e(cat)}</span>' + (f'<span>{fmt_date(a["date"], lang)}</span>' if a['date'] else '') + (f'<span>{a["minutes"]} {"phút đọc" if vi else "min read"}</span>' if a.get('minutes') else '') + '</div>'
    body = hero(lang, a['title'], '', [('Tin tức' if vi else 'News', NEWS_BASE[lang]), (cat, cat_u)]).replace('</h1>', '</h1>' + meta, 1)
    cc = a.get('cover_credit') or {}
    credit = (f'<figcaption class="credit"><a href="{e(cc["url"])}" target="_blank" rel="noopener nofollow">{e(cc["text"])}</a></figcaption>' if cc.get('url') else f'<figcaption class="credit">{e(cc["text"])}</figcaption>') if cc.get('text') else ''
    sq = ' is-square' if a.get('cover') in IMAGES and IMAGES[a['cover']].get('contain') else ''
    cover = f'<div class="wrap"><figure class="article-cover{sq}">{img(a["cover"], sizes="(min-width: 900px) 900px, 100vw", eager=True)}{credit}</figure></div>' if a.get('cover') and a['cover'] in IMAGES else ''
    related = [x for x in arts[lang] if x['cat'] == a['cat'] and x['url'] != a['url']][:3]
    rel = f'<section class="section alt"><div class="wrap"><h2>{"Bài viết liên quan" if vi else "Related articles"}</h2><div class="posts">{"".join(post_card(x, lang) for x in related)}</div></div></section>' if related else ''
    spid = _article_service_pid(a)
    # withchild is VI-only; fall back on EN
    if lang not in PAGES.get(spid, {}):
        spid = 'student' if spid in STUDENT_IDS else 'family'
        if lang not in PAGES.get(spid, {}):
            spid = 'contact'
    svc_label = T(lang, 'Xem dịch vụ phù hợp', 'See the related service')
    cta = f'''<div class="article-cta card">
<p>{T(lang, "Bạn cần hỗ trợ tương tự? Xem trang dịch vụ phù hợp hoặc đặt lịch hẹn với Du Học Cùng Con.", "Need similar support? See the matching service page or book an appointment with Du Hoc Cung Con.")}</p>
<div class="btn-row"><a class="btn btn-outline" href="{url(spid, lang)}">{e(svc_label)} →</a>
<a class="btn btn-primary" href="{cta_href(lang)}">{cta_label(lang)}</a></div></div>'''
    faqs = a.get('faqs') or []
    faq_html = faq_block(lang, faqs) if faqs else ''
    body += cover + sec(f'<article class="prose">{rich(a["body"])}</article>{faq_html}{video_links(a["videos"], lang)}{cta}<p><a href="{NEWS_BASE[lang]}">← {"Tất cả bài viết" if vi else "All articles"}</a></p>', narrow=True) + rel + cta_band(lang)
    ld = {'@context': 'https://schema.org', '@type': 'NewsArticle', 'headline': a['title'][:110], 'description': a['description'], 'inLanguage': lang,
          'mainEntityOfPage': {'@type': 'WebPage', '@id': BASE_URL + a['url']}, 'url': BASE_URL + a['url'], 'articleSection': cat,
          'author': {'@type': 'Organization', 'name': 'Du Học Cùng Con', 'legalName': C['company'], 'url': BASE_URL + '/'},
          'publisher': {'@type': 'Organization', 'name': 'Du Học Cùng Con', 'legalName': C['company'], 'url': BASE_URL + '/', 'logo': logo_jsonld()}}
    if a['date']: ld['datePublished'] = a['date']; ld['dateModified'] = a.get('modified') or a['date']
    cover_id = a.get('og') or (a['cover'] if a.get('cover') in IMAGES else None)
    img_url, img_w, img_h, img_mime, _alt = og_spec(cover_id)
    ld['image'] = {'@type': 'ImageObject', 'url': img_url, 'width': img_w, 'height': img_h}
    return {'title': f'{a["title"]} | {"Du Học Cùng Con" if vi else "Du Hoc Cung Con"}', 'desc': a['description'], 'body': body, 'og': cover_id,
            'og_type': 'article', 'lastmod': a.get('modified') or a.get('date'), 'ld': '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + faq_ld(faqs)}

def _news_head(lang, title, lead, crumbs):
    return hero(lang, title, lead, crumbs)

def news_index(lang, arts, cat=None):
    vi = lang == 'vi'
    chips = f'<button type="button" data-cat="all" aria-pressed="{str(cat is None).lower()}">{"Tất cả" if vi else "All"}</button>'
    chips += ''.join(
        f'<button type="button" data-cat="{c}" aria-pressed="{str(cat==c).lower()}">{e(NEWS_CATS[c][lang])}</button>'
        for c in NEWS_CAT_ORDER
    )
    items = [a for a in arts[lang] if cat is None or a['cat'] == cat]
    if cat:
        title = NEWS_CATS[cat][lang]
        lead = T(lang, 'Bài viết thuộc chuyên mục này từ Du Học Cùng Con.', 'Articles in this category from Du Hoc Cung Con.')
        crumbs = [(T(lang, 'Tin tức', 'News'), NEWS_BASE[lang]), (title, None)]
        h1 = title
        page_title = f'{title} | {"Du Học Cùng Con" if vi else "Du Hoc Cung Con"}'
        desc = T(lang, f'Tin tức {title} từ Du Học Cùng Con.', f'{title} news from Du Hoc Cung Con.')
    else:
        h1 = 'Tin tức hỗ trợ du học sinh & di trú Mỹ' if vi else 'U.S. immigration & international student news'
        lead = ('Chào mừng quý phụ huynh và các bạn sinh viên đến với chuyên mục tin tức du học và di trú Mỹ của PN Immigration &amp; Education Services LLC (Du Học Cùng Con). Tại đây, đội ngũ của chúng tôi tại Georgia liên tục tổng hợp và chia sẻ các thông tin cập nhật về quy định dành cho sinh viên quốc tế F-1, thủ tục chuyển trường SEVIS, lịch chiếu khán, kinh nghiệm chuẩn bị hồ sơ hành chính cũng như đời sống học tập thực tế tại Hoa Kỳ.' if vi else 'Welcome, parents and students, to the U.S. study-abroad and immigration news section of PN Immigration &amp; Education Services LLC (Du Hoc Cung Con). Here, our Georgia-based team regularly gathers and shares updates on rules for F-1 international students, SEVIS school transfer procedures, the visa bulletin, tips for preparing administrative paperwork, and real student life in the United States.')
        crumbs = [(T(lang, 'Tin tức', 'News'), None)]
        page_title = 'Tin tức hỗ trợ du học sinh & di trú Mỹ | Du Học Cùng Con' if vi else 'U.S. Immigration & International Student News | Du Hoc Cung Con'
        desc = 'Tin tức hỗ trợ du học sinh và di trú Mỹ từ Du Học Cùng Con: chính sách visa, câu chuyện hồ sơ thành công, trường học và bảo lãnh thân nhân.' if vi else 'U.S. immigration and international student news from Du Hoc Cung Con: visa policy updates, real case stories, schools, and family sponsorship.'
    body = _news_head(lang, h1, lead, crumbs)
    if cat:
        body = body.replace('</div></section>', geo_p(lang) + '</div></section>', 1)
    if not cat:
        body += featured_news_html(lang, arts)
    body += sec(f'<div class="chips" role="group" aria-label="{"Lọc theo chủ đề" if vi else "Filter by topic"}">{chips}</div><div class="posts">{"".join(post_card(a, lang) for a in items)}</div>')
    body += cta_band(lang)
    return {'title': page_title, 'desc': desc, 'body': body}

# ------------------------------------------------------------------ redirects
def stub(target, lang):
    href = e(with_base(target))
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{"Đang chuyển hướng…" if lang == "vi" else "Redirecting…"}</title>
<link rel="canonical" href="{BASE_URL}{e(target)}"><meta name="robots" content="noindex, nofollow"><meta http-equiv="refresh" content="0; url={href}">
<script>location.replace("{href}"+location.hash)</script></head><body><p><a href="{href}">{"Trang đã chuyển. Bấm vào đây nếu không tự chuyển." if lang == "vi" else "This page has moved. Click here if you are not redirected."}</a></p></body></html>'''

def htaccess(rows):
    """Apache/LiteSpeed .htaccess for Hostinger public_html (root-path static site)."""
    host = CANONICAL_HOST
    host_re = re.escape(host)
    if host.startswith('www.'):
        apex_re = re.escape(host[4:])
        canon_rules = (
            f'RewriteCond %{{HTTP_HOST}} ^{apex_re}$ [NC]\n'
            f'RewriteRule ^ https://{host}%{{REQUEST_URI}} [L,R=301]\n'
        )
    else:
        canon_rules = (
            f'RewriteCond %{{HTTP_HOST}} ^www\\.{host_re}$ [NC]\n'
            f'RewriteRule ^ https://{host}%{{REQUEST_URI}} [L,R=301]\n'
        )
    redirs = ''.join(
        f'RewriteRule ^{re.escape(a.strip("/"))}/?$ {b} [R=301,L]\n' for a, b in rows
    )
    if LEGACY_FALLBACK:
        redirs += ('# Legacy Website Builder URLs not listed above (old /vi/... slugs): never 404\n'
                   'RewriteCond %{REQUEST_FILENAME} !-f\n'
                   'RewriteCond %{REQUEST_FILENAME} !-d\n'
                   'RewriteRule ^vi/ /tin-tuc/ [R=301,L]\n')
    tpl = (Path(__file__).parent / 'htaccess.tpl').read_text()
    return (tpl.replace('{{HOST}}', host)
               .replace('{{CANON_RULES}}', canon_rules)
               .replace('{{REDIRECTS}}', redirs)
               .replace('{{ROBOTS_HEADER}}', '<IfModule mod_headers.c>\n  Header set X-Robots-Tag "noindex, nofollow"\n</IfModule>\n' if NOINDEX_ALL else ''))

def write_redirects(arts):
    oldmap = json.load(open(SRC / 'content/oldmap.json'))
    for p, v in OLD_PAGES.items():
        if v: oldmap[p] = url(v[0], v[1])
    real = {p for p, *_ in PAGES_OUT}
    rows = []
    for old, new in sorted(oldmap.items()):
        if old in ('', '/') or old + '/' in real or old in real: continue
        lang = 'vi' if not new.startswith('/en/') else 'en'
        rows.append((old, new))
        # Hostinger: do not emit index.html stubs for removed pages — leftover
        # DirectoryIndex files would shadow a .htaccess 301. Preview still gets stubs.
        key = old if old.endswith('/') else old + '/'
        if WRITE_HTACCESS and (HTACCESS_ONLY_ALL or key in HTACCESS_ONLY_REDIRECTS):
            continue
        d = OUT / old.strip('/') ; d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(stub(new, lang))
    if OUT.resolve() == (ROOT / 'docs').resolve():
        rd = ROOT / 'redirects'; rd.mkdir(exist_ok=True)
        (rd / 'redirects.csv').write_text('old_path,new_path\n' + ''.join(f'{a},{b}\n' for a, b in rows))
        (rd / '_redirects').write_text(''.join(f'{a} {b} 301\n{a}/ {b} 301\n' for a, b in rows))
        (rd / 'htaccess.txt').write_text('# Apache 301 map (for hosting that supports .htaccess)\nRewriteEngine On\n' + ''.join(f'RewriteRule ^{re.escape(a.lstrip("/"))}/?$ {b} [R=301,L]\n' for a, b in rows))
    if WRITE_HTACCESS:
        (OUT / '.htaccess').write_text(htaccess(rows))
    return rows

# ------------------------------------------------------------------ llms.txt (GEO)
def write_llms(arts):
    L = lambda pid, lang: BASE_URL + url(pid, lang)
    lines = [
        f'# {C["brand"]}',
        '',
        f'> Du Học Cùng Con ({C["company"]}) is a U.S. company registered in Georgia that provides support services for Vietnamese international students living lawfully in the U.S. (F-1 school transfers, F-1 reinstatement document preparation, economic-hardship work permits, school placement) and family-based immigration document preparation (I-130, I-485, DS-260, N-400). It supports clients across the United States (all 50 states), in Vietnamese and English. It is not a law firm and does not give legal advice; final decisions belong to USCIS, the U.S. Department of State and other U.S. agencies.',
        '',
        'Key facts:',
        f'- Brand: {C["brand"]}',
        f'- Legal name: {C["company"]}',
        f'- Business address: {C["addr1"]}, {C["addr2"]}',
        f'- Office phone: {C["office"]}',
        f'- Messaging (SMS / Zalo / Viber / WhatsApp): {C["msg1"]}, {C["msg2"]}',
        f'- Email: {C["email"]}',
        f'- Facebook: {C["fb"]}',
        '- Service area: across the United States, all 50 U.S. states. Student services only for Vietnamese students already living lawfully in the U.S. (no initial visa applications from abroad).',
        '- Appointments: book an appointment on the contact page.',
        '',
        '## Main pages (Vietnamese)',
    ]
    vi_pages = [('home', 'Trang chủ'), ('about', 'Giới thiệu'), ('student', 'Hỗ trợ du học sinh tại Mỹ'), ('transfer', 'Chuyển trường F-1 (SEVIS)'),
                ('reinstatement', 'Khôi phục tình trạng F-1'), ('hardship', 'Giấy phép làm việc khi khó khăn tài chính'), ('family', 'Bảo lãnh thân nhân (các diện IR, F1–F4, ngày ưu tiên Visa Bulletin)'),
                ('i130', 'Đơn I-130'), ('n400', 'Thi quốc tịch N-400'), ('i94', 'Gia hạn I-94'), ('translation', 'Dịch thuật giấy tờ'), ('qa', 'Hỏi đáp'), ('contact', 'Liên hệ & đặt lịch hẹn'), ('forms', 'Biểu mẫu hồ sơ')]
    en_pages = [('home', 'Home'), ('about', 'About'), ('student', 'Student services in the U.S.'), ('transfer', 'F-1 school transfer (SEVIS)'),
                ('reinstatement', 'F-1 reinstatement'), ('hardship', 'Economic hardship work permit'), ('family', 'Family sponsorship (IR, F1–F4, Visa Bulletin priority dates)'),
                ('i130', 'Form I-130'), ('n400', 'Naturalization N-400'), ('i94', 'I-94 extension'), ('translation', 'Document translation'), ('qa', 'Q&A'), ('contact', 'Contact & book an appointment'), ('forms', 'Intake forms')]
    lines += [f'- [{n}]({L(pid, "vi")})' for pid, n in vi_pages if PAGES.get(pid, {}).get('vi')]
    lines += ['', '## Main pages (English)']
    lines += [f'- [{n}]({L(pid, "en")})' for pid, n in en_pages if PAGES.get(pid, {}).get('en')]
    lines += ['', '## Latest news']
    lines += [f'- [{a["title"]}]({BASE_URL + a["url"]})' for a in arts['vi'][:8]]
    lines += ['', f'Sitemap: {BASE_URL}/sitemap.xml', '']
    (OUT / 'llms.txt').write_text('\n'.join(lines))

# ------------------------------------------------------------------ main
def _section_for(pid):
    if pid in FAMILY_IDS:
        return 'family'
    if pid in STUDENT_IDS:
        return 'student'
    if pid in PROGRAM_IDS:
        return 'programs'
    if pid in CONTACT_IDS:
        return 'contact'
    return pid

def main():
    global CSS_V, JS_V
    print(f'config: BASE_PATH={BASE_PATH!r} BASE_URL={BASE_URL} CANONICAL_HOST={CANONICAL_HOST} WRITE_CNAME={WRITE_CNAME} WRITE_HTACCESS={WRITE_HTACCESS} NOINDEX_ALL={NOINDEX_ALL} OUT={OUT}')
    CSS_V, JS_V = prepare_assets()
    arts = load_articles()
    alt = lambda pid, lang: PAGES[pid].get('en' if lang == 'vi' else 'vi')
    for lang in ('vi', 'en'):
        latest = ''.join(post_card(a, lang) for a in arts[lang][:3])
        featured = featured_cases_html(lang, arts)
        hp = pages_redesign.home(lang, latest, featured)
        render(PAGES['home'][lang], lang, hp, alt('home', lang), 'home', extra_head=org_jsonld() + website_jsonld(lang))
        simple = {'about': pages_main.about, 'services': pages_services.services, 'family': pages_family.family,
                  'i130': pages_family.i130, 'hardship': pages_redesign.hardship, 'programs': pages_redesign.programs, 'qa': pages_redesign.qa, 'n400': pages_family.n400, 'i94': pages_family.i94, 'translation': pages_family.translation,
                  'student': pages_students.student, 'transfer': pages_students.transfer, 'withchild': pages_students.withchild,
                  'tei': pages_students.tei, 'reviews': pages_students.reviews, 'thanks': pages_contact.thanks,
                  'privacy': pages_contact.privacy, 'terms': pages_contact.terms, 'forms': pages_contact.forms, 'partners': pages_students.partners}
        for pid, fn in simple.items():
            page = fn(lang)
            render(PAGES[pid][lang], lang, page, alt(pid, lang), _section_for(pid), extra_head=org_jsonld() if pid == 'about' else '')
        for pid in PROGRAM_PIDS:  # WB-15 program pages
            page = pages_programs_content.PAGE_FNS[pid](lang)
            svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': page['h1'], 'serviceType': page['title'].split(' | ')[0],
                   'url': BASE_URL + PAGES[pid][lang], 'inLanguage': lang, 'areaServed': {'@type': 'Country', 'name': 'United States'},
                   'audience': {'@type': 'EducationalAudience', 'educationalRole': 'student'},
                   'provider': {'@id': BASE_URL + '/#organization'}, 'description': page['desc']}
            render(PAGES[pid][lang], lang, page, alt(pid, lang), 'programs',
                   extra_head=org_jsonld() + '<script type="application/ld+json">' + json.dumps(svc, ensure_ascii=False) + '</script>')
        render(PAGES['contact'][lang], lang, pages_contact.contact(lang, BASE_URL), alt('contact', lang), 'contact', extra_head=org_jsonld())
        render(NEWS_BASE[lang], lang, news_index(lang, arts), NEWS_BASE['en' if lang == 'vi' else 'vi'], 'news')
        for c in NEWS_CAT_ORDER:
            pid = NEWS_CATS[c]['id']
            render(PAGES[pid][lang], lang, news_index(lang, arts, cat=c), alt(pid, lang), 'news')
        for a in arts[lang]:
            p = article_page(a, lang, arts)
            render(a['url'], lang, p, a['alt'], 'news')
    for pid, lang, _ in PORTED:
        other = 'en' if lang == 'vi' else 'vi'
        a2 = PAGES[pid].get(other) if (pid, other) in PORTED_META else None
        render(PAGES[pid][lang], lang, ported_page(pid, lang), a2, _section_for(pid))
    # 404
    p404 = {'title': 'Không tìm thấy trang | Page not found – Du Học Cùng Con', 'desc': '', 'noindex': True,
            'body': hero('vi', 'Không tìm thấy trang', 'Trang bạn tìm có thể đã được chuyển. Page not found — it may have moved.') +
                    sec(f'<div class="btn-row"><a class="btn btn-primary" href="/">Trang chủ</a><a class="btn btn-outline" href="/en/">English home</a><a class="btn btn-outline" href="{NEWS_BASE["vi"]}">Tin tức</a><a class="btn btn-outline" href="{url("contact", "vi")}">Liên hệ</a></div>', narrow=True)}
    render('/404.html', 'vi', p404, None, None)
    rows = write_redirects(arts)
    # sitemap + robots
    urls = []
    for path, lang, altp, noindex in PAGES_OUT:
        if noindex or path == '/404.html': continue
        lm = (PAGE_META.get(path) or {}).get('lastmod') or BUILD_DATE
        x = f'<url><loc>{xesc(BASE_URL + path)}</loc><lastmod>{lm}</lastmod>'
        if altp:
            v, en = (path, altp) if lang == 'vi' else (altp, path)
            x += f'<xhtml:link rel="alternate" hreflang="vi" href="{xesc(BASE_URL + v)}"/><xhtml:link rel="alternate" hreflang="en" href="{xesc(BASE_URL + en)}"/><xhtml:link rel="alternate" hreflang="x-default" href="{xesc(BASE_URL + v)}"/>'
        urls.append(x + '</url>')
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
    if NOINDEX_ALL:
        (OUT / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
    else:
        (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n')
    write_llms(arts)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import og_images
    og_report = og_images.apply(OUT, PAGES_OUT, BASE_URL, file_ver, brand_alt())
    from collections import Counter
    kinds = Counter(r['decision'].split(' (')[0] for r in og_report)
    print('og images: ' + ', '.join(f'{k}: {v}' for k, v in sorted(kinds.items())))
    print(f'pages: {len(PAGES_OUT)}  redirects: {len(rows)}  sitemap urls: {len(urls)}')
    print(f'config: BASE_PATH={BASE_PATH!r} BASE_URL={BASE_URL} CANONICAL_HOST={CANONICAL_HOST} WRITE_CNAME={WRITE_CNAME} WRITE_HTACCESS={WRITE_HTACCESS} NOINDEX_ALL={NOINDEX_ALL} OUT={OUT}')

if __name__ == '__main__':
    main()
