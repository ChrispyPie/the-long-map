"""Book Two: Story of the Persians — story manifest, Chapters 1–3 (c. 2700 BC, c. 1000 BC, 550 BC), and era maps."""
import narration_persians_2700 as NAR2700
import narration_persians_1000 as NAR1000
import narration_persians_550 as NAR550

A, D, T, S = "attested", "disputed", "tradition", "scene"

STORY = {
    "id": "persians",
    "book": "Book Two",
    "site": "The Long Map",
    "title": "Story of the Persians",
    "subtitle": "4,700 years on one map, from ancient Elam and Zarathustra to modern Iran",
    "intro": "A journey on a map through the history of the Persian and Iranian people — from ancient Elam, the Indo-Iranian migration, Zarathustra, and Cyrus to modern Iran — told from their perspective, one source at a time.",
    "perspective": "This is Book Two of The Long Map. Every claim carries a source and a certainty label: Attested, Disputed, or Tradition. Neighbouring peoples appear where their roads cross Iran's.",
    "theme": {
        "accent": "#1e5b7a",
        "accent-ink": "#15435b",
        "accent-soft": "#e6eff4",
        "accent-foil": "#d9b56c",
        "accent-map": "#c9973b",
    },
    "home": [[44, 25], [62, 25], [44, 40], [62, 40], [53, 32.5]],
    "prelude": {"title":"The Plateau Between East and West","label":"Prelude","years":"c. 2700 BC – 2026","file":"data/stories/persians/prelude.json","durationMs":113400,"summary":"Before Chapter 1 begins: a brief orientation to the Iranian Plateau, its mountain walls and salt deserts, and the 4,700-year journey of the Persian and Iranian people."},
    "stops": [
        {
            "year": -2700,
            "label": "c. 2700 BC",
            "title": "Elam, the Iranian Plateau, and the Indo-Iranian Migration",
            "era": "data/eras/persians-2700bc.json",
            "file": "data/stories/persians/2700bc.json",
            "regions": ["world"],
            "years": "c. 2700–647 BC",
            "summary": "Ringed by the Zagros and Alborz mountains, ancient Elam flourishes at Susa, Chogha Zanbil, and Anshan; Indo-Iranian pastoralists migrate south from the steppe onto the Iranian Plateau; and Ashurbanipal's sack of Susa in 647 BC opens Fars to the rising Persian rulers of Anshan.",
        },
        {
            "year": -1000,
            "label": "c. 1000 BC",
            "title": "Zarathustra, Good Thoughts, and the Rise of Media",
            "era": "data/eras/persians-1000bc.json",
            "file": "data/stories/persians/1000bc.json",
            "regions": ["world"],
            "years": "c. 1500–585 BC",
            "summary": "Zarathustra proclaims Ahura Mazda, Asha against Druj, and 'Good Thoughts, Good Words, Good Deeds' — shaping Persian culture for three millennia. In 844 BC Assyria first records Persians (Parsua) and Medes (Madai), before Cyaxares of Media destroys Nineveh in 612 BC.",
        },
        {
            "year": -550,
            "label": "550 BC",
            "title": "Cyrus the Great and the Birth of Persia",
            "era": "data/eras/persians-550bc.json",
            "file": "data/stories/persians/550bc.json",
            "regions": ["world"],
            "years": "559–530 BC",
            "summary": "From the highlands of Anshan, Cyrus II defeats Astyages of Media, founds Pasargadae and the royal paradise garden, conquers Lydia, enters Babylon without a siege, and issues the Cyrus Cylinder.",
        },
        {
            "year": -522,
            "label": "522 BC",
            "title": "Darius, Persepolis and the Royal Road",
            "years": "522–490 BC",
            "summary": "Darius I seizes the throne, carves the Behistun inscription, organises the satrapies, builds Persepolis and the Royal Road from Susa to Sardis, and meets Athens at Marathon.",
            "soon": {
                "title": "Darius, Persepolis and the Royal Road",
                "text": "Coming soon in Book Two: Darius I's rise at Behistun, the ceremonial terraces of Persepolis, the 2,500 km Royal Road, and the first clash with Greece.",
            },
        },
    ],
}

