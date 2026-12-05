"""Home + About (bilingual). Copy from existing duhoccungcon.com pages."""
from pages_base import *

def home(lang, latest_posts_html, featured_html=""):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    body = f'''<section class="hero"><div class="wrap grid">
<div>{eyebrow(T("Hỗ trợ Du Học Sinh & hồ sơ di trú tại Mỹ", "Student support & immigration filings in the U.S."))}
<h1>{T("Đồng hành hôm nay – Kiến tạo tương lai", "Together today – Building tomorrow")}</h1>
<p class="values">{T("Trung thực · Tận tâm · Chuyên nghiệp", "Integrity · Dedication · Professionalism")}</p>
{geo_p(lang, "lead geo-line")}
<p>{T("Chúng tôi đồng hành cùng du học sinh và gia đình Việt ngay tại Hoa Kỳ: chuẩn bị hồ sơ bảo lãnh thân nhân, xin I-20, chuyển trường SEVIS, khôi phục tình trạng F-1 và các thủ tục USCIS.",
 "We work with Vietnamese students and families right here in the U.S.: family petition preparation, Form I-20 admissions, SEVIS transfers, F-1 reinstatement and other USCIS filings.")}</p>
<div class="btn-row"><a class="btn btn-primary" href="{cta_href(lang)}">{cta_label(lang)}</a>
<a class="btn btn-outline" href="tel:{C["office_tel"]}">{icon("phone")} Office {C["office"]}</a></div>
{trust_strip(lang)}</div>
<figure class="hero-photo">{pick("founder", sizes="(min-width: 900px) 420px, 90vw", eager=True)}
<figcaption><strong>Phuong Nguyen (Sandy) – Founder</strong></figcaption></figure>
</div></section>
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Dịch vụ cốt lõi", "Core services")}</span><h2>{T("Các dịch vụ chúng tôi cung cấp", "Our primary services")}</h2>
<p class="lead">{T("Giải pháp di trú và hỗ trợ giáo dục chuyên nghiệp, minh bạch và cá nhân hóa theo từng trường hợp.", "Professional, transparent, and personalized assistance tailored to every individual case.")}</p></div>
<div class="grid-2" class="is-spaced">
<div class="card"><div class="icon-badge" aria-hidden="true">🏛️</div><h3>{T("Dịch vụ hồ sơ di trú Hoa Kỳ", "U.S. immigration services")}</h3>
{checks([T("Bảo lãnh thân nhân (I-130)", "Family petitions (I-130)"), T("Bảo lãnh vợ/chồng, hôn thê/hôn phu (K-1)", "Spouse / fiancé(e) petitions (K-1)"), T("Hồ sơ thi quốc tịch (N-400)", "Naturalization (N-400)"), T("Hồ sơ chuyển diện (I-485)", "Adjustment of status (I-485)"), T("Hỗ trợ điền hồ sơ DS-260 & hướng dẫn phỏng vấn lãnh sự", "DS-260 form support and consular interview guidance")])}
<a class="btn btn-outline" href="{url("family", lang)}">{T("Bảo lãnh thân nhân →", "Family sponsorship →")}</a></div>
<div class="card"><div class="icon-badge" aria-hidden="true">🎓</div><h3>{T("Hỗ trợ Du Học Sinh tại Mỹ", "Support for international students in the U.S.")}</h3>
{checks([T("Tư vấn chọn trường và xin I-20", "School placement & Form I-20"), T("Chuyển đổi diện sang F-1 tại Mỹ", "Onshore change of status to F-1"), T("Hỗ trợ chuyển trường & SEVIS", "School transfer & SEVIS"), T("Khôi phục tình trạng F-1", "F-1 reinstatement"), T("Giấy phép làm việc cho sinh viên", "Student work permits")])}
<a class="btn btn-outline" href="{url("student", lang)}">{T("Hỗ trợ Du Học Sinh tại Mỹ →", "Student services →")}</a></div>
</div>
<p class="center" class="is-spaced"><a href="{url("services", lang)}">{T("Xem tất cả dịch vụ →", "See all services →")}</a></p>
</div></section>
{featured_html}
<section class="section"><div class="wrap founder">
<div>{pick("group", sizes="(min-width: 900px) 320px, 90vw")}</div>
<div><span class="eyebrow">{T("Người sáng lập", "Founder")}</span><h2>{T("“Du Học Cùng Con” – du học cùng gia đình", "“Du Hoc Cung Con” – study abroad with your children")}</h2>
<p>{T("Du học là một hành trình dài — mở ra chân trời mới và mang lại nhiều trải nghiệm quý giá cho cả gia đình. Chị Phương và đội ngũ đã đồng hành cùng hàng trăm gia đình trong hành trình xin visa du học cùng con.", "Studying abroad is a long journey — one that opens new horizons and brings countless valuable experiences. Ms. Phuong and her team have supported hundreds of families on their study-with-your-child journey.")}</p>
<p>{T("Mỗi hồ sơ đều được chị Phương phân tích, tìm hiểu và đánh giá kỹ lưỡng để đưa ra giải pháp linh hoạt, hiệu quả và phù hợp với nhu cầu của từng gia đình.", "Each case is carefully analyzed, researched, and evaluated by Ms. Phuong to provide the most flexible and effective solutions tailored to every family’s needs.")}</p>
<p class="sig">Phuong Nguyen (Sandy) – Founder</p>
<a class="btn btn-outline" href="{url("about", lang)}">{T("Về chúng tôi →", "About us →")}</a></div>
</div></section>
<section class="section alt"><div class="wrap split rev">
<div class="photo">{pick("office", sizes="(min-width: 900px) 560px, 100vw")}</div>
<div><span class="eyebrow">On campus student services</span><h2>{T("Hỗ trợ sinh viên tại The English Island – Atlanta & Norcross", "Student support at The English Island – Atlanta & Norcross")}</h2>
<p>{T("Du Học Cùng Con là đơn vị ủy quyền hỗ trợ sinh viên Việt Nam của The English Island (Atlanta & Norcross, Georgia).", "Du Hoc Cung Con is the authorized Vietnamese student support partner of The English Island (Atlanta & Norcross, Georgia).")}</p>
{checks([T("Chuyên viên hỗ trợ sinh viên nói tiếng Việt", "Vietnamese-speaking student services specialists"), T("Hỗ trợ visa F-1 & nộp đơn", "F-1 visa & application support"), T("Tuyển sinh & hỗ trợ nhập học", "Student recruitment & admission")])}
<a class="btn btn-outline" href="{url("tei", lang)}">The English Island →</a></div>
</div></section>
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Khách hàng nói gì về chúng tôi", "What our clients say")}</span><h2>{T("Niềm tin của các gia đình và du học sinh Việt tại Hoa Kỳ", "The trust of Vietnamese families and students in the U.S.")}</h2>
<p><a class="fb-score" href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} Facebook <span class="stars">★★★★★</span></a></p></div>
<div class="is-spaced">{reviews_html(lang, 3)}</div>
<p class="center" class="is-spaced"><a class="btn btn-outline" href="{url("reviews", lang)}">{T("Xem thêm đánh giá →", "More reviews →")}</a></p>
</div></section>
<section class="section alt"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Đối tác & tuyển sinh ủy quyền", "Authorized partners")}</span><h2>{T("Đối tác tuyển sinh ủy quyền của hơn 60 cơ sở đào tạo", "Authorized by more than 60 U.S. institutions")}</h2></div>
<div class="logos" class="is-spaced">{"".join(pick(k, sizes="120px") for k in ["logo-tei","logo-troy","logo-wichita","logo-calmu","logo-pagu","logo-whu"])}</div>
<p class="center" class="is-spaced"><a href="{url("partners", lang)}">{T("Xem trường đối tác →", "See partner schools →")}</a></p>
</div></section>
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Tin tức", "News")}</span><h2>{T("Tin tức hỗ trợ du học sinh & di trú Mỹ", "U.S. immigration & student news")}</h2></div>
<div class="posts" class="is-spaced">{latest_posts_html}</div>
<p class="center" class="is-spaced"><a class="btn btn-outline" href="{NEWS_BASE[lang]}">{T("Xem tất cả bài viết →", "All articles →")}</a></p>
</div></section>
''' + cta_band(lang)
    return {
        'title': T('Du Học Cùng Con – Hỗ trợ Du Học Sinh & Hồ sơ Di trú tại Mỹ | PN Immigration & Education Services', 'Du Hoc Cung Con | U.S. Student & Immigration Support – PN Immigration & Education Services'),
        'desc': T('PN Immigration & Education Services (Du Học Cùng Con) hỗ trợ du học sinh và gia đình Việt tại Mỹ: bảo lãnh thân nhân, xin I-20, chuyển trường SEVIS, khôi phục F-1 và hồ sơ USCIS.',
                  'PN Immigration & Education Services (Du Hoc Cung Con) offers U.S.-based international student support, SEVIS transfers, and immigration form preparation from Georgia.'),
        'body': body, 'og': PICKS['founder']}

