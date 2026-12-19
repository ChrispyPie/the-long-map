"""Book Two: Story of the Persians — story manifest, Chapter 1 (550 BC) stop, and era map."""
import narration_persians_550 as NAR550

A, D, T, S = "attested", "disputed", "tradition", "scene"

STORY = {
    "id": "persians",
    "book": "Book Two",
    "site": "The Long Map",
    "title": "Story of the Persians",
    "subtitle": "2,500 years on one map, from Cyrus at Pasargadae to modern Iran",
    "intro": "A journey on a map through the history of the Persian and Iranian people — from Elam, Cyrus, and Persepolis to modern Iran — told from their perspective, one source at a time.",
    "perspective": "This is Book Two of The Long Map. Every claim carries a source and a certainty label: Attested, Disputed, or Tradition. Neighbouring peoples appear where their roads cross Iran's.",
    "theme": {
        "accent": "#1e5b7a",
        "accent-ink": "#15435b",
        "accent-soft": "#e6eff4",
        "accent-foil": "#d9b56c",
        "accent-map": "#c9973b",
    },
    "home": [[44, 25], [62, 25], [44, 40], [62, 40], [53, 32.5]],
    "stops": [
        {
            "year": -550,
            "label": "550 BC",
            "title": "Cyrus the Great and the Birth of Persia",
            "era": "data/eras/persians-550bc.json",
            "file": "data/stories/persians/550bc.json",
            "regions": ["world"],
            "years": "c. 2700–530 BC",
            "summary": "From ancient Elam and the highlands of Anshan, Cyrus II defeats Astyages of Media, founds Pasargadae and the royal paradise garden, conquers Lydia, enters Babylon without a siege, and issues the Cyrus Cylinder.",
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

PERSIA_RING = [[50.8, 28.5], [54.8, 27.9], [56.2, 29.8], [54.6, 31.6], [51.6, 31.8], [50.4, 30.2], [50.8, 28.5]]
ELAM_RING = [[47.3, 30.4], [50.4, 30.2], [50.6, 32.6], [48.2, 33.4], [46.9, 32.2], [47.3, 30.4]]
MEDIA_RING = [[44.8, 34.0], [47.4, 33.4], [51.2, 33.2], [53.2, 35.8], [50.2, 37.6], [46.2, 38.0], [44.2, 36.2], [44.8, 34.0]]
BABYLON_RING = [[35.5, 31.5], [38.0, 31.0], [44.2, 30.2], [47.2, 30.4], [46.8, 33.0], [43.5, 35.6], [39.0, 36.6], [35.8, 35.8], [34.8, 32.8], [35.5, 31.5]]
LYDIA_RING = [[26.6, 37.0], [31.8, 36.8], [34.2, 38.8], [33.5, 41.2], [28.0, 40.8], [26.3, 39.2], [26.6, 37.0]]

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
            {"type": "Feature", "properties": {"zone": "persia", "certainty": "core", "kingdom": True, "part": "Parsa (Persia) around Anshan and Pasargadae — homeland of Cyrus II"}, "geometry": {"type": "Polygon", "coordinates": [PERSIA_RING]}},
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
    "years": "c. 2700–530 BC",
    "era": "data/eras/persians-550bc.json",
    "regions": ["world"],
    "summary": STORY["stops"][0]["summary"],
    "keyObjects": ["anshan", "susa", "pasargadae", "ecbatana", "sardis", "babylon", "opis", "sippar", "bactria", "jaxartes", "zagros", "alborz"],
    "transitionIn": {
        "text": "The first chapter of Book Two: Story of the Persians. In 550 BC, from the highlands of Anshan in Fars, Cyrus II unites the Medes and Persians and builds the Achaemenid Empire.",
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
    "play": {"zoneObjects": {}, "beats": NAR550.clean(NAR550.PLAY)},
    "quick": {"beats": NAR550.clean(NAR550.QUICK)},
}
