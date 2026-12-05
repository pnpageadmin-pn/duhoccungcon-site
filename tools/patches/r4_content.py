from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_redesign.py'); t = p.read_text()

# --- remove blocked-rule mentions (t63u)
a = t.index("T('Nói chung: học toàn thời gian")
b = t.index("')),", t.index("so end dates need closer attention.")) + 4
t = t[:a] + """T('Nói chung: học toàn thời gian tại trường trên I-20, chỉ làm việc khi được phép, cập nhật địa chỉ trong thời hạn quy định, và gia hạn hoặc điều chỉnh I-20 đúng hạn qua DSO trước ngày kết thúc chương trình. Khi có thay đổi (đổi ngành, giảm tín chỉ, nghỉ học), hãy hỏi DSO trước khi làm.',
           'Generally: study full-time at the school on your I-20, work only when authorized, report address changes on time, and extend or update your I-20 through your DSO before the program end date. Before any change (major, reduced load, a break), ask your DSO first.')),""" + t[b:]
a = t.index("T('Chuyển trường vẫn thực hiện qua việc")
b = t.index("')),", t.index("Check before you decide.")) + 4
t = t[:a] + """T('Chuyển trường F-1 thực hiện qua việc trường hiện tại “release” hồ sơ SEVIS cho trường mới vào ngày release đã thống nhất; sau đó trường mới cấp I-20 chuyển trường. Bạn cần đang duy trì tình trạng và bắt đầu học ở trường mới trong thời hạn quy định (thường trong vòng 5 tháng). Kiểm tra lịch khai giảng và ngày release trước khi quyết định.',
           'An F-1 transfer works by your current school releasing your SEVIS record to the new school on an agreed release date; the new school then issues a transfer I-20. You must be maintaining status and start classes at the new school within the required window (generally within 5 months). Check start dates and the release date before you decide.')),""" + t[b:]

# --- hero rotator + ticker
old_h1_end = '"The trusted home base for Vietnamese students in the U.S. — and their families")}</h1>'
assert old_h1_end in t
rot = old_h1_end + '''
<p class="rd-rotator"><span class="rd-rot-pre">{T("Đồng hành cùng bạn:", "We help with:")}</span> <span class="rd-rot" aria-hidden="true" data-words="{e(T("Chuyển trường nhanh, đúng quy định|Reinstatement F-1|Work permit khi khó khăn tài chính|Học tập khó khăn, rớt môn|Bảo lãnh thẻ xanh|Tìm trường phù hợp", "Fast, compliant school transfers|F-1 reinstatement|Economic hardship work permits|Academic trouble & failed classes|Family green card sponsorship|Finding the right school"))}"><span class="rd-rot-txt">{T("Chuyển trường nhanh, đúng quy định", "Fast, compliant school transfers")}</span></span><span class="visually-hidden">{T("Chuyển trường nhanh, đúng quy định; Reinstatement F-1; Work permit khi khó khăn tài chính; Học tập khó khăn, rớt môn; Bảo lãnh thẻ xanh; Tìm trường phù hợp", "Fast, compliant school transfers; F-1 reinstatement; economic hardship work permits; academic trouble and failed classes; family green card sponsorship; finding the right school")}</span></p>'''
t = t.replace(old_h1_end, rot)
old_hero_end = '<div class="wrap">{trust_strip(lang)}</div></section>\'\'\''
assert old_hero_end in t
t = t.replace(old_hero_end, old_hero_end + '''
    ticks = [T("Visa hết hạn ≠ mất tình trạng", "Expired visa ≠ lost status"), T("Out of status? Tìm hiểu hướng xử lý", "Out of status? Know your options"),
             T("Rớt môn — gặp DSO sớm", "Failed a class? See your DSO early"), T("Chuyển trường đúng hạn SEVIS", "On-time SEVIS transfers"),
             T("I-765 (c)(3)(iii) khi khó khăn tài chính", "I-765 (c)(3)(iii) for economic hardship"), "CPT · OPT · STEM OPT",
             T("I-130 · I-485 khi gia đình có nhu cầu", "I-130 · I-485 when your family needs it"), T("Hỗ trợ bằng tiếng Việt", "Support in Vietnamese")]
    _ti = ''.join(f'<li>{e(x)}</li>' for x in ticks)
    ticker = f'<div class="rd-ticker" role="region" aria-label="{T("Chủ đề hỗ trợ", "Support topics")}"><div class="rd-ticker-track"><ul>{_ti}</ul><ul aria-hidden="true">{_ti}</ul></div></div>'
''')

