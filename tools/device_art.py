"""Detailed, original device illustrations for Thor-Dex's Dex-entry cards.

Every drawing is built from shaded primitives at 3x resolution and downsampled:
gradient bodies, rim highlights, soft drop shadows, screen glare, and a small
pixel scene on each screen.
"""
from PIL import Image, ImageDraw, ImageFilter

K = 3  # supersampling for this module

DARK = (38, 40, 48)
GREY = (196, 198, 204)
SILVER = (214, 216, 222)


def z(*v):
    """Scale coordinates (numbers or flat tuples) into supersampled space."""
    if len(v) == 1 and isinstance(v[0], (list, tuple)):
        v = v[0]
    return [int(c * K) for c in v]


def shade(rgb, f):
    return tuple(max(0, min(255, int(c * f))) for c in rgb[:3])


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0))

    def layer(self):
        return Image.new("RGBA", self.im.size, (0, 0, 0, 0))

    def put(self, layer):
        self.im.alpha_composite(layer)

    def draw(self):
        return ImageDraw.Draw(self.im)

    # ------------------------------------------------------------- primitives
    def shadow(self, box, radius=20, blur=14, alpha=110):
        x0, y0, x1, y1 = box
        lay = self.layer()
        ImageDraw.Draw(lay).rounded_rectangle(z(x0 + 6, y0 + 14, x1 + 6, y1 + 14), radius=radius * K, fill=(0, 0, 0, alpha))
        self.put(lay.filter(ImageFilter.GaussianBlur(blur * K)))

    def body(self, box, radius, color, outline=True, sheen=True):
        """Rounded body with a vertical gradient, rim light and darker outline."""
        x0, y0, x1, y1 = z(box)
        w, h = x1 - x0, y1 - y0
        grad = Image.new("RGBA", (1, h))
        top, bot = shade(color, 1.12), shade(color, 0.82)
        for y in range(h):
            t = y / max(h - 1, 1)
            grad.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))
        grad = grad.resize((w, h))
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius * K, fill=255)
        self.im.paste(grad, (x0, y0), mask)
        d = self.draw()
        if sheen:
            lay = self.layer()
            ImageDraw.Draw(lay).rounded_rectangle((x0 + 3 * K, y0 + 3 * K, x1 - 3 * K, y0 + h * 0.42), radius=radius * K, fill=(255, 255, 255, 38))
            self.put(lay)
        if outline:
            d.rounded_rectangle((x0, y0, x1, y1), radius=radius * K, outline=shade(color, 0.55), width=3 * K)

    def ellipse(self, box, color, outline=None, gloss=True):
        d = self.draw()
        d.ellipse(z(box), fill=color, outline=outline or shade(color, 0.6), width=2 * K)
        if gloss:
            x0, y0, x1, y1 = box
            lay = self.layer()
            ImageDraw.Draw(lay).ellipse(z(x0 + (x1 - x0) * 0.2, y0 + (y1 - y0) * 0.12, x0 + (x1 - x0) * 0.62, y0 + (y1 - y0) * 0.45), fill=(255, 255, 255, 120))
            self.put(lay)

    def rrect(self, box, radius, color, outline=None):
        self.draw().rounded_rectangle(z(box), radius=radius * K, fill=color, outline=outline, width=2 * K if outline else 0)

    def dpad(self, cx, cy, r, color=DARK):
        t = r * 0.36
        self.rrect((cx - r, cy - t, cx + r, cy + t), 3, color)
        self.rrect((cx - t, cy - r, cx + t, cy + r), 3, color)
        self.ellipse((cx - t * 0.6, cy - t * 0.6, cx + t * 0.6, cy + t * 0.6), shade(color, 1.4), gloss=False)

    def ab(self, cx, cy, r, color=(170, 30, 70)):
        self.ellipse((cx - r * 2.4, cy - r * 0.2, cx - r * 0.4, cy + r * 1.8), color)
        self.ellipse((cx - r * 0.2, cy - r * 1.4, cx + r * 1.8, cy + r * 0.6), color)

    def pills(self, cx, cy, color=(120, 122, 130)):
        for dx in (-22, 22):
            self.rrect((cx + dx - 14, cy - 4, cx + dx + 14, cy + 4), 4, color)

    def grille(self, x, y, n=5, length=34, gap=9, color=(90, 92, 100)):
        d = self.draw()
        for i in range(n):
            d.line(z(x + i * gap, y + length, x + i * gap + length * 0.55, y), fill=color, width=3 * K)

    def led(self, cx, cy, color=(240, 50, 50)):
        self.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), color)

    # ------------------------------------------------------------- screens
    def screen(self, box, scene, radius=4):
        x0, y0, x1, y1 = box
        w, h = int(x1 - x0), int(y1 - y0)
        art = SCENES[scene](w, h).resize((w * K, h * K), Image.NEAREST)
        mask = Image.new("L", art.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, art.width - 1, art.height - 1), radius=radius * K, fill=255)
        self.im.paste(art, (int(x0 * K), int(y0 * K)), mask)
        lay = self.layer()  # diagonal glare
        ImageDraw.Draw(lay).polygon(z(x0, y0, x0 + w * 0.45, y0, x0 + w * 0.15, y1, x0, y1), fill=(255, 255, 255, 34))
        lay2 = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        lay2.paste(lay.crop((int(x0 * K), int(y0 * K), int(x1 * K), int(y1 * K))), (int(x0 * K), int(y0 * K)), mask)
        self.put(lay2)

    def result(self, size):
        return self.im.resize(size, Image.LANCZOS)


