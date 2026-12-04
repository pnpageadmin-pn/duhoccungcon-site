"""Shared page helpers + service catalogue. Copy comes from the existing duhoccungcon.com pages."""
from lib import *

def hero(lang, title, lead='', crumbs=None):
    cr = ''
    if crumbs:
        home = 'TRANG CHỦ' if lang == 'vi' else 'HOME'
        parts = [f'<a href="{url("home", lang)}">{home}</a>'] + [f'<a href="{u}">{e(t)}</a>' if u else e(t) for t, u in crumbs]
        cr = '<nav class="crumbs" aria-label="breadcrumb">' + ' > '.join(parts) + '</nav>'
    return f'<section class="page-hero"><div class="wrap">{cr}<h1>{e(title)}</h1>' + (f'<p class="lead">{lead}</p>' if lead else '') + '</div></section>'

def sec(inner, cls='', narrow=False, id=None):
    return f'<section class="section {cls}"' + (f' id="{id}"' if id else '') + f'><div class="wrap{" narrow" if narrow else ""}">{inner}</div></section>'

SERVICES = [
 ('family', '🏛️', 'imm', 'Bảo lãnh thân nhân', 'Chuẩn bị hồ sơ bảo lãnh cha mẹ, vợ/chồng, con cái, anh chị em (I-130, K-1, I-485, N-400).',
  'Family Sponsorship', 'Form preparation for parent, spouse, child and sibling petitions (I-130, K-1, I-485, N-400).'),
 ('student', '🎓', 'edu', 'Hỗ trợ du học sinh tại Mỹ', 'Ghi danh & xin Form I-20, chuyển đổi sang F-1, giấy phép làm việc CPT/OPT cho sinh viên đang ở Mỹ.',
  'International Student Support', 'Admissions & Form I-20, onshore change of status to F-1, CPT/OPT work authorization for students in the U.S.'),
 ('transfer', '🔄', 'edu', 'Chuyển trường & SEVIS', 'Hỗ trợ chuyển trường tại Mỹ (SEVIS Transfer) trực tuyến, đúng thời hạn cho sinh viên F-1.',
  'School Transfer & SEVIS', 'Online SEVIS transfer support so F-1 students can change schools on time and stay in status.'),
 ('reinstatement', '🛡️', 'edu', 'Khôi phục tình trạng F-1', 'Chuẩn bị hồ sơ I-539 xin khôi phục tình trạng F-1 khi SEVIS bị chấm dứt.',
  'F-1 Reinstatement', 'Form I-539 packet preparation for students whose SEVIS record was terminated.'),
 ('records', '📂', 'imm', 'Trích lục hồ sơ di trú', 'Xin bản sao hồ sơ di trú (FOIA) để kiểm tra lịch sử nộp đơn, minh bạch và phòng tránh lừa đảo.',
  'Immigration Record Retrieval', 'FOIA requests for your immigration file: verify your filing history and protect against fraud.'),
 ('n400', '🇺🇸', 'imm', 'Thi quốc tịch (N-400)', 'Điền đơn N-400 và tài liệu ôn 100 câu hỏi lịch sử & công dân Mỹ.', None, None),
 ('marriage', '💍', 'imm', 'Bảo lãnh vợ chồng, hôn phu/hôn thê', 'Hồ sơ bảo lãnh kết hôn và visa hôn phu/hôn thê (K-1).', None, None),
 ('parents', '👪', 'imm', 'Bảo lãnh cha mẹ', 'Công dân Mỹ từ 21 tuổi bảo lãnh cha mẹ (diện IR-5).', None, None),
 ('siblings', '🤝', 'imm', 'Bảo lãnh anh chị em', 'Hồ sơ bảo lãnh anh chị em ruột (diện F4) và gia đình đi kèm.', None, None),
 ('i94', '🗓️', 'imm', 'Gia hạn I-94', 'Gia hạn thời gian lưu trú hợp pháp tại Mỹ.', None, None),
 ('translation', '📝', 'imm', 'Dịch thuật giấy tờ', 'Dịch giấy tờ sang tiếng Anh theo yêu cầu của USCIS và nhà trường.', None, None),
 ('withchild', '🏫', 'edu', 'Du học cùng con', 'Chương trình du học cho cả gia đình: phụ huynh học, con đi học tại Mỹ.', None, None),
 ('i130', '📄', 'imm', None, None, 'Petition for Alien Relative (I-130)', 'Petitions for a spouse, parents or children by U.S. citizens and permanent residents.'),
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
<div><b><span class="stars">★★★★★</span></b>{"100% khách hàng giới thiệu trên Facebook" if vi else "100% Recommend on Facebook"}</div>
<div><b>60+</b>{"cơ sở đào tạo ủy quyền tuyển sinh" if vi else "U.S. institutions authorize us to recruit"}</div>
<div><b>Georgia, USA</b>{"Đăng ký hoạt động hợp pháp tại Mỹ" if vi else "Legally registered U.S. company"}</div>
<div><b>{"50 tiểu bang" if vi else "50 states"}</b>{"Hỗ trợ trực tuyến trên toàn nước Mỹ" if vi else "Remote support nationwide"}</div></div>'''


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
