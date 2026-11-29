"""Write an ES-DE Companion backup with Thor-Dex widget layouts.

Takes an exported Companion backup, fills its "System" canvas (browsing systems) and
"Playing" canvas (browsing/playing games), points the custom image/logo folders at the
chosen colour scheme, and writes a new file to restore. Coordinates use a 10px grid over
the 1240x1080 bottom screen (Companion rescales saved layouts to its live grid); nothing
goes below y=950, where the Android navigation bar sits.
Usage: python make_companion_layout.py <backup.json> <out.json> <scheme>
"""
import json
import sys
import uuid

PKG = "com.esde.companion.data.settings.WidgetTypeDto."
ROOT = "/storage/emulated/0/ES-DE/thor-dex-companion"
TEXT = {"rainbow": 0xFFEDE8DC, "classic": 0xFF1D3518, "midnight": 0xFFA8ECFF}


def widget(kind, col, row, cols, rows, z, **fields):
    return {"id": str(uuid.uuid4()), "widgetType": {"type": PKG + kind, **fields},
            "gridColumn": col, "gridRow": row, "columnSpan": cols, "rowSpan": rows, "zIndex": z}


def main(src, dst, scheme):
    cfg = json.load(open(src))
    cfg["customSystemImagesFolderPath"] = f"{ROOT}/{scheme}/systems"
    cfg["customLogosFolderPath"] = f"{ROOT}/{scheme}/logos"
    grid = {"columns": 124, "rows": 108}
    window = dict(col=6, row=6, cols=113, rows=56)  # inside the artwork window (54..1186 x 58..620)
    cfg["widgetCanvases"] = {
        "System": {"grid": grid, "widgets": [
            widget("SystemImage", 0, 0, 124, 108, 0, scaleMode="Fill"),
        ]},
        "Playing": {"grid": grid, "widgets": [
            widget("CustomImage", 0, 0, 124, 108, 0, path=f"{ROOT}/{scheme}/gameview-background.png", scaleMode="Fill"),
            widget("GameMedia", window["col"], window["row"], window["cols"], window["rows"], 1,
                   mediaType="Screenshots", scaleMode="Fit", fallbackMediaType="Covers", cornerRadius="Small"),
            widget("Video", window["col"], window["row"], window["cols"], window["rows"], 2,
                   scaleMode="Fit", audioEnabled=False, delaySeconds=1, pillarboxMode="Transparent",
                   loopEnabled=True, cornerRadius="Small"),
            widget("GameDescription", 6, 70, 113, 24, 1, fontSizeSp=15.0, textColorArgb=TEXT[scheme],
                   backgroundColorArgb=0xFF000000, backgroundAlpha=0.0, cornerRadius="None"),
        ]},
    }
    json.dump(cfg, open(dst, "w"), indent=1)
    print("wrote", dst, {k: len(v["widgets"]) for k, v in cfg["widgetCanvases"].items()})


if __name__ == "__main__":
    main(*sys.argv[1:4])
