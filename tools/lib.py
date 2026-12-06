"""Shared data + HTML helpers for the build. All facts here come from the existing duhoccungcon.com content."""
import json, html as H, os, re, hashlib
from pathlib import Path
from routes import PAGES, NEWS_BASE, NEWS_CATS, NEWS_CAT_ORDER, ARTICLE_CATS, ARTICLE_SERVICE, FEATURED_CASES, FEATURED_SUMMARIES

ROOT = Path(__file__).resolve().parent.parent
IMAGES = json.load(open(ROOT / 'src/content/images.json'))
PICKS = json.load(open(ROOT / 'src/content/picks.json'))
e = lambda s: H.escape(str(s), quote=True)

def _norm_base(raw):
    p = (raw or '').strip()
    if p and not p.startswith('/'):
        p = '/' + p
    return p.rstrip('/')

# Preview on a project Pages URL: BASE_PATH=/duhoccungcon-site
# Production (apex domain): BASE_PATH unset or empty
BASE_PATH = _norm_base(os.environ.get('BASE_PATH', ''))

def with_base(path):
    """Prefix a site-root path (/en/, /assets/...) with BASE_PATH. Leave external URLs alone."""
    if path is None or path == '':
        return (BASE_PATH + '/') if BASE_PATH else '/'
    if path.startswith(('http://', 'https://', 'mailto:', 'tel:', 'viber:', 'sms:', '#', '//', 'javascript:')):
        return path
    if not path.startswith('/'):
        path = '/' + path
    if BASE_PATH and (path == BASE_PATH or path.startswith(BASE_PATH + '/')):
        return path
    return BASE_PATH + path

def prefix_html(html):
    """Rewrite root-relative href/src/srcset so a project-site preview works under BASE_PATH."""
    if not BASE_PATH or not html:
        return html
    def hrefsrc(m):
        attr, q, path = m.group(1), m.group(2), m.group(3)
        return f'{attr}={q}{with_base(path)}{q}'
    href_re = re.compile(r'\b(href|src)=(["\'])(/(?!/)[^"\']*)\2')
    html = href_re.sub(hrefsrc, html)
    def srcset(m):
        q, val = m.group(1), m.group(2)
        parts = []
        for item in val.split(','):
            item = item.strip()
            if not item:
                continue
            bits = item.split()
            u, rest = bits[0], ' '.join(bits[1:])
            if u.startswith('/') and not u.startswith('//'):
                u = with_base(u)
            parts.append((u + ' ' + rest).strip())
        return f'srcset={q}{", ".join(parts)}{q}'
    srcset_re = re.compile(r'\bsrcset=(["\'])([^"\']*)\1')
    return srcset_re.sub(srcset, html)

C = {
    'office': '+1 (470) 760-6398', 'office_tel': '+14707606398',
    'hotline': '+1 (470) 760-6398', 'hotline_tel': '+14707606398',  # aliases so older callers still work
    'msg1': '+1 (470) 760-6398', 'msg1_tel': '+14707606398',
    'msg2': '+1 (657) 263-6754', 'msg2_tel': '+16572636754',
    'wa': '+1 (657) 263-6754', 'wa_link': 'https://wa.me/16572636754', 'wa_tel': '+16572636754',
    'wa_link_office': 'https://wa.me/14707606398',
    'viber_link': 'viber://chat?number=%2B14707606398',
    'viber_link2': 'viber://chat?number=%2B16572636754',
    'sms_link': 'sms:+14707606398', 'sms_link2': 'sms:+16572636754',
    'zalo_link': 'https://zalo.me/14707606398', 'zalo_link2': 'https://zalo.me/16572636754',
    'email': 'info@duhoccungcon.com',
    'addr1': '8735 Dunwoody Place #12061', 'addr2': 'Atlanta, GA 30350, USA',
    'vn_office': 'Sophia Lawfirm Office, Indochina Park Tower, 04 Nguyen Dinh Chieu, Tan Dinh Ward, HCMC, Vietnam',
    'fb': 'https://www.facebook.com/duhoccungcon.us',
    'messenger': 'https://m.me/duhoccungcon.us',
    'company': 'PN Immigration & Education Services LLC',
    'brand': 'Du Học Cùng Con | PN Immigration & Education Services',
}

