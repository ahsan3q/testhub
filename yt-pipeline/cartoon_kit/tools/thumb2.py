# thumb2.py - CTR-focused thumbnail renderer (real frames only, no AI imagery).
# usage: thumb2.py cfg.json out.jpg
#
# Rules baked in (see yt-pipeline/RESEARCH_2027-01.md):
#  * 1280x720, ONE idea, max ~4 words of text, never repeat the video title.
#  * Frames are auto-cleaned: letterbox removed, upscaled (LANCZOS), auto-levels,
#    brightness lifted to a bright-key target, saturation +, unsharp mask.
#  * Text: Anton, white with ONE yellow keyword, 10px black stroke + soft shadow,
#    placed on the darkest/least busy band, readable at 168x94.
#
# cfg keys:
#  "layout": "legends" | "hero" | "triptych" | "cards"
#  "lines": [["¿QUÉ TAN", "w"], ["BUENO ERA?", "y"]]   (colour w=white y=yellow r=red)
#  "text_pos": "bottom" | "top" | "left" | "right"     (default bottom)
#  "size": 120                                          (font px, auto-shrinks to fit)
#  legends : "left":{img,cx,cy,zoom}, "right":{...}, "inset":{...}, "inset_color":[60,255,90]
#  hero    : "img":{...}, optional "arrow":[x1,y1,x2,y2], "circle":[cx,cy,r]
#  triptych: "panels":[{img,cx,cy,zoom,"word":"ELLOS","wc":"w|r"} x3], "band":"white"
#  cards   : "bg":[r,g,b], "cards":[{img,cx,cy,zoom,"x","y","w","h","rot","label"}], rays:true
#  common  : "arrow":[x1,y1,x2,y2], "circle":[cx,cy,r], "badge":{"t":"1934","x":..,"y":..}
import sys, json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps, ImageStat

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
COL = {"w": (255, 255, 255), "y": (255, 221, 0), "r": (255, 40, 40), "g": (60, 255, 90), "k": (0, 0, 0)}


