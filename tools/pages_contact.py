"""Contact (FormSubmit intake + Google Forms), Thank-you, Privacy, Terms."""
from pages_base import *

FORMSUBMIT = 'https://formsubmit.co/info@duhoccungcon.com'

# Auto-reply to the customer (FormSubmit _autoresponse: plain text; line breaks kept via the textarea? no -> use &#10; entities)
AUTO_VI = 'Chào bạn / Hello,\n\nBạn đã gửi Form Yêu Cầu Dịch Vụ. / You have submitted the Service Request form.\n\nĐây là các thông tin bạn đã gửi. / Below is the information you have provided.\n\nBạn có thể liên lạc với PN bằng cách trả lời email này. / You can contact PN by replying to this email.\n\nCảm ơn bạn! / Thank you for your business!\n\nSincerely,\n\n------------------------------------------\nPN Immigration & Education Services LLC\n📍 8735 Dunwoody Place #12061, Atlanta, GA 30350\n📞 Office +1 (470) 760-6398\nSMS/WhatsApp | Zalo | Viber: +1 (470) 760-6398 | +1 (657) 263-6754\n✉️ info@duhoccungcon.com\n🌐 www.duhoccungcon.com'
AUTO_EN = 'Hello / Chào bạn,\n\nYou have submitted the Service Request form. / Bạn đã gửi Form Yêu Cầu Dịch Vụ.\n\nBelow is the information you have provided. / Đây là các thông tin bạn đã gửi.\n\nYou can contact PN by replying to this email. / Bạn có thể liên lạc với PN bằng cách trả lời email này.\n\nThank you for your business! / Cảm ơn bạn!\n\nSincerely,\n\n------------------------------------------\nPN Immigration & Education Services LLC\n📍 8735 Dunwoody Place #12061, Atlanta, GA 30350\n📞 Office +1 (470) 760-6398\nSMS/WhatsApp | Zalo | Viber: +1 (470) 760-6398 | +1 (657) 263-6754\n✉️ info@duhoccungcon.com\n🌐 www.duhoccungcon.com'

# 50 U.S. states + District of Columbia, English names, alphabetical (contact intake).
US_STATES = [
    'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado',
    'Connecticut', 'Delaware', 'District of Columbia', 'Florida', 'Georgia',
    'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky',
    'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota',
    'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire',
    'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota',
    'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island',
    'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont',
    'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming',
]

