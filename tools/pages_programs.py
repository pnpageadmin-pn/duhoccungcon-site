"""WB-15: the 8 "Chương trình học" (Programs) pages, VI + EN, on one shared 6-part template.

Template: hero (H1 + lead + red CTA) -> suitable students & highlights (2-3 columns) ->
rules & key knowledge (cards) -> optional extra block (e.g. comparison table) ->
Du Học Cùng Con support steps -> related links + FAQ (FAQPage JSON-LD) -> bottom CTA band with the
2 Google Form buttons (new I-20 / school transfer). The site footer carries the only disclaimer.
"""
from pages_base import *
from pages_redesign import art_links

# Menu order (dropdown + footer). Labels per the owner's brief.
PROGRAMS = [
    ('p_companion', 'Chương trình Du Học Cùng Con', 'Du Hoc Cung Con Companion Program'),
    ('p_esl', 'Anh ngữ Du học F-1 (ESL)', 'ESL English Programs'),
    ('p_cc22', 'Cao đẳng Cộng đồng 2+2', '2+2 Community College'),
    ('p_affordable', 'F-1 Học phí Tiết kiệm', 'Affordable F-1 Programs'),
    ('p_hybrid', 'F-1 Hybrid Linh hoạt', 'Flexible Hybrid F-1'),
    ('p_day1cpt', 'F-1 Day 1 CPT (Vừa học vừa làm)', 'F-1 Day 1 CPT Programs'),
    ('p_transfer', 'Chuyển trường & Giữ F-1', 'F-1 School Transfer (SEVIS)'),
    ('p_reinstate', 'Hỗ trợ Khôi phục F-1', 'F-1 Reinstatement Support'),
]
PROGRAM_PIDS = [p for p, _, _ in PROGRAMS]

def prog_label(pid, lang):
    for p, vi, en in PROGRAMS:
        if p == pid:
            return vi if lang == 'vi' else en
    return pid

def _form(name):
    for ic, n, d, u in FORMS:
        if n == name:
            return u
    raise KeyError(name)

def form_buttons(lang):
    """The 2 bottom-CTA actions (owner, 2026-12-07). URLs come from lib.FORMS."""
    T = lambda a, b: a if lang == 'vi' else b
    items = [
        ('pg-btn-red', _form('F-1 Visa & Admissions'), T('Nộp hồ sơ xin I-20 mới', 'Apply for a New I-20'), T('Lần đầu xin học tại Mỹ', 'First-time admission')),
        ('pg-btn-navy', _form('School Transfer Form'), T('Làm hồ sơ chuyển trường', 'Start a School Transfer'), T('Đang học, muốn chuyển trường', 'Already studying, want to transfer')),
    ]
    return '<div class="pg-actions">' + ''.join(
        f'<a class="pg-btn {c}" href="{u}" target="_blank" rel="noopener"><b>{e(t)} <span aria-hidden="true">↗</span></b><small>{e(s)}</small></a>'
        for c, u, t, s in items) + '</div>'

def hero_cta_label(lang):
    return 'Nhận Danh Sách Trường & Đặt Lịch Hẹn' if lang == 'vi' else 'Get a School List & Book an Appointment'

def _ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

SITS_SCHOOLS = 'https://studyinthestates.dhs.gov/school-search'

def sevp_line(lang):
    return ('Tất cả chương trình đều tuân thủ quy định F-1 của cơ quan di trú Hoa Kỳ; mọi trường liên kết đều thuộc danh sách trường được SEVP chứng nhận (SEVP-Certified School) của Bộ An ninh Nội địa Hoa Kỳ (DHS).'
            if lang == 'vi' else
            'Every program follows U.S. immigration (DHS/USCIS) rules for F-1 students, and every school we work with is on the SEVP-Certified School list of the U.S. Department of Homeland Security (DHS).')

def sevp_strip(lang):
    T = lambda a, b: a if lang == 'vi' else b
    return (f'<div class="pg-trust"><div class="wrap"><span class="pg-trust-badge" aria-hidden="true">✓ SEVP</span>'
            f'<p><strong>{T("Tuân thủ quy định F-1 · Trường được SEVP chứng nhận", "F-1 compliant · SEVP-certified schools")}</strong> {e(sevp_line(lang))} '
            f'<a href="{SITS_SCHOOLS}" target="_blank" rel="noopener">{T("Tra cứu trên Study in the States (DHS)", "Check on Study in the States (DHS)")} ↗</a></p></div></div>')

