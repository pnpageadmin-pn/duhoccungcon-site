from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_family.py'); t = p.read_text()
old = """    lead = T(
        'Du Học Cùng Con hỗ trợ gia đình chuẩn bị đơn bảo lãnh thân nhân và các mẫu liên quan — không đại diện pháp lý.',
        'Du Hoc Cung Con helps families prepare family-based petitions and related forms — we are not a law firm.')"""
new = """    lead = T(
        'Đoàn tụ gia đình tại Hoa Kỳ là hành trình quan trọng đòi hỏi sự chính xác tuyệt đối về giấy tờ, biểu mẫu và tiến độ nộp hồ sơ. PN Immigration &amp; Education Services LLC (Du Học Cùng Con) cung cấp dịch vụ hỗ trợ chuẩn bị hồ sơ bảo lãnh thân nhân đi Mỹ trực tiếp tại Georgia, giúp công dân Mỹ và thường trú nhân sắp xếp, hoàn thiện bộ hồ sơ hành chính rõ ràng, tiết kiệm thời gian và hạn chế sai sót giấy tờ.',
        'Reuniting a family in the United States is an important journey that demands complete accuracy in documents, forms, and filing timelines. PN Immigration &amp; Education Services LLC (Du Hoc Cung Con) provides family sponsorship document preparation support directly in Georgia, helping U.S. citizens and permanent residents organize and complete a clear administrative file — saving time and reducing paperwork errors.')"""
assert old in t; t = t.replace(old, new)
a = t.index("    intro = T(\n        f'{geo_line(lang)} Trang này")
seg_end = t.index("    body = hero(lang, h1, lead", a)
seg = t[a:seg_end].replace("f'{geo_line(lang)} Trang này", "'Trang này", 1).replace("f'{geo_line(lang)} This page", "'This page", 1)
t = t[:a] + seg + t[seg_end:]
p.write_text(t)
import ast; ast.parse(t); print('ok')