FORMS = [  # existing Google Forms from the old Contact page
    ('🎓', 'F-1 Visa & Admissions', {'vi': 'Nộp đơn I-20 (sinh viên đang ở Mỹ)', 'en': 'I-20 application (students in the U.S.)'}, 'https://forms.gle/FktL9mHoodqykVJz7'),
    ('🏛️', 'Family Based Petitions', {'vi': 'Bảo lãnh gia đình, kết hôn', 'en': 'Relative & marriage green cards'}, 'https://forms.gle/GEGJgMyrAuY3cin16'),
    ('🔄', 'School Transfer Form', {'vi': 'Chuyển trường & SEVIS', 'en': 'Institution & SEVIS transfers'}, 'https://forms.gle/Nw2ReNLsqHiLtrz37'),
    ('🛡️', 'F-1 Reinstatement', {'vi': 'Khôi phục visa & gia hạn I-20', 'en': 'Restoring status & I-20 extension'}, 'https://forms.gle/FktL9mHoodqykVJz7'),
    ('💼', 'Work Permit & SSN', {'vi': 'Giấy phép đi làm & SSN', 'en': 'Economic hardship EAD & SSN'}, 'https://forms.gle/hHZ7J7wY2R3maUYS9'),
    ('🤝', 'Customer Service Careers', {'vi': 'Tuyển dụng chăm sóc khách hàng', 'en': 'Customer service job applications'}, 'https://forms.gle/E4yygtVvTYDUzJfs5'),
]

def form_cards(lang):
    """Google Form intake cards. URLs and labels live in FORMS — do not hardcode elsewhere."""
    return ''.join(
        f'<a class="form-card" href="{u}" target="_blank" rel="noopener">'
        f'<span class="icon-badge" aria-hidden="true">{ic}</span>'
        f'<span><b>{e(n)} ↗</b><span>{e(d[lang])}</span></span></a>'
        for ic, n, d, u in FORMS
    )

def url(pid, lang):
    return PAGES[pid][lang] or PAGES[pid]['vi' if lang == 'en' else 'en']

