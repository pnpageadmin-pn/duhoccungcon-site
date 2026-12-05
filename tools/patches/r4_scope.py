from pathlib import Path
import ast
B = Path('/workspace/duhoccungcon/site/tools')
def patch(f, pairs):
    p = B/f; t = p.read_text()
    for o, n in pairs:
        assert o in t, (f, o[:70]); t = t.replace(o, n)
    ast.parse(t); p.write_text(t)

INTRO_VI = 'Hành trình du học tại Hoa Kỳ không chỉ dừng lại ở tấm vé máy bay, mà là cả quá trình thích nghi và duy trì tình trạng học tập hợp pháp nơi đất khách. Với đội ngũ làm việc trực tiếp tại Atlanta và Norcross, Georgia, PN Immigration &amp; Education Services LLC (Du Học Cùng Con) cung cấp dịch vụ hỗ trợ du học sinh tại Mỹ toàn diện — đồng hành cùng sinh viên quốc tế và phụ huynh Việt Nam từ thủ tục hồ sơ học vụ, chuyển trường SEVIS cho đến ổn định đời sống thực tế tại Hoa Kỳ.'
INTRO_EN = 'Studying in the United States doesn’t end with a plane ticket — it is a whole process of adapting and maintaining lawful student status far from home. With a team working directly in Atlanta and Norcross, Georgia, PN Immigration &amp; Education Services LLC (Du Hoc Cung Con) provides comprehensive support services for international students in the U.S. — walking alongside international students and Vietnamese parents from academic paperwork and SEVIS school transfers to settling into everyday life in the United States.'
SCOPE_VI = 'Các dịch vụ dành cho Du học sinh của chúng tôi chỉ áp dụng cho sinh viên Việt Nam và đương đơn đang sinh sống hợp pháp tại Hoa Kỳ. Chúng tôi không tiếp nhận hồ sơ xin visa du học ban đầu nộp từ Việt Nam hoặc ngoài nước Mỹ.'
SCOPE_EN = 'Our student services apply only to Vietnamese students and applicants currently living lawfully in the United States. We do not accept initial student visa applications filed from Vietnam or from outside the U.S.'