# --- solutions section
sol_code = '''
    sols = [
        ('visa', T("Visa hết hạn khi đang học", "Visa expired while studying"),
         T("Visa (con dấu trong hộ chiếu) chỉ dùng để xin nhập cảnh. Nếu bạn vẫn học đúng quy định, I-20 còn hiệu lực, SEVIS đang Active và I-94 hợp lệ, visa hết hạn khi đang ở Mỹ là chuyện bình thường — không làm mất tình trạng F-1.",
           "The visa stamp is only for requesting entry. If you are studying as required, your I-20 is valid, SEVIS is Active and your I-94 is valid, a visa expiring while you are in the U.S. is normal — it does not end your F-1 status."),
         [T("Kiểm tra I-20, I-94 và tình trạng SEVIS cùng DSO.", "Check your I-20, I-94 and SEVIS status with your DSO."),
          T("Nếu định về Việt Nam rồi quay lại, chuẩn bị hồ sơ xin visa F-1 mới tại lãnh sự trước chuyến đi.", "If you plan to travel and return, prepare a new F-1 visa application at a consulate before the trip."),
          T("Theo dõi ngày kết thúc chương trình trên I-20 để gia hạn kịp thời.", "Watch the program end date on your I-20 so you can extend in time.")],
         url('qa', lang) + '#kho-khan-giai-phap', T("Đọc giải đáp", "Read the answer")),
        ('status', T("Out of status, SEVIS bị chấm dứt", "Out of status / SEVIS terminated"),
         T("Đừng hoảng — nhưng hãy hành động sớm. Thời gian kể từ khi mất tình trạng ảnh hưởng trực tiếp đến lựa chọn của bạn.",
           "Don’t panic — but act early. How long you have been out of status directly affects your options."),
         [T("Xác định lý do và ngày SEVIS bị chấm dứt.", "Pin down why and when SEVIS was terminated."),
          T("Khôi phục tình trạng (reinstatement) bằng Form I-539 kèm I-20 có đề xuất của DSO — thường trong vòng 5 tháng.", "Reinstatement on Form I-539 with a DSO-recommended I-20 — generally within 5 months."),
          T("Hoặc rời Mỹ và quay lại với I-20 mới; mỗi hướng có cân nhắc riêng. Không đi làm khi chưa được phép.", "Or depart and return on a new I-20; each route has trade-offs. Do not work without authorization.")],
         url('reinstatement', lang), T("Khôi phục F-1", "F-1 reinstatement")),
        ('academic', T("Học tập khó khăn, bị rớt môn", "Academic trouble, failed classes"),
         T("Rớt một môn không tự động làm mất tình trạng. Rủi ro thật sự là bị cảnh cáo học vụ (academic probation), bị đình chỉ, hoặc tự ý học dưới mức toàn thời gian khi chưa được DSO cho phép — những điều có thể dẫn đến SEVIS bị chấm dứt.",
           "Failing one class does not by itself end your status. The real risks are academic probation, suspension, or dropping below full-time without DSO approval — which can lead to SEVIS termination."),
         [T("Gặp academic advisor và DSO ngay khi điểm số có dấu hiệu xấu, trước hạn rút môn.", "See your academic advisor and DSO as soon as grades slip, before the withdrawal deadline."),
          T("Hỏi về giảm tải môn học (Reduced Course Load) vì khó khăn học tập ban đầu — tiếng Anh, phương pháp học tại Mỹ, xếp lớp chưa phù hợp; tối thiểu 6 tín chỉ, chỉ một lần mỗi bậc học.", "Ask about a Reduced Course Load for initial academic difficulty — English, U.S. teaching methods, improper placement; at least 6 credits, once per program level."),
          T("Lập kế hoạch học lại, chuyển trường phù hợp hơn hoặc reinstatement nếu đã bị chấm dứt.", "Plan a retake, a better-fit school, or reinstatement if already terminated.")],
         url('qa', lang) + '#kho-khan-giai-phap', T("Giải pháp học tập", "Academic options")),
        ('transfer', T("Cần chuyển trường nhanh", "Need to transfer fast"),
         T("Chuyển trường có thể làm nhanh nếu đi đúng thứ tự và đúng ngày. Sai thứ tự là lý do phổ biến khiến hồ sơ bị trễ.",
           "A transfer can move quickly when every step happens in the right order and on the right date. Out-of-order steps are a common cause of delays."),
         [T("Chọn trường mới phù hợp và nhận thư nhập học.", "Choose a better-fit school and get admitted."),
          T("Báo DSO trường hiện tại để đặt ngày release SEVIS.", "Ask your current DSO to set the SEVIS release date."),
          T("Nhận I-20 chuyển trường và bắt đầu học trong thời hạn quy định (thường trong vòng 5 tháng).", "Get the transfer I-20 and start classes within the required window (generally within 5 months).")],
         url('transfer', lang), T("Chuyển trường F-1", "F-1 transfer")),
        ('money', T("Gia đình gặp khó khăn tài chính", "Family financial hardship"),
         T("Biến cố như mất học bổng, tỷ giá biến động mạnh hay nguồn tài trợ thay đổi đột ngột không có nghĩa là phải bỏ học.",
           "Setbacks like losing aid, sharp exchange-rate swings or a sudden change in your sponsor’s finances don’t have to end your studies."),
         [T("Hỏi trường về học bổng, kế hoạch đóng học phí và việc làm trong trường (tối đa 20 giờ/tuần khi đang học).", "Ask your school about aid, payment plans and on-campus work (up to 20 hours/week in session)."),
          T("Nếu đã học đủ một năm học, DSO có thể đề xuất để bạn nộp I-765 diện (c)(3)(iii).", "After one full academic year, your DSO may recommend you for an I-765 under (c)(3)(iii)."),
          T("USCIS quyết định; chỉ đi làm sau khi nhận thẻ EAD.", "USCIS decides; work only after you receive the EAD.")],
         url('hardship', lang), T("Giấy phép làm việc", "Work permit")),
    ]
    _sc = ''.join(f\'\'\'<article class="rd-sol rd-sol-{k}"><div class="rd-sol-n">{i + 1:02d}</div><h3>{e(ti)}</h3><p>{e(fa)}</p>
<h4>{T("Hướng giải quyết", "The way forward")}</h4><ul>{"".join(f"<li>{e(s)}</li>" for s in st)}</ul><a class="more" href="{u}">{e(lb)} →</a></article>\'\'\' for i, (k, ti, fa, st, u, lb) in enumerate(sols))
    solutions = f\'\'\'<section class="section rd-sol-sec" id="kho-khan-giai-phap"><div class="wrap">
<div class="intro-split"><div>{eyebrow(T("Khó khăn thường gặp & giải pháp", "Common challenges & solutions"))}<h2>{T("Gặp khó khăn? Luôn có hướng đi tiếp", "Hit a setback? There is a way forward")}</h2></div>
<p class="lead">{T("Chúng tôi làm việc mỗi ngày với những tình huống du học sinh hay gặp nhất. Mục tiêu luôn là giúp bạn tiếp tục học tại Mỹ, hoàn thành bằng cấp và xây dựng sự nghiệp — bằng giải pháp đúng quy định, không hứa hẹn kết quả.", "We work with these situations every day. The goal is always to help you keep studying in the U.S., finish your degree and build your career — with compliant solutions and no promised outcomes.")}</p></div>
<div class="rd-sol-grid">{_sc}</div>
<div class="rd-promise"><div><strong>{T("Thông điệp của chúng tôi", "Our message")}</strong><p>{T("Một khó khăn không định nghĩa hành trình của bạn. Hiểu đúng quy định, hành động sớm và có người đồng hành — bạn có thể tiếp tục học, lấy bằng và phát triển nghề nghiệp tương lai.", "One setback doesn’t define your journey. Understand the rules, act early and have someone in your corner — you can keep studying, earn your degree and grow your career.")}</p></div>{book_btn(lang)}</div>
</div></section>\'\'\'
'''
anchor = "    steps_ = ["
assert anchor in t
t = t.replace(anchor, sol_code + "\n" + anchor, 1)
t = t.replace("body = hero + split + journey", "body = hero + ticker + split + solutions + journey")
t = t.replace('<ol class="rd-journey">', '<ol class="rd-journey rd-timeline">')

