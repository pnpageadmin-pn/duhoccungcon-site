"""WB-15 copy for the 8 program pages. VI is primary; EN mirrors it naturally.
Rules: no "tư vấn", no "dịch vụ du học", no guarantees/100%, no school names, tuition = tham khảo,
online support for all 50 states, services for Vietnamese students living lawfully in the U.S."""
from pages_programs import *
from pages_programs import _ul

def _T(lang):
    return (lambda a, b: a if lang == 'vi' else b)

LAWFUL = {'vi': 'Dành cho sinh viên Việt Nam đang sinh sống hợp pháp tại Mỹ.',
          'en': 'For Vietnamese students living lawfully in the U.S.'}

# ------------------------------------------------------------------ 1. Companion program
def companion(lang):
    T = _T(lang)
    L = lambda pid: f'<a href="{url(pid, lang)}">{e(prog_label(pid, lang))}</a>'
    return program_page(lang, 'p_companion', {
        'title': T('Chương trình Du Học Cùng Con: đồng hành tại Mỹ', 'Du Hoc Cung Con Companion Program (U.S.)'),
        'desc': T('Lộ trình đồng hành toàn diện cho du học sinh Việt tại Mỹ: chọn trường, xin I-20, hòa nhập, giữ tình trạng F-1 và cập nhật minh bạch cho phụ huynh.',
                  'A full companion path for Vietnamese students in the U.S.: choosing a school, the I-20, settling in, keeping F-1 status and clear updates for parents.'),
        'h1': T('Chương Trình Du Học Cùng Con — Lộ Trình Đồng Hành Toàn Diện Tại Mỹ', 'Du Hoc Cung Con Companion Program — Full Support While You Study in the U.S.'),
        'lead': T('Tự đi du học một mình và có một đội ngũ đồng hành tại Mỹ khác nhau rất nhiều. Du Học Cùng Con hỗ trợ trực tuyến từ lúc chọn trường đến khi con ổn định việc học, để phụ huynh ở Việt Nam yên tâm hơn.',
                  'Studying abroad alone is very different from having a dedicated team beside you in the U.S. Du Hoc Cung Con supports students online from choosing a school to settling into their studies, so parents in Vietnam can worry less.'),
        's2': {'eyebrow': T('Vì sao cần đồng hành', 'Why a companion team'),
               'h2': T('Tự đi một mình hay có đội ngũ đồng hành?', 'Going alone or with a team beside you?'),
               'cols': [
                   ('👨‍👩‍👧', T('Dành cho ai', 'Who it is for'), [
                       T('Sinh viên Việt Nam đang sinh sống hợp pháp tại Mỹ, mới bắt đầu hoặc đang theo học.', 'Vietnamese students living lawfully in the U.S., starting out or already enrolled.'),
                       T('Phụ huynh ở Việt Nam muốn nắm rõ việc học và tình trạng F-1 của con.', 'Parents in Vietnam who want a clear picture of their child’s studies and F-1 status.'),
                       T('Gia đình muốn một đầu mối hỗ trợ duy nhất, nói tiếng Việt.', 'Families who want a single, Vietnamese-speaking point of contact.')]),
                   ('🧭', T('Khi tự đi một mình', 'When you go it alone'), [
                       T('Tự tìm trường, tự đọc quy định F-1 bằng tiếng Anh.', 'Finding schools and reading F-1 rules in English on your own.'),
                       T('Dễ bỏ lỡ hạn gia hạn I-20, ngày release SEVIS hoặc hạn nộp hồ sơ.', 'Easy to miss an I-20 extension, a SEVIS release date or a filing deadline.'),
                       T('Phụ huynh ở xa thường thiếu thông tin để hỗ trợ con kịp thời.', 'Parents far away often lack the information to help in time.')]),
                   ('🤝', T('Khi có Du Học Cùng Con', 'With Du Hoc Cung Con'), [
                       T('Một đầu mối từ chọn trường, I-20 đến giữ tình trạng F-1.', 'One contact from choosing a school and the I-20 to keeping F-1 status.'),
                       T('Nhắc các mốc thời hạn quan trọng và chuẩn bị giấy tờ hành chính.', 'Reminders for key deadlines and help preparing administrative paperwork.'),
                       T('Hỗ trợ trực tuyến cho sinh viên ở cả 50 bang, cập nhật định kỳ cho gia đình.', 'Online support for students in all 50 states, with regular family updates.')])]},
        's3': {'eyebrow': T('Lộ trình 4 giai đoạn', 'A 4-phase path'),
               'h2': T('Bốn giai đoạn đồng hành cùng gia đình', 'Four phases of support for your family'),
               'cards': [
                   (T('Giai đoạn 1 — Khởi đầu & nhập học', 'Phase 1 — Getting started & admission'), _ul([
                       T(f'Chọn trường phù hợp ngân sách: từ {L("p_esl")}, {L("p_cc22")} đến đại học và thạc sĩ.', f'Choose a budget-fit school: from {L("p_esl")} and {L("p_cc22")} to university and master’s programs.'),
                       T('Chuẩn bị hồ sơ nhập học và hồ sơ xin Form I-20.', 'Prepare the admission file and the Form I-20 request.')])),
                   (T('Giai đoạn 2 — Hòa nhập cuộc sống tại Mỹ', 'Phase 2 — Settling into life in the U.S.'), _ul([
                       T('Hướng dẫn làm quen môi trường sống và học tập tại Mỹ.', 'Guidance on adapting to life and study in the U.S.'),
                       T('Kết nối với cộng đồng sinh viên Việt Nam.', 'Connections with the Vietnamese student community.'),
                       T('Hỗ trợ trực tuyến các thủ tục hành chính cơ bản ban đầu, dù bạn ở bang nào.', 'Online help with basic early paperwork, whichever state you live in.')])),
                   (T('Giai đoạn 3 — Giữ F-1 & phát triển nghề nghiệp', 'Phase 3 — Keeping F-1 & building a career'), _ul([
                       T('Theo dõi tiến độ học tập để giữ vững tình trạng F-1.', 'Follow study progress to protect F-1 status.'),
                       T(f'{L("p_transfer")} khi cần thiết.', f'{L("p_transfer")} when needed.'),
                       T(f'Định hướng các lộ trình thực tập hợp pháp: On-campus, CPT từ năm 2, {L("p_day1cpt")}, OPT.', f'Guidance on lawful internship paths: on-campus work, CPT from year 2, {L("p_day1cpt")}, OPT.')])),
                   (T('Giai đoạn 4 — Kết nối gia đình', 'Phase 4 — Keeping the family connected'), _ul([
                       T('Cầu nối cập nhật thông tin học tập minh bạch giữa sinh viên tại Mỹ và phụ huynh ở Việt Nam.', 'A transparent bridge for study updates between the student in the U.S. and parents in Vietnam.'),
                       T('Thông tin chỉ chia sẻ khi sinh viên đồng ý.', 'Information is shared only with the student’s consent.')]))]},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Đánh giá nhu cầu & chọn trường', 'Assess needs & choose a school'), T('Tìm hiểu mục tiêu, ngân sách và tình trạng hiện tại để lập danh sách trường được SEVP chứng nhận phù hợp.', 'We learn your goals, budget and current status to build a list of suitable SEVP-certified schools.')),
                   (T('Hồ sơ nhập học & I-20', 'Admission file & I-20'), T('Rà soát giấy tờ học thuật, tài chính và chuẩn bị hồ sơ xin I-20 hoặc chuyển SEVIS đúng hạn.', 'We review academic and financial documents and prepare the I-20 request or an on-time SEVIS transfer.')),
                   (T('Ổn định & duy trì F-1', 'Settle in & keep F-1 status'), T('Đồng hành trong suốt quá trình học, nhắc các mốc quan trọng và cập nhật cho gia đình.', 'We stay with you throughout your studies, flag key dates and keep your family informed.'))]},
        'more_links': [(url('withchild', lang), T('Phụ huynh du học cùng con (cha mẹ đi học, con đi cùng)', 'Parents studying with their child')), (url('student', lang), T('Hỗ trợ Du Học Sinh', 'Student services'))],
        'articles': ['thong-tin-huu-ich-khi-moi-den-my', 'du-hoc-my-cung-con-cua-ban'],
        'faq': [
            (T('Chương trình có hỗ trợ trực tiếp tại chỗ không?', 'Is support provided in person?'),
             T('Du Học Cùng Con hỗ trợ hoàn toàn trực tuyến qua điện thoại, tin nhắn, email và gọi video, cho sinh viên ở cả 50 bang. Bạn không cần đến văn phòng.', 'Du Hoc Cung Con supports you fully online by phone, messaging, email and video call, for students in all 50 states. You never need to come to an office.')),
            (T('Ai có thể tham gia chương trình?', 'Who can join the program?'),
             T('Chương trình dành cho sinh viên Việt Nam đang sinh sống hợp pháp tại Mỹ. Phụ huynh ở Việt Nam có thể đặt lịch hẹn cùng con.', 'The program is for Vietnamese students living lawfully in the U.S. Parents in Vietnam can book an appointment together with their child.')),
            (T('Phụ huynh nhận cập nhật như thế nào?', 'How do parents receive updates?'),
             T('Chúng tôi cập nhật định kỳ về tiến độ hồ sơ và các mốc quan trọng, với sự đồng ý của sinh viên.', 'We share regular updates on paperwork progress and key dates, with the student’s consent.')),
            (T('Du Học Cùng Con có bảo đảm trường nhận hoặc giữ được tình trạng F-1 không?', 'Does Du Hoc Cung Con guarantee admission or F-1 status?'),
             T('Không. Quyết định nhập học thuộc về nhà trường, còn tình trạng F-1 do DSO và cơ quan di trú quyết định. Chúng tôi hỗ trợ giấy tờ hành chính và nhắc các mốc để bạn chủ động tuân thủ quy định.', 'No. Admission is decided by the school, and F-1 status by the DSO and immigration authorities. We help with administrative paperwork and deadlines so you can stay compliant.'))],
        'cta': {'h2': T('Bắt đầu lộ trình đồng hành cùng Du Học Cùng Con', 'Start your companion path with Du Hoc Cung Con'),
                'p': T('Chọn đúng nhu cầu bên dưới để gửi hồ sơ. Đội ngũ Du Học Cùng Con sẽ liên hệ lại để sắp xếp lịch hẹn trực tuyến.', 'Pick the option that fits you to send your details. Our team will get back to you to set up an online appointment.')},
    })

