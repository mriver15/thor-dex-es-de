# Thor-Dex

A handheld-scanner theme for [ES-DE](https://es-de.org), designed around the AYN Thor's top screen.

Systems are browsed as numbered "Dex entry" cards — each with a type badge, release year, maker and an original illustration of the hardware — inside a device shell that stays still while the window contents move. The game list puts box art on the main screen and a scrolling info panel (title, system, release, developer, genre, players, play count, play time, last played and description) beside it.

> **Status:** work in progress. Not yet listed in ES-DE's theme downloader.

## Color schemes

- **Thor Rainbow** — warm alabaster shell, charcoal glass and a Super Famicom–style four-color stripe, after the AYN Thor Rainbow colorway
- **Classic Red** — red shell with a green LCD info panel
- **Midnight Dex** — dark slate shell with a cyan info panel

## Installation

1. Download this repository (green **Code** button → **Download ZIP**) and unpack it.
2. Put the `thor-dex-es-de` folder in `ES-DE/themes/`.
3. Restart ES-DE and pick **Thor-Dex** under **UI Settings → Theme**.

## Dual-screen companion art (AYN Thor)

`tools/build_companion.py` renders matching bottom-screen art for [ES-DE Companion](https://github.com/RobZombie9043/es-de-companion), and `tools/make_companion_layout.py` writes a Companion backup file with a matching widget layout (artwork/video window plus description panel) that can be restored from Companion's **Setup → Backup & Restore**.

## Rebuilding the art

All theme art is drawn procedurally with Pillow; nothing is traced from or based on existing artwork.

```sh
pip install pillow
python tools/build_assets.py .     # shells, scanlines and per-system Dex cards
```

## Credits and licenses

- Theme, art and tools: CC BY-NC-SA 4.0 (see `LICENSE`).
- Fonts (SIL Open Font License 1.1, license texts in `core/fonts/`):
  - [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) by CodeMan38
  - [VT323](https://fonts.google.com/specimen/VT323) by Peter Hull
  - [Atkinson Hyperlegible](https://fonts.google.com/specimen/Atkinson+Hyperlegible) by the Braille Institute

Thor-Dex is a fan-made theme and is not affiliated with AYN, ES-DE, Nintendo or any other platform holder. System names are used only to identify the hardware.
