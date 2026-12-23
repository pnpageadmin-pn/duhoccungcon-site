"""Rewritten family-sponsorship service pages (R3-2), Vietnamese and English."""
from pages_base import *

FEE_URL = 'https://www.uscis.gov/forms/filing-fees'
I130_URL = 'https://www.uscis.gov/i-130'
I485_URL = 'https://www.uscis.gov/i-485'
N400_URL = 'https://www.uscis.gov/n-400'
I539_URL = 'https://www.uscis.gov/i-539'
I94_CBP = 'https://i94.cbp.dhs.gov/'
TIMES_URL = 'https://egov.uscis.gov/processing-times/'
BULLETIN_URL = 'https://travel.state.gov/content/travel/en/legal/visa-law0/visa-bulletin.html'


def fee_note(lang):
    T = (lambda a, b: a if lang == 'vi' else b)
    return (
        f'<p class="fee-note">{T("Lệ phí nộp đơn do USCIS quy định (một số bước còn lệ phí của Bộ Ngoại giao Hoa Kỳ) và có thể thay đổi. Chúng tôi không công bố mức phí cố định trên trang này. Xem biểu phí hiện hành trên trang lệ phí của USCIS:", "Filing fees are set by USCIS (and, for some steps, the U.S. Department of State) and can change. We do not publish a fixed fee amount on this page. See the current fee schedule on the USCIS filing-fees page:")} '
        f'<a href="{FEE_URL}" target="_blank" rel="noopener">uscis.gov/forms/filing-fees</a>. '
        f'{T("Thời gian xét duyệt cũng thay đổi theo diện hồ sơ và nơi nộp; tra cứu tại", "Processing times also vary by category and filing location; check")} '
        f'<a href="{TIMES_URL}" target="_blank" rel="noopener">egov.uscis.gov/processing-times</a>.</p>'
    )


def art_href(lang, vi_slug, en_slug):
    return NEWS_BASE[lang] + (vi_slug if lang == 'vi' else en_slug) + '/'


def related_services(lang, pids):
    T = (lambda a, b: a if lang == 'vi' else b)
    labels = {
        'family': T('Tổng quan bảo lãnh thân nhân', 'Family sponsorship overview'),
        'i130': T('Đơn I-130 (Bảo lãnh người thân)', 'Petition for Alien Relative (I-130)'),
        'n400': T('Thi quốc tịch (N-400)', 'Naturalization (N-400)'),
        'i94': T('Gia hạn I-94', 'I-94 extension'),
        'translation': T('Dịch thuật giấy tờ', 'Document translation'),
        'contact': cta_label(lang),
    }
    items = ''.join(f'<li><a href="{url(pid, lang)}">{e(labels[pid])}</a></li>' for pid in pids)
    return f'<div class="related"><h2>{T("Dịch vụ liên quan", "Related services")}</h2><ul>{items}</ul></div>'


def case_studies(lang):
    T = (lambda a, b: a if lang == 'vi' else b)
    items = [
        (T('Hồ sơ thẻ xanh diện kết hôn được chấp thuận sau RFE',
           'Marriage green card approved after an RFE'),
         'ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1',
         'marriage-green-card-rfe-approved-age-gap-f1-out-of-status'),
        (T('Từ yêu cầu xét duyệt khẩn đến thẻ xanh được chấp thuận',
           'From an expedite request to green card approval'),
         'tu-yeu-cau-xet-duyet-khan-den-the-xanh-duoc-chap-thuan',
         'from-uscis-expedite-request-to-green-card-approval'),
        (T('Visa Bulletin tháng 03/2026', 'Visa Bulletin — March 2026'),
         'visa-bulletin-thang-03-2026', 'visa-bulletin-march-2026'),
        (T('Chính phủ đóng cửa và hồ sơ bảo lãnh thân nhân',
           'Government shutdown and family-based petitions'),
         'chinh-phu-dong-cua-anh-huong-ho-so-bao-lanh-than-nhan',
         'government-shutdown-impact-on-family-based-petitions'),
    ]
    lis = ''.join(f'<li><a href="{art_href(lang, vi, en)}">{e(title)}</a></li>' for title, vi, en in items)
    return f'<div class="related"><h2>{T("Câu chuyện và bài viết liên quan", "Related case studies and articles")}</h2><ul>{lis}</ul></div>'


_MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
_MONTHS_FULL = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def vb_date(code, lang):
    """'22JAN21' -> 22/01/2021 (vi) / Jan 22, 2021 (en); 'C' -> Hiện hành/Current; 'U' -> Chưa cấp số/Unavailable."""
    import re as _re
    c = (code or '').strip().upper()
    if c == 'C':
        return 'Hiện hành (C)' if lang == 'vi' else 'Current (C)'
    if c == 'U':
        return 'Chưa cấp số (U)' if lang == 'vi' else 'Unavailable (U)'
    m = _re.fullmatch(r'(\d{2})([A-Z]{3})(\d{2})', c)
    if not m:
        raise ValueError(f'Bad Visa Bulletin date: {code!r}')
    d, mon, y = int(m.group(1)), [x.upper() for x in _MONTHS].index(m.group(2)) + 1, 2000 + int(m.group(3))
    return f'{d:02d}/{mon:02d}/{y}' if lang == 'vi' else f'{_MONTHS[mon - 1]} {d}, {y}'


