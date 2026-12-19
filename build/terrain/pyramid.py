"""The relief tile pyramid: one grid in the map's own projection, shared by the renderer (render_tiles.py),
the DEM fetcher (fetch_tiles.py) and the site (js/app.js reads data/terrain.json).

Projection: d3.geoConicConformal().parallels([30, 40]).rotate([-38, 0]) at scale 1, translate [0, 0]
(the same as js/app.js; data/world.json). Raw units: x right, y down (d3's screen convention).
Tile (n, i, j) covers x in [X0 + i*S, X0 + (i+1)*S], y in [Y0 + j*S, ...] with S = S0 / 2**n; each tile is a
P-pixel WebP plus a 1-pixel bleed on every side (P + 2 px) so neighbours overlap and no seam shows.

Levels: each level covers a lon/lat box (the whole map at the coarse levels, then ever smaller boxes around the
places the story is told), so detail costs download only where it is used and only when that spot is on screen.
Add a region later (Europe, North Africa, Central Asia ...) by adding a box at the levels it needs."""
import math
import numpy as np

S0, P, X0, Y0 = 1.0, 512, -2.0, -2.0
PAR, ROT = (30.0, 40.0), -38.0
# n: (DEM zoom (Terrarium, web mercator), [lon0, lat0, lon1, lat1] boxes covered at this level)
LEVELS = {
    0: (4, [[-20, -2, 95, 66]]),
    1: (5, [[-20, -2, 95, 66]]),
    2: (6, [[-20, -2, 95, 66]]),                     # the whole world map (Europe, North Africa, Middle East, Central Asia)
    3: (7, [[-20, -2, 95, 66]]),                      # the whole world map again, sharper (Europe, Africa, Central Asia)
    4: (8, [[24, 24, 52, 42.5],                       # Egypt (to Thebes/Aswan), Levant, Mesopotamia, Anatolia
           [47, 27, 55.5, 36.5],                     # Elam, Media, Fars: Susa, Ecbatana, Persepolis, Pasargadae
           [8, 37, 19, 46],                          # Italy: Rome (Pompey's triumph, Titus, the Jewish community)
           [36, 20, 44, 26],                         # the Hejaz: Medina, Mecca, Khaybar (the 7th century)
           [6.5, 48.5, 9.5, 50.5],                   # the Rhineland: Mainz, Worms, Speyer (1096)
           [1.5, 44.8, 4.5, 46.8],                   # Clermont (Urban II's call, 1095)
           [-10, 36, -2, 40],                        # Iberia: Lisbon, Granada (1492, 1496-97)
           [21.5, 39.8, 24.5, 41.5],                 # Salonica (the Sephardi refuge after 1492)
           [-10, 35.5, 4.0, 44.0],                   # full Iberia & western Med (Spain, Portugal, Pyrenees)
           [6.0, 36.5, 19.0, 46.5],                  # Italy, Sicily, San Remo, Alps
           [-1.5, 48.0, 4.0, 52.2],                  # London & Paris
           [5.0, 46.5, 22.0, 54.0],                  # Central Europe: Basel, Berlin, Vienna, Prague, Warsaw, Krakow
           [22.0, 45.5, 32.5, 55.5],                 # Eastern Europe: Vilna, Kishinev, Odessa, Kyiv
           [42.5, 12.2, 46.2, 16.5],                 # Yemen: Aden, Sanaa, Bab el-Mandeb (Operation Magic Carpet)
           [32.0, 8.2, 40.5, 16.5],                  # Ethiopia (Addis Ababa, Gondar) & Sudan (Khartoum, Gedaref)
           [49.8, 23.5, 56.6, 27.2],                # Persian Gulf: Bahrain, Qatar, UAE (Abraham Accords)
           [44.0, 24.5, 72.0, 44.5],                # Book Two: full Iran (Zagros, Alborz, Plateau, Fars), Parthia, Bactria, Sogdia, Jaxartes
           [21.5, 36.0, 27.5, 41.5]]),              # Book Two: Aegean coast, Ionia, Delphi
    5: (9, [[30, 28, 46, 38],                         # Egypt to the Euphrates
           [29.5, 24.5, 33.8, 32.0],                 # Nile valley and the full Delta
           [26.0, 36.0, 44.0, 42.2],                 # Anatolia, including Hattusa
           [42.0, 29.8, 49.2, 37.0],                 # Mesopotamia: Nineveh, Assur, Babylon, Nippur, Ur, Susa
           [51.2, 28.8, 54.2, 31.0],                 # Fars: Persepolis, Pasargadae
           [47.6, 34.0, 49.2, 35.4],                 # Ecbatana (Hamadan)
           [10.8, 40.8, 15.2, 43.0],                 # Latium / central Italy: Rome
           [38.6, 23.8, 40.4, 26.0],                 # Medina, Khaybar
           [39.4, 21.0, 40.4, 21.9],                 # Mecca
           [7.3, 48.9, 9.0, 50.3],                   # the Rhineland
           [2.6, 45.4, 3.6, 46.1],                   # Clermont
           [-9.6, 38.4, -8.7, 39.0],                 # Lisbon
           [-4.2, 36.9, -3.2, 37.5],                 # Granada
           [22.4, 40.3, 23.4, 40.9],                 # Salonica
           [6.8, 43.3, 8.8, 44.3],                   # San Remo & Ligurian coast (1920)
           [6.8, 47.1, 8.4, 48.0],                   # Basel (1897)
           [-0.8, 51.1, 0.6, 51.9],                  # London (1917, 1939)
           [1.7, 48.5, 3.0, 49.2],                   # Paris
           [12.4, 52.0, 14.4, 53.0],                 # Berlin
           [13.8, 47.8, 17.2, 50.5],                 # Vienna & Prague
           [18.6, 49.6, 22.0, 52.7],                 # Krakow/Auschwitz & Warsaw
           [24.4, 54.3, 26.2, 55.1],                 # Vilna
           [28.0, 46.0, 31.5, 47.6],                 # Kishinev & Odessa
           [43.2, 12.5, 45.6, 15.8],                 # Yemen: Aden & Sanaa
           [37.0, 8.6, 39.4, 13.0],                  # Ethiopia: Addis Ababa & Gondar
           [32.2, 13.8, 36.2, 15.8],                 # Sudan: Khartoum & Gedaref
           [50.2, 24.1, 55.7, 26.5],                 # Persian Gulf: Bahrain, Doha, Abu Dhabi, Dubai
           [50.5, 32.2, 52.4, 36.0],                # Iran: Tehran & Isfahan
           [44.0, 27.0, 61.5, 39.5],                # Book Two: Zagros, Alborz, Caspian, Iranian Plateau, Elam, Media, Fars, Parthia
           [60.5, 34.5, 71.0, 43.0],                # Book Two: Aria, Bactria, Sogdia, Oxus & Jaxartes
           [21.5, 37.5, 25.0, 39.5],                # Book Two: Delphi & central Greece
           [37.5, 26.5, 40.0, 28.5]]),              # Book Two: Tayma oasis (northern Arabia)
    6: (10, [[32.6, 28.2, 38.8, 35.2],                # Levant (the old 'levant' image)
            [29.8, 29.8, 32.8, 31.8],                 # Nile Delta close-up
            [32.5, 38.5, 36.5, 41.2],                 # central Anatolia / Hattusa
            [43.4, 31.7, 45.6, 33.4],                 # Babylon, Cuthah, Opis, Sippar, Nippur, Al-Yahudu
            [42.6, 35.2, 43.7, 36.8],                 # Nineveh, Dur-Sharrukin, Assur
            [45.6, 30.5, 46.6, 31.4],                 # Ur
            [47.8, 31.7, 48.7, 32.6],                 # Susa
            [52.3, 29.5, 53.6, 30.6],                 # Persepolis, Pasargadae
            [29.5, 30.8, 30.4, 31.4],                 # Alexandria
            [35.7, 35.9, 36.6, 36.5],                 # Antioch
            [11.9, 41.5, 13.1, 42.3],                 # Rome and its coast (Ostia)
            [40.4, 34.5, 41.0, 35.0],                 # Dura-Europos (the synagogue)
            [43.1, 33.2, 43.5, 33.6],                 # Nehardea
            [7.8, 49.1, 8.7, 50.15],                  # Mainz, Worms, Speyer
            [28.6, 40.8, 29.3, 41.3],                 # Constantinople / Istanbul
            [36.9, 36.2, 37.6, 36.8],                 # Marj Dabiq (1516) and Aleppo
            [22.7, 40.5, 23.15, 40.8],                # Salonica
            [7.4, 43.6, 8.2, 44.1],                   # San Remo
            [7.3, 47.35, 7.9, 47.75],                 # Basel
            [-0.45, 51.3, 0.25, 51.7],                # London
            [12.9, 52.25, 13.9, 52.75],               # Berlin
            [19.0, 49.9, 20.2, 50.25],                # Krakow / Auschwitz
            [20.6, 52.0, 21.5, 52.5],                 # Warsaw
            [30.3, 46.2, 31.1, 46.7],                 # Odessa
            [28.5, 46.8, 29.2, 47.2],                 # Kishinev
            [-9.45, 38.55, -8.90, 38.90],             # Lisbon
            [-3.85, 37.05, -3.35, 37.35],             # Granada
            [44.6, 12.55, 45.4, 13.1],                # Aden
            [38.4, 8.75, 39.1, 9.3],                  # Addis Ababa
            [54.1, 24.25, 55.55, 25.4],               # Abu Dhabi & Dubai
            [50.35, 25.1, 51.8, 26.4],                # Bahrain & Doha
            [51.0, 35.4, 51.8, 35.95],                # Tehran
            [51.35, 32.4, 52.05, 32.9],              # Isfahan
            [47.2, 33.8, 50.0, 35.8],                # Book Two: Ecbatana (Hamadan) & Zagros passes
            [51.5, 29.3, 53.8, 30.8],                # Book Two: Anshan, Persepolis & Pasargadae (Fars valleys)
            [27.0, 37.6, 29.0, 39.2],                # Book Two: Sardis & Ionian coast
            [66.0, 36.0, 68.0, 37.5],                # Book Two: Bactria (Balkh)
            [68.0, 40.0, 70.5, 41.8],                # Book Two: Jaxartes (Syr Darya) frontier
            [38.0, 27.2, 39.1, 28.0],                # Book Two: Tayma oasis
            [22.0, 38.1, 23.0, 38.8]]),              # Book Two: Delphi
    7: (11, [[34.0, 29.6, 36.6, 33.6],                # Israel / Judah, Philistia, Transjordan
            [30.8, 29.65, 32.35, 31.40],              # Memphis, Giza, Nile Delta, Goshen, Pi-Ramesses, Tanis
            [34.25, 39.75, 35.05, 40.30],             # Hattusa
            [25.95, 39.75, 26.55, 40.20],             # Troy
            [35.50, 35.35, 36.10, 35.85],             # Ugarit
            [37.70, 36.55, 38.35, 37.10],             # Carchemish
            [36.20, 34.30, 36.85, 34.85],             # Kadesh
            [35.35, 33.85, 35.95, 34.40],             # Byblos
            [37.80, 35.75, 38.40, 36.25],             # Emar
            [36.45, 34.90, 37.05, 35.40],             # Hamath
            [36.05, 35.50, 36.65, 36.00],             # Qarqar
            [36.55, 36.20, 37.15, 36.75],             # Ain Dara
            [35.95, 33.20, 36.65, 33.85],             # Damascus (east edge of the Israel box)
            [44.05, 32.30, 44.75, 32.85],             # Babylon, Kish, Cuthah
            [42.85, 36.10, 43.45, 36.65],             # Nineveh, Dur-Sharrukin
            [45.85, 30.75, 46.35, 31.15],             # Ur
            [48.00, 31.95, 48.50, 32.40],             # Susa
            [52.65, 29.75, 53.40, 30.40],             # Persepolis and Pasargadae
            [29.70, 31.00, 30.15, 31.35],             # Alexandria
            [35.95, 36.05, 36.35, 36.35],             # Antioch
            [12.15, 41.65, 12.75, 42.05],             # Rome and Ostia
            [32.35, 30.85, 32.75, 31.20],             # Pelusium (the Delta's eastern gate)
            [39.35, 24.25, 39.85, 24.70],             # Medina
            [43.55, 33.15, 44.00, 33.50],             # Pumbedita (Fallujah), the Babylonian academies
            [40.60, 34.65, 40.90, 34.85],             # Dura-Europos
            [44.30, 32.95, 44.70, 33.45],             # Ctesiphon, Baghdad
            [44.30, 31.75, 44.60, 32.00],             # Sura
            [43.20, 33.32, 43.45, 33.52],             # Nehardea
            [8.10, 49.20, 8.55, 50.10],               # the Rhine from Speyer to Mainz
            [28.80, 40.90, 29.15, 41.15],            # Constantinople / Istanbul
            [52.1, 29.75, 53.45, 30.45],             # Book Two: Anshan, Persepolis & Pasargadae close-up
            [48.2, 34.45, 49.1, 35.15],              # Book Two: Ecbatana & Mount Alvand close-up
            [27.7, 38.2, 28.4, 38.75],               # Book Two: Sardis citadel close-up
            [44.1, 32.9, 44.95, 33.45]]),            # Book Two: Opis & Sippar close-up
    8: (12, [[34.6, 31.0, 35.75, 32.7],                # the hill country, Jerusalem to Samaria, Lachish, the Dead Sea
            [30.95, 29.72, 31.45, 30.15],             # Giza and Memphis
            [31.50, 30.55, 32.15, 31.20],             # eastern Delta, Goshen, Pi-Ramesses, Tanis
            [34.40, 39.88, 34.90, 40.18],             # Hattusa
            [26.05, 39.85, 26.45, 40.10],             # Troy
            [35.60, 35.45, 35.95, 35.75],             # Ugarit
            [37.85, 36.68, 38.20, 36.98],             # Carchemish
            [36.35, 34.40, 36.70, 34.72],             # Kadesh
            [35.50, 33.98, 35.80, 34.28],             # Byblos
            [37.95, 35.85, 38.25, 36.15],             # Emar
            [36.55, 34.98, 36.95, 35.28],             # Hamath
            [36.15, 35.58, 36.50, 35.90],             # Qarqar
            [36.70, 36.32, 37.00, 36.62],             # Ain Dara
            [36.10, 33.35, 36.50, 33.70],             # Damascus
            [35.05, 32.60, 35.80, 33.25],             # Galilee: Sepphoris, Tiberias, Gamla, Jotapata, the Sea of Galilee
            [34.80, 32.40, 35.05, 32.60],             # Caesarea Maritima
            [35.20, 30.85, 35.60, 31.05],             # the south end of the Dead Sea (below Masada)
            [44.25, 32.42, 44.55, 32.68],             # Babylon
            [43.05, 36.28, 43.30, 36.55],             # Nineveh, Dur-Sharrukin
            [45.98, 30.87, 46.20, 31.05],             # Ur
            [48.15, 32.08, 48.38, 32.30],             # Susa
            [52.78, 29.83, 53.00, 30.02],             # Persepolis
            [53.05, 30.10, 53.30, 30.30],             # Pasargadae
            [12.38, 41.82, 12.58, 41.97],             # Rome
            [35.36, 30.24, 35.56, 30.42],             # Petra
            [32.45, 30.98, 32.65, 31.12],             # Pelusium
            [35.75, 32.60, 36.10, 32.95],             # the Yarmuk gorge and Jabiya side (AD 636)
            [40.68, 34.70, 40.80, 34.80],             # Dura-Europos
            [44.52, 33.04, 44.64, 33.14],             # Ctesiphon
            [44.40, 31.83, 44.50, 31.93],             # Sura
            [8.15, 49.93, 8.35, 50.05],               # Mainz
            [8.30, 49.58, 8.42, 49.68],               # Worms
            [8.38, 49.27, 8.50, 49.36],               # Speyer
            [28.88, 40.98, 29.06, 41.10],             # Constantinople / Istanbul
            [34.98, 32.85, 35.12, 33.00]]),           # Acre (Hattin, Ain Jalut, Safed are in the Galilee and hill-country boxes; Cairo in Giza)
}

