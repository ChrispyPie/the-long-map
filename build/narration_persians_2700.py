"""Narration for Book Two Chapter 1 — c. 2700 BC: Elam, the Iranian Plateau, and the Indo-Iranian Migration.
Covers c. 2700–647 BC: the geography of the Iranian Plateau (Zagros, Alborz, Mount Damavand, Caspian, Persian Gulf,
Dasht-e Kavir & Dasht-e Lut), Elamite civilization at Susa, Chogha Zanbil, and highland Anshan (language isolate
whose homeland became Persia's bedrock), the Indo-Iranian migration from the Central Asian steppe across the Oxus
onto the Iranian Plateau (Medes & Persians), and Ashurbanipal's sack of Susa in 647 BC.
Strictly fact-based; every claim sourced and labelled A/D/T/S/F; Iranian/Persian perspective.
"""
import re
import narration_jews_1000 as N1000

A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

def mig(path, label, cert=A):
    return {"type": "migration", "path": path, "label": label, "cert": cert}

def battle(at, label, arrows=(), cert=A, hold=1600):
    x = {"type": "battle", "at": at, "label": label, "cert": cert, "sfx": "battle", "sfxHold": hold}
    if arrows:
        x["arrows"] = list(arrows)
    return x

def border(fade=(), add=()):
    x = {"type": "border"}
    if fade:
        x["fade"] = [{"zone": z} for z in fade]
    if add:
        x["add"] = list(add)
    return x

P = {
    "susa": [48.26, 32.19],
    "choghazanbil": [48.52, 32.01],
    "anshan": [52.41, 30.01],
    "zagros": [46.90, 34.60],
    "alborz": [51.90, 36.20],
    "damavand": [52.11, 35.95],
    "caspian": [51.50, 40.50],
    "gulf": [51.50, 26.80],
    "iranian_plateau": [54.80, 33.20],
    "dasht_e_kavir": [54.80, 34.70],
    "dasht_e_lut": [58.80, 30.60],
    "steppe": [64.00, 44.50],
    "oxus": [63.50, 38.80],
    "bactria": [66.90, 36.76],
    "sogdia": [66.96, 39.65],
    "ecbatana": [48.68, 34.80],
    "nineveh": [43.15, 36.36],
    "babylon": [44.42, 32.54],
}

FARS_PERSIA_RING = [
    [50.8, 28.5], [54.8, 27.9], [56.2, 29.8], [54.6, 31.6], [51.6, 31.8], [50.4, 30.2], [50.8, 28.5],
]

# Approximate Bronze Age steppe grassland belt (Sintashta-Andronovo horizons, c. 2100-1400 BC) north of the Aral Sea:
# drawn as an "unsure" zone so the grasslands the narration names are visible on the map.
STEPPE_RING = [
    [51.5, 46.5], [55.0, 51.5], [62.0, 53.5], [71.0, 53.5], [79.0, 51.0], [80.0, 46.5],
    [74.0, 43.0], [66.0, 42.6], [59.0, 43.4], [53.5, 44.2], [51.5, 46.5],
]
STEPPE_ZONE = {"zone": "steppe", "certainty": "unsure", "label": "CENTRAL ASIAN STEPPE (GRASSLANDS)",
               "labelAt": [65.5, 48.6], "coords": STEPPE_RING}
PERSIA_ZONE = {"zone": "persia", "certainty": "unsure", "label": "PARSA (FARS)", "labelAt": [54.0, 29.0],
               "coords": FARS_PERSIA_RING}

IRAN = [53.2, 33.0]
ELAM_VIEW = [50.5, 31.1]
STEPPE_VIEW = [60.5, 40.6]

