"""Narration for the 2023 stop of the Story of the Jews ("Chapter 28", October 7 and Where the Story Stands — Book One Finale):
7 October 2023 Hamas-led attack (~1,200 killed, 251 taken hostage), Gaza ground offensive and humanitarian toll
(UN/Gaza Health Ministry & Israeli estimates clearly labelled disputed), multi-front regional war (Hezbollah in
Lebanon, Nov 2024 ceasefire, Houthis in Yemen, Iran exchanges & June 2025 Twelve-Day War), hostage releases
(Nov 2023, Jan-Mar 2025, and the Oct 2025 Gaza peace plan freeing the final 20 living hostages), renewed
2026 Iran war, and a reflective Book One finale spanning 3,200+ years from the Merneptah Stele (1207 BC) to today.
"""
import re
import narration_jews_1000 as N1000, narration_jews_2000 as N2000
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N2000.P, **{
    "beeri": [34.49, 31.42],
    "tehran": [51.39, 35.69],
    "sanaa": [44.21, 15.37],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; LAND = [35.10, 31.80]
GAZA_VIEW = [34.50, 31.45]; NORTH = [35.55, 33.20]; REGION = [41.5, 29.0]

OPENER = [
    B("The Long Map. The Story of the Jews. October Seventh and Where the Story Stands.", F,
      vis=[yr(2023), fo(LAND, 5, ["jerusalem", "gaza", "beeri"])], amb="desert", note="Title card — Book One Finale."),
    B("It is Saturday morning, the seventh of October two thousand twenty three, the festival of Simchat Torah. At dawn, rockets darken the sky over southern Israel.", A, ["oct7"],
      vis=[fo(GAZA_VIEW, 7, ["beeri", "sderot", "gaza"])]),
    B("Our last chapter ended in two thousand twenty, with Israel celebrating the Abraham Accords while the Gaza border simmered.", F,
      vis=[fo(LAND, 5, ["jerusalem", "gaza"])]),
    B("Within hours, a Hamas led attack shatters Israel's sense of security, killing nearly twelve hundred people and dragging two hundred and fifty one hostages into Gaza.", A, ["oct7", "hostages2023"],
      vis=[fo(GAZA_VIEW, 7, ["beeri", "sderot", "gaza"])],
      claims=[["7 October 2023 Hamas-led attack killed 1,195 Israelis and foreign nationals and abducted 251 hostages.", A, ["oct7", "hostages2023"]]]),
    B("What follows is the longest and widest war in Israel's history: devastating fighting in Gaza, battles with Hezbollah in Lebanon, Houthi missiles from Yemen, and direct war with Iran.", A, ["gazawar2023", "lebanon2024", "iran2025"],
      vis=[fo(REGION, 3, ["gaza", "beirut", "sanaa", "tehran"])],
      claims=[["Multi-front regional conflict involving Gaza, Hezbollah in Lebanon, Yemen's Houthis, and Iran (2023–2026).", A, ["gazawar2023", "iran2025"]]]),
    B("By late two thousand twenty five, a ceasefire deal brings the last living Israeli hostages home, even as fresh regional war with Iran erupts in two thousand twenty six.", A, ["gazapeace2025", "iran2026"],
      vis=[yr(2026), fo(REGION, 3, ["jerusalem", "tehran", "beirut"])],
      claims=[["October 2025 Gaza ceasefire frees final 20 living hostages; renewed US–Israel–Iran war begins February 2026.", A, ["gazapeace2025", "iran2026"]]]),
    B("This final chapter of Book One brings our three thousand two hundred year journey right up to the present day.", F,
      vis=[fo(JER, 6, ["jerusalem", "telaviv"])]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["jerusalem", "gaza", "beeri"])]),
]
OPENER[0]["chapter"] = "7 October 2023"
INTRO_BEATS = OPENER

ACT1_OCTOBER_SEVEN = [
    B("At half past six on the morning of the seventh of October two thousand twenty three, thousands of Hamas and allied militants breach the Gaza border fence by land, sea, and air.", A, ["oct7"],
      vis=[yr(2023), fo(GAZA_VIEW, 7, ["beeri", "sderot", "gaza"])],
      claims=[["Coordinated breach of the Gaza–Israel barrier at 06:29 on 7 October 2023.", A, ["oct7"]]]),
    B("Gunmen overrun border towns, kibbutzim such as Be'eri and Kfar Aza, and the Nova outdoor music festival, murdering families in their homes and taking two hundred and fifty one captives back to Gaza.", A, ["oct7", "hostages2023"],
      vis=[fo(GAZA_VIEW, 8, ["beeri", "sderot"])],
      claims=[["Attacks on Gaza envelope communities and the Nova music festival; 251 people abducted.", A, ["oct7", "hostages2023"]]]),
    B("Nearly twelve hundred Israelis and foreign nationals are killed, most of them civilians. For the Jewish people, it is the deadliest single day since the Holocaust.", A, ["oct7"],
      vis=[fo(TEL, 7, ["telaviv", "beeri"])],
      claims=[["1,195 people killed on 7 October 2023, the deadliest day for Jews since the Holocaust.", A, ["oct7"]]]),
    B("In Tel Aviv, families gather at what becomes known as Hostages Square, keeping a vigil that lasts for years. Meanwhile, antisemitic incidents surge across campuses and cities around the world.", A, ["hostages2023"],
      vis=[fo(TEL, 7, ["telaviv", "jerusalem"])]),
]