def load_bulletin():
    import json as _json
    return _json.load(open(ROOT / 'src/content/visa-bulletin.json'))


def family_categories(lang):
    T = (lambda a, b: a if lang == 'vi' else b)
    rows = [
        ('IR', T('Thân nhân trực hệ (Immediate Relatives)', 'Immediate relatives (IR)'), T('Công dân Hoa Kỳ', 'U.S. citizen'),
         T('Vợ/chồng; con dưới 21 tuổi chưa kết hôn; cha mẹ (người bảo lãnh từ 21 tuổi trở lên). Không phải chờ lịch Visa Bulletin.',
           'Spouse; unmarried child under 21; parent (petitioner age 21 or older). No Visa Bulletin wait.')),
        ('F1', T('Diện ưu tiên thứ nhất', 'First preference'), T('Công dân Hoa Kỳ', 'U.S. citizen'),
         T('Con độc thân từ 21 tuổi trở lên.', 'Unmarried sons and daughters age 21 or older.')),
        ('F2A', T('Diện ưu tiên thứ hai (A)', 'Second preference (A)'), T('Thường trú nhân', 'Permanent resident'),
         T('Vợ/chồng và con dưới 21 tuổi chưa kết hôn.', 'Spouse and unmarried children under 21.')),
        ('F2B', T('Diện ưu tiên thứ hai (B)', 'Second preference (B)'), T('Thường trú nhân', 'Permanent resident'),
         T('Con độc thân từ 21 tuổi trở lên.', 'Unmarried sons and daughters age 21 or older.')),
        ('F3', T('Diện ưu tiên thứ ba', 'Third preference'), T('Công dân Hoa Kỳ', 'U.S. citizen'),
         T('Con đã kết hôn.', 'Married sons and daughters.')),
        ('F4', T('Diện ưu tiên thứ tư', 'Fourth preference'), T('Công dân Hoa Kỳ (từ 21 tuổi)', 'U.S. citizen (age 21 or older)'),
         T('Anh chị em ruột.', 'Brothers and sisters.')),
    ]
    body = ''.join(f'<tr><th scope="row">{code}</th><td>{e(name)}</td><td>{e(pet)}</td><td>{e(ben)}</td></tr>' for code, name, pet, ben in rows)
    return f'''<h2 id="cac-dien-bao-lanh">{T('Các diện bảo lãnh gia đình', 'Family-based sponsorship categories')}</h2>
<p>{T('Hồ sơ bảo lãnh gia đình được chia theo mối quan hệ và tình trạng của người bảo lãnh. Thân nhân trực hệ (IR) của công dân Mỹ không phải chờ số visa; các diện ưu tiên F1, F2A, F2B, F3 và F4 phải chờ đến lượt theo ngày ưu tiên trên Visa Bulletin của Bộ Ngoại giao Hoa Kỳ.',
      'Family petitions are grouped by relationship and by the petitioner’s status. Immediate relatives (IR) of U.S. citizens do not wait for a visa number; the F1, F2A, F2B, F3 and F4 preference categories wait their turn by priority date in the U.S. Department of State Visa Bulletin.')}</p>
<div class="vb-wrap"><table class="vb-table">
<thead><tr><th scope="col">{T('Diện', 'Category')}</th><th scope="col">{T('Tên diện', 'Name')}</th><th scope="col">{T('Người bảo lãnh', 'Petitioner')}</th><th scope="col">{T('Người được bảo lãnh', 'Beneficiary')}</th></tr></thead>
<tbody>{body}</tbody></table></div>
<p class="vb-note">{T('Thông tin mang tính tham khảo; điều kiện từng trường hợp theo hướng dẫn chính thức của USCIS và Bộ Ngoại giao Hoa Kỳ.', 'For reference only; eligibility in each case follows official USCIS and Department of State guidance.')}
 <a href="{BULLETIN_URL}" target="_blank" rel="noopener">{T('Xem lịch Visa Bulletin chính thức của Bộ Ngoại giao Hoa Kỳ', 'See the official U.S. Department of State Visa Bulletin')} ↗</a></p>'''