# ---------------- Shared Political Zone Rings ----------------
PERSIA_RING = [[50.8, 28.5], [54.8, 27.9], [56.2, 29.8], [54.6, 31.6], [51.6, 31.8], [50.4, 30.2], [50.8, 28.5]]
ELAM_RING = [[47.3, 30.4], [50.4, 30.2], [50.6, 32.6], [48.2, 33.4], [46.9, 32.2], [47.3, 30.4]]
ELAM_GREATER_RING = [[47.2, 30.2], [50.6, 29.4], [53.8, 29.2], [54.2, 31.2], [50.8, 32.6], [48.2, 33.5], [46.8, 32.2], [47.2, 30.2]]
MEDIA_RING = [[44.8, 34.0], [47.4, 33.4], [51.2, 33.2], [53.2, 35.8], [50.2, 37.6], [46.2, 38.0], [44.2, 36.2], [44.8, 34.0]]
ASSYRIA_RING = [[40.0, 35.2], [43.8, 34.4], [45.6, 35.6], [44.5, 37.6], [41.2, 37.8], [39.4, 36.6], [40.0, 35.2]]
BABYLON_RING = [[35.5, 31.5], [38.0, 31.0], [44.2, 30.2], [47.2, 30.4], [46.8, 33.0], [43.5, 35.6], [39.0, 36.6], [35.8, 35.8], [34.8, 32.8], [35.5, 31.5]]
BABYLON_EARLY_RING = [[43.0, 30.2], [47.0, 30.4], [46.5, 33.2], [43.8, 33.8], [42.6, 32.2], [43.0, 30.2]]
LYDIA_RING = [[26.6, 37.0], [31.8, 36.8], [34.2, 38.8], [33.5, 41.2], [28.0, 40.8], [26.3, 39.2], [26.6, 37.0]]

# ---------------- Chapter 1: c. 2700 BC (Elam & Indo-Iranian Migration) ----------------
ERA_2700 = {
    "year": -2700,
    "label": "c. 2700 BC",
    "zones": {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "properties": {"zone": "babylon", "certainty": "unsure", "part": "Lower Mesopotamia (Sumer / Akkad / Babylonia — western neighbour of Elam)"}, "geometry": {"type": "Polygon", "coordinates": [BABYLON_EARLY_RING]}},
            {"type": "Feature", "properties": {"zone": "assyria", "certainty": "unsure", "part": "Assyria on the upper Tigris (later sacks Susa in 647 BC)"}, "geometry": {"type": "Polygon", "coordinates": [ASSYRIA_RING]}},
            {"type": "Feature", "properties": {"zone": "elam", "certainty": "sure", "kingdom": True, "part": "Kingdom of Elam — lowland Susa and highland Anshan in Fars (c. 2700–647 BC)"}, "geometry": {"type": "Polygon", "coordinates": [ELAM_GREATER_RING]}},
        ],
    },
    "zoneObjects": {
        "elam": "elam",
        "persia": "persia",
        "babylon": "babylon_s",
        "assyria": "assyria",
        "steppe": "steppe",
    },
    "labelAt": {
        "elam": [50.4, 31.3],
        "persia": [53.0, 29.8],
        "babylon": [44.8, 31.9],
        "assyria": [42.8, 36.2],
    },
    "zoneLabels": {
        "elam": "ELAM (SUSA & ANSHAN)",
        "persia": "PARSA (FARS)",
        "babylon": "MESOPOTAMIA",
        "assyria": "ASSYRIA",
    },
    "note": "Approximate cultural zones across the Iranian Plateau and Mesopotamia from the rise of Elam (c. 2700 BC) through the Indo-Iranian migrations to 647 BC.",
}