def deletterbox(im):
    g = ImageOps.grayscale(im); w, h = g.size
    px = g.load()
    def dark_row(y): return sum(px[x, y] for x in range(0, w, max(1, w // 64))) / len(range(0, w, max(1, w // 64))) < 14
    def dark_col(x): return sum(px[x, y] for y in range(0, h, max(1, h // 64))) / len(range(0, h, max(1, h // 64))) < 14
    t, b, l, r = 0, h - 1, 0, w - 1
    while t < h // 3 and dark_row(t): t += 1
    while b > 2 * h // 3 and dark_row(b): b -= 1
    while l < w // 3 and dark_col(l): l += 1
    while r > 2 * w // 3 and dark_col(r): r -= 1
    return im.crop((l, t, r + 1, b + 1))


def clean(im, bright=0.52, sat=1.25):
    im = deletterbox(im.convert("RGB"))
    im = ImageOps.autocontrast(im, cutoff=1)
    mean = ImageStat.Stat(ImageOps.grayscale(im)).mean[0] / 255
    if mean < bright:  # lift shadows toward a bright-key look (gamma, not flat brightness)
        g = math.log(bright) / math.log(max(mean, 0.05))
        g = max(0.55, min(1.0, g))
        lut = [int(255 * ((i / 255) ** g)) for i in range(256)]
        im = im.point(lut * 3)
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    return im


def fit(spec, w, h):
    im = clean(Image.open(spec["img"]), spec.get("bright", 0.52), spec.get("sat", 1.25))
    z = spec.get("zoom", 1.0)
    s = max(w / im.width, h / im.height) * z
    im = im.resize((max(w, int(im.width * s) + 1), max(h, int(im.height * s) + 1)), Image.LANCZOS)
    cx, cy = spec.get("cx", 0.5) * im.width, spec.get("cy", 0.42) * im.height
    x0 = int(min(max(cx - w / 2, 0), im.width - w)); y0 = int(min(max(cy - h / 2, 0), im.height - h))
    im = im.crop((x0, y0, x0 + w, y0 + h))
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=140, threshold=2))
    if spec.get("flip"): im = ImageOps.mirror(im)
    return im


def font(sz): return ImageFont.truetype(FONT, sz)


def text_block(img, lines, pos="bottom", size=120, box=None):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box or (40, 0, W - 40, H)
    maxw = x1 - x0
    sz = size
    while sz > 50:
        f = font(sz)
        widths = [d.textlength(t, font=f) for t, _ in lines]
        if max(widths) <= maxw: break
        sz -= 4
    f = font(sz)
    cap = -d.textbbox((0, 0), "ÉH", font=f, anchor="ls")[1]      # accent-aware cap height
    lh = int(sz * 0.98); n = len(lines)
    if pos == "bottom": base0 = y1 - 34 - (n - 1) * lh
    elif pos == "top": base0 = y0 + 18 + cap
    else: base0 = (y0 + y1) // 2 - ((n - 1) * lh) // 2 + cap // 2
    def xy(i, t):
        tw = d.textlength(t, font=f)
        tx = (x0 + x1 - tw) / 2 if pos in ("bottom", "top", "center") else x0
        return tx, base0 + i * lh
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for i, (t, c) in enumerate(lines):
        tx, ty = xy(i, t)
        sd.text((tx + 8, ty + 10), t, font=f, anchor="ls", fill=(0, 0, 0, 200), stroke_width=12, stroke_fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(8)); img.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(img)
    for i, (t, c) in enumerate(lines):
        tx, ty = xy(i, t)
        d.text((tx, ty), t, font=f, anchor="ls", fill=COL.get(c, c if isinstance(c, tuple) else COL["w"]), stroke_width=max(6, sz // 12), stroke_fill=(0, 0, 0))


def grad(img, side="bottom", strength=0.75, frac=0.45):
    ov = Image.new("L", (W, H), 0); p = ov.load(); n = int(H * frac)
    for y in range(n):
        a = int(255 * strength * (y / n) ** 1.6)
        yy = H - n + y if side == "bottom" else n - 1 - y
        for x in range(W): p[x, yy] = a
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), ov)


def arrow(img, a, color=(255, 30, 30)):
    x1, y1, x2, y2 = a; d = ImageDraw.Draw(img)
    ang = math.atan2(y2 - y1, x2 - x1); L = 74
    for wdt, col in ((40, (0, 0, 0)), (28, color)):
        d.line((x1, y1, x2 - L * 0.6 * math.cos(ang), y2 - L * 0.6 * math.sin(ang)), fill=col, width=wdt)
        pts = [(x2, y2), (x2 - L * math.cos(ang - 0.5), y2 - L * math.sin(ang - 0.5)), (x2 - L * math.cos(ang + 0.5), y2 - L * math.sin(ang + 0.5))]
        if wdt == 40: pts = [(x + 4 * math.cos(ang), y + 4 * math.sin(ang)) for x, y in pts]
        d.polygon(pts, fill=col)


def circle(img, c, color=(255, 30, 30)):
    cx, cy, r = c; d = ImageDraw.Draw(img)
    d.ellipse((cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3), outline=(0, 0, 0), width=16)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=10)


def badge(img, b):
    d = ImageDraw.Draw(img); f = font(b.get("size", 64)); t = b["t"]
    tw = d.textlength(t, font=f); x, y = b["x"], b["y"]; pad = 14
    d.rounded_rectangle((x, y, x + tw + 2 * pad, y + b.get("size", 64) * 1.25), 12, fill=tuple(b.get("bg", (230, 20, 20))), outline=(0, 0, 0), width=5)
    d.text((x + pad, y + 2), t, font=f, fill=(255, 255, 255))


def framed(img, spec, x, y, w, h, color, border=10, shadow=True):
    im = fit(spec, w, h)
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x + 10, y + 14, x + w + 2 * border + 10, y + h + 2 * border + 14), fill=(0, 0, 0, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(10)); img.paste(sh, (0, 0), sh)
    ImageDraw.Draw(img).rectangle((x, y, x + w + 2 * border, y + h + 2 * border), fill=tuple(color))
    img.paste(im, (x + border, y + border))


def card(img, spec):
    w, h = spec["w"], spec["h"]; b = spec.get("border", 14)
    im = fit(spec, w, h)
    c = Image.new("RGBA", (w + 2 * b, h + 2 * b), (255, 255, 255, 255)); c.paste(im, (b, b))
    c = c.rotate(spec.get("rot", 0), resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (0, 0), c.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(12))
    img.paste(sh, (spec["x"] + 12, spec["y"] + 16), sh); img.paste(c, (spec["x"], spec["y"]), c)
    if spec.get("label"):
        badge(img, {"t": spec["label"], "x": spec["x"] + 20, "y": spec["y"] + 10, "size": 56})


def rays(img, color, cx=W // 2, cy=H // 2):
    base = Image.new("RGB", (W, H), tuple(color)); d = ImageDraw.Draw(base)
    light = tuple(min(255, int(v * 1.25 + 25)) for v in color)
    for k in range(0, 360, 20):
        a1, a2 = math.radians(k), math.radians(k + 10)
        d.polygon([(cx, cy), (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1)), (cx + 2000 * math.cos(a2), cy + 2000 * math.sin(a2))], fill=light)
    img.paste(base.filter(ImageFilter.GaussianBlur(2)))
    # vignette
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-300, -250, W + 300, H + 250), fill=255)
    v = ImageOps.invert(v.filter(ImageFilter.GaussianBlur(160)))
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), v.point(lambda p: int(p * 0.6)))


