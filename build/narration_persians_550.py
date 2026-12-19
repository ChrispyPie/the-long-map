"""Narration for Book Two Chapter 1 — 550 BC: Cyrus the Great and the Birth of Persia.
Covers c. 2700–530 BC: Elamite highland roots (Susa & Anshan), Medes & Ecbatana (550 BC),
Pasargadae & the Persian paradise garden (pairidaeza), Lydia & Sardis (c. 547–546 BC),
Babylon & the Cyrus Cylinder (539 BC, bridge to Book One Ch 8), and Cyrus's death & tomb (530 BC).
Strictly fact-based; every claim sourced and labelled A/D/T/S/F; Iranian/Persian perspective.
"""
import re
import narration_jews_1000 as N1000

A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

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
    "jerusalem": [35.23, 31.78],
}

IRAN = [51.5, 32.2]
EMPIRE = [42.5, 33.8]
FARS = [52.6, 30.1]
WEST = [38.0, 36.2]

# ---------------- Intro (8 beats) ----------------
OPENER = [
    B("The Long Map. Book Two: The Story of the Persians. Chapter One: Cyrus the Great and the Birth of Persia.", F,
      vis=[yr(-550), fo(IRAN, 2.2, ["pasargadae", "anshan", "susa", "ecbatana"])], amb="desert",
      note="Title card — Book Two launch."),
    B("Imagine the high plateau of Iran in five fifty BC: snow melting from the Zagros peaks into dry valleys and ancient caravan roads.", S, [],
      vis=[fo(P["zagros"], 3.8, ["zagros", "ecbatana", "susa"])]),
    B("Four great powers share this world: Babylon on the Euphrates, Lydia in the rich west of Anatolia, Egypt along the Nile, and the Medes in the mountains of Iran.", A, ["briant2002", "kuhrt2007"],
      vis=[fo(EMPIRE, 1.45, ["babylon", "sardis", "ecbatana"])],
      claims=[["In the mid-sixth century BC, Babylon, Lydia, Egypt, and Media were the major powers of the Near East.", A, ["briant2002", "kuhrt2007"]]]),
    B("Down in the southern highlands of Fars sits a smaller realm called Parsa, anchored by the ancient city of Anshan.", A, ["potts", "briant2002"],
      vis=[fo(FARS, 5.2, ["anshan", "pasargadae"])],
      claims=[["Parsa (Persia) lay in the highlands of Fars around the old Elamite city of Anshan.", A, ["potts", "briant2002"]]]),
    B("Its ruler is Cyrus, a king who calls himself King of Anshan, inheriting both Persian tribes and two thousand years of Elamite statecraft.", A, ["cylinder", "potts", "iranica_cyrus"],
      vis=[fo(P["anshan"], 6.0, ["anshan", "susa"])],
      claims=[["Cyrus II styled himself 'King of Anshan', drawing on both Persian and older Elamite traditions.", A, ["cylinder", "potts", "iranica_cyrus"]]]),
    B("Within twenty years, this highland prince will unite the Medes and Persians, defeat Lydia, walk into Babylon, and build the largest empire the world has yet seen.", A, ["abc7", "briant2002", "iranica_cyrus"],
      vis=[fo(EMPIRE, 1.35, ["sardis", "babylon", "ecbatana", "pasargadae"])],
      claims=[["Between 550 and 539 BC Cyrus defeated Media, Lydia, and Babylon to found the Achaemenid Persian Empire.", A, ["abc7", "briant2002", "iranica_cyrus"]]]),
    B("In this book, every claim carries a source and a label: Attested for ancient evidence, Disputed where scholars disagree, and Tradition for later stories told with respect.", F,
      vis=[fo(IRAN, 2.2, ["pasargadae", "ecbatana", "susa"])]),
    B("That is the world of five fifty BC. Now the story of Persia begins.", F,
      vis=[fo(FARS, 4.5, ["anshan", "pasargadae"])]),
]
OPENER[0]["chapter"] = "The world of 550 BC"
INTRO_BEATS = OPENER

