"""Make a Dex card for one of your own custom collections.

ES-DE looks custom collections up by name, so a collection called "Pokemon" uses
systems/pokemon.png and needs a pokemon/theme.xml that includes the main theme.
This writes both into the theme folder.
Usage: python custom_card.py <theme dir> <collection name> "<Card title>" ["<subtitle>"]
"""
import pathlib
import sys

import build_assets as ba


def main(theme, name, title, subtitle=""):
    theme, name = pathlib.Path(theme), name.lower()
    ba.card(theme / "core", (name, 0, title, "COLLECTION", "", subtitle, "dex")).save(theme / "systems" / f"{name}.png")
    folder = theme / name
    folder.mkdir(exist_ok=True)
    (folder / "theme.xml").write_text("<theme>\n    <include>./../theme.xml</include>\n</theme>\n")
    print("wrote", theme / "systems" / f"{name}.png", "and", folder / "theme.xml")


if __name__ == "__main__":
    main(*sys.argv[1:5])
