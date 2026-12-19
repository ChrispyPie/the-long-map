"""Narration for Book Two Chapter 1 — 550 BC: Cyrus the Great and the Birth of Persia.
Covers c. 2700–530 BC: Elamite highland roots (Susa & Anshan), Medes & Ecbatana (550 BC),
Pasargadae & the Persian paradise garden (pairidaeza), Lydia & Sardis (c. 547–546 BC),
Babylon & the Cyrus Cylinder (539 BC, bridge to Book One Ch 8), and Cyrus's death & tomb (530 BC).
Strictly fact-based; every claim sourced and labelled A/D/T/S/F; Iranian/Persian perspective.
Upgraded with full place highlights, animated campaign arrows, battle markers, territory transitions,
and 15 verified historical vignettes — reusing all 50 existing Grant Gravitas MP3s untouched.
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
    "anshan": [52.41, 30.01],
    "susa": [48.26, 32.19],
    "pasargadae": [53.17, 30.20],
    "ecbatana": [48.68, 34.80],
    "persepolis": [52.89, 29.93],
    "sardis": [28.04, 38.49],
    "babylon": [44.42, 32.54],
    "opis": [44.70, 33.20],
    "sippar": [44.25, 33.06],
    "zagros": [46.90, 34.60],
    "jerusalem": [35.235, 31.777],
    "alborz": [51.90, 36.20],
    "caspian": [51.50, 40.50],
    "iranian_plateau": [54.80, 33.20],
    "pteria": [34.85, 40.02],
    "delphi": [22.50, 38.48],
    "miletus": [27.28, 37.53],
    "tayma": [38.55, 27.63],
    "parthia": [58.00, 37.20],
    "bactria": [66.90, 36.76],
    "sogdia": [66.96, 39.65],
    "jaxartes": [69.62, 40.28],
    "oxus": [63.50, 38.80],
    "memphis": [31.25, 29.85],
    "nineveh": [43.15, 36.36],
}

# Dynamic Persian Empire expansion polygons for border transitions
PERSIA_MEDIA_RING = [
    [44.4, 36.2], [46.5, 38.2], [50.8, 37.6], [54.0, 36.2], [56.5, 33.0],
    [56.2, 29.6], [54.6, 27.8], [50.8, 28.5], [47.2, 30.3], [46.8, 32.8], [44.6, 34.2], [44.4, 36.2],
]
PERSIA_LYDIA_RING = [
    [26.3, 39.4], [28.0, 41.0], [34.0, 41.4], [41.0, 40.5], [45.0, 38.2],
    [44.4, 36.2], [39.5, 36.8], [35.5, 36.8], [31.5, 36.7], [26.6, 37.0], [26.3, 39.4],
]
PERSIA_BABYLON_RING = [
    [34.6, 31.2], [35.6, 35.8], [39.5, 36.8], [44.6, 35.5], [47.2, 33.0],
    [47.4, 30.3], [44.0, 30.0], [38.2, 31.0], [34.6, 31.2],
]

IRAN = [51.5, 32.2]
EMPIRE = [42.5, 33.8]
FARS = [52.6, 30.1]
WEST = [38.0, 36.2]

# ---------------- Intro (8 beats) ----------------
OPENER = [
    B("The Long Map. Book Two: The Story of the Persians. Chapter One: Cyrus the Great and the Birth of Persia.", F,
      vis=[yr(-550), fo(IRAN, 2.2, ["pasargadae", "anshan", "susa", "ecbatana", "zagros", "alborz"])], amb="desert",
      note="Title card — Book Two launch."),
    B("Imagine the high plateau of Iran in five fifty BC: snow melting from the Zagros peaks into dry valleys and ancient caravan roads.", S, [],
      vis=[fo([49.2, 33.6], 3.2, ["zagros", "alborz", "ecbatana", "susa", "iranian_plateau"])]),
    B("Four great powers share this world: Babylon on the Euphrates, Lydia in the rich west of Anatolia, Egypt along the Nile, and the Medes in the mountains of Iran.", A, ["briant2002", "kuhrt2007"],
      vis=[fo([39.5, 33.5], 1.35, ["babylon", "sardis", "memphis", "ecbatana", "lydia", "media"])],
      claims=[["In the mid-sixth century BC, Babylon, Lydia, Egypt, and Media were the major powers of the Near East.", A, ["briant2002", "kuhrt2007"]]]),
    B("Down in the southern highlands of Fars sits a smaller realm called Parsa, anchored by the ancient city of Anshan.", A, ["potts", "briant2002"],
      vis=[fo(FARS, 4.8, ["anshan", "pasargadae", "persia"])],
      claims=[["Parsa (Persia) lay in the highlands of Fars around the old Elamite city of Anshan.", A, ["potts", "briant2002"]]]),
    B("Its ruler is Cyrus, a king who calls himself King of Anshan, inheriting both Persian tribes and two thousand years of Elamite statecraft.", A, ["cylinder", "potts", "iranica_cyrus"],
      vis=[fo([50.4, 31.1], 4.2, ["anshan", "susa", "elam"])],
      claims=[["Cyrus II styled himself 'King of Anshan', drawing on both Persian and older Elamite traditions.", A, ["cylinder", "potts", "iranica_cyrus"]]]),
    B("Within twenty years, this highland prince will unite the Medes and Persians, defeat Lydia, walk into Babylon, and build the largest empire the world has yet seen.", A, ["abc7", "briant2002", "iranica_cyrus"],
      vis=[fo([46.0, 34.0], 1.3, ["sardis", "babylon", "ecbatana", "pasargadae", "bactria"])],
      claims=[["Between 550 and 539 BC Cyrus defeated Media, Lydia, and Babylon to found the Achaemenid Persian Empire.", A, ["abc7", "briant2002", "iranica_cyrus"]]]),
    B("In this book, every claim carries a source and a label: Attested for ancient evidence, Disputed where scholars disagree, and Tradition for later stories told with respect.", F,
      vis=[fo(IRAN, 2.2, ["pasargadae", "ecbatana", "susa", "iranian_plateau"])]),
    B("That is the world of five fifty BC. Now the story of Persia begins.", F,
      vis=[fo(FARS, 4.6, ["anshan", "pasargadae"])]),
]
OPENER[0]["chapter"] = "The world of 550 BC"
INTRO_BEATS = OPENER

# ---------------- Play (30 beats, 5 scenes) ----------------
SCENE1_ELAM = [
    B("Long before Persia had an empire, the land of Iran already held one of the world's oldest civilizations: Elam.", A, ["potts"],
      vis=[yr(-550), fo([49.8, 31.3], 4.5, ["susa", "anshan", "elam", "karkheh"])],
      claims=[["Elamite civilization flourished in south-western Iran from the third millennium BC.", A, ["potts"]]]),
    B("From Susa on the warm plains to Anshan high in the Zagros valleys, Elamite kings wrote in cuneiform, built ziggurats, and traded with Mesopotamia for two millennia.", A, ["potts"],
      vis=[fo([50.3, 31.1], 4.2, ["susa", "anshan", "zagros", "karkheh"]),
           mig([P["susa"], [50.2, 31.2], P["anshan"]], "Elamite corridor: Susa–Anshan")],
      claims=[["Susa and Anshan were the twin lowland and highland capitals of ancient Elam.", A, ["potts"]]]),
    B("By the first millennium BC, Iranian-speaking peoples — Medes in the north and Persians in the south — settled beside the Elamites, blending their languages, horses, and customs.", A, ["briant2002", "potts"],
      vis=[fo(IRAN, 2.4, ["ecbatana", "zagros", "alborz", "anshan", "iranian_plateau"]),
           mig([[55.0, 37.8], [51.5, 36.0], P["ecbatana"]], "Medes settle north", D),
           mig([[55.5, 35.2], [53.8, 32.5], P["anshan"]], "Persians settle Fars", D)],
      claims=[["Iranian-speaking Medes and Persians settled on the Iranian plateau alongside older Elamite communities.", A, ["briant2002", "potts"]]]),
    B("In five fifty nine BC, Cyrus the Second takes the throne of Anshan. Even his own later cylinder traces his line back as kings of Anshan, not yet emperors of the world.", A, ["cylinder", "iranica_cyrus"],
      vis=[yr(-559), fo(P["anshan"], 6.0, ["anshan", "pasargadae", "persia"])],
      claims=[["Cyrus II ascended the throne around 559 BC and traced his ancestry as kings of Anshan.", A, ["cylinder", "iranica_cyrus"]]]),
]
SCENE1_ELAM[0]["chapter"] = "Elam and the highlands"

SCENE2_MEDES = [
    B("To the north, King Astyages rules the Medes from Ecbatana, high in the cool mountain passes of modern Hamadan.", A, ["abc7", "briant2002"],
      vis=[fo(P["ecbatana"], 4.8, ["ecbatana", "zagros", "media"])],
      claims=[["Astyages ruled Media from Ecbatana (modern Hamadan).", A, ["abc7", "briant2002"]]]),
    B("Greek writers later told dramatic legends that Cyrus was Astyages's own grandson, spared as a baby by a shepherd. Historians treat that family tale as tradition, not proven fact.", T, ["herodotus", "briant2002"],
      vis=[fo([50.5, 32.5], 3.3, ["ecbatana", "anshan", "zagros"])],
      claims=[["Herodotus tells a folkloric legend making Cyrus the grandson of Astyages; modern historians treat it as tradition.", T, ["herodotus", "briant2002"]]]),
    B("What a contemporary Babylonian tablet — the Nabonidus Chronicle — actually records is stark and political. In five fifty BC, Astyages marched against Cyrus, and his own Median army revolted.", A, ["abc7", "kuhrt2007"],
      vis=[yr(-550), fo([50.6, 32.6], 3.4, ["ecbatana", "anshan", "pasargadae"]),
           battle([52.7, 30.8], "Median army mutinies (550 BC)", arrows=[
               {"path": [P["ecbatana"], [50.6, 32.9], [52.5, 31.1]], "side": "enemy", "cert": A, "label": "Astyages marches south"},
               {"path": [P["anshan"], [52.7, 30.8]], "side": "egypt", "cert": A, "label": "Cyrus of Anshan"},
           ])],
      claims=[["The Nabonidus Chronicle states that in 550 BC Astyages marched against Cyrus, his army mutinied, and they handed him over.", A, ["abc7", "kuhrt2007"]]]),
    B("They seized their king in chains and handed him to Cyrus. Cyrus marched into Ecbatana, carried its silver and gold back to Anshan, and spared Astyages's life.", A, ["abc7", "briant2002"],
      vis=[fo([50.4, 32.8], 3.6, ["ecbatana", "anshan"]),
           mig([[52.7, 30.8], [50.7, 32.8], P["ecbatana"]], "Cyrus takes Ecbatana (550 BC)")],
      claims=[["Cyrus took Ecbatana in 550 BC and carried its treasury to Anshan.", A, ["abc7", "briant2002"]]]),
    B("Instead of crushing the Medes, Cyrus folded their nobles and commanders into his own court. To outsiders, the new realm was often called simply the Medes and the Persians.", A, ["briant2002", "kuhrt2007"],
      vis=[fo([50.5, 33.2], 2.5, ["ecbatana", "anshan", "susa", "persia"]),
           border(fade=["media", "elam"], add=[{"zone": "persia", "certainty": "unsure", "coords": PERSIA_MEDIA_RING, "labelAt": [51.2, 33.4], "label": "PERSIAN EMPIRE"}])],
      claims=[["Cyrus integrated Median nobles and commanders into the Achaemenid ruling elite.", A, ["briant2002", "kuhrt2007"]]]),
]
SCENE2_MEDES[0]["chapter"] = "The Medes and Ecbatana"

SCENE3_PASARGADAE = [
    B("To mark his victory, Cyrus builds a new royal capital on the high plain of Fars: Pasargadae.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[yr(-546), fo(P["pasargadae"], 6.2, ["pasargadae", "anshan", "zagros"])],
      claims=[["Cyrus founded Pasargadae on the Murghab plain of Fars as his royal capital.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("Pasargadae looks unlike the crowded brick fortresses of Mesopotamia. Wide limestone pavilions stand open to the mountain air, blending Elamite, Mesopotamian, and Ionian stonework.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[fo(P["pasargadae"], 7.5, ["pasargadae"])],
      claims=[["Pasargadae combined open limestone columned halls with Elamite, Mesopotamian, and Anatolian stonework.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("At one monumental gate, a carved four-winged guardian figure wears an Elamite robe and an Egyptian-style crown — a visual statement that Persia's king rules a world of many peoples.", A, ["stronach1978", "briant2002"],
      vis=[fo(P["pasargadae"], 7.2, ["pasargadae", "susa"])],
      claims=[["Gate R at Pasargadae bears a famous carved four-winged figure in an Elamite robe and Egyptian-style hemhem crown.", A, ["stronach1978", "briant2002"]]]),
    B("Between the palaces, Cyrus lays out straight stone water channels dividing orchards and cypress groves into four symmetrical quarters.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[fo(P["pasargadae"], 7.5, ["pasargadae"])],
      claims=[["Excavations at Pasargadae uncovered stone-lined water channels laying out a four-part geometric royal garden.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("The Persians called such a walled garden a pairidaeza. Borrowed into Greek and then English, that Iranian word became paradise.", A, ["briant2002", "unesco_pasargadae"],
      vis=[fo([52.8, 30.2], 5.4, ["pasargadae", "anshan"])],
      claims=[["The Old Persian word pairidaeza (walled royal garden) passed through Greek paradeisos into English 'paradise'.", A, ["briant2002", "unesco_pasargadae"]]]),
]
SCENE3_PASARGADAE[0]["chapter"] = "Pasargadae and paradise"

SCENE4_LYDIA = [
    B("Far to the west, King Croesus of Lydia watched Media's fall with alarm. Lydia was famously wealthy, minting some of the earliest gold and silver coins in history.", A, ["herodotus", "briant2002"],
      vis=[yr(-547), fo([31.5, 38.8], 3.2, ["sardis", "lydia", "halys", "miletus"])],
      claims=[["Lydia under Croesus was famous for its wealth and early standardized gold and silver coinage.", A, ["herodotus", "briant2002"]]]),
    B("In Greek tradition, Croesus asked the oracle at Delphi whether to attack Persia and was told he would destroy a great empire — never guessing it would be his own.", T, ["herodotus"],
      vis=[fo([29.0, 39.0], 2.5, ["delphi", "sardis", "halys", "pteria"]),
           mig([P["sardis"], [31.5, 39.2], P["pteria"]], "Croesus crosses the Halys", T)],
      claims=[["Herodotus recounts the Delphic oracle's famous ambiguous prophecy to Croesus.", T, ["herodotus"]]]),
    B("Cyrus marched hard across Anatolia in winter, defeated Croesus, and took the steep citadel of Sardis. Scholars still debate whether Sardis fell in five forty seven or five forty six BC, because the Babylonian tablet is broken at that line.", D, ["abc7", "briant2002", "iranica_cyrus"],
      vis=[fo([37.5, 37.8], 1.95, ["ecbatana", "nineveh", "pteria", "halys", "sardis"]),
           battle(P["sardis"], "Siege of Sardis (c. 547–546 BC)", arrows=[
               {"path": [P["ecbatana"], P["nineveh"], [39.5, 38.6], P["pteria"], [31.2, 39.0], P["sardis"]], "side": "egypt", "cert": D, "label": "Cyrus marches across Anatolia"},
           ], cert=D)],
      claims=[["Cyrus defeated Croesus and captured Sardis; whether this occurred in 547 or 546 BC remains debated due to a damaged line in the Nabonidus Chronicle.", D, ["abc7", "briant2002", "iranica_cyrus"]]]),
    B("With Sardis in Persian hands, the Ionian Greek cities of the Aegean coast also fell under Persian governors — opening a rivalry with Greece that will shape our next two chapters.", A, ["herodotus", "briant2002"],
      vis=[fo([29.5, 38.4], 3.4, ["sardis", "miletus", "lydia"]),
           border(fade=["lydia"], add=[{"zone": "persia", "certainty": "unsure", "coords": PERSIA_LYDIA_RING, "labelAt": [31.2, 39.0], "label": "PERSIAN ANATOLIA"}])],
      claims=[["After Sardis fell, Persian commanders subdued the Ionian Greek cities of the Aegean coast.", A, ["herodotus", "briant2002"]]]),
]
SCENE4_LYDIA[0]["chapter"] = "Lydia and the west"

SCENE5_BABYLON = [
    B("Now only one rival stood between Persia and the Mediterranean: the Neo-Babylonian Empire.", A, ["abc7", "kuhrt2007"],
      vis=[yr(-539), fo([42.0, 33.0], 2.4, ["babylon", "susa", "euphrates", "tigris"])],
      claims=[["By 539 BC, the Neo-Babylonian Empire was the last major rival standing between Persia and the Levant.", A, ["abc7", "kuhrt2007"]]]),
    B("Babylon's king, Nabonidus, had alienated the city's powerful priests of Marduk by elevating the moon god Sin and spending ten years away at the desert oasis of Teima.", A, ["abc7", "kuhrt2007"],
      vis=[fo([41.5, 30.2], 2.7, ["babylon", "tayma", "euphrates"]),
           mig([P["babylon"], [41.5, 30.0], P["tayma"]], "Nabonidus at Tayma (10 years)")],
      claims=[["Nabonidus spent roughly a decade at Tayma in northern Arabia and clashed with Babylon's priesthood of Marduk.", A, ["abc7", "kuhrt2007"]]]),
    B("In the autumn of five thirty nine BC, Cyrus struck. At Opis on the Tigris, the Persian army shattered the Babylonian force.", A, ["abc7", "briant2002"],
      vis=[fo([46.0, 32.8], 4.2, ["susa", "opis", "babylon", "tigris"]),
           battle(P["opis"], "Battle of Opis (539 BC)", arrows=[
               {"path": [P["susa"], [46.6, 33.0], P["opis"]], "side": "egypt", "cert": A, "label": "Cyrus strikes on the Tigris"},
           ])],
      claims=[["The Nabonidus Chronicle records that Cyrus defeated the Babylonian army at Opis on the Tigris in October 539 BC.", A, ["abc7", "briant2002"]]]),
    B("Days later, Sippar surrendered without a battle. Then Persian troops under Governor Ugbaru entered Babylon itself — its colossal brick walls and Ishtar Gate taken without a siege.", A, ["abc7", "kuhrt2007"],
      vis=[fo([44.45, 32.85], 5.8, ["opis", "sippar", "babylon", "euphrates", "tigris"]),
           mig([P["opis"], P["sippar"], P["babylon"]], "Sippar surrenders · entry into Babylon")],
      claims=[["According to the Nabonidus Chronicle, Sippar fell without fighting and Ugbaru's troops entered Babylon without a battle.", A, ["abc7", "kuhrt2007"]]]),
    B("Weeks later, Cyrus rode into Babylon in state. Green twigs were laid before him, and he declared peace over the city.", A, ["abc7", "cylinder"],
      vis=[fo([43.5, 32.8], 2.9, ["babylon", "susa", "euphrates"]),
           border(fade=["babylon"], add=[{"zone": "persia", "certainty": "unsure", "coords": PERSIA_BABYLON_RING, "labelAt": [41.6, 33.2], "label": "PERSIAN MESOPOTAMIA"}])],
      claims=[["The Nabonidus Chronicle states that Cyrus entered Babylon peacefully, with green twigs spread before him.", A, ["abc7", "cylinder"]]]),
    B("To justify his rule in Babylonian terms, his scribes buried a barrel-shaped clay inscription in the city walls: the Cyrus Cylinder, now in the British Museum.", A, ["cylinder", "finkel2013"],
      vis=[fo(P["babylon"], 6.0, ["babylon", "euphrates"])],
      claims=[["The Cyrus Cylinder is a baked clay foundation barrel written in Akkadian cuneiform from Babylon, now in the British Museum.", A, ["cylinder", "finkel2013"]]]),
    B("In it, Cyrus claims that Marduk chose him as a righteous king. He promises to rebuild ruined temples, return sacred statues, and let displaced peoples return to their homelands.", A, ["cylinder", "finkel2013", "kuhrt2007"],
      vis=[fo([43.5, 32.4], 3.1, ["babylon", "susa", "anshan"])],
      claims=[["The Cyrus Cylinder describes restoring temples and returning displaced peoples and cult statues to their homelands.", A, ["cylinder", "finkel2013"]]]),
    B("Modern writers sometimes call the Cylinder the first charter of human rights. Historians caution that it was smart imperial diplomacy in traditional Mesopotamian style — yet it genuinely broke with Assyrian and Babylonian mass deportations.", D, ["finkel2013", "kuhrt2007", "iranica_cyrus"],
      vis=[fo(P["babylon"], 5.2, ["babylon"])],
      claims=[["Calling the Cyrus Cylinder a 'human rights charter' is a modern framing; scholars emphasize its traditional Mesopotamian royal rhetoric and pragmatic governance.", D, ["finkel2013", "kuhrt2007", "iranica_cyrus"]]]),
    B("Among the peoples who remembered Cyrus with lasting gratitude were the Judean exiles in Babylonia, whose return to Jerusalem and Second Temple we followed in Book One, Chapter Eight.", A, ["bible", "kuhrt2007", "finkel2013"],
      vis=[yr(-538), fo([39.8, 32.3], 2.8, ["babylon", "jerusalem", "euphrates"]),
           mig([P["babylon"], [41.5, 33.8], [38.5, 34.3], [36.3, 33.4], P["jerusalem"]], "Return of Judean exiles (538 BC)")],
      claims=[["Biblical books (Ezra, Isaiah) credit Cyrus with allowing Judean exiles to return to Jerusalem and rebuild the Temple.", A, ["bible", "kuhrt2007", "finkel2013"]]]),
    B("Cyrus spent his final years campaigning on the distant north-eastern frontier of Central Asia. In five thirty BC, he was killed in battle there — how exactly, ancient accounts disagree.", D, ["herodotus", "briant2002", "iranica_cyrus"],
      vis=[yr(-530), fo([60.0, 36.8], 1.85, ["ecbatana", "parthia", "bactria", "sogdia", "jaxartes", "oxus", "caspian"]),
           battle(P["jaxartes"], "Cyrus falls on the Jaxartes frontier (530 BC)", arrows=[
               {"path": [P["ecbatana"], [54.0, 36.4], P["parthia"], [63.0, 37.0], P["bactria"], [68.2, 39.0], P["jaxartes"]], "side": "egypt", "cert": D, "label": "Eastern campaign: Parthia · Bactria · Jaxartes"},
           ], cert=D)],
      claims=[["Cyrus II died in 530 BC campaigning on the north-eastern frontier of Central Asia; Greek accounts (Herodotus, Ctesias) disagree on the details.", D, ["herodotus", "briant2002", "iranica_cyrus"]]]),
    B("His body was carried home to Pasargadae and laid inside a simple, stepped limestone tomb rising above the plain — a monument that still stands in Iran more than two thousand five hundred years later.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[fo([53.17, 30.20], 6.4, ["pasargadae", "zagros"]),
           mig([P["bactria"], [59.5, 33.5], P["pasargadae"]], "Home to Pasargadae")],
      claims=[["The stepped limestone Tomb of Cyrus at Pasargadae has stood on the plain of Fars since c. 530 BC.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("Cyrus had built an empire in one lifetime, yet left no road system or lasting tax code. That work would fall to a daring nobleman named Darius — the builder of Persepolis, where our next chapter begins.", A, ["briant2002", "kuhrt2007"],
      vis=[fo([52.9, 30.0], 5.6, ["pasargadae", "persepolis", "anshan"])],
      claims=[["Darius I later reorganized the empire into satrapies, built the Royal Road, and founded Persepolis.", A, ["briant2002", "kuhrt2007"]]]),
]
SCENE5_BABYLON[0]["chapter"] = "Babylon and the Cylinder"

PLAY = SCENE1_ELAM + SCENE2_MEDES + SCENE3_PASARGADAE + SCENE4_LYDIA + SCENE5_BABYLON

# Vignettes (15 total: 12 credited Wikimedia Commons photos + 3 custom sepia illustrations)
VIG_SPECS = [
    ("Imagine the high plateau of Iran in five fifty BC", {
        "src": "images/vignettes/persians/p1-zagros.webp",
        "photo": True,
        "alt": "Snow-covered peaks of Oshtoran Kooh in the Zagros Mountains of western Iran",
        "caption": "Zagros Mountains (Oshtoran Kooh), Iran · photo Wiki66, CC BY-SA 3.0",
        "beats": 2,
    }),
    ("Long before Persia had an empire, the land of Iran already held one of the world's oldest civilizations", {
        "src": "images/vignettes/persians/p1-chogha-zanbil.webp",
        "photo": True,
        "alt": "Photograph of the ancient Elamite brick ziggurat of Chogha Zanbil near Susa in Khuzestan, Iran",
        "caption": "Chogha Zanbil Elamite ziggurat near Susa · photo Mobina ghanbaryan, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("To the north, King Astyages rules the Medes from Ecbatana", {
        "src": "images/vignettes/persians/p1-ecbatana.webp",
        "photo": True,
        "alt": "Archaeological excavations of ancient Ecbatana (Hegmataneh) in Hamadan, Iran",
        "caption": "Excavations of ancient Ecbatana (Hegmataneh), Hamadan · photo Behzad39, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("What a contemporary Babylonian tablet — the Nabonidus Chronicle — actually records", {
        "src": "images/vignettes/persians/p1-uniting-tribes.webp",
        "alt": "Sepia illustration of Persian and Median horsemen and standards meeting beneath the Zagros mountains",
        "caption": "The union of Medes and Persians under Cyrus (impression)",
        "beats": 3,
    }),
    ("Pasargadae looks unlike the crowded brick fortresses of Mesopotamia", {
        "src": "images/vignettes/persians/p1-pasargadae-palace.webp",
        "photo": True,
        "alt": "Photograph of the surviving limestone columns of Cyrus's palace at Pasargadae, Iran",
        "caption": "Palace columns at Pasargadae · photo Bernard Gagnon, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("At one monumental gate, a carved four-winged guardian figure", {
        "src": "images/vignettes/persians/p1-winged-genie.webp",
        "photo": True,
        "alt": "Photograph of the carved limestone four-winged guardian relief on Gate R at Pasargadae",
        "caption": "Four-winged guardian relief, Pasargadae · photo Nima Boroumand, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("Between the palaces, Cyrus lays out straight stone water channels", {
        "src": "images/vignettes/persians/p1-pasargadae-gardens.webp",
        "alt": "Sepia illustration of Cyrus's Persian paradise garden at Pasargadae with stone water channels and cypress trees",
        "caption": "The royal pairidaeza garden at Pasargadae (impression)",
        "beats": 2,
    }),
    ("Far to the west, King Croesus of Lydia watched Media's fall with alarm", {
        "src": "images/vignettes/persians/p1-croeseid.webp",
        "photo": True,
        "alt": "Ancient Lydian Croeseid coin struck under King Croesus showing facing foreparts of a lion and a bull",
        "caption": "Lydian Croeseid coin of King Croesus · photo Jastrow, CC BY 2.5",
        "beats": 2,
    }),
    ("Cyrus marched hard across Anatolia in winter", {
        "src": "images/vignettes/persians/p1-sardis.webp",
        "photo": True,
        "alt": "Photograph of ancient stone ruins and columns at Sardis in western Anatolia",
        "caption": "Ruins of Sardis, capital of Lydia · photo Carole Raddato, CC BY-SA 2.0",
        "beats": 2,
    }),
    ("Now only one rival stood between Persia and the Mediterranean", {
        "src": "images/vignettes/persians/p1-nabonidus-chronicle.webp",
        "photo": True,
        "alt": "Cuneiform clay tablet of the Nabonidus Chronicle in the British Museum recording the fall of Babylon in 539 BC",
        "caption": "The Nabonidus Chronicle, British Museum · photo Osama S. M. Amin, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("Days later, Sippar surrendered without a battle", {
        "src": "images/vignettes/persians/p1-ishtar-gate.webp",
        "photo": True,
        "alt": "Photograph of the blue glazed brick Ishtar Gate of ancient Babylon in the Pergamon Museum",
        "caption": "The Ishtar Gate of Babylon (Pergamon Museum) · photo Avi1111, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("Weeks later, Cyrus rode into Babylon in state", {
        "src": "images/vignettes/persians/p1-cyrus-babylon.webp",
        "alt": "Sepia illustration of Persian envoys and soldiers entering the brick gates of Babylon beside the Euphrates",
        "caption": "Cyrus enters Babylon in 539 BC (impression)",
        "beats": 1,
    }),
    ("To justify his rule in Babylonian terms, his scribes buried a barrel-shaped clay inscription", {
        "src": "images/vignettes/persians/p1-cylinder.webp",
        "photo": True,
        "alt": "Photograph of the Cyrus Cylinder, a baked clay barrel covered in Akkadian cuneiform in the British Museum",
        "caption": "The Cyrus Cylinder, British Museum · photo Daderot, CC0",
        "beats": 3,
    }),
    ("His body was carried home to Pasargadae and laid inside a simple, stepped limestone tomb", {
        "src": "images/vignettes/persians/p1-tomb-of-cyrus.webp",
        "photo": True,
        "alt": "Photograph of the stepped limestone Tomb of Cyrus the Great standing on the plain of Pasargadae, Iran",
        "caption": "Tomb of Cyrus the Great, Pasargadae · photo Diego Delso, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("Cyrus had built an empire in one lifetime, yet left no road system", {
        "src": "images/vignettes/persians/p1-persepolis.webp",
        "photo": True,
        "alt": "Photograph of the ruined limestone columns of the Apadana palace at Persepolis, Iran",
        "caption": "Apadana terrace of Persepolis · photo Bernard Gagnon, CC BY-SA 4.0",
        "beats": 1,
    }),
]

for needle, v in VIG_SPECS:
    hits = [b for b in INTRO_BEATS + PLAY if needle in b["steps"][-1]["text"]]
    assert len(hits) == 1, f"Vignette needle {needle!r} matched {len(hits)} beats"
    hits[0]["vignette"] = v

DIGITS = [
    ("five fifty nine BC", "559 BC"),
    ("five fifty BC", "550 BC"),
    ("five forty seven", "547"),
    ("five forty six BC", "546 BC"),
    ("five thirty nine BC", "539 BC"),
    ("five thirty BC", "530 BC"),
    ("two thousand five hundred years", "2,500 years"),
    ("two thousand years", "2,000 years"),
    ("twenty years", "20 years"),
    ("ten years", "10 years"),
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
assert len(PLAY) == 30, len(PLAY)

speech, clean = N1000.speech, N1000.clean

import quick as _quick
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 1 in brief",
    ["pl00", "pl03", "pl06", "pl09", "pl13", "pl16", "pl20", "pl23", "pl24", "pl28", "pl29"],
    ("Book Two, Chapter One, in two minutes.", [fo(IRAN, 2.2, ["pasargadae", "anshan", "ecbatana", "zagros"])])
)
QUICK[-1]["pauseAfter"] = 2000