# ------------------------------------------------------------------ 2. ESL
def esl(lang):
    T = _T(lang)
    tei = f'<a href="{url("tei", lang)}">The English Island</a>'
    return program_page(lang, 'p_esl', {
        'title': T('Anh ngữ ESL cho du học sinh F-1 tại Mỹ | Du Học Cùng Con', 'ESL English Programs for F-1 Students | Du Hoc Cung Con'),
        'desc': T('Anh ngữ ESL diện F-1 tại Mỹ: điều kiện đầu vào, thời lượng học, quy định làm việc và lộ trình lên cao đẳng, đại học. Hỗ trợ hồ sơ I-20 trực tuyến.',
                  'F-1 ESL English programs in the U.S.: entry requirements, study hours, work rules and the path on to college or university. Online I-20 paperwork support.'),
        'h1': T('Chương Trình Anh Ngữ ESL Cho Du Học Sinh F-1 Tại Mỹ', 'ESL English Programs for F-1 Students in the U.S.'),
        'lead': T('Xây nền tảng tiếng Anh học thuật trước khi vào cao đẳng, đại học hoặc sau đại học. Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của The English Island (Atlanta & Norcross, Georgia).',
                  'Build academic English before college, university or graduate school. Du Hoc Cung Con is the authorized Vietnamese student support partner of The English Island (Atlanta & Norcross, Georgia).'),
        's2': {'eyebrow': T('Đối tượng & điểm nổi bật', 'Who it suits & highlights'),
               'h2': T('ESL phù hợp với ai?', 'Who is ESL for?'),
               'cols': [
                   ('🎯', T('Phù hợp với', 'A good fit for'), [
                       T('Sinh viên cần nâng tiếng Anh trước chương trình chính.', 'Students who need stronger English before their main program.'),
                       T('Người chưa đạt yêu cầu tiếng Anh đầu vào của cao đẳng hoặc đại học.', 'Those who don’t yet meet a college or university English requirement.'),
                       LAWFUL[lang]]),
                   ('⭐', T('Điểm nổi bật', 'Highlights'), [
                       T('Nhiều kỳ khai giảng trong năm, tùy từng trường.', 'Several start dates a year, depending on the school.'),
                       T('Học toàn thời gian theo Form I-20 của trường được SEVP chứng nhận.', 'Full-time study on an I-20 from an SEVP-certified school.'),
                       T('Lộ trình chuyển tiếp lên cao đẳng, đại học sau khi hoàn thành.', 'A clear path on to college or university afterwards.')]),
                   ('🏫', 'The English Island', [
                       T(f'Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của {tei}.', f'Du Hoc Cung Con is the authorized Vietnamese student support partner of {tei}.'),
                       T('Cơ sở tại Atlanta & Norcross, Georgia.', 'Campuses in Atlanta & Norcross, Georgia.'),
                       T(f'Xem lịch khai giảng và hỏi đáp trên trang {tei}.', f'See start dates and FAQs on the {tei} page.')])]},
        's3': {'eyebrow': T('Quy định cần biết', 'Key rules'),
               'h2': T('Quy định & kiến thức trọng tâm cho sinh viên ESL F-1', 'Key rules for F-1 ESL students'),
               'cards': [
                   (T('Điều kiện đầu vào', 'Entry requirements'), _ul([
                       T('Hộ chiếu và giấy tờ tình trạng hiện tại (I-94, I-20 cũ nếu có).', 'Passport and current status documents (I-94, any prior I-20).'),
                       T('Chứng minh tài chính đủ chi phí theo Form I-20.', 'Proof of funds covering the costs on the I-20.'),
                       T('Bài kiểm tra xếp lớp theo yêu cầu của trường.', 'A placement test if the school requires one.')])),
                   (T('Thời lượng học', 'Study hours'), _ul([
                       T('Chương trình ngôn ngữ diện F-1 phải học toàn thời gian, thường tối thiểu 18 giờ học trên lớp mỗi tuần.', 'F-1 language programs must be full-time, generally at least 18 classroom hours a week.'),
                       T('Khóa học ngôn ngữ của sinh viên F-1 học trực tiếp tại lớp, không học trực tuyến.', 'F-1 language study takes place in person, not online.')])),
                   (T('Quy định làm việc', 'Work rules'), _ul([
                       T('Sinh viên chương trình ngôn ngữ không đủ điều kiện CPT hoặc OPT.', 'Students in language programs are not eligible for CPT or OPT.'),
                       T('Có thể làm việc trong trường (on-campus) tối đa 20 giờ/tuần trong kỳ học, nếu trường có vị trí phù hợp.', 'On-campus work of up to 20 hours a week in session may be possible if the school has positions.')])),
                   (T('Duy trì tình trạng F-1', 'Keeping F-1 status'), _ul([
                       T('Đi học đầy đủ và có tiến bộ học tập.', 'Attend class and make normal progress.'),
                       T('Gia hạn I-20 qua DSO trước ngày hết hạn nếu cần thêm thời gian.', 'Extend your I-20 through the DSO before it expires if you need more time.'),
                       T('Báo DSO khi đổi địa chỉ trong vòng 10 ngày.', 'Report address changes to your DSO within 10 days.')]))]},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Đánh giá trình độ & mục tiêu', 'Assess level & goals'), T('Xác định mục tiêu học tiếp để chọn chương trình ESL và cơ sở phù hợp.', 'We clarify your next academic goal to choose the right ESL program and campus.')),
                   (T('Hồ sơ nhập học & I-20', 'Admission file & I-20'), T('Chuẩn bị hồ sơ nhập học, xin I-20 mới hoặc chuyển SEVIS từ trường hiện tại.', 'We prepare the admission file, a new I-20 request or a SEVIS transfer from your current school.')),
                   (T('Học tập & chuyển tiếp', 'Study & move on'), T('Theo dõi tiến độ, nhắc gia hạn I-20 và lên kế hoạch chuyển tiếp lên cao đẳng hoặc đại học.', 'We follow your progress, flag I-20 extensions and plan your move to college or university.'))]},
        'more_links': [(url('tei', lang), T('The English Island – lịch khai giảng & hỏi đáp', 'The English Island – start dates & FAQ'))],
        'articles': ['khoa-hoc-tieng-anh-esl-tai-my-hoc-phi-va-mien-phi'],
        'faq': [
            (T('Sinh viên ESL diện F-1 có được đi làm không?', 'Can F-1 ESL students work?'),
             T('Sinh viên chương trình ngôn ngữ không đủ điều kiện CPT hoặc OPT. Có thể làm việc trong trường tối đa 20 giờ/tuần trong kỳ học nếu trường có vị trí phù hợp.', 'Language-program students are not eligible for CPT or OPT. On-campus work of up to 20 hours a week in session may be possible if the school has positions.')),
            (T('Có thể học ESL trực tuyến với visa F-1 không?', 'Can I take ESL online on an F-1?'),
             T('Không. Khóa học ngôn ngữ của sinh viên F-1 phải học trực tiếp tại lớp và đạt số giờ toàn thời gian theo quy định.', 'No. F-1 language study must be in person and meet the full-time hour requirement.')),
            (T('Sau khi hoàn thành ESL có thể học tiếp ở đâu?', 'Where can I study after ESL?'),
             T('Nhiều sinh viên chuyển tiếp lên cao đẳng cộng đồng, đại học hoặc sau đại học. Việc chuyển sang trường mới thực hiện qua SEVIS transfer hoặc I-20 mới.', 'Many students continue to a community college, university or graduate school. Moving to a new school is done through a SEVIS transfer or a new I-20.')),
            (T('The English Island ở đâu và Du Học Cùng Con có vai trò gì?', 'Where is The English Island and what is Du Hoc Cung Con’s role?'),
             T('The English Island có cơ sở tại Atlanta và Norcross, Georgia. Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của trường, hỗ trợ hồ sơ trực tuyến.', 'The English Island has campuses in Atlanta and Norcross, Georgia. Du Hoc Cung Con is its authorized Vietnamese student support partner and helps with paperwork online.'))],
        'cta': {'h2': T('Sẵn sàng bắt đầu chương trình Anh ngữ?', 'Ready to start your English program?'),
                'p': T('Gửi hồ sơ theo đúng nhu cầu để nhận lịch khai giảng và học phí tham khảo phù hợp.', 'Send your details to receive suitable start dates and reference tuition.')},
    })