# ------------------------------------------------------------------ pixel scenes
def _px(w, h, scale=3):
    return Image.new("RGB", (max(w // scale, 8), max(h // scale, 8))), scale


def scene_gb(w, h):
    im, _ = _px(w, h)
    pw, ph = im.size
    pal = [(196, 207, 161), (139, 149, 109), (77, 83, 60), (31, 31, 31)]
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, pw, ph), fill=pal[0])
    d.ellipse((pw * 0.68, ph * 0.12, pw * 0.86, ph * 0.38), fill=pal[1])
    for i, x in enumerate(range(-4, pw + 8, 14)):
        d.polygon([(x, ph * 0.72), (x + 10, ph * (0.42 + 0.08 * (i % 2))), (x + 20, ph * 0.72)], fill=pal[2])
    d.rectangle((0, ph * 0.72, pw, ph), fill=pal[1])
    d.rectangle((pw * 0.3, ph * 0.58, pw * 0.3 + 4, ph * 0.72), fill=pal[3])
    d.rectangle((pw * 0.3 - 2, ph * 0.58 - 4, pw * 0.3 + 6, ph * 0.58), fill=pal[3])
    return im


def scene_color(w, h, sky=((96, 170, 245), (180, 225, 255))):
    im, _ = _px(w, h)
    pw, ph = im.size
    d = ImageDraw.Draw(im)
    for y in range(ph):
        t = y / ph
        d.line((0, y, pw, y), fill=tuple(int(sky[0][i] + (sky[1][i] - sky[0][i]) * t) for i in range(3)))
    d.ellipse((pw * 0.72, ph * 0.1, pw * 0.88, ph * 0.34), fill=(255, 220, 90))
    d.ellipse((pw * 0.08, ph * 0.18, pw * 0.34, ph * 0.32), fill=(255, 255, 255))
    d.ellipse((-pw * 0.1, ph * 0.55, pw * 0.6, ph * 1.2), fill=(88, 190, 96))
    d.ellipse((pw * 0.4, ph * 0.62, pw * 1.2, ph * 1.3), fill=(64, 160, 80))
    d.rectangle((pw * 0.52, ph * 0.5, pw * 0.58, ph * 0.66), fill=(230, 60, 60))
    d.rectangle((pw * 0.51, ph * 0.46, pw * 0.59, ph * 0.52), fill=(250, 200, 160))
    return im


def scene_menu(w, h):
    im, _ = _px(w, h)
    pw, ph = im.size
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, pw, ph), fill=(24, 34, 58))
    for i in range(3):
        y = ph * (0.18 + i * 0.26)
        d.rectangle((pw * 0.1, y, pw * 0.9, y + ph * 0.18), fill=(56, 120, 210) if i == 1 else (44, 60, 96))
        d.rectangle((pw * 0.16, y + ph * 0.06, pw * (0.5 + 0.12 * i), y + ph * 0.1), fill=(200, 230, 255))
    return im


def scene_dex(w, h):
    im, _ = _px(w, h)
    pw, ph = im.size
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, pw, ph), fill=(14, 26, 44))
    d.rectangle((pw * 0.08, ph * 0.12, pw * 0.42, ph * 0.62), fill=(30, 60, 96))
    d.ellipse((pw * 0.14, ph * 0.2, pw * 0.36, ph * 0.54), fill=(120, 220, 255))
    for i in range(5):
        y = ph * (0.14 + i * 0.15)
        d.rectangle((pw * 0.5, y, pw * (0.92 - 0.08 * (i % 3)), y + ph * 0.06), fill=(120, 220, 255))
    d.rectangle((pw * 0.08, ph * 0.74, pw * 0.92, ph * 0.86), fill=(250, 200, 40))
    return im


