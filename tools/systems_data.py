"""Dex-entry data for every system Thor-Dex ships a card for.

One line per ES-DE theme folder name (the `<theme>` tag in es_systems.xml):
    theme | display name | type badge | year | maker | drawing
Entries are numbered in release order; systems without a year (engines, app
launchers, collections) come after the dated ones. Drawings are defined in
device_art.py.
"""

RAW = """
3do|3DO|CONSOLE|1993|Panasonic|disc
adam|Coleco Adam|COMPUTER|1983|Coleco|computer
ags|Adventure Game Studio|ENGINE||AGS|chip
amiga|Amiga|COMPUTER|1985|Commodore|computer
amiga1200|Amiga 1200|COMPUTER|1992|Commodore|computer
amiga600|Amiga 600|COMPUTER|1992|Commodore|computer
amigacd32|Amiga CD32|CONSOLE|1993|Commodore|disc
amstradcpc|Amstrad CPC|COMPUTER|1984|Amstrad|computer
android|Android|APPS||Google|phone
androidapps|Android Apps|APPS||Android|phone
androidgames|Android Games|APPS||Android|phone
apple2|Apple II|COMPUTER|1977|Apple|computer
apple2gs|Apple IIGS|COMPUTER|1986|Apple|computer
arcade|Arcade|ARCADE|||arcade
arcadia|Arcadia 2001|CONSOLE|1982|Emerson|console
archimedes|Archimedes|COMPUTER|1987|Acorn|computer
arduboy|Arduboy|HANDHELD|2016|Arduboy|handheld_h
astrocade|Astrocade|CONSOLE|1978|Bally|console
atari2600|Atari 2600|CONSOLE|1977|Atari|console
atari5200|Atari 5200|CONSOLE|1982|Atari|console
atari7800|Atari 7800|CONSOLE|1986|Atari|console
atari800|Atari 800|COMPUTER|1979|Atari|computer
atarijaguar|Jaguar|CONSOLE|1993|Atari|console
atarijaguarcd|Jaguar CD|CONSOLE|1995|Atari|disc
atarilynx|Lynx|HANDHELD|1989|Atari|handheld_h
atarist|Atari ST|COMPUTER|1985|Atari|computer
atarixe|Atari XE|COMPUTER|1985|Atari|computer
atomiswave|Atomiswave|ARCADE|2003|Sammy|arcade
bbcmicro|BBC Micro|COMPUTER|1981|Acorn|computer
c64|Commodore 64|COMPUTER|1982|Commodore|computer
cdimono1|CD-i|CONSOLE|1991|Philips|disc
cdtv|CDTV|CONSOLE|1991|Commodore|disc
chailove|ChaiLove|ENGINE|||chip
channelf|Channel F|CONSOLE|1976|Fairchild|console
coco|Color Computer|COMPUTER|1980|Tandy|computer
colecovision|ColecoVision|CONSOLE|1982|Coleco|console
consolearcade|Console Arcade|ARCADE|||arcade
cps|Capcom Play System|ARCADE|1988|Capcom|arcade
cps1|CP System|ARCADE|1988|Capcom|arcade
cps2|CP System II|ARCADE|1993|Capcom|arcade
cps3|CP System III|ARCADE|1996|Capcom|arcade
crvision|CreatiVision|CONSOLE|1981|VTech|console
daphne|Daphne|ARCADE|1983|LaserDisc|arcade
desktop|Desktop Apps|APPS|||monitor
doom|Doom|ENGINE|1993|id Software|monitor
dos|DOS|COMPUTER|1981|IBM PC|computer
dragon32|Dragon 32|COMPUTER|1982|Dragon Data|computer
dreamcast|Dreamcast|CONSOLE|1998|Sega|disc
easyrpg|EasyRPG|ENGINE|||chip
electron|Electron|COMPUTER|1983|Acorn|computer
emulators|Emulators|APPS|||chip
epic|Epic Games|PC|||monitor
famicom|Family Computer|CONSOLE|1983|Nintendo|console
fba|FinalBurn Alpha|ARCADE|||arcade
fbneo|FinalBurn Neo|ARCADE|||arcade
fds|Famicom Disk System|CONSOLE|1986|Nintendo|console
flash|Flash|ENGINE|1996|Adobe|monitor
fm7|FM-7|COMPUTER|1982|Fujitsu|computer
fmtowns|FM Towns|COMPUTER|1989|Fujitsu|computer
fpinball|Future Pinball|ARCADE|||arcade
gamate|Gamate|HANDHELD|1990|Bit Corporation|handheld_v
gameandwatch|Game & Watch|HANDHELD|1980|Nintendo|lcd
gamecom|Game.com|HANDHELD|1997|Tiger|handheld_h
gamegear|Game Gear|HANDHELD|1990|Sega|handheld_h
gb|Game Boy|HANDHELD|1989|Nintendo|gb
gba|Game Boy Advance|HANDHELD|2001|Nintendo|gba
gbc|Game Boy Color|HANDHELD|1998|Nintendo|gbc
gc|GameCube|CONSOLE|2001|Nintendo|gc
genesis|Genesis|CONSOLE|1989|Sega|console
gmaster|Game Master|HANDHELD|1990|Hartung|handheld_v
gx4000|GX4000|CONSOLE|1990|Amstrad|console
intellivision|Intellivision|CONSOLE|1979|Mattel|console
j2me|Java ME|APPS|2000|Sun|phone
kodi|Kodi|APPS|||monitor
laserdisc|LaserDisc Games|ARCADE|1983||arcade
lcdgames|LCD Games|HANDHELD|1980||lcd
lowresnx|LowRes NX|ENGINE|||chip
lutris|Lutris|PC|||monitor
lutro|Lutro|ENGINE|||chip
macintosh|Macintosh|COMPUTER|1984|Apple|computer
mame|MAME|ARCADE|||arcade
mame-advmame|AdvanceMAME|ARCADE|||arcade
mark3|Mark III|CONSOLE|1985|Sega|console
mastersystem|Master System|CONSOLE|1986|Sega|console
megacd|Mega-CD|CONSOLE|1991|Sega|disc
megacdjp|Mega-CD (JP)|CONSOLE|1991|Sega|disc
megadrive|Mega Drive|CONSOLE|1988|Sega|console
megadrivejp|Mega Drive (JP)|CONSOLE|1988|Sega|console
megaduck|Mega Duck|HANDHELD|1993|Creatronic|handheld_v
mess|MESS|ENGINE|||chip
model2|Model 2|ARCADE|1993|Sega|arcade
model3|Model 3|ARCADE|1996|Sega|arcade
moto|MO/TO Series|COMPUTER|1984|Thomson|computer
msx|MSX|COMPUTER|1983|ASCII|computer
msx1|MSX1|COMPUTER|1983|ASCII|computer
msx2|MSX2|COMPUTER|1985|ASCII|computer
msxturbor|MSX turbo R|COMPUTER|1990|Panasonic|computer
mugen|M.U.G.E.N|ENGINE|||chip
multivision|Multivision|CONSOLE|1983|Othello|console
n3ds|Nintendo 3DS|DUAL SCREEN|2011|Nintendo|n3ds
n64|Nintendo 64|CONSOLE|1996|Nintendo|n64
n64dd|Nintendo 64DD|CONSOLE|1999|Nintendo|n64
naomi|NAOMI|ARCADE|1998|Sega|arcade
naomi2|NAOMI 2|ARCADE|2000|Sega|arcade
naomigd|NAOMI GD-ROM|ARCADE|1999|Sega|arcade
nds|Nintendo DS|DUAL SCREEN|2004|Nintendo|nds
neogeo|Neo Geo|ARCADE|1990|SNK|arcade
neogeocd|Neo Geo CD|CONSOLE|1994|SNK|disc
neogeocdjp|Neo Geo CD (JP)|CONSOLE|1994|SNK|disc
nes|NES|CONSOLE|1985|Nintendo|console
ngage|N-Gage|HANDHELD|2003|Nokia|phone
ngp|Neo Geo Pocket|HANDHELD|1998|SNK|handheld_h
ngpc|Neo Geo Pocket Color|HANDHELD|1999|SNK|handheld_h
odyssey2|Odyssey 2|CONSOLE|1978|Magnavox|console
openbor|OpenBOR|ENGINE|||chip
oric|Oric|COMPUTER|1983|Tangerine|computer
palm|Palm OS|HANDHELD|1996|Palm|phone
pc|IBM PC|COMPUTER|1981|IBM|computer
pc88|PC-8800|COMPUTER|1981|NEC|computer
pc98|PC-9800|COMPUTER|1982|NEC|computer
pcarcade|PC Arcade|ARCADE|||arcade
pcengine|PC Engine|CONSOLE|1987|NEC|console
pcenginecd|PC Engine CD|CONSOLE|1988|NEC|disc
pcfx|PC-FX|CONSOLE|1994|NEC|disc
pico8|PICO-8|ENGINE|2015|Lexaloffle|chip
plus4|Plus/4|COMPUTER|1984|Commodore|computer
pokemini|Pokémon Mini|HANDHELD|2001|Nintendo|handheld_v
ports|Ports|PC|||monitor
ps2|PlayStation 2|CONSOLE|2000|Sony|disc
ps3|PlayStation 3|CONSOLE|2006|Sony|disc
ps4|PlayStation 4|CONSOLE|2013|Sony|disc
psp|PSP|HANDHELD|2004|Sony|psp
psvita|PS Vita|HANDHELD|2011|Sony|psp
psx|PlayStation|CONSOLE|1994|Sony|disc
pv1000|PV-1000|CONSOLE|1983|Casio|console
quake|Quake|ENGINE|1996|id Software|monitor
samcoupe|SAM Coupé|COMPUTER|1989|MGT|computer
satellaview|Satellaview|CONSOLE|1995|Nintendo|console
saturn|Saturn|CONSOLE|1994|Sega|disc
saturnjp|Saturn (JP)|CONSOLE|1994|Sega|disc
scummvm|ScummVM|ENGINE|||chip
scv|Super Cassette Vision|CONSOLE|1984|Epoch|console
sega32x|32X|CONSOLE|1994|Sega|console
sega32xjp|Super 32X|CONSOLE|1994|Sega|console
sega32xna|Genesis 32X|CONSOLE|1994|Sega|console
segacd|Sega CD|CONSOLE|1992|Sega|disc
sfc|Super Famicom|CONSOLE|1990|Nintendo|console
sg-1000|SG-1000|CONSOLE|1983|Sega|console
sgb|Super Game Boy|CONSOLE|1994|Nintendo|gb
snes|Super Nintendo|CONSOLE|1991|Nintendo|console
snesna|Super Nintendo (NA)|CONSOLE|1991|Nintendo|console
solarus|Solarus|ENGINE|||chip
spectravideo|Spectravideo|COMPUTER|1983|Spectravideo|computer
steam|Steam|PC|2003|Valve|monitor
stv|Titan Video|ARCADE|1995|Sega|arcade
sufami|SuFami Turbo|CONSOLE|1996|Bandai|console
supergrafx|SuperGrafx|CONSOLE|1989|NEC|console
supervision|Supervision|HANDHELD|1992|Watara|handheld_v
supracan|Super A'Can|CONSOLE|1995|Funtech|console
switch|Nintendo Switch|HYBRID|2017|Nintendo|switch
symbian|Symbian|HANDHELD|1998|Nokia|phone
tanodragon|Tano Dragon|COMPUTER|1983|Tano|computer
tg16|TurboGrafx-16|CONSOLE|1989|NEC|console
tg-cd|TurboGrafx-CD|CONSOLE|1989|NEC|disc
ti99|TI-99/4A|COMPUTER|1981|Texas Instruments|computer
tic80|TIC-80|ENGINE|2017||chip
to8|TO8|COMPUTER|1986|Thomson|computer
triforce|Triforce|ARCADE|2002|Namco · Sega · Nintendo|arcade
trs-80|TRS-80|COMPUTER|1977|Tandy|computer
type-x|Type X|ARCADE|2004|Taito|arcade
uzebox|Uzebox|CONSOLE|2008|Open source|console
vectrex|Vectrex|CONSOLE|1982|GCE|monitor
vic20|VIC-20|COMPUTER|1980|Commodore|computer
videopac|Videopac G7000|CONSOLE|1978|Philips|console
vircon32|Vircon32|ENGINE|||chip
virtualboy|Virtual Boy|CONSOLE|1995|Nintendo|console
vpinball|Visual Pinball|ARCADE|||arcade
vsmile|V.Smile|CONSOLE|2004|VTech|console
wasm4|WASM-4|ENGINE|||chip
wii|Wii|CONSOLE|2006|Nintendo|wii
wiiu|Wii U|DUAL SCREEN|2012|Nintendo|wiiu
windows|Windows|PC|1985|Microsoft|monitor
windows3x|Windows 3.x|PC|1990|Microsoft|monitor
windows9x|Windows 9x|PC|1995|Microsoft|monitor
wonderswan|WonderSwan|HANDHELD|1999|Bandai|handheld_h
wonderswancolor|WonderSwan Color|HANDHELD|2000|Bandai|handheld_h
x1|X1|COMPUTER|1982|Sharp|computer
x68000|X68000|COMPUTER|1987|Sharp|computer
xbox|Xbox|CONSOLE|2001|Microsoft|console
xbox360|Xbox 360|CONSOLE|2005|Microsoft|disc
xboxone|Xbox One|CONSOLE|2013|Microsoft|disc
zmachine|Z-machine|ENGINE|1979|Infocom|monitor
zx81|ZX81|COMPUTER|1981|Sinclair|computer
zxnext|ZX Spectrum Next|COMPUTER|2017|Sinclair|computer
zxspectrum|ZX Spectrum|COMPUTER|1982|Sinclair|computer
gbh|Game Boy Hacks|HANDHELD|1989|Nintendo|gb
gbah|GBA Hacks|HANDHELD|2001|Nintendo|gba
gbch|Game Boy Color Hacks|HANDHELD|1998|Nintendo|gbc
nesh|NES Hacks|CONSOLE|1985|Nintendo|console
snesh|SNES Hacks|CONSOLE|1991|Nintendo|console
genh|Genesis Hacks|CONSOLE|1989|Sega|console
msu-md|Mega Drive MSU|CONSOLE|1988|Sega|console
snes-msu1|SNES MSU-1|CONSOLE|1991|Nintendo|console
peanutsnative|Switch Native|HYBRID||Peanuts Native|switch
auto-allgames|All Games|COLLECTION|||dex
auto-favorites|Favorites|COLLECTION|||dex
auto-lastplayed|Last Played|COLLECTION|||dex
custom-collections|Collections|COLLECTION|||dex
"""


def systems():
    """Rows as tuples (theme, entry, name, type, year, maker, drawing), numbered by release year."""
    rows = []
    for line in RAW.strip().splitlines():
        theme, name, typ, year, maker, kind = (f.strip() for f in line.split("|"))
        rows.append([theme, None, name, typ, year, maker, kind])
    dated = sorted((r for r in rows if r[4]), key=lambda r: (int(r[4]), r[2].lower()))
    undated = sorted((r for r in rows if not r[4] and r[3] != "COLLECTION"), key=lambda r: r[2].lower())
    for i, r in enumerate(dated + undated, start=1):
        r[1] = i
    for r in rows:
        if r[3] == "COLLECTION":
            r[1] = 0
    return [tuple(r) for r in rows]