def about(lang):
    vi = lang == 'vi'; T = (lambda a, b: a if vi else b)
    certs = [('cert-wichita', T('Chứng nhận ủy quyền – Wichita State University', 'Authorization certificate – Wichita State University')),
             ('cert-authrep', T('Chứng nhận đại diện ủy quyền', 'Certificate of Authorized Representation')),
             ('cert-uceda', T('Đại diện ủy quyền – UCEDA International', 'Authorized representative – UCEDA International')),
             ('cert-twc', T('Chứng nhận hoàn thành đào tạo – Texas Workforce Commission', 'Certificate of completion – Texas Workforce Commission'))]
    body = hero(lang, T('Về chúng tôi – Du Học Cùng Con', 'About us – Du Hoc Cung Con'),
                geo_line(lang),
                [(T('Giới thiệu', 'About'), None)])
    body += sec(f'''<div class="split"><div><span class="eyebrow">{T("Tổng quan", "Organization overview")}</span>
<h2>Du Học Cùng Con | PN Immigration & Education Services</h2>
<p>{T("PN Immigration & Education Services LLC — được biết đến với thương hiệu Du Học Cùng Con — là đơn vị chuyên cung cấp dịch vụ hỗ trợ du học sinh quốc tế và hồ sơ di trú trực tiếp tại Hoa Kỳ. Khác với các công ty tư vấn du học truyền thống tại Việt Nam chỉ tập trung vào khâu nộp hồ sơ ban đầu, chúng tôi hiện diện ngay tại Mỹ để đồng hành, hỗ trợ thủ tục học vụ, đời sống và giấy tờ di trú cho sinh viên cùng gia đình trong suốt chặng đường tại Hoa Kỳ.",
 "“Du Học Cùng Con” is the brand name and official website of PN Immigration & Education Services, L.L.C., a U.S.-based company registered in Georgia. We accompany Vietnamese individuals and families in achieving their educational and immigration goals in the United States, supporting clients based in both the U.S. and Vietnam with reliable, transparent, and personalized guidance.")}</p>
<p>{T("Tầm nhìn: “Cùng nhau chúng ta xây dựng tương lai”. Phương châm: Trung thực – Tin cậy – Hiệu quả.", "Our motto: “Together We Build The Future”. Guiding spirit: Honest – Reliable – Efficient.")}</p>
<p class="muted small">{T("Địa chỉ đăng ký kinh doanh (Hoa Kỳ)", "Principal office address (USA)")}: {C["addr1"]}, {C["addr2"]} · Office: <a href="tel:{C["office_tel"]}">{C["office"]}</a></p></div>
<div class="photo">{pick("classroom", sizes="(min-width: 900px) 560px, 100vw")}</div></div>''')
    body += sec(f'''<div class="founder"><div>{pick("founder", sizes="(min-width: 900px) 320px, 90vw")}</div>
<div><span class="eyebrow">{T("Người sáng lập", "Founder")}</span><h2>Sandy – Phương Nguyễn</h2><p class="muted">Founder “Du Học Cùng Con” – Study Abroad With Your Children</p>
<p>{T("Du Học Cùng Con là sự kết hợp giữa di trú và giáo dục. Chị Phương và đội ngũ đã đồng hành cùng hàng trăm gia đình trong hành trình du học cùng con — để phụ huynh theo học chương trình được SEVP chứng nhận và cả gia đình được trải nghiệm văn hóa, hệ thống giáo dục hiện đại của Hoa Kỳ trong thời gian học — luôn đúng mục đích và điều kiện của visa được cấp.",
 "Du Học Cùng Con — the combination of immigration and education abroad. Ms. Phuong and her team have supported hundreds of families on their study-with-your-child journey. Parents study in SEVP-certified programs while the family experiences U.S. culture and its modern education system during the program — always within the purpose and conditions of the visa granted.")}</p>
{checks([T("Giúp bạn chọn trường phù hợp nhất với nhu cầu của gia đình — lựa chọn tốt nhất chưa chắc đã là phù hợp nhất.", "We help you choose the most suitable school for your needs — the best option is not always the most suitable one."),
 T("Hỗ trợ sinh viên xin giấy phép làm việc và số SSN theo diện đủ điều kiện.", "We help eligible students apply for work permits and an SSN.")])}</div></div>''', 'alt')
    body += sec(f'''<div class="center"><span class="eyebrow">{T("Giá trị cốt lõi", "Guiding principles")}</span><h2>{T("Vì sao chọn Du Học Cùng Con?", "Why choose Du Hoc Cung Con?")}</h2></div>
<div class="grid-3" class="is-spaced">
<div class="card"><div class="icon-badge">📍</div><h3>{T("Đồng hành trực tiếp tại Hoa Kỳ", "Direct presence in the U.S.")}</h3><p class="muted">{T("Trụ sở chính tại Atlanta, bang Georgia, đồng hành cùng đương đơn và du học sinh Việt Nam trên khắp 50 bang của nước Mỹ.", "Headquartered in Atlanta, Georgia, supporting applicants and Vietnamese international students across all 50 U.S. states.")}</p></div>
<div class="card"><div class="icon-badge">🎯</div><h3>{T("Không chạy theo số lượng", "Not a numbers game")}</h3><p class="muted">{T("Tập trung vào giải pháp giúp sinh viên khắc phục khó khăn, tiếp tục duy trì visa và hoàn thành mục tiêu học tập, tốt nghiệp tại Mỹ.", "Focused on solutions that help students overcome challenges, maintain their visa status, and complete their studies and graduate in the U.S.")}</p></div>
<div class="card"><div class="icon-badge">🔍</div><h3>{T("Minh bạch, rõ ràng", "Transparent and clear")}</h3><p class="muted">{T("Mọi quy trình đều được trao đổi thẳng thắn, rõ ràng về chi phí cũng như phạm vi thực hiện.", "Clear communication on procedures, realistic timelines, and straightforward fees without hidden costs.")}</p></div>
</div>''')
    body += sec(f'''<div class="center"><span class="eyebrow">{T("Khách hàng nói gì về chúng tôi", "What our clients say")}</span><h2>{T("Đánh giá từ khách hàng của Du Học Cùng Con", "Reviews from Du Hoc Cung Con clients")}</h2>
<p class="lead">{T("Năm đánh giá thật được khách hàng đăng công khai trên trang Facebook của Du Học Cùng Con.", "Five real reviews that clients posted publicly on the Du Hoc Cung Con Facebook page.")}</p>
<p><a class="fb-score" href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} {T("Xem trên Facebook", "See them on Facebook")} <span class="stars" aria-hidden="true">★★★★★</span></a></p></div>
<div class="is-spaced">{reviews_carousel(lang, uid="rv-about")}</div>
<p class="center is-spaced"><a class="btn btn-outline" href="{url("reviews", lang)}">{T("Đọc đầy đủ các đánh giá →", "Read the full reviews →")}</a></p>''', 'alt')
    body += sec(f'''<div class="grid-2">
<div class="card"><div class="icon-badge">🎓</div><h3>{T("Chuyên mục giáo dục – Hỗ trợ Du Học Sinh tại Mỹ", "Academic division – Student support in the U.S.")}</h3>
{checks([T("Tư vấn chọn trường và chương trình học phù hợp với lộ trình cá nhân.", "Consultation on selecting appropriate schools and academic programs."), T("Hỗ trợ nộp hồ sơ nhập học xin I-20 cho chương trình ESL, Đại học và Sau Đại học.", "Assistance with I-20 admissions applications for ESL, undergraduate, and graduate programs."), T("Hỗ trợ chuyển trường và điều phối chuyển hồ sơ SEVIS.", "School transfer and SEVIS coordination for students in the U.S."), T("Hỗ trợ hồ sơ khôi phục tình trạng F-1.", "F-1 student status reinstatement support."), T("Hướng dẫn giấy phép làm việc dành cho sinh viên F-1, gồm CPT, OPT và giấy phép khi hoàn cảnh tài chính thay đổi.", "Guidance on F-1 student work authorization, including CPT, OPT, and off-campus work permits when financial circumstances change.")])}
<a href="{url("student", lang)}">{T("Tìm hiểu hỗ trợ Du Học Sinh tại Mỹ →", "Explore student services →")}</a></div>
<div class="card"><div class="icon-badge">🏛️</div><h3>{T("Chuyên mục di trú – Dịch vụ hồ sơ di trú", "Immigration division – Filing services")}</h3>
{checks([T("Chuẩn bị hồ sơ bảo lãnh diện gia đình: vợ/chồng, cha mẹ, con cái, anh chị em.", "Family-based petition preparation: spouses, parents, children, siblings."), T("Chuẩn bị hồ sơ chuyển diện định cư (I-485) tại Hoa Kỳ.", "Adjustment of status (Form I-485) preparation within the U.S."), T("Chuẩn bị hồ sơ nhập quốc tịch Hoa Kỳ (N-400).", "Naturalization (Form N-400) preparation."), T("Gia hạn I-94, giấy phép tái nhập cảnh (I-131), nộp bổ sung bằng chứng (RFE).", "Extension of stay (I-94), re-entry permits (I-131), and RFE responses."), T("Hỗ trợ điền hồ sơ DS-260 & hướng dẫn phỏng vấn lãnh sự.", "DS-260 form support and consular interview guidance.")])}
<a href="{url("family", lang)}">{T("Tìm hiểu bảo lãnh thân nhân →", "Explore family sponsorship →")}</a></div>
</div>''')
    body += sec(f'''<div class="center"><span class="eyebrow">{T("Đối tác & tuyển sinh ủy quyền", "Authorized agent & partners")}</span><h2>{T("Chứng nhận & ủy quyền", "Certificates & authorizations")}</h2>
<p class="lead">{T("Chúng tôi được ghi nhận và là đối tác tuyển sinh ủy quyền của hơn 60 cơ sở đào tạo, trường ngoại ngữ, cao đẳng, đại học trên khắp nước Mỹ.", "PN is proudly authorized by more than 60 U.S. educational institutions to recruit and support international students.")}</p></div>
<div class="certs" class="is-spaced">{"".join(f'<figure>{pick(k, sizes="(min-width: 900px) 260px, 45vw", alt=c)}<figcaption>{e(c)}</figcaption></figure>' for k, c in certs)}</div>
<p class="center" class="is-spaced"><a href="{url("partners", lang)}">{T("Xem trường đối tác →", "See partner schools →")}</a></p>''', 'alt')
    body += sec(f'''<div class="split"><div><span class="eyebrow">{T("Đối tác tại Việt Nam", "Our partner in Vietnam")}</span><h2>Sophia Law Firm (SLF)</h2>
<p>{T("Sophia Law Firm (SLF) Việt Nam là công ty luật trẻ có trụ sở tại TP. Hồ Chí Minh, chuyên cung cấp các dịch vụ tư vấn pháp luật trong các lĩnh vực Kinh doanh – Đầu tư, Dân sự, Lao động, Hôn nhân Gia đình và Tố tụng.", "Sophia Law Firm (SLF) is a young law firm in Ho Chi Minh City, specializing in legal consulting in Business – Investment, Civil, Labor, Marriage and Family, and Litigation.")}</p>
<p class="notice blue">{T("Sophia Lawfirm là công ty luật tại Việt Nam, không phải là công ty luật tại Hoa Kỳ và không cung cấp bất kỳ ý kiến, tư vấn hoặc hướng dẫn pháp lý nào liên quan đến pháp luật Hoa Kỳ.", "Sophia Lawfirm is not a law firm in the United States and does not provide any legal opinions, advice, or guidance regarding United States law.")}</p>
<p class="small muted">{T("Văn phòng liên hệ tại Việt Nam", "VN partner office")}: {C["vn_office"]}</p></div>
<div class="partner-logo">{pick("logo-sophia", sizes="320px")}</div></div>''')
    body += sec(f'<h2>{T("Thông báo pháp lý", "Legal disclaimer")}</h2><p class="disclaimer">{DISCLAIMER[lang]}</p><h3>{T("Cam kết tuân thủ", "Compliance commitment")}</h3><p class="disclaimer compliance">{COMPLIANCE[lang]}</p>', 'alt', narrow=True)
    body += cta_band(lang)
    return {'title': T('Giới thiệu Du Học Cùng Con | PN Immigration & Education Services tại Mỹ', 'About Du Hoc Cung Con | PN Immigration & Education Services in the US'),
            'desc': T('Du Học Cùng Con | PN Immigration & Education Services hỗ trợ du học sinh tại Mỹ và chuẩn bị hồ sơ di trú, đồng hành cùng gia đình Việt tận tâm, minh bạch.', 'Du Hoc Cung Con | PN Immigration & Education Services provides dedicated U.S.-based international student support and immigration form preparation.'),
            'body': body, 'og': PICKS['founder']}