def contact(lang, base_url):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    svc_opts = [T('Yêu cầu chung', 'General inquiry'), T('Bảo lãnh thân nhân / kết hôn', 'Family / marriage petition'), T('Thi quốc tịch (N-400)', 'Naturalization (N-400)'),
                T('Xin I-20 / chuyển đổi sang F-1', 'Form I-20 / change of status to F-1'), T('Chuyển trường SEVIS', 'School transfer (SEVIS)'), T('Khôi phục tình trạng F-1', 'F-1 reinstatement'),
                T('Giấy phép làm việc & SSN', 'Work permit & SSN'), T('Gia hạn I-94', 'I-94 extension'), T('Hỗ trợ lấy I-94 mới nhất', 'Help getting my most recent I-94'), T('Dịch thuật giấy tờ', 'Document translation'), T('Khác', 'Other')]
    thanks_url = base_url + url('thanks', lang)
    radios = ''.join(f'<label><input type="radio" name="Cách liên hệ mong muốn / Preferred contact method" value="{v}"{" checked" if i == 0 else ""}> {v}</label>' for i, v in enumerate([T("Điện thoại", "Phone"), "Zalo", "WhatsApp", "Email"]))
    opts = ''.join(f'<option>{e(o)}</option>' for o in svc_opts)
    live_opts = [
        (T('Tôi đang ở Mỹ', 'I’m in the U.S.'), 'state'),
        (T('Tôi đang ở Việt Nam', 'I’m in Vietnam'), ''),
        (T('Tôi đang ở nước khác', 'I’m in another country'), 'country'),
    ]
    live_html = ''.join(
        f'<option value="{e(lab)}"' + (f' data-show="{show}"' if show else '') + f'>{e(lab)}</option>'
        for lab, show in live_opts
    )
    state_html = ''.join(f'<option value="{e(s)}">{e(s)}</option>' for s in US_STATES)
    form = f'''<form id="intake" class="form" action="{FORMSUBMIT}" method="POST" accept-charset="UTF-8">
<h2 class="form-title">{T("Gửi Yêu Cầu Dịch Vụ", "Submit a Service Request")}</h2>
<p class="muted small">{T("Để lại thông tin, đội ngũ Du Học Cùng Con sẽ liên hệ để trao đổi và hướng dẫn lộ trình chi tiết cho bạn.", "Leave your details and our team will contact you to discuss your situation and next steps.")}</p>
<input type="hidden" name="_subject" value="Yêu cầu dịch vụ mới / New Service Request – Du Học Cùng Con">
<input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_next" value="{thanks_url}">
<input type="hidden" name="_autoresponse" value="{e(AUTO_VI if vi else AUTO_EN)}">
<div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
<div class="row two"><div class="field"><label for="f-name">{T("Họ và tên", "Full name")} <span class="req">*</span></label><input id="f-name" name="Họ và tên / Full name" required autocomplete="name"></div>
<div class="field"><label for="f-phone">{T("Số điện thoại", "Phone")} <span class="req">*</span></label><input id="f-phone" name="Số điện thoại / Phone" type="tel" required autocomplete="tel" placeholder="+1 …"></div></div>
<div class="row two"><div class="field"><label for="f-email">Email <span class="req">*</span></label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="f-location">{T("Bạn đang sinh sống ở đâu?", "Where do you live?")} <span class="req">*</span></label>
<select id="f-location" name="Nơi sinh sống / Where you live" required data-live-where>
<option value="" disabled selected>{T("— Chọn —", "— Select —")}</option>
{live_html}
</select></div></div>
<div class="field is-conditional" id="field-state">
<label for="f-state">{T("Bang (tiểu bang)", "State")} <span class="req">*</span></label>
<select id="f-state" name="Bang / State" required autocomplete="address-level1">
<option value="" disabled selected>{T("— Chọn bang —", "— Select a state —")}</option>
<option value="N/A">{T("N/A — không ở Mỹ", "N/A — not in the U.S.")}</option>
{state_html}
</select>
<p class="field-hint noscript-hint">{T("Chọn “N/A — không ở Mỹ” nếu bạn không sống tại Hoa Kỳ.", "Choose “N/A — not in the U.S.” if you do not live in the United States.")}</p>
</div>
<div class="field is-conditional" id="field-country">
<label for="f-country">{T("Tên quốc gia", "Country")} <span class="req">*</span></label>
<input id="f-country" name="Quốc gia / Country" type="text" autocomplete="country-name">
<p class="field-hint noscript-hint">{T("Chỉ điền nếu bạn đang ở nước khác (không phải Mỹ hoặc Việt Nam).", "Fill in only if you live in a country other than the U.S. or Vietnam.")}</p>
</div>
<div class="field"><label for="f-service">{T("Dịch vụ quan tâm", "Service of interest")} <span class="req">*</span></label><select id="f-service" name="Dịch vụ quan tâm / Service of interest" required data-service-select><option value="">{T("— Chọn dịch vụ —", "— Select a service —")}</option>{opts}</select></div>
<fieldset class="field"><legend data-for="contact_method">{T("Cách liên hệ mong muốn", "Preferred contact method")}</legend><div class="radios">{radios}</div></fieldset>
<div class="field"><label for="f-message">{T("Nội dung cần hỗ trợ", "How can we help?")}</label><textarea id="f-message" name="Nội dung cần hỗ trợ / How can we help?" placeholder="{T("Tình trạng hiện tại, mục tiêu, thời hạn cần lưu ý…", "Your current status, goals, any deadlines…")}"></textarea></div>
<label class="consent"><input type="checkbox" name="Đồng ý nhận SMS / SMS consent" value="yes"> <span>{T("Tôi đồng ý nhận tin nhắn SMS từ PN Immigration & Education Services LLC liên quan đến yêu cầu đặt lịch hẹn, lịch hẹn và cập nhật dịch vụ. Có thể áp dụng phí tin nhắn; trả lời STOP để hủy.", "I agree to receive SMS messages from PN Immigration & Education Services LLC about my inquiry, appointments, and service updates. Message rates may apply; reply STOP to opt out.")}</span></label>
<label class="consent"><input type="checkbox" name="Đã đọc chính sách bảo mật / Privacy policy acknowledged" value="yes" required> <span>{T("Tôi đã đọc", "I have read the")} <a href="{url("privacy", lang)}">{T("Chính sách bảo mật", "Privacy Policy")}</a> {T("và hiểu rằng PN Immigration & Education Services LLC không phải là công ty luật.", "and understand that PN Immigration & Education Services LLC is not a law firm.")} <span class="req">*</span></span></label>
<div class="btn-row"><button class="btn btn-primary" type="submit" data-label="{T("Gửi yêu cầu", "Send request")}" data-sending="{T("Đang gửi…", "Sending…")}">{T("Gửi yêu cầu", "Send request")}</button></div>
<p class="form-note">{T("Biểu mẫu được gửi qua dịch vụ FormSubmit tới hộp thư info@duhoccungcon.com. Nếu biểu mẫu không gửi được, vui lòng gọi số Office +1 (470) 760-6398 hoặc gửi email tới info@duhoccungcon.com.", "This form is delivered by FormSubmit to info@duhoccungcon.com. If it doesn’t go through, please call our Office number +1 (470) 760-6398 or email info@duhoccungcon.com.")}</p>
</form>'''
    info = f'''<div class="card"><h3>{T("Liên hệ trực tiếp", "Contact us directly")}</h3><ul class="info-list">
<li>{icon("phone")}<div><b>Office</b><a class="tel" href="tel:{C["office_tel"]}">{C["office"]}</a></div></li>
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
</div></div></li>
<li id="zalo" hidden></li>
<li>{icon("mail")}<div><b>Email</b><a href="mailto:{C["email"]}">{C["email"]}</a></div></li>
<li>{icon("pin")}<div><b>{T("Địa chỉ đăng ký kinh doanh (Hoa Kỳ)", "Principal office (USA)")}</b>{C["addr1"]}, {C["addr2"]}</div></li>
<li>{icon("pin")}<div><b>{T("Văn phòng liên hệ tại Việt Nam", "VN partner office")}</b>{C["vn_office"]}</div></li>
<li>{icon("fb")}<div><b>Facebook</b><a href="{C["fb"]}" target="_blank" rel="noopener">facebook.com/duhoccungcon.us</a></div></li>
</ul></div>'''
    steps = f'''<div class="card contact-steps"><h3>{T("Sau khi gửi biểu mẫu", "What happens next")}</h3><ol class="process-ol">
<li><strong>{T("Tiếp nhận:", "Intake:")}</strong> {T("thông tin của bạn được chuyển tới đội ngũ PN.", "your details reach the PN team.")}</li>
<li><strong>{T("Rà soát chuyên môn:", "Review:")}</strong> {T("đánh giá thông tin theo tiêu chuẩn USCIS hoặc quy định tuyển sinh của trường.", "your information is reviewed against USCIS standards or the admissions requirements of your target school.")}</li>
<li><strong>{T("Liên hệ trực tiếp:", "Direct contact:")}</strong> {T("PN sẽ xếp lịch gọi điện để trao đổi lộ trình chi tiết.", "PN schedules a call to discuss your detailed roadmap.")}</li></ol></div>'''
    body = hero(lang, T('Liên hệ & đặt lịch hẹn', 'Contact us & book an appointment'),
                T('Quý phụ huynh và các bạn sinh viên có thể liên hệ Du Học Cùng Con (PN Immigration &amp; Education Services LLC) bằng cách điền thông tin qua biểu mẫu bên dưới. Đội ngũ của chúng tôi luôn sẵn sàng lắng nghe, giải đáp thắc mắc và hỗ trợ kịp thời về thủ tục sinh viên quốc tế F-1, chuyển trường SEVIS cũng như chuẩn bị hồ sơ hành chính di trú tại Mỹ.',
                  'Parents and students can reach Du Hoc Cung Con (PN Immigration &amp; Education Services LLC) by filling out the form below. Our team is always ready to listen, answer your questions, and provide timely support with F-1 international student procedures, SEVIS school transfers, and U.S. immigration paperwork preparation.'),
                [(T('Liên hệ', 'Contact'), None)])
    office_fig = f'<figure class="contact-office">{pick("office-front", sizes="(min-width: 960px) 420px, 100vw", eager=True)}<figcaption>{T("Văn phòng Du Học Cùng Con tại Georgia.", "Du Hoc Cung Con office in Georgia.")}</figcaption></figure>'
    body += sec(f'<div class="contact-layout"><div id="tu-van" class="contact-main">{form}{steps}</div><aside class="contact-aside">{office_fig}{info}</aside></div>', id='dat-lich-hen')
    body += sec(f'''<h2>{T("Mở hồ sơ theo dịch vụ", "Open a case by service")}</h2>
<p class="muted">{T("Chọn đúng biểu mẫu Google Form cho dịch vụ của bạn. Các câu hỏi chuyên sâu sẽ hiển thị để bạn điền thông tin chính xác; bạn sẽ nhận email tóm tắt nội dung đã gửi.", "Pick the Google Form for your service. Detailed questions will appear so you can provide accurate information, and you’ll receive an email summary of your answers.")}</p>
<div class="forms-grid is-spaced">{form_cards(lang)}</div>''', 'alt', id='bieu-mau')
    body += sec(f'''<h2>{T("Chính sách liên lạc qua SMS & quyền riêng tư", "SMS communication & privacy")}</h2>
<p>{T("PN Immigration & Education Services LLC có thể liên lạc với khách hàng qua tin nhắn SMS liên quan đến yêu cầu đặt lịch hẹn, lịch hẹn, dịch vụ đã yêu cầu, yêu cầu cung cấp tài liệu và cập nhật liên quan đến dịch vụ khi khách hàng điền form và cung cấp sự đồng ý phù hợp.", "PN Immigration & Education Services LLC may communicate with clients via SMS regarding appointment inquiries, appointment scheduling, requested services, document requests, and service-related updates once appropriate consent has been provided.")}</p>
<p>{T("PN Immigration & Education Services không bán, cho thuê hoặc chia sẻ thông tin cá nhân của khách hàng, bao gồm số điện thoại, cho bất kỳ bên thứ ba nào vì mục đích tiếp thị.", "PN Immigration & Education Services does not sell, rent, or share clients’ personal information, including phone numbers, with any third parties for marketing purposes.")} <a href="{url("privacy", lang)}">{T("Xem Chính sách bảo mật", "Read our Privacy Policy")}</a></p>''', narrow=True)
    return {'title': T('Liên hệ Du Học Cùng Con | Đặt lịch hẹn', 'Contact Du Hoc Cung Con | Book an appointment'),
            'desc': T('Liên hệ Du Học Cùng Con | PN Immigration & Education Services: Office +1 (470) 760-6398, SMS/Zalo/Viber/WhatsApp +1 (470) 760-6398 và +1 (657) 263-6754, info@duhoccungcon.com.', 'Contact Du Hoc Cung Con | PN Immigration & Education Services: Office +1 (470) 760-6398, SMS/Zalo/Viber/WhatsApp +1 (470) 760-6398 and +1 (657) 263-6754, info@duhoccungcon.com.'),
            'body': body}

