import json
from pathlib import Path
A = Path('/workspace/duhoccungcon/site/src/content/articles')
def edit(f, pairs, field='body'):
    p = A/f; d = json.loads(p.read_text())
    for o, n in pairs:
        assert o in d[field], (f, o[:60]); d[field] = d[field].replace(o, n)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
edit('vi--pn-cap-nhat-doi-tac-quy-dinh-moi-cho-du-hoc-sinh-my-2026.json', [
 ('những <strong>quy định mới của Chính phủ Hoa Kỳ sẽ có hiệu lực từ ngày 15/09/2026</strong>, đồng thời', 'những <strong>cập nhật chính sách mới nhất của Hoa Kỳ liên quan đến du học sinh</strong>, đồng thời')])
edit('en--strengthening-partnerships-through-knowledge-and-professional-development.json', [
 ('the <strong>new U.S. immigration policies scheduled to take effect on September 15, 2026</strong>, helping', 'the <strong>latest U.S. policy updates affecting international students</strong>, helping')])
edit('en--introduction-washington-heritage-university-whuva.json', [
 ('<li><p>Part-time jobs</p>\n</li>', '<li><p>Community support and resources</p>\n</li>')])
p = Path('/workspace/duhoccungcon/site/tools/pages_main.py'); t = p.read_text()
old = ''' T("Hỗ trợ sinh viên xin giấy phép làm việc và số SSN theo diện đủ điều kiện.", "We help eligible students apply for work permits and an SSN."),
 T("Hướng dẫn chỗ ở và ổn định cuộc sống khi mới đến Mỹ.", "We support and guide with housing and settlement.")])}'''
assert old in t
t = t.replace(old, ''' T("Hỗ trợ sinh viên xin giấy phép làm việc và số SSN theo diện đủ điều kiện.", "We help eligible students apply for work permits and an SSN.")])}''')
p.write_text(t); print('ok')
