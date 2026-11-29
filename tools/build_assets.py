"""Draw the image assets for the Thor-Dex ES-DE theme.

All art is original and drawn procedurally with Pillow: device shells for the
system and gamelist views (per colour scheme), a scanline overlay, and a
Dex-entry card for every system.
Usage: python build_assets.py <theme dir>
"""
import math

import device_art
import systems_data
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
SS = 2  # supersampling factor for smooth shapes

# Screen shapes the theme supports, and the shell image size rendered for each. The 16:9 design is
# scaled uniformly to fit and the shell body fills the rest (bands above/below or at the sides).
RATIOS = {"16:9": (16, 9), "16:10": (16, 10), "3:2": (3, 2), "4:3": (4, 3), "5:3": (5, 3), "5:4": (5, 4),
          "8:7": (8, 7), "19.5:9": (19.5, 9), "20:9": (20, 9), "21:9": (21, 9)}


def ratio_dir(name):
    return name.replace(":", "x")


def ratio_size(name):
    a, b = RATIOS[name]
    return (W, round(W * b / a)) if a / b < W / H else (round(H * a / b), H)


def fit(out):
    """Uniform scale and offset that place the 1920x1080 design inside an out-sized screen."""
    k = min(out[0] / W, out[1] / H)
    return k, (out[0] - W * k) / 2, (out[1] - H * k) / 2

SCHEMES = {
    # AYN Thor "Rainbow": warm alabaster shell, charcoal glass, Super Famicom-colour accents
    "rainbow": dict(body=(226, 221, 210), body_hi=(242, 239, 232), body_lo=(204, 197, 184), line=(150, 143, 130),
                    bezel=(52, 54, 62), bezel_edge=(30, 31, 37), screen=(16, 18, 24), hinge=(186, 179, 166), stripe=True),
    "classic": dict(body=(206, 32, 41), body_hi=(232, 62, 64), body_lo=(150, 18, 28), line=(92, 10, 16),
                  bezel=(236, 233, 228), bezel_edge=(170, 166, 160), screen=(14, 26, 44), hinge=(120, 14, 22)),
    "midnight": dict(body=(34, 38, 52), body_hi=(56, 62, 82), body_lo=(18, 20, 30), line=(8, 9, 14),
                     bezel=(58, 64, 82), bezel_edge=(28, 31, 42), screen=(8, 14, 24), hinge=(22, 24, 34)),
}

TYPE_COLORS = {
    "HANDHELD": (247, 196, 46), "DUAL SCREEN": (99, 144, 240), "CONSOLE": (163, 62, 161),
    "HYBRID": (238, 129, 48), "APPS": (122, 199, 76), "PC": (110, 120, 140), "COLLECTION": (226, 52, 52),
    "COMPUTER": (86, 110, 160), "ARCADE": (214, 72, 52), "ENGINE": (60, 160, 150),
}

# Body colours for the generic drawings, so each maker's hardware reads differently.
MAKER_COLORS = {
    "Nintendo": (120, 122, 136), "Sega": (52, 56, 70), "Sony": (150, 154, 166), "Atari": (122, 84, 52),
    "Commodore": (206, 196, 170), "NEC": (226, 226, 230), "SNK": (40, 40, 44), "Microsoft": (60, 120, 60),
    "Bandai": (240, 160, 60), "Mattel": (150, 110, 70), "Coleco": (60, 60, 66), "Magnavox": (70, 70, 74),
    "Philips": (70, 70, 74), "Capcom": (40, 90, 170), "Panasonic": (60, 60, 66), "Amstrad": (60, 60, 66),
    "Apple": (214, 208, 188), "Fairchild": (150, 110, 70), "VTech": (240, 200, 60), "Epoch": (200, 60, 60),
    "Casio": (60, 60, 66), "Emerson": (90, 90, 96), "Bally": (210, 160, 80), "GCE": (40, 40, 44),
    "Funtech": (60, 100, 180), "Hartung": (90, 140, 90), "Watara": (60, 60, 66), "Bit Corporation": (80, 80, 86),
    "Creatronic": (230, 210, 70), "Tiger": (90, 120, 160), "Sammy": (180, 40, 40), "Taito": (40, 90, 170),
}
GENERIC_KINDS = {"console", "handheld_v", "handheld_h", "arcade"}

