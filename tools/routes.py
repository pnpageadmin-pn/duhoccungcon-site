"""Single source of truth for the new URL structure (VI primary at root, EN under /en/)."""
PAGES = {
    'home':          {'vi': '/',                                  'en': '/en/'},
    'about':         {'vi': '/gioi-thieu/',                       'en': '/en/about/'},
    'services':      {'vi': '/dich-vu/',                          'en': '/en/services/'},
    'family':        {'vi': '/bao-lanh-than-nhan/',               'en': '/en/family-sponsorship/'},
    'n400':          {'vi': '/thi-quoc-tich-n-400/',            'en': '/en/n-400/'},
    'i94':           {'vi': '/gia-han-i-94/',                   'en': '/en/i-94-extension/'},
    'i130':          {'vi': '/don-i-130/',                      'en': '/en/i-130/'},
    'student':       {'vi': '/ho-tro-du-hoc-sinh/',               'en': '/en/student-services/'},
    'transfer':      {'vi': '/chuyen-truong-f1/',                 'en': '/en/f1-school-transfer/'},
    'reinstatement': {'vi': '/khoi-phuc-f1/',                     'en': '/en/f1-reinstatement/'},
    'withchild':     {'vi': '/du-hoc-cung-con/',                'en': '/en/study-with-your-child/'},
    'hardship':      {'vi': '/giay-phep-lam-viec-kho-khan-tai-chinh/', 'en': '/en/economic-hardship-work-permit/'},
    'programs':      {'vi': '/chuong-trinh-hoc/',                 'en': '/en/programs/'},
    # WB-15: "Chương trình học" dropdown, 8 program pages (order = menu order)
    'p_companion':   {'vi': '/chuong-trinh-du-hoc-cung-con/',      'en': '/en/companion-program/'},
    'p_esl':         {'vi': '/chuong-trinh-anh-ngu-esl/',          'en': '/en/esl-english-programs/'},
    'p_cc22':        {'vi': '/cao-dang-cong-dong-2-2/',            'en': '/en/2-2-community-college/'},
    'p_affordable':  {'vi': '/chuong-trinh-f1-hoc-phi-tiet-kiem/', 'en': '/en/affordable-f1-programs/'},
    'p_hybrid':      {'vi': '/chuong-trinh-f1-hybrid/',            'en': '/en/flexible-hybrid-f1/'},
    'p_day1cpt':     {'vi': '/chuong-trinh-f1-day-1-cpt/',         'en': '/en/f1-day-1-cpt-programs/'},
    'p_transfer':    {'vi': '/chuyen-truong-sevis-f1/',            'en': '/en/f1-school-transfer-sevis/'},
    'p_reinstate':   {'vi': '/ho-tro-khoi-phuc-f1/',               'en': '/en/f1-reinstatement-support/'},
    'qa':            {'vi': '/hoi-dap/',                          'en': '/en/questions/'},
    'translation':   {'vi': '/dich-thuat-giay-to/',             'en': '/en/document-translation/'},
    'partners':      {'vi': '/truong-doi-tac/',                   'en': '/en/partner-schools/'},
    'tei':           {'vi': '/the-english-island/',               'en': '/en/the-english-island/'},
    'reviews':       {'vi': '/danh-gia/',                         'en': '/en/reviews/'},
    'news':          {'vi': '/tin-tuc/',                          'en': '/en/news/'},
    'news_success':  {'vi': '/tin-tuc/cau-chuyen-thanh-cong/',    'en': '/en/news/success-case-study/'},
    'news_student':  {'vi': '/tin-tuc/ho-tro-du-hoc-sinh/',       'en': '/en/news/student-services/'},
    'news_schools':  {'vi': '/tin-tuc/truong-hoc-o-my/',          'en': '/en/news/us-institutions/'},
    'news_family':   {'vi': '/tin-tuc/bao-lanh-than-nhan/',       'en': '/en/news/family-sponsorship/'},
    'contact':       {'vi': '/lien-he/',                          'en': '/en/contact/'},
    'forms':         {'vi': '/forms/',                            'en': '/en/forms/'},
    'thanks':        {'vi': '/cam-on/',                           'en': '/en/thank-you/'},
    'privacy':       {'vi': '/chinh-sach-bao-mat/',               'en': '/en/privacy-policy/'},
    'terms':         {'vi': '/dieu-khoan-su-dung/',               'en': '/en/terms/'},
}
NEWS_BASE = {'vi': '/tin-tuc/', 'en': '/en/news/'}