def bulletin_table(lang):
    T = (lambda a, b: a if lang == 'vi' else b)
    vb = load_bulletin()
    y, m = vb['month'].split('-')
    month_l = f'{int(m)}/{y}' if lang == 'vi' else f'{_MONTHS_FULL[int(m) - 1]} {y}'
    cats = vb['categories']
    rows = ''.join(f'<tr><th scope="row">{c}</th><td>{vb_date(cats[c]["final_action"], lang)}</td><td>{vb_date(cats[c]["filing"], lang)}</td></tr>'
                   for c in ('F1', 'F2A', 'F2B', 'F3', 'F4'))
    uy, um, ud = vb['updated'].split('-')
    upd = f'{ud}/{um}/{uy}' if lang == 'vi' else f'{_MONTHS_FULL[int(um) - 1]} {int(ud)}, {uy}'
    uc = vb.get('uscis_chart')
    uscis_note = ''
    if uc:
        cy, cm, cd = uc['checked'].split('-')
        chk = f'{cd}/{cm}/{cy}' if lang == 'vi' else f'{_MONTHS_FULL[int(cm) - 1]} {int(cd)}, {cy}'
        uy2, um2 = uc['uscis_current_month'].split('-')
        umonth = f'{int(um2)}/{uy2}' if lang == 'vi' else f'{_MONTHS_FULL[int(um2) - 1]} {uy2}'
        uurl = e(uc['url'])
        if uc.get('status') == 'pending':
            uscis_note = '<p class="vb-note vb-uscis">' + T(
                f'Biểu đồ nộp hồ sơ điều chỉnh tình trạng (I-485) của USCIS cho tháng {month_l}: tính đến {chk}, USCIS chưa công bố; trang USCIS vẫn đang hiển thị tháng {umonth} (diện gia đình dùng bảng Dates for Filing) và ghi tháng kế tiếp là “Coming soon”. Xem <a href="{uurl}" target="_blank" rel="noopener">Adjustment of Status Filing Charts – USCIS</a>.',
                f'USCIS adjustment-of-status (I-485) filing chart for {month_l}: as of {chk}, USCIS has not yet announced it; the USCIS page still shows {umonth} (family-sponsored categories use the Dates for Filing chart) and lists next month as “Coming soon”. See <a href="{uurl}" target="_blank" rel="noopener">Adjustment of Status Filing Charts – USCIS</a>.') + '</p>'
        else:
            chart_vi = 'Dates for Filing (bảng B)' if uc.get('family_chart') == 'filing' else 'Final Action Dates (bảng A)'
            chart_en = 'Dates for Filing chart (Chart B)' if uc.get('family_chart') == 'filing' else 'Final Action Dates chart (Chart A)'
            uscis_note = '<p class="vb-note vb-uscis">' + T(
                f'Điều chỉnh tình trạng (I-485) tháng {month_l}: với các diện bảo lãnh gia đình, USCIS yêu cầu dùng bảng {chart_vi}. Xem <a href="{uurl}" target="_blank" rel="noopener">Adjustment of Status Filing Charts – USCIS</a>.',
                f'Adjustment of status (I-485) for {month_l}: for family-sponsored categories, USCIS requires the {chart_en}. See <a href="{uurl}" target="_blank" rel="noopener">Adjustment of Status Filing Charts – USCIS</a>.') + '</p>'
    return f'''<h2 id="ngay-uu-tien">{T(f'Ngày ưu tiên theo Visa Bulletin tháng {month_l}', f'Priority dates from the {month_l} Visa Bulletin')}</h2>
<p>{T('Bảng dưới đây lấy từ cột “All Chargeability Areas Except Those Listed” — cột áp dụng cho người sinh tại Việt Nam. Hồ sơ có ngày ưu tiên (priority date) sớm hơn ngày trong bảng là đã đến lượt; “Hiện hành” nghĩa là không phải chờ.',
      'The table uses the “All Chargeability Areas Except Those Listed” column, which applies to people born in Vietnam. A case whose priority date is earlier than the date shown is current; “Current” means there is no wait.')}</p>
<div class="vb-wrap"><table class="vb-table">
<caption class="visually-hidden">{T(f'Ngày ưu tiên diện bảo lãnh gia đình, Visa Bulletin tháng {month_l}', f'Family-sponsored priority dates, {month_l} Visa Bulletin')}</caption>
<thead><tr><th scope="col">{T('Diện', 'Category')}</th><th scope="col">{T('Ngày được duyệt (Final Action Dates)', 'Final Action Dates')}</th><th scope="col">{T('Ngày được nộp hồ sơ (Dates for Filing)', 'Dates for Filing')}</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="vb-note">{T(f'Nguồn: <a href="{e(vb["source_url"])}" target="_blank" rel="noopener">Visa Bulletin tháng {month_l} – Bộ Ngoại giao Hoa Kỳ</a>. Cập nhật ngày {upd}. Ngày ưu tiên thay đổi hằng tháng và chỉ mang tính tham khảo; vui lòng đối chiếu với Visa Bulletin chính thức và trang “When to File” của USCIS để biết bảng nào áp dụng cho hồ sơ điều chỉnh tình trạng.',
      f'Source: <a href="{e(vb["source_url"])}" target="_blank" rel="noopener">{month_l} Visa Bulletin – U.S. Department of State</a>. Updated {upd}. Priority dates change monthly and are for reference only; please check the official Visa Bulletin and the USCIS “When to File” page to see which chart applies to adjustment of status.')}</p>{uscis_note}'''


def book_row(lang):
    return f'<p class="btn-row"><a class="btn btn-primary" href="{cta_href(lang)}">{e(cta_label(lang))}</a></p>'