EVENTS_2700 = [
    {
        "id": "iranian_plateau_geo",
        "kicker": "Geography",
        "title": "Mountains, Salt Deserts, and Caravan Corridors",
        "date": "c. 2700 BC",
        "cert": A,
        "text": "Iran sits on a rugged high plateau framed by the Zagros Mountains in the west, the Alborz and Mount Damavand in the north, the Caspian Sea, and the Persian Gulf. Two vast central salt deserts — Dasht-e Kavir and Dasht-e Lut — pushed early cities and caravan routes along the wetter mountain rims.",
        "why": "Iran's geography made it hard for outsiders to conquer while linking Mesopotamia, Central Asia, and the Indus through highland trade corridors.",
        "claims": [
            ["The Iranian Plateau is ringed by the Zagros and Alborz mountains with arid central basins (Dasht-e Kavir and Dasht-e Lut).", A, ["iranica_elam"]],
            ["Highland corridors across Iran linked Mesopotamia to Central Asia and the Indus Valley from the Bronze Age.", A, ["potts", "iranica_elam"]],
        ],
        "src": ["iranica_elam", "potts"],
        "objects": ["iranian_plateau", "zagros", "alborz", "damavand", "dasht_e_kavir", "dasht_e_lut", "caspian", "gulf"],
        "focus": {"c": [53.2, 33.0], "k": 2.1},
        "hl": ["zagros", "alborz", "damavand", "dasht_e_kavir", "dasht_e_lut"],
    },
    {
        "id": "elam_susa_anshan",
        "kicker": "Civilization",
        "title": "Ancient Elam: Susa, Chogha Zanbil, and Anshan",
        "date": "c. 2700–1150 BC",
        "cert": A,
        "text": "One of the world's oldest civilizations flourished on Iranian soil for over two millennia: Elam. Its rulers styled themselves 'Kings of Anshan and Susa', uniting the Khuzestan plain with the Fars highlands. King Untash-Napirisha built the massive brick ziggurat of Chogha Zanbil (c. 1250 BC), and Elamite artisans cast the two-tonne bronze statue of Queen Napir-Asu.",
        "why": "Although Elamite was a language isolate (not Indo-Iranian), Elam's cities, cuneiform administration, and highland capital at Anshan became the institutional bedrock of Persia.",
        "claims": [
            ["Elamite civilization flourished at lowland Susa and highland Anshan from c. 2700 BC; Elamite was a language isolate.", A, ["potts", "iranica_elam", "unesco_susa"]],
            ["Untash-Napirisha built the ziggurat of Chogha Zanbil c. 1250 BC.", A, ["unesco_chogha", "potts"]],
        ],
        "src": ["potts", "iranica_elam", "unesco_susa", "unesco_chogha"],
        "objects": ["susa", "choghazanbil", "anshan", "elam"],
        "focus": {"c": [50.3, 31.2], "k": 3.8},
        "hl": ["susa", "choghazanbil", "anshan"],
    },
    {
        "id": "indo_iranian_migration",
        "kicker": "Migration",
        "title": "The Indo-Iranian Migration onto the Plateau",
        "date": "c. 2000–1000 BC",
        "cert": D,
        "text": "Linguistic and archaeological evidence points to Indo-Iranian-speaking pastoralists moving south from the Central Asian steppe (Sintashta–Andronovo horizons) across the Oxus and Bactria-Margiana oases onto the Iranian Plateau. Calling themselves Arya ('noble'), western Iranian branches became the Medes in the central Zagros and the Persians (Parsa) in Fars alongside the Elamites.",
        "why": "The meeting of incoming Iranian speakers with ancient Elamite urban culture created the Persian identity that would later build the Achaemenid Empire.",
        "claims": [
            ["Old Avestan, Old Persian, and Vedic Sanskrit descend from a shared Indo-Iranian ancestral tongue.", A, ["iranica_aryans"]],
            ["Exact migration routes and dates from the Central Asian steppe via Bactria onto the Iranian Plateau remain debated among scholars.", D, ["sintashta2007", "iranica_aryans"]],
        ],
        "src": ["sintashta2007", "iranica_aryans", "iranica_media"],
        "objects": ["steppe", "oxus", "bactria", "sogdia", "ecbatana", "anshan"],
        "focus": {"c": [58.0, 36.5], "k": 1.6},
        "hl": ["steppe", "oxus", "bactria", "ecbatana", "anshan"],
    },
    {
        "id": "sack_of_susa_647",
        "kicker": "Turning Point",
        "title": "Ashurbanipal's Sack of Susa and the Opening of Fars",
        "date": "647 BC",
        "cert": A,
        "text": "After decades of bitter conflict over Babylonia, Assyrian king Ashurbanipal marched from Nineveh and sacked Susa in 647 BC, destroying Elam's temples and royal tombs. Elam never recovered as an imperial power, leaving a vacuum in highland Fars where Persian rulers adopted the ancient title 'King of Anshan'.",
        "why": "Elam's fall cleared the stage for the Persian dynasty of Anshan — the ancestors of Cyrus the Great.",
        "claims": [
            ["Assyrian king Ashurbanipal stormed and devastated Susa in 647 BC.", A, ["potts", "kuhrt"]],
            ["Early Persian rulers in Fars adopted the Elamite title 'King of Anshan'.", A, ["potts", "briant2002", "iranica_cyrus"]],
        ],
        "src": ["potts", "kuhrt", "briant2002", "iranica_cyrus"],
        "objects": ["nineveh", "susa", "anshan", "assyria", "elam"],
        "focus": {"c": [46.5, 33.8], "k": 3.4},
        "hl": ["nineveh", "susa", "anshan"],
    },
]