# home qa teaser: add academic question
t = t.replace('T("Bị “out of status” thì phải làm gì?", "What if I fall out of status?"),',
              'T("Bị “out of status” thì phải làm gì?", "What if I fall out of status?"),\n          T("Bị rớt môn có mất tình trạng F-1 không?", "Does failing a class end my F-1 status?"),')

# --- Q&A hub: new first group
grp = '''    solve = [
        (T('Visa F-1 trong hộ chiếu đã hết hạn nhưng tôi vẫn đang học — có sao không?', 'My F-1 visa stamp expired but I’m still studying — is that a problem?'),
         T('Thường là không. Visa chỉ dùng để xin nhập cảnh; tình trạng F-1 của bạn phụ thuộc vào việc duy trì học tập theo quy định, I-20 còn hiệu lực, hồ sơ SEVIS Active và I-94 hợp lệ. Visa hết hạn khi đang ở Mỹ là bình thường. Nếu bạn ra khỏi Mỹ, thường cần xin visa F-1 mới tại lãnh sự trước khi quay lại.',
           'Usually not. The visa is only for requesting entry; your F-1 status depends on maintaining your studies, a valid I-20, an Active SEVIS record and a valid I-94. A visa expiring while you are in the U.S. is normal. If you travel abroad, you usually need a new F-1 visa from a consulate before returning.')),
        (T('Chương trình học sắp hết hạn trên I-20 nhưng tôi chưa học xong?', 'My I-20 end date is near but I haven’t finished?'),
         T('Hãy gặp DSO trước ngày kết thúc trên I-20 để xin gia hạn chương trình (program extension) nếu có lý do học tập hoặc y tế hợp lệ. Để quá hạn có thể làm bạn mất tình trạng.',
           'See your DSO before the I-20 end date about a program extension if you have a valid academic or medical reason. Letting it lapse can cost you your status.')),
        (T('Bị rớt môn hoặc bị academic probation có làm mất tình trạng F-1 không?', 'Does failing a class or academic probation end my F-1 status?'),
         T('Rớt môn tự nó không làm mất tình trạng nếu bạn vẫn đăng ký đủ tín chỉ toàn thời gian. Tuy nhiên academic probation, đình chỉ (suspension) hoặc bị cho thôi học có thể khiến trường chấm dứt hồ sơ SEVIS. Hãy gặp academic advisor và DSO sớm để có kế hoạch: học lại, giảm tải môn học có phép, hoặc xem xét chuyển sang chương trình phù hợp hơn.',
           'Failing a class by itself doesn’t end status if you remain enrolled full-time. Academic probation, suspension or dismissal, however, can lead your school to terminate your SEVIS record. See your advisor and DSO early to plan a retake, an authorized reduced load, or a better-fit program.')),
        (T('Reduced Course Load (RCL) là gì?', 'What is a Reduced Course Load (RCL)?'),
         T('Theo 8 CFR 214.2(f)(6)(iii), DSO có thể cho phép học dưới mức toàn thời gian vì khó khăn học tập ban đầu (tiếng Anh hoặc kỹ năng đọc, chưa quen phương pháp học tại Mỹ, xếp lớp không phù hợp) — tối thiểu 6 tín chỉ, chỉ một lần mỗi bậc học, và phải học lại toàn thời gian ở kỳ kế tiếp. Ngoài ra có RCL vì lý do y tế (tổng cộng tối đa 12 tháng). Tự ý giảm tín chỉ khi chưa được DSO cho phép là vi phạm tình trạng.',
           'Under 8 CFR 214.2(f)(6)(iii), your DSO may authorize less than a full course load for initial academic difficulty (English or reading, unfamiliarity with U.S. teaching methods, improper course placement) — at least 6 credits, once per program level, returning to full-time the next term. There is also a medical RCL (up to 12 months in total). Dropping below full-time without DSO approval is a status violation.')),
        (T('Muốn chuyển trường nhanh thì cần làm gì?', 'How do I transfer schools quickly?'),
         T('Đi đúng thứ tự: nhận thư nhập học của trường mới → báo DSO trường hiện tại để đặt ngày release SEVIS → nhận I-20 chuyển trường → bắt đầu học ở trường mới trong thời hạn quy định (thường trong vòng 5 tháng). Bạn cần đang duy trì tình trạng; chuẩn bị sớm giúp tránh chậm trễ.',
           'Follow the order: get admitted to the new school → ask your current DSO to set the SEVIS release date → receive the transfer I-20 → start classes within the required window (generally within 5 months). You must be maintaining status; preparing early helps avoid delays.')),
        (T('Gia đình đột ngột gặp khó khăn tài chính — tôi có phải bỏ học?', 'My family suddenly can’t afford tuition — do I have to quit?'),
         T('Không nhất thiết. Hỏi trường về học bổng, kế hoạch đóng học phí và việc làm trong trường (tối đa 20 giờ/tuần khi đang học). Nếu đã học đủ một năm học và biến cố nằm ngoài tầm kiểm soát, DSO có thể đề xuất để bạn nộp I-765 diện (c)(3)(iii). USCIS quyết định và không có kháng cáo khi bị từ chối.',
           'Not necessarily. Ask your school about aid, payment plans and on-campus work (up to 20 hours/week in session). After one full academic year, if the hardship was beyond your control, your DSO may recommend you for an I-765 under (c)(3)(iii). USCIS decides and there is no appeal if denied.')),
    ]
'''
anchor = "    return [\n        ('tinh-trang-f1'"
assert anchor in t
t = t.replace(anchor, grp + "    return [\n        ('kho-khan-giai-phap', T('Khó khăn thường gặp & giải pháp', 'Common challenges & solutions'), solve,\n         [('eCFR – 8 CFR 214.2(f)', ECFR_F), ('Study in the States (DHS/ICE)', SITS), ('USCIS – Form I-539', USCIS_I539)],\n         [('reinstatement', T('Khôi phục F-1', 'F-1 reinstatement')), ('transfer', T('Chuyển trường F-1', 'F-1 transfer')), ('hardship', T('Giấy phép làm việc', 'Work permit'))]),\n        ('tinh-trang-f1'", 1)
t = t.replace("T('Hỏi đáp cho du học sinh & phụ huynh: visa, giấy phép đi làm, thẻ xanh', 'Q&A for students & parents: status, work permits, green cards')",
              "T('Hỏi đáp cho du học sinh & phụ huynh: visa, tình trạng F-1, giấy phép đi làm, thẻ xanh', 'Q&A for students & parents: visas, F-1 status, work permits, green cards')")
p.write_text(t)
import ast; ast.parse(t); print('patched ok')