def family(lang):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    h1 = T('Hỗ trợ chuẩn bị hồ sơ bảo lãnh thân nhân tại Mỹ',
           'Family sponsorship document preparation in the U.S.')
    lead = T(
        'Đoàn tụ gia đình tại Hoa Kỳ là hành trình quan trọng đòi hỏi sự chính xác tuyệt đối về giấy tờ, biểu mẫu và tiến độ nộp hồ sơ. PN Immigration &amp; Education Services LLC (Du Học Cùng Con) cung cấp dịch vụ hỗ trợ chuẩn bị hồ sơ bảo lãnh thân nhân đi Mỹ từ Georgia, hỗ trợ khách hàng trên toàn nước Mỹ, giúp công dân Mỹ và thường trú nhân sắp xếp, hoàn thiện bộ hồ sơ hành chính rõ ràng, tiết kiệm thời gian và hạn chế sai sót giấy tờ.',
        'Reuniting a family in the United States is an important journey that demands complete accuracy in documents, forms, and filing timelines. PN Immigration &amp; Education Services LLC (Du Hoc Cung Con) provides family sponsorship document preparation support from Georgia, helping clients across the United States, helping U.S. citizens and permanent residents organize and complete a clear administrative file — saving time and reducing paperwork errors.')
    body = hero(lang, h1, lead, [(T('Bảo lãnh thân nhân', 'Family sponsorship'), None)])
    body += sec(f'''<div class="prose">
{book_row(lang)}
<h2>{T('Chúng tôi hỗ trợ chuẩn bị những gì', 'What we help prepare')}</h2>
<p>{T('Dựa trên thông tin và giấy tờ bạn cung cấp, Du Học Cùng Con hỗ trợ hoàn thiện hồ sơ bảo lãnh diện gia đình phổ biến và các mẫu thường đi kèm. Phạm vi cụ thể được xác nhận khi mở hồ sơ. Quyết định chấp thuận thuộc USCIS, Bộ Ngoại giao Hoa Kỳ hoặc cơ quan có thẩm quyền khác — không phải chúng tôi.',
      'Based on the information and documents you provide, Du Hoc Cung Con helps complete common family-based petitions and forms that often accompany them. The exact scope is confirmed when we open your file. Approval decisions belong to USCIS, the U.S. Department of State, or another competent agency — not to us.')}</p>
<ul>
<li>{T('Đơn I-130 (Petition for Alien Relative) cho vợ/chồng, cha mẹ, con cái hoặc anh chị em, tùy điều kiện của người bảo lãnh.', 'Form I-130 (Petition for Alien Relative) for a spouse, parent, child, or sibling, depending on the petitioner’s eligibility.')}</li>
<li>{T('Đơn I-485 (điều chỉnh tình trạng tại Mỹ) khi người được bảo lãnh đủ điều kiện nộp tại Hoa Kỳ.', 'Form I-485 (adjustment of status) when the beneficiary is eligible to file in the United States.')}</li>
<li>{T('Hướng dẫn hoàn thiện DS-260 và chuẩn bị giấy tờ thường được yêu cầu cho phỏng vấn lãnh sự.', 'Guidance on Form DS-260 and documents commonly requested for a consular interview.')}</li>
<li>{T('Đơn N-400 (nhập quốc tịch) và gia hạn lưu trú I-94 / I-539 khi thuộc phạm vi dịch vụ của chúng tôi.', 'Form N-400 (naturalization) and I-94 / I-539 extension-of-stay filings when they fall within our services.')}</li>
<li>{T('Dịch thuật giấy tờ sang tiếng Anh theo yêu cầu nộp cho USCIS.', 'English translations of supporting documents as required for USCIS filings.')}</li>
</ul>
{family_categories(lang)}
{bulletin_table(lang)}
<h2>{T('Các bước hành chính thường gặp', 'Typical administrative steps')}</h2>
<ol>
<li>{T('Xác định mối quan hệ đủ điều kiện và tình trạng của người bảo lãnh.', 'Confirm the qualifying relationship and the petitioner’s status.')}</li>
<li>{T('Thu thập giấy tờ hộ tịch và bằng chứng mối quan hệ; hoàn thiện Form I-130 theo hướng dẫn của USCIS.', 'Gather civil documents and relationship evidence; complete Form I-130 according to the USCIS instructions.')}</li>
<li>{T('Nộp đơn và lệ phí cho USCIS; theo dõi thông báo (biometrics, RFE nếu có).', 'File the petition and the required fee with USCIS; watch for notices (biometrics, or an RFE if issued).')}</li>
<li>{T('Nếu đơn I-130 được chấp thuận: nộp I-485 khi đủ điều kiện điều chỉnh tình trạng tại Mỹ, hoặc chuyển sang xử lý lãnh sự (NVC / DS-260).', 'If Form I-130 is approved: file Form I-485 when eligible to adjust status in the U.S., or proceed with consular processing (NVC / DS-260).')}</li>
<li>{T('Tham dự phỏng vấn nếu được yêu cầu. Kết quả do cơ quan có thẩm quyền quyết định.', 'Attend an interview if one is scheduled. The outcome is decided by the competent agency.')}</li>
</ol>
<p>{T('Hướng dẫn và mẫu đơn chính thức:', 'Official forms and instructions:')}
 <a href="{I130_URL}" target="_blank" rel="noopener">Form I-130</a> ·
 <a href="{I485_URL}" target="_blank" rel="noopener">Form I-485</a> ·
 <a href="{N400_URL}" target="_blank" rel="noopener">Form N-400</a>.</p>
{fee_note(lang)}
{related_services(lang, ['i130', 'n400', 'i94', 'translation', 'contact'])}
{case_studies(lang)}
</div>''')
    return finish_service(lang, 'family', body,
        T('Bảo lãnh thân nhân tại Mỹ – Chuẩn bị hồ sơ I-130, I-485, N-400 | Du Học Cùng Con',
          'Family Sponsorship – I-130, I-485, N-400 Form Preparation | Du Hoc Cung Con'),
        T('Du Học Cùng Con tại Georgia hỗ trợ chuẩn bị hồ sơ bảo lãnh thân nhân trên toàn nước Mỹ: I-130, I-485, DS-260, N-400. Đặt lịch hẹn để mở hồ sơ.',
          'Du Hoc Cung Con in Georgia helps prepare family sponsorship filings nationwide: I-130, I-485, DS-260, N-400. Book an appointment to open a file.'))


