"""Narration for Book Two Chapter 2 — c. 1000 BC: Zarathustra, Good Thoughts, and the Rise of Media.
Covers c. 1500–585 BC:
- Zarathustra (Zoroaster) & Zoroastrianism: disputed date (c. 1500–1000 BC from Old Avestan Gathas vs. classical c. 600 BC),
  Ahura Mazda ('Wise Lord'), Asha (truth & cosmic order) vs. Druj (the lie), free will & moral responsibility,
  Humata, Hukhta, Huvarshta ('Good Thoughts, Good Words, Good Deeds' — pendar-e nik, goftar-e nik, kerdar-e nik),
  Frashokereti (healing the world), sacred fire (Atar — clarifying Zoroastrians are NOT fire worshippers),
  Nowruz (spring equinox New Year), Faravahar emblem, and lasting imprint on Iranian upbringing and culture.
- First written mention of Persians (Parsua) & Medes (Madai) in 844/835 BC (Shalmaneser III / Black Obelisk).
- Rise of the Median Kingdom at Ecbatana (Deioces tradition; Cyaxares attested), the 612 BC march & Fall of Nineveh,
  and the 585 BC Battle of the Eclipse at the Halys River — setting the stage for Cyrus in Chapter 3.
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
    "bactria": [66.90, 36.76],
    "sistan": [61.50, 31.00],
    "yazd": [54.36, 31.90],
    "anshan": [52.41, 30.01],
    "susa": [48.26, 32.19],
    "ecbatana": [48.68, 34.80],
    "parsua": [46.50, 35.30],
    "zagros": [46.90, 34.60],
    "alborz": [51.90, 36.20],
    "nineveh": [43.15, 36.36],
    "babylon": [44.42, 32.54],
    "halys": [34.50, 40.00],
    "sardis": [28.04, 38.49],
    "oxus": [63.50, 38.80],
    "iranian_plateau": [54.80, 33.20],
}

MEDIAN_EMPIRE_RING = [
    [34.5, 41.2], [41.5, 40.6], [46.0, 38.6], [51.5, 37.6], [56.5, 36.4],
    [57.0, 32.8], [54.5, 29.0], [50.6, 29.8], [46.8, 32.8], [43.6, 36.0], [38.5, 38.0], [34.5, 38.5], [34.5, 41.2],
]

IRAN = [53.2, 33.2]
EAST_IRAN = [60.5, 33.8]
ZAGROS_VIEW = [46.5, 35.0]
WEST_VIEW = [41.0, 37.0]

# ---------------- Intro (8 beats) ----------------
OPENER = [
    B("The Long Map. Book Two: The Story of the Persians. Chapter Two: Zarathustra, Good Thoughts, and the Rise of Media.", F,
      vis=[yr(-1000), fo(IRAN, 2.0, ["bactria", "sistan", "yazd", "ecbatana", "parsua", "anshan"])], amb="desert",
      note="Title card — Book Two Chapter 2."),
    B("Before the Persians ever built an empire, a quiet revolution in human thought took root on the eastern edge of the Iranian world.", D, ["iranica_gathas", "zoroaster_date"],
      vis=[fo(EAST_IRAN, 2.2, ["bactria", "sistan", "oxus", "iranian_plateau"])],
      claims=[["Old Avestan hymns point to an eastern Iranian / Central Asian setting for Zarathustra's teaching.", D, ["iranica_gathas", "zoroaster_date"]]]),
    B("Its teacher was a poet-priest named Zarathustra — known to the Greeks as Zoroaster.", A, ["iranica_gathas", "boyce1979"],
      vis=[fo(EAST_IRAN, 2.5, ["bactria", "sistan", "yazd"])],
      claims=[["Zarathustra (Greek: Zoroaster) is the founder-poet to whom the Gathas of the Avesta are attributed.", A, ["iranica_gathas", "boyce1979"]]]),
    B("His three-part moral compass — Good Thoughts, Good Words, Good Deeds — became so deeply woven into Persian upbringing that you can still feel it across Iranian culture three thousand years later.", A, ["iranica_asha", "boyce1979"],
      vis=[fo([55.0, 32.5], 2.4, ["yazd", "anshan", "iranian_plateau", "alborz"])],
      claims=[["The Zoroastrian ethical triad — Good Thoughts, Good Words, Good Deeds (Humata, Hukhta, Huvarshta) — shaped Iranian moral and cultural life for millennia.", A, ["iranica_asha", "boyce1979"]]]),
    B("Around the same centuries, the first written traces of Persians and Medes appear in the stone annals of Assyria.", A, ["black_obelisk", "iranica_media"],
      vis=[yr(-844), fo(ZAGROS_VIEW, 3.0, ["nineveh", "parsua", "ecbatana", "zagros"])],
      claims=[["Assyrian annals of 844 and 835 BC provide the earliest surviving written mentions of Parsua (Persians) and Madai (Medes).", A, ["black_obelisk", "iranica_media"]]]),
    B("From the mountain stronghold of Ecbatana, the Medes united their highland tribes into a disciplined cavalry power.", A, ["iranica_media", "iranica_ecbatana"],
      vis=[fo(P["ecbatana"], 4.2, ["ecbatana", "media", "zagros"])],
      claims=[["Ecbatana in the Zagros became the royal centre of the Median kingdom.", A, ["iranica_media", "iranica_ecbatana"]]]),
    B("In six twelve BC, Median king Cyaxares marched west with Babylon and brought the mighty Assyrian capital of Nineveh crashing to the ground.", A, ["abc3_nineveh", "iranica_cyaxares"],
      vis=[yr(-612), fo([45.5, 35.5], 3.2, ["ecbatana", "nineveh", "babylon", "media"])],
      claims=[["Babylonian Chronicle ABC 3 records Cyaxares of Media and Nabopolassar of Babylon storming Nineveh in 612 BC.", A, ["abc3_nineveh", "iranica_cyaxares"]]]),
    B("First, the faith and moral code that shaped the Persian mind — and then the Median empire that opened the road for Cyrus.", F, [],
      vis=[fo(IRAN, 2.0, ["bactria", "yazd", "ecbatana", "anshan", "nineveh"])]),
]

OPENER[0]["chapter"] = "The world of c. 1000 BC"
INTRO_BEATS = [dict(b, id=f"in{i:02d}") for i, b in enumerate(OPENER)]

# ---------------- Play (30 beats) ----------------
RAW = [
    # Act I: Zarathustra & the Core Moral Revolution (0-16)
    B("To truly understand how Persians and Iranians have thought, argued, hosted strangers, and judged right from wrong for millennia, you have to meet Zarathustra.", A, ["boyce1979", "iranica_asha"],
      vis=[yr(-1000), fo(EAST_IRAN, 2.3, ["bactria", "sistan", "oxus", "iranian_plateau"])], amb="desert",
      claims=[["Zoroastrian ethics left an enduring imprint on Iranian culture, literature, and everyday moral values.", A, ["boyce1979", "iranica_asha"]]]),
    B("When exactly did he live? Historians mark his lifetime as disputed. Later Greek and Persian traditions placed him around six hundred BC.", D, ["zoroaster_date"],
      vis=[fo(EAST_IRAN, 2.5, ["bactria", "sistan"])],
      claims=[["Classical Greek and later Pahlavi traditions placed Zarathustra in the seventh or sixth century BC.", D, ["zoroaster_date"]]]),
    B("Yet most modern Iranologists look at the language of his own hymns, the Gathas — an archaic tongue as old as India's Rigveda — and place him between fifteen hundred and one thousand BC in eastern Iran or Central Asia.", D, ["zoroaster_date", "iranica_gathas"],
      vis=[fo([63.0, 35.0], 2.3, ["bactria", "sistan", "oxus"])],
      claims=[["Linguistic analysis of the Old Avestan Gathas leads most modern scholars to date Zarathustra to c. 1500–1000 BC in eastern Iran or Central Asia.", D, ["zoroaster_date", "iranica_gathas"]]]),
    B("In those seventeen deeply personal hymns — the oldest core of the sacred Avesta — Zarathustra broke radically with the old world of warring nature gods.", A, ["iranica_gathas", "iranica_avesta"],
      vis=[fo([59.5, 33.0], 2.5, ["sistan", "bactria", "yazd"])],
      claims=[["The seventeen Gathas form the oldest layer of the Avesta and proclaim an ethical, monotheistic vision.", A, ["iranica_gathas", "iranica_avesta"]]]),
    B("Above everything, he proclaimed one supreme, uncreated Creator: Ahura Mazda — literally, the Wise Lord — source of light, wisdom, and all good creation.", A, ["iranica_ahura", "boyce1979"],
      vis=[fo([56.5, 32.5], 2.6, ["yazd", "sistan", "iranian_plateau"])],
      claims=[["Zarathustra proclaimed Ahura Mazda ('Wise Lord') as the supreme creator of truth and goodness.", A, ["iranica_ahura", "boyce1979"]]]),
    B("At the heart of the universe, Zarathustra saw a living struggle between two forces: Asha — truth, harmony, and right order — and Druj — the lie, deceit, and chaos.", A, ["iranica_asha", "boyce1979"],
      vis=[fo([55.0, 32.5], 2.8, ["yazd", "iranian_plateau", "anshan"])],
      claims=[["Zoroastrian theology centres on the cosmic opposition between Asha (truth, order) and Druj (falsehood, disorder).", A, ["iranica_asha", "boyce1979"]]]),
    B("And here was the revolutionary twist: human beings are not helpless playthings of moody gods. Every single person is born with free will.", A, ["iranica_asha", "boyce1979"],
      vis=[fo([54.5, 32.2], 3.0, ["yazd", "anshan", "ecbatana"])],
      claims=[["The Gathas teach that every individual possesses moral free will and bears personal responsibility for choosing Asha over Druj.", A, ["iranica_asha", "boyce1979"]]]),
    B("Every morning, you choose which side you strengthen — not through bloody sacrifices or blind fear, but through three simple, demanding pillars.", A, ["iranica_asha", "boyce1979"],
      vis=[fo(P["yazd"], 3.8, ["yazd", "iranian_plateau"])],
      claims=[["Zoroastrianism defines righteousness through active ethical choice rather than fatalism.", A, ["iranica_asha", "boyce1979"]]]),
    B("Humata, Hukhta, Huvarshta. In modern Persian: pendar-e nik, goftar-e nik, kerdar-e nik. Good Thoughts. Good Words. Good Deeds.", A, ["iranica_asha", "boyce1979"],
      vis=[fo(P["yazd"], 4.2, ["yazd", "anshan", "ecbatana"]),
           mig([P["bactria"], P["sistan"], P["yazd"], P["anshan"]], "Spread of Zoroastrianism across Iran", D)],
      claims=[["The triad Humata, Hukhta, Huvarshta ('Good Thoughts, Good Words, Good Deeds') is the foundational ethical motto of Zoroastrianism.", A, ["iranica_asha", "boyce1979"]]]),
    B("Think about how practical that is. A clean heart comes first — Good Thoughts. Honest speech follows — Good Words. And neither counts unless you act — Good Deeds.", A, ["iranica_asha", "boyce1979"],
      vis=[fo([53.5, 32.0], 3.2, ["yazd", "anshan", "iranian_plateau"])],
      claims=[["Zoroastrian ethics links inner intention, truthful speech, and tangible good action.", A, ["iranica_asha", "boyce1979"]]]),
    B("By choosing truth and kindness, ordinary people become partners with Ahura Mazda in Frashokereti — the healing and renewal of the world.", A, ["boyce1979", "iranica_ahura"],
      vis=[fo([54.5, 32.0], 3.0, ["yazd", "sistan", "anshan"])],
      claims=[["Zoroastrianism teaches that human righteous deeds help achieve Frashokereti, the ultimate renewal of creation.", A, ["boyce1979", "iranica_ahura"]]]),
    B("Outsiders have often misunderstood one famous symbol: fire. Zoroastrians are not fire worshippers. They never pray to fire as a god.", A, ["iranica_atas", "boyce1979"],
      vis=[fo(P["yazd"], 4.8, ["yazd"])],
      claims=[["Zoroastrians do not worship fire as a deity; fire (Atar) serves as a sacred focal point and emblem of Asha and divine light.", A, ["iranica_atas", "boyce1979"]]]),
    B("Instead, a clean flame inside a fire temple — like the ancient Atash Behram still burning in Yazd — is a focal point of light, warmth, and purity, turning the mind toward Ahura Mazda.", A, ["iranica_atas", "boyce1979"],
      vis=[fo(P["yazd"], 5.2, ["yazd"])],
      claims=[["Sacred fires such as the Yazd Atash Behram represent purity and the light of Ahura Mazda.", A, ["iranica_atas", "boyce1979"]]]),
    B("Because earth, water, and fire are sacred creations of the Wise Lord, ancient Zoroastrians guarded them fiercely — refusing to pollute clean soil or streams, and laying their dead on open hilltop Towers of Silence.", A, ["boyce1979", "iranica_atas"],
      vis=[fo(P["yazd"], 4.6, ["yazd", "dasht_e_lut", "dasht_e_kavir"])],
      claims=[["Traditional Zoroastrian respect for earth, water, and fire shaped environmental ethics and funerary practices such as the dakhma (Tower of Silence).", A, ["boyce1979", "iranica_atas"]]]),
    B("From this same celebration of light and renewal comes Nowruz — the Persian New Year, celebrated at the exact moment of the spring equinox for thousands of years.", A, ["iranica_nowruz", "boyce1979"],
      vis=[fo(IRAN, 2.3, ["yazd", "anshan", "ecbatana", "alborz", "bactria"])],
      claims=[["Nowruz, the Iranian spring equinox New Year, has deep roots in Zoroastrian celebration of renewal and light.", A, ["iranica_nowruz", "boyce1979"]]]),
    B("And the winged Faravahar emblem — later carved above royal gateways at Persepolis — came to embody that same Iranian ideal: wings of good thoughts, good words, and good deeds lifting the human spirit.", T, ["boyce1979", "iranica_asha"],
      vis=[fo([53.5, 31.2], 3.4, ["yazd", "anshan", "persia"])],
      claims=[["Originally a royal Achaemenid winged symbol associated with divine glory (khvarenah), the Faravahar later became the iconic modern emblem of Zoroastrianism and its ethical triad.", T, ["boyce1979", "iranica_asha"]]]),
    B("Even after new empires and Islam arrived in Iran, this Zoroastrian soul never vanished. You still hear it in Persian poetry, in Nowruz, and in every home teaching Good Thoughts, Good Words, Good Deeds.", A, ["boyce1979", "iranica_nowruz"],
      vis=[fo(IRAN, 2.2, ["iranian_plateau", "yazd", "ecbatana", "anshan", "alborz"])],
      claims=[["Zoroastrian ideals — truthfulness, Nowruz, and Good Thoughts, Good Words, Good Deeds — remained deeply embedded in Iranian culture and Persian literature.", A, ["boyce1979", "iranica_nowruz"]]]),

    # Act II: First Written Mention — 844 BC (17-20)
    B("Now turn west toward the Zagros Mountains in the ninth century BC. For the first time in recorded history, the names of the Persians and Medes are carved into stone.", A, ["black_obelisk", "iranica_media"],
      vis=[yr(-844), fo(ZAGROS_VIEW, 3.0, ["nineveh", "parsua", "ecbatana", "zagros", "assyria"])],
      claims=[["Assyrian royal inscriptions of the mid-ninth century BC provide the earliest surviving written records of Persians and Medes.", A, ["black_obelisk", "iranica_media"]]]),
    B("In eight forty four BC, Assyrian king Shalmaneser the Third marched into the central Zagros and boasted on his Black Obelisk of taking tribute from twenty seven chiefs of Parsua — the Persians.", A, ["black_obelisk"],
      vis=[fo([45.2, 35.6], 3.6, ["nineveh", "parsua", "zagros", "assyria"]),
           mig([P["nineveh"], [45.0, 35.8], P["parsua"]], "Shalmaneser III raids Parsua (844 BC)", A)],
      claims=[["Shalmaneser III's annals of 844 BC and the Black Obelisk record tribute from Parsua.", A, ["black_obelisk"]]]),
    B("Nine years later, in eight thirty five BC, his scribes recorded a neighbouring highland people just to the east: the Madai — the Medes.", A, ["black_obelisk", "iranica_media"],
      vis=[yr(-835), fo([46.8, 35.2], 3.5, ["nineveh", "parsua", "ecbatana", "media"]),
           mig([P["nineveh"], P["parsua"], P["ecbatana"]], "Assyrian push to Madai (835 BC)", A)],
      claims=[["Shalmaneser III's annals of 835 BC contain the first written mention of the Medes (Madai).", A, ["black_obelisk", "iranica_media"]]]),
    B("For two centuries, Assyria raided the Zagros for Iranian war-horses, silver, and lapis — unintentionally forcing scattered highland tribes to band together or be crushed.", A, ["iranica_media", "kuhrt"],
      vis=[fo(ZAGROS_VIEW, 3.0, ["nineveh", "ecbatana", "parsua", "zagros"])],
      claims=[["Repeated Neo-Assyrian raids into the Zagros stimulated political consolidation among the Median tribes.", A, ["iranica_media", "kuhrt"]]]),

    # Act III: Rise of Media, Fall of Nineveh (612 BC) & Halys (585 BC) (21-29)
    B("Out of that pressure rose the kingdom of Media, centred on the high plateau fortress of Ecbatana — modern Hamadan — guarding the main pass from Mesopotamia into Iran.", A, ["iranica_media", "iranica_ecbatana"],
      vis=[yr(-700), fo(P["ecbatana"], 4.4, ["ecbatana", "media", "zagros"])],
      claims=[["Ecbatana (modern Hamadan) served as the highland capital of the Median kingdom.", A, ["iranica_media", "iranica_ecbatana"]]]),
    B("Later, the Greek historian Herodotus told how a wise judge named Deioces united the Medes and built Ecbatana with seven coloured concentric walls — a vivid story scholars treat as tradition.", T, ["herodotus", "iranica_media"],
      vis=[fo(P["ecbatana"], 4.8, ["ecbatana", "media"])],
      claims=[["Herodotus's account of Deioces founding Ecbatana with seven coloured walls is treated by modern historians as tradition rather than verifiable fact.", T, ["herodotus", "iranica_media"]]]),
    B("What contemporary Babylonian clay chronicles firmly attest is the rise of a brilliant Median warrior-king: Cyaxares, known in Iranian as Uvakhshatra.", A, ["iranica_cyaxares", "abc3_nineveh"],
      vis=[yr(-625), fo([47.5, 35.0], 3.4, ["ecbatana", "media", "nineveh", "babylon"])],
      claims=[["King Cyaxares (Uvakhshatra, r. c. 625–585 BC) is attested in contemporary Babylonian chronicles as the ruler who led Media to imperial power.", A, ["iranica_cyaxares", "abc3_nineveh"]]]),
    B("Cyaxares forged a decisive alliance with Nabopolassar of Babylon — and in six twelve BC, their armies closed in on the feared Assyrian capital of Nineveh.", A, ["abc3_nineveh", "iranica_cyaxares"],
      vis=[yr(-612), fo([45.2, 35.0], 3.2, ["ecbatana", "babylon", "nineveh", "assyria"]),
           mig([P["ecbatana"], [45.8, 35.6], P["nineveh"]], "Cyaxares marches on Nineveh (612 BC)", A),
           mig([P["babylon"], [43.8, 34.5], P["nineveh"]], "Babylonian ally from south", A)],
      claims=[["In 612 BC, Cyaxares of Media and Nabopolassar of Babylon joined forces to besiege Nineveh.", A, ["abc3_nineveh", "iranica_cyaxares"]]]),
    B("After a three-month siege, Nineveh fell and burned. The Assyrian Empire that had terrorised the Near East for three centuries collapsed forever.", A, ["abc3_nineveh", "kuhrt"],
      vis=[fo(P["nineveh"], 4.8, ["nineveh", "assyria", "ecbatana", "babylon"]),
           battle(P["nineveh"], "Fall of Nineveh (612 BC)", [{"side": "egypt", "path": [P["ecbatana"], P["nineveh"]], "cert": A}, {"side": "egypt", "path": [P["babylon"], P["nineveh"]], "cert": A}], A)],
      claims=[["Babylonian Chronicle ABC 3 records the storming and destruction of Nineveh in summer 612 BC, ending Neo-Assyrian power.", A, ["abc3_nineveh", "kuhrt"]]]),
    B("Cyaxares swept west across the Armenian highlands all the way into central Anatolia, colliding with the rich kingdom of Lydia along the Halys River.", A, ["iranica_cyaxares", "eclipse585"],
      vis=[yr(-585), fo(WEST_VIEW, 2.0, ["ecbatana", "nineveh", "halys", "sardis", "lydia"]),
           mig([P["ecbatana"], [44.0, 38.2], [39.0, 39.6], P["halys"]], "Median expansion to the Halys", A)],
      claims=[["Under Cyaxares, Median forces pushed westward through Anatolia to the Halys River, confronting Lydia.", A, ["iranica_cyaxares", "eclipse585"]]]),
    B("On May twenty eighth, five eighty five BC, as Medes and Lydians clashed by the Halys, day suddenly turned to night in a total solar eclipse. Both armies laid down their spears and fixed the river as their border.", A, ["eclipse585", "iranica_cyaxares"],
      vis=[fo([34.5, 39.8], 3.4, ["halys", "sardis", "lydia", "media"]),
           battle(P["halys"], "Battle of the Eclipse (585 BC)", [{"side": "egypt", "path": [P["ecbatana"], P["halys"]], "cert": A}, {"side": "enemy", "path": [P["sardis"], P["halys"]], "cert": A}], A)],
      claims=[["Herodotus records that a solar eclipse — astronomically dated to 28 May 585 BC — halted the Median–Lydian battle at the Halys River.", A, ["eclipse585", "iranica_cyaxares"]]]),
    B("For the first time in history, an Iranian-ruled empire stretched from Anatolia to eastern Iran — with the Persians down in Anshan as its highland vassals.", A, ["iranica_media", "briant2002"],
      vis=[fo([45.5, 35.8], 1.8, ["halys", "ecbatana", "anshan", "iranian_plateau"]),
           border(fade=["assyria"], add=[{"zone": "media", "certainty": "unsure", "part": "Median Empire at its height under Cyaxares (c. 585 BC)", "label": "MEDIAN EMPIRE", "labelAt": [47.5, 34.8], "coords": MEDIAN_EMPIRE_RING}])],
      claims=[["By 585 BC, the Median Empire spanned from the Halys River across northern Mesopotamia and the Iranian Plateau.", A, ["iranica_media", "briant2002"]]]),
    B("The stage is set. In Anshan, a young Persian prince named Cyrus is watching Ecbatana — ready to unite Medes and Persians and reshape the entire ancient world.", A, ["iranica_cyrus", "briant2002"],
      vis=[fo([49.5, 33.0], 2.5, ["anshan", "ecbatana", "susa", "babylon", "sardis"])]),
]

RAW[0]["chapter"] = "Zarathustra and Good Thoughts"
RAW[11]["chapter"] = "Sacred fire, Nowruz and heritage"
RAW[17]["chapter"] = "844 BC: Parsua and Madai"
RAW[21]["chapter"] = "Media and the Fall of Nineveh"
PLAY = [dict(b, id=f"pl{i:02d}") for i, b in enumerate(RAW)]

# ---------------- Vignettes (11 verified Wikimedia Commons historical photos) ----------------
VIG_SPECS = [
    ("In those seventeen deeply personal hymns — the oldest core of the sacred Avesta", {
        "src": "images/vignettes/persians/c2-avesta-ms.webp",
        "photo": True,
        "alt": "Illuminated Avesta manuscript copied in Yazd, Iran, preserved in the British Library",
        "caption": "Avesta manuscript from Yazd (British Library) · photo Daderot, CC0",
        "beats": 2,
    }),
    ("Humata, Hukhta, Huvarshta. In modern Persian: pendar-e nik, goftar-e nik, kerdar-e nik.", {
        "src": "images/vignettes/persians/c2-faravahar-yazd.webp",
        "photo": True,
        "alt": "Winged Faravahar emblem above the entrance of the Yazd Atash Behram Zoroastrian fire temple",
        "caption": "Faravahar above the Atash Behram fire temple, Yazd · photo Bernard Gagnon, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("Instead, a clean flame inside a fire temple — like the ancient Atash Behram", {
        "src": "images/vignettes/persians/c2-yazd-fire.webp",
        "photo": True,
        "alt": "Sacred fire burning in a bronze vessel inside the Zoroastrian fire temple of Yazd, Iran",
        "caption": "Sacred fire (Atar) inside the Yazd Atash Behram · photo LBM1948, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("Because earth, water, and fire are sacred creations of the Wise Lord", {
        "src": "images/vignettes/persians/c2-dakhma-yazd.webp",
        "photo": True,
        "alt": "Historic Zoroastrian Tower of Silence (Dakhma) on a desert hilltop near Yazd, Iran",
        "caption": "Zoroastrian Tower of Silence (Dakhma), Yazd · photo Diego Delso, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("From this same celebration of light and renewal comes Nowruz", {
        "src": "images/vignettes/persians/c2-nowruz-haftsin.webp",
        "photo": True,
        "alt": "Traditional Nowruz Haft-Sin spring equinox table with sprouted greens, apples, and mirror",
        "caption": "Nowruz Haft-Sin spring equinox table · photo Katzenfee50, CC0",
        "beats": 2,
    }),
    ("In eight forty four BC, Assyrian king Shalmaneser the Third marched into the central Zagros", {
        "src": "images/vignettes/persians/c2-black-obelisk.webp",
        "photo": True,
        "alt": "Four carved faces of the Black Obelisk of Shalmaneser III (c. 825 BC, British Museum)",
        "caption": "Black Obelisk of Shalmaneser III (c. 825 BC, British Museum) · Public Domain",
        "beats": 2,
    }),
    ("Out of that pressure rose the kingdom of Media, centred on the high plateau fortress of Ecbatana", {
        "src": "images/vignettes/persians/p1-ecbatana.webp",
        "photo": True,
        "alt": "Archaeological excavations of ancient Ecbatana (Hegmataneh) in Hamadan, Iran",
        "caption": "Excavations of ancient Ecbatana (Hegmataneh), Hamadan · photo Behzad39, CC BY-SA 4.0",
        "beats": 2,
    }),
    ("What contemporary Babylonian clay chronicles firmly attest is the rise of a brilliant Median warrior-king", {
        "src": "images/vignettes/persians/c2-median-soldiers.webp",
        "photo": True,
        "alt": "Stone relief of Median and Persian guards carved on the Apadana staircase at Persepolis",
        "caption": "Median and Persian guards, Persepolis relief · photo Arad, CC BY-SA 3.0",
        "beats": 2,
    }),
    ("After a three-month siege, Nineveh fell and burned.", {
        "src": "images/vignettes/persians/c2-nineveh-gate.webp",
        "photo": True,
        "alt": "Reconstructed stone gateway walls of ancient Nineveh (Mashki Gate) in northern Iraq",
        "caption": "Mashki Gate of ancient Nineveh · photo Omar Siddeeq Yousif, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("On May twenty eighth, five eighty five BC, as Medes and Lydians clashed by the Halys", {
        "src": "images/vignettes/persians/c2-halys-river.webp",
        "photo": True,
        "alt": "Valley of the Halys River (modern Kızılırmak) winding through central Anatolia",
        "caption": "The Halys River (Kızılırmak) in Anatolia · photo Nisanur Koç, CC BY-SA 4.0",
        "beats": 1,
    }),
    ("For the first time in history, an Iranian-ruled empire stretched from Anatolia to eastern Iran", {
        "src": "images/vignettes/persians/c2-median-apadana.webp",
        "photo": True,
        "alt": "Carved limestone relief of Median nobles in rounded hats on the Apadana staircase at Persepolis",
        "caption": "Median nobles carved at Persepolis · photo Adam Jones, CC BY-SA 2.0",
        "beats": 2,
    }),
]

for needle, v in VIG_SPECS:
    hits = [b for b in INTRO_BEATS + PLAY if needle in b["steps"][-1]["text"]]
    assert len(hits) == 1, f"Vignette needle {needle!r} matched {len(hits)} beats"
    hits[0]["vignette"] = v

DIGITS = [
    ("fifteen hundred and one thousand BC", "1500 and 1000 BC"),
    ("six hundred BC", "600 BC"),
    ("eight forty four BC", "844 BC"),
    ("eight thirty five BC", "835 BC"),
    ("six twelve BC", "612 BC"),
    ("May twenty eighth, five eighty five BC", "May 28, 585 BC"),
    ("three thousand years", "3,000 years"),
    ("twenty seven chiefs", "27 chiefs"),
    ("seventeen deeply personal hymns", "17 deeply personal hymns"),
    ("seven coloured concentric walls", "7 coloured concentric walls"),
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
    "Chapter 2 in brief",
    ["pl00", "pl02", "pl04", "pl08", "pl11", "pl14", "pl18", "pl21", "pl25", "pl27", "pl29"],
    ("Book Two, Chapter Two, in two minutes.", [fo(IRAN, 2.0, ["bactria", "yazd", "ecbatana", "nineveh"])])
)
QUICK[-1]["pauseAfter"] = 2000
