import json, re, glob
from pathlib import Path
A = Path('/workspace/duhoccungcon/site/src/content/articles')
log = []
def edit(fname, pairs, field='body'):
    p = A / fname; d = json.loads(p.read_text())
    for old, new in pairs:
        if old not in d[field]:
            raise SystemExit(f'MISSING in {fname}/{field}: {old[:70]}')
        d[field] = d[field].replace(old, new); log.append((fname, old[:80], new[:80]))
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))

REM_VI = '<p><em>Lưu ý: trong suốt thời gian học, du học sinh cần duy trì tình trạng F-1 hợp lệ — học toàn thời gian và chỉ làm việc khi được phép. Mọi thủ tục đều phải trung thực và đúng quy định của USCIS và SEVP; không có kết quả nào được bảo đảm.</em></p>'
REM_EN = '<p><em>Note: throughout your studies you must maintain valid F-1 status — study full-time and work only when authorized. Every step must be truthful and follow USCIS and SEVP rules; no outcome is guaranteed.</em></p>'
OFFICIAL_VI = '☎️ Office: <strong>+1 (470) 760-6398</strong> | WhatsApp/ Zalo/ Viber: <strong>+1 (470) 760-6398</strong>, <strong>+1 (657) 263-6754</strong>'
OFFICIAL_EN = '☎️ Office: <strong>+1 (470) 760-6398</strong> | WhatsApp / Zalo / Viber: <strong>+1 (470) 760-6398</strong>, <strong>+1 (657) 263-6754</strong>'

# Nursing article: remove "immigration route" framing, VN phone
edit('vi--hoc-nganh-nursing-tai-my.json', [('Học ngành Nursing tại Mỹ – Lộ trình nhanh, chi phí hợp lý, cơ hội định cư cao', 'Học ngành Nursing tại Mỹ – Lộ trình rõ ràng, chi phí hợp lý, nghề nghiệp ổn định')], 'title')
edit('vi--hoc-nganh-nursing-tai-my.json', [
 ('🎓 Học ngành Nursing tại Mỹ – Lộ trình nhanh, chi phí hợp lý, cơ hội định cư cao', '🎓 Học ngành Nursing tại Mỹ – Lộ trình rõ ràng, chi phí hợp lý, nghề nghiệp ổn định'),
 ('Dễ xin việc &amp; có cơ hội định cư lâu dài tại Mỹ', 'Ngành nghề có nhu cầu cao sau khi tốt nghiệp và được cấp phép hành nghề'),
 ('💰 Học phí (ước tính)', '💰 Học phí (tham khảo)'),
 ('Trung bình <strong>$60,000 – $90,000/năm</strong>', 'Tham khảo: <strong>$60,000 – $90,000/năm</strong> (tùy bang, cơ sở và kinh nghiệm)'),
 ('<p>🏡 Cơ hội định cư Mỹ (lợi thế lớn)</p>\n<p>Ngành Điều dưỡng là một trong số ít ngành có lộ trình định cư rõ ràng:</p>\n<p>Lộ trình phổ biến:</p>',
  '<p>🏡 Sau tốt nghiệp: làm việc hợp pháp và kế hoạch dài hạn</p>\n<p>Mục tiêu của visa F-1 là học tập để lấy bằng. Sau khi tốt nghiệp, các bước thường gặp (nếu đủ điều kiện) là:</p>'),
 ('<p>👉 Đây là ngành có tỷ lệ chuyển đổi sang thẻ xanh cao</p>', '<p>👉 Việc bảo lãnh lao động do nhà tuyển dụng quyết định và USCIS xét duyệt — không phải lộ trình được bảo đảm.</p>'),
 ('Cần chuẩn bị hồ sơ đúng ngay từ đầu để tăng tỷ lệ đậu', 'Cần chuẩn bị hồ sơ đầy đủ, trung thực ngay từ đầu'),
 ('👉 Vì vậy, việc đi qua đơn vị tư vấn có kinh nghiệm là rất quan trọng', '👉 Vì vậy, có người đồng hành am hiểu hồ sơ nhập học là rất hữu ích'),
 ('✔️ Tăng tỷ lệ vào chương trình Nursing<br>✔️ Hướng dẫn lộ trình định cư rõ ràng', '✔️ Hỗ trợ chuẩn bị hồ sơ nhập học đầy đủ<br>✔️ Giải thích rõ quy định F-1 và OPT trong và sau khi học'),
 ('📱 WhatsApp/Zalo/Viber: (657) 263-6754 | +84-093-855-3499', '📱 WhatsApp/Zalo/Viber: +1 (470) 760-6398 | +1 (657) 263-6754'),
])
d = json.loads((A/'vi--hoc-nganh-nursing-tai-my.json').read_text())
if 'Dễ xin việc & có cơ hội định cư' in d.get('description',''):
    pass