# A second map "world" with its own projection and grid (data/world.json "worlds"): TLM_WORLD=americas switches every
# script (fetch, rings, render) to it; tiles go to images/terrain-<world>/, the manifest to data/terrain-<world>.json.
WORLDS = {
    'americas': dict(PAR=(8.0, 42.0), ROT=80.0, X0=-2.0, Y0=-2.0, LEVELS={
        0: (4, [[-150, -56, -10, 76]]),               # past the pan bounds: no bare edge when zoomed out
        1: (5, [[-150, -56, -10, 76]]),
        2: (6, [[-150, -56, -10, 76]]),
        3: (7, [[-128, -42, -32, 60]]),
        4: (8, [[-76.5, 39.0, -69.5, 42.8],              # New Amsterdam / New York, Newport
                [-36.5, -9.8, -33.8, -6.8],               # Recife (Dutch Brazil, Kahal Zur Israel)
                [-70.4, 11.3, -67.9, 12.9],               # Curacao
                [-78.6, 17.6, -75.9, 18.7]]),             # Jamaica
    }),
}
import os as _os
WORLD = _os.environ.get('TLM_WORLD', '')
if WORLD:
    _w = WORLDS[WORLD]; PAR, ROT, X0, Y0, LEVELS = _w['PAR'], _w['ROT'], _w['X0'], _w['Y0'], _w['LEVELS']
