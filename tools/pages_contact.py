"""Contact (FormSubmit intake + Google Forms), Thank-you, Privacy, Terms."""
from pages_base import *

FORMSUBMIT = 'https://formsubmit.co/info@duhoccungcon.com'

def contact(lang, base_url):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    svc_opts = [T('Yêu cầu chung', 'General inquiry'), T('Bảo lãnh thân nhân / kết hôn', 'Family / marriage petition'), T('Thi quốc tịch (N-400)', 'Naturalization (N-400)'),
                T('Xin I-20 / chuyển đổi sang F-1', 'Form I-20 / change of status to F-1'), T('Chuyển trường SEVIS', 'School transfer (SEVIS)'), T('Khôi phục tình trạng F-1', 'F-1 reinstatement'),
                T('Giấy phép làm việc & SSN', 'Work permit & SSN'), T('Gia hạn I-94', 'I-94 extension'), T('Dịch thuật giấy tờ', 'Document translation'), T('Khác', 'Other')]
    thanks_url = base_url + url('thanks', lang)
    radios = ''.join(f'<label><input type="radio" name="contact_method" value="{v}"{" checked" if i == 0 else ""}> {v}</label>' for i, v in enumerate([T("Điện thoại", "Phone"), "Zalo", "WhatsApp", "Email"]))
    opts = ''.join(f'<option>{e(o)}</option>' for o in svc_opts)
    form = f'''<form id="intake" class="form" action="{FORMSUBMIT}" method="POST" accept-charset="UTF-8">
<h2 class="form-title">{cta_label(lang)}</h2>
<p class="muted small">{T("Để lại thông tin, đội ngũ Du Học Cùng Con sẽ liên hệ để trao đổi và hướng dẫn lộ trình chi tiết cho bạn.", "Leave your details and our team will contact you to discuss your situation and next steps.")}</p>
<input type="hidden" name="_subject" value="{T("Yêu cầu đặt lịch hẹn mới – duhoccungcon", "New appointment request – duhoccungcon")}">
<input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_next" value="{thanks_url}"><input type="hidden" name="language" value="{lang}">
<div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
<div class="row two"><div class="field"><label for="f-name">{T("Họ và tên", "Full name")} <span class="req">*</span></label><input id="f-name" name="name" required autocomplete="name"></div>
<div class="field"><label for="f-phone">{T("Số điện thoại", "Phone")} <span class="req">*</span></label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" placeholder="+1 …"></div></div>
<div class="row two"><div class="field"><label for="f-email">Email <span class="req">*</span></label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="f-location">{T("Bạn đang sinh sống ở đâu?", "Where do you currently live?")}</label><input id="f-location" name="location" placeholder="{T("VD: Atlanta, GA / TP.HCM", "e.g. Atlanta, GA")}"></div></div>
<div class="field"><label for="f-service">{T("Dịch vụ quan tâm", "Service of interest")} <span class="req">*</span></label><select id="f-service" name="service" required><option value="">{T("— Chọn dịch vụ —", "— Select a service —")}</option>{opts}</select></div>
<fieldset class="field"><legend data-for="contact_method">{T("Cách liên hệ mong muốn", "Preferred contact method")}</legend><div class="radios">{radios}</div></fieldset>
<div class="field"><label for="f-message">{T("Nội dung cần hỗ trợ", "How can we help?")}</label><textarea id="f-message" name="message" placeholder="{T("Tình trạng hiện tại, mục tiêu, thời hạn cần lưu ý…", "Your current status, goals, any deadlines…")}"></textarea></div>
<label class="consent"><input type="checkbox" name="sms_consent" value="yes"> <span>{T("Tôi đồng ý nhận tin nhắn SMS từ PN Immigration & Education Services LLC liên quan đến yêu cầu đặt lịch hẹn, lịch hẹn và cập nhật dịch vụ. Có thể áp dụng phí tin nhắn; trả lời STOP để hủy.", "I agree to receive SMS messages from PN Immigration & Education Services LLC about my inquiry, appointments, and service updates. Message rates may apply; reply STOP to opt out.")}</span></label>
<label class="consent"><input type="checkbox" name="privacy_ack" value="yes" required> <span>{T("Tôi đã đọc", "I have read the")} <a href="{url("privacy", lang)}">{T("Chính sách bảo mật", "Privacy Policy")}</a> {T("và hiểu rằng PN Immigration & Education Services LLC không phải là công ty luật.", "and understand that PN Immigration & Education Services LLC is not a law firm.")} <span class="req">*</span></span></label>
<div class="btn-row"><button class="btn btn-primary" type="submit" data-label="{T("Gửi yêu cầu", "Send request")}" data-sending="{T("Đang gửi…", "Sending…")}">{T("Gửi yêu cầu", "Send request")}</button>
<a class="btn btn-outline" id="mailto-fallback" data-subject="{T("Yêu cầu đặt lịch hẹn", "Appointment request")}" href="mailto:{C["email"]}">{icon("mail")} {T("Gửi qua email", "Send by email instead")}</a></div>
<p class="form-note">{T("Biểu mẫu được gửi qua dịch vụ FormSubmit tới hộp thư info@duhoccungcon.com. Nếu biểu mẫu không gửi được, vui lòng bấm “Gửi qua email” hoặc gọi số Office.", "This form is delivered by FormSubmit to info@duhoccungcon.com. If it doesn’t go through, use “Send by email instead” or call our Office number.")}</p>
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
<li><strong>{T("Liên hệ trực tiếp:", "Direct contact:")}</strong> {T("PN sẽ xếp lịch gọi điện hoặc gặp trực tuyến để trao đổi lộ trình chi tiết.", "PN schedules a call or online meeting to discuss your detailed roadmap.")}</li></ol></div>'''
    cards = ''.join(f'<a class="form-card" href="{u}" target="_blank" rel="noopener"><span class="icon-badge" aria-hidden="true">{ic}</span><span><b>{e(n)} ↗</b><span>{e(d[lang])}</span></span></a>' for ic, n, d, u in FORMS)
    body = hero(lang, T('Liên hệ & đặt lịch hẹn', 'Contact us & book an appointment'),
                T('Quý phụ huynh và các bạn sinh viên có thể liên hệ Du Học Cùng Con (PN Immigration &amp; Education Services LLC) bằng cách điền thông tin qua biểu mẫu bên dưới. Đội ngũ của chúng tôi luôn sẵn sàng lắng nghe, giải đáp thắc mắc và hỗ trợ kịp thời về thủ tục sinh viên quốc tế F-1, chuyển trường SEVIS cũng như chuẩn bị hồ sơ hành chính di trú tại Mỹ.',
                  'Parents and students can reach Du Hoc Cung Con (PN Immigration &amp; Education Services LLC) by filling out the form below. Our team is always ready to listen, answer your questions, and provide timely support with F-1 international student procedures, SEVIS school transfers, and U.S. immigration paperwork preparation.'),
                [(T('Liên hệ', 'Contact'), None)])
    office_fig = f'<figure class="contact-office">{pick("office-front", sizes="(min-width: 960px) 420px, 100vw", eager=True)}<figcaption>{T("Văn phòng Du Học Cùng Con tại Georgia.", "Du Hoc Cung Con office in Georgia.")}</figcaption></figure>'
    body += sec(f'<div class="contact-layout"><div id="tu-van" class="contact-main">{form}{steps}</div><aside class="contact-aside">{office_fig}{info}</aside></div>', id='dat-lich-hen')
    body += sec(f'''<h2>{T("Mở hồ sơ theo dịch vụ", "Open a case by service")}</h2>
<p class="muted">{T("Chọn đúng biểu mẫu Google Form cho dịch vụ của bạn. Các câu hỏi chuyên sâu sẽ hiển thị để bạn điền thông tin chính xác; bạn sẽ nhận email tóm tắt nội dung đã gửi.", "Pick the Google Form for your service. Detailed questions will appear so you can provide accurate information, and you’ll receive an email summary of your answers.")}</p>
<div class="forms-grid is-spaced">{cards}</div>''', 'alt', id='bieu-mau')
    body += sec(f'''<h2>{T("Chính sách liên lạc qua SMS & quyền riêng tư", "SMS communication & privacy")}</h2>
<p>{T("PN Immigration & Education Services LLC có thể liên lạc với khách hàng qua tin nhắn SMS liên quan đến yêu cầu đặt lịch hẹn, lịch hẹn, dịch vụ đã yêu cầu, yêu cầu cung cấp tài liệu và cập nhật liên quan đến dịch vụ khi khách hàng điền form và cung cấp sự đồng ý phù hợp.", "PN Immigration & Education Services LLC may communicate with clients via SMS regarding appointment inquiries, appointment scheduling, requested services, document requests, and service-related updates once appropriate consent has been provided.")}</p>
<p>{T("PN Immigration & Education Services không bán, cho thuê hoặc chia sẻ thông tin cá nhân của khách hàng, bao gồm số điện thoại, cho bất kỳ bên thứ ba nào vì mục đích tiếp thị.", "PN Immigration & Education Services does not sell, rent, or share clients’ personal information, including phone numbers, with any third parties for marketing purposes.")} <a href="{url("privacy", lang)}">{T("Xem Chính sách bảo mật", "Read our Privacy Policy")}</a></p>''', narrow=True)
    body += sec(f'<div class="center"><h2>{T("Khách hàng nói gì về chúng tôi", "What our clients say")}</h2></div><div class="is-spaced">{reviews_html(lang, 3)}</div>', 'alt')
    return {'title': T('Liên hệ Du Học Cùng Con | Đặt lịch hẹn', 'Contact Du Hoc Cung Con | Book an appointment'),
            'desc': T('Liên hệ Du Học Cùng Con | PN Immigration & Education Services: Office +1 (470) 915-1674, SMS/Zalo/Viber/WhatsApp +1 (470) 915-1674 và +1 (657) 263-6754, info@duhoccungcon.com.', 'Contact Du Hoc Cung Con | PN Immigration & Education Services: Office +1 (470) 915-1674, SMS/Zalo/Viber/WhatsApp +1 (470) 915-1674 and +1 (657) 263-6754, info@duhoccungcon.com.'),
            'body': body}

