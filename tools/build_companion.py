"""Bottom-screen (1240x1080) art for ES-DE Companion that matches the Thor-Dex theme.

Outputs, per colour scheme:
  systems/<system>.png      Custom System Images: lower Dex half with the system's Dex card in the window
  logos/<system>.png        Custom Logos: system name in the pixel font
  gameview-background.png   Custom Image widget for Game View: shell with an art window and an LCD strip
Usage: python build_companion.py <theme dir> <out dir>
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

import build_assets as ba

W, H = 1240, 1080


def base_shell(c):
    im = ba.vgrad(W * ba.SS, H * ba.SS, c["body_hi"], c["body_lo"])
    ba.translucent(im, lambda t: t.polygon([(0, 0), (W * ba.SS * 0.5, 0), (W * ba.SS * 0.2, H * ba.SS), (0, H * ba.SS)], fill=(255, 255, 255, 14)))
    d = ImageDraw.Draw(im, "RGBA")
    # plain shell: the bottom screen gives its room to the window instead of chrome
    return im, d


def window(im, d, c, box, cut=60):
    x0, y0, x1, y1 = box
    bez = [(x0 + 24, y0), (x1 - 24, y0), (x1, y0 + 24), (x1, y1), (x0 + cut, y1), (x0, y1 - cut), (x0, y0 + 24)]
    ba.translucent(im, lambda t: t.polygon(ba.s([(x + 6, y + 10) for x, y in bez]), fill=(0, 0, 0, 90)))
    d.polygon(ba.s(bez), fill=c["bezel"], outline=c["bezel_edge"], width=ba.s(4))
    d.rounded_rectangle(ba.s((x0 + 30, y0 + 34, x1 - 30, y1 - 30)), radius=ba.s(14), fill=c["screen"])
    d.ellipse(ba.s(((x0 + x1) / 2 - 22, y0 + 12, (x0 + x1) / 2 - 10, y0 + 24)), fill=(220, 40, 40))
    d.ellipse(ba.s(((x0 + x1) / 2 + 10, y0 + 12, (x0 + x1) / 2 + 22, y0 + 24)), fill=(220, 40, 40))
    return (x0 + 30, y0 + 34, x1 - 30, y1 - 30)


def system_image(c, card_img):
    im, d = base_shell(c)
    inner = window(im, d, c, (24, 24, 1216, 950))
    out = ba.down(im)
    card = card_img.copy()
    iw, ih = inner[2] - inner[0] - 60, inner[3] - inner[1] - 60
    k = min(iw / card.width, ih / card.height)
    card = card.resize((int(card.width * k), int(card.height * k)), Image.LANCZOS)
    out.alpha_composite(card, (int((inner[0] + inner[2] - card.width) / 2), int((inner[1] + inner[3] - card.height) / 2)))
    lines = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lines)
    for y in range(inner[1], inner[3], 4):
        ld.line((inner[0], y, inner[2], y), fill=(0, 0, 0, 40))
    out.alpha_composite(lines)
    return out.convert("RGB")


def gameview_background(c, lcd_rgb):
    im, d = base_shell(c)
    window(im, d, c, (24, 24, 1216, 650))  # artwork / video window
    # info panel for the description widget, clear of the navigation bar
    d.rounded_rectangle(ba.s((24, 670, 1216, 950)), radius=ba.s(20), fill=(24, 26, 30))
    d.rounded_rectangle(ba.s((42, 688, 1198, 932)), radius=ba.s(12), fill=lcd_rgb)
    return ba.down(im).convert("RGB")


def logo(core, title):
    f = ImageFont.truetype(str(core / "fonts" / "pressstart2p-regular.ttf"), 64)
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while probe.textlength(title, font=f) > 1100 and f.size > 24:
        f = ImageFont.truetype(str(core / "fonts" / "pressstart2p-regular.ttf"), f.size - 4)
    w = int(probe.textlength(title, font=f)) + 40
    im = Image.new("RGBA", (w, f.size + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((20, 20), title, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(40, 10, 14))
    return im


LCD = {"rainbow": (35, 38, 46), "classic": (169, 196, 108), "midnight": (15, 30, 44)}


def main(theme, out):
    theme, out = pathlib.Path(theme), pathlib.Path(out)
    core = theme / "core"
    titles = {sd[0]: sd[2] for sd in ba.SYSTEMS}
    for scheme, c in ba.SCHEMES.items():
        root = out / scheme
        (root / "systems").mkdir(parents=True, exist_ok=True)
        (root / "logos").mkdir(parents=True, exist_ok=True)
        gameview_background(c, LCD[scheme]).save(root / "gameview-background.png")
        for name, title in titles.items():
            if name.startswith("_"):
                continue
            card_img = Image.open(theme / "systems" / f"{name}.png").convert("RGBA")
            system_image(c, card_img).save(root / "systems" / f"{name}.png")
            logo(core, title).save(root / "logos" / f"{name}.png")
    print("companion art built for", ", ".join(ba.SCHEMES))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