# ---------------- Intro (8 beats) ----------------
OPENER = [
    B("The Long Map. Book Two: The Story of the Persians. Chapter One: Elam, the Iranian Plateau, and the Indo-Iranian Migration.", F,
      vis=[yr(-2700), fo(IRAN, 2.0, ["iranian_plateau", "zagros", "alborz", "susa", "anshan", "caspian", "gulf"])], amb="desert",
      note="Title card — Book Two Chapter 1."),
    B("The story of Iran and the Persian people begins around twenty seven hundred BC — nearly two thousand years before the name Persia was first written down.", A, ["potts", "iranica_elam"],
      vis=[fo(IRAN, 2.2, ["iranian_plateau", "susa", "anshan", "zagros", "alborz"])],
      claims=[["Elam was a literate urban state on Iranian soil by c. 2700 BC; the name Persia (Assyrian Parsua) first appears in writing in the 9th century BC.", A, ["potts", "iranica_elam"]]]),
    B("Look at the land itself: a high, rugged plateau ringed by the snow-capped Zagros in the west and the towering Alborz in the north.", A, ["iranica_elam"],
      vis=[fo([50.8, 34.2], 2.7, ["zagros", "alborz", "damavand", "caspian", "iranian_plateau"])]),
    B("At its heart lie two vast salt deserts — the Dasht-e Kavir and the Dasht-e Lut — pushing cities and caravan roads out toward the wetter mountain rims.", A, ["iranica_elam"],
      vis=[fo([56.8, 32.6], 2.3, ["dasht_e_kavir", "dasht_e_lut", "iranian_plateau", "zagros", "alborz"])],
      claims=[["Iran's arid central basins pushed early towns and trade corridors into the foothills of the Zagros and Alborz ranges.", A, ["iranica_elam"]]]),
    B("Between the Caspian Sea and the Persian Gulf, those mountain valleys formed natural highways linking Mesopotamia to Central Asia and India.", A, ["potts", "iranica_elam"],
      vis=[fo([60.0, 33.0], 0.78, ["caspian", "gulf", "susa", "anshan", "bactria"])],
      claims=[["The Iranian Plateau served as a Bronze Age trade bridge between Mesopotamia, Central Asia, and the Indus.", A, ["potts", "iranica_elam"]]]),
    B("Here, around twenty seven hundred BC, one of the world's oldest civilizations was already thriving: the kingdom of Elam.", A, ["potts", "iranica_elam", "unesco_susa"],
      vis=[fo(ELAM_VIEW, 3.2, ["susa", "choghazanbil", "anshan", "elam"])],
      claims=[["Elam emerged as a literate state on Iranian soil by c. 2700 BC.", A, ["potts", "iranica_elam"]]]),
    B("And far to the north, across the grasslands of Central Asia, horse-riding pastoralists would later move south — bringing the Iranian languages onto this very plateau.", D, ["sintashta2007", "iranica_aryans"],
      vis=[fo(STEPPE_VIEW, 1.35, ["oxus", "iranian_plateau"]), border(add=[STEPPE_ZONE]),
           mig([[64.5, 47.6], [63.6, 42.6], P["oxus"], [59.5, 35.6]], "Later Indo-Iranian movement south (2nd millennium BC)", D)],
      claims=[["Indo-Iranian-speaking pastoralists migrated south from the Central Asian steppe toward Iran during the second millennium BC; exact routes and dates remain debated.", D, ["sintashta2007", "iranica_aryans"]]]),
    B("Two worlds — ancient Elamite towns and incoming Iranian peoples — would meet in these mountains and give birth to Persia.", A, ["potts", "briant2002"],
      vis=[fo(ELAM_VIEW, 3.0, ["susa", "anshan", "zagros", "ecbatana"]), border(fade=["steppe"])],
      claims=[["Persian civilization emerged from the blending of Iranian-speaking newcomers with the older Elamite society of Fars and Khuzestan.", A, ["potts", "briant2002"]]]),
]

OPENER[0]["chapter"] = "The world of c. 2700 BC"
INTRO_BEATS = [dict(b, id=f"in{i:02d}") for i, b in enumerate(OPENER)]

