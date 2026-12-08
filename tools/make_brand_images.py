#!/usr/bin/env python3
"""Generate link-preview, JSON-LD, and touch-icon assets from the official round logo.

Source: src/brand/pn-round-logo.jpg (Phuong's stamp-style circular logo).
Writes:
  src/static/icons/og-default.jpg          1200x630, logo ~560px tall, centered on white
  src/static/icons/icon-512.png            512x512 square (JSON-LD logo)
  src/static/icons/apple-touch-icon.png    180x180
  src/static/icons/favicon-32.png
  src/static/icons/favicon.ico             16/32/48
The header wordmark (src/static/img/logo.svg) is left unchanged.

Can also write directly into a build output directory (see write_brand_images).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC_LOGO = ROOT / 'src/brand/pn-round-logo.jpg'
ICONS = ROOT / 'src/static/icons'
OG_W, OG_H, LOGO_H = 1200, 630, 560
OG_MAX_BYTES = 300_000


def _rgb(im: Image.Image) -> Image.Image:
    if im.mode == 'RGB':
        return im
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        bg = Image.new('RGB', im.size, 'white')
        rgba = im.convert('RGBA')
        bg.paste(rgba, mask=rgba.split()[-1])
        return bg
    return im.convert('RGB')



def _font(name):
    import glob
    hits = sorted(glob.glob(f'/usr/share/fonts/**/{name}', recursive=True))
    return hits[0] if hits else None

def make_og_default(logo: Image.Image, dest: Path, logo_h: int = 420) -> Path:
    """1200x630 default share image: round logo on navy #002868 + brand name (WB-15b)."""
    logo = _rgb(logo).resize((logo_h, logo_h), Image.Resampling.LANCZOS)
    mask = Image.new('L', (logo_h, logo_h), 0)
    ImageDraw.Draw(mask).ellipse((2, 2, logo_h - 2, logo_h - 2), fill=255)
    canvas = Image.new('RGB', (OG_W, OG_H), '#002868')
    canvas.paste(logo, (70, (OG_H - logo_h) // 2), mask)
    d = ImageDraw.Draw(canvas)
    bold = _font('BeVietnamPro-Bold.ttf')
    reg = _font('BeVietnamPro-Regular.ttf') or bold
    x = 545
    d.text((x, 205), 'Du Học Cùng Con', font=ImageFont.truetype(bold, 62) if bold else ImageFont.load_default(), fill='white')
    d.rectangle((x, 298, x + 90, 306), fill='#D0102B')
    f2 = ImageFont.truetype(bold, 31) if bold else ImageFont.load_default()
    f3 = ImageFont.truetype(reg, 26) if reg else ImageFont.load_default()
    d.text((x, 330), 'PN Immigration & Education Services', font=f2, fill=(235, 240, 250))
    d.text((x, 386), 'www.duhoccungcon.com', font=f3, fill=(190, 206, 230))
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest, 'JPEG', quality=88, optimize=True, progressive=True)
    return dest


def make_square(logo: Image.Image, size: int) -> Image.Image:
    return _rgb(logo).resize((size, size), Image.Resampling.LANCZOS)


def write_brand_images(logo_path: Path | None = None, og_path: Path | None = None,
                       icon512: Path | None = None, apple: Path | None = None,
                       fav32: Path | None = None, favico: Path | None = None) -> dict:
    logo_path = Path(logo_path or SRC_LOGO)
    og_path = Path(og_path or (ICONS / 'og-default.jpg'))
    icon512 = Path(icon512 or (ICONS / 'icon-512.png'))
    apple = Path(apple or (ICONS / 'apple-touch-icon.png'))
    fav32 = Path(fav32 or (ICONS / 'favicon-32.png'))
    favico = Path(favico or (ICONS / 'favicon.ico'))
    if not logo_path.is_file():
        raise FileNotFoundError(f'round logo not found: {logo_path}')
    logo = Image.open(logo_path)
    make_og_default(logo, og_path)
    sq512 = make_square(logo, 512)
    icon512.parent.mkdir(parents=True, exist_ok=True)
    sq512.save(icon512, 'PNG', optimize=True)
    make_square(logo, 180).save(apple, 'PNG', optimize=True)
    make_square(logo, 32).save(fav32, 'PNG', optimize=True)
    favico.parent.mkdir(parents=True, exist_ok=True)
    make_square(logo, 256).save(favico, format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
    return {
        'og-default.jpg': og_path,
        'icon-512.png': icon512,
        'apple-touch-icon.png': apple,
        'favicon-32.png': fav32,
        'favicon.ico': favico,
    }


def main() -> None:
    written = write_brand_images()
    for name, path in written.items():
        im = Image.open(path)
        print(f'{name}: {im.format} {im.size} {path.stat().st_size} bytes')


if __name__ == '__main__':
    main()