SYSTEMS = systems_data.systems() + [("_default", None, "", "COLLECTION", "", "", "dex")]


def font(core, name, size):
    return ImageFont.truetype(str(core / "fonts" / name), size)


def big(w, h, fill=(0, 0, 0, 0)):
    return Image.new("RGBA", (w * SS, h * SS), fill)


def down(im):
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def s(v):
    """Scale a number, a flat coordinate list, or a list of (x, y) points to supersampled space."""
    if isinstance(v, (list, tuple)):
        return [tuple(int(c * SS) for c in p) if isinstance(p, tuple) else int(p * SS) for p in v]
    return int(v * SS)


def vgrad(w, h, top, bottom):
    g = Image.new("RGBA", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        g.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)) + (255,))
    return g.resize((w, h))


def lens(d, cx, cy, r, ring=(245, 245, 245)):
    d.ellipse(s((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10)), fill=ring)
    d.ellipse(s((cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3)), fill=(30, 40, 60))
    for i in range(r, 0, -1):  # radial blue glass
        t = i / r
        col = (int(40 + 40 * (1 - t)), int(120 + 90 * (1 - t)), int(220 + 30 * (1 - t)))
        d.ellipse(s((cx - i, cy - i, cx + i, cy + i)), fill=col)
    d.ellipse(s((cx - r * 0.55, cy - r * 0.62, cx - r * 0.05, cy - r * 0.18)), fill=(255, 255, 255, 170))


def leds(d, x, y, r=15, gap=46):
    for i, col in enumerate([(235, 50, 50), (250, 205, 40), (70, 200, 90)]):
        cx = x + i * gap
        d.ellipse(s((cx - r - 3, cy_ := y - r - 3, cx + r + 3, y + r + 3)), fill=(40, 10, 12))
        d.ellipse(s((cx - r, y - r, cx + r, y + r)), fill=col)
        d.ellipse(s((cx - r * 0.55, y - r * 0.6, cx - r * 0.05, y - r * 0.15)), fill=(255, 255, 255, 150))


SFC = [(216, 52, 58), (242, 194, 48), (63, 163, 77), (46, 93, 180)]


def lid_line(d, c, y_left, x_break, y_right, out=(W, H)):
    """The Dex lid contour: flat, a diagonal step, then flat to the screen edges.
    Schemes with a stripe get four parallel lines in the Super Famicom button colours."""
    k, ox, oy = fit(out)

    def line(o, col):
        pts = [(0, y_left + o), (x_break + o * 0.4, y_left + o), (x_break + 140 + o * 0.4, y_right + o), (W, y_right + o)]
        pts = [(ox + x * k, oy + y * k) for x, y in pts]
        pts[0], pts[-1] = (0, pts[0][1]), (out[0], pts[-1][1])
        d.line(s(sum(pts, ())), fill=col, width=s(7 * k), joint="curve")

    if c.get("stripe"):
        for i, col in enumerate(SFC):
            line((i - 3) * 9, col)
    else:
        line(0, c["line"])