def i130(lang):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    h1 = T('Đơn I-130: chuẩn bị hồ sơ bảo lãnh người thân',
           'Form I-130: preparing a petition for an alien relative')
    lead = T('Hỗ trợ hoàn thiện Petition for Alien Relative theo hướng dẫn công khai của USCIS.',
             'Help completing a Petition for Alien Relative using USCIS’s public instructions.')
    intro = T(
        f'{geo_line(lang)} Form I-130 là đơn người bảo lãnh (công dân Hoa Kỳ hoặc thường trú nhân hợp pháp) nộp để xác nhận mối quan hệ gia đình đủ điều kiện với người được bảo lãnh. Trang này mô tả nội dung đơn, giấy tờ thường kèm theo, và cách Du Học Cùng Con hỗ trợ chuẩn bị hồ sơ — không phải tư vấn pháp lý.',
        f'{geo_line(lang)} Form I-130 is the petition a U.S. citizen or lawful permanent resident files to establish a qualifying family relationship with the beneficiary. This page describes the form, documents commonly included, and how Du Hoc Cung Con helps prepare the packet — this is not legal advice.')
    body = hero(lang, h1, lead, [
        (T('Bảo lãnh thân nhân', 'Family sponsorship'), url('family', lang)),
        (T('Đơn I-130', 'Form I-130'), None)])
    body += sec(f'''<div class="prose">
<p>{intro}</p>
{book_row(lang)}
<h2>{T('Form I-130 dùng để làm gì', 'What Form I-130 is for')}</h2>
<p>{T('Theo USCIS, Form I-130 dùng để đề nghị công nhận người thân là nhân thân đủ điều kiện của công dân Hoa Kỳ hoặc thường trú nhân. Đơn được chấp thuận chưa cấp thẻ xanh; đó là bước xác nhận mối quan hệ. Bước tiếp theo có thể là điều chỉnh tình trạng (I-485) hoặc xử lý lãnh sự, tùy hoàn cảnh.',
      'According to USCIS, Form I-130 asks the agency to recognize a qualifying relative of a U.S. citizen or lawful permanent resident. An approved petition does not by itself grant a green card; it establishes the relationship. The next step may be adjustment of status (Form I-485) or consular processing, depending on the case.')}
 <a href="{I130_URL}" target="_blank" rel="noopener">{T('Trang chính thức Form I-130', 'Official Form I-130 page')} ↗</a></p>
<h2>{T('Giấy tờ thường được chuẩn bị cùng đơn', 'Documents commonly prepared with the form')}</h2>
<ul>
<li>{T('Bằng chứng quốc tịch Hoa Kỳ hoặc tình trạng thường trú của người bảo lãnh.', 'Proof of the petitioner’s U.S. citizenship or permanent-resident status.')}</li>
<li>{T('Giấy tờ hộ tịch chứng minh mối quan hệ: giấy kết hôn, giấy khai sinh, hoặc giấy tờ dân sự tương đương.', 'Civil documents that prove the relationship: a marriage certificate, birth certificate, or equivalent civil record.')}</li>
<li>{T('Bằng chứng hôn nhân chân thực khi bảo lãnh vợ/chồng (ví dụ tài liệu tài chính chung, nơi cư trú, ảnh), theo hướng dẫn của USCIS.', 'Evidence of a bona fide marriage when petitioning for a spouse (for example shared financial records, residence, photographs), following USCIS instructions.')}</li>
<li>{T('Bản dịch tiếng Anh kèm lời chứng của người dịch nếu giấy tờ không viết bằng tiếng Anh.', 'A full English translation with the translator’s certification if a document is not in English.')}</li>
</ul>
<h2>{T('Các bước khi làm việc với Du Học Cùng Con', 'Steps when you work with Du Hoc Cung Con')}</h2>
<ol>
<li>{T('Đặt lịch hẹn và cung cấp thông tin, giấy tờ hiện có.', 'Book an appointment and share your information and existing documents.')}</li>
<li>{T('Chúng tôi rà soát giấy tờ hành chính và hoàn thiện Form I-130 cùng mục lục chứng từ.', 'We review the administrative documents and complete Form I-130 with a document index.')}</li>
<li>{T('Bạn nộp đơn theo hướng dẫn nộp của USCIS (trực tuyến hoặc giấy, tùy thời điểm và diện hồ sơ).', 'You file according to the USCIS filing instructions in effect for your category (online or paper).')}</li>
<li>{T('Theo dõi thông báo USCIS; nếu có yêu cầu nộp bổ sung (RFE), chúng tôi hỗ trợ tập hợp câu trả lời hành chính.', 'Track USCIS notices; if a Request for Evidence (RFE) is issued, we help assemble an administrative response.')}</li>
</ol>
{fee_note(lang)}
{related_services(lang, ['family', 'n400', 'translation', 'i94', 'contact'])}
{case_studies(lang)}
</div>''')
    return finish_service(lang, 'i130', body,
        T('Đơn I-130 (Bảo lãnh người thân) – Chuẩn bị hồ sơ | Du Học Cùng Con',
          'Form I-130 Petition for Alien Relative – Document Preparation | Du Hoc Cung Con'),
        T('Du Học Cùng Con tại Georgia hỗ trợ chuẩn bị Form I-130 cho vợ/chồng, cha mẹ, con cái hoặc anh chị em. Đặt lịch hẹn trên toàn nước Mỹ.',
          'Du Hoc Cung Con in Georgia helps prepare Form I-130 for a spouse, parent, child, or sibling. Book an appointment — we support clients nationwide.'))