SVG = {
 'phone': '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.2.2 2.4.6 3.6.1.3 0 .7-.2 1z"/>',
 'wa': '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1c-.2.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/>',
 'chat': '<path d="M12 3C6.5 3 2 6.8 2 11.5c0 2.6 1.4 4.9 3.6 6.5L5 21.5l3.9-2.1c1 .3 2 .4 3.1.4 5.5 0 10-3.8 10-8.5S17.5 3 12 3zm-4 9.8H6.6V9h1.4v3.8zm5.6 0H9.2V11.6l2.4-1.4H9.2V9h4.4v1.2l-2.4 1.4h2.4v1.2zm1.4 0h-1V9h1v3.8zm3.4 0H16V9h2.4v1.1H17v.6h1.4v1.1H17v.9h1.4v1.1z"/>',
 'mail': '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"/>',
 'pin': '<path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>',
 'fb': '<path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/>',
 'form': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm-1 7V3.5L18.5 9H13zM8 13h8v2H8v-2zm0 4h8v2H8v-2z"/>',

 'sms': '<path d="M20 2H4a2 2 0 0 0-2 2v18l4-4h14a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2zM8 9h8v2H8V9zm6 4H8v-2h6v2z"/>',
 'viber': '<path d="M18.2 2.1C14.2.7 7.9.9 5.1 3.7 2.7 6.2 2 10 2.1 13.2c.1 2.6.6 6.2 2.7 8 .4.4 1 .4 1.3-.1l1.4-2.2c.3-.4.2-1-.1-1.3-.7-.6-1.2-1.6-1.3-2.7-.3-3.1.3-6.2 2.2-8 2-1.9 6.6-2.2 9.4-1.2 2.4.9 3.9 3.3 4 6.2.1 2.1-.5 4.3-2 5.6-1.3 1.1-3 1.5-4.7 1.3-.5 0-.9.4-.9.9v1.7c0 .5.4.9 1 .9 2.4.2 4.9-.5 6.8-2.1 2.2-1.9 3.2-5 3-8.1-.3-4.1-2.7-7.6-6.7-9zM14.3 16c-.3.3-.7.4-1.1.3-2.6-.8-4.7-2.8-5.6-5.4-.2-.4 0-.9.3-1.2l.9-.9c.3-.3.7-.3 1 0l1.2 1.2c.3.3.3.7 0 1l-.4.4c.6 1.2 1.6 2.2 2.8 2.8l.4-.4c.3-.3.7-.3 1 0l1.2 1.2c.3.3.3.7 0 1l-.7.9z"/>',
 'zalo': '<path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-6l-4 4v-4H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zm3.2 3.2v7.2h1.6V9.1l2 2.6 2-2.6v4.3h1.6V6.2h-1.5L10.8 10 8.7 6.2H7.2zm9.2 0h-1.6v7.2h4.4v-1.5h-2.8V6.2z"/>',
 'plane': '<path d="M21 11.5 3.5 3.6c-.4-.2-.9.2-.7.6L6 11l-3.2 1.2c-.5.2-.5.9 0 1.1L6 13.5l-3.2 6.8c-.2.4.3.8.7.6L21 12.7c.4-.2.4-.8 0-1.2z"/>',
 'building': '<path d="M4 21h16v-2H4v2zM6 3v14h4v-4h4v4h4V3H6zm6 8H8V9h4v2zm0-4H8V5h4v2zm6 4h-4V9h4v2zm0-4h-4V5h4v2z"/>',
 'messenger': '<path d="M12 2C6.5 2 2 6.1 2 11.2c0 2.9 1.4 5.5 3.7 7.2V22l3.4-1.9c.9.2 1.9.4 2.9.4 5.5 0 10-4.1 10-9.3S17.5 2 12 2zm1 12.5-2.6-2.8-5 2.8L11 9l2.7 2.7 4.9-2.7-5.6 5.5z"/>',
 'ghim': '<path d="M16.2 2.2c.7 0 1.3.6 1.3 1.3v1l-2.3 2.3 1.3 5.8 2.3.9v1.5h-5.3V21h-2.4v-6h-5.3v-1.5l2.3-.9 1.3-5.8L6.1 4.5v-1c0-.7.6-1.3 1.3-1.3h8.8z"/>',
 'arrow': '<path d="M13.2 5.2 19 12l-5.8 6.8-1.5-1.3L15.6 13H4v-2h11.6l-3.9-4.5 1.5-1.3z"/>',
 'globe': '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-2.9a15.6 15.6 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8zM12 4c.8 1.2 1.5 2.5 1.9 4h-3.8c.4-1.5 1.1-2.8 1.9-4zM4.3 14a8 8 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3zm.8 2h2.9c.3 1.3.8 2.5 1.4 3.6A8 8 0 0 1 5.1 16zM8 8H5.1a8 8 0 0 1 4.3-3.6C8.8 5.5 8.3 6.7 8 8zm4 12c-.8-1.2-1.5-2.5-1.9-4h3.8c-.4 1.5-1.1 2.8-1.9 4zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4zm.3 5.6c.6-1.1 1.1-2.3 1.4-3.6h2.9a8 8 0 0 1-4.3 3.6zm1.7-5.6a16.5 16.5 0 0 0 0-4h3.4a8 8 0 0 1 0 4h-3.4z"/>',
}
def icon(name, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{SVG[name]}</svg>'

_IMG_VER = {}
def img_ver(name):
    """Short content hash so /assets/img/* can stay immutable-cached without serving a stale file."""
    if name not in _IMG_VER:
        p = ROOT / 'src/static/img' / name
        _IMG_VER[name] = hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else '0'
    return _IMG_VER[name]

def img_src(name):
    return f'/assets/img/{name}?v={img_ver(name)}'

def img(iid, sizes='(min-width: 900px) 50vw, 100vw', cls='', eager=False, alt=None, w=None):
    m = IMAGES[iid]
    v = m['variants']
    big = v[-1]
    srcset = ', '.join(f'{img_src(n)} {wd}w' for wd, n in v)
    h = round(m['h'] * big[0] / m['w'])
    a = m.get('alt') if alt is None else alt
    attrs = f' class="{cls}"' if cls else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{img_src(big[1])}" srcset="{srcset}" sizes="{sizes}" width="{big[0]}" height="{h}" '
            f'alt="{e(a or "")}"{attrs} {load}>')

