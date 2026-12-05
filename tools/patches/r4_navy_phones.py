from pathlib import Path
import ast, re

# --- non-attorney removals ---
subs = [
    ('tools/lib.py', [
        ('chuyên chuẩn bị hồ sơ di trú (non-attorney) và hỗ trợ', 'chuyên chuẩn bị hồ sơ di trú và hỗ trợ'),
        ('immigration document preparation (non-attorney) and F-1', 'immigration document preparation and F-1'),
    ]),
    ('tools/build.py', [
        ("'Immigration document preparation (non-attorney) and F-1 international student support. Registered in Georgia, serving clients nationwide.'",
         "'Immigration document preparation and F-1 international student support. Registered in Georgia, serving clients nationwide.'"),
        ('content="#0B2A6B"', 'content="#002868"'),
    ]),
    ('tools/pages_family.py', [
        ('hỗ trợ chuẩn bị hồ sơ bảo lãnh thân nhân (non-attorney) trên toàn nước Mỹ', 'hỗ trợ chuẩn bị hồ sơ bảo lãnh thân nhân trên toàn nước Mỹ'),
        ('helps prepare family sponsorship filings (non-attorney) nationwide', 'helps prepare family sponsorship filings nationwide'),
        ('hỗ trợ chuẩn bị Form I-130 (non-attorney) cho', 'hỗ trợ chuẩn bị Form I-130 cho'),
        ('helps prepare Form I-130 (non-attorney) for', 'helps prepare Form I-130 for'),
        ('hỗ trợ chuẩn bị đơn N-400 (non-attorney) và', 'hỗ trợ chuẩn bị đơn N-400 và'),
        ('helps prepare Form N-400 (non-attorney) and', 'helps prepare Form N-400 and'),
        ('chuẩn bị Form I-539 gia hạn lưu trú (non-attorney).', 'chuẩn bị Form I-539 gia hạn lưu trú.'),
        ('to request an extension of stay (non-attorney).', 'to request an extension of stay.'),
    ]),
    ('tools/pages_redesign.py', [
        ('hỗ trợ chuẩn bị hồ sơ (non-attorney).', 'hỗ trợ chuẩn bị hồ sơ.'),
        ('document preparation (non-attorney).', 'document preparation.'),
    ]),
    ('tools/faqs.py', [
        ('không phải công ty luật, không phải luật sư và không cung cấp đại diện pháp lý', 'không phải là công ty luật và không cung cấp đại diện pháp lý'),
        ('is not a law firm, is not an attorney, and does not provide legal representation', 'is not a law firm and does not provide legal representation'),
        ('Chúng tôi không phải luật sư và không đại diện pháp lý.', 'Chúng tôi không phải là công ty luật và không đại diện pháp lý.'),
        ('We are not attorneys and do not provide legal representation.', 'We are not a law firm and do not provide legal representation.'),
        ('Does Du Hoc Cung Con file the petition at USCIS on my behalf as an attorney?', 'Does Du Hoc Cung Con file the petition at USCIS on my behalf?'),
    ]),
]
for f, pairs in subs:
    p = Path(f); t = p.read_text()
    for o, n in pairs:
        assert o in t, (f, o)
        t = t.replace(o, n)
    if f.endswith('.py'):
        ast.parse(t)
    p.write_text(t)
    print('patched', f)

# --- contact info phones ---
p = Path('tools/pages_contact.py'); t = p.read_text()
old = '''<li>{icon("phone")}<div><b>Office</b><a href="tel:{C["office_tel"]}">{C["office"]}</a></div></li>
<li>{icon("sms")}<div><b>SMS / Zalo / Viber / WhatsApp</b>
<div class="msg-row">
<a href="{C["sms_link"]}">{icon("sms")} {C["msg1"]}</a>
<a href="{C["sms_link2"]}">{icon("sms")} {C["msg2"]}</a>
<a href="{C["wa_link_office"]}" target="_blank" rel="noopener">{icon("wa")} WhatsApp</a>
<a href="{C["wa_link"]}" target="_blank" rel="noopener">{icon("wa")}</a>
<a href="{C["viber_link"]}">{icon("viber")} Viber</a>
<a href="{C["zalo_link"]}" target="_blank" rel="noopener" data-copy="{C["msg1"]}" data-copy-msg="{T("Đã sao chép số Zalo ", "Zalo number copied: ")}{C["msg1"]}">{icon("zalo")} Zalo</a>
</div></div></li>'''
new = '''<li>{icon("phone")}<div><b>Office</b><a class="tel" href="tel:{C["office_tel"]}">{C["office"]}</a></div></li>
<li>{icon("sms")}<div><b>SMS / Zalo / Viber / WhatsApp</b>
<div class="msg-block">
<div class="msg-item"><a class="tel" href="tel:{C["msg1_tel"]}">{C["msg1"]}</a>
<div class="msg-pills">
<a href="{C["sms_link"]}">{icon("sms")} SMS</a>
<a href="{C["wa_link_office"]}" target="_blank" rel="noopener">{icon("wa")} WhatsApp</a>
<a href="{C["viber_link"]}">{icon("viber")} Viber</a>
<a href="{C["zalo_link"]}" target="_blank" rel="noopener" data-copy="{C["msg1"]}" data-copy-msg="{T("Đã sao chép số Zalo ", "Zalo number copied: ")}{C["msg1"]}">{icon("zalo")} Zalo</a>
</div></div>
<div class="msg-item"><a class="tel" href="tel:{C["msg2_tel"]}">{C["msg2"]}</a>
<div class="msg-pills">
<a href="{C["sms_link2"]}">{icon("sms")} SMS</a>
<a href="{C["wa_link"]}" target="_blank" rel="noopener">{icon("wa")} WhatsApp</a>
<a href="{C["viber_link2"]}">{icon("viber")} Viber</a>
<a href="{C["zalo_link2"]}" target="_blank" rel="noopener" data-copy="{C["msg2"]}" data-copy-msg="{T("Đã sao chép số Zalo ", "Zalo number copied: ")}{C["msg2"]}">{icon("zalo")} Zalo</a>
</div></div>
</div></div></li>'''
assert old in t, 'contact info block not found'
t = t.replace(old, new)
ast.parse(t); p.write_text(t); print('contact phones ok')

# footer office links: add tel class on light legal block only
p = Path('tools/build.py'); t = p.read_text()
t = t.replace('Office: {office_link()}.', 'Office: {office_link("tel")}.')
# keep foot-band numbers consistent typography
t = t.replace('<a href="tel:{C["msg1_tel"]}">{C["msg1"]}</a> · <a href="tel:{C["msg2_tel"]}">{C["msg2"]}</a>',
              '<a class="tel" href="tel:{C["msg1_tel"]}">{C["msg1"]}</a> · <a class="tel" href="tel:{C["msg2_tel"]}">{C["msg2"]}</a>')
t = t.replace('<a href="tel:{C["office_tel"]}">{icon("phone")} Office {C["office"]}</a>',
              '<a class="tel" href="tel:{C["office_tel"]}">{icon("phone")} Office {C["office"]}</a>')
ast.parse(t); p.write_text(t); print('footer/topbar phones ok')