def scene_disc(w, h):
    return scene_color(w, h, ((40, 20, 70), (200, 70, 120)))


SCENES = {"gb": scene_gb, "color": scene_color, "menu": scene_menu, "dex": scene_dex, "night": scene_disc}


# ------------------------------------------------------------------ devices
def device(kind, size, accent):
    w, h = size
    c = Canvas(w, h)
    cx, cy = w / 2, h / 2

    if kind in ("gb", "gbc"):
        col = (205, 204, 196) if kind == "gb" else accent
        c.shadow((cx - 100, cy - 160, cx + 100, cy + 160))
        c.body((cx - 100, cy - 160, cx + 100, cy + 160), 16, col)
        c.rrect((cx - 100, cy - 160, cx + 100, cy - 150), 4, shade(col, 0.8))
        c.body((cx - 80, cy - 136, cx + 80, cy - 14), 10, (78, 80, 98), sheen=False)
        c.led(cx - 68, cy - 92)
        c.screen((cx - 56, cy - 124, cx + 60, cy - 28), "gb" if kind == "gb" else "color")
        c.dpad(cx - 48, cy + 52, 25)
        c.ab(cx + 50, cy + 38, 14)
        c.pills(cx - 6, cy + 108)
        c.grille(cx + 30, cy + 102, n=5)
    elif kind == "gba":
        c.shadow((cx - 200, cy - 90, cx + 200, cy + 90))
        c.rrect((cx - 175, cy - 98, cx - 105, cy - 70), 10, shade(accent, 0.75))
        c.rrect((cx + 105, cy - 98, cx + 175, cy - 70), 10, shade(accent, 0.75))
        c.body((cx - 200, cy - 85, cx + 200, cy + 85), 62, accent)
        c.body((cx - 102, cy - 68, cx + 102, cy + 68), 10, (58, 60, 80), sheen=False)
        c.screen((cx - 84, cy - 54, cx + 84, cy + 50), "color")
        c.dpad(cx - 146, cy - 4, 26)
        c.ab(cx + 150, cy - 12, 13)
        c.led(cx - 146, cy - 58, (90, 220, 110))
        c.grille(cx + 120, cy + 34, n=4, length=24, gap=8)
    elif kind in ("nds", "n3ds"):
        top_w = 120 if kind == "nds" else 138
        shell = (110, 114, 126) if kind == "nds" else shade(accent, 0.85)
        c.shadow((cx - 130, cy - 170, cx + 130, cy + 168))
        c.body((cx - top_w, cy - 172, cx + top_w, cy - 6), 14, shell)
        c.body((cx - top_w + 22, cy - 152, cx + top_w - 22, cy - 26), 6, (40, 42, 52), sheen=False)
        c.screen((cx - top_w + 30, cy - 146, cx + top_w - 30, cy - 32), "color")
        c.rrect((cx - 130, cy - 8, cx + 130, cy + 4), 4, shade(shell, 0.6))
        c.body((cx - 130, cy + 2, cx + 130, cy + 166), 14, (232, 232, 236) if kind == "nds" else accent)
        c.body((cx - 76, cy + 20, cx + 76, cy + 128), 6, (40, 42, 52), sheen=False)
        c.screen((cx - 68, cy + 26, cx + 68, cy + 122), "menu")
        c.dpad(cx - 103, cy + 72, 17)
        c.ab(cx + 106, cy + 60, 9)
        c.led(cx - 112, cy + 140, (90, 220, 110))
    elif kind == "wiiu":
        c.shadow((cx - 200, cy - 100, cx + 200, cy + 100))
        c.body((cx - 200, cy - 100, cx + 200, cy + 100), 44, (236, 236, 240))
        c.body((cx - 122, cy - 76, cx + 122, cy + 76), 6, (40, 42, 52), sheen=False)
        c.screen((cx - 114, cy - 70, cx + 114, cy + 70), "menu")
        for sx in (-162, 162):
            c.ellipse((cx + sx - 20, cy - 62, cx + sx + 20, cy - 22), DARK)
        c.dpad(cx - 162, cy + 30, 16)
        c.ab(cx + 168, cy + 18, 9)
    elif kind == "n64":
        c.shadow((cx - 200, cy - 60, cx + 200, cy + 110))
        c.body((cx - 200, cy - 40, cx + 200, cy + 100), 34, (64, 66, 74))
        c.body((cx - 90, cy - 86, cx + 90, cy - 30), 8, (110, 112, 120))
        c.rrect((cx - 60, cy - 80, cx + 60, cy - 66), 3, (40, 40, 46))
        for i, col in enumerate([(220, 50, 50), (60, 120, 220), (250, 200, 40), (60, 180, 90)]):
            c.ellipse((cx - 150 + i * 92, cy + 26, cx - 116 + i * 92, cy + 60), col)
        c.rrect((cx - 160, cy + 76, cx + 160, cy + 84), 3, (40, 40, 46))
    elif kind == "gc":
        c.shadow((cx - 140, cy - 130, cx + 140, cy + 150))
        c.rrect((cx - 96, cy - 168, cx + 96, cy - 118), 22, None, outline=shade(accent, 0.5))
        c.draw().rounded_rectangle(z(cx - 96, cy - 168, cx + 96, cy - 118), radius=22 * K, outline=shade(accent, 0.55), width=12 * K)
        c.body((cx - 140, cy - 126, cx + 140, cy + 150), 22, accent)
        c.ellipse((cx - 66, cy - 52, cx + 66, cy + 80), shade(accent, 0.65))
        c.ellipse((cx - 40, cy - 26, cx + 40, cy + 54), (230, 230, 236))
        c.rrect((cx - 120, cy + 112, cx - 70, cy + 124), 4, (40, 40, 46))
    elif kind == "wii":
        c.shadow((cx - 70, cy - 170, cx + 150, cy + 170))
        c.body((cx - 64, cy - 170, cx + 46, cy + 166), 18, (238, 238, 242))
        c.rrect((cx - 40, cy - 128, cx + 22, cy - 116), 4, (80, 170, 230))
        c.led(cx - 9, cy + 130, (80, 170, 230))
        c.body((cx + 82, cy - 140, cx + 138, cy + 140), 22, (238, 238, 242))
        c.dpad(cx + 110, cy - 92, 13)
        c.ellipse((cx + 98, cy - 52, cx + 122, cy - 28), (200, 200, 208))
        for i in range(4):
            c.led(cx + 110, cy + 60 + i * 16, (80, 170, 230))
    elif kind == "switch":
        c.shadow((cx - 212, cy - 104, cx + 212, cy + 104))
        c.body((cx - 212, cy - 100, cx - 140, cy + 100), 36, (40, 180, 230))
        c.body((cx + 140, cy - 100, cx + 212, cy + 100), 36, (240, 80, 70))
        c.body((cx - 142, cy - 100, cx + 142, cy + 100), 10, (44, 46, 54))
        c.screen((cx - 128, cy - 86, cx + 128, cy + 86), "color")
        c.ellipse((cx - 194, cy - 74, cx - 160, cy - 40), (40, 42, 50))
        c.ellipse((cx + 160, cy + 10, cx + 194, cy + 44), (40, 42, 50))
        for i in range(4):
            c.ellipse((cx - 186 + (i % 2) * 18 - 9 * (i // 2 == 0), cy + 16 + (i // 2) * 22, cx - 174 + (i % 2) * 18 - 9 * (i // 2 == 0), cy + 28 + (i // 2) * 22), (30, 32, 40), gloss=False)
        c.ab(cx + 180, cy - 64, 8, (30, 32, 40))
    elif kind == "psp":
        c.shadow((cx - 210, cy - 82, cx + 210, cy + 82))
        c.body((cx - 210, cy - 80, cx + 210, cy + 80), 74, (40, 42, 50))
        c.body((cx - 118, cy - 64, cx + 118, cy + 64), 4, (20, 20, 26), sheen=False)
        c.screen((cx - 112, cy - 58, cx + 112, cy + 58), "night")
        c.dpad(cx - 160, cy - 6, 22, (90, 92, 100))
        for i, col in enumerate([(70, 200, 160), (240, 90, 110), (110, 140, 230), (230, 130, 200)]):
            ox, oy = [(0, -22), (22, 0), (0, 22), (-22, 0)][i]
            c.ellipse((cx + 160 + ox - 9, cy + oy - 9, cx + 160 + ox + 9, cy + oy + 9), (70, 72, 80), outline=col)
    elif kind == "disc":
        c.shadow((cx - 150, cy - 150, cx + 150, cy + 150), radius=150)
        d = c.draw()
        d.ellipse(z(cx - 152, cy - 152, cx + 152, cy + 152), fill=(214, 218, 228), outline=(120, 124, 134), width=3 * K)
        lay = c.layer()
        ld = ImageDraw.Draw(lay)
        for i, col in enumerate([(240, 90, 90), (250, 210, 60), (80, 200, 130), (80, 140, 240), (180, 100, 230), (240, 150, 60)]):
            ld.pieslice(z(cx - 146, cy - 146, cx + 146, cy + 146), -90 + i * 60, -30 + i * 60, fill=col + (95,))
        c.put(lay)
        for r in (120, 92, 66):
            d.ellipse(z(cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, 120), width=1 * K)
        d.ellipse(z(cx - 46, cy - 46, cx + 46, cy + 46), fill=(240, 242, 246), outline=(120, 124, 134), width=2 * K)
        d.ellipse(z(cx - 14, cy - 14, cx + 14, cy + 14), fill=(0, 0, 0, 0))
    elif kind == "chip":
        c.shadow((cx - 124, cy - 124, cx + 124, cy + 124))
        for i in range(6):
            o = -100 + i * 40
            for box in ((cx + o - 7, cy - 150, cx + o + 7, cy - 118), (cx + o - 7, cy + 118, cx + o + 7, cy + 150),
                        (cx - 150, cy + o - 7, cx - 118, cy + o + 7), (cx + 118, cy + o - 7, cx + 150, cy + o + 7)):
                c.rrect(box, 3, (190, 160, 70))
        c.body((cx - 124, cy - 124, cx + 124, cy + 124), 16, (48, 50, 60))
        c.body((cx - 70, cy - 70, cx + 70, cy + 70), 10, accent)
        c.screen((cx - 54, cy - 54, cx + 54, cy + 54), "menu")
    elif kind == "phone":
        c.shadow((cx - 96, cy - 170, cx + 96, cy + 170))
        c.body((cx - 96, cy - 170, cx + 96, cy + 170), 28, (44, 46, 56))
        c.screen((cx - 82, cy - 150, cx + 82, cy + 150), "menu", radius=14)
        cols = [(230, 70, 70), (250, 200, 40), (70, 190, 120), (70, 130, 230), (170, 90, 210), (240, 140, 50)]
        for i in range(12):
            x, y = cx - 50 + (i % 3) * 50, cy - 104 + (i // 3) * 58
            c.body((x - 19, y - 19, x + 19, y + 19), 9, cols[i % len(cols)], outline=False)
    elif kind == "monitor":
        c.shadow((cx - 200, cy - 136, cx + 200, cy + 150))
        c.body((cx - 50, cy + 92, cx + 50, cy + 140), 6, (90, 92, 100))
        c.body((cx - 110, cy + 136, cx + 110, cy + 150), 6, (70, 72, 80))
        c.body((cx - 200, cy - 136, cx + 200, cy + 96), 12, (44, 46, 56))
        c.screen((cx - 184, cy - 120, cx + 184, cy + 80), "night")
    elif kind == "handheld_v":  # generic portrait handheld
        c.shadow((cx - 96, cy - 156, cx + 96, cy + 156))
        c.body((cx - 96, cy - 156, cx + 96, cy + 156), 22, shade(accent, 0.9))
        c.body((cx - 76, cy - 134, cx + 76, cy - 18), 10, (60, 62, 76), sheen=False)
        c.screen((cx - 62, cy - 122, cx + 62, cy - 30), "gb")
        c.dpad(cx - 44, cy + 50, 24)
        c.ab(cx + 48, cy + 36, 13)
        c.pills(cx - 4, cy + 112)
    elif kind == "handheld_h":  # generic landscape handheld
        c.shadow((cx - 205, cy - 90, cx + 205, cy + 90))
        c.body((cx - 205, cy - 88, cx + 205, cy + 88), 40, shade(accent, 0.9))
        c.body((cx - 100, cy - 70, cx + 100, cy + 70), 8, (50, 52, 66), sheen=False)
        c.screen((cx - 86, cy - 58, cx + 86, cy + 58), "color")
        c.dpad(cx - 152, cy, 26)
        c.ab(cx + 156, cy - 8, 13)
        c.grille(cx + 128, cy + 40, n=3, length=20, gap=8)
    elif kind == "console":  # generic cartridge console with a pad
        c.shadow((cx - 195, cy - 70, cx + 195, cy + 120))
        c.body((cx - 195, cy - 40, cx + 195, cy + 86), 18, shade(accent, 0.85))
        c.body((cx - 110, cy - 92, cx + 110, cy - 30), 6, (70, 72, 82))
        c.rrect((cx - 90, cy - 86, cx + 90, cy - 74), 3, (30, 30, 36))
        c.rrect((cx - 170, cy + 20, cx - 110, cy + 34), 5, (40, 40, 46))
        c.led(cx + 160, cy + 26, (240, 60, 60))
        c.body((cx - 120, cy + 104, cx + 120, cy + 168), 30, (226, 226, 230))
        c.dpad(cx - 70, cy + 136, 18)
        c.ab(cx + 74, cy + 128, 9)
    elif kind == "computer":  # monitor on a keyboard base
        c.shadow((cx - 200, cy - 150, cx + 200, cy + 168))
        c.body((cx - 160, cy - 150, cx + 160, cy + 60), 14, (226, 222, 210))
        c.body((cx - 138, cy - 130, cx + 138, cy + 36), 8, (40, 42, 50), sheen=False)
        c.screen((cx - 126, cy - 120, cx + 126, cy + 26), "menu")
        c.body((cx - 200, cy + 92, cx + 200, cy + 166), 12, (214, 208, 194))
        for row in range(3):
            for k in range(12):
                x = cx - 176 + k * 30 + (row % 2) * 10
                c.rrect((x, cy + 104 + row * 20, x + 24, cy + 118 + row * 20), 3, (120, 116, 106))
    elif kind == "arcade":  # cabinet with marquee, screen and controls
        c.shadow((cx - 110, cy - 172, cx + 110, cy + 172))
        c.body((cx - 104, cy - 172, cx + 104, cy + 172), 10, shade(accent, 0.8))
        c.body((cx - 88, cy - 160, cx + 88, cy - 120), 6, (250, 214, 80))
        c.body((cx - 84, cy - 108, cx + 84, cy + 30), 6, (30, 30, 38), sheen=False)
        c.screen((cx - 74, cy - 98, cx + 74, cy + 20), "night")
        c.body((cx - 98, cy + 44, cx + 98, cy + 96), 6, (60, 60, 70))
        c.rrect((cx - 66, cy + 54, cx - 58, cy + 78), 3, (30, 30, 36))
        c.ellipse((cx - 74, cy + 44, cx - 50, cy + 66), (230, 50, 50))
        for i, col in enumerate([(70, 140, 230), (250, 200, 40), (70, 190, 110)]):
            c.ellipse((cx + 4 + i * 28, cy + 62, cx + 24 + i * 28, cy + 82), col)
    elif kind == "lcd":  # Game & Watch style clamshell LCD game
        c.shadow((cx - 190, cy - 110, cx + 190, cy + 110))
        c.body((cx - 190, cy - 108, cx + 190, cy + 108), 16, (196, 160, 70))
        c.body((cx - 112, cy - 84, cx + 112, cy + 70), 8, (60, 60, 66), sheen=False)
        c.screen((cx - 100, cy - 74, cx + 100, cy + 60), "gb")
        c.dpad(cx - 150, cy + 10, 22)
        c.ellipse((cx + 132, cy - 10, cx + 166, cy + 24), (220, 60, 60))
        c.rrect((cx - 60, cy + 82, cx + 60, cy + 96), 6, (120, 96, 40))
    elif kind == "dex":
        red = (206, 32, 41)
        c.shadow((cx - 140, cy - 172, cx + 140, cy + 172))
        c.body((cx - 140, cy - 172, cx + 140, cy + 172), 22, red)
        c.draw().line(z(cx - 140, cy - 96, cx - 24, cy - 96, cx + 16, cy - 128, cx + 140, cy - 128), fill=shade(red, 0.45), width=5 * K)
        c.ellipse((cx - 124, cy - 160, cx - 64, cy - 100), (245, 245, 245), gloss=False)
        c.ellipse((cx - 118, cy - 154, cx - 70, cy - 106), (60, 150, 240))
        for i, col in enumerate([(235, 50, 50), (250, 205, 40), (70, 200, 90)]):
            c.ellipse((cx - 52 + i * 22, cy - 156, cx - 38 + i * 22, cy - 142), col)
        c.body((cx - 108, cy - 70, cx + 108, cy + 112), 12, (236, 233, 228), sheen=False)
        c.screen((cx - 92, cy - 54, cx + 92, cy + 92), "dex")
        c.ellipse((cx - 104, cy + 124, cx - 82, cy + 146), (220, 40, 40))
    return c.result(size)