def pick(k, **kw):
    return img(PICKS[k], **kw)

REVIEWS = [
 {'name': 'Mưa Nguyễn', 'date': {'vi': '21/04/2025', 'en': 'April 21, 2025'}, 'badge': 'USCIS APPROVED',
  'tag': {'vi': 'Hồ sơ di trú USCIS', 'en': 'USCIS immigration petition'},
  'short': {'vi': '“Chỉ trong một buổi sáng, chị Phương đã hỗ trợ mình sửa lại và hoàn thành hồ sơ để nộp lại USCIS trước deadline 2 ngày — và đã được xét duyệt thành công.”',
            'en': '“In just one morning, Ms. Phuong helped me fix and complete my entire application to re-submit to USCIS 2 days before the deadline — and my case was successfully approved.”'},
  'text': {'vi': '“Mình liên lạc chị Phương sau khi USCIS từ chối case của mình lần thứ ba do các lỗi sai rất cơ bản từ một agent khác. Chỉ trong một buổi sáng, chị Phương đã hỗ trợ mình sửa lại và hoàn thành hồ sơ để nộp lại USCIS trước deadline 2 ngày. Nhờ sự hỗ trợ nhiệt tình và tận tâm của chị Phương, hồ sơ của mình đã được xét duyệt thành công. Đến nay đã hơn 2 năm, chị Phương vẫn luôn là người mình tìm đến khi gặp khó khăn hay khúc mắc về giấy tờ. Và vẫn như lần đầu tiên, với sự chuyên nghiệp và kiến thức sâu rộng của chị, chị Phương đã giúp mình từng bước tiến gần đến giấc mơ Mỹ hơn. Em cảm ơn chị Phương và team của chị rất nhiều!”',
           'en': '“I reached out to Ms. Phuong after USCIS denied my case for the third time due to very basic mistakes made by another agent. In just one morning, Ms. Phuong helped me fix and complete my entire application to re-submit to USCIS 2 days before the deadline. Thanks to her dedicated and heartfelt support, my case was successfully approved. More than two years later, Ms. Phuong is still the first person I turn to whenever I face any challenges or questions regarding paperwork. Just like the very first time, with her professionalism and extensive knowledge, she has helped me get closer step by step to my American dream. Thank you so much to Ms. Phuong and her team!”'},
  'outcome': {'vi': 'Sửa hồ sơ khẩn cấp trước deadline 2 ngày • Được USCIS xét duyệt thành công', 'en': 'Urgent application overhaul 2 days before deadline • Officially approved by USCIS'}},
 {'name': 'Bo My', 'date': {'vi': '11/04/2025', 'en': 'April 11, 2025'}, 'badge': 'VERIFIED CLIENT',
  'tag': {'vi': 'Khách hàng được giới thiệu', 'en': 'Client referral'},
  'short': {'vi': '“Nhóm chị Phương làm việc rất chuyên nghiệp & hiệu quả, quan trọng nhất là chị rất tận tâm và thấu hiểu hoàn cảnh người Việt xa xứ.”',
            'en': '“Ms. Phuong’s team works very professionally and effectively, and most importantly, she is truly dedicated and deeply understands the circumstances of Vietnamese living abroad.”'},
  'text': {'vi': '“Tôi biết đến chị Phương thông qua một người anh giới thiệu. Nhóm chị Phương làm việc rất chuyên nghiệp & hiệu quả, quan trọng nhất là chị rất tận tâm. Chị hiểu và thông cảm cho hoàn cảnh của người Việt xa xứ.”',
           'en': '“I came to know Ms. Phuong through a friend’s referral. Ms. Phuong’s team works very professionally and effectively, and most importantly, she is truly dedicated. She genuinely understands and empathizes with the circumstances of Vietnamese people living far from home.”'},
  'outcome': {'vi': 'Đồng hành tận tâm & xử lý hồ sơ hiệu quả cho gia đình Việt tại Mỹ', 'en': 'Dedicated guidance & effective case handling for Vietnamese families in the U.S.'}},
 {'name': 'Nguyen Mandy', 'date': {'vi': '08/04/2025', 'en': 'April 8, 2025'}, 'badge': 'CASE RESCUED',
  'tag': {'vi': 'Giải cứu hồ sơ khó', 'en': 'Complex case rescue'},
  'short': {'vi': '“Anh Phong chị Phương làm việc rất chuyên nghiệp, tận tâm và rõ ràng, minh bạch.”', 'en': '“Mr. Phong and Ms. Phuong work very professionally, dedicatedly, clearly, and transparently.”'},
  'text': {'vi': '“Anh Phong chị Phương làm việc rất chuyên nghiệp, tận tâm và rõ ràng, minh bạch. Trường hợp mình khá khó, đã bị agent lừa làm hồ sơ và khống chế hết thông tin liên lạc, sau đó đe doạ đòi thêm tiền. May mắn nhờ anh Phong và chị Phương giúp đỡ chứ nếu không thì không biết hậu quả lớn như thế nào. Vô cùng cảm ơn anh chị đã giúp đỡ.”',
           'en': '“Mr. Phong and Ms. Phuong work very professionally, dedicatedly, clearly, and transparently. My case was quite difficult—I had been scammed by a previous agent who withheld all my contact credentials and threatened me for more money. Fortunately, Mr. Phong and Ms. Phuong stepped in to help; otherwise, I don\'t know how severe the consequences would have been. I am deeply grateful to both of them for their support.”'},
  'outcome': {'vi': 'Khôi phục quyền kiểm soát hồ sơ & xử lý minh bạch, an toàn', 'en': 'Recovered full case control & resolved paperwork safely and transparently'}},
 {'name': 'Anh Nguyen', 'date': {'vi': '28/02/2025', 'en': 'February 28, 2025'}, 'badge': 'VERIFIED CLIENT',
  'tag': {'vi': 'Hướng dẫn quy trình chi tiết', 'en': 'Detailed step-by-step guidance'},
  'short': {'vi': '“Chị hướng dẫn mình từng bước rõ ràng từ khi bắt đầu. Team chị Phương thật sự chuyên nghiệp và xuất sắc ❤️”', 'en': '“She guided me clearly step by step right from the very beginning. Ms. Phuong’s team is truly professional and outstanding ❤️”'},
  'text': {'vi': '“Mình được biết team chị Phương qua người quen giới thiệu. Chị hướng dẫn mình từng bước rõ ràng từ khi bắt đầu. Team chị Phương thật sự chuyên nghiệp và xuất sắc ❤️”',
           'en': '“I learned about Ms. Phuong’s team through an acquaintance\'s referral. She guided me clearly step by step right from the very beginning. Ms. Phuong’s team is truly professional and outstanding ❤️”'},
  'outcome': {'vi': 'Lộ trình rõ ràng từng bước ngay từ giai đoạn chuẩn bị ban đầu', 'en': 'Clear, structured roadmap from the initial preparation stage'}},
 {'name': 'Huy Tran', 'date': {'vi': '08/02/2025', 'en': 'February 8, 2025'}, 'badge': 'VERIFIED CLIENT',
  'tag': {'vi': 'Lộ trình cá nhân hóa', 'en': 'Personalized roadmap'},
  'short': {'vi': '“Rất an tâm khi làm việc với Phương và Du học cùng con.”', 'en': '“I feel completely confident working with Phuong and Du Hoc Cung Con.”'},
  'text': {'vi': '“Phương làm việc rất chuyên nghiệp, rõ ràng và tận tâm. Phương tìm hiểu hoàn cảnh, kế hoạch và mục tiêu của từng khách hàng và đưa ra hướng đi, lựa chọn tối ưu nhất cho từng bộ hồ sơ. Rất an tâm khi làm việc với Phương và Du học cùng con.”',
           'en': '“Phuong works very professionally, clearly, and dedicatedly. She takes the time to understand each client’s circumstances, plans, and goals to recommend the most optimal direction and options for every single application. I feel completely confident working with Phuong and Du Hoc Cung Con.”'},
  'outcome': {'vi': 'Giải pháp tối ưu hóa theo đúng kế hoạch & mục tiêu từng khách hàng', 'en': "Tailored strategy aligned with each client's specific goals and timeline"}},
]

