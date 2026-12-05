from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_redesign.py'); t = p.read_text()
old = "    body += sec(faq_block(lang, items), 'alt') + cta_band(lang)"
assert t.count(old) == 1
new = '''    alts = [(T("Chưa đủ một năm học?", "Not yet one full academic year?"), T("Hỏi trường về việc làm trong trường (tối đa 20 giờ/tuần khi đang học), học bổng khẩn cấp hoặc kế hoạch đóng học phí theo đợt. Ghi chép đầy đủ biến cố để dùng khi đủ điều kiện.", "Ask your school about on-campus work (up to 20 hours/week in session), emergency aid or a tuition payment plan. Document the hardship carefully for when you become eligible.")),
            (T("Điểm số đang bị ảnh hưởng?", "Grades slipping under the stress?"), T("Khó khăn tài chính thường kéo theo áp lực học tập. Gặp DSO sớm để giữ đủ tín chỉ hoặc hỏi về giảm tải môn học có phép — giữ tình trạng tốt cũng là điều kiện để xin giấy phép này.", "Money trouble often brings academic pressure. See your DSO early to stay full-time or ask about an authorized reduced load — good standing is also a requirement for this permit.")),
            (T("Đơn bị từ chối?", "Application denied?"), T("Không có kháng cáo, nhưng hành trình chưa kết thúc: cùng DSO rà soát lại hoàn cảnh, nguồn tài chính khác và các lựa chọn hợp lệ để tiếp tục học.", "There is no appeal, but your journey isn’t over: review your situation, other funding and the lawful options to keep studying with your DSO."))]
    body += sec(f\'\'\'<div class="center">{eyebrow(T("Luôn có hướng đi tiếp", "There is always a next step"))}<h2>{T("Nếu chưa đủ điều kiện hoặc bị từ chối", "If you aren’t eligible yet, or were denied")}</h2></div>
<div class="rd-alt-grid">{"".join(f'<article class="rd-alt"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in alts)}</div>
<p class="center is-spaced">{book_btn(lang)}</p>\'\'\')
''' + old
t = t.replace(old, new)
p.write_text(t)
import ast; ast.parse(t); print('ok')