SUFFIX = '-' + WORLD if WORLD else ''          # images/terrain<SUFFIX>/, data/terrain<SUFFIX>.json

_y0, _y1 = math.radians(PAR[0]), math.radians(PAR[1])
_f = lambda y: np.tan((math.pi / 2 + y) / 2)
_n = math.log(math.cos(_y0) / math.cos(_y1)) / math.log(_f(_y1) / _f(_y0))
_F = math.cos(_y0) * _f(_y0) ** _n / _n

def fwd(lon, lat):
    """lon/lat (deg, arrays ok) -> raw x, y (y down), as d3 does it"""
    l = np.radians((np.asarray(lon, np.float64) + ROT + 180) % 360 - 180); p = np.radians(np.asarray(lat, np.float64))
    p = np.clip(p, -math.pi / 2 + 1e-6, math.pi / 2 - 1e-6)
    r = _F / _f(p) ** _n
    return r * np.sin(_n * l), -(_F - r * np.cos(_n * l))

def inv(x, y):
    """raw x, y (y down) -> lon/lat (deg)"""
    x = np.asarray(x, np.float64); fy = _F + np.asarray(y, np.float64)   # F - (-y)
    r = np.sign(_n) * np.sqrt(x * x + fy * fy)
    l = np.arctan2(x, np.abs(fy)) * np.sign(fy)
    lat = 2 * np.arctan((_F / r) ** (1 / _n)) - math.pi / 2
    return np.degrees(l / _n) - ROT, np.degrees(lat)