def n400(lang):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    h1 = T('Thi quốc tịch Mỹ: chuẩn bị đơn N-400',
           'U.S. naturalization: preparing Form N-400')
    lead = T('Hỗ trợ hoàn thiện Application for Naturalization và tài liệu ôn thi công dân theo thông tin công khai của USCIS.',
             'Help completing the Application for Naturalization and civics-test study materials based on public USCIS information.')
    intro = T(
        f'{geo_line(lang)} Form N-400 là đơn xin nhập quốc tịch Hoa Kỳ. Du Học Cùng Con hỗ trợ thường trú nhân hợp pháp chuẩn bị đơn, chứng từ kèm theo và ôn 100 câu hỏi lịch sử và chính quyền Mỹ do USCIS công bố — chúng tôi không đại diện tại tòa và không bảo đảm kết quả phỏng vấn.',
        f'{geo_line(lang)} Form N-400 is the Application for Naturalization. Du Hoc Cung Con helps lawful permanent residents prepare the form, supporting documents, and the 100 civics questions published by USCIS — we do not appear in court and cannot guarantee interview results.')
    body = hero(lang, h1, lead, [
        (T('Bảo lãnh thân nhân', 'Family sponsorship'), url('family', lang)),
        (T('Thi quốc tịch (N-400)', 'Naturalization (N-400)'), None)])
    body += sec(f'''<div class="prose">
<p>{intro}</p>
{book_row(lang)}
<h2>{T('Ai thường nộp Form N-400', 'Who typically files Form N-400')}</h2>
<p>{T('Theo hướng dẫn công khai của USCIS, người nộp thường là thường trú nhân hợp pháp đủ điều kiện về thời gian cư trú (phổ biến là 5 năm, hoặc 3 năm nếu đủ điều kiện với tư cách vợ/chồng của công dân Hoa Kỳ), có mặt tại Mỹ theo quy định, và đáp ứng các yêu cầu về tiếng Anh, kiến thức công dân, cùng tư cách đạo đức tốt. Điều kiện cụ thể nằm trên trang chính thức của đơn.',
      'Under USCIS’s public instructions, applicants are typically lawful permanent residents who meet the continuous-residence rules (commonly 5 years, or 3 years if eligible as the spouse of a U.S. citizen), physical-presence requirements, and the English, civics, and good-moral-character standards. The exact eligibility rules are on the official form page.')}
 <a href="{N400_URL}" target="_blank" rel="noopener">{T('Trang chính thức Form N-400', 'Official Form N-400 page')} ↗</a></p>
<h2>{T('Các bước hành chính thường gặp', 'Typical administrative steps')}</h2>
<ol>
<li>{T('Đối chiếu điều kiện trên hướng dẫn N-400 của USCIS với hoàn cảnh của bạn.', 'Compare your circumstances with the USCIS N-400 instructions.')}</li>
<li>{T('Hoàn thiện Form N-400 và tập hợp chứng từ (thẻ xanh, lịch sử cư trú, hồ sơ cá nhân theo danh mục đơn).', 'Complete Form N-400 and gather supporting evidence (green card, residence history, and other items listed on the form).')}</li>
<li>{T('Nộp đơn và lệ phí; tham dự buổi lấy sinh trắc học nếu được hẹn.', 'File the form and fee; attend a biometrics appointment if one is scheduled.')}</li>
<li>{T('Ôn thi tiếng Anh và 100 câu hỏi công dân; tham dự phỏng vấn USCIS.', 'Study English and the 100 civics questions; attend the USCIS interview.')}</li>
<li>{T('Nếu được chấp thuận, tham dự lễ tuyên thệ (Oath of Allegiance) theo lịch của cơ quan.', 'If approved, attend the Oath of Allegiance ceremony on the date the agency assigns.')}</li>
</ol>
<h2>{T('Du Học Cùng Con hỗ trợ phần nào', 'How Du Hoc Cung Con can help')}</h2>
<ul>
<li>{T('Rà soát thông tin và hoàn thiện Form N-400.', 'Review your information and complete Form N-400.')}</li>
<li>{T('Sắp xếp chứng từ theo danh mục đơn.', 'Organize supporting documents to match the form checklist.')}</li>
<li>{T('Cung cấp tài liệu ôn 100 câu hỏi lịch sử và chính quyền Mỹ do USCIS công bố.', 'Provide study materials for the 100 U.S. history and government questions published by USCIS.')}</li>
<li>{T('Hướng dẫn lịch hẹn sinh trắc học và phỏng vấn ở mức hành chính (không đại diện pháp lý).', 'Walk through biometrics and interview scheduling at an administrative level (not legal representation).')}</li>
</ul>
{fee_note(lang)}
{related_services(lang, ['family', 'i130', 'translation', 'contact'])}
{case_studies(lang)}
</div>''')
    return finish_service(lang, 'n400', body,
        T('Thi quốc tịch Mỹ (N-400) – Chuẩn bị hồ sơ | Du Học Cùng Con',
          'U.S. Naturalization (Form N-400) – Document Preparation | Du Hoc Cung Con'),
        T('Du Học Cùng Con tại Georgia hỗ trợ chuẩn bị đơn N-400 và ôn 100 câu hỏi công dân. Đặt lịch hẹn — hỗ trợ trên toàn nước Mỹ.',
          'Du Hoc Cung Con in Georgia helps prepare Form N-400 and study for the 100 civics questions. Book an appointment — we support clients nationwide.'))