# ---------------- Play (28 beats) ----------------
RAW = [
    # Act I: The Geography of Iran (0-3)
    B("Every story in Iran starts with the mountains. Along the western wall rise the Zagros — parallel limestone ridges trapping winter snow and feeding green highland valleys.", A, ["iranica_elam"],
      vis=[yr(-2700), fo([48.5, 33.4], 3.3, ["zagros", "susa", "ecbatana", "anshan"])], amb="desert"),
    B("Along the northern rim stands the Alborz wall, crowned by Mount Damavand, overlooking the Caspian Sea to the north and the dry plateau to the south.", A, ["iranica_elam"],
      vis=[fo([52.0, 36.6], 3.6, ["alborz", "damavand", "caspian", "dasht_e_kavir"])],
      claims=[["Mount Damavand (5,610 m) in the Alborz range separates the lush Caspian coast from the dry Iranian Plateau.", A, ["iranica_elam"]]]),
    B("Unlike Egypt or Babylon, Iran had no single great river valley uniting everyone. Instead, life clung to mountain springs, oases, and high passes.", A, ["potts", "iranica_elam"],
      vis=[fo([54.2, 32.5], 2.5, ["iranian_plateau", "dasht_e_kavir", "dasht_e_lut", "zagros", "gulf"])],
      claims=[["Geography shaped Iran into a network of highland valleys and oasis corridors rather than one river valley.", A, ["potts", "iranica_elam"]]]),
    B("That made Iran hard to conquer from outside — and rich in tin, lapis, copper, and stone coveted by the cities of Mesopotamia.", A, ["potts"],
      vis=[fo([49.2, 32.2], 1.75, ["susa", "babylon", "anshan", "bactria"])],
      claims=[["Mesopotamian states relied on trade across the Iranian Plateau for stone, metals, and lapis lazuli.", A, ["potts"]]]),

    # Act II: Ancient Elam — Susa, Chogha Zanbil & Anshan (4-13)
    B("On the warm plains of south-western Iran stood Susa, occupied for more than six thousand years and already a major city by twenty seven hundred BC.", A, ["unesco_susa", "potts"],
      vis=[fo(P["susa"], 5.2, ["susa", "elam", "zagros"])],
      claims=[["Susa was settled by the fifth millennium BC and served as Elam's chief lowland capital from the third millennium BC.", A, ["unesco_susa", "potts"]]]),
    B("Long before kings carved empires, Susa's potters painted thin clay beakers with leaping mountain ibexes and racing hounds — art of startling grace.", A, ["unesco_susa", "potts"],
      vis=[fo(P["susa"], 5.6, ["susa"])],
      claims=[["Susa I painted pottery (c. 4000 BC) shows sophisticated urban craftsmanship in south-western Iran.", A, ["unesco_susa", "potts"]]]),
    B("Yet Elam was never just one lowland city. Its rulers called themselves Kings of Anshan and Susa, binding the warm plain to the high valley of Anshan in Fars.", A, ["potts", "iranica_elam"],
      vis=[fo(ELAM_VIEW, 3.2, ["susa", "anshan", "elam", "zagros"]),
           mig([P["susa"], [50.4, 31.1], P["anshan"]], "Susa–Anshan royal axis", A)],
      claims=[["Elamite monarchs styled themselves 'King of Anshan and Susa', linking Khuzestan's lowlands with the highlands of Fars.", A, ["potts", "iranica_elam"]]]),
    B("Elamite scribes wrote on clay tablets in cuneiform — and Elamite was a language isolate, unrelated to either Sumerian, Semitic, or later Persian.", A, ["potts", "iranica_elam"],
      vis=[fo(ELAM_VIEW, 3.2, ["susa", "anshan", "elam"])],
      claims=[["Elamite was a language isolate written in cuneiform for over two millennia.", A, ["potts", "iranica_elam"]]]),
    B("Around twelve fifty BC, the Middle Elamite king Untash-Napirisha built a sacred city southeast of Susa: Chogha Zanbil.", A, ["unesco_chogha", "potts"],
      vis=[yr(-1250), fo(P["choghazanbil"], 6.0, ["choghazanbil", "susa", "elam"])],
      claims=[["King Untash-Napirisha founded the sacred city and brick ziggurat of Chogha Zanbil (Dur-Untash) c. 1250 BC.", A, ["unesco_chogha", "potts"]]]),
    B("Its five-story stepped brick ziggurat rose over fifty metres above the plain, dedicated to Inshushinak, protector of Susa.", A, ["unesco_chogha"],
      vis=[fo(P["choghazanbil"], 6.2, ["choghazanbil", "susa"])],
      claims=[["Chogha Zanbil is the largest and best-preserved ziggurat outside Mesopotamia.", A, ["unesco_chogha"]]]),
    B("From this same golden age comes a nearly two-tonne bronze statue of Queen Napir-Asu, cast solid in Susa with an Elamite curse protecting her image.", A, ["potts", "iranica_elam"],
      vis=[fo(P["susa"], 5.6, ["susa", "choghazanbil"])],
      claims=[["The life-size bronze statue of Queen Napir-Asu (c. 1300 BC, Louvre) showcases Middle Elamite metallurgy.", A, ["potts", "iranica_elam"]]]),
    B("Elam was powerful enough to raid Babylon itself in eleven fifty eight BC, carrying Hammurabi's famous law stele back to Susa as a trophy.", A, ["potts", "kuhrt"],
      vis=[yr(-1158), fo([46.4, 32.4], 4.2, ["susa", "babylon", "elam"]),
           mig([P["susa"], [46.3, 32.4], P["babylon"]], "Elamite raid on Babylon (1158 BC)", A)],
      claims=[["Elamite king Shutruk-Nahhunte raided Babylon in 1158 BC and carried the Stele of Hammurabi to Susa.", A, ["potts", "kuhrt"]]]),
    B("For two thousand years, Elam traded gold, carnelian, and lapis all the way from the Indus Valley and Central Asia to the Persian Gulf.", A, ["potts", "unesco_susa"],
      vis=[fo([60.5, 31.5], 0.75, ["susa", "anshan", "gulf", "bactria"])],
      claims=[["Archaeology at Susa reveals long-distance trade networks linking Elam with Central Asia and the Indus.", A, ["potts", "unesco_susa"]]]),
    B("Remember Elam well: even after Elamite kings fell, their scribes, seals, and highland capital at Anshan would become the administrative backbone of Persia.", A, ["potts", "briant2002"],
      vis=[fo(ELAM_VIEW, 3.2, ["anshan", "susa", "elam"])],
      claims=[["Achaemenid administration at Persepolis still kept thousands of treasury and ration tablets in the Elamite language.", A, ["potts", "briant2002"]]]),

    # Act III: The Indo-Iranian Migration (14-21)
    B("Meanwhile, far to the north, a slower movement was reshaping Eurasia. On the steppes of Central Asia lived horse-herding, chariot-building pastoralists.", D, ["sintashta2007", "iranica_aryans"],
      vis=[yr(-1800), fo([63.5, 42.0], 1.6, ["sogdia", "oxus", "caspian"]), border(add=[STEPPE_ZONE])],
      claims=[["Archaeologists link early Indo-Iranian speakers to the Sintashta and Andronovo Bronze Age horizons of the Central Asian steppe (c. 2100–1400 BC).", D, ["sintashta2007", "iranica_aryans"]]]),
    B("Linguists call their shared ancestral tongue Indo-Iranian — the mother of both ancient Sanskrit in India and the Iranian languages of Persia and Media.", A, ["iranica_aryans"],
      vis=[fo([60.5, 40.0], 1.35, ["oxus", "iranian_plateau"])],
      claims=[["Old Avestan, Old Persian, and Vedic Sanskrit share grammar, vocabulary, and poetic metres proving a common Indo-Iranian origin.", A, ["iranica_aryans"]]]),
    B("They called themselves Arya — meaning noble or hospitable — the very root behind the name Iran, Land of the Iranians.", A, ["iranica_aryans"],
      vis=[fo([58.0, 36.0], 1.7, ["iranian_plateau", "bactria", "oxus", "caspian"])],
      claims=[["The self-designation Arya (Old Persian Ariya) is the etymological root of the name Iran.", A, ["iranica_aryans"]]]),
    B("Across the second millennium BC, waves of these pastoralists moved south toward the Oxus River and the oasis towns of Bactria and Margiana.", D, ["sintashta2007", "iranica_aryans"],
      vis=[yr(-1500), fo([65.0, 41.0], 1.25, ["sogdia", "oxus", "bactria"]),
           mig([P["steppe"], [65.2, 41.2], P["oxus"], P["bactria"]], "Indo-Iranian southward movement", D)],
      claims=[["Indo-Iranian groups interacted with the Bactria-Margiana oasis civilization along the Oxus before moving onto the Iranian Plateau; exact routes and chronology are disputed.", D, ["sintashta2007", "iranica_aryans"]]]),
    B("Here, steppe herders met wealthy oasis cities famous for bronze seals, alabaster vessels, and irrigated farming — blending nomadic mobility with settled life.", A, ["sintashta2007"],
      vis=[fo(P["bactria"], 3.5, ["bactria", "oxus", "sogdia"])],
      claims=[["The Bactria-Margiana Archaeological Complex (BMAC) flourished along the Oxus with bronze metallurgy and oasis agriculture.", A, ["sintashta2007"]]]),
    B("Gradually, Iranian-speaking branches pushed west across the northern plateau — skirting the central salt deserts toward the green pastures of the Zagros.", D, ["iranica_aryans", "iranica_media"],
      vis=[yr(-1200), fo([60.0, 35.0], 0.85, ["bactria", "alborz", "dasht_e_kavir", "ecbatana", "zagros"]), border(fade=["steppe"]),
           mig([P["bactria"], [60.0, 36.4], [54.5, 36.0], P["ecbatana"]], "Westward Iranian migration", D)],
      claims=[["Western Iranian groups — ancestors of the Medes and Persians — settled across the Zagros and plateau rims during the late second and early first millennia BC.", D, ["iranica_aryans", "iranica_media"]]]),
    B("One major branch, the Medes, settled in the central and northern Zagros around the crossroads that would become Ecbatana.", A, ["iranica_media", "iranica_ecbatana"],
      vis=[fo([48.7, 35.0], 3.5, ["ecbatana", "media", "zagros"])],
      claims=[["The Medes settled across the central Zagros around Ecbatana (modern Hamadan).", A, ["iranica_media", "iranica_ecbatana"]]]),
    B("Another branch, the Parsa — the Persians — moved south along the Zagros chain into the highlands of Fars, settling right beside the Elamites around Anshan.", A, ["potts", "briant2002"],
      vis=[yr(-1000), fo([50.8, 32.0], 3.1, ["ecbatana", "zagros", "anshan", "susa"]),
           mig([P["ecbatana"], [49.8, 32.8], P["anshan"]], "Parsa move into Fars (Anshan)", D)],
      claims=[["Persian-speaking groups settled in Fars around Anshan alongside the existing Elamite population.", A, ["potts", "briant2002"]]]),

    # Act IV: The Fall of Elam & Birth of Fars (22-27)
    B("By the seventh century BC, the mighty Neo-Assyrian Empire to the west saw Elam as a stubborn rival sheltering Babylonian rebels.", A, ["potts", "kuhrt"],
      vis=[yr(-653), fo([46.0, 34.0], 3.0, ["nineveh", "assyria", "susa", "babylon", "elam"])],
      claims=[["Neo-Assyrian kings fought repeated wars against Elam over control of southern Mesopotamia.", A, ["potts", "kuhrt"]]]),
    B("In six forty seven BC, Assyrian king Ashurbanipal marched down from Nineveh and stormed Susa itself.", A, ["potts", "kuhrt"],
      vis=[yr(-647), fo([46.5, 33.8], 3.3, ["nineveh", "susa", "choghazanbil", "elam"]),
           mig([P["nineveh"], [45.6, 34.3], P["susa"]], "Ashurbanipal's march (647 BC)", A),
           battle(P["susa"], "Sack of Susa (647 BC)", [{"side": "enemy", "path": [P["nineveh"], P["susa"]], "cert": A}], A)],
      claims=[["In 647 BC, Ashurbanipal's Assyrian army sacked Susa and devastated Elamite cities.", A, ["potts", "kuhrt"]]]),
    B("Ashurbanipal boasted on palace reliefs that he flattened Susa's ziggurats, smashed its royal tombs, and sowed salt over its fields.", A, ["potts", "kuhrt"],
      vis=[fo(P["susa"], 4.8, ["susa", "choghazanbil"])],
      claims=[["Ashurbanipal's Nineveh reliefs and annals depict the destruction of Susa and Elamite towns in 647 BC.", A, ["potts", "kuhrt"]]]),
    B("Elam was broken as an imperial power — leaving a sudden vacuum in the highlands of Fars.", A, ["potts", "briant2002"],
      vis=[fo(ELAM_VIEW, 3.2, ["susa", "anshan", "zagros"]),
           border(fade=["elam"], add=[PERSIA_ZONE])],
      claims=[["The Assyrian devastation of Susa weakened Elamite central authority and opened Fars to rising Persian rulers.", A, ["potts", "briant2002"]]]),
    B("In the mountain valley of Anshan, local Persian chiefs stepped into the old Elamite shoes — calling themselves Kings of Anshan and keeping Elam's scribes.", A, ["potts", "briant2002", "iranica_cyrus"],
      vis=[fo(P["anshan"], 4.6, ["anshan", "persia", "zagros"])],
      claims=[["Early Persian rulers — ancestors of Cyrus II — adopted the Elamite royal title 'King of Anshan'.", A, ["potts", "briant2002", "iranica_cyrus"]]]),
    B("The land was ready. Next, we meet the thinker who shaped the Persian mind for three thousand years — Zarathustra — and the Median empire that shattered Assyria.", A, ["boyce1979", "iranica_media"],
      vis=[fo(IRAN, 2.1, ["iranian_plateau", "bactria", "ecbatana", "anshan", "nineveh"])]),
]