# ------------------------------------------------------------------ 3. 2+2 community college
def cc22(lang):
    T = _T(lang)
    return program_page(lang, 'p_cc22', {
        'title': T('Cao đẳng cộng đồng 2+2 tại Mỹ cho F-1 | Du Học Cùng Con', '2+2 Community College Pathway (F-1) | Du Hoc Cung Con'),
        'desc': T('Lộ trình 2+2: học 2 năm đầu tại cao đẳng cộng đồng với chi phí tham khảo thấp hơn, rồi chuyển tiếp lên đại học 4 năm. Điều kiện, tín chỉ, giữ F-1.',
                  'The 2+2 path: two years at a community college at a lower reference cost, then transfer to a 4-year university. Entry, credits and keeping F-1 status.'),
        'h1': T('Lộ Trình Cao Đẳng Cộng Đồng 2+2: Tiết Kiệm 2 Năm Đầu, Chuyển Tiếp Đại Học', '2+2 Community College: Save on the First Two Years, Then Transfer'),
        'lead': T('Học 2 năm đầu tại trường cao đẳng cộng đồng với chi phí thường thấp hơn, sau đó chuyển tiếp lên đại học 4 năm để hoàn thành bằng cử nhân.',
                  'Spend your first two years at a community college, usually at a lower cost, then transfer to a 4-year university to finish your bachelor’s degree.'),
        's2': {'eyebrow': T('Đối tượng & điểm nổi bật', 'Who it suits & highlights'),
               'h2': T('Vì sao nhiều gia đình chọn lộ trình 2+2?', 'Why many families choose the 2+2 path'),
               'cols': [
                   ('🎓', T('Phù hợp với', 'A good fit for'), [
                       T('Học sinh vừa tốt nghiệp THPT muốn vào đại học với chi phí hợp lý.', 'High school graduates who want an affordable route to a degree.'),
                       T('Sinh viên cần thêm thời gian làm quen môi trường học tại Mỹ hoặc chưa chắc chọn ngành.', 'Students who want time to adjust to U.S. classes or are still choosing a major.'),
                       LAWFUL[lang]]),
                   ('💡', T('Điểm nổi bật', 'Highlights'), [
                       T('Học phí thường thấp hơn đáng kể so với đại học 4 năm (tham khảo, tùy bang và trường).', 'Tuition is usually much lower than at a 4-year university (reference only, varies by state and school).'),
                       T('Lớp học nhỏ, nhiều hỗ trợ học thuật.', 'Small classes and strong academic support.'),
                       T('Nhiều trường có thỏa thuận chuyển tiếp (transfer agreement) với đại học.', 'Many colleges have transfer agreements with universities.')]),
                   ('🏁', T('Kết quả hướng tới', 'Where it leads'), [
                       T('Bằng Associate sau khoảng 2 năm học toàn thời gian.', 'An associate degree after about two years of full-time study.'),
                       T('Chuyển tiếp vào năm 3 đại học để hoàn thành bằng cử nhân.', 'Transfer into year 3 of a university to finish a bachelor’s.'),
                       T('Tổng chi phí cử nhân có thể giảm đáng kể.', 'A potentially much lower total cost for the bachelor’s degree.')])]},
        's3': {'eyebrow': T('Quy định cần biết', 'Key rules'),
               'h2': T('Điều kiện, tín chỉ & quy định F-1', 'Entry, credits & F-1 rules'),
               'cards': [
                   (T('Điều kiện đầu vào', 'Entry requirements'), _ul([
                       T('Tốt nghiệp THPT hoặc tương đương.', 'A high school diploma or equivalent.'),
                       T('Trình độ tiếng Anh theo yêu cầu của trường hoặc bài kiểm tra xếp lớp.', 'English proficiency per the college’s requirement or placement test.'),
                       T('Chứng minh tài chính để trường cấp Form I-20.', 'Proof of funds so the college can issue Form I-20.')])),
                   (T('Thời lượng & tín chỉ', 'Duration & credits'), _ul([
                       T('Toàn thời gian thường tối thiểu 12 tín chỉ mỗi kỳ.', 'Full-time is usually at least 12 credits per term.'),
                       T('Bằng Associate thường khoảng 60 tín chỉ.', 'An associate degree is usually about 60 credits.'),
                       T('Nên chọn môn có thể chuyển đổi tín chỉ sang đại học dự định.', 'Choose courses that transfer to your target university.')])),
                   (T('Chuyển tiếp lên đại học', 'Transferring to a university'), _ul([
                       T('Đại học nhận xét GPA và quyết định số tín chỉ được công nhận.', 'The university reviews your GPA and decides which credits it accepts.'),
                       T('Hồ sơ SEVIS được chuyển sang trường mới và trường mới cấp transfer I-20.', 'Your SEVIS record moves to the new school, which issues a transfer I-20.')])),
                   (T('Làm việc & giữ F-1', 'Work & keeping F-1 status'), _ul([
                       T('Làm việc trong trường tối đa 20 giờ/tuần trong kỳ học.', 'On-campus work up to 20 hours a week in session.'),
                       T('CPT tùy chương trình, sau một năm học toàn thời gian; OPT được xét theo từng bậc học.', 'CPT depends on the program, after one full academic year; OPT is counted per degree level.'),
                       T('Học đủ tín chỉ mỗi kỳ và gia hạn I-20 đúng hạn qua DSO.', 'Carry a full load every term and extend your I-20 on time with the DSO.')]))]},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Đánh giá & chọn trường', 'Assess & choose a college'), T('Chọn trường cao đẳng cộng đồng theo ngành dự định, bang và ngân sách.', 'We match community colleges to your intended major, state and budget.')),
                   (T('Hồ sơ nhập học & I-20', 'Admission file & I-20'), T('Chuẩn bị hồ sơ nhập học, xin I-20 mới hoặc chuyển SEVIS.', 'We prepare the admission file, a new I-20 or a SEVIS transfer.')),
                   (T('Theo dõi tín chỉ & GPA', 'Track credits & GPA'), T('Nhắc kế hoạch môn học để tín chỉ chuyển đổi tối đa.', 'We help you plan courses so as many credits as possible transfer.')),
                   (T('Chuyển tiếp lên đại học', 'Move on to a university'), T('Hỗ trợ hồ sơ chuyển tiếp và SEVIS transfer đúng hạn, giữ vững tình trạng F-1.', 'We support the transfer application and an on-time SEVIS transfer while you keep F-1 status.'))]},
        'more_links': [(url('programs', lang), T('Tất cả chương trình học', 'All programs'))],
        'articles': ['chuyen-tu-high-school-len-college-university'],
        'faq': [
            (T('Tín chỉ cao đẳng cộng đồng có được chuyển hết lên đại học không?', 'Will all my community college credits transfer?'),
             T('Không phải lúc nào cũng vậy. Số tín chỉ được công nhận do trường đại học nhận quyết định; trường có thỏa thuận chuyển tiếp thường công nhận nhiều hơn.', 'Not always. The receiving university decides which credits it accepts; schools with transfer agreements usually accept more.')),
            (T('Học phí cao đẳng cộng đồng khoảng bao nhiêu?', 'How much does community college cost?'),
             T('Học phí thay đổi theo bang và trường, thường thấp hơn đại học 4 năm. Mọi con số chúng tôi đưa ra chỉ mang tính tham khảo; hãy xác nhận với trường.', 'Tuition varies by state and college and is usually lower than at a 4-year university. Any figures we give are for reference only; confirm with the school.')),
            (T('Chuyển từ cao đẳng lên đại học có cần I-20 mới không?', 'Do I need a new I-20 to move to a university?'),
             T('Có. Trường hiện tại release hồ sơ SEVIS cho đại học mới, và đại học cấp transfer I-20 cho bạn.', 'Yes. Your current college releases your SEVIS record to the university, which then issues a transfer I-20.')),
            (T('Sinh viên cao đẳng cộng đồng có được làm thêm không?', 'Can community college students work?'),
             T('Có thể làm việc trong trường tối đa 20 giờ/tuần trong kỳ học. Làm việc ngoài trường cần được cấp phép như CPT hoặc OPT.', 'On-campus work of up to 20 hours a week in session is allowed. Off-campus work requires authorization such as CPT or OPT.'))],
        'cta': {'h2': T('Bắt đầu lộ trình 2+2 tiết kiệm', 'Start your money-saving 2+2 path'),
                'p': T('Gửi hồ sơ để nhận danh sách trường cao đẳng cộng đồng phù hợp cùng ước tính học phí tham khảo.', 'Send your details for a list of suitable community colleges with reference tuition estimates.')},
    })

