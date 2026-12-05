from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_redesign.py'); t = p.read_text()
a = t.index('<p class="rd-lead">{e(geo_line(lang))}</p>')
b = t.index('</p>', t.index('<p>{T("Từ chọn chương trình, tìm trường', a)) + 4
new = '''<p class="rd-lead">{T('<strong class="rd-brand">Du Học Cùng Con | PN Immigration &amp; Education Services LLC</strong> – điểm tựa tin cậy của phụ huynh, du học sinh và các gia đình Việt tại Mỹ, đăng ký hoạt động tại bang Georgia, chúng tôi hỗ trợ đương đơn trên khắp 50 tiểu bang.',
  '<strong class="rd-brand">Du Hoc Cung Con | PN Immigration &amp; Education Services LLC</strong> – a trusted anchor for parents, international students and Vietnamese families in the U.S. Registered in the State of Georgia, we support applicants across all 50 states.')}</p>
<p class="rd-sub">{T("Bằng sự am hiểu thực tế và tận tâm trong từng bộ hồ sơ, chúng tôi đồng hành cùng du học sinh tháo gỡ khó khăn để duy trì tình trạng F-1 hợp pháp đến ngày tốt nghiệp; đồng thời hỗ trợ chuẩn bị hồ sơ bảo lãnh di trú chuẩn xác, giúp các gia đình Việt sớm hiện thực hóa ước mơ đoàn tụ và an cư vững chắc trên đất Mỹ.",
  "With hands-on understanding and genuine care for every file, we walk alongside students as they work through difficulties to maintain lawful F-1 status all the way to graduation, and we help prepare accurate family immigration petitions so Vietnamese families can sooner realize their dream of reuniting and settling securely in America.")}</p>'''
t = t[:a] + new + t[b:]
# meta description
a = t.index("'desc': T('Du Học Cùng Con (Georgia) đồng hành cùng du học sinh Việt và phụ huynh")
b = t.index("),", t.index("family sponsorship (non-attorney).", a)) + 2
t = t[:a] + """'desc': T('Du Học Cùng Con | PN Immigration & Education Services – điểm tựa tin cậy của phụ huynh, du học sinh và gia đình Việt tại Mỹ. Đăng ký tại Georgia, hỗ trợ khắp 50 tiểu bang.',
                  'Du Hoc Cung Con | PN Immigration & Education Services – a trusted anchor for parents, students and Vietnamese families in the U.S. Georgia-registered, serving all 50 states.'),""" + t[b:]
p.write_text(t)
import ast; ast.parse(t); print('ok')