def reviews_html(lang, n=3, full=False):
    out = []
    src = 'Facebook'
    for r in REVIEWS[:n]:
        initials = ''.join(w[0] for w in r['name'].split()[:2]).upper()
        quote = r['text'][lang] if full else r['short'][lang]
        outcome = f'<p class="outcome">{"Kết quả" if lang=="vi" else "Outcome"}: {e(r["outcome"][lang])}</p>' if full else ''
        out.append(f'''<article class="review"><div><span class="badge">{r["badge"]}</span> <span class="stars" aria-label="5/5">★★★★★</span></div>
<blockquote>{e(quote)}</blockquote>{outcome}
<div class="who"><span class="avatar" aria-hidden="true">{initials}</span><div><b>{e(r["name"])}</b>{e(r["tag"][lang])} · {src} · {r["date"][lang]}</div></div></article>''')
    return f'<div class="reviews{" full" if full else ""}">' + '\n'.join(out) + '</div>'

def reviews_carousel(lang, full=False, uid='rv'):
    """All reviews as an accessible looping carousel (JS-enhanced; scrollable list without JS)."""
    vi = lang == 'vi'
    src = 'Facebook'
    slides = []
    n = len(REVIEWS)
    for k, r in enumerate(REVIEWS):
        initials = ''.join(w[0] for w in r['name'].split()[:2]).upper()
        quote = r['text'][lang] if full else r['short'][lang]
        outcome = f'<p class="outcome">{"Kết quả" if vi else "Outcome"}: {e(r["outcome"][lang])}</p>' if full else ''
        slides.append(f'''<article class="review rv-slide" role="group" aria-roledescription="{"đánh giá" if vi else "slide"}" aria-label="{k + 1} / {n}"><div><span class="badge">{r["badge"]}</span> <span class="stars" role="img" aria-label="{"5 trên 5 sao" if vi else "5 out of 5 stars"}">★★★★★</span></div>
<blockquote>{e(quote)}</blockquote>{outcome}
<div class="who"><span class="avatar" aria-hidden="true">{initials}</span><div><b>{e(r["name"])}</b>{e(r["tag"][lang])} · {src} · {r["date"][lang]}</div></div></article>''')
    label = 'Đánh giá của khách hàng' if vi else 'Client reviews'
    prev_l = 'Đánh giá trước' if vi else 'Previous review'
    next_l = 'Đánh giá tiếp theo' if vi else 'Next review'
    return (f'<div class="rv-carousel{" full" if full else ""}" data-carousel role="region" aria-roledescription="carousel" aria-label="{label}" id="{uid}">'
            f'<div class="rv-viewport"><div class="rv-track" aria-live="off">{"".join(slides)}</div></div>'
            f'<div class="rv-controls"><button type="button" class="rv-prev" aria-controls="{uid}" aria-label="{prev_l}"><span aria-hidden="true">‹</span></button>'
            f'<div class="rv-dots"></div>'
            f'<button type="button" class="rv-next" aria-controls="{uid}" aria-label="{next_l}"><span aria-hidden="true">›</span></button></div></div>')

