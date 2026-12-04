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
from routes import PAGES, NEWS_BASE, OLD_PAGES, PORTED
import pages_main, pages_services, pages_students, pages_contact
from pages_base import hero, sec

CNAME = 'duhoccungcon.us'
_truthy = ('1', 'true', 'yes', 'on')
WRITE_CNAME = os.environ.get('WRITE_CNAME', '0' if BASE_PATH else '1').lower() in _truthy
NOINDEX_ALL = os.environ.get('NOINDEX', '1' if BASE_PATH else '0').lower() in _truthy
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
    if WRITE_CNAME:
        (OUT / 'CNAME').write_text(CNAME + '\n')
    if BASE_PATH or WRITE_CNAME:
        (OUT / '.nojekyll').write_text('')
    h = lambda s: hashlib.sha1(s.encode()).hexdigest()[:8]
    return h(css), h(js)

# ------------------------------------------------------------------ layout
NAV = {
 'vi': [('about', 'Giới thiệu'), ('services', 'Dịch vụ'), ('tei', 'The English Island'), ('reviews', 'Đánh giá'), ('news', 'Tin tức'), ('contact', 'Liên hệ')],
 'en': [('about', 'About'), ('services', 'Services'), ('tei', 'The English Island'), ('reviews', 'Reviews'), ('news', 'News'), ('contact', 'Contact')],
}
SUB = {'vi': [('family', 'Bảo lãnh thân nhân'), ('student', 'Hỗ trợ du học sinh'), ('transfer', 'Chuyển trường & SEVIS'), ('reinstatement', 'Khôi phục tình trạng F-1'), ('records', 'Trích lục hồ sơ di trú'), ('n400', 'Thi quốc tịch (N-400)'), ('services', 'Tất cả dịch vụ →')],
       'en': [('family', 'Family sponsorship'), ('student', 'Student support'), ('transfer', 'School transfer & SEVIS'), ('reinstatement', 'F-1 reinstatement'), ('records', 'Immigration record retrieval'), ('services', 'All services →')]}