def main():
    C = json.load(open(sys.argv[1])); L = C.get("layout", "hero")
    img = Image.new("RGB", (W, H), "black")
    lines = [tuple(x) for x in C.get("lines", [])]
    pos = C.get("text_pos", "bottom"); size = C.get("size", 124)
    if L == "legends":
        img.paste(fit(C["left"], W // 2, H), (0, 0)); img.paste(fit(C["right"], W // 2, H), (W // 2, 0))
        ImageDraw.Draw(img).rectangle((W // 2 - 3, 0, W // 2 + 2, H), fill="white")
        grad(img, "bottom", 0.8, 0.42)
        iw, ih = C.get("inset_w", 300), C.get("inset_h", 330)
        framed(img, C["inset"], W // 2 - iw // 2 - 10, C.get("inset_y", 36), iw, ih, C.get("inset_color", (60, 255, 90)), 10)
        text_block(img, lines, "bottom", size, (60, 0, W - 60, H))
    elif L == "hero":
        img.paste(fit(C["img"], W, H), (0, 0))
        if pos in ("bottom", "top"): grad(img, pos, 0.8, 0.45)
        box = {"left": (40, 40, W // 2, H - 40), "right": (W // 2 + 20, 40, W - 40, H - 40)}.get(pos, (50, 0, W - 50, H))
        text_block(img, lines, "center" if pos in ("left", "right") else pos, size, box)
    elif L == "triptych":
        band = C.get("band", "white"); bh = C.get("band_h", 150)
        pw = W // 3
        for i, p in enumerate(C["panels"]):
            img.paste(fit(p, pw - 4, H - bh), (i * pw + 2, bh))
        d = ImageDraw.Draw(img); d.rectangle((0, 0, W, bh), fill=band)
        for i in (1, 2): d.rectangle((i * pw - 3, 0, i * pw + 3, H), fill=(0, 0, 0))
        for i, p in enumerate(C["panels"]):
            f = font(C.get("size", 118)); t = p["word"]; tw = d.textlength(t, font=f)
            col = COL.get(p.get("wc", "k"), COL["k"]) if band == "white" else COL.get(p.get("wc", "w"))
            d.text((i * pw + (pw - tw) / 2, 6), t, font=f, fill=col, stroke_width=(0 if p.get("wc", "k") == "k" else 3) if band == "white" else 8, stroke_fill=(0, 0, 0))
    elif L == "cards":
        rays(img, C.get("bg", (220, 30, 30)))
        for cs in C["cards"]: card(img, cs)
        tb = C.get("text_box")
        if lines: text_block(img, lines, C.get("text_pos", "bottom"), size, tuple(tb) if tb else None)
    if C.get("arrow"): arrow(img, C["arrow"])
    if C.get("circle"): circle(img, C["circle"])
    if C.get("badge"): badge(img, C["badge"])
    img.save(sys.argv[2], quality=92)
    img.resize((168, 94), Image.LANCZOS).save(sys.argv[2].replace(".jpg", "_mobile.png"))


if __name__ == "__main__":
    main()