def i94(lang):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    h1 = T('Gia hạn I-94: chuẩn bị hồ sơ gia hạn lưu trú',
           'I-94 extension: preparing an extension-of-stay filing')
    lead = T('Hỗ trợ kiểm tra I-94 và chuẩn bị đơn gia hạn lưu trú (thường là Form I-539) theo hướng dẫn của USCIS.',
             'Help checking your I-94 and preparing an extension-of-stay filing (often Form I-539) using USCIS instructions.')
    intro = T(
        f'{geo_line(lang)} I-94 ghi nhận thời hạn được phép lưu trú tại Mỹ. Nhiều diện không định cư, nếu đủ điều kiện, nộp Form I-539 (Application to Extend/Change Nonimmigrant Status) trước khi I-94 hết hạn. Du Học Cùng Con hỗ trợ chuẩn bị hồ sơ hành chính — không phải tư vấn pháp lý và không bảo đảm đơn được chấp thuận.',
        f'{geo_line(lang)} The I-94 record shows how long you are authorized to stay in the United States. Many nonimmigrants who are eligible file Form I-539 (Application to Extend/Change Nonimmigrant Status) before that date ends. Du Hoc Cung Con helps prepare the administrative packet — this is not legal advice, and approval is not guaranteed.')
    body = hero(lang, h1, lead, [
        (T('Bảo lãnh thân nhân', 'Family sponsorship'), url('family', lang)),
        (T('Gia hạn I-94', 'I-94 extension'), None)])
    body += sec(f'''<div class="prose">
<p>{intro}</p>
{book_row(lang)}
<h2>{T('Kiểm tra I-94 hiện tại', 'Check your current I-94')}</h2>
<p>{T('Cơ quan Hải quan và Bảo vệ Biên giới Hoa Kỳ (CBP) cung cấp bản I-94 điện tử trên trang chính thức. Hãy đối chiếu họ tên, ngày nhập cảnh và ngày hết hạn “Admit Until” trước khi chuẩn bị đơn gia hạn.',
      'U.S. Customs and Border Protection (CBP) provides electronic I-94 records on its official site. Check the name, admission date, and “Admit Until” date before you prepare an extension filing.')}
 <a href="{I94_CBP}" target="_blank" rel="noopener">i94.cbp.dhs.gov</a></p>
<div class="i94-callout" role="note"><p><strong>{T('Bạn cần hỗ trợ lấy I-94 gần nhất?', 'Need help getting your most recent I-94?')}</strong></p><a class="btn btn-primary" href="{url('contact', lang)}?service=i94-latest">{T('Liên hệ hỗ trợ lấy I-94', 'Contact us for I-94 help')}</a></div>
<h2>{T('Form I-539 và gia hạn lưu trú', 'Form I-539 and extension of stay')}</h2>
<p>{T('USCIS dùng Form I-539 cho nhiều yêu cầu gia hạn hoặc thay đổi tình trạng không định cư. Không phải mọi diện đều được gia hạn; điều kiện, thời điểm nộp và chứng từ được nêu trong hướng dẫn của đơn. Nộp muộn hoặc nộp khi đã hết hạn có thể ảnh hưởng đến tình trạng lưu trú.',
      'USCIS uses Form I-539 for many requests to extend or change nonimmigrant status. Not every category can extend; eligibility, filing timing, and evidence are set out in the form instructions. Filing late or after the I-94 has expired can affect your status.')}
 <a href="{I539_URL}" target="_blank" rel="noopener">{T('Trang chính thức Form I-539', 'Official Form I-539 page')} ↗</a></p>
<h2>{T('Các bước khi làm việc với chúng tôi', 'Steps when you work with us')}</h2>
<ol>
<li>{T('Đặt lịch hẹn; cung cấp I-94, hộ chiếu, visa và giấy tờ tình trạng hiện tại.', 'Book an appointment; share your I-94, passport, visa, and current-status documents.')}</li>
<li>{T('Chúng tôi hỗ trợ hoàn thiện Form I-539 và mục lục chứng từ theo hướng dẫn USCIS đang áp dụng.', 'We help complete Form I-539 and a document index based on the current USCIS instructions.')}</li>
<li>{T('Bạn nộp đơn và lệ phí trước ngày I-94 hết hạn, theo cách nộp mà USCIS nêu tại thời điểm đó.', 'You file the form and fee before the I-94 expires, using the filing method USCIS lists at that time.')}</li>
<li>{T('Theo dõi thông báo USCIS (sinh trắc học hoặc RFE, nếu có).', 'Track USCIS notices (biometrics or an RFE, if issued).')}</li>
</ol>
{fee_note(lang)}
{related_services(lang, ['family', 'i130', 'translation', 'contact'])}
</div>''')
    return finish_service(lang, 'i94', body,
        T('Gia hạn I-94 tại Mỹ – Chuẩn bị đơn I-539 | Du Học Cùng Con',
          'I-94 Extension in the U.S. – Form I-539 Preparation | Du Hoc Cung Con'),
        T('Du Học Cùng Con tại Georgia hỗ trợ kiểm tra I-94 và chuẩn bị Form I-539 gia hạn lưu trú. Đặt lịch hẹn — hỗ trợ trên toàn nước Mỹ.',
          'Du Hoc Cung Con in Georgia helps review your I-94 and prepare Form I-539 to request an extension of stay. Book an appointment — nationwide support.'))


