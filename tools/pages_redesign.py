"""Redesign (preview): new homepage, programs hub, economic-hardship work permit, Q&A hub."""
import json
from pages_base import *

ART_DIR = ROOT / 'src/content/articles'
_IDX = json.load(open(ART_DIR / '_index.json'))

USCIS_EMPLOY = 'https://www.uscis.gov/working-in-the-united-states/students-and-exchange-visitors/students-and-employment'
USCIS_I765 = 'https://www.uscis.gov/i-765'
USCIS_I539 = 'https://www.uscis.gov/i-539'
USCIS_I130 = 'https://www.uscis.gov/i-130'
USCIS_I485 = 'https://www.uscis.gov/i-485'
USCIS_FEES = 'https://www.uscis.gov/forms/filing-fees'
USCIS_GC = 'https://www.uscis.gov/green-card'
SITS = 'https://studyinthestates.dhs.gov/'
ECFR_F = 'https://www.ecfr.gov/current/title-8/chapter-I/subchapter-B/part-214/section-214.2'
TEI_CAL = 'https://www.theenglishisland.com/academic-calendar/'


def _T(lang):
    return (lambda a, b: a if lang == 'vi' else b)


def art(lang, vi_slug):
    """(url, title) for an existing article, by its VI slug."""
    for a in _IDX:
        if a['vi'] == vi_slug:
            slug = a['vi'] if lang == 'vi' else a.get('en')
            if not slug:
                return None
            f = ART_DIR / f'{lang}--{slug}.json'
            if not f.exists():
                return None
            title = json.load(open(f)).get('title') or slug
            return NEWS_BASE[lang] + slug + '/', title
    return None


def art_links(lang, slugs):
    out = []
    for s in slugs:
        r = art(lang, s)
        if r:
            out.append(f'<li><a href="{r[0]}">{e(r[1])}</a></li>')
    return '<ul class="rd-links">' + ''.join(out) + '</ul>' if out else ''


def src_links(items):
    return '<ul class="rd-sources">' + ''.join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)} ↗</a></li>' for t, u in items) + '</ul>'


def book_btn(lang, cls='btn btn-primary'):
    return f'<a class="{cls}" href="{cta_href(lang)}">{e(cta_label(lang))}</a>'


