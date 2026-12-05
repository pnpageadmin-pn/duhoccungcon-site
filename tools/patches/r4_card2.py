import re
from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_main.py'); t = p.read_text()
line = [l for l in t.split('\n') if 'Không chạy theo số lượng' in l][0]
m = re.search(r'<p class="muted">\{T\((".*?"), (".*?")\)\}</p>', line)
assert m, line
t = t.replace(line, line.replace(m.group(0), '<p class="muted">{T("Tập trung vào giải pháp giúp sinh viên khắc phục khó khăn, tiếp tục duy trì visa và hoàn thành mục tiêu học tập, tốt nghiệp tại Mỹ.", "Focused on solutions that help students overcome challenges, maintain their visa status, and complete their studies and graduate in the U.S.")}</p>'))
p.write_text(t); print('old:', m.group(1)[:90])