ACT2_GAZA_AND_TOLL = [
    B("Israel mobilizes hundreds of thousands of reservists and launches a massive air and ground campaign in Gaza aimed at dismantling Hamas and freeing the hostages.", A, ["gazawar2023"],
      vis=[fo(GAZA_VIEW, 7, ["gaza", "sderot"])],
      claims=[["Israeli air and ground offensive in Gaza beginning October 2023.", A, ["gazawar2023"]]]),
    B("Fighting in dense cities and beneath hundreds of kilometres of Hamas tunnels levels vast neighbourhoods and displaces almost all of Gaza's two million residents.", A, ["gazawar2023"],
      vis=[fo(GAZA_VIEW, 8, ["gaza"])]),
    B("By two thousand twenty six, Gaza Health Ministry and United Nations figures report over seventy four thousand Palestinians killed, with medical studies arguing the true toll is higher.", D, ["gazawar2023"],
      vis=[fo(GAZA_VIEW, 7, ["gaza"])],
      claims=[["Gaza Health Ministry / UN report over 74,000 Palestinians killed by 2026; Lancet studies suggest an undercount, while Israel disputes combatant-to-civilian ratios.", D, ["gazawar2023"]]]),
    B("Israel maintains that Hamas embeds fighters among civilians and disputes the breakdown of combatants and non combatants, while international bodies and courts fiercely debate accusations of war crimes and genocide.", D, ["gazawar2023"],
      vis=[fo(LAND, 6, ["gaza", "jerusalem"])],
      claims=[["International legal proceedings and scholarly debates over Israel's conduct in Gaza remain fiercely disputed.", D, ["gazawar2023"]]]),
]

ACT3_MULTI_FRONT_WAR = [
    B("On the eighth of October two thousand twenty three, Hezbollah begins firing rockets from southern Lebanon, emptying towns on both sides of the border for over a year.", A, ["lebanon2024"],
      vis=[fo(NORTH, 6, ["beirut", "haifa"])],
      claims=[["Hezbollah begins cross-border attacks on 8 October 2023, displacing tens of thousands.", A, ["lebanon2024"]]]),
    B("In autumn two thousand twenty four, Israeli strikes kill Hezbollah leader Hassan Nasrallah and Israeli troops enter southern Lebanon, leading to a United States brokered ceasefire in November two thousand twenty four.", A, ["lebanon2024"],
      vis=[yr(2024), fo(NORTH, 6, ["beirut", "haifa"])],
      claims=[["Killing of Hassan Nasrallah (Sept 2024), IDF ground operation (Oct 2024), and Israel–Lebanon ceasefire (27 Nov 2024).", A, ["lebanon2024"]]]),
    B("From Yemen, Iran backed Houthi forces launch long range missiles at Israel and attack Red Sea shipping. In April and October two thousand twenty four, Iran and Israel trade direct missile and air strikes.", A, ["iran2025"],
      vis=[fo(REGION, 3, ["sanaa", "tehran", "jerusalem"])],
      claims=[["Houthi Red Sea attacks and direct Iran–Israel strikes in April and October 2024.", A, ["iran2025"]]]),
    B("In June two thousand twenty five, conflict erupts into the Twelve Day War: Israel and the United States strike Iranian nuclear and military sites while Iran fires ballistic missiles at Israeli cities before a ceasefire.", A, ["iran2025"],
      vis=[yr(2025), fo(REGION, 3, ["tehran", "telaviv", "jerusalem"])],
      claims=[["Twelve-Day War between Israel and Iran (13–24 June 2025), including US strikes on Iranian nuclear sites on 22 June.", A, ["iran2025"]]]),
]

ACT4_HOSTAGES_AND_2026 = [
    B("Through agonizing negotiations, over one hundred hostages are freed in a November two thousand twenty three truce, and a January two thousand twenty five ceasefire brings eight more rounds of exchanges before fighting resumes.", A, ["hostages2023", "gazapeace2025"],
      vis=[yr(2025), fo(GAZA_VIEW, 6, ["gaza", "telaviv"])],
      claims=[["November 2023 truce and January–March 2025 ceasefire hostage-and-prisoner exchanges.", A, ["hostages2023", "gazapeace2025"]]]),
    B("In October two thousand twenty five, under a United States brokered Gaza peace plan endorsed by the United Nations Security Council, the final twenty living Israeli hostages return home in exchange for Palestinian detainees.", A, ["gazapeace2025", "hostages2023"],
      vis=[fo(TEL, 7, ["telaviv", "gaza", "jerusalem"])],
      claims=[["Gaza peace plan signed 9 October 2025; final 20 living Israeli hostages freed on 13 October 2025.", A, ["gazapeace2025"]]]),
    B("Yet peace remains fragile. Violence lingers in Gaza, and in late February two thousand twenty six a wider war breaks out between the United States, Israel, and Iran, spreading fresh fighting into Lebanon and across the region.", A, ["iran2026", "gazapeace2025"],
      vis=[yr(2026), fo(REGION, 3, ["tehran", "beirut", "jerusalem"])],
      claims=[["Renewed US–Israel–Iran war beginning 28 February 2026 and regional spillover.", A, ["iran2026"]]]),
]

