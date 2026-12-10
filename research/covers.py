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


PAPER = (243, 236, 220)
INK = (26, 24, 22)
STAMP = (178, 34, 34)
CLIP_LABELS = {**LABELS, "CREDIBLE_RUMOUR": "Credible rumor"}


def _paper() -> Image.Image:
    """Newsprint: warm paper, fine grain, darker toward the edges."""
    import random
    rnd = random.Random(7)                                      # fixed seed: the same paper every time
    img = Image.new("RGB", (W, H), PAPER)
    px = img.load()
    for y in range(H):
        for x in range(W):
            n = rnd.randint(-9, 9)
            edge = min(x, y, W - 1 - x, H - 1 - y)
            v = int(max(0, 26 - edge) * .9)
            r, g, b = PAPER
            px[x, y] = (r + n - v, g + n - v, b + n - v - 4)
    return img.convert("RGBA")


def _clip_headline(draw, text: str, width: int, max_h: int):
    for size in range(84, 33, -3):
        font = _font("barlow-condensed-700.woff2", size)
        lines = _wrap(draw, text, font, width)
        lh = int(size * 1.0)
        if len(lines) <= 4 and lh * len(lines) <= max_h:
            return font, lines, lh
    lines = _wrap(draw, text, font, width)[:4]
    lines[-1] = lines[-1].rstrip(".,;:") + "…"
    return font, lines, lh


def render(meta: dict) -> Image.Image:
    """A clipping from Leonida's local paper: masthead, edition line, headline, a few columns of type."""
    bucket = meta.get("editorial_bucket", "BREAKING")
    img = _paper()
    d = ImageDraw.Draw(img)
    x0, x1 = PAD, W - PAD

    # masthead between double rules
    d.line([(x0, 40), (x1, 40)], fill=INK, width=3)
    d.line([(x0, 47), (x1, 47)], fill=INK, width=1)
    mf = _font("barlow-condensed-700.woff2", 64)
    name = "OPEN WORLD TIMES"
    d.text(((W - d.textlength(name, font=mf)) / 2, 50), name, font=mf, fill=INK)
    d.line([(x0, 126), (x1, 126)], fill=INK, width=1)
    d.line([(x0, 132), (x1, 132)], fill=INK, width=3)
    ef = _font("barlow-condensed-600.woff2", 22)
    section = meta.get("section") or "gaming"
    left = "THE LEONIDA DESK" if section == "leonida" else section.upper()
    right = "VICE CITY EDITION" if section == "leonida" else "LATE EDITION"
    d.text((x0, 140), left, font=ef, fill=INK)
    d.text((x1 - d.textlength(right, font=ef), 140), right, font=ef, fill=INK)
    mid = "ALL THE NEWS LEONIDA WILL ALLOW" if section == "leonida" else "GAMING · TECH · ENTERTAINMENT"
    d.text(((W - d.textlength(mid, font=ef)) / 2, 140), mid, font=ef, fill=INK)
    d.line([(x0, 172), (x1, 172)], fill=INK, width=1)

    # headline
    top, bottom = 196, H - 150
    font, lines, lh = _clip_headline(d, meta["title"].upper(), x1 - x0, bottom - top)
    y = top
    for line in lines:
        d.text((x0, y), line, font=font, fill=INK)
        y += lh

    # columns of grey "type" under a rule
    y = max(y + 18, H - 130)
    d.line([(x0, y), (x1, y)], fill=INK, width=1)
    cols, gap = 4, 28
    cw = (x1 - x0 - gap * (cols - 1)) / cols
    import random
    rnd = random.Random(len(meta["title"]))
    for c in range(cols):
        cx = x0 + c * (cw + gap)
        for ly in range(int(y) + 16, H - 34, 13):
            w = cw if rnd.random() > .15 else cw * rnd.uniform(.4, .8)
            d.line([(cx, ly), (cx + w, ly)], fill=(140, 132, 120), width=4)

    # verification label as a red stamp, when the post has one
    label = CLIP_LABELS.get(meta.get("verification_status") or "", "")
    if label:
        sf = _font("barlow-condensed-700.woff2", 40)
        text = label.upper()
        tw = int(d.textlength(text, font=sf))
        stamp = Image.new("RGBA", (tw + 40, 70), (0, 0, 0, 0))
        sd = ImageDraw.Draw(stamp)
        sd.rectangle([2, 2, tw + 37, 67], outline=STAMP + (220,), width=4)
        sd.text((20, 10), text, font=sf, fill=STAMP + (220,))
        stamp = stamp.rotate(-8, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(stamp, (W - PAD - stamp.width + 10, H - 130 - stamp.height // 2))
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
                                   "credit": "Open World Times", "generated": True}}