def sevp_faq(lang):
    if lang == 'vi':
        return ('Trường mà Du Học Cùng Con giới thiệu có được SEVP chứng nhận không?',
                'Có. Tất cả chương trình đều tuân thủ quy định F-1 của cơ quan di trú Hoa Kỳ (DHS/USCIS), và mọi trường liên kết đều thuộc danh sách trường được SEVP chứng nhận (SEVP-Certified School) của Bộ An ninh Nội địa Hoa Kỳ (DHS). Chỉ trường được SEVP chứng nhận mới được cấp Form I-20 cho sinh viên F-1. Bạn có thể tự kiểm tra tên trường trên công cụ School Search của Study in the States (studyinthestates.dhs.gov). Quyết định nhập học vẫn thuộc về nhà trường.')
    return ('Are the schools Du Hoc Cung Con works with SEVP-certified?',
            'Yes. Every program follows U.S. immigration (DHS/USCIS) rules for F-1 students, and every school we work with is on the SEVP-Certified School list of the U.S. Department of Homeland Security (DHS). Only SEVP-certified schools may issue Form I-20 to F-1 students. You can verify any school yourself with the Study in the States School Search tool (studyinthestates.dhs.gov). Admission decisions remain with the school.')

def program_page(lang, pid, d):
    d = dict(d, faq=list(d['faq']) + [sevp_faq(lang)])
    T = lambda a, b: a if lang == 'vi' else b
    crumbs = (f'<nav class="crumbs" aria-label="breadcrumb"><a href="{url("home", lang)}">{T("TRANG CHỦ", "HOME")}</a> > '
              f'<a href="{url("programs", lang)}">{T("Chương trình học", "Programs")}</a> > {e(prog_label(pid, lang))}</nav>')
    body = (f'<section class="page-hero pg-hero"><div class="wrap">{crumbs}<h1>{e(d["h1"])}</h1><p class="lead">{d["lead"]}</p>'
            f'<div class="btn-row"><a class="btn btn-primary pg-hero-cta" href="{cta_href(lang)}">{e(hero_cta_label(lang))}</a></div></div></section>')
    body += sevp_strip(lang)
    # 2. suitable students & highlights
    s2 = d['s2']
    cols = ''.join(f'<article class="pg-col"><span class="pg-ic" aria-hidden="true">{ic}</span><h3>{e(h)}</h3>{_ul(items)}</article>' for ic, h, items in s2['cols'])
    ncls = 'pg-cols-2' if len(s2['cols']) == 2 else 'pg-cols-3'
    body += sec(f'<div class="pg-head">{eyebrow(e(s2["eyebrow"]))}<h2>{e(s2["h2"])}</h2>' + (f'<p>{s2["intro"]}</p>' if s2.get('intro') else '') +
                f'</div><div class="pg-cols {ncls}">{cols}</div>')
    # 3. rules & key knowledge
    s3 = d['s3']
    cards = ''.join(f'<article class="pg-card"><h3>{e(h)}</h3>{inner if inner.startswith("<") else f"<p>{inner}</p>"}</article>' for h, inner in s3['cards'])
    body += sec(f'<div class="pg-head">{eyebrow(e(s3["eyebrow"]))}<h2>{e(s3["h2"])}</h2>' + (f'<p>{s3["intro"]}</p>' if s3.get('intro') else '') +
                f'</div><div class="pg-cards">{cards}</div>' + (f'<p class="table-note">{s3["note"]}</p>' if s3.get('note') else ''), 'alt')
    if d.get('extra'):
        body += sec(d['extra'])
    # 4. support process
    s4 = d['s4']
    st = ''.join(f'<li><strong>{e(a)}</strong>{b}</li>' for a, b in s4['steps'])
    body += sec(f'<div class="pg-head">{eyebrow(e(T("Quy trình hỗ trợ", "How we support you")))}<h2>{e(s4["h2"])}</h2>' + (f'<p>{s4["intro"]}</p>' if s4.get('intro') else '') +
                f'</div><ol class="pg-steps pg-steps-{len(s4["steps"])}">{st}</ol>', 'alt' if d.get('extra') else '')
    # related + FAQ
    rel = ''.join(f'<a href="{url(p, lang)}">{e(prog_label(p, lang))}</a>' for p in PROGRAM_PIDS if p != pid)
    rel += ''.join(f'<a href="{u}">{e(t)}</a>' for u, t in d.get('more_links', []))
    arts = art_links(lang, d.get('articles', []))
    body += sec(f'<div class="pg-related"><h2 class="pg-h2-sm">{T("Chương trình & dịch vụ liên quan", "Related programs & services")}</h2><div class="toc">{rel}</div>'
                + (f'<h3>{T("Bài viết hữu ích", "Helpful articles")}</h3>{arts}' if arts else '') + '</div>' + faq_block(lang, [(q, e(a)) for q, a in d['faq']]), 'alt' if not d.get('extra') else '')
    # 5. bottom CTA band (the 2 Google Form actions)
    c = d['cta']
    body += sec(f'<div class="pg-cta"><div class="pg-cta-text"><h2>{e(c["h2"])}</h2><p>{e(c["p"])}</p></div>{form_buttons(lang)}'
                '</div>')
    return {'title': d['title'], 'desc': d['desc'], 'body': body, 'ld': faq_ld(d['faq']), 'h1': d['h1']}