STOP_2700 = {
    "story": "persians",
    "year": -2700,
    "label": "c. 2700 BC",
    "title": "Elam, the Iranian Plateau, and the Indo-Iranian Migration",
    "years": "c. 2700–647 BC",
    "era": "data/eras/persians-2700bc.json",
    "regions": ["world"],
    "summary": STORY["stops"][0]["summary"],
    "keyObjects": ["susa", "choghazanbil", "anshan", "zagros", "alborz", "damavand", "dasht_e_kavir", "dasht_e_lut", "steppe", "oxus", "bactria", "ecbatana", "nineveh", "caspian", "gulf"],
    "transitionIn": {
        "text": "Chapter One of Book Two: Story of the Persians. Around 2700 BC, nearly two thousand years before the name Persia is first written down, Elamite cities flourish at Susa and Anshan while Indo-Iranian peoples move south from the steppe onto the Iranian Plateau.",
        "title": "The world of c. 2700 BC",
        "ambient": "desert",
        "beats": NAR2700.clean(NAR2700.INTRO_BEATS),
    },
    "transitionOut": {
        "to": -1000,
        "text": "Next: Zarathustra's moral revolution ('Good Thoughts, Good Words, Good Deeds'), the first written mention of Persians and Medes in 844 BC, and Media's triumph over Nineveh in 612 BC.",
    },
    "events": EVENTS_2700,
    "explore": {
        "prompt": "Explore ancient Iran from 2700 BC: tap Susa, Chogha Zanbil, Anshan, the Zagros and Alborz mountains, and the steppe migration route.",
        "key": ["susa", "choghazanbil", "anshan", "zagros", "alborz", "damavand", "dasht_e_kavir", "dasht_e_lut", "steppe", "oxus", "bactria", "ecbatana", "nineveh"],
    },
    "play": {"to": -1000, "title": "From c. 2700 BC to c. 1000 BC", "intro": "Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.", "zoneObjects": {"persia": "persia", "steppe": "steppe"}, "beats": NAR2700.clean(NAR2700.PLAY)},
    "quick": {"beats": NAR2700.clean(NAR2700.QUICK)},
}

# ---------------- Chapter 2: c. 1000 BC (Zarathustra & the Rise of Media) ----------------
ERA_1000 = {
    "year": -1000,
    "label": "c. 1000 BC",
    "zones": {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "properties": {"zone": "assyria", "certainty": "unsure", "part": "Neo-Assyrian Empire centred on Nineveh (raids Parsua & Madai from 844 BC; falls 612 BC)"}, "geometry": {"type": "Polygon", "coordinates": [ASSYRIA_RING]}},
            {"type": "Feature", "properties": {"zone": "babylon", "certainty": "unsure", "part": "Babylonia on the Euphrates (allies with Media against Nineveh in 612 BC)"}, "geometry": {"type": "Polygon", "coordinates": [BABYLON_EARLY_RING]}},
            {"type": "Feature", "properties": {"zone": "lydia", "certainty": "unsure", "part": "Kingdom of Lydia in western Anatolia (clashes with Media at the Halys in 585 BC)"}, "geometry": {"type": "Polygon", "coordinates": [LYDIA_RING]}},
            {"type": "Feature", "properties": {"zone": "media", "certainty": "sure", "kingdom": True, "part": "Media around Ecbatana — highland Iranian confederation rising into an empire"}, "geometry": {"type": "Polygon", "coordinates": [MEDIA_RING]}},
            {"type": "Feature", "properties": {"zone": "persia", "certainty": "unsure", "part": "Early Persian heartland in Fars around Anshan"}, "geometry": {"type": "Polygon", "coordinates": [PERSIA_RING]}},
        ],
    },
    "zoneObjects": {
        "media": "media",
        "persia": "persia",
        "assyria": "assyria",
        "babylon": "babylon_s",
        "lydia": "lydia",
    },
    "labelAt": {
        "media": [48.8, 35.6],
        "persia": [53.0, 29.8],
        "assyria": [42.8, 36.2],
        "babylon": [44.8, 31.9],
        "lydia": [29.8, 38.9],
    },
    "zoneLabels": {
        "media": "MEDIA",
        "persia": "PARSA (FARS)",
        "assyria": "ASSYRIA",
        "babylon": "BABYLON",
        "lydia": "LYDIA",
    },
    "note": "Cultural and political landscape from the era of Zarathustra (c. 1500–1000 BC, disputed) through the 844 BC first written mention of Persians and Medes to the rise of the Median Empire (612–585 BC).",
}

