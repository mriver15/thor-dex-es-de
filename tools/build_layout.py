"""Write the per-aspect-ratio layout overrides at the end of theme.xml.

theme.xml holds the 16:9 layout. For every other ratio in build_assets.RATIOS the same design is
scaled uniformly to fit the screen (see build_assets.fit), so each element's layout properties are
mapped through that transform and written into an <aspectRatio> block between the GENERATED
markers. The shared chrome (help bar, clock, system status) stays anchored to the screen edges.
Usage: python build_layout.py <theme dir>
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

import build_assets as ba

BEGIN = "    <!-- GENERATED aspect ratios: edit the 16:9 layout above, then run tools/build_layout.py -->\n"
END = "    <!-- END GENERATED aspect ratios -->\n"
POINTS = {"pos"}                                  # positions on the screen
PAIRS = {"size", "itemSize", "itemSpacing", "tileSize"}   # fractions of screen width and height
HEIGHTS = {"fontSize"}                            # fractions of screen height
WIDTHS = {"cornerRadius", "imageCornerRadius", "selectorCornerRadius"}  # fractions of screen width
CHROME = "system, gamelist"


def num(v):
    return f"{v:.4f}".rstrip("0").rstrip(".")


def transform(prop, value, ratio):
    out = ba.ratio_size(ratio)
    k, ox, oy = ba.fit(out)
    kx, ky = ba.W * k / out[0], ba.H * k / out[1]
    if prop in POINTS:
        x, y = map(float, value.split())
        return f"{num(ox / out[0] + x * kx)} {num(oy / out[1] + y * ky)}"
    if prop in PAIRS:
        x, y = map(float, value.split())
        return f"{num(x * kx)} {num(y * ky)}"
    if prop in HEIGHTS:
        return num(float(value) * ky)
    return num(float(value) * kx)


def block(views, ratio):
    lines = [f'    <aspectRatio name="{ratio}">\n']
    for view in views:
        lines.append(f'        <view name="{view.get("name")}">\n')
        for el in view:
            props = [(c.tag, c.text.strip()) for c in el if c.tag in POINTS | PAIRS | HEIGHTS | WIDTHS]
            if el.get("name") == "background":
                kind = "system" if view.get("name") == "system" else "gamelist"
                props = [("path", f"./core/images/{ba.ratio_dir(ratio)}/{kind}-${{scheme}}.jpg")]  # shells fill the screen
            if not props:
                continue
            body = "".join(f"<{t}>{v if t == 'path' else transform(t, v, ratio)}</{t}>" for t, v in props)
            lines.append(f'            <{el.tag} name="{el.get("name")}">{body}</{el.tag}>\n')
        lines.append("        </view>\n")
    lines.append("    </aspectRatio>\n")
    return "".join(lines)


def main(theme):
    path = pathlib.Path(theme) / "theme.xml"
    text = path.read_text()
    text = re.sub(re.escape(BEGIN) + ".*?" + re.escape(END), "", text, flags=re.S)
    views = [v for v in ET.fromstring(text).findall("view") if v.get("name") != CHROME]
    generated = "".join(block(views, r) for r in ba.RATIOS if r != "16:9")
    text = text.replace("</theme>", BEGIN + generated + END + "</theme>")
    path.write_text(text)
    print("wrote layouts for", ", ".join(r for r in ba.RATIOS if r != "16:9"))


if __name__ == "__main__":
    main(sys.argv[1])