def translation(lang):
    vi = lang == 'vi'
    T = (lambda a, b: a if vi else b)
    h1 = T('Dịch thuật giấy tờ cho hồ sơ USCIS và nhà trường',
           'Document translation for USCIS and school filings')
    lead = T('Dịch toàn văn sang tiếng Anh kèm lời chứng của người dịch, theo yêu cầu công khai của USCIS.',
             'Full English translations with a translator’s certification, following public USCIS requirements.')
    intro = T(
        f'{geo_line(lang)} USCIS yêu cầu mọi giấy tờ không viết bằng tiếng Anh phải kèm bản dịch tiếng Anh đầy đủ và lời chứng của người dịch về độ chính xác cũng như năng lực dịch. Du Học Cùng Con hỗ trợ dịch giấy tờ hộ tịch và học thuật thường dùng trong hồ sơ bảo lãnh, N-400, I-20 hoặc chuyển trường.',
        f'{geo_line(lang)} USCIS requires any document that is not in English to be accompanied by a full English translation and the translator’s certification of completeness, accuracy, and competence. Du Hoc Cung Con provides translations of civil and academic records commonly used in family petitions, N-400 filings, I-20 applications, or school transfers.')
    body = hero(lang, h1, lead, [
        (T('Bảo lãnh thân nhân', 'Family sponsorship'), url('family', lang)),
        (T('Dịch thuật giấy tờ', 'Document translation'), None)])
    body += sec(f'''<div class="prose">
<p>{intro}</p>
{book_row(lang)}
<h2>{T('Yêu cầu dịch thuật của USCIS', 'USCIS translation requirements')}</h2>
<p>{T('Theo hướng dẫn nộp hồ sơ của USCIS, bản dịch phải là bản dịch toàn văn sang tiếng Anh. Người dịch cần chứng nhận bản dịch đầy đủ, chính xác và mình có năng lực dịch từ ngôn ngữ gốc sang tiếng Anh. Đây là yêu cầu hành chính khi nộp giấy tờ bằng tiếng nước ngoài; phí dịch vụ dịch thuật không phải lệ phí USCIS và được trao đổi khi tiếp nhận tài liệu.',
      'Under USCIS filing guidance, the translation must be a complete English version of the document. The translator must certify that the translation is complete and accurate and that they are competent to translate from the foreign language into English. This is an administrative requirement when you submit foreign-language documents. Translation service fees are not USCIS filing fees and are confirmed when we receive your documents.')}</p>
<h2>{T('Loại giấy tờ chúng tôi thường dịch', 'Documents we commonly translate')}</h2>
<ul>
<li>{T('Giấy khai sinh, giấy kết hôn, giấy ly hôn hoặc giấy tờ hộ tịch tương đương.', 'Birth, marriage, or divorce certificates and equivalent civil records.')}</li>
<li>{T('Bảng điểm, bằng tốt nghiệp và thư xác nhận của nhà trường.', 'Transcripts, diplomas, and school verification letters.')}</li>
<li>{T('Giấy tờ tài chính hoặc thư xác nhận khi được yêu cầu trong hồ sơ nhập học hoặc bảo lãnh.', 'Financial records or support letters when they are requested for an admissions or petition file.')}</li>
</ul>
<h2>{T('Cách tiến hành', 'How it works')}</h2>
<ol>
<li>{T('Gửi bản rõ nét của giấy tờ gốc (ảnh hoặc bản scan) khi đặt lịch hẹn hoặc sau buổi trao đổi.', 'Send a clear photo or scan of the original document when you book an appointment or after we speak.')}</li>
<li>{T('Chúng tôi dịch toàn văn sang tiếng Anh và lập lời chứng của người dịch.', 'We prepare a full English translation and the translator’s certification.')}</li>
<li>{T('Bạn nhận bản dịch để nộp cùng hồ sơ USCIS hoặc hồ sơ nhà trường.', 'You receive the translation to file with your USCIS or school packet.')}</li>
</ol>
<p class="muted">{T('Phí dịch vụ dịch thuật tùy số lượng và loại giấy tờ; chúng tôi không niêm yết mức cố định trên trang này. Lệ phí nộp đơn USCIS (nếu có) xem tại',
                    'Translation service fees depend on the number and type of documents; we do not list a fixed price on this page. For USCIS filing fees, if any, see')}
 <a href="{FEE_URL}" target="_blank" rel="noopener">uscis.gov/forms/filing-fees</a>.</p>
{related_services(lang, ['family', 'i130', 'n400', 'i94', 'contact'])}
</div>''')
    return finish_service(lang, 'translation', body,
        T('Dịch thuật giấy tờ cho USCIS và nhà trường | Du Học Cùng Con',
          'Certified Document Translation for USCIS and Schools | Du Hoc Cung Con'),
        T('Du Học Cùng Con tại Georgia dịch giấy tờ sang tiếng Anh kèm lời chứng người dịch cho hồ sơ USCIS và nhà trường (hỗ trợ F-1 trên toàn nước Mỹ). Đặt lịch hẹn.',
          'Du Hoc Cung Con in Georgia translates documents into English with a translator’s certification for USCIS and school filings (F-1 support nationwide). Book an appointment.'))