# ------------------------------------------------------------------ 4. Affordable
def affordable(lang):
    T = _T(lang)
    return program_page(lang, 'p_affordable', {
        'title': T('Chương trình F-1 học phí tiết kiệm tại Mỹ | Du Học Cùng Con', 'Affordable F-1 Programs in the U.S. | Du Hoc Cung Con'),
        'desc': T('Chọn trường F-1 theo ngân sách: cao đẳng công lập, đại học công lập khu vực, đại học tư có học bổng, bang chi phí thấp. Học phí chỉ mang tính tham khảo.',
                  'Choose F-1 schools by budget: public colleges, regional universities, private universities with scholarships and lower-cost states. Tuition is a guide.'),
        'h1': T('Chương Trình F-1 Học Phí Tiết Kiệm: Chọn Trường Theo Ngân Sách', 'Affordable F-1 Programs: Choosing a School by Budget'),
        'lead': T('Tìm trường được SEVP chứng nhận phù hợp ngân sách gia đình, theo nhóm trường, bang và ngành học. Mọi mức học phí trên trang chỉ mang tính tham khảo.',
                  'Find SEVP-certified schools that fit your family budget, by school type, state and major. All tuition figures here are for reference only.'),
        's2': {'eyebrow': T('Đối tượng & điểm nổi bật', 'Who it suits & highlights'),
               'h2': T('Tối ưu chi phí mà vẫn đúng quy định F-1', 'Lower costs while staying F-1 compliant'),
               'cols': [
                   ('👪', T('Phù hợp với', 'A good fit for'), [
                       T('Gia đình cần kế hoạch tài chính rõ ràng cho cả chương trình học.', 'Families who need a clear budget for the whole program.'),
                       T('Sinh viên muốn chuyển sang trường có học phí hợp lý hơn.', 'Students who want to move to a more affordable school.'),
                       LAWFUL[lang]]),
                   ('🔎', T('Cách chúng tôi lọc trường', 'How we shortlist'), [
                       T('Tính tổng chi phí: học phí, sinh hoạt, bảo hiểm, đi lại.', 'Total cost: tuition, living costs, insurance and transport.'),
                       T('Ưu tiên trường được kiểm định và SEVP chứng nhận.', 'Accredited, SEVP-certified schools first.'),
                       T('Đúng ngành, đúng bang và lịch khai giảng phù hợp.', 'The right major, state and start date.')]),
                   ('⭐', T('Điểm nổi bật', 'Highlights'), [
                       T('Danh sách trường theo nhóm, minh bạch về chi phí tham khảo.', 'School lists by type with transparent reference costs.'),
                       T('Không công bố tên trường đối tác; danh sách gửi riêng theo hồ sơ.', 'Partner schools are not published; lists are shared privately per file.'),
                       T('Hỗ trợ trực tuyến trên toàn nước Mỹ.', 'Online support nationwide.')])]},
        's3': {'eyebrow': T('Nhóm trường & quy định', 'School types & rules'),
               'h2': T('Các nhóm trường tối ưu ngân sách', 'Budget-friendly school types'),
               'cards': [
                   (T('Cao đẳng cộng đồng & kỹ thuật công lập', 'Public community & technical colleges'), T('Thường có học phí thấp nhất, phù hợp lộ trình 2+2 hoặc chương trình nghề ngắn hạn.', 'Often the lowest tuition; suits the 2+2 path or short career programs.')),
                   (T('Đại học công lập khu vực', 'Regional public universities'), T('Bằng cử nhân và thạc sĩ với chi phí hợp lý hơn các đại học lớn, nhiều ngành đa dạng.', 'Bachelor’s and master’s degrees at lower cost than flagship universities, with many majors.')),
                   (T('Đại học tư thục có học bổng', 'Private universities with scholarships'), T('Một số trường tư có học bổng hoặc mức giảm học phí cho sinh viên quốc tế, giúp chi phí thực tế cạnh tranh.', 'Some private schools offer scholarships or tuition reductions for international students, making the real cost competitive.')),
                   (T('Trường tại bang chi phí sinh hoạt thấp', 'Schools in lower-cost states'), T('Chi phí nhà ở và sinh hoạt khác nhau nhiều giữa các bang; chọn đúng bang có thể giảm đáng kể tổng chi phí.', 'Housing and living costs vary widely by state; the right state can lower the total cost a lot.')),
                   (T('Điều kiện chung', 'General requirements'), _ul([
                       T('Hồ sơ học thuật và trình độ tiếng Anh theo yêu cầu trường.', 'Academic records and English per the school’s requirement.'),
                       T('Chứng minh tài chính đủ chi phí năm đầu theo I-20.', 'Proof of funds for the first year as shown on the I-20.')])),
                   (T('Giữ tình trạng F-1', 'Keeping F-1 status'), _ul([
                       T('Học toàn thời gian, đóng học phí đúng hạn.', 'Study full-time and pay tuition on time.'),
                       T('Không dựa vào thu nhập làm thêm để chứng minh tài chính.', 'Don’t rely on job income to show financial support.')]))],
               'note': T('Học phí và chi phí chỉ mang tính tham khảo, thay đổi theo trường, bang và năm học.', 'Tuition and costs are for reference only and vary by school, state and year.')},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Xác định ngân sách & mục tiêu', 'Set budget & goals'), T('Tính tổng ngân sách gia đình và mục tiêu bằng cấp.', 'We work out the family budget and degree goal.')),
                   (T('Lập danh sách trường', 'Build a school list'), T('So sánh các trường theo nhóm, ngành, bang và chi phí tham khảo.', 'We compare schools by type, major, state and reference cost.')),
                   (T('Hồ sơ nhập học & I-20', 'Admission file & I-20'), T('Chuẩn bị hồ sơ, xin I-20 mới hoặc chuyển SEVIS đúng hạn.', 'We prepare the file, a new I-20 or an on-time SEVIS transfer.')),
                   (T('Ổn định & giữ F-1', 'Settle in & keep F-1'), T('Nhắc các mốc học phí, gia hạn I-20 và kế hoạch tài chính các năm sau.', 'We flag tuition dates, I-20 extensions and the budget for later years.'))]},
        'articles': ['chuyen-truong-khi-du-hoc-my-co-duoc-khong'],
        'faq': [
            (T('Học phí tiết kiệm khoảng bao nhiêu?', 'How much is affordable tuition?'),
             T('Mức học phí khác nhau theo nhóm trường, bang và ngành. Chúng tôi gửi ước tính tham khảo theo từng danh sách trường; con số cuối cùng do trường công bố.', 'Tuition varies by school type, state and major. We share reference estimates with each school list; the final figure is set by the school.')),
            (T('Trường chi phí thấp có ảnh hưởng chất lượng không?', 'Does a lower cost mean lower quality?'),
             T('Không nhất thiết. Hãy chọn trường được kiểm định (accredited) và được SEVP chứng nhận, có ngành phù hợp mục tiêu của bạn.', 'Not necessarily. Choose an accredited, SEVP-certified school with a major that fits your goals.')),
            (T('Sinh viên quốc tế có học bổng không?', 'Are scholarships available to international students?'),
             T('Một số trường có học bổng hoặc mức giảm học phí cho sinh viên quốc tế; điều kiện và mức hỗ trợ do từng trường quyết định.', 'Some schools offer scholarships or tuition reductions for international students; terms are set by each school.')),
            (T('Có thể đi làm để trang trải học phí không?', 'Can I work to cover tuition?'),
             T('Sinh viên F-1 có thể làm việc trong trường tối đa 20 giờ/tuần trong kỳ học. Làm việc ngoài trường cần được cấp phép. Không nên dựa vào thu nhập này để chứng minh tài chính.', 'F-1 students can work on campus up to 20 hours a week in session. Off-campus work needs authorization. Don’t count on this income to show financial support.'))],
        'cta': {'h2': T('Nhận danh sách trường theo ngân sách', 'Get a school list that fits your budget'),
                'p': T('Gửi bậc học, ngành và ngân sách dự kiến để nhận danh sách trường phù hợp cùng ước tính học phí tham khảo.', 'Send your level, major and budget for a suitable school list with reference tuition estimates.')},
    })