# ------------------------------------------------------------------ homepage
def home(lang, latest_posts_html, featured_html=''):
    T = _T(lang)
    vi = lang == 'vi'
    hero = f'''<section class="rd-hero"><div class="wrap rd-hero-grid">
<div class="rd-hero-copy">
{eyebrow(T("Hỗ trợ Du Học Sinh và bảo lãnh đoàn tụ thân nhân tại Mỹ", "Support for Vietnamese students and family reunification in the U.S."))}
<h1>{T("Điểm đến tin cậy của Phụ huynh và Du Học Sinh Việt", "A trusted partner for Vietnamese parents and students")}</h1>
<p class="rd-sublead">{T("Từ giảng đường Mỹ đến ngày gia đình đoàn tụ — chúng tôi luôn đồng hành cùng bạn.", "From American classrooms to the day your family reunites — we are with you every step.")}</p>
<p class="rd-rotator"><span class="rd-rot-pre">{T("Đồng hành cùng bạn:", "We help with:")}</span> <span class="rd-rot" aria-hidden="true" data-words="{e(T("Hồ sơ bảo lãnh chờ xét duyệt quá lâu|Hỗ trợ giải trình RFE|Bạn cần chuyển trường|Du học sinh gặp khó khăn về học phí|Chương trình học quá nặng|Reinstatement khi bị cắt SEVIS/I-20", "Family petition pending too long|RFE response support|Need to transfer schools|Struggling with tuition costs|Program too demanding|Reinstatement after SEVIS/I-20 termination"))}"><span class="rd-rot-txt">{T("Hồ sơ bảo lãnh chờ xét duyệt quá lâu", "Family petition pending too long")}</span></span><span class="visually-hidden">{T("Hồ sơ bảo lãnh chờ xét duyệt quá lâu; Hỗ trợ giải trình RFE; Bạn cần chuyển trường; Du học sinh gặp khó khăn về học phí; Chương trình học quá nặng; Reinstatement khi bị cắt SEVIS/I-20", "Family petition pending too long; RFE response support; Need to transfer schools; Struggling with tuition costs; Program too demanding; Reinstatement after SEVIS/I-20 termination")}</span></p>
<p class="rd-lead">{T('<strong class="rd-brand">Du Học Cùng Con | PN Immigration &amp; Education Services LLC</strong> – điểm tựa tin cậy của phụ huynh, du học sinh và các gia đình Việt tại Mỹ, đăng ký hoạt động tại bang Georgia, chúng tôi hỗ trợ đương đơn trên khắp 50 tiểu bang.',
  '<strong class="rd-brand">Du Hoc Cung Con | PN Immigration &amp; Education Services LLC</strong> – a trusted anchor for parents, international students and Vietnamese families in the U.S. Registered in the State of Georgia, we support applicants across all 50 states.')}</p>
<p class="rd-sub">{T("Bằng sự am hiểu thực tế và tận tâm trong từng bộ hồ sơ, chúng tôi đồng hành cùng du học sinh tháo gỡ khó khăn để duy trì tình trạng F-1 hợp pháp đến ngày tốt nghiệp; đồng thời hỗ trợ chuẩn bị hồ sơ bảo lãnh di trú chuẩn xác, giúp các gia đình Việt sớm hiện thực hóa ước mơ đoàn tụ và an cư vững chắc trên đất Mỹ.",
  "With hands-on understanding and genuine care for every file, we walk alongside students as they work through difficulties to maintain lawful F-1 status all the way to graduation, and we help prepare accurate family immigration petitions so Vietnamese families can sooner realize their dream of reuniting and settling securely in America.")}</p>
<div class="btn-row">{book_btn(lang)}<a class="btn btn-outline" href="#hanh-trinh">{T("Xem hành trình du học sinh", "See the student journey")}</a></div>
<div class="rd-audience-chips"><a href="#phu-huynh">{T("Dành cho phụ huynh", "For parents")}</a><a href="#du-hoc-sinh">{T("Dành cho du học sinh", "For students")}</a><a href="{url("qa", lang)}">{T("Hỏi đáp visa & giấy phép đi làm", "Visa & work-permit Q&A")}</a></div>
</div>
<div class="rd-hero-media">
<figure class="rd-founder">{pick("founder", sizes="(min-width: 900px) 520px, 92vw", eager=True)}
<figcaption><strong>Phuong Nguyen (Sandy) – Founder</strong></figcaption></figure>
<div class="rd-float rd-float-a">{icon("phone")}<span><small>Office</small><a href="tel:{C["office_tel"]}">{C["office"]}</a></span></div>
<div class="rd-float rd-float-b">{icon("globe")}<span>{T("Hỗ trợ trên toàn nước Mỹ", "Support across the United States")}</span></div>
</div>
</div>
<div class="wrap">{trust_strip(lang)}</div></section>'''
    ticks = [T("Visa hết hạn ≠ mất tình trạng", "Expired visa ≠ lost status"), T("Out of status? Tìm hiểu hướng xử lý", "Out of status? Know your options"),
             T("Rớt môn — gặp DSO sớm", "Failed a class? See your DSO early"), T("Chuyển trường đúng hạn SEVIS", "On-time SEVIS transfers"),
             T("I-765 (c)(3)(iii) khi khó khăn tài chính", "I-765 (c)(3)(iii) for economic hardship"), "CPT · OPT · STEM OPT",
             T("I-130 · I-485 khi gia đình có nhu cầu", "I-130 · I-485 when your family needs it"), T("Hỗ trợ bằng tiếng Việt", "Support in Vietnamese")]
    _ti = ''.join(f'<li>{e(x)}</li>' for x in ticks)
    ticker = f'<div class="rd-ticker" role="region" aria-label="{T("Chủ đề hỗ trợ", "Support topics")}"><div class="rd-ticker-track"><ul>{_ti}</ul><ul aria-hidden="true">{_ti}</ul></div></div>'


    parents = [T("Hiểu rõ tình trạng F-1 của con: I-20, SEVIS, điều gì giúp con giữ tình trạng hợp lệ.", "Understand your child’s F-1 status: the I-20, SEVIS, and what keeps status valid."),
               T("Chọn chương trình phù hợp ngân sách và lộ trình, học phí và chính sách phí rõ ràng, minh bạch.", "Choose a program that fits your budget and study path, with clear, transparent tuition and fee policies."),
               T("Có người nói tiếng Việt ở Mỹ khi con cần hỗ trợ giấy tờ gấp.", "A Vietnamese-speaking contact in the U.S. when paperwork becomes urgent."),
               T("Con đã ở Mỹ? Chúng tôi hỗ trợ ngay tại Hoa Kỳ — không tiếp nhận hồ sơ xin visa du học ban đầu từ Việt Nam.", "Child already in the U.S.? We help right here — we do not handle initial student visa applications from Vietnam.")]
    students = [T("Đang ở Mỹ: tìm chương trình mới, chuyển bậc học, chuyển trường SEVIS đúng hạn.", "Already in the U.S.: find a new program, move up a level, transfer your SEVIS record on time."),
                T("Bị chấm dứt SEVIS? Tìm hiểu hồ sơ khôi phục tình trạng F-1 (I-539).", "SEVIS terminated? Learn about the F-1 reinstatement filing (I-539)."),
                T("Gặp biến cố tài chính? Hỗ trợ sinh viên nộp đơn xin giấy phép làm việc tạm thời.", "Facing a financial setback? We help students apply for a temporary work permit."),
                T("Sau này cần bảo lãnh người thân hoặc thẻ xanh — vẫn cùng một đầu mối.", "Later need a family petition or green card — the same point of contact.")]
    split = f'''<section class="section rd-split-sec"><div class="wrap">
<div class="center">{eyebrow(T("Đồng hành cả hai đầu", "Supporting both sides"))}<h2>{T("Phụ huynh ở Việt Nam, con du học tại Mỹ — chúng tôi là cầu nối thấu hiểu và đồng hành cùng cả hai", "Parents in Vietnam, children studying in the U.S. — we’re the bridge that understands and supports both")}</h2></div>
<div class="rd-split">
<article class="rd-aud rd-aud-parent" id="phu-huynh"><span class="rd-aud-tag">{T("Dành cho phụ huynh", "For parents")}</span>
<h3>{T("An tâm khi con ở xa", "Peace of mind from afar")}</h3>{checks(parents)}
<div class="btn-row"><a class="btn btn-outline" href="{url("programs", lang)}">{T("Xem chương trình học", "Browse programs")}</a><a class="btn btn-link" href="{url("withchild", lang)}">{T("Du học cùng con →", "Study with your child →")}</a></div></article>
<article class="rd-aud rd-aud-student" id="du-hoc-sinh"><span class="rd-aud-tag">{T("Dành cho du học sinh", "For students")}</span>
<h3>{T("Chúng tôi hiểu rõ hồ sơ ở Mỹ của bạn", "We understand your U.S. case")}</h3>{checks(students)}
<div class="btn-row"><a class="btn btn-outline" href="{url("student", lang)}">{T("Hỗ trợ du học sinh", "Student services")}</a><a class="btn btn-link" href="{url("qa", lang)}">{T("Hỏi đáp nhanh →", "Quick Q&A →")}</a></div></article>
</div></div></section>'''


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
          T("Hỗ trợ làm việc với trường để xin cấp mới I-20.", "We help you work with your school to request a new I-20."),
          T("Hoặc tìm trường mới phù hợp được cấp I-20 cho Reinstatement.", "Or find a suitable new school that can issue an I-20 for reinstatement."),
          T("Làm đơn giải trình và nộp hồ sơ xin khôi phục tình trạng F-1 lên Sở Di trú (USCIS).", "Prepare an explanation letter and file the F-1 reinstatement application with U.S. Citizenship and Immigration Services (USCIS)."),
          T("Hoặc rời Mỹ với I-20 mới và nộp đơn phỏng vấn tại Lãnh sự quán Mỹ ở Việt Nam.", "Or leave the U.S. with a new I-20 and apply for a visa interview at the U.S. Consulate in Vietnam."),
          T("Tuyệt đối không đi làm khi chưa được phép.", "Never work without authorization.")],
         url('reinstatement', lang), T("Khôi phục F-1", "F-1 reinstatement")),
        ('academic', T("Học tập khó khăn, bị rớt môn", "Academic trouble, failed classes"),
         T("Rớt một môn không tự động làm mất tình trạng. Rủi ro thật sự là bị cảnh cáo học vụ (academic probation), bị đình chỉ, hoặc tự ý học dưới mức toàn thời gian khi chưa được DSO cho phép — những điều có thể dẫn đến SEVIS bị chấm dứt.",
           "Failing one class does not by itself end your status. The real risks are academic probation, suspension, or dropping below full-time without DSO approval — which can lead to SEVIS termination."),
         [T("Gặp academic advisor và DSO ngay khi điểm số có dấu hiệu xấu, trước hạn rút môn.", "See your academic advisor and DSO as soon as grades slip, before the withdrawal deadline."),
          T("Hỏi về giảm tải môn học (Reduced Course Load) vì khó khăn học tập ban đầu — tiếng Anh, phương pháp học tại Mỹ, xếp lớp chưa phù hợp; bảo đảm số tín chỉ tối thiểu.", "Ask about a Reduced Course Load for initial academic difficulty — English, U.S. teaching methods, improper placement; while keeping the required minimum number of credits."),
          T("Lập kế hoạch học lại, chuyển trường phù hợp hơn hoặc reinstatement nếu đã bị chấm dứt.", "Plan a retake, a better-fit school, or reinstatement if already terminated.")],
         url('qa', lang) + '#kho-khan-giai-phap', T("Giải pháp học tập", "Academic options")),
        ('transfer', T("Cần chuyển trường kịp thời", "Need to transfer on time"),
         T("Chuyển trường có thể diễn ra kịp tiến độ khi đi đúng quy trình DSO/SEVIS, đúng thứ tự và đúng ngày. Hãy tiếp tục học toàn thời gian ở trường hiện tại cho đến ngày release.",
           "A transfer can stay on schedule when you follow the DSO/SEVIS process in order and on the right dates. Keep studying full-time at your current school until the release date."),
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
    _sc = ''.join(f'''<article class="rd-sol rd-sol-{k}"><div class="rd-sol-n">{i + 1:02d}</div><h3>{e(ti)}</h3><p>{e(fa)}</p>
<h4>{T("Hướng giải quyết", "The way forward")}</h4><ul>{"".join(f"<li>{e(s)}</li>" for s in st)}</ul><a class="more" href="{u}">{e(lb)} →</a></article>''' for i, (k, ti, fa, st, u, lb) in enumerate(sols))
    solutions = f'''<section class="section rd-sol-sec" id="kho-khan-giai-phap"><div class="wrap">
<div class="intro-split"><div>{eyebrow(T("Khó khăn thường gặp & giải pháp", "Common challenges & solutions"))}<h2>{T("Gặp khó khăn? Luôn có hướng đi tiếp", "Hit a setback? There is a way forward")}</h2></div>
<p class="lead">{T("Chúng tôi làm việc mỗi ngày với những tình huống du học sinh hay gặp nhất. Mục tiêu luôn là giúp bạn tiếp tục học tại Mỹ, hoàn thành giấc mơ du học và các dự định trong tương lai.", "We work with these situations every day. The goal is always to help you keep studying in the U.S., achieve your study-abroad dream and your future plans.")}</p></div>
<div class="rd-sol-grid">{_sc}</div>
<div class="rd-promise"><div><strong>{T("Thông điệp của chúng tôi", "Our message")}</strong><p>{T("Một khó khăn không định nghĩa hành trình của bạn. Hiểu đúng quy định, hành động sớm và có người đồng hành — bạn có thể tiếp tục học, lấy bằng và phát triển nghề nghiệp tương lai. Mọi giải pháp đều nằm trong khuôn khổ pháp luật: duy trì tình trạng hợp lệ, học toàn thời gian và chỉ làm việc khi được phép.", "One setback doesn’t define your journey. Understand the rules, act early and have someone in your corner — you can keep studying, earn your degree and grow your career. Every solution stays within the law: maintain valid status, study full-time and work only when authorized.")}</p></div>{book_btn(lang)}</div>
</div></section>'''

    steps_ = [
        ('1', T("Chọn chương trình & tìm trường", "Choose a program & find a school"),
         T("Dành cho du học sinh đang ở Mỹ: chọn chương trình mới, chuyển bậc (ESL lên cao đẳng, đại học, sau đại học) hoặc trường phù hợp hơn — trường được SEVP chứng nhận, hợp lộ trình và ngân sách.", "For students already in the U.S.: a new program, a move up (ESL to college, university, graduate) or a better-fit school — SEVP-certified, matched to your path and budget."),
         url('programs', lang), T("Chương trình học", "Programs")),
        ('2', T("Chuyển trường F-1", "F-1 school transfer"),
         T("Phối hợp với trường cũ và trường mới để chuyển hồ sơ SEVIS đúng hạn, theo quy định hiện hành.", "Coordinate with both schools so your SEVIS record transfers on time, under the current rules."),
         url('transfer', lang), T("Chuyển trường", "Transfers")),
        ('3', T("Khôi phục tình trạng F-1", "F-1 reinstatement"),
         T("Khi SEVIS bị chấm dứt, chuẩn bị hồ sơ I-539 xin khôi phục kèm I-20 có đề xuất của DSO. Sinh viên đi học đầy đủ theo yêu cầu của trường trong thời gian chờ kết quả.", "If SEVIS is terminated, prepare the I-539 reinstatement filing with a DSO-recommended I-20. Students attend classes as required by the school while waiting for the result."),
         url('reinstatement', lang), T("Khôi phục F-1", "Reinstatement")),
        ('4', T("Giấy phép làm việc khi khó khăn tài chính", "Work permit after severe economic hardship"),
         T("Đơn I-765 diện (c)(3)(iii) cho sinh viên F-1 gặp biến cố tài chính ngoài tầm kiểm soát, sau khi DSO đề xuất. USCIS quyết định.", "Form I-765 category (c)(3)(iii) for F-1 students hit by unforeseen financial hardship, after a DSO recommendation. USCIS decides."),
         url('hardship', lang), T("Giấy phép làm việc", "Work permit")),
        ('5', T("Bảo lãnh & thẻ xanh khi có nhu cầu", "Family sponsorship & green card, when needed"),
         T("Khi gia đình có nhu cầu trong tương lai: hỗ trợ hồ sơ thân nhân bảo lãnh, vợ/chồng bảo lãnh, chuyển thẻ xanh 2 năm lên 10 năm, thi quốc tịch và các hồ sơ gia đình khác.", "When your family needs it in the future: help with family-based petitions, spouse petitions, removing conditions on a 2-year green card, naturalization and other family filings."),
         url('family', lang), T("Bảo lãnh thân nhân", "Family sponsorship")),
    ]
    journey = f'''<section class="section rd-journey-sec" id="hanh-trinh"><div class="wrap">
<div class="intro-split"><div>{eyebrow(T("Hành trình du học sinh", "The student journey"))}<h2>{T("Một đầu mối cho mọi chặng đường", "One point of contact for every stage")}</h2></div>
<p class="lead">{T("Du học sinh không chỉ cần một trường học. Bạn cần người hiểu cả tình trạng visa, giấy phép đi làm và kế hoạch lâu dài của gia đình.", "Students need more than a school. You need someone who understands status, work authorization, and your family’s longer-term plans.")}</p></div>
<ol class="rd-journey rd-timeline">''' + ''.join(
        f'<li class="rd-step reveal"><span class="rd-step-n">{n}</span><div><h3>{e(t)}</h3><p>{e(d)}</p><a class="more" href="{u}">{e(l)} →</a></div></li>'
        for n, t, d, u, l in steps_) + '</ol></div></section>'

    progs = [
        ('img-8376', T("Tiếng Anh ESL", "English (ESL)"), T("Ví dụ: The English Island tại Georgia — Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam.", "e.g. The English Island in Georgia — Du Hoc Cung Con is its authorized Vietnamese student support partner."), url('tei', lang)),
        ('georgia', T("Cao đẳng & cử nhân", "College & bachelor’s"), T("Chương trình cao đẳng và cử nhân tại trường đối tác và nhiều tiểu bang.", "Associate and bachelor’s programs at partner schools in many states."), url('programs', lang) + '#dai-hoc'),
        ('11', T("Sau đại học & MBA", "Graduate & MBA"), T("Thạc sĩ, MBA và các lộ trình sau đại học.", "Master’s, MBA, and other graduate pathways."), url('programs', lang) + '#sau-dai-hoc'),
        ('medical-assist-1', T("Ngành nghề & y tế", "Career & healthcare"), T("Ví dụ: Nursing, Medical Assistant — xem bài viết chi tiết.", "e.g. Nursing, Medical Assistant — see our articles."), url('programs', lang) + '#nghe-nghiep'),
        ('img-1842', T("Trung học (K-12)", "High school (K-12)"), T("Tìm hiểu trường trung học và chuyển tiếp lên college/university.", "Explore high schools and the path to college or university."), url('programs', lang) + '#trung-hoc'),
        ('dhcc-3', T("Du học cùng con", "Study with your child"), T("Phụ huynh theo học, con đồng hành và có thể học trường công khi đủ điều kiện.", "A parent studies; children accompany and may attend public school when eligible."), url('withchild', lang)),
    ]
    prog_html = f'''<section class="section alt rd-programs-sec"><div class="wrap">
<div class="intro-split"><div>{eyebrow(T("Chương trình học đa dạng", "Diverse programs"))}<h2>{T("Từ lớp tiếng Anh đầu tiên đến tấm bằng sau đại học", "From your first English class to a graduate degree")}</h2></div>
<p class="lead">{T("Chúng tôi làm việc với nhiều trường ở nhiều tiểu bang. Học phí nêu trên trang luôn mang tính tham khảo.", "We work with many schools in many states. Any tuition shown is for reference only.")}</p></div>
<div class="rd-prog-grid">''' + ''.join(
        f'<a class="rd-prog reveal" href="{u}"><div class="rd-prog-img">{img(i, sizes="(min-width: 900px) 360px, 100vw") if i in IMAGES else ""}</div><div class="rd-prog-body"><h3>{e(t)}</h3><p>{e(d)}</p><span class="more">{T("Xem thêm →", "Learn more →")}</span></div></a>'
        for i, t, d, u in progs) + f'''</div>
<p class="center is-spaced"><a class="btn btn-outline" href="{url("programs", lang)}">{T("Tất cả chương trình học", "All programs")}</a></p></div></section>'''

    qs = [T("Visa và tình trạng F-1 khác nhau thế nào?", "How is an F-1 visa different from F-1 status?"),
          T("Bị “out of status” thì phải làm gì?", "What if I fall out of status?"),
          T("Bị rớt môn có mất tình trạng F-1 không?", "Does failing a class end my F-1 status?"),
          T("Sinh viên F-1 được làm việc trong trường bao nhiêu giờ?", "How many hours can F-1 students work on campus?"),
          T("CPT, OPT và STEM OPT khác nhau ra sao?", "How do CPT, OPT, and STEM OPT differ?"),
          T("Giấy phép làm việc do khó khăn kinh tế là gì?", "What is the economic hardship work permit?"),
          T("Sau này muốn xin thẻ xanh thì có những con đường nào?", "What green card paths exist later on?")]
    qa_teaser = f'''<section class="section rd-qa-sec"><div class="wrap rd-qa-grid">
<div>{eyebrow(T("Hỏi đáp", "Q&A"))}<h2>{T("Giải đáp thắc mắc về visa, giấy phép đi làm và thẻ xanh", "Answers on status, work permits, and green cards")}</h2>
<p>{T("Thông tin tổng quát, dẫn nguồn USCIS và Study in the States — giúp phụ huynh và du học sinh hiểu đúng trước khi quyết định.", "General information with USCIS and Study in the States sources — so parents and students understand the basics before deciding.")}</p>
<a class="btn btn-primary" href="{url("qa", lang)}">{T("Mở trang Hỏi đáp", "Open the Q&A hub")}</a></div>
<ul class="rd-qa-list">''' + ''.join(f'<li><a href="{url("qa", lang)}">{e(q)}<span aria-hidden="true">→</span></a></li>' for q in qs) + '</ul></div></section>'

    meet = f'''<section class="section alt"><div class="wrap rd-meet">
<div class="rd-meet-photos"><figure class="rd-office">{pick("office-front", sizes="(min-width: 900px) 480px, 100vw")}<figcaption>{T("Văn phòng Du Học Cùng Con tại Georgia.", "Du Hoc Cung Con office in Georgia.")}</figcaption></figure></div>
<div>{eyebrow(T("Người đồng hành", "Who you’ll work with"))}<h2>{T("Một công ty đăng ký tại Mỹ, một người sáng lập đồng hành cùng bạn", "A registered U.S. company and a founder who works with you")}</h2>
<p>{T("Du Học Cùng Con do Phuong Nguyen (Sandy) sáng lập và đăng ký hoạt động tại Georgia. Mỗi hồ sơ được tìm hiểu kỹ để đưa ra hướng xử lý hành chính phù hợp với hoàn cảnh từng gia đình.", "Du Hoc Cung Con was founded by Phuong Nguyen (Sandy) and is registered in Georgia. Each file is reviewed carefully to find an administrative path that fits the family’s situation.")}</p>
<p>{T("Chúng tôi trung thực về những gì có thể và không thể làm: không phải công ty luật, không bảo đảm kết quả, và luôn dẫn nguồn chính thức.", "We are honest about what we can and cannot do: we are not a law firm, we do not guarantee outcomes, and we always point to official sources.")}</p>
<p class="sig">Phuong Nguyen (Sandy) – Founder</p>
<div class="btn-row"><a class="btn btn-outline" href="{url("about", lang)}">{T("Về chúng tôi", "About us")}</a>{book_btn(lang)}</div></div>
</div></section>'''

    tei = f'''<section class="section rd-tei"><div class="wrap split rev">
<div class="photo">{pick("tei-lobby", sizes="(min-width: 900px) 560px, 100vw")}</div>
<div>{eyebrow("The English Island")}<h2>{T("Hỗ trợ sinh viên tại The English Island – Atlanta & Norcross", "Student support at The English Island – Atlanta & Norcross")}</h2>
<p>{T("Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của The English Island (Atlanta & Norcross, Georgia).", "Du Hoc Cung Con is the authorized Vietnamese student support partner of The English Island (Atlanta & Norcross, Georgia).")}</p>
<p class="muted">{T("Lịch khai giảng và học phí tham khảo được lấy từ trang chính thức của trường.", "Start dates and reference tuition come from the school’s official pages.")}</p>
<a class="btn btn-outline" href="{url("tei", lang)}">{T("Lịch khai giảng & hỏi đáp", "Start dates & FAQ")} →</a></div>
</div></section>'''

    reviews = f'''<section class="section alt"><div class="wrap">
<div class="center">{eyebrow(T("Khách hàng nói gì", "What clients say"))}<h2>{T("Niềm tin của các gia đình và du học sinh Việt", "Trusted by Vietnamese families and students")}</h2>
<p><a class="fb-score" href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} {T("Xem đánh giá trên Facebook", "Read reviews on Facebook")} ↗</a></p></div>
<div class="is-spaced">{reviews_carousel(lang, uid="rv-home")}</div>
<p class="center is-spaced"><a class="btn btn-outline" href="{url("reviews", lang)}">{T("Xem thêm đánh giá", "More reviews")}</a></p>
</div></section>'''

    news = f'''<section class="section"><div class="wrap">
<div class="center">{eyebrow(T("Tin tức", "News"))}<h2>{T("Cập nhật cho du học sinh & gia đình", "Updates for students & families")}</h2></div>
<div class="posts is-spaced">{latest_posts_html}</div>
<p class="center is-spaced"><a class="btn btn-outline" href="{NEWS_BASE[lang]}">{T("Xem tất cả bài viết", "All articles")}</a></p>
</div></section>'''

    body = hero + ticker + split + solutions + journey + prog_html + qa_teaser + featured_html + meet + tei + reviews + news + cta_band(lang,
        T("Bắt đầu bằng một cuộc trò chuyện", "Start with a conversation"),
        T("Đặt lịch hẹn để chúng tôi hiểu tình huống của bạn và hướng dẫn bước tiếp theo một cách trung thực.", "Book an appointment so we can understand your situation and point you to an honest next step."))
    return {
        'title': T('Hỗ trợ Du Học Sinh & bảo lãnh thân nhân tại Mỹ | Du Học Cùng Con',
                   'U.S. Student Support & Family Sponsorship | Du Hoc Cung Con'),
        'desc': T('Điểm đến tin cậy của phụ huynh và Du Học Sinh Việt tại Mỹ: hỗ trợ du học sinh F-1 và chuẩn bị hồ sơ bảo lãnh đoàn tụ thân nhân, trên toàn nước Mỹ.',
                  'A trusted partner for Vietnamese parents and students in the U.S.: F-1 student support and family reunification petition preparation, across the United States.'),
        'body': body}  # WB-15b: homepage uses the sitewide default brand share image


# ------------------------------------------------------------------ hardship work permit
def hardship_faqs(lang):
    T = _T(lang)
    return [
        (T('Ai có thể xin giấy phép làm việc do khó khăn kinh tế nghiêm trọng?', 'Who can apply for the severe economic hardship work permit?'),
         T('Theo 8 CFR 214.2(f)(9)(ii) và hướng dẫn Form I-765, sinh viên F-1 thường phải đã ở tình trạng F-1 trọn một năm học, đang học đúng tình trạng và đủ tín chỉ toàn thời gian, chứng minh việc đi làm không ảnh hưởng việc học, và khó khăn tài chính do hoàn cảnh bất ngờ ngoài tầm kiểm soát, trong khi việc làm trong trường không có hoặc không đủ.',
           'Under 8 CFR 214.2(f)(9)(ii) and the Form I-765 instructions, an F-1 student generally must have been in F-1 status for one full academic year, be in good standing with a full course of study, show that working will not interfere with studies, and show the hardship comes from unforeseen circumstances beyond their control while on-campus work is unavailable or insufficient.')),
        (T('Những hoàn cảnh nào có thể được xem là “ngoài tầm kiểm soát”?', 'What circumstances can count as “beyond the student’s control”?'),
         T('Quy định nêu ví dụ: mất hỗ trợ tài chính hoặc việc làm trong trường không do lỗi của sinh viên, tỷ giá biến động lớn, học phí hoặc chi phí sinh hoạt tăng bất thường, tài chính của người bảo trợ thay đổi bất ngờ, chi phí y tế hoặc các khoản chi lớn ngoài dự kiến. USCIS xem xét từng hồ sơ.',
           'The regulation lists examples: loss of financial aid or on-campus employment through no fault of the student, large currency or exchange-rate swings, inordinate tuition or living-cost increases, unexpected changes in a sponsor’s finances, medical bills, or other substantial unexpected expenses. USCIS decides case by case.')),
        (T('DSO đóng vai trò gì?', 'What is the DSO’s role?'),
         T('Sinh viên phải xin đề xuất (recommendation) của DSO trước. DSO ghi xác nhận trong SEVIS và trên trang employment của Form I-20. Sau đó sinh viên nộp Form I-765 kèm bản I-20 này cho USCIS.',
           'The student must first request a recommendation from the DSO, who certifies it in SEVIS and on the employment page of Form I-20. The student then files Form I-765 with that I-20 to USCIS.')),
        (T('Nếu được chấp thuận thì được làm bao nhiêu giờ?', 'If approved, how many hours can I work?'),
         T('Theo quy định, tối đa 20 giờ mỗi tuần khi trường đang trong kỳ học; có thể làm toàn thời gian trong kỳ nghỉ. Giấy phép được cấp theo từng khoảng tối đa một năm, đến hạn dự kiến hoàn thành chương trình, và tự chấm dứt nếu sinh viên không duy trì tình trạng.',
           'Per the regulation, up to 20 hours a week while school is in session and full-time during breaks. Authorization is granted in up-to-one-year intervals, up to the expected program end date, and ends automatically if the student fails to maintain status.')),
        (T('Có được bảo đảm chấp thuận không? Lệ phí bao nhiêu?', 'Is approval guaranteed? What is the fee?'),
         T('Không. USCIS quyết định và quy định nêu không có quyền kháng cáo nếu bị từ chối. Lệ phí do USCIS quy định và có thể thay đổi; xem uscis.gov/forms/filing-fees. Chỉ được đi làm sau khi nhận EAD.',
           'No. USCIS decides, and the regulation states there is no appeal from a denial. The fee is set by USCIS and can change; see uscis.gov/forms/filing-fees. You may only start working after you receive the EAD.')),
        (T('Du Học Cùng Con hỗ trợ phần nào?', 'How does Du Hoc Cung Con help?'),
         T('Chúng tôi giúp bạn hiểu điều kiện, chuẩn bị bản tường trình và chứng từ về hoàn cảnh tài chính, hoàn thiện Form I-765 sau khi có đề xuất của DSO. Chúng tôi không phải công ty luật và không bảo đảm kết quả.',
           'We help you understand the criteria, prepare a statement and evidence of the financial circumstances, and complete Form I-765 after the DSO recommendation. We are not a law firm and do not guarantee results.')),
    ]


def hardship(lang):
    T = _T(lang)
    h1 = T('Giấy phép làm việc khi du học sinh F-1 gặp khó khăn tài chính nghiêm trọng',
           'Work permit for F-1 students facing severe economic hardship')
    body = hero(lang, h1, T('Form I-765, diện (c)(3)(iii) — thông tin chính xác, không hứa hẹn.', 'Form I-765, category (c)(3)(iii) — accurate information, no promises.'),
                [(T('Hỗ trợ du học sinh', 'Student services'), url('student', lang)), (T('Giấy phép làm việc', 'Work permit'), None)])
    crit = [T('Đã ở tình trạng F-1 trọn một năm học.', 'In F-1 status for one full academic year.'),
            T('Đang học đúng tình trạng, đủ tín chỉ toàn thời gian.', 'In good standing and carrying a full course of study.'),
            T('Đi làm không ảnh hưởng đến việc học toàn thời gian.', 'Working will not interfere with a full course of study.'),
            T('Cần đi làm để tránh khó khăn kinh tế nghiêm trọng do hoàn cảnh bất ngờ, ngoài tầm kiểm soát.', 'Employment is necessary to avoid severe economic hardship from unforeseen circumstances beyond your control.'),
            T('Việc làm trong trường (on-campus) không có hoặc không đủ.', 'On-campus employment is unavailable or insufficient.')]
    examples = [T('Mất học bổng/hỗ trợ tài chính hoặc mất việc trong trường không do lỗi của bạn', 'Loss of financial aid or on-campus job through no fault of your own'),
                T('Tỷ giá hoặc giá trị tiền tệ biến động lớn', 'Substantial currency or exchange-rate fluctuation'),
                T('Học phí hoặc chi phí sinh hoạt tăng bất thường', 'Inordinate tuition or living-cost increases'),
                T('Tài chính của người bảo trợ (thường là gia đình) thay đổi bất ngờ', 'Unexpected change in your sponsor’s (often family’s) finances'),
                T('Chi phí y tế hoặc khoản chi lớn ngoài dự kiến', 'Medical bills or other large unexpected expenses')]
    body += sec(f'''<div class="prose">
<p>{e(geo_line(lang))} {T("Khi gia đình ở Việt Nam gặp biến cố hoặc chi phí tại Mỹ tăng đột ngột, sinh viên F-1 có thể tìm hiểu giấy phép làm việc ngoài trường do khó khăn kinh tế nghiêm trọng (severe economic hardship). Đây là đơn I-765 diện (c)(3)(iii), nộp cho USCIS sau khi có đề xuất của DSO.",
   "When a family in Vietnam faces a setback or U.S. costs rise suddenly, an F-1 student may look into off-campus work authorization based on severe economic hardship. This is Form I-765, category (c)(3)(iii), filed with USCIS after a DSO recommendation.")}</p>
<p class="btn-row">{book_btn(lang)}<a class="btn btn-outline" href="{url("qa", lang)}#giay-phep-lam-viec">{T("Các loại giấy phép đi làm khác", "Other work-permit types")}</a></p>
<h2>{T("Điều kiện chung (theo quy định liên bang)", "General criteria (federal regulation)")}</h2>
{checks(crit)}
<h2>{T("Ví dụ về hoàn cảnh bất ngờ", "Examples of unforeseen circumstances")}</h2>
<ul>{''.join(f"<li>{x}</li>" for x in examples)}</ul>
<h2>{T("Quy trình hành chính", "Administrative steps")}</h2>
<ol class="rd-steps-list">
<li><strong>{T("Xin đề xuất của DSO.", "Ask your DSO for a recommendation.")}</strong> {T("DSO xác nhận trong SEVIS và ký trang employment trên Form I-20.", "The DSO certifies it in SEVIS and on the employment page of Form I-20.")}</li>
<li><strong>{T("Chuẩn bị chứng từ.", "Prepare evidence.")}</strong> {T("Bản tường trình (affidavit) về hoàn cảnh, giấy tờ chứng minh biến cố tài chính, và chứng minh việc làm trong trường không có hoặc không đủ.", "A statement (affidavit) of the circumstances, proof of the financial change, and proof that on-campus work is unavailable or insufficient.")}</li>
<li><strong>{T("Nộp Form I-765 diện (c)(3)(iii) cho USCIS", "File Form I-765, category (c)(3)(iii), with USCIS")}</strong> {T("kèm lệ phí theo biểu phí hiện hành.", "with the current fee.")}</li>
<li><strong>{T("Chờ quyết định.", "Wait for a decision.")}</strong> {T("Chỉ bắt đầu làm việc sau khi nhận thẻ EAD. Nếu bị từ chối, quy định nêu không có kháng cáo.", "Start work only after you receive the EAD. If denied, the regulation provides no appeal.")}</li>
</ol>
<h2>{T("Nếu được chấp thuận", "If approved")}</h2>
<div class="table-wrap"><table class="data"><tbody>
<tr><th scope="row">{T("Giờ làm", "Hours")}</th><td>{T("Tối đa 20 giờ/tuần khi trường đang trong kỳ học; toàn thời gian trong kỳ nghỉ.", "Up to 20 hours/week while school is in session; full-time during breaks.")}</td></tr>
<tr><th scope="row">{T("Thời hạn", "Validity")}</th><td>{T("Từng khoảng tối đa 1 năm, không quá ngày dự kiến hoàn thành chương trình; gia hạn khi vẫn duy trì tình trạng.", "Up-to-one-year intervals, not past the expected program end date; renewable while maintaining status.")}</td></tr>
<tr><th scope="row">{T("Chấm dứt", "Ends")}</th><td>{T("Tự động chấm dứt nếu sinh viên không duy trì tình trạng F-1.", "Automatically ends if the student fails to maintain F-1 status.")}</td></tr>
<tr><th scope="row">{T("Lệ phí", "Fee")}</th><td>{T("Do USCIS quy định, có thể thay đổi.", "Set by USCIS and subject to change.")} <a href="{USCIS_FEES}" target="_blank" rel="noopener">uscis.gov/forms/filing-fees</a></td></tr>
</tbody></table></div>
<p class="fee-note">{T("Thông tin trên là tóm tắt tổng quát từ 8 CFR 214.2(f)(9)(ii) và hướng dẫn Form I-765 (bản 08/21/25), không phải ý kiến pháp lý và không bảo đảm kết quả. Quy định có thể thay đổi; luôn đối chiếu nguồn chính thức.",
  "This is a general summary of 8 CFR 214.2(f)(9)(ii) and the Form I-765 instructions (08/21/25 edition). It is not legal advice and does not guarantee any result. Rules can change; always check official sources.")}</p>
<h2>{T("Nguồn chính thức", "Official sources")}</h2>
{src_links([("USCIS – Form I-765", USCIS_I765), ("USCIS – Students and Employment", USCIS_EMPLOY), ("eCFR – 8 CFR 214.2(f)", ECFR_F), ("Study in the States (DHS/ICE)", SITS)])}
<h2>{T("Bài viết liên quan", "Related articles")}</h2>
{art_links(lang, ["economic-hardship-work-permit-ead", "cac-loai-giay-phep-lam-viec-cho-du-hoc-sinh-f-1", "visa-f-1-co-duoc-di-lam-khong"])}
</div>''')
    items = hardship_faqs(lang)
    alts = [(T("Chưa đủ một năm học?", "Not yet one full academic year?"), T("Hỏi trường về việc làm trong trường (tối đa 20 giờ/tuần khi đang học), học bổng khẩn cấp hoặc kế hoạch đóng học phí theo đợt. Ghi chép đầy đủ biến cố để dùng khi đủ điều kiện.", "Ask your school about on-campus work (up to 20 hours/week in session), emergency aid or a tuition payment plan. Document the hardship carefully for when you become eligible.")),
            (T("Điểm số đang bị ảnh hưởng?", "Grades slipping under the stress?"), T("Khó khăn tài chính thường kéo theo áp lực học tập. Gặp DSO sớm để giữ đủ tín chỉ hoặc hỏi về giảm tải môn học có phép — giữ tình trạng tốt cũng là điều kiện để xin giấy phép này.", "Money trouble often brings academic pressure. See your DSO early to stay full-time or ask about an authorized reduced load — good standing is also a requirement for this permit.")),
            (T("Đơn bị từ chối?", "Application denied?"), T("Không có kháng cáo, nhưng hành trình chưa kết thúc: cùng DSO rà soát lại hoàn cảnh, nguồn tài chính khác và các lựa chọn hợp lệ để tiếp tục học.", "There is no appeal, but your journey isn’t over: review your situation, other funding and the lawful options to keep studying with your DSO."))]
    body += sec(f'''<div class="center">{eyebrow(T("Luôn có hướng đi tiếp", "There is always a next step"))}<h2>{T("Nếu chưa đủ điều kiện hoặc bị từ chối", "If you aren’t eligible yet, or were denied")}</h2></div>
<div class="rd-alt-grid">{"".join(f'<article class="rd-alt"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in alts)}</div>
<p class="center is-spaced">{book_btn(lang)}</p>''')
    body += sec(faq_block(lang, items), 'alt') + cta_band(lang)
    return {'title': T('Giấy phép làm việc khó khăn tài chính F-1 (I-765 (c)(3)(iii)) | Du Học Cùng Con',
                       'F-1 Severe Economic Hardship Work Permit (I-765 (c)(3)(iii)) | Du Hoc Cung Con'),
            'desc': T('Điều kiện, quy trình và giới hạn của giấy phép làm việc do khó khăn kinh tế nghiêm trọng cho sinh viên F-1 (Form I-765 (c)(3)(iii)), dẫn nguồn USCIS. Du Học Cùng Con tại Georgia hỗ trợ chuẩn bị hồ sơ.',
                      'Criteria, steps, and limits of the F-1 severe economic hardship work permit (Form I-765 (c)(3)(iii)), with USCIS sources. Du Hoc Cung Con in Georgia helps prepare the filing.'),
            'body': body, 'ld': faq_ld(items)}


# ------------------------------------------------------------------ programs hub
def programs(lang):
    T = _T(lang)
    body = hero(lang, T('Chương trình học tại Mỹ cho du học sinh Việt', 'U.S. study programs for Vietnamese students'), e(geo_line(lang)),
                [(T('Chương trình học', 'Programs'), None)])
    groups = [
        ('esl', 'img-8376', T('Tiếng Anh ESL', 'English as a Second Language (ESL)'),
         T('Khởi đầu phổ biến để nâng tiếng Anh trước khi vào college/university. Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của The English Island (Atlanta & Norcross, Georgia). Lưu ý: theo quy định hiện hành, thời gian học ngôn ngữ diện F-1 có giới hạn tổng.',
           'A common first step before college or university. Du Hoc Cung Con is the authorized Vietnamese student support partner of The English Island (Atlanta & Norcross, Georgia). Note: under current rules, F-1 language training has an overall time limit.'),
         [('tei', T('The English Island – lịch khai giảng & hỏi đáp', 'The English Island – start dates & FAQ'))],
         ['khoa-hoc-tieng-anh-esl-tai-my-hoc-phi-va-mien-phi', 'hoc-tieng-anh-esl-mien-phi-lanier-technical-college']),
        ('dai-hoc', 'georgia', T('Cao đẳng & đại học', 'College & undergraduate'),
         T('Chương trình cao đẳng và cử nhân tại trường đối tác (ví dụ Troy University, Wichita State University) và nhiều trường khác. Chọn theo ngành, tiểu bang và ngân sách.',
           'Associate and bachelor’s programs at partner schools (e.g. Troy University, Wichita State University) and many others, chosen by major, state, and budget.'),
         [('partners', T('Trường đối tác', 'Partner schools'))],
         ['chuong-trinh-cu-nhan-tai-georgia-chi-phi-toi-uu', 'co-hoi-du-hoc-california-dai-hoc-4-nam-chi-phi-toi-uu', 'du-hoc-my-tai-bang-georgia-hoc-phi-tu-6000-usd-nam', 'georgia-state-university']),
        ('sau-dai-hoc', '11', T('Sau đại học & MBA', 'Graduate & MBA'),
         T('Thạc sĩ, MBA và tiến sĩ — cũng là hướng phổ biến cho phụ huynh muốn du học cùng con.',
           'Master’s, MBA, and doctoral programs — also a common path for parents who want to study with their children.'),
         [('withchild', T('Du học cùng con', 'Study with your child'))],
         ['mba-tai-my-day-1-cpt', 'cha-me-hoc-thac-si-con-hoc-truong-cong-lap-den-lop-12']),
        ('nghe-nghiep', 'medical-assist-1', T('Ngành nghề & y tế', 'Career & healthcare programs'),
         T('Các chương trình định hướng nghề nghiệp như Nursing hoặc Medical Assistant — chi tiết và điều kiện xem trong bài viết.',
           'Career-focused programs such as Nursing or Medical Assistant — see the articles for details and requirements.'),
         [], ['hoc-nganh-nursing-tai-my', 'chuong-trinh-medical-assistant-tai-my']),
        ('trung-hoc', 'img-1842', T('Trung học (K-12)', 'High school (K-12)'),
         T('Tìm hiểu trường trung học tại Mỹ và lộ trình chuyển tiếp lên college/university.',
           'Explore U.S. high schools and the path from high school to college or university.'),
         [], ['hanh-trinh-muc-so-thi-cac-truong-tu-thuc-my', 'chuyen-tu-high-school-len-college-university']),
    ]
    # WB-15: the 8 program pages, in menu order
    from pages_programs import PROGRAMS, prog_label
    hub = ''.join(f'<a class="pg-hub-card{" is-flag" if pid == "p_companion" else ""}" href="{url(pid, lang)}"><b>{e(prog_label(pid, lang))}</b><span>{T("Xem chương trình", "View program")} →</span></a>' for pid, _, _ in PROGRAMS)
    body += sec(f'<div class="pg-head center">{eyebrow(T("8 chương trình", "8 programs"))}<h2>{T("Chọn chương trình phù hợp với bạn", "Choose the program that fits you")}</h2></div><div class="pg-hub">{hub}</div>', 'alt')
    blocks = []
    for gid, im, title, text, pages, arts_ in groups:
        plinks = ''.join(f'<a class="btn btn-outline" href="{url(p, lang)}">{e(l)} →</a>' for p, l in pages)
        blocks.append(f'''<article class="rd-prog-row reveal" id="{gid}"><div class="rd-prog-row-img">{img(im, sizes="(min-width: 900px) 440px, 100vw") if im in IMAGES else ""}</div>
<div><h2>{e(title)}</h2><p>{e(text)}</p>{art_links(lang, arts_)}<div class="btn-row">{plinks}{book_btn(lang)}</div></div></article>''')
    body += sec(f'''<div class="prose"><p>{T("Du Học Cùng Con hỗ trợ du học sinh đang ở Mỹ chọn chương trình được SEVP chứng nhận phù hợp với lộ trình, tình trạng visa và ngân sách — từ lớp tiếng Anh đến sau đại học. Học phí trên trang và trong bài viết chỉ mang tính tham khảo; hãy đặt lịch hẹn để được hỗ trợ chọn trường theo hồ sơ của bạn.",
  "Du Hoc Cung Con helps students already in the U.S. choose SEVP-certified programs that fit their path, visa status, and budget — from English classes to graduate school. Tuition shown here or in articles is for reference only; book an appointment for school-selection guidance based on your file.")}</p></div>
<div class="rd-prog-rows">{"".join(blocks)}</div>''')
    body += cta_band(lang)
    return {'title': T('Chương trình học tại Mỹ: ESL, đại học, sau đại học | Du Học Cùng Con', 'U.S. Programs: ESL, College, Graduate | Du Hoc Cung Con'),
            'desc': T('Chương trình ESL, cao đẳng, đại học, sau đại học, ngành nghề, trung học và du học cùng con tại Mỹ. Du Học Cùng Con tại Georgia hỗ trợ chọn trường; học phí tham khảo.',
                      'ESL, college, university, graduate, career, high school, and study-with-your-child options in the U.S. Du Hoc Cung Con in Georgia helps you choose; tuition is reference only.'),
            'body': body}


# ------------------------------------------------------------------ Q&A hub
def qa_groups(lang):
    T = _T(lang)
    status = [
        (T('Du Học Cùng Con có nhận hồ sơ xin visa du học từ Việt Nam không?', 'Does Du Hoc Cung Con handle student visa applications from Vietnam?'),
         T('Không. Các dịch vụ dành cho Du học sinh của chúng tôi chỉ áp dụng cho sinh viên Việt Nam và đương đơn đang sinh sống hợp pháp tại Hoa Kỳ. Chúng tôi không tiếp nhận hồ sơ xin visa du học ban đầu nộp từ Việt Nam hoặc ngoài nước Mỹ. Phụ huynh ở Việt Nam vẫn có thể đặt lịch hẹn khi con đã đang học tại Mỹ.', 'No. Our student services apply only to Vietnamese students and applicants currently living lawfully in the United States. We do not accept initial student visa applications filed from Vietnam or from outside the U.S. Parents in Vietnam are welcome to book an appointment once their child is already studying in the U.S.')),
        (T('Visa F-1 và tình trạng F-1 khác nhau thế nào?', 'How is an F-1 visa different from F-1 status?'),
         T('Visa là giấy tờ dán trong hộ chiếu để xin nhập cảnh Mỹ. Tình trạng (status) là tư cách bạn đang có khi ở trong Mỹ, ghi nhận qua I-94 và hồ sơ SEVIS. Visa hết hạn khi đang ở Mỹ không tự động làm bạn mất tình trạng, nhưng nếu ra khỏi Mỹ thì thường cần visa còn hạn để quay lại.',
           'The visa is the stamp in your passport used to request entry to the U.S. Status is your legal standing while inside the U.S., recorded through your I-94 and SEVIS record. A visa expiring while you are in the U.S. does not by itself end your status, but you usually need a valid visa to re-enter after travel.')),
        (T('Form I-20 và SEVIS là gì?', 'What are Form I-20 and SEVIS?'),
         T('I-20 là giấy do trường được SEVP chứng nhận cấp, ghi chương trình học và thời gian dự kiến. SEVIS là hệ thống dữ liệu liên bang nơi DSO của trường cập nhật tình trạng của bạn. Giữ I-20 hợp lệ và thông tin SEVIS chính xác là nền tảng để duy trì tình trạng.',
           'The I-20 is issued by an SEVP-certified school and shows your program and expected dates. SEVIS is the federal database where your school’s DSO updates your record. A valid I-20 and accurate SEVIS data are the foundation of maintaining status.')),
        (T('Thế nào là duy trì tình trạng F-1?', 'What does maintaining F-1 status involve?'),
         T('Nói chung: học toàn thời gian tại trường trên I-20, chỉ làm việc khi được phép, cập nhật địa chỉ trong thời hạn quy định, và gia hạn hoặc điều chỉnh I-20 đúng hạn qua DSO trước ngày kết thúc chương trình. Khi có thay đổi (đổi ngành, giảm tín chỉ, nghỉ học), hãy hỏi DSO trước khi làm.',
           'Generally: study full-time at the school on your I-20, work only when authorized, report address changes on time, and extend or update your I-20 through your DSO before the program end date. Before any change (major, reduced load, a break), ask your DSO first.')),
        (T('Bị “out of status” (SEVIS bị chấm dứt) thì làm gì?', 'What if I fall out of status (SEVIS terminated)?'),
         T('Hai hướng phổ biến là xin khôi phục tình trạng (reinstatement) với USCIS bằng Form I-539, hoặc rời Mỹ và quay lại với I-20 mới. Liên hệ DSO và đặt lịch hẹn sớm, vì thời gian rất quan trọng.',
           'Two common routes are requesting reinstatement from USCIS on Form I-539, or leaving the U.S. and re-entering with a new I-20. Talk to your DSO and book an appointment early — timing matters.')),
        (T('Điều kiện chung để xin khôi phục F-1 (reinstatement)?', 'What are the general reinstatement criteria?'),
         T('Theo 8 CFR 214.2(f)(16): nộp I-539 kèm I-20 có đề xuất của DSO; thường không quá 5 tháng kể từ khi mất tình trạng (trừ hoàn cảnh đặc biệt); không vi phạm nhiều lần hay cố ý; không làm việc trái phép; đang hoặc sẽ học toàn thời gian; và chứng minh vi phạm do hoàn cảnh ngoài tầm kiểm soát (hoặc lý do khác theo quy định). USCIS quyết định.',
           'Under 8 CFR 214.2(f)(16): file I-539 with a DSO-recommended I-20; generally within 5 months of falling out of status (unless exceptional circumstances); no repeated or willful violations; no unauthorized employment; pursuing or about to pursue a full course of study; and a detailed showing that the violation resulted from circumstances beyond your control (or another ground in the rule). USCIS decides.')),
        (T('Chuyển trường F-1 có còn dễ như trước?', 'Is an F-1 transfer still as simple as before?'),
         T('Chuyển trường F-1 thực hiện qua việc trường hiện tại “release” hồ sơ SEVIS cho trường mới vào ngày release đã thống nhất; sau đó trường mới cấp I-20 chuyển trường. Bạn cần đang duy trì tình trạng và bắt đầu học ở trường mới trong thời hạn quy định (thường trong vòng 5 tháng). Kiểm tra lịch khai giảng và ngày release trước khi quyết định.',
           'An F-1 transfer works by your current school releasing your SEVIS record to the new school on an agreed release date; the new school then issues a transfer I-20. You must be maintaining status and start classes at the new school within the required window (generally within 5 months). Check start dates and the release date before you decide.')),
    ]
    work = [
        (T('Sinh viên F-1 được làm việc trong trường (on-campus) bao nhiêu giờ?', 'How much can F-1 students work on campus?'),
         T('Theo quy định, tối đa 20 giờ mỗi tuần khi trường đang trong kỳ học; trong kỳ nghỉ có thể làm nhiều hơn. Việc làm phải đáp ứng định nghĩa on-campus của quy định.',
           'Per the regulation, up to 20 hours a week while school is in session; more is possible during breaks. The job must meet the regulation’s definition of on-campus employment.')),
        (T('Năm đầu có được làm ngoài trường không?', 'Can I work off campus in my first year?'),
         T('Theo USCIS, sinh viên F-1 không được làm ngoài trường trong năm học đầu tiên (trừ một số ngoại lệ như CPT bắt buộc ngay ở một số chương trình sau đại học). Sau năm đầu có thể đủ điều kiện CPT, OPT hoặc giấy phép theo hoàn cảnh đặc biệt.',
           'According to USCIS, F-1 students may not work off campus in their first academic year (with limited exceptions such as graduate programs requiring immediate CPT). After that, CPT, OPT, or special-situation authorization may be available.')),
        (T('CPT là gì?', 'What is CPT?'),
         T('Curricular Practical Training là thực tập/làm việc là một phần bắt buộc của chương trình học, do DSO cho phép và ghi trên I-20 trước khi bắt đầu. Làm CPT toàn thời gian từ 12 tháng trở lên sẽ mất quyền OPT sau tốt nghiệp. Sinh viên chương trình ngôn ngữ không đủ điều kiện.',
           'Curricular Practical Training is work that is an integral part of your curriculum, authorized by the DSO and endorsed on your I-20 before you start. Twelve months or more of full-time CPT removes eligibility for post-completion OPT. Language-program students are not eligible.')),
        (T('OPT và STEM OPT là gì?', 'What are OPT and STEM OPT?'),
         T('OPT cho phép làm việc liên quan ngành học, tổng 12 tháng mỗi bậc học, trước hoặc sau tốt nghiệp. Cần DSO đề xuất rồi nộp Form I-765; với OPT sau tốt nghiệp, phải nộp trong 30 ngày kể từ khi DSO đề xuất. Sinh viên ngành STEM đủ điều kiện có thể xin gia hạn 24 tháng (STEM OPT), nộp trong 60 ngày kể từ đề xuất của DSO và cần nhà tuyển dụng dùng E-Verify.',
           'OPT allows work related to your major, 12 months per degree level, before or after completion. The DSO recommends it, then you file Form I-765; for post-completion OPT, file within 30 days of the DSO recommendation. Eligible STEM graduates may request a 24-month STEM OPT extension, filed within 60 days of the DSO recommendation, with an E-Verify employer.')),
        (T('Giấy phép làm việc do khó khăn kinh tế nghiêm trọng là gì?', 'What is the severe economic hardship work permit?'),
         T('Form I-765 diện (c)(3)(iii) cho sinh viên F-1 đã học trọn một năm, gặp khó khăn tài chính do hoàn cảnh bất ngờ ngoài tầm kiểm soát và việc làm trong trường không đủ. Cần DSO đề xuất trước. Nếu được cấp: tối đa 20 giờ/tuần trong kỳ học, cấp theo từng năm. Không bảo đảm chấp thuận.',
           'Form I-765 category (c)(3)(iii) for F-1 students after one full academic year who face financial hardship from unforeseen circumstances beyond their control when on-campus work is insufficient. A DSO recommendation is required first. If granted: up to 20 hours/week in session, in one-year intervals. Approval is not guaranteed.')),
        (T('Làm việc khi chưa được phép có sao không?', 'What happens if I work without authorization?'),
         T('Làm việc trái phép là vi phạm tình trạng F-1 và có thể khiến bạn không đủ điều kiện khôi phục tình trạng. Hãy chỉ bắt đầu khi đã có xác nhận của DSO (CPT) hoặc thẻ EAD (OPT, khó khăn kinh tế).',
           'Unauthorized work is a status violation and can make you ineligible for reinstatement. Start only after DSO endorsement (CPT) or after receiving the EAD (OPT, economic hardship).')),
    ]
    family = [
        (T('Du học sinh có thể có thẻ xanh bằng những con đường nào?', 'What green card paths may exist for students later?'),
         T('USCIS liệt kê nhiều diện: qua gia đình (vợ/chồng hoặc người thân là công dân/thường trú nhân), qua việc làm, và các diện khác. Con đường nào phù hợp tùy hoàn cảnh từng người; thông tin dưới đây chỉ là tổng quát.',
           'USCIS lists several categories: through family (a spouse or relative who is a U.S. citizen or permanent resident), through employment, and others. Which path fits depends on each person; this is general information only.')),
        (T('Form I-130 là gì?', 'What is Form I-130?'),
         T('I-130 là đơn công dân Mỹ hoặc thường trú nhân nộp để xác nhận quan hệ gia đình đủ điều kiện với người thân. Đơn được chấp thuận chưa phải thẻ xanh; đó là bước đầu.',
           'Form I-130 is filed by a U.S. citizen or permanent resident to establish a qualifying family relationship. An approved I-130 is not a green card; it is the first step.')),
        (T('Điều chỉnh tình trạng (I-485) là gì?', 'What is adjustment of status (I-485)?'),
         T('I-485 là đơn xin thẻ xanh khi đang ở trong Mỹ, nếu đủ điều kiện. Nếu không đủ điều kiện điều chỉnh tại Mỹ, hồ sơ có thể đi theo xử lý lãnh sự (NVC/DS-260) ở nước ngoài.',
           'Form I-485 applies for a green card from inside the U.S., if eligible. If not eligible to adjust in the U.S., the case may go through consular processing (NVC/DS-260) abroad.')),
        (T('Đang có F-1, kết hôn với công dân Mỹ thì sao?', 'I’m on F-1 and married a U.S. citizen — what now?'),
         T('Vợ/chồng công dân Mỹ thuộc diện người thân trực hệ. Nhiều trường hợp nộp I-130 cùng I-485 nếu đủ điều kiện, nhưng mỗi hồ sơ có yếu tố riêng (ví dụ lịch sử tình trạng). Bằng chứng hôn nhân chân thực là bắt buộc.',
           'The spouse of a U.S. citizen is an immediate relative. Many couples file I-130 together with I-485 if eligible, but every file has its own factors (such as status history). Evidence of a bona fide marriage is required.')),
        (T('Lệ phí và thời gian xử lý bao lâu?', 'What are the fees and processing times?'),
         T('Lệ phí do USCIS quy định và có thể thay đổi (uscis.gov/forms/filing-fees). Thời gian xử lý thay đổi theo diện và nơi nộp (egov.uscis.gov/processing-times). Chúng tôi không công bố mức cố định.',
           'Fees are set by USCIS and can change (uscis.gov/forms/filing-fees). Processing times vary by category and office (egov.uscis.gov/processing-times). We do not publish fixed figures.')),
        (T('Du Học Cùng Con hỗ trợ gì cho hồ sơ bảo lãnh?', 'How does Du Hoc Cung Con help with family petitions?'),
         T('Chúng tôi hỗ trợ chuẩn bị hồ sơ hành chính (I-130, I-485, N-400, dịch thuật). Chúng tôi không phải công ty luật, không đại diện pháp lý và không bảo đảm kết quả.',
           'We help prepare the administrative paperwork (I-130, I-485, N-400, translations). We are not a law firm, do not provide legal representation, and do not guarantee results.')),
    ]
    solve = [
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
        (T('Làm sao để chuyển trường kịp thời và đúng quy định?', 'How do I transfer schools promptly and lawfully?'),
         T('Đi đúng thứ tự: nhận thư nhập học của trường mới → báo DSO trường hiện tại để đặt ngày release SEVIS → nhận I-20 chuyển trường → bắt đầu học ở trường mới trong thời hạn quy định (thường trong vòng 5 tháng). Bạn cần đang duy trì tình trạng; chuẩn bị sớm giúp tránh chậm trễ.',
           'Follow the order: get admitted to the new school → ask your current DSO to set the SEVIS release date → receive the transfer I-20 → start classes within the required window (generally within 5 months). You must be maintaining status; preparing early helps avoid delays.')),
        (T('Gia đình đột ngột gặp khó khăn tài chính — tôi có phải bỏ học?', 'My family suddenly can’t afford tuition — do I have to quit?'),
         T('Không nhất thiết. Hỏi trường về học bổng, kế hoạch đóng học phí và việc làm trong trường (tối đa 20 giờ/tuần khi đang học). Nếu đã học đủ một năm học và biến cố nằm ngoài tầm kiểm soát, DSO có thể đề xuất để bạn nộp I-765 diện (c)(3)(iii). USCIS quyết định và không có kháng cáo khi bị từ chối.',
           'Not necessarily. Ask your school about aid, payment plans and on-campus work (up to 20 hours/week in session). After one full academic year, if the hardship was beyond your control, your DSO may recommend you for an I-765 under (c)(3)(iii). USCIS decides and there is no appeal if denied.')),
    ]
    return [
        ('kho-khan-giai-phap', T('Khó khăn thường gặp & giải pháp', 'Common challenges & solutions'), solve,
         [('eCFR – 8 CFR 214.2(f)', ECFR_F), ('Study in the States (DHS/ICE)', SITS), ('USCIS – Form I-539', USCIS_I539)],
         [('reinstatement', T('Khôi phục F-1', 'F-1 reinstatement')), ('transfer', T('Chuyển trường F-1', 'F-1 transfer')), ('hardship', T('Giấy phép làm việc', 'Work permit'))]),
        ('tinh-trang-f1', T('Tình trạng F-1 & visa', 'F-1 status & visas'), status,
         [('Study in the States (DHS/ICE)', SITS), ('eCFR – 8 CFR 214.2(f)', ECFR_F), ('USCIS – Form I-539', USCIS_I539)],
         [('transfer', T('Chuyển trường F-1', 'F-1 transfer')), ('reinstatement', T('Khôi phục F-1', 'F-1 reinstatement'))]),
        ('giay-phep-lam-viec', T('Giấy phép đi làm cho du học sinh', 'Student work authorization'), work,
         [('USCIS – Students and Employment', USCIS_EMPLOY), ('USCIS – Form I-765', USCIS_I765), ('eCFR – 8 CFR 214.2(f)(9)–(11)', ECFR_F)],
         [('hardship', T('Giấy phép làm việc khó khăn tài chính', 'Economic hardship work permit')), ('student', T('Hỗ trợ du học sinh', 'Student services'))]),
        ('bao-lanh-the-xanh', T('Bảo lãnh & thẻ xanh', 'Family sponsorship & green cards'), family,
         [('USCIS – Green Card', USCIS_GC), ('USCIS – Form I-130', USCIS_I130), ('USCIS – Form I-485', USCIS_I485), ('USCIS – Filing fees', USCIS_FEES)],
         [('family', T('Bảo lãnh thân nhân', 'Family sponsorship')), ('i130', T('Đơn I-130', 'Form I-130'))]),
    ]


def qa(lang):
    T = _T(lang)
    groups = qa_groups(lang)
    body = hero(lang, T('Hỏi đáp cho du học sinh & phụ huynh: visa, tình trạng F-1, giấy phép đi làm, thẻ xanh', 'Q&A for students & parents: visas, F-1 status, work permits, green cards'),
                e(geo_line(lang)), [(T('Hỏi đáp', 'Q&A'), None)])
    nav = ''.join(f'<a href="#{gid}">{e(t)}</a>' for gid, t, *_ in groups)
    body += sec(f'''<div class="prose"><p>{T("Trang này tổng hợp câu hỏi phụ huynh ở Việt Nam và du học sinh tại Mỹ hay hỏi nhất. Câu trả lời mang tính thông tin chung, dẫn nguồn USCIS, Study in the States và quy định liên bang — không phải ý kiến pháp lý và không bảo đảm kết quả. Mỗi hồ sơ khác nhau; hãy đặt lịch hẹn để được hướng dẫn cụ thể.",
  "This page collects the questions parents in Vietnam and students in the U.S. ask most. Answers are general information with USCIS, Study in the States, and federal-regulation sources — not legal advice and no guaranteed outcomes. Every file is different; book an appointment for specific guidance.")}</p></div>
<nav class="rd-qa-nav" aria-label="{T("Chủ đề", "Topics")}">{nav}</nav>''')
    all_items = []
    for i, (gid, title, items, srcs, pages) in enumerate(groups):
        all_items += items
        acc = ''.join(f'<details class="faq-item"><summary>{e(q)}</summary><div class="faq-a"><p>{e(a)}</p></div></details>' for q, a in items)
        plinks = ''.join(f'<a class="btn btn-outline" href="{url(p, lang)}">{e(l)} →</a>' for p, l in pages)
        body += sec(f'''<div class="rd-qa-group"><div class="rd-qa-head"><span class="rd-step-n">{i + 1}</span><h2>{e(title)}</h2></div>
<div class="faq">{acc}</div>
<div class="rd-qa-foot"><div><h3>{T("Nguồn chính thức", "Official sources")}</h3>{src_links(srcs)}</div><div class="btn-row">{plinks}</div></div></div>''',
                    'alt' if i % 2 else '', id=gid)
    body += cta_band(lang, T('Câu hỏi của bạn chưa có ở đây?', 'Don’t see your question?'),
                     T('Đặt lịch hẹn để trao đổi trực tiếp về hồ sơ của bạn hoặc của con.', 'Book an appointment to talk through your file or your child’s.'))
    return {'title': T('Hỏi đáp visa F-1, giấy phép đi làm, thẻ xanh | Du Học Cùng Con', 'F-1 Status, Work Permit & Green Card Q&A | Du Hoc Cung Con'),
            'desc': T('Giải đáp cho phụ huynh và du học sinh Việt: visa vs tình trạng F-1, I-20, SEVIS, out of status, reinstatement, CPT, OPT, STEM OPT, I-765 khó khăn kinh tế, I-130, I-485 — dẫn nguồn USCIS.',
                      'Answers for Vietnamese students and parents: F-1 visa vs status, I-20, SEVIS, reinstatement, CPT, OPT, STEM OPT, economic hardship I-765, I-130, I-485 — with USCIS sources.'),
            'body': body, 'ld': faq_ld(all_items)}