DISCLAIMER = {
 'vi': 'PN Immigration & Education Services LLC cung cấp dịch vụ hỗ trợ chuẩn bị hồ sơ di trú và tư vấn giáo dục. Chúng tôi không phải là công ty luật, không cung cấp tư vấn pháp lý và không đại diện pháp lý cho khách hàng. Quyết định xét duyệt cuối cùng thuộc thẩm quyền duy nhất của các cơ quan chính phủ Hoa Kỳ có thẩm quyền (USCIS, NVC, Lãnh sự quán Hoa Kỳ).',
 'en': 'PN Immigration & Education Services LLC provides immigration document preparation support and education consulting. We are not a law firm, do not provide legal advice, and do not provide legal representation. Final decisions rest solely with the competent U.S. government agencies (USCIS, NVC, U.S. Consulates).',
}
COMPLIANCE = {
 'vi': 'Cam kết tuân thủ: Du Học Cùng Con không khuyến khích bất kỳ hành vi lách luật nào. Đương đơn có trách nhiệm sử dụng đúng mục đích và tuân thủ các điều kiện của visa và tình trạng được cấp — với du học sinh F-1 là học tập toàn thời gian và chỉ làm việc khi được phép. Mọi hồ sơ phải trung thực, đúng quy định của USCIS và SEVP.',
 'en': 'Compliance commitment: Du Hoc Cung Con does not encourage any attempt to get around the rules. Applicants are responsible for using their visa and status for its intended purpose and following its conditions — for F-1 students, that means studying full-time and working only when authorized. Every filing must be truthful and comply with USCIS and SEVP requirements.',
}