# News categories (item 13). Keys are article["cat"] values.
NEWS_CATS = {
    'success': {'id': 'news_success', 'vi': 'Câu chuyện thành công', 'en': 'Success Case Study', 'vi_nav': 'CÂU CHUYỆN THÀNH CÔNG', 'en_nav': 'SUCCESS CASE STUDY'},
    'student': {'id': 'news_student', 'vi': 'Hỗ trợ du học sinh', 'en': 'Student Services', 'vi_nav': 'HỖ TRỢ DU HỌC SINH', 'en_nav': 'STUDENT SERVICES'},
    'schools': {'id': 'news_schools', 'vi': 'Trường học ở Mỹ', 'en': 'U.S. Institutions', 'vi_nav': 'TRƯỜNG HỌC Ở MỸ', 'en_nav': 'U.S. INSTITUTIONS'},
    'family':  {'id': 'news_family',  'vi': 'Bảo lãnh thân nhân', 'en': 'Family Sponsorship', 'vi_nav': 'BẢO LÃNH THÂN NHÂN', 'en_nav': 'FAMILY SPONSORSHIP'},
}
# Display order for filter tabs / footer
NEWS_CAT_ORDER = ('success', 'student', 'schools', 'family')

# Recategorize every article (by VI slug, or EN slug if VI is missing)
ARTICLE_CATS = {
    # Success Case Study
    'tu-yeu-cau-xet-duyet-khan-den-the-xanh-duoc-chap-thuan': 'success',
    'ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1': 'success',
    'chuyen-doi-j1-sang-f1-tai-my': 'success',
    'approval-reinstatement-f-1-sau-gan-10-thang-out-of-status': 'success',
    # Family Sponsorship
    'visa-bulletin-thang-03-2026': 'family',
    'chinh-phu-dong-cua-anh-huong-ho-so-bao-lanh-than-nhan': 'family',
    'khach-moi-thuyet-trinh-hoi-thao-eb3-dinh-cu-my': 'family',
    # U.S. Institutions
    'truong-pacific-american-global-university-den-tham-va-lam-viec': 'schools',
    'pn-cap-nhat-doi-tac-quy-dinh-moi-cho-du-hoc-sinh-my-2026': 'schools',
    'du-hoc-my-tai-bang-georgia-hoc-phi-tu-6000-usd-nam': 'schools',
    'hanh-trinh-muc-so-thi-cac-truong-tu-thuc-my': 'schools',
    'chuong-trinh-cu-nhan-tai-georgia-chi-phi-toi-uu': 'schools',
    'co-hoi-du-hoc-california-dai-hoc-4-nam-chi-phi-toi-uu': 'schools',
    'mba-tai-my-day-1-cpt': 'schools',
    'hoc-nganh-nursing-tai-my': 'schools',
    'chuong-trinh-medical-assistant-tai-my': 'schools',
    'gioi-thieu-washington-heritage-university-whuva': 'schools',
    'chuong-trinh-university-tour-du-hoc-my': 'schools',
    'khoa-hoc-kinh-doanh-va-phat-trien-chuyen-mon': 'schools',
    'hoc-tieng-anh-esl-mien-phi-lanier-technical-college': 'schools',
    'pn-doi-tac-tuyen-sinh-dai-hoc-troy': 'schools',
    'georgia-state-university': 'schools',
    'hoc-nghe-mien-phi-o-my': 'schools',
    'khoa-hoc-tieng-anh-esl-tai-my-hoc-phi-va-mien-phi': 'schools',
    # Student Services
    'chuyen-truong-khi-du-hoc-my-co-duoc-khong': 'student',
    'cha-me-hoc-thac-si-con-hoc-truong-cong-lap-den-lop-12': 'student',
    'huong-dan-giay-to-gia-han-visa-f-1': 'student',
    'lam-viec-cham-chi-cho-giac-mo-cua-nguoi-khac': 'student',
    'du-hoc-my-cung-con-cua-ban': 'student',
    'du-hoc-de-tro-ve': 'student',
    'visa-f-1-co-duoc-di-lam-khong': 'student',
    'chuyen-truong-than-toc-cho-du-hoc-sinh': 'student',
    'visa-du-hoc-my-co-bi-siet-khong': 'student',
    'xu-huong-xet-duyet-visa-du-hoc-2026': 'student',
    'chuyen-tu-high-school-len-college-university': 'student',
    'minh-bach-tu-ho-so-dau-tien': 'student',
    'chuyen-truong-khi-dang-du-hoc-my-can-biet-gi': 'student',
    'chuyen-truong-du-hoc-my-quy-trinh': 'student',
    'thong-tin-huu-ich-khi-moi-den-my': 'student',
    'cac-loai-giay-phep-lam-viec-cho-du-hoc-sinh-f-1': 'student',
    'economic-hardship-work-permit-ead': 'student',
    'gui-va-nhan-thu-qua-buu-dien-usps': 'student',
    'bang-lai-xe-va-bao-hiem-xe-o-my': 'student',
    'tai-khoan-ngan-hang-va-diem-tin-dung-o-my': 'student',
    'bao-hiem-cho-khach-du-lich-du-hoc-sinh-dinh-cu': 'student',
    'thuong-vien-bac-bo-quy-dinh-4-nam-luu-tru': 'student',
    'nhin-lai-nam-2026-du-hoc-cung-con': 'student',
    'huong-dan-doi-dia-chi-voi-uscis-khi-chuyen-nha': 'student',
    'khang-cao-toa-di-tru-10-ngay-nop-eoir-26': 'student',
    'loi-chuc-merry-christmas-happy-new-year-2027': 'student',
    'loi-chuc-giang-sinh-nam-moi-2027-gui-quy-truong-doi-tac': 'schools',
}