# ------------------------------------------------------------------ 5. Hybrid
def hybrid(lang):
    T = _T(lang)
    return program_page(lang, 'p_hybrid', {
        'title': T('Chương trình F-1 Hybrid linh hoạt tại Mỹ | Du Học Cùng Con', 'Flexible Hybrid F-1 Programs | Du Hoc Cung Con'),
        'desc': T('Chương trình F-1 hybrid kết hợp học trực tuyến và lên lớp định kỳ, tuân thủ quy định học trực tiếp của SEVIS. Điều kiện, giới hạn lớp online, giữ F-1.',
                  'Hybrid F-1 programs mixing online learning with regular in-person classes under SEVIS in-person rules. Entry, online course limits and keeping F-1 status.'),
        'h1': T('Chương Trình F-1 Hybrid: Học Kết Hợp Trực Tuyến Và Lên Lớp Định Kỳ', 'Hybrid F-1 Programs: Online Learning Plus Regular In-Person Classes'),
        'lead': T('Lịch học linh hoạt kết hợp phần trực tuyến và các buổi học trực tiếp định kỳ, được thiết kế để đáp ứng đầy đủ quy định học trực tiếp của SEVIS cho sinh viên F-1.',
                  'A flexible schedule that mixes online work with regular in-person classes, designed to fully meet SEVIS in-person requirements for F-1 students.'),
        's2': {'eyebrow': T('Đối tượng & điểm nổi bật', 'Who it suits & highlights'),
               'h2': T('Linh hoạt nhưng luôn đúng quy định', 'Flexible, and always compliant'),
               'cols': [
                   ('🗓️', T('Phù hợp với', 'A good fit for'), [
                       T('Học viên sau đại học, người đã đi làm hoặc có gia đình cần lịch học linh hoạt.', 'Graduate students, working adults or parents who need a flexible schedule.'),
                       T('Sinh viên muốn giảm thời gian di chuyển hằng ngày.', 'Students who want less daily commuting.'),
                       LAWFUL[lang]]),
                   ('⭐', T('Điểm nổi bật', 'Highlights'), [
                       T('Lên lớp trực tiếp theo lịch định kỳ (ví dụ cuối tuần hoặc theo đợt).', 'In-person classes on a set schedule (for example weekends or blocks).'),
                       T('Một số chương trình sau đại học có thực tập CPT theo thiết kế chương trình.', 'Some graduate programs include CPT as part of the curriculum.')]),
                   ('✅', T('Điều quan trọng nhất', 'What matters most'), [
                       T('Trường phải được SEVP chứng nhận và chương trình được cấp I-20.', 'The school must be SEVP-certified and the program I-20 eligible.'),
                       T('Tham dự đầy đủ các buổi học trực tiếp theo lịch của trường.', 'Attend every required in-person session.'),
                       T('Không chọn chương trình chỉ học trực tuyến với visa F-1.', 'Never choose a fully online program on an F-1.')])]},
        's3': {'eyebrow': T('Quy định cần biết', 'Key rules'),
               'h2': T('Quy định học trực tiếp của SEVIS cho sinh viên F-1', 'SEVIS in-person rules for F-1 students'),
               'cards': [
                   (T('Giới hạn lớp trực tuyến', 'Online course limit'), T('Theo 8 CFR 214.2(f)(6)(i)(G), mỗi kỳ chỉ tối đa một lớp hoặc 3 tín chỉ học trực tuyến được tính vào khối lượng toàn thời gian. Phần còn lại phải có yêu cầu học trực tiếp.', 'Under 8 CFR 214.2(f)(6)(i)(G), no more than one class or 3 credits of online study per term count toward a full course load. The rest must require in-person attendance.')),
                   (T('Điểm danh & tham dự', 'Attendance'), T('Vắng các buổi học trực tiếp có thể ảnh hưởng tình trạng F-1. Nhà trường theo dõi và báo cáo trên SEVIS.', 'Missing in-person sessions can affect your F-1 status. Schools track attendance and report in SEVIS.')),
                   (T('Điều kiện đầu vào', 'Entry requirements'), _ul([
                       T('Bằng cấp bậc trước, trình độ tiếng Anh theo yêu cầu trường.', 'Prior degree and English per the school’s requirement.'),
                       T('Chứng minh tài chính để trường cấp I-20.', 'Proof of funds for the I-20.')])),
                   (T('Chương trình ngôn ngữ', 'Language programs'), T('Khóa học ngôn ngữ (ESL) của sinh viên F-1 phải học trực tiếp, không áp dụng hình thức trực tuyến.', 'F-1 language (ESL) study must be in person; online study does not apply.')),
                   (T('Nơi ở & địa chỉ', 'Where you live'), T('Ở đủ gần để tham dự đúng lịch và báo DSO khi đổi địa chỉ trong vòng 10 ngày.', 'Live close enough to attend on schedule and report address changes to your DSO within 10 days.'))]},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Đánh giá nhu cầu & chọn chương trình', 'Assess needs & choose a program'), T('Chỉ giới thiệu chương trình hybrid hợp lệ của trường được SEVP chứng nhận, phù hợp lịch của bạn.', 'We only suggest compliant hybrid programs at SEVP-certified schools that fit your schedule.')),
                   (T('Hồ sơ nhập học & I-20', 'Admission file & I-20'), T('Chuẩn bị hồ sơ, xin I-20 mới hoặc chuyển SEVIS đúng hạn.', 'We prepare the file, a new I-20 or an on-time SEVIS transfer.')),
                   (T('Lịch tham dự & giữ F-1', 'Attendance plan & F-1'), T('Nhắc lịch học trực tiếp, số tín chỉ và các mốc gia hạn với DSO.', 'We flag in-person dates, credit loads and extension deadlines with your DSO.'))]},
        'faq': [
            (T('Học hybrid có giữ được tình trạng F-1 không?', 'Can I keep F-1 status in a hybrid program?'),
             T('Có, nếu chương trình đáp ứng quy định học trực tiếp của SEVIS và bạn tham dự đầy đủ các buổi học trực tiếp theo lịch.', 'Yes, if the program meets SEVIS in-person rules and you attend every required in-person session.')),
            (T('Sinh viên F-1 được học bao nhiêu lớp trực tuyến?', 'How many online classes can F-1 students take?'),
             T('Mỗi kỳ chỉ tối đa một lớp hoặc 3 tín chỉ trực tuyến được tính vào khối lượng toàn thời gian, theo 8 CFR 214.2(f)(6)(i)(G).', 'Only one class or 3 credits of online study per term count toward a full course load, under 8 CFR 214.2(f)(6)(i)(G).')),
            (T('Có thể học hoàn toàn trực tuyến với visa F-1 không?', 'Can I study fully online on an F-1?'),
             T('Không. Sinh viên F-1 phải học chương trình có yêu cầu học trực tiếp; chương trình chỉ học trực tuyến không phù hợp với F-1.', 'No. F-1 students must be in a program with in-person requirements; fully online programs are not compatible with F-1.')),
            (T('Vắng buổi học trực tiếp thì sao?', 'What if I miss in-person classes?'),
             T('Vắng nhiều có thể khiến trường báo cáo trên SEVIS và ảnh hưởng tình trạng. Hãy báo DSO sớm khi có lý do chính đáng.', 'Repeated absences can lead the school to report you in SEVIS and affect your status. Tell your DSO early if you have a valid reason.'))],
        'cta': {'h2': T('Tìm chương trình hybrid hợp lệ cho bạn', 'Find a compliant hybrid program'),
                'p': T('Gửi bậc học, ngành và lịch mong muốn để nhận danh sách chương trình phù hợp cùng học phí tham khảo.', 'Send your level, major and preferred schedule for a list of suitable programs with reference tuition.')},
    })