def T(lang, a, b):
    return a if lang == 'vi' else b

def brand_alt():
    return 'Du Học Cùng Con | PN Immigration & Education Services'

def geo_line(lang):
    if lang == 'vi':
        return 'Du Học Cùng Con | PN Immigration & Education Services LLC – đăng ký hoạt động tại Georgia, chuyên chuẩn bị hồ sơ di trú và hỗ trợ sinh viên quốc tế F-1 trên toàn nước Mỹ.'
    return 'Du Hoc Cung Con | PN Immigration & Education Services LLC – registered in Georgia, specializing in immigration document preparation and F-1 international student support nationwide.'

def geo_p(lang, cls='geo-line'):
    return f'<p class="{cls}">{e(geo_line(lang))}</p>'

def cta_label(lang):
    return 'Đặt lịch hẹn' if lang == 'vi' else 'Book an appointment'

def cta_href(lang, anchor='dat-lich-hen'):
    return f'{url("contact", lang)}#{anchor}'

def office_link(cls=''):
    attr = f' class="{cls}"' if cls else ''
    return f'<a href="tel:{C["office_tel"]}"{attr}>{e(C["office"])}</a>'

def eyebrow(text):
    return f'<span class="eyebrow">{icon("plane", "ico plane")}{text}</span>'

def faq_block(lang, items):
    """items: list of (question, answer). Visible FAQ only; JSON-LD via faq_ld()."""
    if not items:
        return ''
    title = 'Câu hỏi thường gặp' if lang == 'vi' else 'Frequently asked questions'
    acc = []
    for i, (q, a) in enumerate(items):
        opened = ' open' if i == 0 else ''
        acc.append(
            f'<details class="faq-item"{opened}>'
            f'<summary>{e(q)}</summary><div class="faq-a"><p>{a}</p></div></details>'
        )
    return f'<div class="faq"><h2>{e(title)}</h2>{"".join(acc)}</div>'

def faq_ld(items):
    if not items:
        return ''
    import json
    ents = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]
    d = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': ents}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'

def data_table(headers, rows, note=None):
    th = ''.join(f'<th scope="col">{e(h)}</th>' for h in headers)
    trs = []
    for row in rows:
        trs.append('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>')
    note_html = f'<p class="table-note">{note}</p>' if note else ''
    return f'<div class="table-wrap"><table class="data"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>{note_html}'

def phone_pair(lang, kind='sms'):
    """Two-number popover rows for a messaging app."""
    office = C['msg1']
    other = C['msg2']
    if kind == 'sms':
        links = (C['sms_link'], C['sms_link2'])
        label = 'SMS'
    elif kind == 'wa':
        links = (C['wa_link_office'], C['wa_link'])
        label = 'WhatsApp'
    elif kind == 'viber':
        links = (C['viber_link'], C['viber_link2'])
        label = 'Viber'
    else:
        links = (C['zalo_link'], C['zalo_link2'])
        label = 'Zalo'
    rows = []
    tags = (T(lang, 'Văn phòng', 'Office'), T(lang, 'Tin nhắn', 'Messaging'))
    for num, href, tag in ((office, links[0], tags[0]), (other, links[1], tags[1])):
        extra = ''
        if kind == 'zalo':
            msg = T(lang, 'Đã sao chép số Zalo ', 'Zalo number copied: ') + num
            extra = f' <button type="button" class="copy-num" data-copy="{num}" data-copy-msg="{e(msg)}">{T(lang, "Sao chép", "Copy")}</button>'
        ext = ' target="_blank" rel="noopener"' if kind != 'sms' else ''
        rows.append(f'<li><a href="{href}"{ext}>{e(num)}</a> <span class="num-tag">{e(tag)}</span>{extra}</li>')
    return f'<ul class="num-list">{"".join(rows)}</ul>'