EVENTS_1000 = [
    {
        "id": "zarathustra_gathas",
        "kicker": "Thought",
        "title": "Zarathustra and the Gathas of Eastern Iran",
        "date": "c. 1500–1000 BC (disputed)",
        "cert": D,
        "text": "The prophet-poet Zarathustra (Greek: Zoroaster) composed the seventeen Old Avestan hymns known as the Gathas. Historians mark his lifetime as disputed: modern linguists date the archaic language of the Gathas to c. 1500–1000 BC in eastern Iran/Central Asia, whereas later classical Greek and Pahlavi traditions placed him around c. 600 BC.",
        "why": "Zarathustra introduced one of history's earliest ethical monotheisms, transforming how Iranians conceived of God, truth, and human choice.",
        "claims": [
            ["Most modern Iranologists date Zarathustra to c. 1500–1000 BC based on Old Avestan linguistics; later traditions placed him c. 600 BC.", D, ["zoroaster_date", "iranica_gathas"]],
            ["The seventeen Gathas are the oldest hymns of the Avesta.", A, ["iranica_gathas", "iranica_avesta"]],
        ],
        "src": ["zoroaster_date", "iranica_gathas", "iranica_avesta", "boyce1979"],
        "objects": ["bactria", "sistan", "oxus"],
        "focus": {"c": [62.5, 34.0], "k": 2.4},
        "hl": ["bactria", "sistan"],
    },
    {
        "id": "good_thoughts_words_deeds",
        "kicker": "Ethics",
        "title": "Ahura Mazda, Asha vs. Druj, and Good Thoughts, Good Words, Good Deeds",
        "date": "c. 1000 BC – present",
        "cert": A,
        "text": "Zarathustra proclaimed one supreme Creator — Ahura Mazda ('Wise Lord') — and a cosmic struggle between Asha (truth, order) and Druj (the lie, chaos). Every human has free will to strengthen Asha through Humata, Hukhta, Huvarshta — 'Good Thoughts, Good Words, Good Deeds' (Persian: pendar-e nik, goftar-e nik, kerdar-e nik) — partnering in the healing of the world (Frashokereti).",
        "why": "This ethical compass — honesty, personal responsibility, and active goodness — remains deeply embedded in Persian upbringing, literature, and everyday Iranian culture.",
        "claims": [
            ["Zoroastrianism centres on Ahura Mazda, the opposition of Asha (truth) and Druj (falsehood), and human free will.", A, ["iranica_ahura", "iranica_asha", "boyce1979"]],
            ["The triad Humata, Hukhta, Huvarshta ('Good Thoughts, Good Words, Good Deeds') is the core ethical motto of Zoroastrianism.", A, ["iranica_asha", "boyce1979"]],
        ],
        "src": ["iranica_ahura", "iranica_asha", "boyce1979"],
        "objects": ["yazd", "iranian_plateau", "anshan"],
        "focus": {"c": [54.36, 31.90], "k": 4.2},
        "hl": ["yazd", "anshan"],
    },
    {
        "id": "sacred_fire_nowruz",
        "kicker": "Living Culture",
        "title": "Sacred Fire (Atar), Nowruz, and the Faravahar",
        "date": "Enduring Iranian Heritage",
        "cert": A,
        "text": "Zoroastrians are NOT fire worshippers: sacred fire (Atar) inside fire temples like Yazd's Atash Behram is a pure focal point of light and Asha, turning the mind toward Ahura Mazda. Respect for clean earth, water, and fire — along with Nowruz (the spring equinox New Year) and the winged Faravahar emblem — still shapes Iranian life today.",
        "why": "Understanding sacred fire, Nowruz, and Asha explains why pre-Islamic Iranian values survived millennia of conquest and religious change.",
        "claims": [
            ["In Zoroastrianism, fire (Atar) is revered as a symbol of purity and divine light, not worshipped as a deity.", A, ["iranica_atas", "boyce1979"]],
            ["Nowruz (the Iranian spring equinox New Year) has ancient Zoroastrian roots and is still celebrated across Iran and Central Asia.", A, ["iranica_nowruz", "boyce1979"]],
        ],
        "src": ["iranica_atas", "iranica_nowruz", "boyce1979"],
        "objects": ["yazd", "anshan", "alborz"],
        "focus": {"c": [54.36, 31.90], "k": 4.5},
        "hl": ["yazd"],
    },
    {
        "id": "parsua_madai_844",
        "kicker": "First Mention",
        "title": "Parsua and Madai on the Black Obelisk of Shalmaneser III",
        "date": "844 / 835 BC",
        "cert": A,
        "text": "Assyrian King Shalmaneser III's royal annals of 844 BC and his carved Black Obelisk (British Museum) record tribute from 27 rulers of Parsua — the earliest written mention of Persians in history. Nine years later, in 835 BC, Assyrian scribes first name their highland neighbours: the Madai (Medes).",
        "why": "Just as the Merneptah Stele marks Israel's first written attestation in Book One, Shalmaneser III's inscriptions mark the historical debut of Persians and Medes.",
        "claims": [
            ["Shalmaneser III's annals of 844 BC and 835 BC contain the earliest surviving written mentions of Parsua (Persians) and Madai (Medes).", A, ["black_obelisk", "iranica_media"]],
        ],
        "src": ["black_obelisk", "iranica_media"],
        "objects": ["nineveh", "parsua", "ecbatana", "zagros", "assyria"],
        "focus": {"c": [46.0, 35.4], "k": 3.5},
        "hl": ["nineveh", "parsua", "ecbatana"],
    },
    {
        "id": "cyaxares_nineveh_612",
        "kicker": "Empire",
        "title": "Cyaxares of Media, the Fall of Nineveh, and the Eclipse of 585 BC",
        "date": "612–585 BC",
        "cert": A,
        "text": "From Ecbatana (modern Hamadan), the Median king Cyaxares (Uvakhshatra) allied with Nabopolassar of Babylon to storm and destroy Nineveh in 612 BC (Babylonian Chronicle ABC 3), ending the Neo-Assyrian Empire. Cyaxares then pushed west to the Halys River in Anatolia, where the solar eclipse of 28 May 585 BC halted battle with Lydia and fixed Media's western border.",
        "why": "Media became the first great Iranian-ruled empire — directly setting the geopolitical stage for Cyrus the Great in Chapter 3.",
        "claims": [
            ["Cyaxares of Media and Nabopolassar of Babylon destroyed Nineveh in 612 BC.", A, ["abc3_nineveh", "iranica_cyaxares"]],
            ["The solar eclipse of 28 May 585 BC halted the Median–Lydian battle at the Halys River.", A, ["eclipse585", "iranica_cyaxares"]],
            ["Herodotus's story of Deioces building Ecbatana with seven coloured walls is treated as tradition.", T, ["herodotus", "iranica_media"]],
        ],
        "src": ["abc3_nineveh", "iranica_cyaxares", "iranica_ecbatana", "eclipse585", "herodotus"],
        "objects": ["ecbatana", "nineveh", "babylon", "halys", "sardis", "media", "assyria", "lydia"],
        "focus": {"c": [42.0, 36.8], "k": 2.2},
        "hl": ["ecbatana", "nineveh", "halys"],
    },
]