RAW[0]["chapter"] = "The Iranian Plateau"
RAW[4]["chapter"] = "Ancient Elam: Susa and Anshan"
RAW[14]["chapter"] = "The Indo-Iranian Migration"
RAW[22]["chapter"] = "647 BC and the opening of Fars"
PLAY = [dict(b, id=f"pl{i:02d}") for i, b in enumerate(RAW)]

# ---------------- Vignettes (10 verified Wikimedia Commons historical photos) ----------------
VIG_SPECS = [
    ("Every story in Iran starts with the mountains.", {
        "src": "images/vignettes/persians/p1-zagros.webp",
        "photo": True,
        "alt": "Snow-dusted peaks of the Zagros Mountains in western Iran",
        "caption": "Zagros Mountains (Oshtoran Kooh), Iran · photo Wiki66, CC BY-SA 3.0",
        "beats": 1,
    }),
    ("Along the northern rim stands the Alborz wall, crowned by Mount Damavand", {
        "src": "images/vignettes/persians/c1-damavand.webp",
        "photo": True,
        "alt": "Snow-capped volcanic cone of Mount Damavand rising in the Alborz Mountains of Iran",
        "caption": "Mount Damavand (5,610 m), Alborz Mountains · photo Safa.daneshvar, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("On the warm plains of south-western Iran stood Susa", {
        "src": "images/vignettes/persians/c1-susa-mound.webp",
        "photo": True,
        "alt": "Archaeological ruins and ancient mound of Susa in Khuzestan, south-western Iran",
        "caption": "Ancient archaeological mound of Susa, Iran · photo Saeedhamedian, CC0",
        "beats": 1,
    }),
    ("Long before kings carved empires, Susa's potters painted thin clay beakers", {
        "src": "images/vignettes/persians/c1-susa-ibex.webp",
        "photo": True,
        "alt": "Painted terracotta Susa I beaker with stylized mountain ibex from c. 4000 BC in the Louvre",
        "caption": "Susa I painted ibex beaker (c. 4000 BC, Louvre) · photo Marie-Lan Nguyen, PD",
        "beats": 2,
    }),
    ("Around twelve fifty BC, the Middle Elamite king Untash-Napirisha built a sacred city", {
        "src": "images/vignettes/persians/p1-chogha-zanbil.webp",
        "photo": True,
        "alt": "Stepped brick ziggurat of Chogha Zanbil built by Elamite king Untash-Napirisha c. 1250 BC",
        "caption": "Chogha Zanbil Elamite ziggurat (c. 1250 BC) · photo Mobina ghanbaryan, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("From this same golden age comes a nearly two-tonne bronze statue of Queen Napir-Asu", {
        "src": "images/vignettes/persians/c1-napir-asu.webp",
        "photo": True,
        "alt": "Bronze statue of Elamite Queen Napir-Asu from Susa, c. 1300 BC, in the Louvre",
        "caption": "Bronze statue of Elamite Queen Napir-Asu (c. 1300 BC, Louvre) · photo Shonagon, CC0",
        "beats": 2,
    }),
    ("For two thousand years, Elam traded gold, carnelian, and lapis", {
        "src": "images/vignettes/persians/c1-susa-jewelry.webp",
        "photo": True,
        "alt": "Bronze Age jewelry from Susa combining Indus, Central Asian, and Iranian materials (2600–1700 BC)",
        "caption": "Bronze Age jewelry found at Susa (2600–1700 BC) · photo Darafsh, CC BY-SA 3.0",
        "beats": 1,
    }),
    ("Across the second millennium BC, waves of these pastoralists moved south toward the Oxus", {
        "src": "images/vignettes/persians/c1-oxus-amu.webp",
        "photo": True,
        "alt": "Satellite view of the Oxus (Amu Darya) river corridor across Central Asia",
        "caption": "The Oxus (Amu Darya) river oasis corridor · NASA MODIS, Public Domain",
        "beats": 1,
    }),
    ("Here, steppe herders met wealthy oasis cities famous for bronze seals", {
        "src": "images/vignettes/persians/c1-bmac-seal.webp",
        "photo": True,
        "alt": "Bronze compartmented stamp seal from the Bactria-Margiana oasis civilization in the Louvre",
        "caption": "Bactria-Margiana bronze seal (c. 2000 BC, Louvre) · photo Zunkir, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("Ashurbanipal boasted on palace reliefs that he flattened Susa's ziggurats", {
        "src": "images/vignettes/persians/c1-sack-elam.webp",
        "photo": True,
        "alt": "Assyrian stone relief of Ashurbanipal's army destroying an Elamite city in 647 BC, British Museum",
        "caption": "Ashurbanipal's army sacking Elam (647 BC relief, British Museum) · CC BY-SA 3.0",
        "beats": 2,
    }),
]

