"""Shared page helpers + service catalogue. Copy comes from the existing duhoccungcon.com pages."""
from lib import *

def hero(lang, title, lead='', crumbs=None, cls=''):
    cr = ''
    if crumbs:
        home = 'TRANG CHỦ' if lang == 'vi' else 'HOME'
        parts = [f'<a href="{url("home", lang)}">{home}</a>'] + [f'<a href="{u}">{e(t)}</a>' if u else e(t) for t, u in crumbs]
        cr = '<nav class="crumbs" aria-label="breadcrumb">' + ' > '.join(parts) + '</nav>'
    klass = 'page-hero' + (f' {cls}' if cls else '')
    return f'<section class="{klass}"><div class="wrap">{cr}<h1>{e(title)}</h1>' + (f'<p class="lead">{lead}</p>' if lead else '') + '</div></section>'

def sec(inner, cls='', narrow=False, id=None):
    return f'<section class="section {cls}"' + (f' id="{id}"' if id else '') + f'><div class="wrap{" narrow" if narrow else ""}">{inner}</div></section>'

SERVICES = [
 ('family', '🏛️', 'imm', 'Bảo lãnh thân nhân', 'Chuẩn bị hồ sơ bảo lãnh cha mẹ, vợ/chồng, con cái, anh chị em (I-130, K-1, I-485, N-400).',
  'Family Sponsorship', 'Form preparation for parent, spouse, child and sibling petitions (I-130, K-1, I-485, N-400).'),
 ('student', '🎓', 'edu', 'Hỗ trợ du học sinh tại Mỹ', 'Ghi danh & xin Form I-20, chuyển đổi sang F-1, giấy phép làm việc CPT/OPT cho sinh viên đang ở Mỹ.',
  'International Student Support', 'Admissions & Form I-20, onshore change of status to F-1, CPT/OPT work authorization for students in the U.S.'),
 ('transfer', '🔄', 'edu', 'Chuyển trường & SEVIS', 'Hỗ trợ chuyển trường tại Mỹ (SEVIS Transfer) trên toàn nước Mỹ, đúng thời hạn cho sinh viên F-1.',
  'School Transfer & SEVIS', 'SEVIS transfer support across the United States so F-1 students can change schools on time and stay in status.'),
 ('reinstatement', '🛡️', 'edu', 'Khôi phục tình trạng F-1', 'Chuẩn bị hồ sơ I-539 xin khôi phục tình trạng F-1 khi SEVIS bị chấm dứt.',
  'F-1 Reinstatement', 'Form I-539 packet preparation for students whose SEVIS record was terminated.'),
 ('hardship', '💼', 'edu', 'Giấy phép làm việc khi khó khăn tài chính', 'Form I-765 diện (c)(3)(iii) cho sinh viên F-1 gặp biến cố tài chính ngoài tầm kiểm soát.',
  'Economic hardship work permit', 'Form I-765 category (c)(3)(iii) for F-1 students facing unforeseen financial hardship.'),
 ('i130', '📄', 'imm', 'Đơn I-130 (Bảo lãnh người thân)', 'Chuẩn bị Form I-130 cho vợ/chồng, cha mẹ, con cái hoặc anh chị em, tùy điều kiện của người bảo lãnh.',
  'Petition for Alien Relative (I-130)', 'Form I-130 preparation for a spouse, parent, child, or sibling, depending on the petitioner’s eligibility.'),
 ('n400', '🇺🇸', 'imm', 'Thi quốc tịch (N-400)', 'Điền đơn N-400 và tài liệu ôn 100 câu hỏi lịch sử & công dân Mỹ.',
  'Naturalization (N-400)', 'Form N-400 preparation and study materials for the 100 civics questions.'),
 ('i94', '🗓️', 'imm', 'Gia hạn I-94', 'Kiểm tra I-94 và chuẩn bị đơn gia hạn lưu trú (thường là Form I-539).',
  'I-94 extension', 'Review your I-94 and prepare an extension-of-stay filing (often Form I-539).'),
 ('translation', '📝', 'imm', 'Dịch thuật giấy tờ', 'Dịch giấy tờ sang tiếng Anh theo yêu cầu của USCIS và nhà trường.',
  'Document translation', 'English translations of documents as required by USCIS and schools.'),
 ('withchild', '🏫', 'edu', 'Du học cùng con', 'Phụ huynh theo học tại Mỹ, con đồng hành và có thể học trường công lập khi đủ điều kiện.',
  'Study with your child', 'A parent studies in the U.S. while a child accompanies them and may attend public school when eligible.'),
 ('partners', '🏅', 'edu', 'Trường đối tác & đại diện tuyển sinh', 'Đại diện tuyển sinh ủy quyền của nhiều trường ngôn ngữ, cao đẳng, đại học tại Mỹ.',
  'Partner Schools & Authorized Representation', 'Authorized recruitment representative for language schools, colleges and universities in the U.S.'),
]

def svc_cards(lang, ids=None, group=None):
    out = []
    for sid, ic, grp, vt, vd, et, ed in SERVICES:
        t, d = (vt, vd) if lang == 'vi' else (et, ed)
        if not t: continue
        if ids and sid not in ids: continue
        if group and grp != group: continue
        out.append(f'<a class="card" href="{url(sid, lang)}"><div class="icon-badge" aria-hidden="true">{ic}</div><h3>{e(t)}</h3><p class="muted">{e(d)}</p><span class="more">{"Xem chi tiết →" if lang=="vi" else "Learn more →"}</span></a>')
    return ''.join(out)

def trust_strip(lang):
    vi = lang == 'vi'
    return f'''<div class="trust">
<div><b><span class="stars">★★★★★</span></b>{"Được gia đình Việt tin chọn và giới thiệu" if vi else "Trusted and recommended by Vietnamese families"}</div>
<div><b>60+</b>{"cơ sở đào tạo ủy quyền tuyển sinh" if vi else "U.S. institutions authorize us to recruit"}</div>
<div><b>Georgia, USA</b>{"Đăng ký hoạt động hợp pháp tại Mỹ" if vi else "Legally registered U.S. company"}</div>
<div><b>{"50 tiểu bang" if vi else "50 states"}</b>{"Hỗ trợ trên toàn nước Mỹ" if vi else "Support across the United States"}</div></div>'''


def finish_service(lang, pid, body, title, desc, **kw):
    """Append FAQ + CTA and return a page dict with FAQPage JSON-LD."""
    items = None
    try:
        from faqs import FAQS
        items = FAQS(lang).get(pid) or []
    except Exception:
        items = []
    if items:
        body += sec(faq_block(lang, items))
    body += cta_band(lang)
    out = {'title': title, 'desc': desc, 'body': body, 'ld': faq_ld(items)}
    out.update(kw)
    return out
