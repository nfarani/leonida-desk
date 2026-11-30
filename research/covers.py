"""COVERS: a 1200x630 share image for every article, drawn locally from its front matter.

No model, no network, no third-party picture: a fixed template (section, headline, label, brand) in
the site's own fonts and colours, so link previews on social platforms are never blank. A cover the
editor supplied (their own screenshot, a cleared press image) is never replaced: generated covers
carry `generated: true` in `hero_media`, and only those are redrawn.
"""
from __future__ import annotations

import io
from functools import lru_cache
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parent.parent / "site" / "public" / "fonts"
W, H = 1200, 630
PAD = 72
BRAND = (255, 225, 77)

# Mirrors the .cover gradients in site/src/styles/global.css
GRADIENTS = {
    "BREAKING": ["#7a0f1f", "#d7263d", "#ff7a45"],
    "DISCOVERY": ["#2b1a55", "#7a4bc4", "#c08cff"],
    "EXPLAINER": ["#0b2a5c", "#1f6fd6", "#58b6ff"],
    "EVERGREEN": ["#073b33", "#0e8f6e", "#5fd6a8"],
}
GAME_GRADIENTS = {"gta-vi": ["#3a0f5c", "#e0257d", "#ff9a3d"]}
SECTIONS = {"BREAKING": "News", "DISCOVERY": "Discoveries", "EXPLAINER": "Explainers", "EVERGREEN": "Guides"}
LABELS = {"CONFIRMED": "Confirmed", "HIGH_CONFIDENCE_REPORT": "High-confidence report",
          "CREDIBLE_RUMOUR": "Credible rumour", "COMMUNITY_DISCOVERY": "Community discovery",
          "THEORY": "Theory", "SPECULATION": "Speculation", "FALSE_OR_DEBUNKED": "False / debunked"}


@lru_cache(maxsize=None)
def _font_bytes(name: str) -> bytes:
    """The site's WOFF2 fonts, decompressed once for Pillow."""
    f = TTFont(FONTS / name)
    f.flavor = None
    buf = io.BytesIO()
    f.save(buf)
    return buf.getvalue()


def _font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(io.BytesIO(_font_bytes(name)), size)


def _rgb(h: str) -> tuple[int, int, int]:
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def _background(stops: list[str]) -> Image.Image:
    """135-degree three-stop gradient with the cover's diagonal stripes and a dark foot for the text."""
    cols = [_rgb(c) for c in stops]
    grad = Image.new("RGB", (W + H, 1))
    n = W + H - 1
    for x in range(W + H):
        t = x / n
        a, b, u = (cols[0], cols[1], t / .5) if t < .5 else (cols[1], cols[2], (t - .5) / .5)
        grad.putpixel((x, 0), tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    # each pixel takes the gradient value at x + y: a 45-degree diagonal
    img = Image.new("RGB", (W, H))
    for y in range(H):
        img.paste(grad.crop((y, 0, y + W, 1)), (0, y))
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    for x in range(-H, W + H, 34):
        d.line([(x, H), (x + int(H * .47), 0)], fill=(255, 255, 255, 16), width=3)
    for y in range(H // 3, H):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (y - H // 3) / (H - H // 3))))
    return Image.alpha_composite(img.convert("RGBA"), over)


def _wrap(draw: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + ([cur] if cur else [])


def _headline(draw, text: str, width: int, max_h: int) -> tuple[ImageFont.FreeTypeFont, list[str], int]:
    """The largest size at which the headline fits in four lines and the space available."""
    for size in range(96, 39, -4):
        font = _font("barlow-condensed-700.woff2", size)
        lines = _wrap(draw, text, font, width)
        lh = int(size * .98)
        if len(lines) <= 4 and lh * len(lines) <= max_h:
            return font, lines, lh
    lines = _wrap(draw, text, font, width)[:4]
    lines[-1] = lines[-1].rstrip(".,;:") + "…"
    return font, lines, lh


def render(meta: dict) -> Image.Image:
    bucket = meta.get("editorial_bucket", "BREAKING")
    img = _background(GAME_GRADIENTS.get(meta.get("game") or "", GRADIENTS.get(bucket, GRADIENTS["BREAKING"])))
    d = ImageDraw.Draw(img)

    # section pill, top left
    pill = _font("barlow-condensed-700.woff2", 30)
    sec = SECTIONS.get(bucket, "News").upper()
    tw = d.textlength(sec, font=pill)
    d.rounded_rectangle([PAD, PAD, PAD + tw + 28, PAD + 46], radius=5, fill=(0, 0, 0, 115))
    d.text((PAD + 14, PAD + 6), sec, font=pill, fill="white")

    # verification label, top right: the label travels with the picture
    label = LABELS.get(meta.get("verification_status", ""), "")
    if label:
        lf = _font("barlow-condensed-600.woff2", 30)
        lw = d.textlength(label.upper(), font=lf)
        d.rounded_rectangle([W - PAD - lw - 28, PAD, W - PAD, PAD + 46], radius=5, fill=(255, 255, 255, 235))
        d.text((W - PAD - lw - 14, PAD + 6), label.upper(), font=lf, fill=(15, 18, 24))

    # brand, bottom left
    bf = _font("barlow-condensed-700.woff2", 34)
    by = H - PAD - 34
    d.rounded_rectangle([PAD, by + 2, PAD + 8, by + 36], radius=2, fill=BRAND)
    d.text((PAD + 22, by - 2), "LEONIDA DESK", font=bf, fill="white")

    # headline, above the brand
    top, bottom = PAD + 46 + 40, by - 34
    font, lines, lh = _headline(d, meta["title"].upper(), W - 2 * PAD, bottom - top)
    y = bottom - lh * len(lines)
    for line in lines:
        d.text((PAD, y), line, font=font, fill="white")
        y += lh
    return img.convert("RGB")


def ensure_cover(meta: dict, out_dir: Path) -> dict:
    """Draw the article's cover into `out_dir` (served at /covers/) and return the front matter with
    `hero_media` pointing at it. An editor-supplied hero image (no `generated` flag) is left as it is."""
    hero = meta.get("hero_media")
    if hero and not hero.get("generated"):
        return meta
    path = Path(out_dir) / f"{meta['slug']}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    render(meta).save(path, optimize=True)
    return {**meta, "hero_media": {"src": f"/covers/{meta['slug']}.png", "alt": meta["title"],
                                   "credit": "Leonida Desk", "generated": True}}