# Article -> matching service page (for in-article CTA)
ARTICLE_SERVICE = {
    'tu-yeu-cau-xet-duyet-khan-den-the-xanh-duoc-chap-thuan': 'family',
    'ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1': 'family',
    'chuyen-doi-j1-sang-f1-tai-my': 'student',
    'approval-reinstatement-f-1-sau-gan-10-thang-out-of-status': 'reinstatement',
    'visa-bulletin-thang-03-2026': 'family',
    'chinh-phu-dong-cua-anh-huong-ho-so-bao-lanh-than-nhan': 'family',
    'khach-moi-thuyet-trinh-hoi-thao-eb3-dinh-cu-my': 'family',
    'chuyen-truong-khi-du-hoc-my-co-duoc-khong': 'transfer',
    'chuyen-truong-than-toc-cho-du-hoc-sinh': 'transfer',
    'chuyen-truong-khi-dang-du-hoc-my-can-biet-gi': 'transfer',
    'chuyen-truong-du-hoc-my-quy-trinh': 'transfer',
    'cha-me-hoc-thac-si-con-hoc-truong-cong-lap-den-lop-12': 'withchild',
    'du-hoc-my-cung-con-cua-ban': 'withchild',
    'du-hoc-de-tro-ve': 'withchild',
    'huong-dan-giay-to-gia-han-visa-f-1': 'student',
    'visa-f-1-co-duoc-di-lam-khong': 'student',
    'economic-hardship-work-permit-ead': 'student',
    'cac-loai-giay-phep-lam-viec-cho-du-hoc-sinh-f-1': 'student',
    'thuong-vien-bac-bo-quy-dinh-4-nam-luu-tru': 'student',
}

FEATURED_CASES = [
    'ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1',
    'tu-yeu-cau-xet-duyet-khan-den-the-xanh-duoc-chap-thuan',
    'chuyen-doi-j1-sang-f1-tai-my',
    'approval-reinstatement-f-1-sau-gan-10-thang-out-of-status',
]

