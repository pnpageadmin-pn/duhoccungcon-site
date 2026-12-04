"""Home + About (bilingual). Copy from existing duhoccungcon.com pages."""
from pages_base import *

def home(lang, latest_posts_html):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    body = f'''<section class="hero"><div class="wrap grid">
<div><span class="eyebrow">{T("Di trú – Du học Mỹ", "Immigration – Education")}</span>
<h1>{T("Đồng hành hôm nay – Kiến tạo tương lai", "Together today – Building tomorrow")}</h1>
<p class="values">{T("Trung thực · Tận tâm · Chuyên nghiệp", "Integrity · Dedication · Professionalism")}</p>
<p class="lead">{T("Du Học Cùng Con (PN Immigration & Education Services LLC) hỗ trợ du học sinh và gia đình Việt ngay tại Hoa Kỳ: chuẩn bị hồ sơ bảo lãnh thân nhân, xin I-20, chuyển trường SEVIS, khôi phục tình trạng F-1 và các thủ tục USCIS.",
 "Du Hoc Cung Con (PN Immigration & Education Services LLC) supports Vietnamese students and families right here in the U.S.: family petition preparation, Form I-20 admissions, SEVIS transfers, F-1 reinstatement and other USCIS filings.")}</p>
<div class="btn-row"><a class="btn btn-primary" href="{url("contact", lang)}#tu-van">{T("Đăng ký tư vấn miễn phí", "Book a free consultation")}</a>
<a class="btn btn-outline" href="tel:{C["hotline_tel"]}">{icon("phone")} {C["hotline"]}</a></div>
{trust_strip(lang)}</div>
<figure class="hero-photo">{pick("founder", sizes="(min-width: 900px) 420px, 90vw", eager=True)}
<figcaption><strong>Sandy – Phương Nguyễn</strong>Founder “Du Học Cùng Con”</figcaption></figure>
</div></section>
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Dịch vụ cốt lõi", "Core services")}</span><h2>{T("Các dịch vụ chúng tôi cung cấp", "Our primary services")}</h2>
<p class="lead">{T("Giải pháp di trú và hỗ trợ giáo dục chuyên nghiệp, minh bạch và cá nhân hóa theo từng trường hợp.", "Professional, transparent, and personalized assistance tailored to every individual case.")}</p></div>
<div class="grid-2" style="margin-top:28px">
<div class="card"><div class="icon-badge" aria-hidden="true">🏛️</div><h3>{T("Dịch vụ hồ sơ di trú Hoa Kỳ", "U.S. immigration services")}</h3>
{checks([T("Bảo lãnh thân nhân (I-130)", "Family petitions (I-130)"), T("Bảo lãnh vợ/chồng, hôn thê/hôn phu (K-1)", "Spouse / fiancé(e) petitions (K-1)"), T("Hồ sơ thi quốc tịch (N-400)", "Naturalization (N-400)"), T("Hồ sơ chuyển diện (I-485)", "Adjustment of status (I-485)"), T("Gia hạn I-94, giấy phép tái nhập cảnh, RFE…", "I-94 extension, re-entry permits, RFE responses…")])}
<a class="btn btn-outline" href="{url("family", lang)}">{T("Bảo lãnh thân nhân →", "Family sponsorship →")}</a></div>
<div class="card"><div class="icon-badge" aria-hidden="true">🎓</div><h3>{T("Visa & dịch vụ du học sinh", "Visa & student services")}</h3>
{checks([T("Tư vấn chọn trường và xin I-20", "School placement & Form I-20"), T("Chuyển đổi diện sang F-1 tại Mỹ", "Onshore change of status to F-1"), T("Hỗ trợ chuyển trường & SEVIS", "School transfer & SEVIS"), T("Khôi phục tình trạng F-1", "F-1 reinstatement"), T("Giấy phép làm việc cho sinh viên", "Student work permits")])}
<a class="btn btn-outline" href="{url("student", lang)}">{T("Hỗ trợ du học sinh →", "Student support →")}</a></div>
</div>
<p class="center" style="margin-top:20px"><a href="{url("services", lang)}">{T("Xem tất cả dịch vụ →", "See all services →")}</a></p>
</div></section>
<section class="section alt"><div class="wrap">
<div class="center"><span class="eyebrow">✅ Proven record of USCIS approvals</span><h2>{T("Kết quả thực tế", "Real results")}</h2></div>
<div class="proof" style="margin-top:24px">
<div class="card"><h3>{T("Chuyển đổi J-1 sang F-1", "J-1 to F-1 change of status")}</h3><p class="muted">{T("Du học sinh nhận thư chấp thuận cho hồ sơ chuyển đổi từ J-1 sang F-1 chỉ trong khoảng 1 tháng.", "A student received approval for a J-1 to F-1 change of status application in just over one month.")}</p></div>
<div class="card"><h3>{T("F-1 Reinstatement được chấp thuận", "F-1 reinstatement approved")}</h3><p class="muted">{T("Chấp thuận thực tế từ USCIS (Form I-797) giúp sinh viên khôi phục lại tình trạng F-1 hợp pháp sau khi bị chấm dứt SEVIS.", "Actual client approval notice from USCIS (Form I-797) resolving out-of-status and SEVIS termination issues.")}</p></div>
<div class="card"><h3>{T("Hồ sơ thẻ xanh diện kết hôn", "Marriage-based green card")}</h3><p class="muted">{T("Hồ sơ thẻ xanh diện kết hôn của sinh viên được xét duyệt nhanh chóng.", "Student marriage-based immigration cases approved quickly.")}</p></div>
</div>
<div class="split" style="margin-top:40px">
<div class="photo">{pick("approval-rfe", sizes="(min-width: 900px) 560px, 100vw")}</div>
<div><span class="eyebrow">{T("Vì sao chọn chúng tôi", "Why choose us")}</span><h2>{T("Chúng tôi xây dựng niềm tin bằng sự tận tâm", "We build trust through dedication")}</h2>
<p>{T("Với nhiều năm kinh nghiệm thực tiễn trong lĩnh vực Giáo dục và Di trú Hoa Kỳ, chúng tôi mang đến những giải pháp phù hợp với nhu cầu và mục tiêu riêng của từng khách hàng.", "With years of hands-on experience in U.S. education and immigration, we provide tailored solutions that align with each client's unique needs and goals.")}</p>
{checks([T("<strong>Chuyên môn thực tiễn:</strong> am hiểu các quy định về di trú và hệ thống giáo dục Hoa Kỳ.", "<strong>Practical expertise:</strong> thorough knowledge of U.S. immigration and academic regulations."),
 T("<strong>Giải pháp riêng:</strong> đánh giá kỹ từng hồ sơ theo hoàn cảnh thực tế.", "<strong>Tailored solutions:</strong> in-depth assessment of each case."),
 T("<strong>Trách nhiệm & minh bạch:</strong> lộ trình rõ ràng, thời gian xử lý trung thực, bảo mật dữ liệu.", "<strong>Accountability & transparency:</strong> clear milestones, honest timelines, data confidentiality."),
 T("<strong>Đồng hành dài lâu:</strong> từ bước tư vấn ban đầu cho đến khi hoàn tất hồ sơ.", "<strong>Long-term dedication:</strong> from initial consultation through case completion.")])}
</div></div></div></section>
<section class="section"><div class="wrap founder">
<div>{pick("group", sizes="(min-width: 900px) 320px, 90vw")}</div>
<div><span class="eyebrow">{T("Người sáng lập", "Founder")}</span><h2>{T("“Du Học Cùng Con” – du học cùng gia đình", "“Du Hoc Cung Con” – study abroad with your children")}</h2>
<p>{T("Du học là một hành trình dài — mở ra chân trời mới và mang lại nhiều trải nghiệm quý giá cho cả gia đình. Chị Phương và đội ngũ đã đồng hành cùng hàng trăm gia đình trong hành trình xin visa du học cùng con.", "Studying abroad is a long journey — one that opens new horizons and brings countless valuable experiences. Ms. Phuong and her team have supported hundreds of families in obtaining student visas together.")}</p>
<p>{T("Mỗi hồ sơ đều được chị Phương phân tích, tìm hiểu và đánh giá kỹ lưỡng để đưa ra giải pháp linh hoạt, hiệu quả và phù hợp với nhu cầu của từng gia đình.", "Each case is carefully analyzed, researched, and evaluated by Ms. Phuong to provide the most flexible and effective solutions tailored to every family’s needs.")}</p>
<p class="sig">Sandy – Phương Nguyễn</p><p class="muted small">Founder, PN Immigration & Education Services LLC</p>
<a class="btn btn-outline" href="{url("about", lang)}">{T("Về chúng tôi →", "About us →")}</a></div>
</div></section>
<section class="section alt"><div class="wrap split rev">
<div class="photo">{pick("office", sizes="(min-width: 900px) 560px, 100vw")}</div>
<div><span class="eyebrow">On campus student services</span><h2>{T("Hỗ trợ sinh viên tại trường The English Island – Norcross", "On-campus support at The English Island – Norcross")}</h2>
<p>{T("Là đơn vị phụ trách tuyển sinh và hỗ trợ sinh viên tại cơ sở Norcross, Georgia của The English Island, chúng tôi có mặt trực tiếp để hỗ trợ du học sinh Việt Nam.", "As the admissions and student services partner for The English Island’s Norcross, Georgia campus, we are on site to support Vietnamese students in person.")}</p>
{checks([T("Chuyên viên hỗ trợ sinh viên nói tiếng Việt", "Vietnamese-speaking student services specialists"), T("Hỗ trợ visa F-1 & nộp đơn", "F-1 visa & application support"), T("Tuyển sinh & hỗ trợ nhập học", "Student recruitment & admission")])}
<a class="btn btn-outline" href="{url("tei", lang)}">The English Island →</a></div>
</div></section>
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Khách hàng nói gì về chúng tôi", "What our clients say")}</span><h2>{T("Niềm tin của các gia đình và du học sinh Việt tại Hoa Kỳ", "The trust of Vietnamese families and students in the U.S.")}</h2>
<p><a class="fb-score" href="{C["fb"]}" target="_blank" rel="noopener">{icon("fb")} 100% Recommend <span class="stars">★★★★★</span></a></p></div>
<div style="margin-top:24px">{reviews_html(lang, 3)}</div>
<p class="center" style="margin-top:24px"><a class="btn btn-outline" href="{url("reviews", lang)}">{T("Xem thêm đánh giá →", "More reviews →")}</a></p>
</div></section>
<section class="section alt"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Đối tác & tuyển sinh ủy quyền", "Authorized partners")}</span><h2>{T("Đối tác tuyển sinh ủy quyền của hơn 60 cơ sở đào tạo", "Authorized by more than 60 U.S. institutions")}</h2></div>
<div class="logos" style="margin-top:24px">{"".join(pick(k, sizes="120px") for k in ["logo-tei","logo-troy","logo-wichita","logo-calmu","logo-pagu","logo-whu"])}</div>
<p class="center" style="margin-top:20px"><a href="{url("partners", lang)}">{T("Xem trường đối tác →", "See partner schools →")}</a></p>
</div></section>
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">{T("Tin tức", "News")}</span><h2>{T("Tin tức du học & di trú Mỹ", "U.S. immigration & student news")}</h2></div>
<div class="posts" style="margin-top:24px">{latest_posts_html}</div>
<p class="center" style="margin-top:24px"><a class="btn btn-outline" href="{NEWS_BASE[lang]}">{T("Xem tất cả bài viết →", "All articles →")}</a></p>
</div></section>
''' + cta_band(lang)
    return {
        'title': T('Du Học Cùng Con – Hỗ trợ Du học & Di trú Mỹ | PN Immigration & Education Services', 'Du Hoc Cung Con | U.S. Student & Immigration Support – PN Immigration & Education Services'),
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
                T('Du Học Cùng Con – PN Immigration & Education Services LLC · Đồng hành hôm nay – Kiến tạo tương lai', 'Du Học Cùng Con – PN Immigration & Education Services LLC · Together We Build The Future'),
                [(T('Giới thiệu', 'About'), None)])
    body += sec(f'''<div class="split"><div><span class="eyebrow">{T("Tổng quan", "Organization overview")}</span>
<h2>PN Immigration & Education Services</h2>
<p>{T("PN Immigration & Education Services LLC — được biết đến với thương hiệu Du Học Cùng Con — là đơn vị chuyên cung cấp dịch vụ hỗ trợ du học sinh quốc tế và hồ sơ di trú trực tiếp tại Hoa Kỳ. Khác với các công ty tư vấn du học truyền thống tại Việt Nam chỉ tập trung vào khâu nộp hồ sơ ban đầu, chúng tôi hiện diện ngay tại Mỹ để đồng hành, hỗ trợ thủ tục học vụ, đời sống và giấy tờ di trú cho sinh viên cùng gia đình trong suốt chặng đường tại Hoa Kỳ.",
 "“Du Học Cùng Con” is the brand name and official website of PN Immigration & Education Services, L.L.C., a U.S.-based company registered in Georgia. We accompany Vietnamese individuals and families in achieving their educational and immigration goals in the United States, supporting clients based in both the U.S. and Vietnam with reliable, transparent, and personalized guidance.")}</p>
<p>{T("Tầm nhìn: “Cùng nhau chúng ta xây dựng tương lai”. Phương châm: Trung thực – Tin cậy – Hiệu quả.", "Our motto: “Together We Build The Future”. Guiding spirit: Honest – Reliable – Efficient.")}</p>
<p class="muted small">{T("Địa chỉ đăng ký kinh doanh (Hoa Kỳ)", "Principal office address (USA)")}: {C["addr1"]}, {C["addr2"]} · Hotline: <a href="tel:{C["hotline_tel"]}">{C["hotline"]}</a></p></div>
<div class="photo">{pick("classroom", sizes="(min-width: 900px) 560px, 100vw")}</div></div>''')
    body += sec(f'''<div class="founder"><div>{pick("founder", sizes="(min-width: 900px) 320px, 90vw")}</div>
<div><span class="eyebrow">{T("Người sáng lập", "Founder")}</span><h2>Sandy – Phương Nguyễn</h2><p class="muted">Founder “Du Học Cùng Con” – Study Abroad With Your Children</p>
<p>{T("Du Học Cùng Con là sự kết hợp giữa di trú và giáo dục. Chị Phương và đội ngũ đã đồng hành cùng hàng trăm gia đình xin visa du học cùng con — để các gia đình có cơ hội sinh sống, hòa nhập và trải nghiệm văn hóa, hệ thống giáo dục hiện đại của Hoa Kỳ, nơi con trẻ luôn được ưu tiên hàng đầu.",
 "Du Học Cùng Con — the combination of immigration and education abroad. Ms. Phuong and her team have supported hundreds of families in obtaining student visas together. These families have the opportunity to live, integrate, and experience the modern culture and education system of the United States, where children are always the top priority.")}</p>
{checks([T("Giúp bạn chọn trường phù hợp nhất với nhu cầu của gia đình — lựa chọn tốt nhất chưa chắc đã là phù hợp nhất.", "We help you choose the most suitable school for your needs — the best option is not always the most suitable one."),
 T("Hỗ trợ sinh viên xin giấy phép làm việc và số SSN theo diện đủ điều kiện.", "We help eligible students apply for work permits and an SSN."),
 T("Hướng dẫn chỗ ở và ổn định cuộc sống khi mới đến Mỹ.", "We support and guide with housing and settlement.")])}</div></div>''', 'alt')
    body += sec(f'''<div class="center"><span class="eyebrow">{T("Giá trị cốt lõi", "Guiding principles")}</span><h2>{T("Vì sao chọn Du Học Cùng Con?", "Why choose Du Hoc Cung Con?")}</h2></div>
<div class="grid-3" style="margin-top:24px">
<div class="card"><div class="icon-badge">📍</div><h3>{T("Đồng hành trực tiếp tại Hoa Kỳ", "Direct presence in the U.S.")}</h3><p class="muted">{T("Trụ sở chính tại Atlanta và văn phòng hỗ trợ sinh viên tại Norcross, Georgia — luôn có mặt kịp thời để giải quyết các vấn đề thực tế của du học sinh.", "Headquartered in Atlanta with a student support office in Norcross, Georgia — on hand to solve the real issues students face.")}</p></div>
<div class="card"><div class="icon-badge">🎯</div><h3>{T("Không chạy theo số lượng", "Not a numbers game")}</h3><p class="muted">{T("Tập trung vào giải pháp duy trì tình trạng F-1 hợp pháp, chuyển trường SEVIS và lộ trình phù hợp cho từng cá nhân.", "We focus on maintaining lawful F-1 status, SEVIS transfers and the right pathway for each individual.")}</p></div>
<div class="card"><div class="icon-badge">🔍</div><h3>{T("Minh bạch, rõ ràng", "Transparent and clear")}</h3><p class="muted">{T("Mọi quy trình đều được trao đổi thẳng thắn, rõ ràng về chi phí cũng như phạm vi thực hiện.", "Clear communication on procedures, realistic timelines, and straightforward fees without hidden costs.")}</p></div>
</div>''')
    body += sec(f'''<div class="grid-2">
<div class="card"><div class="icon-badge">🎓</div><h3>{T("Chuyên mục giáo dục – Dịch vụ du học sinh", "Academic division – Education services")}</h3>
{checks([T("Tư vấn chọn trường và chương trình học phù hợp với lộ trình cá nhân.", "Consultation on selecting appropriate schools and academic programs."), T("Hỗ trợ nộp hồ sơ nhập học xin I-20 cho chương trình ESL, Đại học và Sau Đại học.", "Assistance with I-20 admissions applications for ESL, undergraduate, and graduate programs."), T("Hỗ trợ chuyển trường và điều phối chuyển hồ sơ SEVIS.", "School transfer and SEVIS coordination for students in the U.S."), T("Hỗ trợ hồ sơ khôi phục tình trạng F-1.", "F-1 student status reinstatement support."), T("Hướng dẫn giấy phép làm việc cho sinh viên (CPT, OPT, khó khăn tài chính nghiêm trọng).", "Guidance on student work authorization (CPT, OPT, severe economic hardship).")])}
<a href="{url("student", lang)}">{T("Tìm hiểu dịch vụ du học →", "Explore education services →")}</a></div>
<div class="card"><div class="icon-badge">🏛️</div><h3>{T("Chuyên mục di trú – Dịch vụ hồ sơ di trú", "Immigration division – Filing services")}</h3>
{checks([T("Chuẩn bị hồ sơ bảo lãnh diện gia đình: vợ/chồng, cha mẹ, con cái, anh chị em.", "Family-based petition preparation: spouses, parents, children, siblings."), T("Chuẩn bị hồ sơ chuyển diện định cư (I-485) tại Hoa Kỳ.", "Adjustment of status (Form I-485) preparation within the U.S."), T("Chuẩn bị hồ sơ nhập quốc tịch Hoa Kỳ (N-400).", "Naturalization (Form N-400) preparation."), T("Gia hạn I-94, giấy phép tái nhập cảnh (I-131), nộp bổ sung bằng chứng (RFE).", "Extension of stay (I-94), re-entry permits (I-131), and RFE responses.")])}
<a href="{url("family", lang)}">{T("Tìm hiểu dịch vụ di trú →", "Explore immigration services →")}</a></div>
</div>''', 'alt')
    body += sec(f'''<div class="center"><span class="eyebrow">{T("Đối tác & tuyển sinh ủy quyền", "Authorized agent & partners")}</span><h2>{T("Chứng nhận & ủy quyền", "Certificates & authorizations")}</h2>
<p class="lead">{T("Chúng tôi được ghi nhận và là đối tác tuyển sinh ủy quyền của hơn 60 cơ sở đào tạo, trường ngoại ngữ, cao đẳng, đại học trên khắp nước Mỹ.", "PN is proudly authorized by more than 60 U.S. educational institutions to recruit and support international students.")}</p></div>
<div class="certs" style="margin-top:24px">{"".join(f'<figure>{pick(k, sizes="(min-width: 900px) 260px, 45vw", alt=c)}<figcaption>{e(c)}</figcaption></figure>' for k, c in certs)}</div>
<p class="center" style="margin-top:20px"><a href="{url("partners", lang)}">{T("Xem trường đối tác →", "See partner schools →")}</a></p>''')
    body += sec(f'''<div class="split"><div><span class="eyebrow">{T("Đối tác tại Việt Nam", "Our partner in Vietnam")}</span><h2>Sophia Law Firm (SLF)</h2>
<p>{T("Sophia Law Firm (SLF) Việt Nam là công ty luật trẻ có trụ sở tại TP. Hồ Chí Minh, chuyên cung cấp các dịch vụ tư vấn pháp luật trong các lĩnh vực Kinh doanh – Đầu tư, Dân sự, Lao động, Hôn nhân Gia đình và Tố tụng.", "Sophia Law Firm (SLF) is a young law firm in Ho Chi Minh City, specializing in legal consulting in Business – Investment, Civil, Labor, Marriage and Family, and Litigation.")}</p>
<p class="notice blue">{T("Sophia Lawfirm là công ty luật tại Việt Nam, không phải là công ty luật tại Hoa Kỳ và không cung cấp bất kỳ ý kiến, tư vấn hoặc hướng dẫn pháp lý nào liên quan đến pháp luật Hoa Kỳ.", "Sophia Lawfirm is not a law firm in the United States and does not provide any legal opinions, advice, or guidance regarding United States law.")}</p>
<p class="small muted">{T("Văn phòng liên hệ tại Việt Nam", "VN partner office")}: {C["vn_office"]}</p></div>
<div style="max-width:320px;margin:0 auto">{pick("logo-sophia", sizes="320px")}</div></div>''', 'alt')
    body += sec(f'<h2>{T("Thông báo pháp lý", "Legal disclaimer")}</h2><p>{DISCLAIMER[lang]}</p><p class="muted small">{T("Dịch vụ của chúng tôi giới hạn ở hỗ trợ hành chính như điền biểu mẫu theo thông tin khách hàng cung cấp, dịch thuật và hướng dẫn chung về thủ tục dựa trên thông tin công khai. Khách hàng chịu trách nhiệm về tính chính xác và trung thực của thông tin cung cấp. Khi cần tư vấn pháp lý, chúng tôi khuyến nghị khách hàng tham khảo ý kiến luật sư di trú có giấy phép.", "Our services are limited to administrative support, such as completing forms based on information provided by clients, translation, and general guidance on procedures based on publicly available information. Clients are solely responsible for the accuracy and truthfulness of all information provided. We recommend that clients consult a licensed immigration attorney when legal advice is required.")}</p>', narrow=True)
    body += cta_band(lang)
    return {'title': T('Giới thiệu Du Học Cùng Con | PN Immigration & Education Services tại Mỹ', 'About Du Hoc Cung Con | PN Immigration & Education Services in the US'),
            'desc': T('PN Immigration & Education Services (Du Học Cùng Con) chuyên hỗ trợ du học sinh và dịch vụ di trú trực tiếp tại Mỹ, đồng hành cùng gia đình Việt tận tâm, minh bạch.', 'PN Immigration & Education Services LLC (Du Hoc Cung Con) provides dedicated U.S.-based international student support and immigration form preparation.'),
            'body': body, 'og': PICKS['founder']}