STOP_1000 = {
    "story": "persians",
    "year": -1000,
    "label": "c. 1000 BC",
    "title": "Zarathustra, Good Thoughts, and the Rise of Media",
    "years": "c. 1500–585 BC",
    "era": "data/eras/persians-1000bc.json",
    "regions": ["world"],
    "summary": STORY["stops"][1]["summary"],
    "keyObjects": ["bactria", "sistan", "yazd", "parsua", "ecbatana", "anshan", "nineveh", "babylon", "halys", "sardis", "zagros", "alborz"],
    "transitionIn": {
        "text": "Chapter Two of Book Two: Story of the Persians. Zarathustra's moral revolution — 'Good Thoughts, Good Words, Good Deeds' — shapes the Iranian mind, while Media rises from Ecbatana to topple Nineveh.",
        "title": "The world of c. 1000 BC",
        "ambient": "desert",
        "beats": NAR1000.clean(NAR1000.INTRO_BEATS),
    },
    "transitionOut": {
        "to": -550,
        "text": "Next: in 550 BC, Cyrus II of Anshan unites Medes and Persians, builds Pasargadae, conquers Lydia and Babylon, and issues the Cyrus Cylinder.",
    },
    "events": EVENTS_1000,
    "explore": {
        "prompt": "Explore the world of Zarathustra and Media: tap Bactria, Sistan, Yazd, Parsua, Ecbatana, Nineveh, and the Halys River.",
        "key": ["bactria", "sistan", "yazd", "parsua", "ecbatana", "anshan", "nineveh", "babylon", "halys", "sardis"],
    },
    "play": {"to": -550, "title": "From c. 1000 BC to 550 BC", "intro": "Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.", "zoneObjects": {}, "beats": NAR1000.clean(NAR1000.PLAY)},
    "quick": {"beats": NAR1000.clean(NAR1000.QUICK)},
}

# ---------------- Chapter 3: 550 BC (Cyrus the Great — all 50 existing MP3s reused untouched!) ----------------
ERA_550 = {
    "year": -550,
    "label": "550 BC",
    "zones": {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "properties": {"zone": "babylon", "certainty": "unsure", "part": "Neo-Babylonian Empire under Nabonidus (approximate borders, 550 BC)"}, "geometry": {"type": "Polygon", "coordinates": [BABYLON_RING]}},
            {"type": "Feature", "properties": {"zone": "lydia", "certainty": "unsure", "part": "Kingdom of Lydia under Croesus in western Anatolia (approximate borders)"}, "geometry": {"type": "Polygon", "coordinates": [LYDIA_RING]}},
            {"type": "Feature", "properties": {"zone": "media", "certainty": "unsure", "part": "Media around Ecbatana — Astyages's highland realm (borders uncertain)"}, "geometry": {"type": "Polygon", "coordinates": [MEDIA_RING]}},
            {"type": "Feature", "properties": {"zone": "elam", "certainty": "unsure", "part": "Elam around Susa, ancient lowland neighbour of Persia (borders uncertain)"}, "geometry": {"type": "Polygon", "coordinates": [ELAM_RING]}},
            {"type": "Feature", "properties": {"zone": "persia", "certainty": "sure", "kingdom": True, "part": "Parsa (Persia) around Anshan and Pasargadae — homeland of Cyrus II"}, "geometry": {"type": "Polygon", "coordinates": [PERSIA_RING]}},
        ],
    },
    "zoneObjects": {
        "persia": "persia",
        "elam": "susa",
        "media": "media",
        "babylon": "babylon_s",
        "lydia": "lydia",
    },
    "labelAt": {
        "persia": [53.0, 29.8],
        "elam": [48.7, 31.8],
        "media": [48.8, 35.6],
        "babylon": [42.0, 33.4],
        "lydia": [29.8, 38.9],
    },
    "zoneLabels": {
        "persia": "PERSIA (PARSA)",
        "elam": "ELAM",
        "media": "MEDIA",
        "babylon": "BABYLON",
        "lydia": "LYDIA",
    },
    "note": "Approximate political zones c. 550 BC, at the start of Cyrus II's rise from Anshan.",
}