# 1-line summaries drawn only from existing article titles / descriptions
FEATURED_SUMMARIES = {
    'ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1': {
        'vi': 'Hồ sơ thẻ xanh diện kết hôn được chấp thuận sau RFE, dù chênh lệch 11 tuổi và từng quá hạn F-1.',
        'en': 'Marriage green card RFE approved despite an 11-year age gap and F-1 out-of-status history.',
    },
    'tu-yeu-cau-xet-duyet-khan-den-the-xanh-duoc-chap-thuan': {
        'vi': 'Từ yêu cầu xét duyệt khẩn (expedite request) đến tấm thẻ xanh diện gia đình được chấp thuận.',
        'en': 'From a USCIS expedite request to approval of a family-based green card.',
    },
    'chuyen-doi-j1-sang-f1-tai-my': {
        'vi': 'Hồ sơ chuyển đổi tình trạng từ J-1 sang du học sinh F-1 được chấp thuận tại Mỹ.',
        'en': 'J-1 to F-1 change of status approved in the United States.',
    },
    'approval-reinstatement-f-1-sau-gan-10-thang-out-of-status': {
        'vi': 'USCIS chấp thuận hồ sơ reinstatement F-1 sau gần 10 tháng out of status.',
        'en': 'USCIS approved an F-1 reinstatement case after nearly 10 months out of status.',
    },
}