# ---------------- Play (30 beats, 5 scenes) ----------------
SCENE1_ELAM = [
    B("Long before Persia had an empire, the land of Iran already held one of the world's oldest civilizations: Elam.", A, ["potts"],
      vis=[yr(-550), fo(P["susa"], 5.2, ["susa", "anshan"])],
      claims=[["Elamite civilization flourished in south-western Iran from the third millennium BC.", A, ["potts"]]]),
    B("From Susa on the warm plains to Anshan high in the Zagros valleys, Elamite kings wrote in cuneiform, built ziggurats, and traded with Mesopotamia for two millennia.", A, ["potts"],
      vis=[fo([50.3, 31.1], 4.2, ["susa", "anshan", "zagros"])],
      claims=[["Susa and Anshan were the twin lowland and highland capitals of ancient Elam.", A, ["potts"]]]),
    B("By the first millennium BC, Iranian-speaking peoples — Medes in the north and Persians in the south — settled beside the Elamites, blending their languages, horses, and customs.", A, ["briant2002", "potts"],
      vis=[fo(IRAN, 2.6, ["ecbatana", "zagros", "anshan"])],
      claims=[["Iranian-speaking Medes and Persians settled on the Iranian plateau alongside older Elamite communities.", A, ["briant2002", "potts"]]]),
    B("In five fifty nine BC, Cyrus the Second takes the throne of Anshan. Even his own later cylinder traces his line back as kings of Anshan, not yet emperors of the world.", A, ["cylinder", "iranica_cyrus"],
      vis=[fo(P["anshan"], 6.2, ["anshan"])],
      claims=[["Cyrus II ascended the throne around 559 BC and traced his ancestry as kings of Anshan.", A, ["cylinder", "iranica_cyrus"]]]),
]
SCENE1_ELAM[0]["chapter"] = "Elam and the highlands"

SCENE2_MEDES = [
    B("To the north, King Astyages rules the Medes from Ecbatana, high in the cool mountain passes of modern Hamadan.", A, ["abc7", "briant2002"],
      vis=[fo(P["ecbatana"], 5.5, ["ecbatana", "zagros"])],
      claims=[["Astyages ruled Media from Ecbatana (modern Hamadan).", A, ["abc7", "briant2002"]]]),
    B("Greek writers later told dramatic legends that Cyrus was Astyages's own grandson, spared as a baby by a shepherd. Historians treat that family tale as tradition, not proven fact.", T, ["herodotus", "briant2002"],
      vis=[fo(P["ecbatana"], 4.8, ["ecbatana", "anshan"])],
      claims=[["Herodotus tells a folkloric legend making Cyrus the grandson of Astyages; modern historians treat it as tradition.", T, ["herodotus", "briant2002"]]]),
    B("What a contemporary Babylonian tablet — the Nabonidus Chronicle — actually records is stark and political. In five fifty BC, Astyages marched against Cyrus, and his own Median army revolted.", A, ["abc7", "kuhrt2007"],
      vis=[fo([50.5, 32.5], 3.4, ["ecbatana", "anshan"])],
      claims=[["The Nabonidus Chronicle states that in 550 BC Astyages marched against Cyrus, his army mutinied, and they handed him over.", A, ["abc7", "kuhrt2007"]]]),
    B("They seized their king in chains and handed him to Cyrus. Cyrus marched into Ecbatana, carried its silver and gold back to Anshan, and spared Astyages's life.", A, ["abc7", "briant2002"],
      vis=[fo(P["ecbatana"], 5.8, ["ecbatana", "anshan"])],
      claims=[["Cyrus took Ecbatana in 550 BC and carried its treasury to Anshan.", A, ["abc7", "briant2002"]]]),
    B("Instead of crushing the Medes, Cyrus folded their nobles and commanders into his own court. To outsiders, the new realm was often called simply the Medes and the Persians.", A, ["briant2002", "kuhrt2007"],
      vis=[fo(IRAN, 2.5, ["ecbatana", "susa", "pasargadae"])],
      claims=[["Cyrus integrated Median elites into Achaemenid administration and military command.", A, ["briant2002", "kuhrt2007"]]]),
]
SCENE2_MEDES[0]["chapter"] = "The Medes and Ecbatana"