def thanks(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    body = hero(lang, T('Cảm ơn bạn đã liên hệ!', 'Thank you for reaching out!'), T('Chúng tôi đã nhận được thông tin và sẽ liên hệ lại với bạn sớm nhất.', 'We have received your details and will get back to you as soon as possible.'))
    body += sec(f'<p>{T("Nếu cần hỗ trợ gấp, vui lòng gọi Office", "If your matter is urgent, please call our Office number")} <a href="tel:{C["office_tel"]}">{C["office"]}</a> {T("hoặc nhắn WhatsApp/Zalo", "or message us on WhatsApp/Zalo at")} {C["wa"]}.</p><div class="btn-row"><a class="btn btn-primary" href="{url("home", lang)}">{T("Về trang chủ", "Back to home")}</a><a class="btn btn-outline" href="{NEWS_BASE[lang]}">{T("Đọc tin tức", "Read our news")}</a></div>', narrow=True)
    return {'title': T('Cảm ơn bạn | Du Học Cùng Con', 'Thank you | Du Hoc Cung Con'), 'desc': T('Cảm ơn bạn đã liên hệ Du Học Cùng Con.', 'Thank you for contacting Du Hoc Cung Con.'), 'body': body, 'noindex': True}

def _legal(lang, title_vi, title_en, sections, desc):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    body = hero(lang, T(title_vi, title_en), '', [(T(title_vi, title_en), None)])
    body += sec('<div class="prose">' + f'<p class="notice blue">{T("Nội dung mang tính thông tin chung. Chủ website cần rà soát (và nên tham khảo ý kiến chuyên môn) trước khi phát hành chính thức.", "General, informational text. The site owner must review it (ideally with professional advice) before launch.")}</p><!-- OWNER REVIEW NEEDED -->' +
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