# Articles: (vi_source_key, en_source_key, vi_slug, en_slug, category)
ARTICLES = [
    ('vi__tu-yeu-cau-xet-duyet-khan-expedite-request-dien-tam-the-xanh-my-tren-tay', 'from-uscis-expedite-request-to-green-card-approval-a-family-based-success-story',
     'tu-yeu-cau-xet-duyet-khan-den-the-xanh-duoc-chap-thuan', 'from-uscis-expedite-request-to-green-card-approval', 'case'),
    ('vi__ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1', 'success-case-study-marriage-green-card-rfe-approved-age-gap-f1-out-of-status',
     'ho-tro-rfe-the-xanh-dien-ket-hon-chenh-lech-tuoi-qua-han-f1', 'marriage-green-card-rfe-approved-age-gap-f1-out-of-status', 'case'),
    ('vi__chuyen-truong-khi-du-hoc-my-co-djuoc-khong-copy', 'can-international-students-transfer-schools-in-the-us-2026-sevis-guide-copy',
     'chuyen-truong-khi-du-hoc-my-co-duoc-khong', 'can-international-students-transfer-schools-2026-sevis-guide', 'study'),
    ('vi__chuyen-doi-j1-sang-f1-tai-my', 'j-1-to-f-1-change-of-status-approved-in-the-usa',
     'chuyen-doi-j1-sang-f1-tai-my', 'j-1-to-f-1-change-of-status-approved-in-the-usa', 'case'),
    ('vi__truong-pacific-american-global-university-den-tham-va-lam-viec', 'representative-visits-and-meets-at-the-du-hoc-cung-con-office',
     'truong-pacific-american-global-university-den-tham-va-lam-viec', 'representative-visits-the-du-hoc-cung-con-office', 'news'),
    ('vi__pn-cap-nhat-doi-tac-quy-djinh-moi-cho-du-hoc-sinh-my-2026', 'strengthening-partnerships-through-knowledge-and-professional-development',
     'pn-cap-nhat-doi-tac-quy-dinh-moi-cho-du-hoc-sinh-my-2026', 'strengthening-partnerships-through-knowledge-and-professional-development', 'news'),
    ('vi__du-hoc-cung-con-tai-my-cha-me-hoc-thac-si-con-hoc-truong-cong-lap-djen-lop-12', 'study-in-the-usa-with-your-child-parents-earn-a-masters-degree-while-children-attend-us-public-school',
     'cha-me-hoc-thac-si-con-hoc-truong-cong-lap-den-lop-12', 'parents-earn-a-masters-degree-while-children-attend-us-public-school', 'study'),
    ('vi__approval-ho-so-reinstatement-f-1-sau-gan-10-thang-out-of-status', 'uscis-approves-f-1-reinstatement-case-after-nearly-10-months-out-of-status',
     'approval-reinstatement-f-1-sau-gan-10-thang-out-of-status', 'uscis-approves-f-1-reinstatement-after-nearly-10-months-out-of-status', 'case'),
    ('vi__du-hoc-my-tai-bang-georgia-hoc-phi-chi-tu-6000-usdnam', None, 'du-hoc-my-tai-bang-georgia-hoc-phi-tu-6000-usd-nam', None, 'study'),
    ('vi__hanh-trinh-muc-so-thi-cac-truong-tu-thuc-my-cho-du-hoc-sinh', 'summer-the-perfect-time-to-explore-k-12-private-schools-in-the-us',
     'hanh-trinh-muc-so-thi-cac-truong-tu-thuc-my', 'summer-explore-k-12-private-schools-in-the-us', 'study'),
    ('vi__chuong-trinh-cu-nhan-tai-georgia-voi-chi-phi-toi-uu', 'affordable-bachelors-programs-in-georgia',
     'chuong-trinh-cu-nhan-tai-georgia-chi-phi-toi-uu', 'affordable-bachelors-programs-in-georgia', 'study'),
    ('vi__-co-hoi-du-hoc-california-chuong-trinh-djai-hoc-4-nam-chi-phi-toi-uu', 'california-study-abroad-opportunity-4-year-university-program-optimized-costs',
     'co-hoi-du-hoc-california-dai-hoc-4-nam-chi-phi-toi-uu', 'california-4-year-university-program-optimized-costs', 'study'),
    ('vi__mba-tai-my-dji-hoc-la-co-viec-ngay-tu-ngay-djau', 'mba-in-the-usa-work-legally-from-day-one-day-1-cpt',
     'mba-tai-my-day-1-cpt', 'mba-in-the-usa-day-1-cpt', 'study'),
    ('vi__-hoc-nganh-nursing-tai-my-lo-trinh-nhanh-chi-phi-hop-ly-co-hoi-djinh-cu-cao', None, 'hoc-nganh-nursing-tai-my', None, 'study'),
    ('vi__-chuong-trinh-medical-assistant-tai-my-hoc-1-nam-opt-1-nam-co-hoi-lam-viec-nganh-healthcare', 'medical-assistant-program-1-year-study-1-year-opt-healthcare-career-opportunities-in-the-usa',
     'chuong-trinh-medical-assistant-tai-my', 'medical-assistant-program-in-the-usa', 'study'),
    ('vi__gioi-thieu-washington-heritage-university-whuva', 'introduction-washington-heritage-university-whuva',
     'gioi-thieu-washington-heritage-university-whuva', 'introduction-washington-heritage-university-whuva', 'study'),
    ('vi__djanh-thuc-giac-mo-du-hoc-my-cung-chuong-trinh-university-tour', 'awaken-the-study-abroad-dream-usa-university-tour-with-pn-education-services',
     'chuong-trinh-university-tour-du-hoc-my', 'usa-university-tour', 'study'),
    ('vi__huong-dan-chi-tiet-cac-buoc-va-danh-muc-giay-to-can-thiet-dje-gia-han-visa-f-1', 'preparing-documents-for-f-1-visa-renewal-vacation-in-vietnam',
     'huong-dan-giay-to-gia-han-visa-f-1', 'preparing-documents-for-f-1-visa-renewal', 'study'),
    ('vi__lam-viec-cham-chi-cho-giac-mo-cua-nguoi-khac', 'working-hard-for-someone-elses-dream',
     'lam-viec-cham-chi-cho-giac-mo-cua-nguoi-khac', 'working-hard-for-someone-elses-dream', 'news'),
    ('vi__du-hoc-my-cung-con-cua-ban', 'study-in-the-usa-with-your-child',
     'du-hoc-my-cung-con-cua-ban', 'study-in-the-usa-with-your-child', 'study'),
    ('vi__hanh-trinh-du-hoc-cung-con-du-hoc-dje-tro-ve', 'study-abroad-and-return-the-journey-of-growth-for-vietnamese-youth',
     'du-hoc-de-tro-ve', 'study-abroad-and-return', 'study'),
    ('vi__co-djuoc-dji-lam-khong-quy-djinh-quan-trong-can-biet-visa-f-1', 'work-in-the-us-important-f-1-visa-rules-you-must-know',
     'visa-f-1-co-duoc-di-lam-khong', 'f-1-visa-work-rules', 'study'),
    ('vi__visa-bulletin-thang-032026', 'visa-bulletin-032026', 'visa-bulletin-thang-03-2026', 'visa-bulletin-march-2026', 'immigration'),
    ('vi__khoa-hoc-kinh-doanh-and-phat-trien-chuyen-mon-cho-du-hoc-sinh', None, 'khoa-hoc-kinh-doanh-va-phat-trien-chuyen-mon', None, 'study'),
    ('vi__chuyen-truong-than-toc-cho-du-hoc-sinh', 'fast-track-school-transfer-for-international-students',
     'chuyen-truong-than-toc-cho-du-hoc-sinh', 'fast-track-school-transfer-for-international-students', 'study'),
    ('vi__visa-du-hoc-my-co-bi-siet-khong', None, 'visa-du-hoc-my-co-bi-siet-khong', None, 'study'),
    ('vi__nhung-thay-djoi-and-xu-huong-xet-duyet-visa-du-hoc-trong-nam-nam-2026', None, 'xu-huong-xet-duyet-visa-du-hoc-2026', None, 'study'),
    ('vi__transfer-high-school-to-college-or-university', None, 'chuyen-tu-high-school-len-college-university', None, 'study'),
    ('vi__-minh-bach-tu-ho-so-djau-tien-an-tam-djen-buoc-cuoi-cung', None, 'minh-bach-tu-ho-so-dau-tien', None, 'news'),
    ('vi__chuyen-truong-khi-djang-du-hoc-my-ban-can-biet-gi', 'transferring-schools-while-studying-in-the-us-what-you-need-to-know',
     'chuyen-truong-khi-dang-du-hoc-my-can-biet-gi', 'transferring-schools-while-studying-in-the-us', 'study'),
    ('vi__chuyen-truong-du-hoc-my', None, 'chuyen-truong-du-hoc-my-quy-trinh', None, 'study'),
    ('vi__hoc-tieng-anh-esl-mien-phi-tai-lanier-technical-college', 'free-esl-classes-at-lanier-technical-college',
     'hoc-tieng-anh-esl-mien-phi-lanier-technical-college', 'free-esl-classes-at-lanier-technical-college', 'study'),
    ('vi__pn-chinh-thuc-tro-thanh-djoi-tac-tuyen-sinh-cua-djai-hoc-troy-troy-university-hoa-ky', 'authorized-recruitment-partner-of-troy-university-usa',
     'pn-doi-tac-tuyen-sinh-dai-hoc-troy', 'authorized-recruitment-partner-of-troy-university', 'news'),
    ('vi__tinh-hinh-djong-cua-mot-phan-cua-chinh-phu-hoa-ky-anh-huong-nhu-the-nao-djen-viec-xu-ly-ho-so-bao-lanh-than-nhan', 'impact-on-family-based-immigration-petition-while-portions-of-the-government-have-gone-into-a-shutdown',
     'chinh-phu-dong-cua-anh-huong-ho-so-bao-lanh-than-nhan', 'government-shutdown-impact-on-family-based-petitions', 'immigration'),
    ('vi__georgia-state-university', None, 'georgia-state-university', None, 'study'),
    ('vi__khach-moi-thuyet-trinh-tai-hoi-thao-eb3-djinh-cu-my', None, 'khach-moi-thuyet-trinh-hoi-thao-eb3-dinh-cu-my', None, 'news'),
    ('vi__nhung-thong-tin-huu-ich-ban-can-quan-tam-khi-moi-djen-my', 'helpful-information-for-your-journey',
     'thong-tin-huu-ich-khi-moi-den-my', 'helpful-information-for-your-journey', 'life'),
    ('vi__hoc-nghe-mien-phi-o-my', 'free-vocational-training-at-adult-education-centers-in-the-us',
     'hoc-nghe-mien-phi-o-my', 'free-vocational-training-at-adult-education-centers', 'life'),
    ('vi__cac-loai-giay-phep-lam-viec-va-djieu-kien', 'types-of-work-authorization-for-f-1-students',
     'cac-loai-giay-phep-lam-viec-cho-du-hoc-sinh-f-1', 'types-of-work-authorization-for-f-1-students', 'study'),
    ('vi__tim-hieu-ve-economic-hardship-work-permit-ead', 'economic-hardship-work-permit',
     'economic-hardship-work-permit-ead', 'economic-hardship-work-permit', 'study'),
    ('vi__goi-va-nhan-thu-qua-buu-djien-usps-o-my', 'usps-united-states-postal-service',
     'gui-va-nhan-thu-qua-buu-dien-usps', 'usps-united-states-postal-service', 'life'),
    ('vi__bang-lai-xe-va-mua-bao-hiem-xe-co-o-my', 'getting-a-drivers-license-in-the-us',
     'bang-lai-xe-va-bao-hiem-xe-o-my', 'getting-a-drivers-license-in-the-us', 'life'),
    ('vi__tai-khoan-ngan-hang-va-xay-dung-djiem-tin-dung-o-my', None, 'tai-khoan-ngan-hang-va-diem-tin-dung-o-my', None, 'life'),
    ('vi__blog-post', None, 'khoa-hoc-tieng-anh-esl-tai-my-hoc-phi-va-mien-phi', None, 'study'),
    ('vi__bao-hiem-cho-khach-du-lich-du-hoc-sinh-hoac-djinh-cu-o-my', None, 'bao-hiem-cho-khach-du-lich-du-hoc-sinh-dinh-cu', None, 'life'),
]