SCENE3_PASARGADAE = [
    B("To mark his victory, Cyrus builds a new royal capital on the high plain of Fars: Pasargadae.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[yr(-546), fo(P["pasargadae"], 7.5, ["pasargadae", "anshan"])],
      claims=[["Cyrus founded Pasargadae in Fars as the first dynastic capital of the Achaemenid Empire.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("Pasargadae looks unlike the crowded brick fortresses of Mesopotamia. Wide limestone pavilions stand open to the mountain air, blending Elamite, Mesopotamian, and Ionian stonework.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[fo(P["pasargadae"], 8.5, ["pasargadae"])],
      claims=[["Pasargadae's open columned pavilions combined Elamite, Mesopotamian, and Anatolian craftsmanship.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("At one monumental gate, a carved four-winged guardian figure wears an Elamite robe and an Egyptian-style crown — a visual statement that Persia's king rules a world of many peoples.", A, ["stronach1978", "briant2002"],
      vis=[fo(P["pasargadae"], 9.0, ["pasargadae"])],
      claims=[["The four-winged relief at Gate R in Pasargadae combines Elamite dress with an Egyptian-inspired crown.", A, ["stronach1978", "briant2002"]]]),
    B("Between the palaces, Cyrus lays out straight stone water channels dividing orchards and cypress groves into four symmetrical quarters.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[fo(P["pasargadae"], 8.0, ["pasargadae"])],
      claims=[["Archaeology at Pasargadae revealed the earliest known four-part Persian royal garden (chahar bagh).", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("The Persians called such a walled garden a pairidaeza. Borrowed into Greek and then English, that Iranian word became paradise.", A, ["briant2002", "unesco_pasargadae"],
      vis=[fo(P["pasargadae"], 7.0, ["pasargadae"])],
      claims=[["Old Iranian 'pairidaeza' (walled enclosure/garden) entered Greek as 'paradeisos' and English as 'paradise'.", A, ["briant2002", "unesco_pasargadae"]]]),
]
SCENE3_PASARGADAE[0]["chapter"] = "Pasargadae and paradise"

SCENE4_LYDIA = [
    B("Far to the west, King Croesus of Lydia watched Media's fall with alarm. Lydia was famously wealthy, minting some of the earliest gold and silver coins in history.", A, ["herodotus", "briant2002"],
      vis=[fo(P["sardis"], 4.8, ["sardis"])],
      claims=[["Lydia under Croesus was a wealthy kingdom in western Anatolia associated with early gold and silver coinage.", A, ["herodotus", "briant2002"]]]),
    B("In Greek tradition, Croesus asked the oracle at Delphi whether to attack Persia and was told he would destroy a great empire — never guessing it would be his own.", T, ["herodotus"],
      vis=[fo(WEST, 2.2, ["sardis"])],
      claims=[["Herodotus recounts the famous Delphi oracle prophecy given to Croesus before his war with Cyrus.", T, ["herodotus"]]]),
    B("Cyrus marched hard across Anatolia in winter, defeated Croesus, and took the steep citadel of Sardis. Scholars still debate whether Sardis fell in five forty seven or five forty six BC, because the Babylonian tablet is broken at that line.", D, ["abc7", "briant2002", "kuhrt2007"],
      vis=[fo(P["sardis"], 5.8, ["sardis"])],
      claims=[["Cyrus conquered Lydia and captured Sardis; whether the Nabonidus Chronicle's 547 BC entry names Lydia is disputed due to a damaged sign.", D, ["abc7", "briant2002", "kuhrt2007"]]]),
    B("With Sardis in Persian hands, the Ionian Greek cities of the Aegean coast also fell under Persian governors — opening a rivalry with Greece that will shape our next two chapters.", A, ["herodotus", "briant2002"],
      vis=[fo(WEST, 2.0, ["sardis", "ecbatana"])],
      claims=[["After taking Sardis, Cyrus's commanders brought the Ionian Greek cities under Persian rule.", A, ["herodotus", "briant2002"]]]),
]
SCENE4_LYDIA[0]["chapter"] = "Lydia and the west"

SCENE5_BABYLON = [
    B("Now only one rival stood between Persia and the Mediterranean: the Neo-Babylonian Empire.", A, ["abc7", "kuhrt2007"],
      vis=[yr(-539), fo([46.5, 32.8], 2.8, ["babylon", "susa", "opis"])],
      claims=[["By 539 BC the Neo-Babylonian Empire was the sole remaining great power between Persia and the Levant.", A, ["abc7", "kuhrt2007"]]]),
    B("Babylon's king, Nabonidus, had alienated the city's powerful priests of Marduk by elevating the moon god Sin and spending ten years away at the desert oasis of Teima.", A, ["abc7", "kuhrt2007"],
      vis=[fo(P["babylon"], 4.8, ["babylon", "sippar"])],
      claims=[["Nabonidus resided in Teima for ten years and clashed with Babylon's priesthood of Marduk.", A, ["abc7", "kuhrt2007"]]]),
    B("In the autumn of five thirty nine BC, Cyrus struck. At Opis on the Tigris, the Persian army shattered the Babylonian force.", A, ["abc7", "briant2002"],
      vis=[fo(P["opis"], 6.5, ["opis", "tigris", "babylon"])],
      claims=[["In October 539 BC Cyrus defeated the Babylonian army at the Battle of Opis on the Tigris.", A, ["abc7", "briant2002"]]]),
    B("Days later, Sippar surrendered without a battle. Then Persian troops under Governor Ugbaru entered Babylon itself — its colossal brick walls and Ishtar Gate taken without a siege.", A, ["abc7", "kuhrt2007"],
      vis=[fo(P["babylon"], 6.8, ["babylon", "sippar"])],
      claims=[["Sippar and Babylon fell without a siege in October 539 BC, according to the Nabonidus Chronicle.", A, ["abc7", "kuhrt2007"]]]),
    B("Weeks later, Cyrus rode into Babylon in state. Green twigs were laid before him, and he declared peace over the city.", A, ["abc7", "cylinder"],
      vis=[fo(P["babylon"], 7.2, ["babylon"])],
      claims=[["The Nabonidus Chronicle records that Cyrus entered Babylon in peace with green twigs laid before him.", A, ["abc7", "cylinder"]]]),
    B("To justify his rule in Babylonian terms, his scribes buried a barrel-shaped clay inscription in the city walls: the Cyrus Cylinder, now in the British Museum.", A, ["cylinder", "finkel2013"],
      vis=[fo(P["babylon"], 7.8, ["babylon"])],
      claims=[["The Cyrus Cylinder, excavated at Babylon in 1879 and now in the British Museum, records Cyrus's royal proclamation in Akkadian cuneiform.", A, ["cylinder", "finkel2013"]]]),
    B("In it, Cyrus claims that Marduk chose him as a righteous king. He promises to rebuild ruined temples, return sacred statues, and let displaced peoples return to their homelands.", A, ["cylinder", "finkel2013"],
      vis=[fo(EMPIRE, 1.55, ["babylon", "susa", "jerusalem"])],
      claims=[["The Cyrus Cylinder describes restoring temples and returning displaced peoples and cult statues to their homelands.", A, ["cylinder", "finkel2013"]]]),
    B("Modern writers sometimes call the Cylinder the first charter of human rights. Historians caution that it was smart imperial diplomacy in traditional Mesopotamian style — yet it genuinely broke with Assyrian and Babylonian mass deportations.", D, ["finkel2013", "briant2002", "kuhrt2007"],
      vis=[fo(EMPIRE, 1.55, ["babylon", "pasargadae"])],
      claims=[["Scholars note the Cyrus Cylinder followed Mesopotamian royal convention rather than modern human-rights law, while reflecting a real policy of religious accommodation.", D, ["finkel2013", "briant2002", "kuhrt2007"]]]),
    B("Among the peoples who remembered Cyrus with lasting gratitude were the Judean exiles in Babylonia, whose return to Jerusalem and Second Temple we followed in Book One, Chapter Eight.", A, ["bible", "finkel2013", "briant2002"],
      vis=[fo([40.0, 32.2], 2.1, ["babylon", "jerusalem"])],
      claims=[["The Hebrew Bible (Ezra 1; Isaiah 45) credits Cyrus with allowing Judean exiles to return and rebuild the Temple in Jerusalem.", T, ["bible", "finkel2013"]]]),
    B("Cyrus spent his final years campaigning on the distant north-eastern frontier of Central Asia. In five thirty BC, he was killed in battle there — how exactly, ancient accounts disagree.", D, ["herodotus", "iranica_cyrus", "briant2002"],
      vis=[yr(-530), fo(IRAN, 2.0, ["pasargadae", "ecbatana"])],
      claims=[["Cyrus II died in 530 BC campaigning on the eastern frontier; classical sources give conflicting accounts of his death.", D, ["herodotus", "iranica_cyrus", "briant2002"]]]),
    B("His body was carried home to Pasargadae and laid inside a simple, stepped limestone tomb rising above the plain — a monument that still stands in Iran more than two thousand five hundred years later.", A, ["stronach1978", "unesco_pasargadae"],
      vis=[fo(P["pasargadae"], 8.5, ["pasargadae"])],
      claims=[["The stepped limestone Tomb of Cyrus at Pasargadae has stood on the plain of Fars since c. 530 BC.", A, ["stronach1978", "unesco_pasargadae"]]]),
    B("Cyrus had built an empire in one lifetime, yet left no road system or lasting tax code. That work would fall to a daring nobleman named Darius — the builder of Persepolis, where our next chapter begins.", A, ["briant2002", "kuhrt2007"],
      vis=[fo([52.9, 30.0], 6.0, ["pasargadae", "persepolis"])],
      claims=[["Darius I later reorganized the empire into satrapies, built the Royal Road, and founded Persepolis.", A, ["briant2002", "kuhrt2007"]]]),
]
SCENE5_BABYLON[0]["chapter"] = "Babylon and the Cylinder"

PLAY = SCENE1_ELAM + SCENE2_MEDES + SCENE3_PASARGADAE + SCENE4_LYDIA + SCENE5_BABYLON

# Attach vignettes cleanly (every image verified 640x480 WebP < 150 KB in images/vignettes/persians/)
VIG_SPECS = [
    ("In five fifty BC, Astyages marched against Cyrus", {
        "src": "images/vignettes/persians/p1-uniting-tribes.webp",
        "alt": "Sepia illustration of Persian and Median riders meeting in a rocky pass of the Zagros mountains",
        "caption": "Medes and Persians in the Zagros highlands (impression)",
        "beats": 3,
    }),
    ("Pasargadae looks unlike the crowded brick fortresses", {
        "src": "images/vignettes/persians/p1-pasargadae-palace.webp",
        "photo": True,
        "alt": "Photograph of the ancient limestone columns of the Audience Palace at Pasargadae, Iran",
        "caption": "Audience Palace ruins at Pasargadae · photo Bernard Gagnon, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("At one monumental gate, a carved four-winged guardian figure", {
        "src": "images/vignettes/persians/p1-winged-genie.webp",
        "photo": True,
        "alt": "Photograph of the carved four-winged guardian relief on a stone doorway at Pasargadae",
        "caption": "Four-winged guardian relief, Pasargadae · photo Nima Boroumand, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("Between the palaces, Cyrus lays out straight stone water channels", {
        "src": "images/vignettes/persians/p1-pasargadae-gardens.webp",
        "alt": "Sepia illustration of Cyrus's Persian paradise garden at Pasargadae with stone water channels and cypress trees",
        "caption": "The royal pairidaeza garden at Pasargadae (impression)",
        "beats": 2,
    }),
    ("Cyrus marched hard across Anatolia in winter", {
        "src": "images/vignettes/persians/p1-sardis.webp",
        "photo": True,
        "alt": "Photograph of ancient stone ruins and columns at Sardis in western Anatolia",
        "caption": "Ruins of Sardis, capital of Lydia · photo Carole Raddato, CC BY-SA 2.0",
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
        "beats": 2,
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
    ("Book Two, Chapter One, in two minutes.", [fo(IRAN, 2.2, ["pasargadae", "anshan", "ecbatana"])])
)
QUICK[-1]["pauseAfter"] = 2000