EVENTS_550 = [
    {
        "id": "elam_anshan",
        "kicker": "Roots",
        "title": "Elam, Susa, and the Kings of Anshan",
        "date": "c. 2700–559 BC",
        "cert": A,
        "text": "Before Persia built an empire, Elamite civilization flourished across Susa and highland Anshan (Tal-i Malyan in Fars) for over two millennia. When Iranian-speaking Persians settled in Fars, Cyrus II's family adopted the ancient title 'King of Anshan', blending Persian and Elamite traditions.",
        "why": "Persia did not appear out of nowhere: it inherited two thousand years of Iranian plateau statecraft, writing, and diplomacy from Elam.",
        "claims": [
            ["Elamite civilization flourished at Susa and Anshan from the third millennium BC.", A, ["potts"]],
            ["Cyrus II styled himself 'King of Anshan' on the Cyrus Cylinder.", A, ["cylinder", "iranica_cyrus"]],
        ],
        "src": ["potts", "cylinder", "iranica_cyrus"],
        "objects": ["anshan", "susa", "zagros"],
        "focus": {"c": [50.3, 31.1], "k": 4.2},
        "hl": ["anshan", "susa"],
    },
    {
        "id": "ecbatana_550",
        "kicker": "Union",
        "title": "The Fall of Ecbatana and Union with the Medes",
        "date": "550 BC",
        "cert": A,
        "text": "According to the contemporary Babylonian Nabonidus Chronicle, King Astyages of Media marched against Cyrus in 550 BC, but his own troops mutinied and handed him over in chains. Cyrus took Ecbatana, carried its treasury to Anshan, and integrated Median nobles into his new empire.",
        "why": "Instead of destroying the Medes, Cyrus folded their commanders into his court — turning a highland rivalry into a united Iranian power.",
        "claims": [
            ["The Nabonidus Chronicle records Astyages's army mutinying and handing him to Cyrus in 550 BC.", A, ["abc7", "kuhrt2007"]],
            ["Herodotus's legend of Cyrus as Astyages's grandson is treated by historians as tradition.", T, ["herodotus", "briant2002"]],
        ],
        "src": ["abc7", "briant2002", "kuhrt2007", "herodotus"],
        "objects": ["ecbatana", "media", "anshan"],
        "focus": {"c": [48.68, 34.80], "k": 5.5},
        "hl": ["ecbatana", "anshan"],
    },
    {
        "id": "pasargadae_garden",
        "kicker": "Capital",
        "title": "Pasargadae and the First Paradise Garden",
        "date": "c. 546 BC",
        "cert": A,
        "text": "Cyrus founded Pasargadae in Fars as his royal capital: open columned limestone pavilions, the famous four-winged guardian relief, and a symmetrical watered garden — the Old Iranian 'pairidaeza' that gave Greek and English the word 'paradise'.",
        "why": "Pasargadae's blended Elamite, Mesopotamian, and Ionian stonework announced a new kind of empire built from many traditions.",
        "claims": [
            ["Pasargadae preserves the earliest known four-part Persian royal garden (pairidaeza).", A, ["stronach1978", "unesco_pasargadae"]],
            ["Old Iranian 'pairidaeza' entered Greek as 'paradeisos' and English as 'paradise'.", A, ["briant2002", "unesco_pasargadae"]],
        ],
        "src": ["stronach1978", "unesco_pasargadae", "briant2002"],
        "objects": ["pasargadae", "persia"],
        "focus": {"c": [53.17, 30.20], "k": 7.5},
        "hl": ["pasargadae"],
    },
    {
        "id": "sardis_lydia",
        "kicker": "Westward",
        "title": "Lydia and the Capture of Sardis",
        "date": "c. 547–546 BC",
        "cert": D,
        "text": "Cyrus marched across Anatolia to defeat King Croesus of Lydia and capture Sardis, bringing the Ionian Greek cities under Persian rule. Herodotus preserves famous legends about Croesus and Delphi; historians still debate whether Sardis fell in 547 or 546 BC due to a damaged line in the Nabonidus Chronicle.",
        "why": "Taking Sardis carried Persian borders all the way to the Aegean Sea, setting up the long Persian–Greek confrontation.",
        "claims": [
            ["Cyrus defeated Croesus and captured Sardis, bringing western Anatolia under Persian rule.", A, ["herodotus", "briant2002"]],
            ["Whether the Nabonidus Chronicle's 547 BC campaign names Lydia is disputed due to a damaged sign.", D, ["abc7", "briant2002", "kuhrt2007"]],
        ],
        "src": ["herodotus", "abc7", "briant2002", "kuhrt2007"],
        "objects": ["sardis", "lydia"],
        "focus": {"c": [28.04, 38.49], "k": 5.2},
        "hl": ["sardis"],
    },
    {
        "id": "babylon_cylinder",
        "kicker": "Empire",
        "title": "Babylon Opens Its Gates and the Cyrus Cylinder",
        "date": "539 BC",
        "cert": A,
        "text": "After defeating the Babylonian army at Opis on the Tigris in October 539 BC, Persian forces entered Babylon without a siege. The baked-clay Cyrus Cylinder (British Museum) records Cyrus's policy of restoring temples and allowing displaced peoples — remembered in the Bible as the return of Judean exiles — to go home.",
        "why": "Cyrus's policy of local religious accommodation became a hallmark of Persian rule — and links Book Two directly to Book One, Chapter 8.",
        "claims": [
            ["Opis fell in October 539 BC; Sippar and Babylon surrendered without a siege.", A, ["abc7", "kuhrt2007"]],
            ["The Cyrus Cylinder records restoring temples and returning displaced peoples; scholars debate calling it a modern 'human rights charter'.", D, ["cylinder", "finkel2013", "briant2002"]],
        ],
        "src": ["abc7", "cylinder", "finkel2013", "bible", "briant2002"],
        "objects": ["babylon", "opis", "sippar", "tigris", "euphrates"],
        "focus": {"c": [44.42, 32.54], "k": 6.0},
        "hl": ["babylon", "opis"],
    },
    {
        "id": "tomb_of_cyrus",
        "kicker": "Legacy",
        "title": "Death on the Frontier and the Tomb at Pasargadae",
        "date": "530 BC",
        "cert": A,
        "text": "Cyrus II died in 530 BC campaigning on the north-eastern frontier of Central Asia (ancient accounts disagree on the exact battle). He was buried in a simple, stepped limestone tomb at Pasargadae that still stands on the plain of Fars more than 2,500 years later.",
        "why": "From a highland prince of Anshan, Cyrus left behind the largest empire the ancient Near East had ever seen.",
        "claims": [
            ["Cyrus II died in 530 BC on the eastern frontier; classical accounts disagree on the exact circumstances.", D, ["herodotus", "iranica_cyrus", "briant2002"]],
            ["The stepped limestone Tomb of Cyrus at Pasargadae has stood since c. 530 BC.", A, ["stronach1978", "unesco_pasargadae"]],
        ],
        "src": ["stronach1978", "unesco_pasargadae", "iranica_cyrus", "herodotus"],
        "objects": ["pasargadae", "persepolis"],
        "focus": {"c": [53.17, 30.20], "k": 8.0},
        "hl": ["pasargadae"],
    },
]