# Ported service/detail pages: (page_id, lang, source_key)
PORTED = [
    ('reinstatement', 'vi', 'vi__khoi-phuc-visa-f1-reinstatement-cho-du-hoc-sinh-my'), ('reinstatement', 'en', 'f1-visa-reinstatement'),
]

# Old URL -> (page_id or ('article', vi_or_en_slug_key), lang)
OLD_PAGES = {
    # old .com English (root)
    '/about-du-hoc-cung-con': ('about', 'en'), '/du-hoc-cung-con-reviews': ('reviews', 'en'),
    '/family-sponsorship': ('family', 'en'), '/international-student-support': ('student', 'en'),
    '/the-english-island': ('tei', 'en'), '/-school-transfer': ('transfer', 'en'), '/school-transfer': ('transfer', 'en'),
    '/us-immigration-and-student-news': ('news', 'en'), '/contact-du-hoc-cung-con': ('contact', 'en'),
    '/gallery': ('about', 'en'), '/petition-for-alien-relative': ('i130', 'en'),
    '/f1-visa-reinstatement': ('reinstatement', 'en'), '/institution-authorized-representation': ('partners', 'en'),
    '/us-immigration-record-retrieval': ('family', 'en'),
    '/us-immigration-record-retrieval-transparency-and-protection-against-immigration-fraud': ('family', 'en'),
    '/en/about-us-immigration-services': ('about', 'en'), '/en/international-education-services': ('student', 'en'),
    '/en/news': None,  # collides with new /en/news/ – the new page lives there already
    '/contact': ('contact', 'en'), '/blog': ('news', 'en'), '/privacy-policy': ('privacy', 'en'), '/terms': ('terms', 'en'),
    '/ho-tro-du-hoc-sinh': ('student', 'vi'), '/bao-lanh-di-tru-my': ('family', 'vi'), '/djinh-cu-my': ('family', 'vi'),
    '/visa-and-du-hoc-my': ('student', 'vi'), '/visa-and-student-services': ('student', 'en'), '/immigration-services': ('family', 'en'),
    # old .com Vietnamese (/vi)
    '/vi': ('home', 'vi'), '/vi/gioi-thieu-du-hoc-cung-con': ('about', 'vi'), '/vi/review-du-hoc-cung-con': ('reviews', 'vi'),
    '/vi/bao-lanh-than-nhan': ('family', 'vi'), '/vi/ho-tro-du-hoc-sinh-tai-my': ('student', 'vi'),
    '/vi/the-english-island': ('tei', 'vi'), '/vi/chuyen-truong-tai-my': ('transfer', 'vi'),
    '/vi/tin-tuc-du-hoc-va-di-tru-my': ('news', 'vi'), '/vi/lien-he-du-hoc-cung-con': ('contact', 'vi'),
    '/vi/bao-lanh-cha-me': ('family', 'vi'), '/vi/bao-lanh-anh-chi-em': ('family', 'vi'),
    '/vi/dich-vu-bao-lanh-ket-hon': ('family', 'vi'), '/vi/don-thi-quoc-tich-my-n400': ('n400', 'vi'),
    '/vi/gia-han-i-94': ('i94', 'vi'), '/vi/dich-vu-dich-thuat-giay-to': ('translation', 'vi'),
    '/vi/du-hoc-my-cung-con': ('withchild', 'vi'), '/vi/trich-luc-ho-so-di-tru-my': ('family', 'vi'),
    '/vi/trich-luc-ho-so-di-tru-my-vn': ('family', 'vi'),
    '/vi/khoi-phuc-visa-f1-reinstatement-cho-du-hoc-sinh-my': ('reinstatement', 'vi'), '/vi/djai-dien-uy-quyen': ('partners', 'vi'),
    '/vi/truong-nao-duoc-cap-i-20-cho-du-hoc-sinh': ('partners', 'vi'),
    # old duhoccungcon.us (older Hostinger site)
    '/about-us': ('about', 'en'), '/-client-review': ('reviews', 'en'), '/student-services': ('student', 'en'), '/news': ('news', 'en'),
    '/vi/about-us': ('about', 'vi'), '/vi/contact': ('contact', 'vi'), '/vi/dich-vu-sinh-vien': ('student', 'vi'),
    '/vi/immigration-services': ('family', 'vi'), '/vi/khach-hang-review': ('reviews', 'vi'), '/vi/news': ('news', 'vi'),
    '/vi/-transfer-school': ('transfer', 'vi'),
}

