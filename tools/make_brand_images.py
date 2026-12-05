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

from PIL import Image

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


def make_og_default(logo: Image.Image, dest: Path, logo_h: int = LOGO_H) -> Path:
    logo = _rgb(logo)
    w = max(1, int(round(logo.width * (logo_h / logo.height))))
    fitted = logo.resize((w, logo_h), Image.Resampling.LANCZOS)
    canvas = Image.new('RGB', (OG_W, OG_H), 'white')
    canvas.paste(fitted, ((OG_W - w) // 2, (OG_H - logo_h) // 2))
    dest.parent.mkdir(parents=True, exist_ok=True)
    for q in (85, 80, 75, 70, 65):
        canvas.save(dest, 'JPEG', quality=q, optimize=True, progressive=True)
        if dest.stat().st_size <= OG_MAX_BYTES:
            break
    else:
        raise SystemExit(f'{dest} is {dest.stat().st_size} bytes; could not stay under {OG_MAX_BYTES}')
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
