"""Student support, School transfer, The English Island, Reviews. Copy from existing pages."""
import json
from pages_base import *

def student(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    H4 = [T('Đối tượng áp dụng', 'Eligible applicants'), T('Giấy tờ cơ bản cần chuẩn bị', 'Standard required documents'), T('Hỗ trợ của Du Học Cùng Con', 'Support from Du Hoc Cung Con')]
    blocks = [
     ('i-20', T('Ghi danh & xin thư nhập học', 'School placement & admission'), 'Form I-20 / SEVP', [
       [T('Học sinh, sinh viên đang ở Mỹ muốn đăng ký chương trình ESL, cao đẳng cộng đồng, đại học hoặc sau đại học được chứng nhận SEVP.', 'Students in the U.S. seeking admission to SEVP-certified ESL programs, community colleges, universities, or graduate programs.'), T('Sinh viên tìm trường đối tác uy tín tại Georgia và trên toàn nước Mỹ với lịch khai giảng linh hoạt, học phí hợp lý.', 'Students looking for reputable partner institutions in Georgia and nationwide with flexible intakes and affordable tuition.')],
       [T('Hộ chiếu còn hạn, giấy tờ tình trạng cư trú hiện tại (I-94), bảng điểm/bằng cấp đã dịch sang tiếng Anh.', 'Valid passport, proof of current status (I-94), and transcripts/diplomas translated into English.'), T('Sao kê ngân hàng tại Mỹ hoặc chứng từ bảo trợ tài chính đáp ứng yêu cầu cấp I-20 của trường.', 'U.S. bank statements or sponsorship records meeting the school’s I-20 funding requirements.')],
       [T('Nộp hồ sơ nhập học với tư cách đại diện tuyển sinh chính thức của các trường đối tác như The English Island (Atlanta & Norcross, GA) và Pacific American Global University (PAGU).', 'Direct admission support as an official recruitment representative for partners such as The English Island (Atlanta & Norcross, GA) and Pacific American Global University (PAGU).'), T('Dịch thuật học bạ, sắp xếp hồ sơ ghi danh và làm việc trực tiếp với DSO của trường để nhận I-20.', 'Transcript translation, enrollment packet assembly, and coordination with the school’s DSO for timely I-20 issuance.')]]),
     ('cos', T('Chuyển đổi diện sang F-1 tại Mỹ', 'Onshore change of status to F-1'), 'Form I-539', [
       [T('Người đang ở Mỹ theo diện hợp pháp (B-1/B-2, J-1, H-4/F-2…) muốn chuyển sang F-1 mà không cần rời Hoa Kỳ.', 'Individuals in valid status (B-1/B-2, J-1, H-4/F-2…) wishing to change to F-1 without leaving the U.S.')],
       [T('I-20 diện “Change of Status” do trường SEVP cấp và biên lai phí SEVIS I-901.', '“Change of Status” I-20 from an SEVP-certified school and SEVIS I-901 fee receipt.'), T('Hộ chiếu, I-94, bằng chứng duy trì tình trạng hợp pháp, chứng minh tài chính và thư trình bày kế hoạch học tập.', 'Passport, I-94, proof of maintaining status, financial documents, and a statement of academic purpose.')],
       [T('Điền đơn I-539 chính xác và hướng dẫn đóng phí SEVIS I-901.', 'Accurate preparation of Form I-539 and guidance on paying the SEVIS I-901 fee.'), T('Sắp xếp mục lục hồ sơ, định dạng thư kế hoạch học tập và giấy tờ tài chính theo quy cách USCIS.', 'Exhibit indexing, statement formatting, and financial documentation organized to USCIS standards.')]]),
     ('sevis', T('Chuyển trường & hồ sơ SEVIS', 'School transfer & SEVIS records'), 'SEVIS Record Transfer', [
       [T('Sinh viên F-1 muốn chuyển SEVIS sang trường khác, chuyển bậc học (ESL lên cao đẳng/đại học) hoặc chuyển về Georgia.', 'F-1 students transferring SEVIS to another school, advancing levels (ESL to college), or relocating to Georgia.')],
       [T('I-20 hiện tại, I-94, hộ chiếu và bảng điểm xác nhận đang học toàn thời gian.', 'Current I-20, I-94, passport, and transcripts confirming full-time enrollment.'), T('Thư chấp nhận của trường mới và chứng từ tài chính cập nhật.', 'Acceptance letter from the new school and updated financial documents.')],
       [T('Hoàn thiện biểu mẫu Transfer-out / Transfer-in giữa DSO của hai trường đúng thời hạn.', 'Transfer-out and transfer-in forms between both schools’ DSOs within deadlines.'), T('Theo dõi ngày chuyển SEVIS và cấp I-20 mới để đảm bảo tình trạng F-1 liên tục.', 'Tracking SEVIS release dates and new I-20 issuance to keep F-1 status uninterrupted.')]]),
     ('reinstatement', T('Khôi phục tình trạng F-1', 'F-1 status reinstatement'), 'Form I-539 Reinstatement', [
       [T('Sinh viên F-1 bị chấm dứt SEVIS (Terminated) do nguyên nhân ngoài ý muốn và đủ điều kiện xin khôi phục ngay tại Mỹ.', 'F-1 students whose SEVIS was terminated due to circumstances beyond their control and who qualify to apply onshore.')],
       [T('I-20 mới có đề xuất khôi phục (Reinstatement I-20) do DSO cấp.', 'New I-20 with a reinstatement recommendation issued by the DSO.'), T('Thư giải trình hoàn cảnh, bảng điểm, I-94 và chứng minh tài chính cập nhật.', 'Explanation letter, transcripts, I-94, and updated financial documents.')],
       [T('Điền đơn I-539, dịch thuật giấy tờ chứng minh lý do khách quan và sắp xếp trọn bộ hồ sơ.', 'Form I-539 preparation, translation of supporting evidence, and full packet assembly.'), T('Phối hợp với DSO rà soát chữ ký SEVIS và biên lai lệ phí trước khi gửi USCIS.', 'Coordination with the DSO to verify SEVIS signatures and fee receipts before filing.')]]),
     ('work', T('Giấy phép làm việc cho sinh viên', 'Student work authorization'), 'CPT / OPT / I-765', [
       [T('<strong>OPT & STEM OPT:</strong> làm việc tạm thời đúng chuyên ngành (trước hoặc sau tốt nghiệp).', '<strong>OPT & STEM OPT:</strong> temporary employment related to the major (pre- or post-completion).'), T('<strong>CPT:</strong> thực tập gắn với tín chỉ môn học, được DSO xác nhận trên I-20.', '<strong>CPT:</strong> internship integral to the curriculum, endorsed on the I-20 by the DSO.'), T('<strong>Khó khăn tài chính nghiêm trọng (I-765):</strong> cho sinh viên F-1 gặp biến cố tài chính bất khả kháng.', '<strong>Severe economic hardship (I-765):</strong> for F-1 students facing unforeseen financial hardship.')],
       [T('I-20 đã có xác nhận của DSO, ảnh thẻ đúng quy định và giấy tờ liên quan.', 'DSO-endorsed I-20, compliant passport-style photos, and related documents.')],
       [T('Hướng dẫn chuẩn bị hồ sơ và hoàn thiện đơn I-765 (trực tuyến hoặc bản giấy).', 'Document preparation and completion of Form I-765 (online or paper).'), T('Theo dõi mốc thời gian nộp đơn (khung 30/60 ngày của USCIS) để tránh trễ hạn.', 'Tracking USCIS filing windows (30-day / 60-day) to prevent late filing.')]]),
    ]
    toc = ''.join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t, f, _ in blocks)
    body = hero(lang, T('Dịch vụ hỗ trợ du học sinh quốc tế tại Mỹ', 'Support services for international students in the U.S.'),
                T('Hành trình du học tại Hoa Kỳ không chỉ dừng lại ở tấm vé máy bay, mà là cả quá trình thích nghi và duy trì tình trạng học tập hợp pháp nơi đất khách. Với đội ngũ đặt tại Georgia và làm việc trực tuyến với sinh viên trên khắp 50 tiểu bang, PN Immigration &amp; Education Services LLC (Du Học Cùng Con) cung cấp dịch vụ hỗ trợ du học sinh tại Mỹ toàn diện — đồng hành cùng sinh viên quốc tế và phụ huynh Việt Nam từ thủ tục hồ sơ học vụ, chuyển trường SEVIS cho đến ổn định đời sống thực tế tại Hoa Kỳ.', 'Studying in the United States doesn’t end with a plane ticket — it is a whole process of adapting and maintaining lawful student status far from home. With a Georgia-based team working online with students in all 50 states, PN Immigration &amp; Education Services LLC (Du Hoc Cung Con) provides comprehensive support services for international students in the U.S. — walking alongside international students and Vietnamese parents from academic paperwork and SEVIS school transfers to settling into everyday life in the United States.'),
                [(T('Hỗ trợ du học sinh', 'Student services'), None)])
    WORK_H = [T('Các diện làm việc', 'Employment categories'), H4[1], H4[2]]
    body += sec(f'''<div class="scope-notice" role="note"><span class="scope-ico" aria-hidden="true">ⓘ</span><p><strong>{T("Phạm vi hỗ trợ dịch vụ:", "Service scope:")}</strong> {T("Các dịch vụ dành cho Du học sinh của chúng tôi chỉ áp dụng cho sinh viên Việt Nam và đương đơn đang sinh sống hợp pháp tại Hoa Kỳ. Chúng tôi không tiếp nhận hồ sơ xin visa du học ban đầu nộp từ Việt Nam hoặc ngoài nước Mỹ.", "Our student services apply only to Vietnamese students and applicants currently living lawfully in the United States. We do not accept initial student visa applications filed from Vietnam or from outside the U.S.")}</p></div>
<ul class="toc">{toc}</ul>''' + ''.join(svc_block(a, t, f, list(zip(WORK_H if a == 'work' else H4, cols))) for a, t, f, cols in blocks))

    body += sec(f'''<div class="split"><div><h2>{T("Mạng lưới đối tác giáo dục tại Hoa Kỳ", "Our education partner network")}</h2>
<p>{T("Du Học Cùng Con là đơn vị phụ trách tuyển sinh và dịch vụ sinh viên chính thức của nhiều trường ngôn ngữ, cao đẳng, đại học — từ chương trình Anh ngữ chuyên sâu đến bậc đại học và sau đại học. Đặc biệt với chương trình Day 1 CPT, du học sinh được phép đi thực tập ngay khi bắt đầu khóa học.", "Du Hoc Cung Con is the official admissions and student services partner of many language schools, colleges and universities — from intensive English to undergraduate and graduate programs, including Day 1 CPT programs.")}</p>
{checks([T("<strong>Có mặt tại Mỹ:</strong> đăng ký hoạt động tại Georgia, hỗ trợ trực tuyến cho du học sinh trên khắp 50 tiểu bang, không qua trung gian.", "<strong>Based in the U.S.:</strong> registered in Georgia and supporting students online in all 50 states, with no intermediaries."), T("<strong>Lộ trình thực tế:</strong> tư vấn dựa trên mục tiêu học tập và điều kiện thực tế của từng gia đình.", "<strong>Practical pathways:</strong> realistic options tailored to each student’s goals and family budget."), T("<strong>Định hướng tại chỗ:</strong> hỗ trợ tân sinh viên hòa nhập, kết nối cộng đồng tại các cơ sở The English Island ở Atlanta và Norcross.", "<strong>On-site orientation:</strong> settling-in help and community connections at The English Island campuses in Atlanta and Norcross.")])}
<div class="btn-row"><a class="btn btn-outline" href="{url("partners", lang)}">{T("Trường đối tác →", "Partner schools →")}</a><a class="btn btn-outline" href="{url("transfer", lang)}">{T("Chuyển trường SEVIS →", "SEVIS transfer →")}</a></div></div>
<div class="photo">{pick("tei-lobby", sizes="(min-width: 900px) 560px, 100vw")}</div></div>''', 'alt')
    return finish_service(lang, 'student', body,
            T('Dịch vụ hỗ trợ du học sinh tại Mỹ | Du Học Cùng Con', 'Support services for international students in the U.S. | Du Hoc Cung Con'),
            T('Hỗ trợ du học sinh tại Mỹ: xin Form I-20, chuyển đổi sang F-1, chuyển trường SEVIS, khôi phục F-1, giấy phép làm việc CPT/OPT và định hướng tại Georgia.', 'Support services for international students in the U.S.: Form I-20 admissions, change of status to F-1, SEVIS transfers, F-1 reinstatement, and CPT/OPT guidance.'))