# Previous (pre-review) slugs — 301 to the new short URLs
OLD_PAGES.update({
    '/dich-vu/bao-lanh-than-nhan/': ('family', 'vi'),
    '/en/services/family-sponsorship/': ('family', 'en'),
    '/dich-vu/bao-lanh-cha-me/': ('family', 'vi'),
    '/dich-vu/bao-lanh-anh-chi-em/': ('family', 'vi'),
    '/dich-vu/bao-lanh-vo-chong/': ('family', 'vi'),
    '/dich-vu/thi-quoc-tich-n400/': ('n400', 'vi'),
    '/dich-vu/gia-han-i-94/': ('i94', 'vi'),
    '/en/services/petition-for-alien-relative/': ('i130', 'en'),
    '/dich-vu/ho-tro-du-hoc-sinh/': ('student', 'vi'),
    '/en/services/student-support/': ('student', 'en'),
    '/dich-vu/chuyen-truong-sevis/': ('transfer', 'vi'),
    '/en/services/school-transfer/': ('transfer', 'en'),
    '/dich-vu/khoi-phuc-tinh-trang-f1/': ('reinstatement', 'vi'),
    '/en/services/f1-reinstatement/': ('reinstatement', 'en'),
    '/dich-vu/du-hoc-cung-con/': ('withchild', 'vi'),
    '/dich-vu/trich-luc-ho-so-di-tru/': ('family', 'vi'),
    '/en/services/immigration-record-retrieval/': ('family', 'en'),
    '/dich-vu/dich-thuat-giay-to/': ('translation', 'vi'),
    '/truong-the-english-island/': ('tei', 'vi'),
    '/en/the-english-island/': ('tei', 'en'),
})