STOP_550 = {
    "story": "persians",
    "year": -550,
    "label": "550 BC",
    "title": "Cyrus the Great and the Birth of Persia",
    "years": "559–530 BC",
    "era": "data/eras/persians-550bc.json",
    "regions": ["world"],
    "summary": STORY["stops"][2]["summary"],
    "keyObjects": ["anshan", "susa", "pasargadae", "ecbatana", "sardis", "babylon", "opis", "sippar", "bactria", "jaxartes", "zagros", "alborz"],
    "transitionIn": {
        "text": "Chapter Three of Book Two: Story of the Persians. In 550 BC, from the highlands of Anshan in Fars, Cyrus II unites the Medes and Persians and builds the Achaemenid Empire.",
        "title": "The world of 550 BC",
        "ambient": "desert",
        "beats": NAR550.clean(NAR550.INTRO_BEATS),
    },
    "transitionOut": {
        "to": -522,
        "text": "Next: Darius I seizes the throne, carves Behistun, organises the satrapies, builds Persepolis and the Royal Road, and meets Athens at Marathon.",
    },
    "events": EVENTS_550,
    "explore": {
        "prompt": "Explore the Persian world of 550 BC: tap the key cities, mountains, and rivers before you play.",
        "key": ["anshan", "susa", "pasargadae", "ecbatana", "sardis", "babylon", "opis", "sippar", "bactria", "jaxartes", "zagros", "alborz", "tigris", "euphrates"],
    },
    "play": {"to": -522, "title": "From 550 BC to 522 BC", "intro": "Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.", "zoneObjects": {}, "beats": NAR550.clean(NAR550.PLAY)},
    "quick": {"beats": NAR550.clean(NAR550.QUICK)},
}
