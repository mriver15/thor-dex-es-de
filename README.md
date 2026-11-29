# Thor-Dex

**A pocket-encyclopedia theme for [ES-DE](https://es-de.org), built around the [AYN Thor](https://www.ayntec.com/) dual-screen handheld.**

![Thor-Dex system view in the Thor Rainbow color scheme](screenshots/rainbow-system.jpg)

## What it's meant to be

Thor-Dex treats your game library like a field guide. Remember the handheld scanners from 90s monster-collecting RPGs, which logged every creature you met as a numbered entry? Thor-Dex logs **gaming systems** the same way. Every platform gets a numbered **Dex entry card** with:

- a type badge (Console, Handheld, Dual Screen, Hybrid, Arcade, Computer, PC, Engine or Apps)
- release year and maker
- an original drawing of the hardware

Entries are numbered in release order, so **No.001** is the 1976 Fairchild Channel F and the numbers count up through gaming history.

The device itself is the frame. Its shell, lens and lights **stay still** while the contents of its window change: cards slide through the window as you browse systems, and the window becomes a box-art grid with an info panel when you open a game list.

The look is based on the **AYN Thor Rainbow** colorway: a warm alabaster shell, charcoal glass and a four-color stripe in the style of the Super Famicom logo.

## Screenshots

### Thor Rainbow (default)

| System view | Game list |
|---|---|
| ![Thor Rainbow system view](screenshots/rainbow-system.jpg) | ![Thor Rainbow game list](screenshots/rainbow-gamelist.jpg) |

### Classic Red

| System view | Game list |
|---|---|
| ![Classic Red system view](screenshots/classic-system.jpg) | ![Classic Red game list](screenshots/classic-gamelist.jpg) |

### Midnight Dex

| System view | Game list |
|---|---|
| ![Midnight Dex system view](screenshots/midnight-system.jpg) | ![Midnight Dex game list](screenshots/midnight-gamelist.jpg) |

### Dex entry cards

The theme has cards for all **195 systems** in ES-DE's Android system list, a few common custom ones (ROM hack and MSU-1 systems, plus *Switch Native* for Peanuts builds), and ES-DE's automatic collections. Any system without a card gets a generic Dex placeholder.

![A selection of Dex entry cards](screenshots/dex-cards.jpg)

### Any landscape screen

The theme has layouts for **16:9, 16:10, 3:2, 4:3, 5:3, 5:4, 8:7, 19.5:9, 20:9 and 21:9**. The device is scaled to fit and its shell fills the rest of the screen, so nothing stretches. The help bar, clock and status icons stay at the screen edges.

![Thor-Dex at 4:3, 8:7 and 21:9](screenshots/aspect-ratios.jpg)

### Dual-screen mode on the AYN Thor

On the Thor, [ES-DE Companion](https://github.com/RobZombie9043/es-de-companion) can fill the bottom screen with the same shell. It shows each game's video (or a screenshot) in the window and its description in the panel below, all kept above the Android navigation bar.

![Thor-Dex on both screens of an AYN Thor](screenshots/dual-screen.jpg)

## Features

- **Three color schemes:** Thor Rainbow, Classic Red (with a green LCD info panel) and Midnight Dex (a cyan panel on dark slate).
- **A static device shell:** only the window contents move between systems (`stationary="always"` chrome with a sliding carousel).
- **Game list info panel:**
  - title, system, release date, developer, genre, players, play count, play time, last played and a scrolling description
  - badges for favorite, completed and broken games
- **Original art throughout.** Every shell, card and device drawing is generated procedurally in Python (see [`tools/`](tools)). Nothing is traced from or based on existing artwork or logos.
- **Readable fonts:** Press Start 2P for headings, VT323 for the LCD panel and Atkinson Hyperlegible for descriptions.

## Installation

1. Download this repository (green **Code** button → **Download ZIP**) and unpack it.
2. Rename the folder to `thor-dex-es-de` if needed, and move it into `ES-DE/themes/`.
3. Restart ES-DE and choose **UI Settings → Theme → Thor-Dex**. Pick a look under **UI Settings → Color scheme**.

ES-DE picks the right layout for your screen automatically. To override it, use **UI Settings → Theme aspect ratio**.

## Cards for your own collections

ES-DE themes custom collections by name. To give a collection its own card:

```sh
pip install pillow
cd tools
python custom_card.py ../ MyCollection "My Collection" "Optional subtitle"
```

This writes `systems/mycollection.png` and `mycollection/theme.xml`. Copy both into the installed theme.

## ES-DE Companion setup (AYN Thor and other dual-screen devices)

1. Build the bottom-screen art for every system and color scheme:

   ```sh
   python tools/build_companion.py . companion-art
   ```

2. Copy `companion-art/` to the device as `ES-DE/thor-dex-companion/`.
3. In Companion, export a backup (**Settings → Setup → Backup & Restore**). Then write a version with the Thor-Dex layout and restore it:

   ```sh
   python tools/make_companion_layout.py companion-backup.json thor-dex-layout.json rainbow
   ```

The layout uses the **System** canvas for the Dex card. The **Playing** canvas shows the game video (falling back to a screenshot or cover) and the description.

## Rebuilding or extending the art

```sh
pip install pillow
cd tools
python build_assets.py ..     # shells for every color scheme and aspect ratio, scanlines, every Dex card
python build_layout.py ..     # per-aspect-ratio layouts, generated from the 16:9 layout in theme.xml
```

| File | What it holds |
|---|---|
| `tools/systems_data.py` | One line per system: name, type, year, maker and which drawing to use |
| `tools/device_art.py` | The device drawings |
| `tools/build_assets.py` | Color schemes, supported aspect ratios, shells and card layout |
| `tools/build_layout.py` | Writes the `<aspectRatio>` blocks at the end of `theme.xml`. Edit the 16:9 layout above them, then rerun it. |

To add a system, add a line to `systems_data.py` and rebuild.

## References

- [ES-DE](https://es-de.org): the frontend this theme is for. See the [theme authoring guide (THEMES.md)](https://gitlab.com/es-de/emulationstation-de/-/blob/master/THEMES.md) and the [theme engine examples](https://git.es-de.org/themes/theme-engine-examples-es-de).
- [ES-DE theme list](https://git.es-de.org/themes/themes-list): the official theme catalog.
- [AYN Thor](https://www.ayntec.com/): the dual-screen Android handheld whose Rainbow colorway inspired the default look.
- [ES-DE Companion](https://github.com/RobZombie9043/es-de-companion): the bottom-screen companion app.
- System list: [`es_systems.xml` for Android](https://gitlab.com/es-de/emulationstation-de/-/blob/master/resources/systems/android/es_systems.xml).

## Credits and licenses

- Theme, art and tools: [CC BY-NC-SA 4.0](LICENSE).
- Fonts are used under the SIL Open Font License 1.1. The license texts are in [`core/fonts/`](core/fonts).
  - [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) by CodeMan38
  - [VT323](https://fonts.google.com/specimen/VT323) by Peter Hull
  - [Atkinson Hyperlegible](https://fonts.google.com/specimen/Atkinson+Hyperlegible) by the Braille Institute
- Box art, screenshots and videos in the screenshots come from the author's own scraped library and belong to their respective publishers.

Thor-Dex is a fan-made theme. It is not affiliated with or endorsed by AYN, ES-DE, Nintendo, The Pokémon Company or any other company. System names are used only to identify hardware.