# R3: removed pages — 301 to family sponsorship (do not regenerate as live pages)
REMOVED_TO_FAMILY = {
    '/bao-lanh-cha-me/': ('family', 'vi'),
    '/bao-lanh-anh-chi-em/': ('family', 'vi'),
    '/bao-lanh-vo-chong/': ('family', 'vi'),
    '/trich-luc-ho-so/': ('family', 'vi'),
    '/en/immigration-records/': ('family', 'en'),
}
OLD_PAGES.update(REMOVED_TO_FAMILY)

# Folders whose leftover index.html would shadow a .htaccess 301 (Hostinger public_html).
# Do not write stub directories for these when emitting .htaccess.
HTACCESS_ONLY_REDIRECTS = {
    '/bao-lanh-cha-me/', '/bao-lanh-anh-chi-em/', '/bao-lanh-vo-chong/', '/trich-luc-ho-so/',
    '/en/immigration-records/',
    '/dich-vu/bao-lanh-cha-me/', '/dich-vu/bao-lanh-anh-chi-em/', '/dich-vu/bao-lanh-vo-chong/',
    '/dich-vu/trich-luc-ho-so-di-tru/',
    '/en/services/immigration-record-retrieval/',
    '/vi/bao-lanh-cha-me/', '/vi/bao-lanh-anh-chi-em/', '/vi/dich-vu-bao-lanh-ket-hon/',
    '/vi/trich-luc-ho-so-di-tru-my/', '/vi/trich-luc-ho-so-di-tru-my-vn/',
    '/us-immigration-record-retrieval/',
    '/us-immigration-record-retrieval-transparency-and-protection-against-immigration-fraud/',
}