# ------------------------------------------------------------------ 6. Day 1 CPT (owner-provided copy)
def day1cpt(lang):
    T = _T(lang)
    rows = [
        (T('Thời điểm áp dụng', 'When it applies'), T('Ngay từ kỳ đầu tiên', 'From the first term'), T('Từ năm 2 (hoặc Day 1 tùy chương trình)', 'From year 2 (or Day 1, depending on the program)'), T('Chủ yếu sau khi tốt nghiệp', 'Mainly after graduation')),
        (T('Địa điểm làm việc', 'Where you work'), T('Trong khuôn viên trường', 'On campus'), T('Doanh nghiệp/Tổ chức bên ngoài', 'Outside employer/organization'), T('Doanh nghiệp/Tổ chức bên ngoài', 'Outside employer/organization')),
        (T('Yêu cầu đúng ngành', 'Must relate to major'), T('Không bắt buộc', 'Not required'), T('<b>Bắt buộc</b> đúng chuyên ngành', '<b>Required</b>'), T('<b>Bắt buộc</b> đúng chuyên ngành', '<b>Required</b>')),
        (T('Số giờ làm việc', 'Hours'), T('Tối đa 20h/tuần (trong kỳ học)', 'Up to 20 hrs/week (in session)'), T('Part-time (≤20h) hoặc Full-time (>20h)', 'Part-time (≤20 hrs) or full-time (>20 hrs)'), T('Toàn thời gian (tối thiểu 20h/tuần) với OPT sau tốt nghiệp', 'At least 20 hrs/week for post-completion OPT')),
        (T('Cơ quan phê duyệt', 'Approved by'), T('Văn phòng sinh viên quốc tế (DSO)', 'International student office (DSO)'), T('DSO trường (cập nhật trên I-20)', 'School DSO (endorsed on the I-20)'), T('DSO đề xuất, Sở Di trú (USCIS) cấp thẻ EAD', 'DSO recommends; USCIS issues the EAD')),
    ]
    head = [T('Tiêu chí', 'Criteria'), 'On-Campus', 'CPT', 'OPT']
    th = ''.join(f'<th scope="col">{e(h)}</th>' for h in head)
    trs = ''.join(f'<tr><th scope="row">{e(r[0])}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    table = (f'<div class="pg-head">{eyebrow(e(T("Bảng so sánh", "Comparison")))}<h2>{T("So Sánh Nhanh: On-Campus vs. CPT vs. OPT", "Quick Comparison: On-Campus vs. CPT vs. OPT")}</h2></div>'
             f'<div class="table-wrap pg-compare"><table class="data"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
             f'<p class="table-note">{T("Bảng tóm tắt tổng quát theo hướng dẫn của USCIS và Study in the States; chi tiết từng trường hợp do DSO và USCIS quyết định.", "A general summary based on USCIS and Study in the States guidance; individual cases are decided by the DSO and USCIS.")}</p>')
    return program_page(lang, 'p_day1cpt', {
        'title': T('F-1 Day 1 CPT & thực tập từ năm 2 | Du Học Cùng Con', 'F-1 Day 1 CPT & Year-2 CPT Programs | Du Hoc Cung Con'),
        'desc': T('Lộ trình F-1 vừa học vừa làm hợp pháp: Thạc sĩ Day 1 CPT, Đại học mở CPT từ năm 2, điều kiện xin CPT, OPT và làm việc trong trường (On-campus).',
                  'Lawful F-1 study-and-work paths: Day 1 CPT master’s programs, universities offering CPT from year 2, CPT and OPT rules, and on-campus employment.'),
        'h1': T('Chương Trình F-1 Day 1 CPT & Lộ Trình Thực Tập Sớm Tại Mỹ', 'F-1 Day 1 CPT Programs & Early Internship Paths in the U.S.'),
        'lead': T('Giải pháp kết hợp giữa học thuật và thực tập chuyên ngành hợp pháp (CPT) dành cho sinh viên Đại học từ năm 2 và học viên Sau đại học ngay từ kỳ học đầu tiên.',
                  'Combining academics with lawful, major-related internships (CPT): for undergraduates from year 2 and for graduate students from their very first term.'),
        's2': {'eyebrow': T('Hai lộ trình', 'Two paths'),
               'h2': T('Hai Lộ Trình Vừa Học Vừa Làm Dành Cho Sinh Viên F-1', 'Two Study-and-Work Paths for F-1 Students'),
               'cols': [
                   ('🎓', T('Hệ Sau Đại Học (Thạc sĩ / Tiến sĩ)', 'Graduate (Master’s / Doctorate)'), [
                       T('<b>Đặc điểm:</b> áp dụng cơ chế Day 1 CPT, cho phép thực tập chuyên ngành ngay từ ngày đầu nhập học.', '<b>Key feature:</b> Day 1 CPT, allowing major-related internships from the first day of enrollment.'),
                       T('<b>Phù hợp với:</b> người đã tốt nghiệp đại học, người đi làm muốn nâng cao bằng cấp, chuyển ngành hoặc tiếp tục tích lũy kinh nghiệm tại Mỹ.', '<b>Suits:</b> university graduates and working adults who want a higher degree, a new field or more U.S. experience.'),
                       T('<b>Lịch học:</b> linh hoạt, kết hợp trực tuyến và lên lớp cuối tuần hoặc định kỳ theo quy định SEVIS.', '<b>Schedule:</b> flexible, combining online work with weekend or periodic in-person classes under SEVIS rules.')]),
                   ('🏛️', T('Hệ Đại Học 4 Năm (Cử nhân)', '4-Year Bachelor’s'), [
                       T('<b>Đặc điểm:</b> không cần đợi đến năm cuối; nhiều trường đại học có chương trình Co-op/CPT mở từ năm 2 (sau 1 năm học toàn thời gian).', '<b>Key feature:</b> no need to wait until senior year; many universities offer Co-op/CPT from year 2 (after one full-time academic year).'),
                       T('<b>Phù hợp với:</b> học sinh THPT hoặc sinh viên chuyển tiếp muốn giảm áp lực học phí nhờ thu nhập thực tập và có lợi thế hồ sơ khi tốt nghiệp.', '<b>Suits:</b> high school graduates or transfer students who want internship income to ease tuition and a stronger résumé at graduation.'),
                       T('<b>Lịch học:</b> đan xen giữa các học kỳ học thuật trên lớp và các học kỳ thực tập có lương (Co-op).', '<b>Schedule:</b> alternating academic terms on campus with paid Co-op internship terms.')])]},
        's3': {'eyebrow': T('Cẩm nang F-1', 'F-1 guide'),
               'h2': T('Hiểu Đúng Về Các Hình Thức Làm Việc Hợp Pháp Của Visa F-1', 'Understanding Lawful Work Options on an F-1 Visa'),
               'cards': [
                   (T('On-Campus Employment (làm việc trong khuôn viên trường)', 'On-Campus Employment'), _ul([
                       T('<b>Khái niệm:</b> làm việc tại các cơ sở thuộc trường như thư viện, căn-tin, văn phòng hỗ trợ sinh viên, trợ giảng hoặc trợ lý nghiên cứu.', '<b>What it is:</b> work at school facilities such as the library, cafeteria, student offices, or as a teaching or research assistant.'),
                       T('<b>Thời điểm:</b> ngay khi bắt đầu chương trình (tối đa 30 ngày trước ngày khai giảng).', '<b>When:</b> from the start of the program (up to 30 days before classes begin).'),
                       T('<b>Thời lượng:</b> tối đa 20 giờ/tuần trong kỳ học chính thức; toàn thời gian (40 giờ/tuần) trong kỳ nghỉ.', '<b>Hours:</b> up to 20 hours/week in session; full-time (40 hours/week) during official breaks.')])),
                   (T('CPT (Curricular Practical Training)', 'CPT (Curricular Practical Training)'), _ul([
                       T('<b>Khái niệm:</b> thực tập hoặc làm việc bên ngoài trường, bắt buộc liên quan trực tiếp đến chuyên ngành và được tính tín chỉ hoặc là một phần của chương trình đào tạo.', '<b>What it is:</b> off-campus internship or work that must relate directly to your major and earn credit or form part of the curriculum.'),
                       T('<b>Thời điểm:</b> thường sau 1 năm học toàn thời gian (từ năm 2 với bậc đại học). Chương trình có thực tập bắt buộc ngay từ kỳ đầu (một số hệ thạc sĩ) có thể được cấp Day 1 CPT.', '<b>When:</b> usually after one full-time academic year (from year 2 for undergraduates). Programs that require an internship from the first term (some master’s programs) may grant Day 1 CPT.'),
                       T('<b>Part-time CPT:</b> 20 giờ/tuần trở xuống, không ảnh hưởng quyền lợi OPT.', '<b>Part-time CPT:</b> 20 hours/week or less; does not affect OPT.'),
                       T('<b>Full-time CPT:</b> trên 20 giờ/tuần. Lưu ý: cộng dồn từ 12 tháng Full-time CPT trở lên sẽ không còn đủ điều kiện OPT ở cùng bậc học.', '<b>Full-time CPT:</b> more than 20 hours/week. Important: 12 months or more of full-time CPT removes OPT eligibility at that degree level.')])),
                   (T('OPT (Optional Practical Training)', 'OPT (Optional Practical Training)'), _ul([
                       T('<b>Khái niệm:</b> quyền làm việc tạm thời liên quan đến chuyên ngành sau khi hoàn tất chương trình (hoặc trước khi tốt nghiệp).', '<b>What it is:</b> temporary, major-related work authorization after completing your program (or before graduation).'),
                       T('<b>Thời lượng:</b> 12 tháng cho tất cả các ngành.', '<b>Length:</b> 12 months for all majors.'),
                       T('<b>STEM:</b> gia hạn thêm 24 tháng (tổng cộng 36 tháng) cho sinh viên tốt nghiệp ngành STEM đủ điều kiện.', '<b>STEM:</b> a further 24-month extension (36 months total) for eligible STEM graduates.')]))]},
        'extra': table,
        's4': {'h2': T('Du Học Cùng Con Hỗ Trợ Bạn Như Thế Nào?', 'How Does Du Hoc Cung Con Help?'),
               'steps': [
                   (T('Tìm kiếm & kết nối trường', 'Find & connect with schools'), T('Giới thiệu các trường đại học (mở CPT từ năm 2) và trường sau đại học (có chương trình Day 1 CPT) được kiểm định và SEVP chứng nhận tại Mỹ.', 'We introduce accredited, SEVP-certified universities (CPT from year 2) and graduate schools (Day 1 CPT programs).')),
                   (T('Hồ sơ nhập học & I-20', 'Admission file & I-20'), T('Rà soát giấy tờ học thuật, hồ sơ tài chính, hỗ trợ quy trình thư mời nhập học (Offer Letter) và chuyển trường SEVIS (Transfer I-20) đúng hạn.', 'We review academic and financial documents and support the offer letter process and an on-time SEVIS transfer (Transfer I-20).')),
                   (T('Hướng dẫn duy trì F-1', 'Keeping F-1 status'), T('Cung cấp thông tin về quy định điểm danh, tín chỉ bắt buộc và thủ tục gia hạn CPT qua từng học kỳ với cố vấn nhà trường (DSO).', 'We share guidance on attendance, required credits and renewing CPT each term with your school’s DSO.'))]},
        'more_links': [(url('hardship', lang), T('Giấy phép làm việc khó khăn tài chính', 'Economic hardship work permit'))],
        'articles': ['cac-loai-giay-phep-lam-viec-cho-du-hoc-sinh-f-1', 'visa-f-1-co-duoc-di-lam-khong'],
        'faq': [
            (T('Day 1 CPT là gì?', 'What is Day 1 CPT?'),
             T('Day 1 CPT là CPT được cấp ngay từ kỳ đầu tiên khi chương trình (thường là một số hệ sau đại học) yêu cầu thực tập bắt buộc ngay từ đầu. DSO của trường cấp phép và ghi trên Form I-20 trước khi bạn bắt đầu làm.', 'Day 1 CPT is CPT granted from the first term when a program (usually certain graduate programs) requires practical training from the start. The school’s DSO authorizes it on Form I-20 before you begin.')),
            (T('Full-time CPT ảnh hưởng OPT thế nào?', 'How does full-time CPT affect OPT?'),
             T('Cộng dồn từ 12 tháng Full-time CPT (trên 20 giờ/tuần) trở lên sẽ khiến bạn không còn đủ điều kiện OPT ở cùng bậc học. Part-time CPT không ảnh hưởng OPT.', 'Twelve months or more of full-time CPT (over 20 hours/week) removes OPT eligibility at the same degree level. Part-time CPT does not affect OPT.')),
            (T('Ai phê duyệt CPT và OPT?', 'Who approves CPT and OPT?'),
             T('CPT do DSO của trường cấp phép và cập nhật trên I-20. OPT cần DSO đề xuất, sau đó sinh viên nộp Form I-765 và USCIS cấp thẻ EAD.', 'CPT is authorized by your school’s DSO on the I-20. OPT needs a DSO recommendation; you then file Form I-765 and USCIS issues the EAD.')),
            (T('STEM OPT kéo dài bao lâu?', 'How long is STEM OPT?'),
             T('Sinh viên tốt nghiệp ngành STEM đủ điều kiện có thể xin gia hạn thêm 24 tháng sau 12 tháng OPT, tổng cộng 36 tháng; nhà tuyển dụng cần tham gia E-Verify.', 'Eligible STEM graduates can request a 24-month extension after 12 months of OPT, 36 months in total; the employer must use E-Verify.'))],
        'cta': {'h2': T('Bạn Đang Tìm Trường Có Lộ Trình Thực Tập Sớm Tại Mỹ?', 'Looking for a School with an Early Internship Path?'),
                'p': T('Gửi thông tin bậc học và chuyên ngành quan tâm để nhận danh sách các trường phù hợp cùng ước tính học phí tham khảo.', 'Send your degree level and major of interest to receive a list of suitable schools with reference tuition estimates.')},
    })

