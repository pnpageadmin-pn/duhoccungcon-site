from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_redesign.py'); t = p.read_text()
R = [
 ('Chuyển trường nhanh, đúng quy định', 'Chuyển trường kịp thời, đúng quy định'),
 ('Fast, compliant school transfers', 'Timely, compliant school transfers'),
 ('T("Cần chuyển trường nhanh", "Need to transfer fast")', 'T("Cần chuyển trường kịp thời", "Need to transfer on time")'),
 ('T("Chuyển trường có thể làm nhanh nếu đi đúng thứ tự và đúng ngày. Sai thứ tự là lý do phổ biến khiến hồ sơ bị trễ.",\n           "A transfer can move quickly when every step happens in the right order and on the right date. Out-of-order steps are a common cause of delays.")',
  'T("Chuyển trường có thể diễn ra kịp tiến độ khi đi đúng quy trình DSO/SEVIS, đúng thứ tự và đúng ngày. Hãy tiếp tục học toàn thời gian ở trường hiện tại cho đến ngày release.",\n           "A transfer can stay on schedule when you follow the DSO/SEVIS process in order and on the right dates. Keep studying full-time at your current school until the release date.")'),
 ("T('Muốn chuyển trường nhanh thì cần làm gì?', 'How do I transfer schools quickly?')", "T('Làm sao để chuyển trường kịp thời và đúng quy định?', 'How do I transfer schools promptly and lawfully?')"),
 ('"Hit a setback? There is a way forward")}</h2>', '"Hit a setback? There is a way forward")}</h2>'),
 ('T("Một khó khăn không định nghĩa hành trình của bạn. Hiểu đúng quy định, hành động sớm và có người đồng hành — bạn có thể tiếp tục học, lấy bằng và phát triển nghề nghiệp tương lai.", "One setback doesn’t define your journey. Understand the rules, act early and have someone in your corner — you can keep studying, earn your degree and grow your career.")',
  'T("Một khó khăn không định nghĩa hành trình của bạn. Hiểu đúng quy định, hành động sớm và có người đồng hành — bạn có thể tiếp tục học, lấy bằng và phát triển nghề nghiệp tương lai. Mọi giải pháp đều nằm trong khuôn khổ pháp luật: duy trì tình trạng hợp lệ, học toàn thời gian và chỉ làm việc khi được phép.", "One setback doesn’t define your journey. Understand the rules, act early and have someone in your corner — you can keep studying, earn your degree and grow your career. Every solution stays within the law: maintain valid status, study full-time and work only when authorized.")'),
 ('T("Chuyển trường kịp thời, đúng quy định|', 'T("Chuyển trường kịp thời, đúng quy định|'),
 ("('nursing', T(\"Ngành nghề & y tế\"", "('medical-assist-1', T(\"Ngành nghề & y tế\""),
 ("('nghe-nghiep', 'nursing',", "('nghe-nghiep', 'medical-assist-1',"),
]
for o, n in R:
    assert o in t, o[:70]
    t = t.replace(o, n)
# hero rotator ensures no 'nhanh'
p.write_text(t)
import ast; ast.parse(t)
import re
print([m for m in re.findall(r'.{30}nhanh.{30}', t)])