def box_raw(b, steps=60):
    """raw bounding box of a lon/lat box (its edges are curves in the projection)"""
    a, c, e, d = b; t = np.linspace(0, 1, steps)
    lon = np.concatenate([a + (e - a) * t, a + (e - a) * t, np.full(steps, a), np.full(steps, e)])
    lat = np.concatenate([np.full(steps, c), np.full(steps, d), c + (d - c) * t, c + (d - c) * t])
    x, y = fwd(lon, lat); return x.min(), y.min(), x.max(), y.max()

def tiles(n):
    """the tiles of level n: a set of (i, j)"""
    S = S0 / 2 ** n; out = set()
    for b in LEVELS[n][1]:
        x0, y0, x1, y1 = box_raw(b)
        for i in range(math.floor((x0 - X0) / S), math.floor((x1 - X0) / S) + 1):
            for j in range(math.floor((y0 - Y0) / S), math.floor((y1 - Y0) / S) + 1): out.add((i, j))
    return out

def tile_lonlat(n, i, j, pad=0):
    """lon/lat of every pixel centre of tile (n, i, j) incl. the 1-px bleed and an extra pad (for blur context)"""
    S = S0 / 2 ** n; px = S / P; m = 1 + pad; N = P + 2 * m
    xs = X0 + i * S + (np.arange(N) - m + .5) * px; ys = Y0 + j * S + (np.arange(N) - m + .5) * px
    X, Y = np.meshgrid(xs, ys); return inv(X, Y)

if __name__ == '__main__':
    tot = 0
    for n in LEVELS: k = len(tiles(n)); tot += k; print('level', n, 'tiles', k, 'px/deg ~', round(P * 2 ** n / S0 / 57.2958))
    print('total', tot)
