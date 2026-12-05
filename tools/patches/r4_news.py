from pathlib import Path
import ast
p = Path('/workspace/duhoccungcon/site/tools/build.py'); t = p.read_text()
R = [
 ("lead = 'Cập nhật thông tin, câu chuyện hồ sơ thực tế và kinh nghiệm sống tại Mỹ.' if vi else 'Updates, real case stories and practical tips for life in the U.S.'",
  "lead = ('Chào mừng quý phụ huynh và các bạn sinh viên đến với chuyên mục tin tức du học và di trú Mỹ của PN Immigration &amp; Education Services LLC (Du Học Cùng Con). Tại đây, đội ngũ của chúng tôi tại Georgia liên tục tổng hợp và chia sẻ các thông tin cập nhật về quy định dành cho sinh viên quốc tế F-1, thủ tục chuyển trường SEVIS, lịch chiếu khán, kinh nghiệm chuẩn bị hồ sơ hành chính cũng như đời sống học tập thực tế tại Hoa Kỳ.' if vi else "
  "'Welcome, parents and students, to the U.S. study-abroad and immigration news section of PN Immigration &amp; Education Services LLC (Du Hoc Cung Con). Here, our Georgia-based team regularly gathers and shares updates on rules for F-1 international students, SEVIS school transfer procedures, the visa bulletin, tips for preparing administrative paperwork, and real student life in the United States.')"),
 ("    body = body.replace('</div></section>', geo_p(lang) + '</div></section>', 1)\n    links = ''.join(f'<a class=\"chip\" href=\"{_cat_url(c, lang)}\">{e(NEWS_CATS[c][lang])}</a> ' for c in NEWS_CAT_ORDER)\n    body += sec(f'<p class=\"cat-links\">{links}</p><div class=\"chips\"",
  "    if cat:\n        body = body.replace('</div></section>', geo_p(lang) + '</div></section>', 1)\n    body += sec(f'<div class=\"chips\""),
]
for o, n in R:
    assert o in t, o[:80]; t = t.replace(o, n)
ast.parse(t); p.write_text(t); print('ok')
