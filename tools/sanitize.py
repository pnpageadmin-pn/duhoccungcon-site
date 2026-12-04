"""Convert Hostinger Website Builder rich-text / embed HTML into clean, semantic HTML."""
import re, html as H
from html.parser import HTMLParser

BLOCK = {'p','div','section','article','header','footer','h1','h2','h3','h4','h5','h6','ul','ol','li','blockquote','table','thead','tbody','tr','td','th','figure','main','aside','nav'}
DROP = {'style','script','svg','button','input','form','select','textarea','noscript','iframe','video','audio','canvas','head','title','meta','link'}
VOID = {'br','img','hr','meta','link','input','source','wbr'}
KEEP = {'p','br','h2','h3','h4','ul','ol','li','strong','em','a','blockquote','table','thead','tbody','tr','td','th','img'}
RENAME = {'b':'strong','i':'em','h1':'h2','h5':'h4','h6':'h4'}

class Node:
    def __init__(s, tag, attrs=None, parent=None):
        s.tag=tag; s.attrs=dict(attrs or []); s.children=[]; s.parent=parent

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.root=Node('root'); s.cur=s.root; s.iframes=[]
    def handle_starttag(s, tag, attrs):
        if tag=='iframe':
            s.iframes.append(dict(attrs).get('src',''))
        n=Node(tag, attrs, s.cur); s.cur.children.append(n)
        if tag not in VOID: s.cur=n
    def handle_startendtag(s, tag, attrs):
        n=Node(tag, attrs, s.cur); s.cur.children.append(n)
    def handle_endtag(s, tag):
        n=s.cur
        while n is not s.root and n.tag!=tag: n=n.parent
        if n is not s.root: s.cur=n.parent
    def handle_data(s, d): s.cur.children.append(d)
    def handle_comment(s, d): pass

def has_block(n):
    return any(isinstance(c, Node) and (c.tag in BLOCK) for c in n.children)

def esc(t): return H.escape(t, quote=False)

def render(n, ctx):
    out=[]
    for c in n.children:
        if isinstance(c, str):
            out.append(esc(c)); continue
        tag=RENAME.get(c.tag, c.tag)
        if c.tag in DROP: continue
        if c.tag=='code':
            out.append(render(c, ctx)); continue
        if tag in ('div','section','article','header','footer','figure','main','aside','nav','span','font','u','small','sup','sub','label','center','mark','s'):
            inner=render(c, ctx)
            if tag in ('div','section','article','header','footer','figure','main','aside','nav') and not has_block(c) and inner.strip():
                out.append(f'<p>{inner}</p>')
            else:
                out.append(inner)
            continue
        if tag=='a':
            href=(c.attrs.get('href') or '').strip()
            inner=render(c, ctx)
            href=ctx['link'](href) if href else ''
            if href and inner.strip():
                ext = href.startswith('http') and 'duhoccungcon' not in href
                rel=' target="_blank" rel="noopener"' if ext else ''
                out.append(f'<a href="{H.escape(href)}"{rel}>{inner}</a>')
            else:
                out.append(inner)
            continue
        if tag=='img':
            src=c.attrs.get('src') or ''
            r=ctx['img'](src, c.attrs.get('alt') or '')
            if r: out.append(r)
            continue
        if tag=='br': out.append('<br>'); continue
        if tag in KEEP:
            inner=render(c, ctx)
            out.append(f'<{tag}>{inner}</{tag}>')
            continue
        out.append(render(c, ctx))
    return ''.join(out)

JUNK = [
    r'\(\s*Gắn (?:link|liên kết)[^)]*\)\s*\.?',
    r'\(\s*Tại phần này, bạn gắn[^)]*\)\s*:?',
    r'\(\s*Add internal links[^)]*\)',
    r'Tắt slide \d+\s*--&gt;',
    r'--&gt;',
]
TYPO = [
    ('sastisfaction','satisfaction'),('Green Card filling','Green Card filing'),('filling services','filing services'),
    ('Study Aborad','Study Abroad'),('Genernal Inquires','General Inquiries'),('Where are your residing','Where do you currently live'),
    ('xây dụng','xây dựng'),('đối tấc','đối tác'),('nghi nhận','ghi nhận'),('liên hện','liên hệ'),('thơi gian','thời gian'),
    ('Du Học Cùng Cong','Du Học Cùng Con'),('Sumit','Submit'),('Trình bay','Trình bày'),('trươfng','trường'),
    ('trong năm năm 2026','trong năm 2026'),('Ho tline','Hotline'),('hôn thuê','hôn thê'),('info@duhoccungcon.co m','info@duhoccungcon.com'),
]

def clean_html(h):
    for pat in JUNK: h=re.sub(pat,'',h)
    for a,b in TYPO: h=h.replace(a,b)
    h=h.replace('\xa0',' ')
    # tidy whitespace & empties
    h=re.sub(r'[ \t\r\n]+',' ',h)
    h=re.sub(r'<(p|h2|h3|h4|li|strong|em)>\s*(?:<br>\s*)*</\1>','',h)
    h=re.sub(r'<p>\s*(<br>\s*)+','<p>',h); h=re.sub(r'(\s*<br>)+\s*</p>','</p>',h)
    h=re.sub(r'(<br>\s*){3,}','<br><br>',h)
    h=re.sub(r'>\s+<','> <',h)
    h=re.sub(r'\s*(</?(?:p|h2|h3|h4|ul|ol|li|blockquote|table|tr|td|th|thead|tbody)>)\s*',r'\1',h)
    h=re.sub(r'(</(?:p|h2|h3|h4|ul|ol|blockquote|table)>)',r'\1\n',h)
    for _ in range(3): h=re.sub(r'<(p|h2|h3|h4|li|strong|em)>\s*</\1>','',h)
    return h.strip()

def sanitize(raw, link=lambda h:h, img=lambda s,a:''):
    p=P(); p.feed(raw)
    out=render(p.root, {'link':link,'img':img})
    return clean_html(out), p.iframes
