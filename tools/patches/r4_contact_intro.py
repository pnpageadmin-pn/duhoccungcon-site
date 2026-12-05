from pathlib import Path
import ast
p = Path('/workspace/duhoccungcon/site/tools/pages_contact.py'); t = p.read_text()
o = """    body = hero(lang, T('Liên hệ & đặt lịch hẹn', 'Contact us & book an appointment'),
                geo_line(lang),"""
assert o in t
t = t.replace(o, """    body = hero(lang, T('Liên hệ & đặt lịch hẹn', 'Contact us & book an appointment'),
                T('Quý phụ huynh và các bạn sinh viên có thể liên hệ Du Học Cùng Con (PN Immigration &amp; Education Services LLC) bằng cách điền thông tin qua biểu mẫu bên dưới. Đội ngũ của chúng tôi luôn sẵn sàng lắng nghe, giải đáp thắc mắc và hỗ trợ kịp thời về thủ tục sinh viên quốc tế F-1, chuyển trường SEVIS cũng như chuẩn bị hồ sơ hành chính di trú tại Mỹ.',
                  'Parents and students can reach Du Hoc Cung Con (PN Immigration &amp; Education Services LLC) by filling out the form below. Our team is always ready to listen, answer your questions, and provide timely support with F-1 international student procedures, SEVIS school transfers, and U.S. immigration paperwork preparation.'),""")
ast.parse(t); p.write_text(t); print('ok')