def forms(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    lead = T(
        'Chọn đúng biểu mẫu Google Form cho dịch vụ của bạn. Các câu hỏi chuyên sâu sẽ hiển thị để bạn điền thông tin chính xác; bạn sẽ nhận email tóm tắt nội dung đã gửi.',
        'Pick the Google Form for your service. Detailed questions will appear so you can provide accurate information, and you’ll receive an email summary of your answers.',
    )
    body = hero(
        lang,
        T('Biểu mẫu hồ sơ', 'Case intake forms'),
        lead,
        [(T('Liên hệ', 'Contact'), url('contact', lang)), (T('Biểu mẫu hồ sơ', 'Forms'), None)],
        cls='is-compact',
    )
    label = T('Mở hồ sơ theo dịch vụ', 'Open a case by service')
    body += sec(
        f'<h2 class="visually-hidden">{e(label)}</h2>'
        f'<div class="forms-grid" role="list" aria-label="{e(label)}">{form_cards(lang)}</div>',
        'is-tight',
        id='bieu-mau',
    )

    def _guide_line(name, subtitle):
        sub = subtitle.rstrip('.')
        return f'<li><b>{e(name)}</b> — {e(sub)}.</li>'

    guide = '<ul class="form-guide">' + ''.join(_guide_line(n, d[lang]) for ic, n, d, u in FORMS) + '</ul>'
    body += sec(
        f'<h2>{T("Chọn biểu mẫu nào?", "Which form should I use?")}</h2>'
        f'<p class="muted">{T("Mỗi biểu mẫu dành cho một nhu cầu cụ thể. Chọn đúng form để các câu hỏi khớp với hồ sơ của bạn.", "Each form is for a specific request. Choose the one that matches your situation so the questions fit your case.")}</p>'
        f'{guide}',
        'alt',
        narrow=True,
    )
    body += sec(
        f'<h2>{T("Sau khi gửi", "After you submit")}</h2>\n'
        f'<p>{T("Đội ngũ Du Học Cùng Con rà soát thông tin bạn đã gửi và liên hệ lại với bạn qua email hoặc điện thoại.", "The Du Hoc Cung Con team reviews the information you submitted and will contact you by email or phone.")}</p>',
        narrow=True,
    )
    mid = 'SMS / Zalo / Viber / WhatsApp'
    body += sec(
        f'<div class="forms-help">\n'
        f'<h2>{T("Cần hỗ trợ điền form?", "Need help with a form?")}</h2>\n'
        f'<p>{T("Nếu bạn cần hỗ trợ khi điền biểu mẫu, hãy nhắn tin hoặc gọi cho chúng tôi. Chúng tôi hỗ trợ khách hàng trên toàn nước Mỹ.", "If you need help completing a form, message or call us. We support clients across the United States.")}</p>\n'
        f'<p>Office: <a class="tel" href="tel:{C["office_tel"]}">{C["office"]}</a><br>\n'
        f'{mid}: <a class="tel" href="tel:{C["msg1_tel"]}">{C["msg1"]}</a> &middot; <a class="tel" href="tel:{C["msg2_tel"]}">{C["msg2"]}</a><br>\n'
        f'Email: <a href="mailto:{C["email"]}">{C["email"]}</a></p>\n'
        f'<div class="btn-row"><a class="btn btn-primary" href="{cta_href(lang)}">{cta_label(lang)}</a></div>\n'
        f'<p class="muted small forms-note">{T("Thông tin bạn gửi chỉ được sử dụng để xử lý yêu cầu của bạn.", "The information you submit is used only to process your request.")} <a href="{url("privacy", lang)}">{T("Chính sách bảo mật", "Privacy Policy")}</a></p>\n'
        f'</div>',
        'alt',
        narrow=True,
    )
    faqs = [
        (
            T('Tôi sẽ nhận được xác nhận sau khi gửi không?', 'Will I get a confirmation after I submit?'),
            T('Có. Bạn sẽ nhận email tóm tắt nội dung đã gửi.', 'Yes. You’ll receive an email summary of what you submitted.'),
        ),
        (
            T('Sau khi gửi biểu mẫu thì sao?', 'What happens after I submit the form?'),
            T('Đội ngũ Du Học Cùng Con rà soát thông tin bạn đã gửi và liên hệ lại với bạn qua email hoặc điện thoại.', 'The Du Hoc Cung Con team reviews the information you submitted and will contact you by email or phone.'),
        ),
        (
            T('Tôi có cần đến văn phòng không?', 'Do I need to come to the office?'),
            T('Du Học Cùng Con hỗ trợ khách hàng trên toàn nước Mỹ (50 tiểu bang). Bạn có thể liên hệ qua điện thoại, tin nhắn hoặc email.', 'Du Hoc Cung Con supports clients across the United States (all 50 states). You can reach us by phone, messaging or email.'),
        ),
        (
            T('Làm sao để chọn đúng biểu mẫu?', 'How do I choose the right form?'),
            T('Chọn biểu mẫu khớp với nhu cầu của bạn: nộp đơn I-20 (sinh viên đang ở Mỹ), bảo lãnh gia đình và kết hôn, chuyển trường và SEVIS, khôi phục visa và gia hạn I-20, giấy phép đi làm và SSN, hoặc tuyển dụng chăm sóc khách hàng.', 'Choose the form that matches your request: an I-20 application (for students in the U.S.), a family or marriage petition, a school and SEVIS transfer, restoring status and I-20 extension, a work permit and SSN, or a customer service job application.'),
        ),
    ]
    body += sec(faq_block(lang, faqs), narrow=True)
    return {
        'title': T('Biểu mẫu hồ sơ Google Form | Du Học Cùng Con', 'Google Form intake | Du Hoc Cung Con'),
        'desc': T(
            'Chọn đúng Google Form cho I-20, bảo lãnh gia đình, chuyển trường, khôi phục F-1, giấy phép làm việc & SSN hoặc tuyển dụng. Bạn nhận email tóm tắt sau khi gửi.',
            'Pick the Google Form for I-20, family petitions, school transfers, F-1 reinstatement, work permits & SSN, or careers. You get an email summary after you submit.',
        ),
        'body': body,
        'ld': faq_ld(faqs),
    }


def thanks(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    body = hero(lang, T('Cảm ơn bạn đã liên hệ!', 'Thank you for reaching out!'), T('Chúng tôi đã nhận được thông tin và sẽ liên hệ lại với bạn sớm nhất.', 'We have received your details and will get back to you as soon as possible.'))
    body += sec(f'<p>{T("Nếu cần hỗ trợ gấp, vui lòng gọi Office", "If your matter is urgent, please call our Office number")} <a href="tel:{C["office_tel"]}">{C["office"]}</a> {T("hoặc nhắn WhatsApp/Zalo", "or message us on WhatsApp/Zalo at")} {C["wa"]}.</p><div class="btn-row"><a class="btn btn-primary" href="{url("home", lang)}">{T("Về trang chủ", "Back to home")}</a><a class="btn btn-outline" href="{NEWS_BASE[lang]}">{T("Đọc tin tức", "Read our news")}</a></div>', narrow=True)
    return {'title': T('Cảm ơn bạn | Du Học Cùng Con', 'Thank you | Du Hoc Cung Con'), 'desc': T('Cảm ơn bạn đã liên hệ Du Học Cùng Con.', 'Thank you for contacting Du Hoc Cung Con.'), 'body': body, 'noindex': True}

def _legal(lang, title_vi, title_en, sections, desc):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    body = hero(lang, T(title_vi, title_en), '', [(T(title_vi, title_en), None)])
    body += sec('<div class="prose">' +
                ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in sections) + f'<p class="muted small">{T("Cập nhật lần cuối", "Last updated")}: 2026-12-04</p></div>', narrow=True)
    return {'title': T(title_vi, title_en) + ' | ' + T('Du Học Cùng Con', 'Du Hoc Cung Con'), 'desc': desc, 'body': body}

def privacy(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    s = [
     (T('Thông tin chúng tôi thu thập', 'Information we collect'), T('Khi bạn gửi biểu mẫu, gọi điện, nhắn tin hoặc email cho chúng tôi, chúng tôi có thể nhận được họ tên, số điện thoại, email, nơi sinh sống, dịch vụ quan tâm và nội dung bạn chia sẻ. Khi bạn sử dụng dịch vụ, chúng tôi có thể nhận thêm giấy tờ và thông tin cần thiết để chuẩn bị hồ sơ theo yêu cầu của bạn.', 'When you submit a form, call, text or email us, we may receive your name, phone number, email, location, the service you are interested in and anything you choose to share. If you engage our services, we may also receive documents and information needed to prepare your filings at your direction.')),
     (T('Cách chúng tôi sử dụng thông tin', 'How we use information'), T('Để trả lời yêu cầu, sắp xếp lịch hẹn, cung cấp dịch vụ bạn yêu cầu, gửi cập nhật liên quan đến dịch vụ và đáp ứng nghĩa vụ pháp lý.', 'To respond to your inquiry, schedule appointments, provide the services you request, send service-related updates, and meet legal obligations.')),
     (T('Tin nhắn SMS', 'SMS messages'), T('PN Immigration & Education Services LLC có thể liên lạc qua SMS về yêu cầu đặt lịch hẹn, lịch hẹn, dịch vụ đã yêu cầu, yêu cầu tài liệu và cập nhật dịch vụ khi bạn đã đồng ý. Bạn có thể trả lời STOP để ngừng nhận tin nhắn bất kỳ lúc nào. Chúng tôi không bán, cho thuê hoặc chia sẻ thông tin cá nhân của khách hàng, bao gồm số điện thoại, cho bên thứ ba vì mục đích tiếp thị.', 'PN Immigration & Education Services LLC may contact you by SMS about appointment inquiries, appointments, requested services, document requests and service updates once you have consented. You can reply STOP at any time to opt out. We do not sell, rent, or share clients’ personal information, including phone numbers, with any third parties for marketing purposes.')),
     (T('Chia sẻ thông tin', 'Sharing'), T('Chúng tôi chỉ chia sẻ thông tin khi cần thiết để thực hiện dịch vụ bạn yêu cầu (ví dụ: với trường học hoặc cơ quan chính phủ khi bạn nộp hồ sơ), với nhà cung cấp kỹ thuật hỗ trợ vận hành (ví dụ: dịch vụ gửi biểu mẫu, email), hoặc khi pháp luật yêu cầu.', 'We share information only as needed to provide the services you request (for example, with schools or government agencies when you file), with technical providers that help us operate (for example, form delivery and email providers), or when required by law.')),
     (T('Biểu mẫu & dịch vụ bên thứ ba', 'Forms & third-party services'), T('Biểu mẫu liên hệ trên website được gửi qua FormSubmit (formsubmit.co); các biểu mẫu mở hồ sơ dùng Google Forms. Website có liên kết tới Facebook, WhatsApp và các trang khác có chính sách bảo mật riêng.', 'The website contact form is delivered by FormSubmit (formsubmit.co); case intake forms use Google Forms. The site links to Facebook, WhatsApp and other sites that have their own privacy policies.')),
     (T('Bảo mật & lưu trữ', 'Security & retention'), T('Chúng tôi áp dụng các biện pháp hợp lý để bảo vệ thông tin và chỉ lưu giữ trong thời gian cần thiết cho mục đích nêu trên hoặc theo quy định.', 'We use reasonable measures to protect information and keep it only as long as needed for the purposes above or as required by law.')),
     (T('Quyền của bạn', 'Your choices'), T('Bạn có thể yêu cầu xem, chỉnh sửa hoặc xóa thông tin cá nhân của mình bằng cách liên hệ info@duhoccungcon.com.', 'You may ask to access, correct or delete your personal information by contacting info@duhoccungcon.com.')),
     (T('Liên hệ', 'Contact'), f'PN Immigration & Education Services LLC · {C["addr1"]}, {C["addr2"]} · {C["email"]} · {C["office"]}'),
    ]
    return _legal(lang, 'Chính sách bảo mật', 'Privacy Policy', s, T('Chính sách bảo mật và liên lạc SMS của PN Immigration & Education Services LLC (Du Học Cùng Con).', 'Privacy and SMS policy of PN Immigration & Education Services LLC (Du Hoc Cung Con).'))

def terms(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    s = [
     (T('Giới thiệu', 'About these terms'), T('Website này do PN Immigration & Education Services LLC (“Du Học Cùng Con”), công ty đăng ký tại tiểu bang Georgia, Hoa Kỳ, vận hành. Khi sử dụng website, bạn đồng ý với các điều khoản dưới đây.', 'This website is operated by PN Immigration & Education Services LLC (“Du Hoc Cung Con”), a company registered in Georgia, USA. By using the site you agree to these terms.')),
     (T('Không phải tư vấn pháp lý', 'Not legal advice'), DISCLAIMER[lang] + ' ' + T('Nội dung trên website chỉ mang tính tham khảo chung, dựa trên thông tin công khai, và có thể thay đổi theo quy định của cơ quan chính phủ. Khi cần tư vấn pháp lý, vui lòng tham khảo luật sư di trú có giấy phép.', 'Website content is general information based on publicly available sources and may change as government rules change. Please consult a licensed immigration attorney when legal advice is required.')),
     (T('Trách nhiệm của khách hàng', 'Client responsibility'), T('Khách hàng chịu trách nhiệm về tính chính xác và trung thực của mọi thông tin cung cấp. Chúng tôi không chịu trách nhiệm về quyết định của cơ quan di trú đối với bất kỳ hồ sơ nào.', 'Clients are solely responsible for the accuracy and truthfulness of all information provided. We are not responsible for decisions made by immigration authorities on any application.')),
     (T('Lệ phí & thông tin bên thứ ba', 'Fees & third-party information'), T('Lệ phí chính phủ, học phí và chính sách của trường có thể thay đổi; vui lòng kiểm tra với nguồn chính thức (ví dụ uscis.gov) hoặc nhà trường. Liên kết tới website bên thứ ba chỉ nhằm thuận tiện cho bạn.', 'Government fees, tuition and school policies change; always confirm with the official source (e.g. uscis.gov) or the school. Links to third-party sites are provided for convenience only.')),
     (T('Sở hữu trí tuệ', 'Intellectual property'), T('Nội dung, logo và hình ảnh trên website thuộc quyền của PN Immigration & Education Services LLC hoặc đối tác, trừ khi có ghi chú khác.', 'Content, logos and images on this site belong to PN Immigration & Education Services LLC or its partners unless noted otherwise.')),
     (T('Liên hệ', 'Contact'), f'{C["email"]} · {C["office"]}'),
    ]
    return _legal(lang, 'Điều khoản sử dụng', 'Terms of Use', s, T('Điều khoản sử dụng website Du Học Cùng Con – PN Immigration & Education Services LLC.', 'Terms of use for the Du Hoc Cung Con website – PN Immigration & Education Services LLC.'))