END = [
    B("Pause now and look back across the whole map. More than three thousand two hundred years have passed since an Egyptian pharaoh carved the name Israel onto a stone stele.", A, ["merneptah", "shapira2012"],
      vis=[fo(LAND, 4, ["jerusalem", "cairo", "babylon"])],
      claims=[["Over 3,200 years of recorded history from the Merneptah Stele (c. 1207 BC) to today.", A, ["merneptah"]]]),
    B("Empires rose and vanished: Assyria, Babylon, Greece, Rome, Byzantium, the Ottomans. Temples fell, communities were scattered to every continent, and the Holocaust nearly erased European Jewry.", A, ["shapira2012"],
      vis=[fo(REGION, 3, ["jerusalem", "cairo", "damascus"])]),
    B("Yet today, millions of Jews live once again in the land of Israel, speaking Hebrew in the streets of Jerusalem and Tel Aviv, alongside vibrant Jewish communities across the world.", A, ["shapira2012"],
      vis=[fo(JER, 7, ["jerusalem", "telaviv"])]),
    B("Their story is still unfinished, still argued over, still scarred by grief and sustained by hope. That is where Book One ends, and where the living story continues.", A, ["merneptah"],
      vis=[fo(JER, 6, ["jerusalem"])]),
]

ACT1_OCTOBER_SEVEN[0]["chapter"] = "7 October 2023"
ACT2_GAZA_AND_TOLL[0]["chapter"] = "The Gaza war"
ACT3_MULTI_FRONT_WAR[0]["chapter"] = "A multi-front war"
ACT4_HOSTAGES_AND_2026[0]["chapter"] = "Hostages and fragile truce"
END[0]["chapter"] = "3,200 years"
PLAY = ACT1_OCTOBER_SEVEN + ACT2_GAZA_AND_TOLL + ACT3_MULTI_FRONT_WAR + ACT4_HOSTAGES_AND_2026 + END

DIGITS = [
    ("October Seventh", "October 7"),
    ("seventh of October two thousand twenty three", "7 October 2023"),
    ("two thousand twenty", "2020"),
    ("twelve hundred", "1,200"),
    ("two hundred and fifty one", "251"),
    ("two thousand twenty five", "2025"),
    ("two thousand twenty six", "2026"),
    ("three thousand two hundred", "3,200"),
    ("half past six", "6:30 AM"),
    ("two million", "2 million"),
    ("seventy four thousand", "74,000"),
    ("eighth of October two thousand twenty three", "8 October 2023"),
    ("two thousand twenty four", "2024"),
    ("Twelve Day War", "12-Day War"),
    ("one hundred hostages", "100 hostages"),
    ("November two thousand twenty three", "November 2023"),
    ("January two thousand twenty five", "January 2025"),
    ("eight more rounds", "8 more rounds"),
    ("October two thousand twenty five", "October 2025"),
    ("final twenty living", "final 20 living"),
    ("February two thousand twenty six", "February 2026"),
]

def displayed(t):
    for a, b in DIGITS:
        t = t.replace(a, b)
    return t

for b in INTRO_BEATS + PLAY:
    c = b["steps"][-1]; assert c["type"] == "caption"
    assert not re.search(r"[()\d]", c["text"]), c["text"]
    d = displayed(c["text"])
    if d != c["text"]:
        c["display"] = d
for a, _ in DIGITS:
    assert any(a in b["steps"][-1]["text"] for b in INTRO_BEATS + PLAY), f"Unused DIGITS entry: {a}"
assert len(INTRO_BEATS) == 8, len(INTRO_BEATS)
assert INTRO_BEATS[-1]["steps"][-1]["text"] == "That is the world of this chapter. Now the story begins."
assert PLAY[-1]["steps"][-1]["text"].endswith("That is where Book One ends, and where the living story continues.")

speech, clean = N1000.speech, N1000.clean

import quick as _quick
def _k(txt):
    i = next(i for i, b in enumerate(PLAY) if b["steps"][-1]["text"].startswith(txt))
    return "pl%02d" % i

QUICK_KEYS = [_k(t) for t in [
    "At half past six on the morning",
    "Nearly twelve hundred Israelis",
    "Israel mobilizes hundreds of thousands",
    "By two thousand twenty six, Gaza Health Ministry",
    "In autumn two thousand twenty four",
    "In June two thousand twenty five",
    "In October two thousand twenty five",
    "Yet peace remains fragile",
    "Pause now and look back",
    "Their story is still unfinished",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 28 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Eight, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