# ------------------------------------------------------------------ 7. School transfer
def transfer(lang):
    T = _T(lang)
    return program_page(lang, 'p_transfer', {
        'title': T('Chuyển trường & giữ F-1: quy trình SEVIS | Du Học Cùng Con', 'F-1 School Transfer: SEVIS Process | Du Hoc Cung Con'),
        'desc': T('Chuyển trường F-1 đúng hạn qua SEVIS transfer: chọn trường học phí hợp lý, đúng ngành, đúng bang, không gián đoạn việc học. Hỗ trợ hồ sơ trực tuyến.',
                  'An on-time F-1 SEVIS transfer: a more affordable school, the right major and state, no break in studies. Transfer paperwork support, online nationwide.'),
        'h1': T('Chuyển Trường & Giữ Tình Trạng F-1: Quy Trình SEVIS Transfer Đúng Hạn', 'F-1 School Transfer: An On-Time SEVIS Transfer That Protects Your Status'),
        'lead': T('Chuyển sang trường có học phí phù hợp hơn, đúng ngành, đúng bang, mà vẫn liền mạch việc học và giữ vững tình trạng F-1. Du Học Cùng Con hỗ trợ trọn bộ hồ sơ chuyển trường trực tuyến.',
                  'Move to a more affordable school, the right major or the right state, without a break in your studies or your F-1 status. Du Hoc Cung Con handles the full transfer file with you online.'),
        's2': {'eyebrow': T('Thế mạnh cốt lõi', 'Our core strength'),
               'h2': T('Khi nào nên cân nhắc chuyển trường?', 'When should you consider a transfer?'),
               'cols': [
                   ('🔄', T('Lý do thường gặp', 'Common reasons'), [
                       T('Muốn trường có học phí hợp lý hơn.', 'A more affordable school.'),
                       T('Đổi sang ngành hoặc bậc học phù hợp mục tiêu.', 'A major or degree level that fits your goals.'),
                       T('Chuyển đến bang gần gia đình hoặc có cơ hội tốt hơn.', 'A state closer to family or with better opportunities.')]),
                   ('🎯', T('Phù hợp với', 'A good fit for'), [
                       T('Sinh viên F-1 đang duy trì tình trạng hợp lệ.', 'F-1 students currently maintaining status.'),
                       T('Sinh viên hoàn thành chương trình và muốn học tiếp bậc cao hơn.', 'Students finishing a program and moving up a level.'),
                       LAWFUL[lang]]),
                   ('🤝', T('Vì sao chọn Du Học Cùng Con', 'Why Du Hoc Cung Con'), [
                       T('Chuyển trường là thế mạnh cốt lõi của chúng tôi.', 'School transfers are our core strength.'),
                       T('Điều phối ngày release SEVIS khớp lịch khai giảng trường mới.', 'We line up the SEVIS release date with the new school’s start date.'),
                       T('Xử lý trọn bộ hồ sơ, hạn chế gián đoạn việc học.', 'We handle the full file to avoid a break in your studies.')])]},
        's3': {'eyebrow': T('Quy định cần biết', 'Key rules'),
               'h2': T('Quy định SEVIS transfer cần nắm', 'SEVIS transfer rules to know'),
               'cards': [
                   (T('Điều kiện chuyển trường', 'Who can transfer'), _ul([
                       T('Đang duy trì tình trạng F-1 hợp lệ.', 'You are maintaining F-1 status.'),
                       T('Có thư nhập học từ trường mới được SEVP chứng nhận.', 'You have an acceptance letter from an SEVP-certified new school.')])),
                   (T('Release hồ sơ SEVIS', 'SEVIS release'), T('Trường hiện tại release hồ sơ SEVIS cho trường mới vào ngày release đã thống nhất. Sau đó trường mới cấp transfer I-20.', 'Your current school releases your SEVIS record to the new school on an agreed release date; the new school then issues a transfer I-20.')),
                   (T('Thời hạn quan trọng', 'Key deadlines'), _ul([
                       T('Bắt đầu học tại trường mới ở kỳ khai giảng kế tiếp, thường trong vòng 5 tháng.', 'Start at the new school at the next available term, generally within 5 months.'),
                       T('Báo DSO trường mới trong vòng 15 ngày kể từ ngày bắt đầu chương trình.', 'Report to the new school’s DSO within 15 days of the program start date.')])),
                   (T('Giữ F-1 khi chuyển trường', 'Staying in status during a transfer'), _ul([
                       T('Hoàn thành kỳ học hiện tại, không bỏ học giữa chừng.', 'Finish your current term; don’t drop out mid-term.'),
                       T('CPT và việc làm trong trường cũ kết thúc khi hồ sơ được release.', 'CPT and on-campus work at the old school end at release.')]))]},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Đánh giá & chọn trường mới', 'Assess & choose a new school'), T('Làm rõ lý do chuyển, ngân sách, ngành và bang để chọn trường phù hợp.', 'We clarify your reason, budget, major and state to choose the right school.')),
                   (T('Thư nhập học & ngày release', 'Acceptance & release date'), T('Chuẩn bị hồ sơ nhập học và thống nhất ngày release SEVIS với trường hiện tại.', 'We prepare the admission file and agree the SEVIS release date with your current school.')),
                   (T('Transfer I-20 & đăng ký lớp', 'Transfer I-20 & enrollment'), T('Theo dõi việc cấp transfer I-20 và đăng ký lớp đúng kỳ.', 'We follow the transfer I-20 and class registration for the right term.')),
                   (T('Báo DSO & giữ F-1', 'Report to the DSO & stay in status'), T('Nhắc báo DSO trường mới đúng hạn và theo dõi các mốc tiếp theo.', 'We remind you to report to the new DSO on time and track the next deadlines.'))]},
        'more_links': [(url('transfer', lang), T('Dịch vụ chuyển trường F-1 (chi tiết)', 'F-1 school transfer service (details)'))],
        'articles': ['chuyen-truong-du-hoc-my-quy-trinh', 'chuyen-truong-khi-dang-du-hoc-my-can-biet-gi'],
        'faq': [
            (T('Chuyển trường F-1 mất bao lâu?', 'How long does an F-1 transfer take?'),
             T('Tùy lịch khai giảng của trường mới và ngày release. Nên bắt đầu sớm để kịp thư nhập học, ngày release và transfer I-20 trước kỳ học mới.', 'It depends on the new school’s start date and the release date. Start early so the acceptance, release and transfer I-20 are ready before the new term.')),
            (T('Chuyển trường có làm mất tình trạng F-1 không?', 'Will a transfer affect my F-1 status?'),
             T('Không, nếu bạn đang duy trì tình trạng, thực hiện release đúng quy trình, bắt đầu học trong thời hạn và báo DSO trường mới đúng hạn.', 'No, if you are in status, follow the release process, start within the window and report to the new DSO on time.')),
            (T('Cần chuẩn bị những giấy tờ gì?', 'What documents are needed?'),
             T('Thường gồm hộ chiếu, I-94, I-20 hiện tại, bảng điểm, chứng minh tài chính, thư nhập học trường mới và mẫu xác nhận chuyển trường (transfer form) theo yêu cầu của trường.', 'Usually your passport, I-94, current I-20, transcripts, proof of funds, the new school’s acceptance letter and its transfer form.')),
            (T('Có nên chuyển trường giữa kỳ không?', 'Should I transfer mid-term?'),
             T('Thường nên hoàn thành kỳ học hiện tại rồi mới chuyển. Hãy thống nhất ngày release với DSO để không gián đoạn việc học.', 'It is usually best to finish the current term first. Agree the release date with your DSO to avoid a break in studies.'))],
        'cta': {'h2': T('Sẵn sàng chuyển trường đúng hạn?', 'Ready for an on-time transfer?'),
                'p': T('Gửi hồ sơ để Du Học Cùng Con rà soát và lên kế hoạch release SEVIS phù hợp lịch khai giảng trường mới.', 'Send your details so we can review your case and plan a SEVIS release that matches the new school’s start date.')},
    })