patch('pages_students.py', [
 ("""    body = hero(lang, T('Dịch vụ hỗ trợ du học sinh quốc tế tại Mỹ', 'Support services for international students in the U.S.'),
                geo_line(lang),""",
  f"""    body = hero(lang, T('Dịch vụ hỗ trợ du học sinh quốc tế tại Mỹ', 'Support services for international students in the U.S.'),
                T('{INTRO_VI}', '{INTRO_EN}'),"""),
 ("""<p class="notice blue"><strong>{T("Phạm vi hỗ trợ:", "Service scope:")}</strong> {T("Các dịch vụ hỗ trợ Du Học Sinh tại Mỹ của chúng tôi áp dụng cho sinh viên Việt Nam và đương đơn đang sinh sống hợp pháp tại Hoa Kỳ. Chúng tôi không tiếp nhận hồ sơ xin visa du học ban đầu nộp từ Việt Nam hoặc ngoài nước Mỹ.", "Our student services apply to Vietnamese students and applicants currently residing lawfully in the United States. We do not accept initial student visa applications submitted from Vietnam or outside the U.S.")}</p>""",
  f"""<div class="scope-notice" role="note"><span class="scope-ico" aria-hidden="true">ⓘ</span><p><strong>{{T("Phạm vi hỗ trợ dịch vụ:", "Service scope:")}}</strong> {{T("{SCOPE_VI}", "{SCOPE_EN}")}}</p></div>"""),
 # withchild: remove consular-visa claims
 ("Đây là yếu tố được đề cập khi chuẩn bị hồ sơ xin visa du học — không phải cam kết đậu visa.", "Đây là yếu tố nhà trường và cơ quan xét duyệt thường xem xét — không phải cam kết kết quả."),
 ("That is a point we raise when preparing a student-visa file — not a promise that a visa will be issued.", "Schools and reviewing authorities often consider this — it is not a promise of any outcome."),
 ("<li>{T('Hỗ trợ hồ sơ nhập học và giấy tờ xin visa tại lãnh sự quán.', 'Admissions paperwork and documents for a consular visa application.')}</li>",
  "<li>{T('Hỗ trợ hồ sơ nhập học với trường tại Mỹ cho gia đình đang sinh sống hợp pháp tại Hoa Kỳ (không tiếp nhận hồ sơ xin visa du học ban đầu từ Việt Nam).', 'Admissions paperwork with U.S. schools for families already living lawfully in the U.S. (we do not handle initial student visa applications from Vietnam).')}</li>"),
])
patch('faqs.py', [
 ("t('Thông tin hiện có của chúng tôi nêu rằng chương trình thạc sĩ hoặc tiến sĩ thường thể hiện mục tiêu học tập rõ ràng hơn một số chương trình ngắn hạn khi xin visa.", "t('Thông tin hiện có của chúng tôi nêu rằng chương trình thạc sĩ hoặc tiến sĩ thường thể hiện mục tiêu học tập rõ ràng hơn một số chương trình ngắn hạn."),
 ("'Our existing information notes that a master’s or doctoral program often presents a clearer study goal than some shorter programs when applying for a visa.", "'Our existing information notes that a master’s or doctoral program often presents a clearer study goal than some shorter programs."),
 ("t('Chúng tôi tư vấn chọn trường phù hợp cho phụ huynh và học sinh, hỗ trợ hồ sơ nhập học và giấy tờ xin visa tại lãnh sự, định hướng lộ trình, và đồng hành các thủ tục hành chính trước, trong và sau khi đến Mỹ.',\n               'We advise on school selection for the parent and the student, help with admissions paperwork and consular visa documents, outline a study path, and assist with administrative steps before, during, and after arrival in the United States.')",
  "t('Chúng tôi tư vấn chọn trường phù hợp cho phụ huynh và học sinh đang sinh sống hợp pháp tại Mỹ, hỗ trợ hồ sơ nhập học với trường, định hướng lộ trình và đồng hành các thủ tục hành chính tại Hoa Kỳ. Chúng tôi không tiếp nhận hồ sơ xin visa du học ban đầu nộp từ Việt Nam hoặc ngoài nước Mỹ.',\n               'We advise on school selection for parents and students already living lawfully in the U.S., help with school admissions paperwork, outline a study path, and assist with administrative steps in the United States. We do not accept initial student visa applications filed from Vietnam or outside the U.S.')"),
 ("""        'student': [
""", f"""        'student': [
            (t('Du Học Cùng Con có nhận hồ sơ xin visa du học từ Việt Nam không?',
               'Does Du Hoc Cung Con handle student visa applications from Vietnam?'),
             t('Không. {SCOPE_VI}',
               'No. {SCOPE_EN}')),
"""),
])
patch('pages_main.py', [
 ("đã đồng hành cùng hàng trăm gia đình xin visa du học cùng con", "đã đồng hành cùng hàng trăm gia đình trong hành trình du học cùng con"),
 ("have supported hundreds of families in obtaining student visas together.", "have supported hundreds of families on their study-with-your-child journey."),
])
patch('lib.py', [("{'vi': 'Nộp đơn I-20 & du học F-1', 'en': 'I-20 application & student visa'}", "{'vi': 'Nộp đơn I-20 (sinh viên đang ở Mỹ)', 'en': 'I-20 application (students in the U.S.)'}")])
patch('pages_redesign.py', [
 ('T("Tìm trường, xin I-20, chuyển trường SEVIS đúng hạn.", "Find a school, get an I-20, transfer your SEVIS record on time.")',
  'T("Đang ở Mỹ: tìm chương trình mới, chuyển bậc học, chuyển trường SEVIS đúng hạn.", "Already in the U.S.: find a new program, move up a level, transfer your SEVIS record on time.")'),
 ('T("Tìm hiểu hướng du học cùng con nếu cả gia đình muốn sang Mỹ.", "Explore studying together if the whole family wants to come.")',
  'T("Con đã ở Mỹ? Chúng tôi hỗ trợ ngay tại Hoa Kỳ — không tiếp nhận hồ sơ xin visa du học ban đầu từ Việt Nam.", "Child already in the U.S.? We help right here — we do not handle initial student visa applications from Vietnam.")'),
 ('T("ESL, cao đẳng, đại học, sau đại học, trung học — chọn trường được SEVP chứng nhận, phù hợp lộ trình và ngân sách. Hỗ trợ hồ sơ nhập học và I-20.", "ESL, college, university, graduate, high school — SEVP-certified schools that fit your path and budget. Help with admissions and the I-20.")',
  'T("Dành cho du học sinh đang ở Mỹ: chọn chương trình mới, chuyển bậc (ESL lên cao đẳng, đại học, sau đại học) hoặc trường phù hợp hơn — trường được SEVP chứng nhận, hợp lộ trình và ngân sách.", "For students already in the U.S.: a new program, a move up (ESL to college, university, graduate) or a better-fit school — SEVP-certified, matched to your path and budget.")'),
])
# Q&A hub: add scope question to the status group
p = B/'pages_redesign.py'; t = p.read_text()
anchor = "    status = [\n"
assert anchor in t
t = t.replace(anchor, anchor + f"""        (T('Du Học Cùng Con có nhận hồ sơ xin visa du học từ Việt Nam không?', 'Does Du Hoc Cung Con handle student visa applications from Vietnam?'),
         T('Không. {SCOPE_VI} Phụ huynh ở Việt Nam vẫn có thể đặt lịch hẹn khi con đã đang học tại Mỹ.', 'No. {SCOPE_EN} Parents in Vietnam are welcome to book an appointment once their child is already studying in the U.S.')),
""", 1)
ast.parse(t); p.write_text(t)
print('ok')