for needle, v in VIG_SPECS:
    hits = [b for b in INTRO_BEATS + PLAY if needle in b["steps"][-1]["text"]]
    assert len(hits) == 1, f"Vignette needle {needle!r} matched {len(hits)} beats"
    hits[0]["vignette"] = v

DIGITS = [
    ("twenty seven hundred BC", "2700 BC"),
    ("twelve fifty BC", "1250 BC"),
    ("eleven fifty eight BC", "1158 BC"),
    ("six forty seven BC", "647 BC"),
    ("six thousand years", "6,000 years"),
    ("three thousand years", "3,000 years"),
    ("two thousand years", "2,000 years"),
    ("fifty metres", "50 metres"),
]

def displayed(t):
    for a, b in DIGITS:
        t = t.replace(a, b)
    return t

for b in INTRO_BEATS + PLAY:
    c = b["steps"][-1]
    assert c["type"] == "caption"
    assert not re.search(r"[()\d]", c["text"]), c["text"]
    d = displayed(c["text"])
    if d != c["text"]:
        c["display"] = d

for a, _ in DIGITS:
    assert any(a in b["steps"][-1]["text"] for b in INTRO_BEATS + PLAY), f"Unused DIGITS key: {a}"

assert len(INTRO_BEATS) == 8, len(INTRO_BEATS)
assert len(PLAY) == 28, len(PLAY)

speech, clean = N1000.speech, N1000.clean

import quick as _quick
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 1 in brief",
    ["pl00", "pl04", "pl06", "pl08", "pl14", "pl17", "pl21", "pl23", "pl26", "pl27"],
    ("Book Two, Chapter One, in two minutes.", [fo(IRAN, 2.0, ["iranian_plateau", "susa", "anshan", "zagros"])])
)
QUICK[-1]["pauseAfter"] = 2000