# ------------------------------------------------------------------ 8. Reinstatement
def reinstate(lang):
    T = _T(lang)
    return program_page(lang, 'p_reinstate', {
        'title': T('Hỗ trợ khôi phục F-1: hồ sơ I-20 & I-539 | Du Học Cùng Con', 'F-1 Reinstatement Support (I-20 & I-539) | Du Hoc Cung Con'),
        'desc': T('Hướng dẫn hồ sơ khôi phục tình trạng F-1 khi SEVIS bị chấm dứt: điều kiện chung, I-20 đề xuất khôi phục, Form I-539, thời hạn và lưu ý khi chờ kết quả.',
                  'A guide to the F-1 reinstatement file after SEVIS termination: general criteria, the reinstatement I-20, Form I-539, timing and what to do while you wait.'),
        'h1': T('Hỗ Trợ Khôi Phục Tình Trạng F-1: Hướng Dẫn Hồ Sơ I-20 Reinstatement', 'F-1 Reinstatement Support: A Guide to the I-20 Reinstatement File'),
        'lead': T('Khi hồ sơ SEVIS bị chấm dứt, thời gian rất quan trọng. Du Học Cùng Con hỗ trợ chuẩn bị giấy tờ hành chính cho hồ sơ xin khôi phục tình trạng F-1 (Form I-539 kèm I-20 đề xuất khôi phục).',
                  'When a SEVIS record is terminated, timing matters. Du Hoc Cung Con helps prepare the administrative paperwork for an F-1 reinstatement request (Form I-539 with a reinstatement I-20).'),
        's2': {'eyebrow': T('Đối tượng & điểm nổi bật', 'Who it suits & highlights'),
               'h2': T('Khi nào cần hồ sơ khôi phục F-1?', 'When is reinstatement needed?'),
               'cols': [
                   ('🛡️', T('Phù hợp với', 'A good fit for'), [
                       T('Sinh viên F-1 có hồ sơ SEVIS bị chấm dứt (terminated).', 'F-1 students whose SEVIS record was terminated.'),
                       T('Ví dụ: giảm tín chỉ khi chưa được phép, trễ gia hạn I-20, lý do sức khỏe hoặc gia đình.', 'For example: an unauthorized reduced load, a late I-20 extension, health or family reasons.'),
                       LAWFUL[lang]]),
                   ('🧭', T('Hai hướng phổ biến', 'Two common routes'), [
                       T('Xin khôi phục tình trạng với USCIS ngay tại Mỹ bằng Form I-539.', 'Request reinstatement from USCIS inside the U.S. on Form I-539.'),
                       T('Hoặc rời Mỹ và quay lại với I-20 mới; sinh viên cân nhắc cùng DSO.', 'Or leave the U.S. and re-enter on a new I-20; weigh this with your DSO.')]),
                   ('📋', T('Điểm nổi bật', 'Highlights'), [
                       T('Danh mục giấy tờ rõ ràng, sắp xếp chứng cứ mạch lạc.', 'A clear checklist and well-organized evidence.'),
                       T('Nhắc mốc thời gian quan trọng, thường trong vòng 5 tháng.', 'Reminders for key timing, generally within 5 months.'),
                       T('Hỗ trợ trực tuyến trên toàn nước Mỹ.', 'Online support nationwide.')])]},
        's3': {'eyebrow': T('Quy định cần biết', 'Key rules'),
               'h2': T('Điều kiện & hồ sơ khôi phục tình trạng F-1', 'Reinstatement criteria & file'),
               'cards': [
                   (T('Điều kiện chung', 'General criteria'), _ul([
                       T('Thường nộp trong vòng 5 tháng kể từ khi mất tình trạng (trừ hoàn cảnh đặc biệt).', 'Generally filed within 5 months of falling out of status (unless exceptional circumstances).'),
                       T('Không vi phạm nhiều lần hay cố ý; không làm việc trái phép.', 'No repeated or willful violations; no unauthorized employment.'),
                       T('Đang hoặc sẽ học toàn thời gian; vi phạm do hoàn cảnh ngoài tầm kiểm soát (hoặc lý do khác theo 8 CFR 214.2(f)(16)).', 'Pursuing or about to pursue a full course of study; the violation resulted from circumstances beyond your control (or another ground in 8 CFR 214.2(f)(16)).')])),
                   (T('Hồ sơ cần chuẩn bị', 'Documents to prepare'), _ul([
                       T('Form I-539 và lệ phí theo biểu phí hiện hành của USCIS.', 'Form I-539 and the current USCIS fee.'),
                       T('Form I-20 mới có đề xuất khôi phục của DSO.', 'A new Form I-20 with the DSO’s reinstatement recommendation.'),
                       T('Thư giải trình, bằng chứng hoàn cảnh, chứng minh tài chính, bảng điểm và xác nhận ghi danh.', 'A statement, evidence of the circumstances, proof of funds, transcripts and enrollment proof.')])),
                   (T('Trong thời gian chờ', 'While you wait'), _ul([
                       T('Tiếp tục học toàn thời gian.', 'Keep studying full-time.'),
                       T('Không làm việc khi chưa được phép.', 'Do not work without authorization.')])),
                   (T('Lưu ý quan trọng', 'Important to know'), T('USCIS là cơ quan quyết định; không có bảo đảm được chấp thuận. Theo quy định, nếu bị từ chối thì không có kháng cáo, vì vậy hồ sơ cần chuẩn bị kỹ ngay từ đầu.', 'USCIS decides, and approval is never guaranteed. Under the rule there is no appeal if denied, so the file should be prepared carefully from the start.'))]},
        's4': {'h2': T('Du Học Cùng Con hỗ trợ bạn như thế nào?', 'How does Du Hoc Cung Con help?'),
               'steps': [
                   (T('Rà soát tình huống', 'Review your situation'), T('Xác định nguyên nhân, mốc thời gian và giấy tờ hiện có.', 'We identify the cause, the timeline and the documents you have.')),
                   (T('Làm việc với DSO', 'Work with the DSO'), T('Chuẩn bị giấy tờ để DSO xem xét cấp I-20 đề xuất khôi phục.', 'We prepare what the DSO needs to consider a reinstatement I-20.')),
                   (T('Bộ hồ sơ I-539', 'The I-539 file'), T('Sắp xếp Form I-539, thư giải trình và chứng cứ theo danh mục rõ ràng.', 'We assemble Form I-539, your statement and evidence in a clear order.')),
                   (T('Theo dõi & duy trì việc học', 'Follow up & keep studying'), T('Theo dõi hồ sơ và nhắc bạn duy trì học toàn thời gian trong lúc chờ.', 'We track the case and remind you to stay full-time while you wait.'))]},
        'more_links': [(url('reinstatement', lang), T('Dịch vụ khôi phục tình trạng F-1 (chi tiết)', 'F-1 reinstatement service (details)'))],
        'articles': ['approval-reinstatement-f-1-sau-gan-10-thang-out-of-status', 'huong-dan-giay-to-gia-han-visa-f-1'],
        'faq': [
            (T('Cần nộp hồ sơ khôi phục trong bao lâu?', 'How soon must I file for reinstatement?'),
             T('Thông thường trong vòng 5 tháng kể từ khi mất tình trạng, trừ khi có hoàn cảnh đặc biệt được giải trình rõ. Nên liên hệ DSO và đặt lịch hẹn càng sớm càng tốt.', 'Generally within 5 months of falling out of status, unless exceptional circumstances are clearly shown. Contact your DSO and book an appointment as early as possible.')),
            (T('Trong lúc chờ kết quả có được đi học và đi làm không?', 'Can I study and work while I wait?'),
             T('Bạn nên tiếp tục học toàn thời gian. Không được làm việc khi chưa được phép.', 'You should keep studying full-time. Do not work without authorization.')),
            (T('Nếu hồ sơ bị từ chối thì sao?', 'What if reinstatement is denied?'),
             T('Theo quy định, quyết định từ chối khôi phục không có kháng cáo. Khi đó sinh viên cần cân nhắc các lựa chọn hợp lệ khác cùng DSO, ví dụ rời Mỹ và quay lại với I-20 mới.', 'Under the rule, a reinstatement denial cannot be appealed. The student then weighs other lawful options with the DSO, such as leaving and re-entering on a new I-20.')),
            (T('Du Học Cùng Con có bảo đảm hồ sơ được chấp thuận không?', 'Does Du Hoc Cung Con guarantee approval?'),
             T('Không. USCIS là cơ quan quyết định. Chúng tôi hỗ trợ chuẩn bị giấy tờ hành chính đầy đủ, rõ ràng và đúng hạn.', 'No. USCIS makes the decision. We help prepare complete, clear and timely administrative paperwork.'))],
        'cta': {'h2': T('Cần hỗ trợ hồ sơ khôi phục F-1?', 'Need help with an F-1 reinstatement file?'),
                'p': T('Thời gian rất quan trọng. Gửi hồ sơ ngay để Du Học Cùng Con rà soát tình huống và các mốc cần chuẩn bị.', 'Timing matters. Send your details now so we can review your situation and the dates to prepare for.')},
    })

PAGE_FNS = {'p_companion': companion, 'p_esl': esl, 'p_cc22': cc22, 'p_affordable': affordable,
            'p_hybrid': hybrid, 'p_day1cpt': day1cpt, 'p_transfer': transfer, 'p_reinstate': reinstate}
