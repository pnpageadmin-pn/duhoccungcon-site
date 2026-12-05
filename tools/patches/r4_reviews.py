import re
from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_students.py'); t = p.read_text()
a = t.index("    body = hero(lang, T('Đánh giá từ khách hàng', 'Client reviews'), ")
b = t.index('\n', a)
old = t[a:b]
new = '''    body = hero(lang, T('Đánh giá từ khách hàng', 'Client reviews'), T('Sự an tâm của phụ huynh và sự vững vàng của sinh viên quốc tế tại Hoa Kỳ là thước đo giá trị lớn nhất của PN Immigration &amp; Education Services LLC (Du Học Cùng Con). Dưới đây là những chia sẻ, đánh giá Du Học Cùng Con thực tế từ các bạn du học sinh và gia đình đã trực tiếp sử dụng dịch vụ hỗ trợ học vụ tại Mỹ, chuyển trường SEVIS và chuẩn bị hồ sơ di trú cùng đội ngũ của chúng tôi tại Georgia.', 'Parents’ peace of mind and the steady footing of international students in the United States are the truest measure of value for PN Immigration &amp; Education Services LLC (Du Hoc Cung Con). Below are real reviews of Du Hoc Cung Con from international students and families who worked directly with our Georgia-based team on academic support in the U.S., SEVIS school transfers, and immigration document preparation.'), [(T('Đánh giá', 'Reviews'), None)])'''
print('OLD:', old[:400])
# keep breadcrumbs from old call if different
m = re.search(r"\[\(T\('Đánh giá'.*?\)\]\)$", old)
if m: new = new[:new.rindex('[(')] + m.group(0)
t = t[:a] + new + t[b:]
t = t.replace("'desc': T('Đánh giá thực tế về Du Học Cùng Con (PN Immigration & Education Services) từ phụ huynh và du học sinh đã được hỗ trợ học vụ, chuyển trường và hồ sơ di trú tại Mỹ.",
              "'desc': T('Đánh giá thực tế về Du Học Cùng Con từ du học sinh và gia đình đã được hỗ trợ học vụ tại Mỹ, chuyển trường SEVIS và chuẩn bị hồ sơ di trú cùng đội ngũ tại Georgia.")
p.write_text(t)
import ast; ast.parse(t); print('ok')