def header(lang, path, alt_path, section):
    vi = lang == 'vi'
    items = []
    for pid, label in NAV[lang]:
        href = NEWS_BASE[lang] if pid == 'news' else url(pid, lang)
        cur = ' aria-current="page"' if section == pid else ''
        if pid == 'services':
            sub = ''.join(f'<li><a href="{url(s, lang)}">{e(l)}</a></li>' for s, l in SUB[lang])
            items.append(f'<li class="has-sub"><a href="{href}"{cur}>{label} ▾</a><ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    other = 'en' if vi else 'vi'
    alt = alt_path or url('home', other)
    lang_sw = (f'<span class="on">VI</span><a href="{alt}" hreflang="en" lang="en">EN</a>' if vi else f'<a href="{alt}" hreflang="vi" lang="vi">VI</a><span class="on">EN</span>')
    hint = (f'<div class="lang-hint" hidden><div class="wrap"><span>View this site in English?</span><a href="{alt}">English version →</a><button type="button" aria-label="Close">✕</button></div></div>' if vi else
            f'<div class="lang-hint" hidden><div class="wrap"><span>Xem trang bằng tiếng Việt?</span><a href="{alt}">Phiên bản tiếng Việt →</a><button type="button" aria-label="Đóng">✕</button></div></div>')
    return f'''<a class="skip" href="#main">{"Bỏ qua đến nội dung" if vi else "Skip to content"}</a>
{hint}
<div class="topbar"><div class="wrap"><span class="tb-note">{"Đăng ký hoạt động tại Georgia · Hỗ trợ trên toàn nước Mỹ" if vi else "Registered in Georgia · Nationwide support"}</span>
<a href="tel:{C["hotline_tel"]}">{icon("phone")} Hotline {C["hotline"]}</a>
<a href="{C["wa_link"]}" target="_blank" rel="noopener">{icon("wa")} WhatsApp</a>
<a href="#zalo-info" data-zalo="{C["wa_tel"]}" data-zalo-msg="{"Đã sao chép số Zalo " if vi else "Zalo number copied: "}{C["wa"]}">{icon("chat")} Zalo {C["wa"]}</a>
<a href="mailto:{C["email"]}">{icon("mail")} {C["email"]}</a></div></div>
<header class="site-header"><div class="wrap">
<a class="brand" href="{url("home", lang)}" aria-label="Du Học Cùng Con – PN Immigration & Education Services"><img src="/assets/img/logo.webp" width="417" height="139" alt="PN Immigration & Education Services – Du Học Cùng Con"></a>
<nav class="nav" id="nav" aria-label="{"Điều hướng chính" if vi else "Main navigation"}"><ul>{"".join(items)}</ul></nav>
<div class="lang" role="group" aria-label="Language">{lang_sw}</div>
<a class="btn btn-primary hdr-cta" href="{url("contact", lang)}#tu-van">{"Đặt lịch tư vấn" if vi else "Book a consultation"}</a>
<button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span><span></span><span></span></button>
</div></header>'''

def footer(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    links = [(url('about', lang), T('Giới thiệu', 'About us')), (url('services', lang), T('Dịch vụ', 'Services')), (url('family', lang), T('Bảo lãnh thân nhân', 'Family sponsorship')),
             (url('student', lang), T('Hỗ trợ du học sinh', 'Student support')), (url('partners', lang), T('Trường đối tác', 'Partner schools')), (NEWS_BASE[lang], T('Tin tức', 'News')), (url('contact', lang), T('Liên hệ', 'Contact'))]
    gov = [('https://studyinthestates.dhs.gov/', 'Study in the States'), ('https://www.dhs.gov/', 'U.S. Department of Homeland Security'), ('https://www.uscis.gov/', 'U.S. Citizenship & Immigration Services')]
    return f'''<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div class="foot-brand"><span class="foot-logo"><img src="/assets/img/logo.webp" width="417" height="139" alt="PN Immigration & Education Services" loading="lazy"></span>
<p class="motto">{T("“Đồng hành hôm nay – Kiến tạo tương lai”", "“Together We Build The Future”")}</p><p>{T("Trung thực – Tận tâm – Chuyên nghiệp", "Honest – Reliable – Efficient")}</p>
<p>{T("Đăng ký hoạt động tại tiểu bang Georgia, Hoa Kỳ. Đồng hành và hỗ trợ toàn diện cho du học sinh cùng gia đình trên khắp 50 tiểu bang.", "Legally registered in Georgia, USA. Comprehensive guidance for international students and families across 50 states.")}</p>
<p><a href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} facebook.com/duhoccungcon.us</a></p></div>
<div><h3>{T("Liên hệ", "Contact")}</h3><ul>
<li><b>{T("Địa chỉ đăng ký (Hoa Kỳ)", "U.S. principal office")}</b><br>{C["addr1"]}, {C["addr2"]}</li>
<li>Hotline: <a href="tel:{C["hotline_tel"]}">{C["hotline"]}</a></li>
<li id="zalo-info">WhatsApp / Zalo / Viber: <a href="{C["wa_link"]}" target="_blank" rel="noopener">{C["wa"]}</a></li>
<li>{T("Việt Nam", "Vietnam")}: <a href="tel:{C["vn_tel"]}">{C["vn"]}</a></li>
<li>Email: <a href="mailto:{C["email"]}">{C["email"]}</a></li>
<li><b>{T("Văn phòng liên hệ tại Việt Nam", "VN partner office")}</b><br>{C["vn_office"]}</li></ul></div>
<div><h3>{T("Đường dẫn", "Links")}</h3><ul>{"".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in links)}</ul></div>
<div><h3>{T("Trang chính phủ Hoa Kỳ", "Official U.S. portals")}</h3><ul>{"".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t} ↗</a></li>' for u, t in gov)}</ul></div>
</div>
<p class="disclaimer">{DISCLAIMER[lang]}</p>
<div class="foot-bottom"><span>© 2021–2026 PN Immigration & Education Services LLC. {T("Bảo lưu mọi quyền.", "All rights reserved.")}</span>
<span><a href="{url("privacy", lang)}">{T("Chính sách bảo mật", "Privacy Policy")}</a> · <a href="{url("terms", lang)}">{T("Điều khoản sử dụng", "Terms of Use")}</a></span></div>
</div></footer>
<nav class="actionbar" aria-label="{T("Liên hệ nhanh", "Quick contact")}">
<a href="tel:{C["hotline_tel"]}">{icon("phone")}{T("Gọi", "Call")}</a>
<a href="{C["wa_link"]}" target="_blank" rel="noopener">{icon("wa")}WhatsApp</a>
<a href="{url("contact", lang)}#zalo" data-zalo="{C["wa_tel"]}" data-zalo-msg="{T("Đã sao chép số Zalo ", "Zalo number copied: ")}{C["wa"]}">{icon("chat")}Zalo</a>
<a class="primary" href="{url("contact", lang)}#tu-van">{icon("form")}{T("Tư vấn", "Consult")}</a></nav>'''

def org_jsonld():
    d = {'@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'PN Immigration & Education Services LLC', 'alternateName': 'Du Học Cùng Con',
         'url': BASE_URL + '/', 'logo': BASE_URL + '/assets/icon-512.png', 'image': BASE_URL + '/assets/img/logo.webp', 'telephone': C['hotline_tel'], 'email': C['email'],
         'address': {'@type': 'PostalAddress', 'streetAddress': C['addr1'], 'addressLocality': 'Atlanta', 'addressRegion': 'GA', 'postalCode': '30350', 'addressCountry': 'US'},
         'areaServed': 'US', 'sameAs': [C['fb']]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'

PAGES_OUT = []   # (path, lang, alt_path, noindex)
def render(path, lang, page, alt_path=None, section=None, extra_head=''):
    title, desc = page['title'], page.get('desc') or ''
    og = page.get('og')
    og_url = BASE_URL + (f'/assets/img/{IMAGES[og]["variants"][-1][1]}' if og else '/assets/og-default.jpg')
    alts = ''
    if alt_path:
        v, en = (path, alt_path) if lang == 'vi' else (alt_path, path)
        alts = f'<link rel="alternate" hreflang="vi" href="{BASE_URL}{v}"><link rel="alternate" hreflang="en" href="{BASE_URL}{en}"><link rel="alternate" hreflang="x-default" href="{BASE_URL}{v}">'
    noindex = True if NOINDEX_ALL else page.get('noindex')
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex else ''
    doc = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{BASE_URL}{path}">{alts}
<meta property="og:type" content="{page.get("og_type", "website")}"><meta property="og:site_name" content="Du Học Cùng Con"><meta property="og:locale" content="{"vi_VN" if lang == "vi" else "en_US"}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{BASE_URL}{path}"><meta property="og:image" content="{og_url}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0B2A4A">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/bvp-400-{"vietnamese" if lang == "vi" else "latin"}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={CSS_V}">{extra_head}
<script src="/assets/js/site.js?v={JS_V}" defer></script></head>
<body>{header(lang, path, alt_path, section)}
<main id="main">{page["body"]}</main>
{footer(lang)}</body></html>'''
    out = OUT / path.lstrip('/') / 'index.html' if path.endswith('/') else OUT / path.lstrip('/')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(prefix_html(doc))
    PAGES_OUT.append((path, lang, alt_path, noindex))

# ------------------------------------------------------------------ rich text from ported content
def fig(iid, caption=None):
    if iid not in IMAGES: return ''
    m = IMAGES[iid]; alt = m.get('alt') or ''
    return f'<figure>{img(iid, sizes="(min-width: 820px) 780px, 100vw")}</figure>'
def gallery(ids):
    return '<div class="gallery">' + ''.join(img(i, sizes="(min-width: 700px) 260px, 50vw") for i in ids if i in IMAGES) + '</div>'
def _promote(m):
    inner = m.group(1).strip()
    txt = re.sub(r'</?strong>', '', inner)
    if '<' in txt or len(txt) < 6: return m.group(0)
    up = sum(c.isupper() for c in txt) / max(1, sum(c.isalpha() for c in txt))
    limit = 130 if up > .7 else 90
    if re.search(r'@|\+1|\+84|LLC|Hotline|WhatsApp|Zalo|Email|^\d{3,}|GA \d{5}', txt): return m.group(0)
    if len(txt) > limit or txt[-1] in '.,;:!?…"”)' or txt[0] in '✅👉•-–*' : return m.group(0)
    return f'<h3>{txt}</h3>'
def rich(body):
    body = re.sub(r'<p>((?:(?!</p>).){1,200})</p>', _promote, body)
    body = re.sub(r'\[\[IMG:([^\]]+)\]\]', lambda m: fig(m.group(1)), body)
    body = re.sub(r'\[\[GALLERY:([^\]]+)\]\]', lambda m: gallery(m.group(1).split(',')), body)
    body = re.sub(r'\(currently around <strong>\$370 \+ \$85 biometrics fee</strong>\)', '(see the current USCIS fee schedule at <a href="https://www.uscis.gov/forms/filing-fees" target="_blank" rel="noopener">uscis.gov</a>)', body)
    body = re.sub(r'\bP2P\b', 'Du Học Cùng Con', body)  # old brand leftover
    body = body.replace('cần thời thêm thời gian', 'cần thêm thời gian')
    body = body.replace('uscis.gov/fees)', '<a href="https://www.uscis.gov/forms/filing-fees" target="_blank" rel="noopener">uscis.gov</a>)')
    # Strip general "free consultation" claims; keep transfer-review wording (handled per page/article).
    body = body.replace('Liên hệ tư vấn miễn phí', 'Liên hệ tư vấn')
    body = body.replace('liên hệ tư vấn miễn phí', 'liên hệ tư vấn')
    body = re.sub(r'để được tư vấn miễn phí!?', 'để được tư vấn', body)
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
 ('marriage', 'vi'): ('Bảo lãnh vợ chồng, hôn phu/hôn thê', 'Thông tin về hồ sơ bảo lãnh kết hôn và hôn phu/hôn thê (K-1): các diện, quy trình và cách Du Học Cùng Con hỗ trợ chuẩn bị hồ sơ.'),
 ('n400', 'vi'): ('Thi quốc tịch Mỹ và đơn N-400', 'Quy trình thi quốc tịch Mỹ, cách điền đơn N-400 và các câu hỏi thường gặp.'),
 ('i94', 'vi'): ('Gia hạn I-94: cách gia hạn lưu trú ở Mỹ', 'Thông tin về gia hạn I-94 và những điều cần biết để duy trì thời gian lưu trú hợp pháp tại Mỹ.'),
 ('translation', 'vi'): ('Dịch thuật giấy tờ sang tiếng Anh', 'Dịch thuật giấy tờ sang tiếng Anh theo yêu cầu của sở di trú Mỹ (USCIS) và hệ thống trường học tại Mỹ.'),
 ('withchild', 'vi'): ('Du học cùng con tại Mỹ', 'Chương trình du học cùng con: phụ huynh và con cùng sang Mỹ học tập, các lựa chọn trường và hỗ trợ của Du Học Cùng Con.'),
 ('records', 'vi'): ('Trích lục hồ sơ di trú Mỹ (FOIA)', 'Trích lục hồ sơ di trú Mỹ: kiểm tra lịch sử nộp đơn, minh bạch và phòng tránh lừa đảo di trú.'),
 ('records', 'en'): ('U.S. immigration record retrieval (FOIA)', 'Request a copy of your U.S. immigration file to verify your filing history, stay transparent, and protect against immigration fraud.'),
 ('reinstatement', 'vi'): ('Khôi phục tình trạng F-1 (Reinstatement)', 'Khôi phục tình trạng F-1 cho du học sinh tại Mỹ bị chấm dứt SEVIS: điều kiện, hồ sơ I-539 và quy trình.'),
 ('reinstatement', 'en'): ('F-1 status reinstatement', 'F-1 reinstatement for students in the U.S. whose SEVIS record was terminated: eligibility, Form I-539 packet, and process.'),
 ('partners', 'vi'): ('Trường đối tác & đại diện tuyển sinh ủy quyền', 'Du Học Cùng Con là đại diện tuyển sinh ủy quyền của nhiều trường ngôn ngữ, cao đẳng và đại học tại Mỹ.'),
 ('partners', 'en'): ('Partner schools & authorized representation', 'PN is an authorized recruitment representative for language schools, colleges and universities across the United States.'),
 ('i130', 'en'): ('Petition for Alien Relative (Form I-130)', 'Form I-130 petitions by U.S. citizens and permanent residents for a spouse, parents or children.'),
}
def ported_page(pid, lang):
    d = json.load(open(SRC / f'content/ported/{pid}--{lang}.json'))
    title, desc = PORTED_META[(pid, lang)]
    vi = lang == 'vi'
    crumbs = [('Dịch vụ' if vi else 'Services', url('services', lang)), (title, None)] if pid != 'partners' else [(title, None)]
    body = hero(lang, title, '', crumbs)
    html_body = rich(d['body'])
    if pid == 'partners':
        note = ('<p class="notice blue"><strong>Lưu ý:</strong> Mức học phí nêu trên chỉ mang tính tham khảo, có thể thay đổi tùy theo từng trường và chương trình học. Vui lòng liên hệ chúng tôi để biết học phí chính xác.</p>'
                if lang == 'vi' else
                '<p class="notice blue"><strong>Please note:</strong> Tuition figures are approximate and for reference only; they vary by school and program. Contact us for exact figures.</p>')
        html_body, n = re.subn(r'(<h4>(?:Irvine|Atlanta|Dallas|Sandiego|San Diego))', note + r'\1', html_body, count=1)
        if n == 0:
            html_body = html_body + note
    body += sec(f'<div class="prose">{html_body}</div>{video_links(d["videos"], lang)}<p class="notice">{DISCLAIMER[lang]}</p>', narrow=True)
    body += cta_band(lang)
    return {'title': f'{title} | {"Du Học Cùng Con" if vi else "Du Hoc Cung Con"}', 'desc': desc, 'body': body}

# ------------------------------------------------------------------ articles
def load_articles():
    idx = json.load(open(SRC / 'content/articles/_index.json'))
    arts = {'vi': [], 'en': []}
    for ent in idx:
        for lang in ('vi', 'en'):
            s = ent[lang]
            if not s: continue
            d = json.load(open(SRC / f'content/articles/{lang}--{s}.json'))
            other = 'en' if lang == 'vi' else 'vi'
            d['alt'] = NEWS_BASE[other] + ent[other] + '/' if ent[other] else None
            d['url'] = NEWS_BASE[lang] + s + '/'
            arts[lang].append(d)
    for lang in arts: arts[lang].sort(key=lambda a: a['date'] or '0000', reverse=True)
    return arts

def fmt_date(dt, lang):
    if not dt: return ''
    y, m, d = dt.split('-')
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return f'{int(d):02d}/{m}/{y}' if lang == 'vi' else f'{months[int(m) - 1]} {int(d)}, {y}'

def post_card(a, lang):
    cat = CAT[a['cat']][0 if lang == 'vi' else 1]
    if a.get('cover') and a['cover'] in IMAGES:
        th = f'<div class="thumb">{img(a["cover"], sizes="(min-width: 1000px) 360px, (min-width: 700px) 50vw, 100vw")}</div>'
    else:
        th = f'<div class="thumb type"><span>{e(cat)}</span></div>'
    return f'''<a class="post" href="{a["url"]}" data-cat="{a["cat"]}">{th}<div class="body"><span class="cat">{e(cat)}</span><h3>{e(a["title"])}</h3><p>{e(a["description"][:150].rsplit(" ", 1)[0] + ("…" if len(a["description"]) > 150 else ""))}</p><div class="meta"><span>{fmt_date(a["date"], lang)}</span></div></div></a>'''

def article_page(a, lang, arts):
    vi = lang == 'vi'
    cat = CAT[a['cat']][0 if vi else 1]
    meta = f'<div class="article-meta"><span>{e(cat)}</span>' + (f'<span>{fmt_date(a["date"], lang)}</span>' if a['date'] else '') + (f'<span>{a["minutes"]} {"phút đọc" if vi else "min read"}</span>' if a.get('minutes') else '') + '</div>'
    body = hero(lang, a['title'], '', [('Tin tức' if vi else 'News', NEWS_BASE[lang]), (cat, None)]).replace('</h1>', '</h1>' + meta, 1)
    cover = f'<div class="wrap"><div class="article-cover">{img(a["cover"], sizes="(min-width: 900px) 900px, 100vw", eager=True)}</div></div>' if a.get('cover') and a['cover'] in IMAGES else ''
    related = [x for x in arts[lang] if x['cat'] == a['cat'] and x['url'] != a['url']][:3]
    rel = f'<section class="section alt"><div class="wrap"><h2>{"Bài viết liên quan" if vi else "Related articles"}</h2><div class="posts" style="margin-top:20px">{"".join(post_card(x, lang) for x in related)}</div></div></section>' if related else ''
    body += cover + sec(f'<article class="prose">{rich(a["body"])}</article>{video_links(a["videos"], lang)}<p class="notice">{DISCLAIMER[lang]}</p><p><a href="{NEWS_BASE[lang]}">← {"Tất cả bài viết" if vi else "All articles"}</a></p>', narrow=True) + rel + cta_band(lang)
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': a['title'], 'description': a['description'], 'inLanguage': lang,
          'author': {'@type': 'Organization', 'name': 'PN Immigration & Education Services LLC'}, 'publisher': {'@type': 'Organization', 'name': 'Du Học Cùng Con'}}
    if a['date']: ld['datePublished'] = a['date']
    return {'title': f'{a["title"]} | {"Du Học Cùng Con" if vi else "Du Hoc Cung Con"}', 'desc': a['description'], 'body': body, 'og': a.get('cover') if a.get('cover') in IMAGES else None,
            'og_type': 'article', 'ld': '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'}

def news_index(lang, arts):
    vi = lang == 'vi'
    cats = [c for c in CAT if any(a['cat'] == c for a in arts[lang])]
    chips = f'<button type="button" data-cat="all" aria-pressed="true">{"Tất cả" if vi else "All"}</button>' + ''.join(f'<button type="button" data-cat="{c}" aria-pressed="false">{e(CAT[c][0 if vi else 1])}</button>' for c in cats)
    body = hero(lang, 'Tin tức du học & di trú Mỹ' if vi else 'U.S. immigration & student news', 'Cập nhật thông tin, câu chuyện hồ sơ thực tế và kinh nghiệm sống tại Mỹ.' if vi else 'Updates, real case stories and practical tips for life in the U.S.', [('Tin tức' if vi else 'News', None)])
    body += sec(f'<div class="chips" role="group" aria-label="{"Lọc theo chủ đề" if vi else "Filter by topic"}">{chips}</div><div class="posts">{"".join(post_card(a, lang) for a in arts[lang])}</div>')
    body += cta_band(lang)
    return {'title': 'Tin tức du học & di trú Mỹ | Du Học Cùng Con' if vi else 'U.S. Immigration & Student News | Du Hoc Cung Con',
            'desc': 'Tin tức du học và di trú Mỹ từ Du Học Cùng Con: chính sách visa, câu chuyện hồ sơ thành công, kinh nghiệm du học và cuộc sống tại Mỹ.' if vi else 'U.S. immigration and student news from Du Hoc Cung Con: visa policy updates, real case stories, and practical tips for life in America.',
            'body': body}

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
        f'RewriteRule ^{re.escape(a.lstrip("/"))}/?$ {b} [R=301,L]\n' for a, b in rows
    )
    tpl = (Path(__file__).parent / 'htaccess.tpl').read_text()
    return (tpl.replace('{{HOST}}', host)
               .replace('{{CANON_RULES}}', canon_rules)
               .replace('{{REDIRECTS}}', redirs))

def write_redirects(arts):
    oldmap = json.load(open(SRC / 'content/oldmap.json'))
    for p, v in OLD_PAGES.items():
        if v: oldmap[p] = url(v[0], v[1])
    real = {p for p, *_ in PAGES_OUT}
    rows = []
    for old, new in sorted(oldmap.items()):
        if old in ('', '/') or old + '/' in real or old in real: continue
        lang = 'vi' if not new.startswith('/en/') else 'en'
        d = OUT / old.strip('/') ; d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(stub(new, lang))
        rows.append((old, new))
    if OUT.resolve() == (ROOT / 'docs').resolve():
        rd = ROOT / 'redirects'; rd.mkdir(exist_ok=True)
        (rd / 'redirects.csv').write_text('old_path,new_path\n' + ''.join(f'{a},{b}\n' for a, b in rows))
        (rd / '_redirects').write_text(''.join(f'{a} {b} 301\n{a}/ {b} 301\n' for a, b in rows))
        (rd / 'htaccess.txt').write_text('# Apache 301 map (for hosting that supports .htaccess)\nRewriteEngine On\n' + ''.join(f'RewriteRule ^{re.escape(a.lstrip("/"))}/?$ {b} [R=301,L]\n' for a, b in rows))
    if WRITE_HTACCESS:
        (OUT / '.htaccess').write_text(htaccess(rows))
    return rows

# ------------------------------------------------------------------ main
def main():
    global CSS_V, JS_V
    print(f'config: BASE_PATH={BASE_PATH!r} BASE_URL={BASE_URL} CANONICAL_HOST={CANONICAL_HOST} WRITE_CNAME={WRITE_CNAME} WRITE_HTACCESS={WRITE_HTACCESS} NOINDEX_ALL={NOINDEX_ALL} OUT={OUT}')
    CSS_V, JS_V = prepare_assets()
    arts = load_articles()
    alt = lambda pid, lang: PAGES[pid]['en' if lang == 'vi' else 'vi']
    for lang in ('vi', 'en'):
        latest = ''.join(post_card(a, lang) for a in arts[lang][:3])
        hp = pages_main.home(lang, latest); hp['body'] = hp['body']
        render(PAGES['home'][lang], lang, hp, alt('home', lang), 'home', extra_head=org_jsonld())
        simple = {'about': pages_main.about, 'services': pages_services.services, 'family': pages_services.family, 'student': pages_students.student,
                  'transfer': pages_students.transfer, 'tei': pages_students.tei, 'reviews': pages_students.reviews, 'thanks': pages_contact.thanks,
                  'privacy': pages_contact.privacy, 'terms': pages_contact.terms}
        for pid, fn in simple.items():
            sect = 'services' if pid in ('family', 'student', 'transfer') else pid
            page = fn(lang)
            render(PAGES[pid][lang], lang, page, alt(pid, lang), sect, extra_head=page.get('ld', ''))
        render(PAGES['contact'][lang], lang, pages_contact.contact(lang, BASE_URL), alt('contact', lang), 'contact')
        render(NEWS_BASE[lang], lang, news_index(lang, arts), NEWS_BASE['en' if lang == 'vi' else 'vi'], 'news')
        for a in arts[lang]:
            p = article_page(a, lang, arts)
            render(a['url'], lang, p, a['alt'], 'news', extra_head=p['ld'])
    for pid, lang, _ in PORTED:
        other = 'en' if lang == 'vi' else 'vi'
        a2 = PAGES[pid][other] if (pid, other) in PORTED_META else None
        render(PAGES[pid][lang], lang, ported_page(pid, lang), a2, 'services' if pid != 'partners' else None)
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
        x = f'<url><loc>{xesc(BASE_URL + path)}</loc>'
        if altp:
            v, en = (path, altp) if lang == 'vi' else (altp, path)
            x += f'<xhtml:link rel="alternate" hreflang="vi" href="{xesc(BASE_URL + v)}"/><xhtml:link rel="alternate" hreflang="en" href="{xesc(BASE_URL + en)}"/>'
        urls.append(x + '</url>')
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
    if NOINDEX_ALL:
        (OUT / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
    else:
        (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n')
    print(f'pages: {len(PAGES_OUT)}  redirects: {len(rows)}  sitemap urls: {len(urls)}')
    print(f'config: BASE_PATH={BASE_PATH!r} BASE_URL={BASE_URL} CANONICAL_HOST={CANONICAL_HOST} WRITE_CNAME={WRITE_CNAME} WRITE_HTACCESS={WRITE_HTACCESS} NOINDEX_ALL={NOINDEX_ALL} OUT={OUT}')

if __name__ == '__main__':
    main()
