"""Generate Kalbe raster assets for the Plane fork from the source logo PNG.
Usage: python -I gen_assets.py <fork root>
"""
import math
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(sys.argv[1])
SRC = Image.open(ROOT / "branding/kalbe-logo-source.png").convert("RGBA")
MARK = SRC.crop(SRC.getchannel("A").crop((0, 0, 300, SRC.height)).getbbox())  # figures only
LOCKUP = SRC.crop(SRC.getchannel("A").getbbox())
WHITE = (255, 255, 255, 255)


def fit(img, w, h, frac=1.0):
    s = min(w * frac / img.width, h * frac / img.height)
    return img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)


def canvas(w, h, img, frac, bg=(0, 0, 0, 0)):
    c = Image.new("RGBA", (w, h), bg)
    m = fit(img, w, h, frac)
    c.alpha_composite(m, ((w - m.width) // 2, (h - m.height) // 2))
    return c


def save(img, rel, **kw):
    p = ROOT / rel
    assert p.exists(), f"missing target {rel}"  # only replace files that already exist
    img.save(p, **kw)
    print("wrote", rel, img.size)


for app in ("web", "space", "admin"):
    fav = f"apps/{app}/app/assets/favicon"
    save(canvas(16, 16, MARK, 1.0), f"{fav}/favicon-16x16.png")
    save(canvas(32, 32, MARK, 0.96), f"{fav}/favicon-32x32.png")
    canvas(48, 48, MARK, 0.94).save(ROOT / f"{fav}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    print("wrote", f"{fav}/favicon.ico")
    save(canvas(180, 180, MARK, 0.72, WHITE), f"{fav}/apple-touch-icon.png")
    for s in (192, 512):
        save(canvas(s, s, MARK, 0.72, WHITE), f"apps/{app}/public/favicon/android-chrome-{s}x{s}.png")

for s in (180, 512):
    save(canvas(s, s, MARK, 0.72, WHITE), f"apps/web/app/assets/icons/icon-{s}x{s}.png")
for s in (192, 348, 512):
    save(canvas(s, s, MARK, 0.72, WHITE), f"apps/web/public/icons/icon-{s}x{s}.png")

# Spinner: the mark "breathes" (scale 88%..100%), 24 frames x 50 ms, flattened on the theme
# background so GIF's 1-bit transparency leaves no halo.
W, H, N = 552, 308, 24


def fit_pal(bg):
    f = Image.new("RGBA", (W, H), bg + (255,))
    m = fit(MARK, W, H, 0.80)
    f.alpha_composite(m, ((W - m.width) // 2, (H - m.height) // 2))
    return f.convert("RGB").quantize(colors=64, method=Image.Quantize.MEDIANCUT)


for theme, bg in (("light", (255, 255, 255)), ("dark", (25, 25, 25))):
    frames = []
    for i in range(N):
        k = 0.88 + 0.12 * (0.5 - 0.5 * math.cos(2 * math.pi * i / N))
        f = Image.new("RGBA", (W, H), bg + (255,))
        m = fit(MARK, W, H, 0.80 * k)
        f.alpha_composite(m, ((W - m.width) // 2, (H - m.height) // 2))
        rgb = f.convert("RGB")
        # one shared palette (from the widest frame), so the background index is the same in every frame
        pal = pal if i else fit_pal(bg)
        frames.append(rgb.quantize(palette=pal, dither=Image.Dither.NONE))
    tidx = frames[0].getpixel((0, 0))
    for app in ("web", "space", "admin"):
        out = ROOT / f"apps/{app}/app/assets/images/logo-spinner-{theme}.gif"
        assert out.exists()
        frames[0].save(out, save_all=True, append_images=frames[1:], duration=50, loop=0,
                       disposal=2, transparency=tidx, optimize=False)
        print("wrote", out.relative_to(ROOT))

# "Instance not ready" page: logo + faint background mark
save(canvas(561, 312, MARK, 0.92), "apps/web/app/assets/auth/gradient-logo.webp", lossless=True)
bgmark = canvas(1080, 672, MARK, 0.95)
bgmark.putalpha(bgmark.getchannel("A").point(lambda a: a * 18 // 100))
save(bgmark, "apps/web/app/assets/auth/gradient-bg-logo.webp", lossless=True)

# Social preview and email logo
save(canvas(1201, 631, LOCKUP, 0.55, WHITE).convert("RGB"), "apps/web/app/assets/og-image.png")
save(fit(LOCKUP, 10000, 368), "apps/api/plane/static/logos/Logo.png")