# insert reminder before contact block
edit('vi--hoc-nganh-nursing-tai-my.json', [('<p>🌐 <a href="/">www.duhoccungcon.com</a>', REM_VI + '\n<p>🌐 <a href="/">www.duhoccungcon.com</a>')])

# Fast transfer case (VI/EN): lawful, prompt framing; official numbers only
edit('vi--chuyen-truong-than-toc-cho-du-hoc-sinh.json', [
 ('Nghe có vẻ <strong>không thể</strong>, nhưng <strong>team Du Học Cùng Con</strong> đã thực hiện thành công – <strong>suôn sẻ – đúng luật F1</strong> ✅', 'Thời gian gấp nhưng vẫn phải <strong>đúng quy trình DSO/SEVIS</strong>. Trong trường hợp dưới đây, <strong>team Du Học Cùng Con</strong> đã hỗ trợ hoàn tất kịp thời – <strong>đúng quy định F-1</strong> ✅'),
 ('Tư vấn <strong>minh bạch – đúng luật – nhanh chóng</strong>', 'Hỗ trợ <strong>minh bạch – đúng quy định – kịp thời</strong>'),
 ('☎️ WhatsApp/ Zalo/ Viber: <strong>+1-657-263-6754</strong>, <strong>+1-714-251-3679</strong> | <strong>+84-093-855-3499</strong></p>', OFFICIAL_VI + '</p>\n' + REM_VI),
])
edit('en--fast-track-school-transfer-for-international-students.json', [
 ('It may sound <strong>impossible</strong>, but the <strong>Du Học Cùng Con team</strong> made it happen – <strong>smoothly – fully compliant with F1 regulations</strong> ✅', 'Time was short, but every step still had to follow the <strong>DSO/SEVIS process</strong>. In the case below, the <strong>Du Học Cùng Con team</strong> helped complete it on time – <strong>in line with F-1 rules</strong> ✅'),
 ('<strong>Transparent, lawful, and fast</strong> support', '<strong>Transparent, lawful, and timely</strong> support'),
 ('☎️ WhatsApp / Zalo / Viber: <strong>+1-657-263-6754</strong>, <strong>+1-714-251-3679</strong> | <strong>+84-093-855-3499</strong></p>', OFFICIAL_EN + '</p>\n' + REM_EN),
])
# Georgia State: drop VN phone
p = A/'vi--georgia-state-university.json'; d = json.loads(p.read_text())
b0 = d['body']
d['body'] = re.sub(r'\s*\|\s*<a href="tel:"></a><br>🇻🇳 <a href="tel:\+84 93 855 3499">\+84 93 855 3499</a>', '', d['body'])
assert d['body'] != b0; p.write_text(json.dumps(d, ensure_ascii=False, indent=1)); log.append(('vi--georgia-state-university.json', 'VN phone', 'removed'))
# Bachelor program: no "guarantee" of status, no "fast" I-20 extension
edit('vi--chuong-trinh-cu-nhan-tai-georgia-chi-phi-toi-uu.json', [
 ('đảm bảo tình trạng pháp lý ổn định để bạn tập trung hoàn toàn vào việc học', 'giúp bạn yên tâm tập trung vào việc học, miễn là luôn duy trì tình trạng F-1 hợp lệ (học toàn thời gian, tuân thủ quy định)'),
 ('gia hạn I-20 nhanh chóng', 'gia hạn I-20 đúng hạn qua DSO'),
 ('để đảm bảo mục tiêu lấy bằng Cử nhân đúng hạn', 'để hướng tới mục tiêu lấy bằng Cử nhân đúng hạn'),
])
# 100% wording
edit('en--can-international-students-transfer-schools-2026-sevis-g' + [f for f in glob.glob(str(A/'en--can-international-students-transfer-schools-2026-sevis-g*'))][0].split('sevis-g',1)[1], [('operating 100% remotely nationwide', 'supporting students across the United States')])
edit('en--summer-explore-k-12-private-schools-in-the-us.json', [('100% immersion', 'full immersion')])
edit('vi--hanh-trinh-muc-so-thi-cac-truong-tu-thuc-my.json', [('môi trường giáo dục bản ngữ 100%', 'môi trường giáo dục hoàn toàn bằng tiếng Anh')])
for l in log: print(l)