def transfer(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    cities = ['Seattle, WA', 'San Francisco, CA', 'Orange County, CA', 'San Diego, CA', 'Wichita, KS', 'Dallas, TX', 'Houston, TX', 'Illinois', 'Michigan', 'Atlanta, GA', 'Norcross, GA', 'Florida', 'Miami, FL', 'Virginia', 'New Jersey', 'New York', 'Massachusetts', 'Boston, MA']
    body = hero(lang, T('Dịch vụ hỗ trợ chuyển trường F-1 (SEVIS Transfer) cho sinh viên tại Mỹ', 'F-1 school transfer (SEVIS) assistance in the U.S.'),
                geo_line(lang),
                [(T('Hỗ trợ du học sinh', 'Student services'), url('student', lang)), (T('Chuyển trường F-1', 'F-1 school transfer'), None)])
    chips = ''.join(f'<li><span class="chip">{c}</span></li>' for c in cities)
    body += sec(f'''<div class="split"><div><h2>{T("Trường ESL, cao đẳng & đại học học phí phù hợp tại nhiều bang", "Affordable ESL schools, colleges and universities across many states")}</h2>
<p>{T("Với quy trình tuyển sinh bài bản, đội ngũ hỗ trợ sinh viên của PN kết nối học sinh, sinh viên quốc tế với các trường Anh ngữ ESL, cao đẳng và đại học được kiểm định có mức học phí phù hợp tại nhiều bang ở Mỹ — giúp việc ghi danh I-20 và chuyển trường F-1 thuận lợi hơn.", "With a streamlined admissions process, PN’s student support team connects international students with affordable ESL schools, community colleges, and accredited universities across multiple U.S. states — simplifying Form I-20 enrollment and F-1 transfers nationwide.")}</p>
<p class="muted small">{T("Khu vực có trường đối tác:", "Areas with partner school options:")}</p><ul class="toc chips-static">{chips}</ul></div>
<div class="photo">{pick("visit", sizes="(min-width: 900px) 560px, 100vw")}</div></div>''')
    body += sec(f'<h2>{T("Khi nào du học sinh cần chuyển trường SEVIS?", "Common reasons for an F-1 SEVIS school transfer")}</h2><div class="grid-3" style="margin-top:20px">' + ''.join(f'<div class="card"><h3>{e(a)}</h3><p class="muted">{e(b)}</p></div>' for a, b in [
        (T('Học phí hoặc lịch học linh hoạt hơn', 'Academic & schedule flexibility'), T('Tìm môi trường phù hợp với năng lực tiếng Anh, ngân sách gia đình hoặc định hướng nghề nghiệp mới.', 'Moving to a school whose programs better align with your academic goals and budget.')),
        (T('Chuyển tiếp bậc học', 'Advancing to a new academic level'), T('Hoàn tất chương trình ESL để chuyển lên cao đẳng, đại học hoặc sau đại học tại Mỹ.', 'Transitioning from an intensive English program into a college, university, or master’s program.')),
        (T('Chuyển bang để gần gia đình', 'Relocating to a new state'), T('Đăng ký nhập học tại trường mới ở nơi sinh sống mới mà vẫn giữ nguyên tình trạng F-1 hợp pháp.', 'Maintaining active F-1 status while moving to live near relatives in another U.S. city or state.'))]) + '</div>', 'alt')
    body += sec(f'<div class="center"><h2>{T("Quy trình hỗ trợ chuyển trường trực tuyến", "Our online transfer process")}</h2></div><div style="margin-top:20px">' + steps([
        (T('Chọn trường & rà soát mốc thời gian SEVIS', 'School selection & SEVIS timeline review'), T('Kiểm tra I-20 hiện tại, xác định hạn chót chuyển hồ sơ (grace period hoặc kết thúc học kỳ) để không gián đoạn tình trạng lưu trú.', 'We check your current I-20 and confirm the transfer deadline (grace period or end of term) so your status is not interrupted.')),
        (T('Xin thư chấp nhận nhập học', 'Apply for an acceptance letter'), T('Chuẩn bị học bạ, chứng minh tài chính và nộp đơn vào trường mới — bao gồm các đối tác như The English Island, Pacific American Global University và California Miramar University.', 'We prepare transcripts and financial documents and apply to the new school — including partners such as The English Island, Pacific American Global University and California Miramar University.')),
        (T('Hoàn tất biểu mẫu chuyển SEVIS', 'Complete the SEVIS transfer-in form'), T('Hướng dẫn gửi yêu cầu chuyển SEVIS từ trường cũ sang trường mới để nhận I-20 mới chính thức.', 'We guide you through requesting the SEVIS release from your current school so the new school can issue your new I-20.'))]) + '</div>')
    faqs = __import__('faqs', fromlist=['FAQS']).FAQS(lang).get('transfer') or []
    body += sec(faq_block(lang, faqs))
    body += cta_band(lang, T('Bạn cần chuyển trường gấp hoặc muốn tìm trường phù hợp tại Mỹ?', 'Need timely help transferring schools in the U.S.?'), T('Liên hệ ngay với đội ngũ Du Học Cùng Con để được rà soát hồ sơ trực tuyến miễn phí.', 'Connect with Du Hoc Cung Con for a complimentary online transfer timeline review.'))
    return {'title': T('Dịch vụ hỗ trợ chuyển trường F-1 tại Mỹ (SEVIS) | Du Học Cùng Con', 'F-1 school transfer (SEVIS) assistance | Du Hoc Cung Con'),
            'desc': T('Hỗ trợ thủ tục chuyển trường F-1 tại Mỹ (SEVIS Transfer) trực tuyến, đúng quy định: chọn trường, xin I-20 mới, chuyển hồ sơ SEVIS.', 'Streamlined SEVIS transfer support for F-1 international students changing schools in the U.S.: school selection, new Form I-20 and SEVIS release.'),
            'body': body, 'ld': faq_ld(faqs)}

def tei(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    body = hero(lang, T('Hỗ trợ sinh viên tại The English Island – Atlanta & Norcross', 'Student support at The English Island – Atlanta & Norcross'),
                geo_line(lang),
                [('The English Island', None)])
    body += sec(f'''<div class="split"><div>
<p>{T("The English Island là học viện đào tạo Anh ngữ chuyên sâu (ESL) tại Georgia, với trụ sở chính ở Atlanta và cơ sở mới tại Norcross (sắp hoạt động) — cung cấp các chương trình tiếng Anh học thuật, giao tiếp và luyện thi cho sinh viên quốc tế diện visa F-1. Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của The English Island (Atlanta & Norcross, Georgia), đồng hành cùng sinh viên hoàn tất thủ tục nhập học, xin Form I-20 và chuyển trường SEVIS nhanh chóng, minh bạch.", "The English Island is an established English as a Second Language (ESL) institution in Georgia, with its main campus in Atlanta and a new campus in Norcross (opening soon), offering intensive English and academic preparation programs for F-1 international students. Du Hoc Cung Con is the authorized Vietnamese student support partner of The English Island (Atlanta & Norcross, Georgia), providing streamlined admissions assistance, Form I-20 guidance, and SEVIS transfer support.")}</p>
<a class="btn btn-outline" href="https://www.theenglishisland.com/" target="_blank" rel="noopener">{T("Website The English Island ↗", "The English Island website ↗")}</a></div>
<div class="photo">{pick("tei-banner", sizes="(min-width: 900px) 560px, 100vw")}</div></div>''')
    cards = [
     (T('Hỗ trợ song ngữ tại trường', 'On-campus bilingual support'), [T('Điều phối viên nói tiếng Việt có mặt tại trường để giải đáp thắc mắc hành chính, lịch học, điểm danh và yêu cầu tín chỉ toàn thời gian.', 'Vietnamese-speaking coordinators on site for administrative questions, schedules, attendance, and full-time enrollment requirements.'), T('Cầu nối giữa sinh viên Việt Nam, ban quản lý nhà trường và DSO.', 'A communication bridge between Vietnamese students, school administrators, and DSOs.'), T('Định hướng đầu khóa, xếp lớp theo trình độ và thông tin cộng đồng tại Norcross, Duluth và Atlanta.', 'New student orientation, level placement, and local community information for Norcross, Duluth, and metro Atlanta.')]),
     (T('Hồ sơ & tình trạng F-1', 'F-1 status & applications'), [T('<strong>Chuyển đổi sang F-1 (I-539)</strong> cho đương đơn đủ điều kiện đang ở Mỹ (B-1/B-2 hoặc diện hợp pháp khác).', '<strong>Change of status to F-1 (I-539)</strong> for eligible applicants inside the U.S. (B-1/B-2 or other valid status).'), T('<strong>Chuyển trường SEVIS</strong> từ trường cũ sang The English Island đúng thời hạn.', '<strong>SEVIS transfers</strong> from previous schools to The English Island within deadlines.'), T('<strong>Khôi phục tình trạng F-1</strong>: chuẩn bị hồ sơ và mẫu I-539.', '<strong>F-1 reinstatement</strong>: packet assembly and Form I-539 preparation.')]),
     (T('Tuyển sinh & nhập học', 'Admissions & enrollment'), [T('Tiếp nhận hồ sơ nhập học, kiểm tra giấy tờ và sắp xếp chứng từ tài chính để xin I-20.', 'Application intake, identity document checks, and financial documentation for I-20 issuance.'), T('Hỗ trợ đăng ký bài kiểm tra xếp lớp và theo dõi với phòng tuyển sinh.', 'Placement test registration and follow-up with the admissions office.'), T('Kỳ học International Student Program kéo dài 10 tuần (18 giờ/tuần trong 9 tuần, 162 giờ) theo lịch chính thức của trường, phù hợp trước khi chuyển tiếp lên cao đẳng hoặc đại học.', 'International Student Program terms last 10 weeks (18 hours a week for 9 weeks, 162 hours) on the school’s official calendar, before transferring to a U.S. college or university.')]),
    ]
    body += sec('<div class="grid-3">' + ''.join(f'<div class="card"><h3>{e(t)}</h3>{checks(items)}</div>' for t, items in cards) + '</div>', 'alt')
    body += sec(f'''<h2>{T("Cơ sở học tập & trụ sở chính", "Campus & headquarters")}</h2><p class="muted">{T("Thông tin liên hệ của trường The English Island:", "Contact details for The English Island:")}</p>
<div class="grid-2 campus-cards" style="margin-top:16px">
<div class="card campus-card">
<h3>{T("Atlanta (Trụ sở chính)", "Atlanta (Headquarters)")}</h3>
<p class="campus-addr">2030 Powers Ferry Rd SE, Suite 130, Atlanta, GA 30339</p>
<p class="muted">{T("Cơ sở đang hoạt động tại Atlanta — tiếp nhận hồ sơ nhập học và hỗ trợ sinh viên Việt Nam tại trụ sở chính của trường.", "The school’s main operating campus in Atlanta — admissions intake and Vietnamese student support at headquarters.")}</p>
<div class="campus-meta">
<p class="campus-contact"><span>{T("Điện thoại", "Phone")}: <a href="tel:+16783248760">678-324-8760</a></span><span>WhatsApp: <a href="https://wa.me/14049738811" target="_blank" rel="noopener">404-973-8811</a></span></p>
<p class="campus-email">Email: <a href="mailto:admin@theenglishisland.com">admin@theenglishisland.com</a></p>
</div></div>
<div class="card campus-card">
<h3>{T("Norcross", "Norcross")}</h3>
<p class="campus-addr">3150 Holcomb Bridge Rd, Norcross, GA 30071 <span class="chip-soon">{T("Cơ sở mới – Sắp hoạt động", "New Campus – Opening Soon")}</span></p>
<p class="muted">{T("Sắp khai trương tại trung tâm cộng đồng người Việt ở Georgia, gần Duluth, Doraville và Buford.", "Opening soon in the heart of Georgia’s Vietnamese community, close to Duluth, Doraville, and Buford.")}</p>
<div class="campus-meta">
<p class="campus-contact"><span>{T("Điện thoại", "Phone")}: <a href="tel:+17142513679">+1 (714) 251-3679</a></span><span>WhatsApp: <a href="https://wa.me/17142513679" target="_blank" rel="noopener">+1 (714) 251-3679</a></span></p>
<p class="campus-email">Email: <a href="mailto:support@theenglishisland.com">support@theenglishisland.com</a></p>
</div></div></div>
''')
    tei_ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'EducationalOrganization', 'name': 'The English Island – Atlanta (Headquarters)',
             'url': 'https://www.theenglishisland.com/',
             'address': {'@type': 'PostalAddress', 'streetAddress': '2030 Powers Ferry Rd SE, Suite 130',
                         'addressLocality': 'Atlanta', 'addressRegion': 'GA', 'postalCode': '30339', 'addressCountry': 'US'},
             'telephone': '+1-678-324-8760', 'email': 'admin@theenglishisland.com'},
            {'@type': 'EducationalOrganization', 'name': 'The English Island – Norcross (New campus, opening soon)',
             'url': 'https://www.theenglishisland.com/',
             'address': {'@type': 'PostalAddress', 'streetAddress': '3150 Holcomb Bridge Rd',
                         'addressLocality': 'Norcross', 'addressRegion': 'GA', 'postalCode': '30071', 'addressCountry': 'US'},
             'telephone': '+1-714-251-3679', 'email': 'support@theenglishisland.com'},
        ],
    }
    start_html = f"""<div class="prose" id="lich-khai-giang">
<h2>{T("Lịch khai giảng", "Start dates")}</h2>
<p>{T("Các ngày dưới đây được lấy từ lịch học chính thức năm 2026 của The English Island (chương trình 9 tuần / 162 giờ, trong kỳ 10 tuần). Ngày và hạn chót có thể được trường cập nhật; luôn đối chiếu trang lịch của trường.",
      "The dates below are taken from The English Island’s official 2026 academic calendar (9-week / 162-hour program within a 10-week term). Dates and deadlines can be updated by the school; always check the school’s calendar page.")}
 <a href="https://www.theenglishisland.com/academic-calendar/" target="_blank" rel="noopener">theenglishisland.com/academic-calendar</a></p>
<table class="data">
<thead><tr><th>{T("Kỳ", "Term")}</th><th>{T("Ngày bắt đầu", "Start date")}</th><th>{T("Ngày kết thúc", "End date")}</th><th>{T("Ngày lễ (không học)", "Holidays (no class)")}</th><th>{T("Hạn chót nhận học viên mới", "Last day to add new students")}</th></tr></thead>
<tbody>
<tr><td>{T("Kỳ 1", "Term 1")}</td><td>1/6/2026</td><td>3/13/2026</td><td>1/19 {T("Ngày Martin Luther King Jr.", "Martin Luther King Jr. Day")}</td><td>1/28/2026</td></tr>
<tr><td>{T("Kỳ 2", "Term 2")}</td><td>3/17/2026</td><td>5/22/2026</td><td></td><td>4/8/2026</td></tr>
<tr><td>{T("Kỳ 3", "Term 3")}</td><td>5/26/2026</td><td>7/31/2026</td><td>7/3 {T("Ngày Độc lập (Thứ Sáu)", "Independence Day (Friday)")}</td><td>6/17/2026</td></tr>
<tr><td>{T("Kỳ 4", "Term 4")}</td><td>8/4/2026</td><td>10/9/2026</td><td>9/7 Labor Day</td><td>8/26/2026</td></tr>
</tbody>
</table>
<p>{T("Kỳ 5 năm 2026 được công bố trên lịch chính thức của trường (hạn chót nhận học viên mới: 11/4/2026; nghỉ Lễ Tạ ơn 11/25–11/27; trường đóng cửa 12/19/2026–1/4/2027). Ngày bắt đầu và kết thúc đầy đủ của kỳ 5 cần đối chiếu trực tiếp trên bảng của trường.",
      "Term 5 of 2026 is published on the school’s official calendar (last day to add new students: 11/4/2026; Thanksgiving holiday 11/25–11/27; school closed 12/19/2026–1/4/2027). Read Term 5’s full start and end dates directly on the school’s table.")}</p>
<p class="muted">{T("Học phí và khung giờ lớp (tham khảo, có thể thay đổi) được trường công bố tại",
                    "Tuition and class-time options (for reference, and subject to change) are published by the school at")}
 <a href="https://www.theenglishisland.com/tuition/" target="_blank" rel="noopener">theenglishisland.com/tuition</a>.
 {T("Chương trình F-1: 1.599 USD/1 kỳ; 2.899 USD/2 kỳ; 3.999 USD/3 kỳ; 4.999 USD/4 kỳ. Khung giờ: sáng Thứ Hai–Thứ Năm 8:30–13:00; tối Thứ Hai–Thứ Năm 18:00–22:30; hoặc 2 ngày/tuần 8:30–17:50.",
    "F-1 program: $1,599 for 1 term; $2,899 for 2 terms; $3,999 for 3 terms; $4,999 for 4 terms. Schedule options: morning Monday–Thursday 8:30 a.m.–1:00 p.m.; night Monday–Thursday 6:00–10:30 p.m.; or two days per week 8:30 a.m.–5:50 p.m.")}</p>
</div>"""
    body += sec(start_html)
    faqs = __import__('faqs', fromlist=['FAQS']).FAQS(lang).get('tei') or []
    body += sec(faq_block(lang, faqs))
    body += cta_band(lang)
    return {'title': T('The English Island Georgia | Tuyển sinh & hỗ trợ sinh viên – Du Học Cùng Con', 'The English Island Atlanta & Norcross GA | Admissions & Student Support'),
            'desc': T('Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của The English Island (Atlanta & Norcross, Georgia).', 'Du Hoc Cung Con is the authorized Vietnamese student support partner of The English Island (Atlanta & Norcross, Georgia).'),
            'body': body, 'og': PICKS['tei-banner'],
            'ld': '<script type="application/ld+json">' + json.dumps(tei_ld, ensure_ascii=False) + '</script>' + faq_ld(faqs)}

