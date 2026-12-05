from pathlib import Path
p = Path('/workspace/duhoccungcon/site/tools/pages_students.py'); t = p.read_text()
R = [
 ("dict(name='Wichita State University', place=T('Hoa Kỳ', 'United States'), typ=T('Đại học', 'University'),",
  "dict(name='Wichita State University', place=T('Kansas, Hoa Kỳ', 'Kansas, USA'), typ=T('Đại học', 'University'),"),
 ("logo='logo-wichita', href=None, img=None, cert='cert-wichita'),", "logo='logo-wichita', href='https://www.wichita.edu/', ext=True, img=None, cert='cert-wichita'),"),
 ("logo='logo-troy', href=None, img=None),", "logo='logo-troy', href='https://www.troy.edu/', ext=True, img=None),"),
 ("logo=None, href=None, img='uceda', cert='cert-uceda'),", "logo=None, href='https://uceda.edu/', ext=True, img='uceda', cert='cert-uceda'),"),
 ("""            inner += f'<span class="more">{T("Xem trang trường →", "View school page →")}</span>'
            cards.append(f'<a class="{cls}" href="{sc["href"]}">{inner}</div></a>')""",
  """            inner += f'<span class="more">{T("Xem trang web của trường →", "Visit school website →")}</span>'
            tgt = ' target="_blank" rel="noopener"' if sc.get('ext') else ''
            cards.append(f'<a class="{cls}" href="{sc["href"]}"{tgt}>{inner}</div></a>')"""),
 ("['Wichita State University', T('Hoa Kỳ', 'United States'), T('Đại học', 'University'), na],", "['Wichita State University', 'Kansas', T('Đại học', 'University'), na],"),
]
for o, n in R:
    assert o in t, o[:60]; t = t.replace(o, n)
p.write_text(t)
import ast; ast.parse(t); print('ok')
