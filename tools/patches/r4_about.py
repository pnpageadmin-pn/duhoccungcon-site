import re
from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_main.py'); t = p.read_text()
# card text (t69u)
line = [l for l in t.split('\n') if 'Đồng hành trực tiếp tại Hoa Kỳ' in l][0]
m = re.search(r'<p class="muted">\{T\((".*?"), (".*?")\)\}</p>', line)
assert m, line[:200]
newline = line.replace(m.group(0), '<p class="muted">{T("Trụ sở chính tại Atlanta, bang Georgia, đồng hành cùng đương đơn và du học sinh Việt Nam trên khắp 50 bang của nước Mỹ.", "Headquartered in Atlanta, Georgia, supporting applicants and Vietnamese international students across all 50 U.S. states.")}</p>')
t = t.replace(line, newline)
# founder copy: frame study-with-child within visa purpose (t67u)
old_vi = 'để các gia đình có cơ hội sinh sống, hòa nhập và trải nghiệm văn hóa, hệ thống giáo dục hiện đại của Hoa Kỳ, nơi con trẻ luôn được ưu tiên hàng đầu.'
new_vi = 'để phụ huynh theo học chương trình được SEVP chứng nhận và cả gia đình được trải nghiệm văn hóa, hệ thống giáo dục hiện đại của Hoa Kỳ trong thời gian học — luôn đúng mục đích và điều kiện của visa được cấp.'
old_en = 'These families have the opportunity to live, integrate, and experience the modern culture and education system of the United States, where children are always the top priority.'
new_en = 'Parents study in SEVP-certified programs while the family experiences U.S. culture and its modern education system during the program — always within the purpose and conditions of the visa granted.'
for o, n in [(old_vi, new_vi), (old_en, new_en)]:
    if o in t: t = t.replace(o, n); print('replaced:', o[:50])
    else: print('NOT FOUND:', o[:50])
p.write_text(t)
import ast; ast.parse(t); print('ok')
