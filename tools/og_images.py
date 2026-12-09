"""WB-19: per-page share images (og:image / twitter:image).

Runs as a post-processing step after all pages are rendered:
- Homepage VI (/) and EN (/en/) always use the logo image /assets/og-default.jpg.
- Every other page uses the FIRST content image in <main>: <img> elements inside links
  (related-post cards, news cards, school cards), SVG files and partner logos are skipped.
- A share image the page already sets explicitly is kept only if it is 1200x630 and is the
  same as / derived from that first image (e.g. the custom year-review and S.J.Res.213 og jpgs).
- Otherwise a 1200x630 JPG is generated from the first image into /assets/og/<stem>.jpg
  (near-1.91:1 images are cropped to fill; others are fitted whole over a blurred, navy-tinted
  copy of themselves).
- No content image -> /assets/og-default.jpg.
"""
import html as H
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

OG_W, OG_H = 1200, 630
NAVY = (0, 40, 104)
CROP_TOL = 0.10          # aspect within 10% of 1.91:1 -> crop to fill
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'area', 'base', 'col', 'embed', 'param', 'track', 'wbr'}
HOME_PATHS = {'/', '/en/'}


class _MainImgs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.imgs, self.inmain = [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'main':
            self.inmain = True
        if tag == 'img' and self.inmain:
            self.imgs.append((a, list(self.stack)))
        if tag not in VOID:
            self.stack.append((tag, a.get('class', '') or ''))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack:
            self.stack.pop()

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag == 'main':
            self.inmain = False


def _largest_variant(a):
    best, bw = a.get('src', ''), -1
    for part in (a.get('srcset') or '').split(','):
        bits = part.strip().split()
        if not bits:
            continue
        w = int(bits[1][:-1]) if len(bits) > 1 and bits[1].endswith('w') and bits[1][:-1].isdigit() else 0
        if w > bw:
            best, bw = bits[0], w
    return best or a.get('src', '')


def first_content_image(doc):
    """Return (src, alt) of the first content <img> in <main>, or None."""
    p = _MainImgs()
    p.feed(doc)
    for a, anc in p.imgs:
        src = _largest_variant(a)
        if not src or urlparse(src).path.lower().endswith('.svg'):
            continue
        if any(t == 'a' for t, _ in anc):          # cards linking to other pages (related posts, news list, school logos)
            continue
        if any('partner-logo' in c for _, c in anc):
            continue
        return src, a.get('alt', '')
    return None


def _local(out: Path, url: str):
    path = unquote(urlparse(H.unescape(url)).path)
    if path.startswith('/'):
        path = path[1:]
    return out / path


def _stem(src: str) -> str:
    name = Path(unquote(urlparse(src).path)).stem
    return re.sub(r'-\d{2,4}$', '', name)


def _rgb(im):
    from PIL import Image
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        bg = Image.new('RGB', im.size, 'white')
        rgba = im.convert('RGBA')
        bg.paste(rgba, mask=rgba.split()[-1])
        return bg
    return im.convert('RGB')


def make_og(src_path: Path, dest: Path):
    from PIL import Image, ImageFilter
    W, H = OG_W, OG_H
    with Image.open(src_path) as raw:
        im = _rgb(raw)
    r = im.width / im.height
    if abs(r - W / H) / (W / H) <= CROP_TOL:
        k = max(W / im.width, H / im.height)
        c = im.resize((max(W, round(im.width * k)), max(H, round(im.height * k))), Image.LANCZOS)
        left, top = (c.width - W) // 2, (c.height - H) // 2
        out = c.crop((left, top, left + W, top + H))
        mode = 'crop'
    else:
        k = max(W / im.width, H / im.height)
        bg = im.resize((max(W, round(im.width * k)), max(H, round(im.height * k))), Image.LANCZOS)
        left, top = (bg.width - W) // 2, (bg.height - H) // 2
        bg = bg.crop((left, top, left + W, top + H)).filter(ImageFilter.GaussianBlur(28))
        bg = Image.blend(bg, Image.new('RGB', (W, H), NAVY), 0.45)
        k2 = min(W / im.width, H / im.height)
        fg = im.resize((max(1, round(im.width * k2)), max(1, round(im.height * k2))), Image.LANCZOS)
        bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
        out, mode = bg, 'fit'
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.save(dest, 'JPEG', quality=86, optimize=True, progressive=True)
    return mode


def _similarity(og_path: Path, src_path: Path) -> float:
    """Mean abs gray diff between the part of og occupied by src (contain-fitted, centred) and src."""
    from PIL import Image, ImageChops
    with Image.open(og_path) as o, Image.open(src_path) as s:
        o, s = _rgb(o), _rgb(s)
        W, H = o.size
        k = min(W / s.width, H / s.height)
        fg = s.resize((max(1, round(s.width * k)), max(1, round(s.height * k))))
        left, top = (W - fg.width) // 2, (H - fg.height) // 2
        oc = o.crop((left, top, left + fg.width, top + fg.height))
        g1 = oc.convert('L').resize((64, 64))
        g2 = fg.convert('L').resize((64, 64))
        h = ImageChops.difference(g1, g2).histogram()
        return sum(i * c for i, c in enumerate(h)) / sum(h)


def _meta(doc, prop):
    m = re.search(r'<meta[^>]*(?:property|name)="%s"[^>]*content="([^"]*)"' % re.escape(prop), doc)
    return H.unescape(m.group(1)) if m else ''


def _set_meta(doc, prop, value):
    pat = re.compile(r'(<meta[^>]*(?:property|name)="%s"[^>]*content=")([^"]*)(")' % re.escape(prop))
    return pat.sub(lambda m: m.group(1) + H.escape(value, quote=True) + m.group(3), doc)


def apply(out: Path, pages, base_url: str, file_ver, brand_alt: str):
    """pages: list of (path, lang, ...). Returns report list of dicts."""
    report = []
    gen_cache = {}
    for entry in pages:
        path = entry[0]
        f = out / path.lstrip('/') / 'index.html' if path.endswith('/') else out / path.lstrip('/')
        if not f.is_file():
            continue
        doc = f.read_text()
        cur = _meta(doc, 'og:image')
        cur_file = _local(out, cur) if cur else None
        decision, chosen, alt = None, None, None

        if path in HOME_PATHS:
            chosen, decision = out / 'assets/og-default.jpg', 'logo (homepage)'
            alt = brand_alt
        else:
            first = first_content_image(doc)
            if not first:
                chosen, decision = out / 'assets/og-default.jpg', 'fallback (no content image)'
                alt = brand_alt
            else:
                src, alt = first
                src_file = _local(out, src)
                keep = False
                if cur_file and cur_file.is_file() and cur_file.name != 'og-default.jpg':
                    from PIL import Image
                    with Image.open(cur_file) as ci:
                        is_std = ci.size == (OG_W, OG_H)
                    if is_std and src_file.is_file() and _similarity(cur_file, src_file) < 6.0:
                        keep = True
                if keep:
                    chosen, decision = cur_file, 'kept explicit (derived from first image)'
                    alt = _meta(doc, 'og:image:alt') or alt
                else:
                    stem = _stem(src)
                    dest = out / 'assets/og' / f'{stem}.jpg'
                    if stem not in gen_cache:
                        gen_cache[stem] = make_og(src_file, dest)
                    chosen = dest
                    decision = f'first image ({gen_cache[stem]})'
                    if not alt:
                        alt = brand_alt
        rel = chosen.relative_to(out).as_posix()
        url = f'{base_url}/{rel}?v={file_ver(chosen)}'
        old = cur
        for prop in ('og:image', 'og:image:secure_url', 'twitter:image'):
            doc = _set_meta(doc, prop, url)
        doc = _set_meta(doc, 'og:image:type', 'image/jpeg')
        doc = _set_meta(doc, 'og:image:width', str(OG_W))
        doc = _set_meta(doc, 'og:image:height', str(OG_H))
        doc = _set_meta(doc, 'og:image:alt', alt)
        doc = _set_meta(doc, 'twitter:image:alt', alt)
        if old and old != url:
            # NewsArticle JSON-LD image mirrors the share image
            doc = doc.replace(f'"url": "{old}", "width"', f'"url": "{url}", "width"')
            doc = re.sub(r'("image": \{"@type": "ImageObject", "url": "%s", "width": )\d+(, "height": )\d+' % re.escape(url),
                         lambda m: f'{m.group(1)}{OG_W}{m.group(2)}{OG_H}', doc)
        f.write_text(doc)
        report.append({'path': path, 'decision': decision, 'og': '/' + rel, 'old': old.split('?')[0].replace(base_url, '')})
    return report