def reviews(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    body = hero(lang, T('Đánh giá từ khách hàng', 'Client reviews'), T('Sự an tâm của phụ huynh và sự vững vàng của sinh viên quốc tế tại Hoa Kỳ là thước đo giá trị lớn nhất của PN Immigration &amp; Education Services LLC (Du Học Cùng Con). Dưới đây là những chia sẻ, đánh giá Du Học Cùng Con thực tế từ các bạn du học sinh và gia đình đã trực tiếp sử dụng dịch vụ hỗ trợ học vụ tại Mỹ, chuyển trường SEVIS và chuẩn bị hồ sơ di trú cùng đội ngũ của chúng tôi tại Georgia.', 'Parents’ peace of mind and the steady footing of international students in the United States are the truest measure of value for PN Immigration &amp; Education Services LLC (Du Hoc Cung Con). Below are real reviews of Du Hoc Cung Con from international students and families who worked directly with our Georgia-based team on academic support in the U.S., SEVIS school transfers, and immigration document preparation.'), [(T('Đánh giá', 'Reviews'), None)])
    body += sec(f'''<div class="center"><p class="lead">{T("Toàn bộ đánh giá dưới đây được khách hàng thực tế đăng công khai trên trang Facebook chính thức của Du Học Cùng Con sau khi hoàn thành dịch vụ.", "All reviews below were posted publicly by real clients on the official Du Hoc Cung Con Facebook page after completing their services.")}</p>
<p><a class="fb-score" href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} Facebook <span class="stars">★★★★★</span></a></p></div>
<div style="margin-top:28px">{reviews_html(lang, 5, full=True)}</div>
<p class="center" style="margin-top:28px"><a class="btn btn-outline" href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} {T("Viết đánh giá trên Facebook ↗", "Leave a review on Facebook ↗")}</a></p>''', 'alt')
    body += cta_band(lang)
    return {'title': T('Đánh giá Du Học Cùng Con | Cảm nhận thực tế từ khách hàng', 'Du Hoc Cung Con Reviews | Real Client Testimonials'),
            'desc': T('Đánh giá thực tế về Du Học Cùng Con từ du học sinh và gia đình đã được hỗ trợ học vụ tại Mỹ, chuyển trường SEVIS và chuẩn bị hồ sơ di trú cùng đội ngũ tại Georgia.', 'Real reviews of Du Hoc Cung Con (PN Immigration & Education Services) from students and families helped with SEVIS transfers and U.S. immigration filings.'),
            'body': body}


def partners(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    note = T(
        'Danh sách trường và mức học phí dưới đây chỉ mang tính tham khảo. Du Học Cùng Con làm việc với nhiều trường tại nhiều tiểu bang, với học phí từ thấp đến cao. Liên hệ để được tư vấn chọn trường phù hợp với lộ trình và ngân sách của bạn.',
        'Schools and tuition figures below are for reference only. Du Hoc Cung Con works with many schools in many states, with tuition ranging from lower-cost to higher-cost options. Contact us for guidance on schools that fit your goals and budget.'
    )
    programs = [
        (T('Chương trình tiếng Anh ESL', 'English as a Second Language (ESL)'),
         T('Các khóa tiếng Anh học thuật và tăng cường, gồm lịch học linh hoạt tại nhiều cơ sở.', 'Academic and intensive English programs, including flexible schedules at multiple campuses.')),
        (T('Cao đẳng & Đại học', 'College & undergraduate'),
         T('Chương trình cao đẳng và cử nhân tại các trường đối tác và cơ sở đào tạo khác trên toàn nước Mỹ.', 'Associate and bachelor’s programs at partner schools and other institutions across the U.S.')),
        (T('Sau Đại học', 'Graduate programs'),
         T('Chương trình thạc sĩ và các bậc sau đại học tại các trường chúng tôi hỗ trợ tuyển sinh.', 'Master’s and other graduate pathways at institutions we support for admissions.')),
    ]
    # School cards — facts only from existing partner-page content and the live TEI page.
    schools = [
        dict(featured=True, name='The English Island', place=T('Atlanta & Norcross, Georgia', 'Atlanta & Norcross, Georgia'),
             typ=T('ESL', 'ESL'),
             line=T('Học viện Anh ngữ tại Georgia; Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam (Atlanta & Norcross). Cơ sở Norcross là cơ sở mới – sắp hoạt động.',
                    'An English-language institute in Georgia; Du Hoc Cung Con is the authorized Vietnamese student support partner (Atlanta & Norcross). The Norcross campus is new and opening soon.'),
             logo='logo-tei', href=url('tei', lang), img='tei-lobby'),
        dict(name='Wichita State University', place=T('Kansas, Hoa Kỳ', 'Kansas, USA'), typ=T('Đại học', 'University'),
             line=T('Đối tác tuyển sinh đại học; chúng tôi lưu chứng nhận ủy quyền của nhà trường.',
                    'A university recruitment partner; we hold the school’s authorization certificate.'),
             logo='logo-wichita', href='https://www.wichita.edu/', ext=True, img=None, cert='cert-wichita'),
        dict(name='Troy University', place=T('Alabama, Hoa Kỳ', 'Alabama, USA'), typ=T('Đại học', 'University'),
             line=T('Đối tác tuyển sinh đại học tại Alabama (“Alabama’s International University” theo giới thiệu của trường).',
                    'A university recruitment partner in Alabama (“Alabama’s International University,” in the school’s own description).'),
             logo='logo-troy', href='https://www.troy.edu/', ext=True, img=None),
        dict(name='UCEDA International', place=T('Nhiều tiểu bang (ngôn ngữ)', 'Multiple U.S. states (language school)'), typ=T('ESL / nghề nghiệp', 'ESL / career'),
             line=T('Trường ngôn ngữ với nhiều cơ sở; học phí từng cơ sở được nêu trong bảng tham khảo bên dưới.',
                    'A language school with multiple campuses; campus tuition is listed in the reference table below.'),
             logo=None, href='https://uceda.edu/', ext=True, img='uceda', cert='cert-uceda'),
    ]
    cards = []
    for sc in schools:
        media = ''
        if sc.get('logo'):
            media = pick(sc['logo'], sizes='180px')
        elif sc.get('img') and sc['img'] in __import__('lib').IMAGES:
            media = img(sc['img'], sizes='(min-width: 800px) 360px, 100vw')
        elif sc.get('cert'):
            media = pick(sc['cert'], sizes='180px')
        cls = 'school-card featured reveal' if sc.get('featured') else 'school-card reveal'
        inner = f'<div class="media">{media}</div><div class="body"><h3>{e(sc["name"])}</h3><p class="meta">{e(sc["place"])} · {e(sc["typ"])}</p><p>{e(sc["line"])}</p>'
        if sc.get('href'):
            inner += f'<span class="more">{T("Xem trang web của trường →", "Visit school website →")}</span>'
            tgt = ' target="_blank" rel="noopener"' if sc.get('ext') else ''
            cards.append(f'<a class="{cls}" href="{sc["href"]}"{tgt}>{inner}</div></a>')
        else:
            cards.append(f'<div class="{cls}">{inner}</div></div>')
    tuition_note = T('Học phí mang tính tham khảo, có thể thay đổi tùy trường và chương trình.', 'Tuition is approximate and may change by school and program.')
    # Comparison table: TEI (no invented tuition), universities (no tuition on old page), UCEDA campuses with published figures
    headers = [T('Trường / cơ sở', 'School / campus'), T('Tiểu bang', 'State'), T('Chương trình', 'Programs'), T('Học phí (tham khảo)', 'Tuition (reference)')]
    na = T('— (chưa công bố trên trang này)', '— (not published on this page)')
    rows = [
        ['The English Island — Atlanta', 'Georgia', 'ESL', na],
        ['The English Island — Norcross ' + T('(cơ sở mới – sắp hoạt động)', '(new campus – opening soon)'), 'Georgia', 'ESL', na],
        ['Wichita State University', 'Kansas', T('Đại học', 'University'), na],
        ['Troy University', 'Alabama', T('Đại học', 'University'), na],
        ['UCEDA — Irvine', 'California', 'ESL', T('Khoảng $4,200/năm (khoảng $385/tháng)', 'About $4,200/year (about $385/month)')],
        ['UCEDA — Atlanta', 'Georgia', 'ESL', T('Khoảng $1,299/khoá 7 tuần', 'About $1,299 per 7-week term')],
        ['UCEDA — Dallas', 'Texas', 'ESL', T('Khoảng $750/khoá (3–4 tuần)', 'About $750 per 3–4 week session')],
        ['UCEDA — San Diego', 'California', 'ESL', T('Từ khoảng $360/tháng', 'From about $360/month')],
        ['UCEDA — Arlington', 'Texas', 'ESL', T('Khoảng $750/khoá (3–4 tuần)', 'About $750 per 3–4 week session')],
        ['UCEDA — Duluth', 'Georgia', 'ESL', T('Khoảng $1,440/khoá 8 tuần', 'About $1,440 per 8-week term')],
        ['UCEDA — Tampa', 'Florida', 'ESL', T('Khoảng $450/tháng', 'About $450/month')],
        ['UCEDA — Portland', 'Oregon', 'ESL', T('Khoảng $3,200/năm', 'About $3,200/year')],
        ['UCEDA — Chicago', 'Illinois', 'ESL', T('Từ khoảng $400/tháng', 'From about $400/month')],
        ['UCEDA — Las Vegas', 'Nevada', 'ESL', T('Khoảng $380/tháng', 'About $380/month')],
        ['UCEDA — Boston', 'Massachusetts', T('ESL; chứng chỉ Business, HealthCare, IT', 'ESL; Business, HealthCare, IT certificates'),
         T('ESL từ khoảng $3,870/năm hoặc $1,290/3 tháng; chứng chỉ/bằng từ khoảng $6,000/năm', 'ESL from about $3,870/year or $1,290/3 months; certificate/degree from about $6,000/year')],
        ['UCEDA — Indiana', 'Indiana', 'ESL', T('Từ khoảng $400/tháng', 'From about $400/month')],
    ]
    process = steps([
        (T('Chọn trường', 'Choose a school'), T('Trao đổi mục tiêu, trình độ tiếng Anh, tiểu bang và ngân sách để chọn chương trình phù hợp.', 'Discuss your goals, English level, preferred state and budget to shortlist a suitable program.')),
        (T('Hồ sơ I-20', 'I-20 application'), T('Chuẩn bị giấy tờ nhập học và chứng minh tài chính để trường xét cấp Form I-20.', 'Prepare admissions documents and financial evidence so the school can issue Form I-20.')),
        (T('Chuyển SEVIS / visa', 'SEVIS transfer / visa'), T('Nếu bạn đã ở Mỹ, chúng tôi hỗ trợ chuyển hồ sơ SEVIS; các bước visa (nếu có) được hướng dẫn theo tình trạng hiện tại.', 'If you are already in the U.S., we help with the SEVIS transfer; any visa steps are guided according to your current status.')),
        (T('Đồng hành', 'Ongoing support'), T('Tiếp tục hỗ trợ thủ tục học vụ và các giấy tờ liên quan trong quá trình học tại Mỹ.', 'Continued help with academic procedures and related paperwork while you study in the U.S.')),
    ])
    body = hero(lang, T('Trường đối tác & chương trình đào tạo tại Mỹ', 'Partner schools & academic programs in the U.S.'),
                geo_line(lang),
                [(T('Hỗ trợ du học sinh', 'Student services'), url('student', lang)), (T('Trường đối tác', 'Partner schools'), None)])
    body += sec(f'''<div class="intro-split"><div>{eyebrow(T("Chương trình", "Programs"))}<h2>{T("Ba nhóm chương trình chúng tôi hỗ trợ", "Three program types we support")}</h2></div>
<p class="lead">{e(note)}</p></div>
<div class="program-cards is-spaced">''' + ''.join(
        f'<div class="card reveal"><h3>{e(t)}</h3><p class="muted">{e(d)}</p></div>' for t, d in programs
    ) + '</div>')
    body += sec(f'''{eyebrow(T("Trường tiêu biểu", "Featured schools"))}<h2>{T("Một số trường chúng tôi hỗ trợ kết nối", "Schools we help you connect with")}</h2>
<p class="muted">{e(note)}</p>
<div class="school-grid is-spaced">{''.join(cards)}</div>''', 'alt has-map')
    body += sec(f'''<h2>{T("Bảng so sánh tham khảo", "Reference comparison")}</h2>
{data_table(headers, rows, tuition_note)}''')
    body += sec(f'''<div class="center"><h2>{T("Quy trình 4 bước", "A 4-step process")}</h2></div>
<div class="is-spaced">{process}</div>''', 'alt')
    return finish_service(lang, 'partners', body,
        T('Trường đối tác tại Mỹ | Du Học Cùng Con', 'Partner schools in the U.S. | Du Hoc Cung Con'),
        T('Trường đối tác và chương trình ESL, cao đẳng, đại học, sau đại học mà Du Học Cùng Con hỗ trợ kết nối. Học phí chỉ mang tính tham khảo.',
          'Partner schools and ESL, college, undergraduate and graduate programs Du Hoc Cung Con can help you connect with. Tuition figures are for reference only.'))

def withchild(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    h1 = T('Du học cùng con tại Mỹ', 'Study in the U.S. with your child')
    lead = T('Phụ huynh theo học, con đồng hành và có thể học trường công lập theo quy định áp dụng.',
             'A parent studies in the U.S. while a child accompanies them and may attend public school where the rules allow.')
    intro = T(
        f'{geo_line(lang)} Du học cùng con là hướng hỗ trợ để phụ huynh theo học một chương trình tại Mỹ — thường là cao học, thạc sĩ hoặc tiến sĩ — và các con dưới 21 tuổi đi theo với visa phụ thuộc. Thông tin trên trang này lấy từ nội dung Du Học Cùng Con đã công bố; điều kiện visa và học tập do cơ quan và nhà trường quyết định.',
        f'{geo_line(lang)} “Study with your child” is support for a parent enrolled in a U.S. program — often a master’s or doctoral program — while children under 21 accompany them in dependent status. This page uses information Du Hoc Cung Con has already published; visa and school eligibility are decided by the government and the school.')
    body = hero(lang, h1, lead, [
        (T('Hỗ trợ du học sinh', 'Student services'), url('student', lang)),
        (T('Du học cùng con', 'Study with your child'), None)])
    body += sec(f'''<div class="prose">
<p>{intro}</p>
<p>{T('Thay vì chờ con đủ tự tin để đi du học một mình (thường từ lớp 9–12), gia đình có thể sắp xếp để con học trường công lập ở Mỹ sớm hơn, với sự đồng hành của ba hoặc mẹ. Ba hoặc mẹ là du học sinh các chương trình cao học, thạc sĩ, tiến sĩ; các con dưới 21 tuổi có visa phụ thuộc và, khi đủ điều kiện, được học trường công đến hết lớp 12. Trẻ em có thể được hỗ trợ dụng cụ học tập, xe buýt đưa đón tùy học khu. Nếu tiếng Anh không phải tiếng mẹ đẻ, một số trường còn hỗ trợ lớp ESL miễn phí.',
      'Instead of waiting until a child is ready to study abroad alone (often from grades 9–12), a family may arrange for the child to attend U.S. public school earlier, accompanied by a parent. The parent enrolls in a graduate, master’s, or doctoral program; children under 21 travel in dependent status and, when eligible, may attend public school through grade 12. Districts may offer supports such as school supplies or bus service. If English is not the child’s first language, some schools also offer free ESL classes.')}</p>
<p>{T('Khi con đã trưởng thành và tự tin bước tiếp trên hành trình riêng, phụ huynh có thể hoàn thành chương trình và trở về Việt Nam. Các con vẫn có thể tiếp tục học tại Mỹ với nhiều lựa chọn chương trình phù hợp năng lực và định hướng.',
      'When the child is ready to continue independently, the parent may complete their program and return to Vietnam. The children may continue studying in the U.S. in programs that fit their ability and goals.')}</p>
<p class="btn-row"><a class="btn btn-primary" href="{cta_href(lang)}">{e(cta_label(lang))}</a></p>
<h2>{T('Vì sao phụ huynh cân nhắc du học cùng con', 'Why parents consider studying with their child')}</h2>
<ul>
<li>{T('Đồng hành cùng con trong quá trình học tập và phát triển.', 'Accompany the child through school and daily life.')}</li>
<li>{T('Trải nghiệm môi trường sống, giáo dục và văn hóa tại Mỹ.', 'Experience daily life, education, and culture in the United States.')}</li>
<li>{T('Tăng cơ hội phát triển nghề nghiệp và hội nhập quốc tế của phụ huynh.', 'Widen the parent’s professional development and international experience.')}</li>
</ul>
<h2>{T('Học thạc sĩ, tiến sĩ và hồ sơ visa', 'Master’s or doctoral study and the visa file')}</h2>
<p>{T('Đối với phụ huynh muốn học lên cao, nội dung hiện có của chúng tôi nêu rằng đăng ký chương trình Thạc sĩ (Master) hoặc Tiến sĩ (PhD/Doctor) thường thể hiện mục tiêu học tập rõ ràng, kế hoạch phát triển nghề nghiệp lâu dài, và hồ sơ có tính thuyết phục hơn so với một số chương trình ngắn hạn. Đây là yếu tố nhà trường và cơ quan xét duyệt thường xem xét — không phải cam kết kết quả.',
      'For parents who want to pursue graduate study, our existing information notes that a master’s or doctoral program often shows a clear academic goal, a longer-term career plan, and a more substantive file than some shorter programs. Schools and reviewing authorities often consider this — it is not a promise of any outcome.')}</p>
<h2>{T('Cơ hội sau khi hoàn thành chương trình', 'After the parent completes the program')}</h2>
<ul>
<li>{T('Mở rộng mạng lưới quan hệ quốc tế.', 'A wider international network.')}</li>
<li>{T('Tiếp cận cơ hội việc làm chất lượng cao khi đủ điều kiện.', 'Access to higher-quality work opportunities when eligible.')}</li>
<li>{T('Nâng cao năng lực chuyên môn và bằng cấp quốc tế.', 'Stronger professional skills and an international credential.')}</li>
</ul>
<h2>{T('Du Học Cùng Con hỗ trợ những gì', 'How Du Hoc Cung Con can help')}</h2>
<ul>
<li>{T('Tư vấn chọn trường phù hợp cho cả phụ huynh và học sinh.', 'School-selection guidance for both the parent and the student.')}</li>
<li>{T('Hỗ trợ hồ sơ nhập học với trường tại Mỹ cho gia đình đang sinh sống hợp pháp tại Hoa Kỳ (không tiếp nhận hồ sơ xin visa du học ban đầu từ Việt Nam).', 'Admissions paperwork with U.S. schools for families already living lawfully in the U.S. (we do not handle initial student visa applications from Vietnam).')}</li>
<li>{T('Định hướng lộ trình học tập rõ ràng.', 'A clear outline of the study path.')}</li>
<li>{T('Đồng hành các thủ tục hành chính trong thời gian gia đình học tập và sinh sống tại Hoa Kỳ.', 'Administrative support while the family studies and lives in the United States.')}</li>
</ul>
<p>{T('Xem thêm câu chuyện liên quan:', 'Related articles:')}
 <a href="{NEWS_BASE[lang] + ('cha-me-hoc-thac-si-con-hoc-truong-cong-lap-den-lop-12' if vi else 'parents-earn-a-masters-degree-while-children-attend-us-public-school') + '/'}">{T('Cha mẹ học thạc sĩ, con học trường công lập đến lớp 12', 'Parents pursue master’s degrees; children attend public school through 12th grade')}</a>;
 <a href="{NEWS_BASE[lang] + ('du-hoc-my-cung-con-cua-ban' if vi else 'study-in-the-usa-with-your-child') + '/'}">{T('Du học Mỹ cùng con của bạn', 'Study in the USA with your child')}</a>.</p>
</div>''')
    # Use family4 / school-bus if those image ids exist; otherwise skip invented images.
    return finish_service(lang, 'withchild', body,
        T('Du học cùng con tại Mỹ | Du Học Cùng Con', 'Study in the U.S. with your child | Du Hoc Cung Con'),
        T('Du Học Cùng Con tại Georgia hỗ trợ phụ huynh theo học tại Mỹ và con đồng hành (visa phụ thuộc, trường công đến lớp 12 khi đủ điều kiện). Đặt lịch hẹn — hỗ trợ F-1 trên toàn nước Mỹ.',
          'Du Hoc Cung Con in Georgia helps a parent study in the U.S. while a child accompanies them (dependent status; public school through grade 12 when eligible). Book an appointment — F-1 support nationwide.'))