def translucent(base, fn):
    """Draw semi-transparent shapes on their own layer and blend them onto base."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    fn(ImageDraw.Draw(layer))
    base.alpha_composite(layer)


def shell(c, core, kind, out=(W, H)):
    """Device shell for one view, drawn at design size and scaled uniformly into an out-sized screen."""
    canvas = vgrad(out[0], out[1], c["body_hi"], c["body_lo"]).resize((out[0] * SS, out[1] * SS))
    translucent(canvas, lambda t: t.polygon(s([(0, 0), (out[0] * 0.55, 0), (out[0] * 0.25, out[1]), (0, out[1])]),
                                            fill=(255, 255, 255, 14)))
    if kind == "system":
        lid_line(ImageDraw.Draw(canvas, "RGBA"), c, 188, 760, 120, out)
    else:
        lid_line(ImageDraw.Draw(canvas, "RGBA"), c, 150, 860, 96, out)
    base = big(W, H)
    d = ImageDraw.Draw(base, "RGBA")
    if kind == "system":
        lens(d, 140, 92, 62)
        leds(d, 262, 58)
        # main screen bezel with the classic cut corner (bottom-left); sized to give the window centre stage
        x0, y0, x1, y1, cut = 90, 205, 1830, 1000, 90
        bez = [(x0 + 30, y0), (x1 - 30, y0), (x1, y0 + 30), (x1, y1), (x0 + cut, y1), (x0, y1 - cut), (x0, y0 + 30)]
        translucent(base, lambda t: t.polygon(s([(x + 6, y + 10) for x, y in bez]), fill=(0, 0, 0, 90)))
        d.polygon(s(bez), fill=c["bezel"], outline=c["bezel_edge"], width=s(4))
        d.ellipse(s((938, 218, 952, 232)), fill=(220, 40, 40))
        d.ellipse(s((968, 218, 982, 232)), fill=(220, 40, 40))
        d.rounded_rectangle(s((128, 245, 1792, 962)), radius=s(16), fill=c["screen"])
        d.ellipse(s((166, 970, 190, 994)), fill=(220, 40, 40), outline=(90, 10, 14), width=s(2))
    else:
        lens(d, 110, 75, 46)
        leds(d, 200, 48, r=12, gap=38)
        # left screen
        x0, y0, x1, y1, cut = 50, 190, 1180, 960, 70
        bez = [(x0 + 24, y0), (x1 - 24, y0), (x1, y0 + 24), (x1, y1), (x0 + cut, y1), (x0, y1 - cut), (x0, y0 + 24)]
        translucent(base, lambda t: t.polygon(s([(x + 6, y + 10) for x, y in bez]), fill=(0, 0, 0, 90)))
        d.polygon(s(bez), fill=c["bezel"], outline=c["bezel_edge"], width=s(4))
        d.ellipse(s((592, 202, 604, 214)), fill=(220, 40, 40))
        d.ellipse(s((626, 202, 638, 214)), fill=(220, 40, 40))
        d.rounded_rectangle(s((82, 226, 1148, 924)), radius=s(14), fill=c["screen"])
        d.ellipse(s((84, 932, 110, 958)), fill=(220, 40, 40))
        # hinge
        for i in range(5):
            d.rounded_rectangle(s((1204, 200 + i * 152, 1236, 330 + i * 152)), radius=s(10), fill=c["hinge"])
        # right LCD frame (the LCD colour itself is drawn by the theme so schemes can tint it)
        translucent(base, lambda t: t.rounded_rectangle(s((1260, 190 + 10, 1876, 960 + 10)), radius=s(22), fill=(0, 0, 0, 90)))
        d.rounded_rectangle(s((1260, 190, 1876, 960)), radius=s(22), fill=(24, 26, 30))
        # small lights on the right half
        for i, col in enumerate([(70, 200, 90), (250, 205, 40)]):
            d.ellipse(s((1790 + i * 40, 140, 1814 + i * 40, 164)), fill=col)
    k, ox, oy = fit(out)
    canvas.alpha_composite(base.resize((round(W * k * SS), round(H * k * SS)), Image.LANCZOS), (round(ox * SS), round(oy * SS)))
    return down(canvas).convert("RGB")


def scanlines():
    im = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
    for x in range(4):
        im.putpixel((x, 0), (0, 0, 0, 70))
    return im


# --------------------------------------------------------------- system drawings
def draw_device(kind, size, accent):
    w, h = size
    im = big(w, h)
    d = ImageDraw.Draw(im, "RGBA")
    cx, cy = w / 2, h / 2
    dark, mid, light, glass = (40, 44, 52), (120, 126, 138), (214, 214, 220), (130, 170, 90)

    def dpad(x, y, r, col=dark):
        d.rounded_rectangle(s((x - r, y - r / 3, x + r, y + r / 3)), radius=s(3), fill=col)
        d.rounded_rectangle(s((x - r / 3, y - r, x + r / 3, y + r)), radius=s(3), fill=col)

    def btns(x, y, r, cols=((180, 40, 70), (180, 40, 70))):
        d.ellipse(s((x - r, y, x + r, y + 2 * r)), fill=cols[0])
        d.ellipse(s((x + r * 1.3, y - r * 1.2, x + r * 3.3, y + r * 0.8)), fill=cols[1])

    if kind in ("gb", "gbc"):
        body = light if kind == "gb" else accent
        d.rounded_rectangle(s((cx - 95, cy - 150, cx + 95, cy + 150)), radius=s(18), fill=body, outline=dark, width=s(3))
        d.rounded_rectangle(s((cx - 75, cy - 130, cx + 75, cy - 20)), radius=s(10), fill=(70, 72, 90))
        d.rectangle(s((cx - 52, cy - 112, cx + 52, cy - 38)), fill=glass if kind == "gb" else (150, 200, 230))
        dpad(cx - 45, cy + 50, 24)
        btns(cx + 22, cy + 30, 14)
    elif kind == "gba":
        d.rounded_rectangle(s((cx - 190, cy - 80, cx + 190, cy + 80)), radius=s(60), fill=accent, outline=dark, width=s(3))
        d.rounded_rectangle(s((cx - 95, cy - 62, cx + 95, cy + 62)), radius=s(8), fill=(50, 52, 70))
        d.rectangle(s((cx - 78, cy - 48, cx + 78, cy + 48)), fill=(150, 200, 230))
        dpad(cx - 140, cy - 5, 24)
        btns(cx + 118, cy - 10, 13)
    elif kind in ("nds", "n3ds", "wiiu"):
        if kind == "wiiu":
            d.rounded_rectangle(s((cx - 190, cy - 95, cx + 190, cy + 95)), radius=s(40), fill=light, outline=dark, width=s(3))
            d.rectangle(s((cx - 110, cy - 70, cx + 110, cy + 70)), fill=(60, 140, 210))
            d.ellipse(s((cx - 168, cy - 50, cx - 132, cy - 14)), fill=dark)
            d.ellipse(s((cx + 132, cy - 50, cx + 168, cy - 14)), fill=dark)
            dpad(cx - 150, cy + 30, 16)
        else:
            wtop = 115 if kind == "nds" else 135
            d.rounded_rectangle(s((cx - wtop, cy - 165, cx + wtop, cy - 8)), radius=s(14), fill=mid, outline=dark, width=s(3))
            d.rectangle(s((cx - wtop + 25, cy - 145, cx + wtop - 25, cy - 30)), fill=(60, 140, 210))
            d.rounded_rectangle(s((cx - 125, cy + 2, cx + 125, cy + 160)), radius=s(14), fill=accent if kind == "n3ds" else light, outline=dark, width=s(3))
            d.rectangle(s((cx - 70, cy + 22, cx + 70, cy + 120)), fill=(60, 140, 210))
            dpad(cx - 100, cy + 75, 16)
            btns(cx + 90, cy + 60, 10)
    elif kind == "n64":
        d.rounded_rectangle(s((cx - 190, cy - 40, cx + 190, cy + 90)), radius=s(30), fill=dark)
        d.rounded_rectangle(s((cx - 80, cy - 80, cx + 80, cy - 30)), radius=s(8), fill=mid)
        for i, col in enumerate([(220, 50, 50), (60, 120, 220), (250, 200, 40), (60, 180, 90)]):
            d.ellipse(s((cx - 150 + i * 92, cy + 30, cx - 120 + i * 92, cy + 60)), fill=col)
    elif kind == "gc":
        d.rounded_rectangle(s((cx - 130, cy - 120, cx + 130, cy + 140)), radius=s(22), fill=accent, outline=dark, width=s(3))
        d.rounded_rectangle(s((cx - 90, cy - 165, cx + 90, cy - 120)), radius=s(18), outline=dark, width=s(10))
        d.ellipse(s((cx - 60, cy - 50, cx + 60, cy + 70)), fill=(90, 70, 140), outline=dark, width=s(3))
    elif kind == "wii":
        d.rounded_rectangle(s((cx - 55, cy - 160, cx + 55, cy + 160)), radius=s(18), fill=light, outline=dark, width=s(3))
        d.rounded_rectangle(s((cx - 30, cy - 120, cx + 30, cy - 110)), radius=s(4), fill=(80, 170, 230))
        d.rounded_rectangle(s((cx + 90, cy - 120, cx + 135, cy + 120)), radius=s(18), fill=light, outline=dark, width=s(3))
        dpad(cx + 112, cy - 70, 12)
    elif kind == "switch":
        d.rounded_rectangle(s((cx - 140, cy - 95, cx + 140, cy + 95)), radius=s(10), fill=dark)
        d.rectangle(s((cx - 125, cy - 82, cx + 125, cy + 82)), fill=(60, 140, 210))
        d.rounded_rectangle(s((cx - 205, cy - 95, cx - 136, cy + 95)), radius=s(34), fill=(40, 180, 230))
        d.rounded_rectangle(s((cx + 136, cy - 95, cx + 205, cy + 95)), radius=s(34), fill=(240, 80, 70))
    elif kind == "psp":
        d.rounded_rectangle(s((cx - 200, cy - 75, cx + 200, cy + 75)), radius=s(70), fill=dark)
        d.rectangle(s((cx - 110, cy - 58, cx + 110, cy + 58)), fill=(60, 140, 210))
        dpad(cx - 155, cy, 22, mid)
    elif kind == "disc":
        d.ellipse(s((cx - 150, cy - 150, cx + 150, cy + 150)), fill=(200, 205, 215), outline=dark, width=s(3))
        for i, col in enumerate([(230, 70, 70), (250, 200, 40), (70, 190, 120), (70, 130, 230)]):
            d.pieslice(s((cx - 150, cy - 150, cx + 150, cy + 150)), -90 + i * 90, i * 90, fill=col + (110,))
        d.ellipse(s((cx - 42, cy - 42, cx + 42, cy + 42)), fill=(245, 245, 245), outline=dark, width=s(3))
        d.ellipse(s((cx - 14, cy - 14, cx + 14, cy + 14)), fill=(0, 0, 0, 0))
    elif kind == "chip":
        d.rounded_rectangle(s((cx - 110, cy - 110, cx + 110, cy + 110)), radius=s(14), fill=dark)
        d.rounded_rectangle(s((cx - 60, cy - 60, cx + 60, cy + 60)), radius=s(10), fill=accent)
        for i in range(5):
            o = -88 + i * 44
            for a, b in (((cx + o - 7, cy - 140), (cx + o + 7, cy - 110)), ((cx + o - 7, cy + 110), (cx + o + 7, cy + 140)),
                         ((cx - 140, cy + o - 7), (cx - 110, cy + o + 7)), ((cx + 110, cy + o - 7), (cx + 140, cy + o + 7))):
                d.rectangle(s((*a, *b)), fill=mid)
    elif kind == "phone":
        d.rounded_rectangle(s((cx - 90, cy - 165, cx + 90, cy + 165)), radius=s(26), fill=dark)
        d.rounded_rectangle(s((cx - 76, cy - 145, cx + 76, cy + 145)), radius=s(14), fill=(30, 40, 60))
        cols = [(230, 70, 70), (250, 200, 40), (70, 190, 120), (70, 130, 230), (170, 90, 210), (240, 140, 50)]
        for i in range(12):
            x, y = cx - 52 + (i % 3) * 52, cy - 110 + (i // 3) * 60
            d.rounded_rectangle(s((x - 18, y - 18, x + 18, y + 18)), radius=s(8), fill=cols[i % len(cols)])
    elif kind == "monitor":
        d.rounded_rectangle(s((cx - 190, cy - 130, cx + 190, cy + 90)), radius=s(12), fill=dark)
        d.rectangle(s((cx - 172, cy - 114, cx + 172, cy + 74)), fill=(60, 140, 210))
        d.polygon(s([(cx - 40, cy + 90), (cx + 40, cy + 90), (cx + 60, cy + 150), (cx - 60, cy + 150)]), fill=mid)
    elif kind == "dex":  # an original, generic red handheld-scanner device
        d.rounded_rectangle(s((cx - 135, cy - 170, cx + 135, cy + 170)), radius=s(22), fill=(206, 32, 41), outline=dark, width=s(3))
        d.line(s((cx - 135, cy - 95, cx - 20, cy - 95, cx + 20, cy - 125, cx + 135, cy - 125)), fill=(90, 10, 16), width=s(5))
        lens(d, cx - 85, cy - 132, 26)
        d.rounded_rectangle(s((cx - 100, cy - 60, cx + 100, cy + 90)), radius=s(10), fill=(236, 233, 228))
        d.rectangle(s((cx - 80, cy - 42, cx + 80, cy + 70)), fill=(14, 26, 44))
        for i in range(4):
            d.line(s((cx - 64, cy - 20 + i * 24, cx + (64 if i % 2 else 20), cy - 20 + i * 24)), fill=(120, 220, 255), width=s(6))
        dpad(cx + 80, cy + 135, 20, dark)
    return down(im)


def card(core, sysdef):
    name, num, title, typ, year, maker, kind = sysdef
    w, h = 820, 600
    im = big(w, h)
    d = ImageDraw.Draw(im, "RGBA")
    tc = TYPE_COLORS[typ]
    d.rounded_rectangle(s((8, 14, w - 2, h - 2)), radius=s(34), fill=(0, 0, 0, 110))
    d.rounded_rectangle(s((0, 0, w - 10, h - 14)), radius=s(34), fill=(246, 244, 238), outline=(40, 40, 46), width=s(5))
    d.rounded_rectangle(s((0, 0, w - 10, 92)), radius=s(34), fill=(40, 42, 50))
    d.rectangle(s((0, 60, w - 10, 92)), fill=(40, 42, 50))
    small = down(im)
    d2 = ImageDraw.Draw(small, "RGBA")
    entry = "No.???" if num is None else ("DEX" if num == 0 else f"No.{num:03d}")
    d2.text((34, 30), entry, font=font(core, "pressstart2p-regular.ttf", 30), fill=(255, 220, 90))
    bf = font(core, "pressstart2p-regular.ttf", 20)
    bw = d2.textlength(typ, font=bf)
    d2.rounded_rectangle((w - 50 - bw - 36, 24, w - 50, 70), radius=22, fill=tc)
    d2.text((w - 50 - bw - 18, 36), typ, font=bf, fill=(255, 255, 255) if typ not in ("HANDHELD",) else (40, 30, 0))
    body = MAKER_COLORS.get(maker, tc) if kind in GENERIC_KINDS else tc
    art = device_art.device(kind, (520, 380), body)
    small.alpha_composite(art, ((w - 10 - 520) // 2, 96))
    if title:
        size = 40
        while size > 18 and d2.textlength(title, font=font(core, "pressstart2p-regular.ttf", size)) > w - 90:
            size -= 2
        tf = font(core, "pressstart2p-regular.ttf", size)
        d2.text(((w - 10 - d2.textlength(title, font=tf)) / 2, 484), title, font=tf, fill=(30, 30, 36))
    sub = " · ".join(x for x in (year, maker) if x)
    if sub:
        sf = font(core, "vt323-regular.ttf", 38)
        d2.text(((w - 10 - d2.textlength(sub, font=sf)) / 2, 534), sub, font=sf, fill=(110, 110, 120))
    return small


def main(theme):
    theme = pathlib.Path(theme)
    core = theme / "core"
    (core / "images").mkdir(parents=True, exist_ok=True)
    (theme / "systems").mkdir(exist_ok=True)
    for ratio in RATIOS:
        folder = core / "images" / ("" if ratio == "16:9" else ratio_dir(ratio))
        folder.mkdir(exist_ok=True)
        for scheme, c in SCHEMES.items():
            for kind in ("system", "gamelist"):
                shell(c, core, kind, ratio_size(ratio)).save(folder / f"{kind}-{scheme}.jpg", quality=90)
    scanlines().save(core / "images" / "scanlines.png")
    for sd in SYSTEMS:
        card(core, sd).save(theme / "systems" / f"{sd[0]}.png")
    print(f"built {len(RATIOS) * len(SCHEMES) * 2} shells, {len(SYSTEMS)} cards")


if __name__ == "__main__":
    main(sys.argv[1])