def dock_html(lang):
    def pop(kind, title):
        return (
            f'<div class="dock-pop" id="dock-{kind}" hidden role="dialog" aria-label="{e(title)}">'
            f'<p class="dock-pop-title">{e(title)}</p>{phone_pair(lang, kind)}'
            f'<button type="button" class="dock-close" aria-label="{T(lang, "Đóng", "Close")}">×</button></div>'
        )
    items = [
        ('sms', 'sms', 'SMS'),
        ('wa', 'wa', 'WhatsApp'),
        ('viber', 'viber', 'Viber'),
        ('zalo', 'zalo', 'Zalo'),
    ]
    btns = []
    for kind, ic, label in items:
        btns.append(
            f'<div class="dock-item">'
            f'<button type="button" class="dock-btn" data-dock="{kind}" aria-expanded="false" aria-controls="dock-{kind}" title="{e(label)}">{icon(ic)}<span class="dock-label">{e(label)}</span></button>'
            f'{pop(kind, label)}'
            f'</div>'
        )
    top = T(lang, 'Lên đầu trang', 'Back to top')
    return (
        f'<div class="dock" id="contact-dock" aria-label="{T(lang, "Liên hệ nhanh", "Quick contact")}">'
        + ''.join(btns)
        + f'<a class="dock-btn dock-top" href="#top" title="{e(top)}">{icon("arrow")}<span class="dock-label">{e(top)}</span></a>'
        + '</div>'
    )

def cta_band(lang, title=None, text=None):
    vi = lang == 'vi'
    title = title or ('Sẵn sàng đồng hành cùng Du Học Cùng Con?' if vi else 'Ready to get started with Du Hoc Cung Con?')
    text = text or ('Liên hệ với đội ngũ của chúng tôi ngay hôm nay để được hướng dẫn hồ sơ một cách trung thực và toàn diện.' if vi
                    else 'Reach out to our coordination team today for honest, step-by-step administrative support with your admission or form preparation process.')
    mid = 'SMS / Zalo / Viber / WhatsApp'
    return (
        '<section class="section"><div class="wrap"><div class="cta-band">'
        f'<div><h2>{e(title)}</h2><p>{e(text)}</p><div class="btn-row"><a class="btn btn-primary" href="{cta_href(lang)}">{cta_label(lang)}</a>'
        f'<a class="btn btn-ghost" href="{url("forms", lang)}">{"Mở hồ sơ theo dịch vụ" if vi else "Open a case by service"}</a></div></div>'
        '<div class="contacts">'
        f'<a href="tel:{C["office_tel"]}">{icon("phone")}<span>{C["office"]}<small>Office</small></span></a>'
        f'<a href="{C["wa_link_office"]}" target="_blank" rel="noopener">{icon("wa")}<span>{C["msg1"]}<small>{mid}</small></span></a>'
        f'<a href="{C["wa_link"]}" target="_blank" rel="noopener">{icon("chat")}<span>{C["msg2"]}<small>{mid}</small></span></a>'
        f'<a href="mailto:{C["email"]}">{icon("mail")}<span>{C["email"]}<small>Email</small></span></a>'
        '</div></div></div></section>'
    )

def svc_block(anchor, title, tag, cols):
    """cols: list of (heading, [items])"""
    inner = ''.join(f'<div><h4>{e(h)}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>' for h, items in cols)
    return f'<article class="svc" id="{anchor}"><header><h3>{e(title)}</h3><span class="tag">{e(tag)}</span></header><div class="cols">{inner}</div></article>'

def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><strong>{e(a)}</strong> {e(b) if b else ""}</li>' for a, b in items) + '</ol>'
