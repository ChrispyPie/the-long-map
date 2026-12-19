"""Narration for the 2000 stop of the Story of the Jews ("Chapter 27", Second Intifada, Gaza, and the Abraham Accords):
Second Intifada (2000-2005) and West Bank security barrier, unilateral disengagement from Gaza (2005),
Second Lebanon War (2006), Hamas takeover of Gaza (2007), Iron Dome and recurring Gaza conflicts
(2008-09, 2012, 2014), Israel's high-tech and demographic growth, US embassy move to Jerusalem (2018),
and the Abraham Accords (2020: UAE, Bahrain, Morocco, Sudan)
(next chapter: 2023, October 7 and Where the Story Stands).
"""
import re
import narration_jews_1000 as N1000
try:
    import narration_jews_1982 as N1982
except ImportError:
    import narration_jews_1939 as N1982
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1982.P, **{
    "beirut": [35.50, 33.89],
    "cairo": [31.24, 30.04],
    "sderot": [34.60, 31.52],
    "abudhabi": [54.37, 24.45],
    "manama": [50.58, 26.22],
    "rabat": [-6.84, 34.02],
    "khartoum": [32.56, 15.50],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; LAND = [35.10, 31.80]
NORTH = [35.55, 33.20]; GAZA_VIEW = [34.50, 31.45]; MIDEAST = [42.0, 27.0]

OPENER = [
    B("The Long Map. The Story of the Jews. Second Intifada, Gaza, and the Abraham Accords.", F,
      vis=[yr(2000), fo(LAND, 5, ["jerusalem", "gaza", "telaviv"])], amb="desert", note="Title card."),
    B("It is September two thousand. Weeks after the Camp David summit breaks down, hope for an imminent peace deal gives way to the deadliest years of Israeli Palestinian violence since nineteen forty eight.", A, ["intifada2", "shapira2012"],
      vis=[fo(JER, 7, ["jerusalem", "gaza"])]),
    B("Our last chapter ended in two thousand with Israel leaving southern Lebanon and peace talks stalling at Camp David.", F,
      vis=[fo(LAND, 5, ["beirut", "jerusalem"])]),
    B("Over the next two decades, Israel endures the Second Intifada, withdraws every soldier and settler from Gaza, and fights recurring wars with Hezbollah in Lebanon and Hamas in Gaza.", A, ["intifada2", "disengagement2005", "lebanon2006"],
      vis=[fo(LAND, 5, ["gaza", "beirut", "jerusalem"])],
      claims=[["Second Intifada (2000–2005), Gaza disengagement (2005), 2006 Lebanon War, and 2008–2014 Gaza conflicts.", A, ["intifada2", "disengagement2005", "lebanon2006"]]]),
    B("Yet even under rocket fire, Israeli science and technology flourish, turning a tiny country into a global hub of medicine, software, and water innovation.", A, ["startupnation"],
      vis=[fo(TEL, 7, ["telaviv", "haifa"])],
      claims=[["Growth of Israel's high-tech economy ('Silicon Wadi') and population past nine million.", A, ["startupnation"]]]),
    B("In two thousand twenty, diplomacy springs a surprise of its own: the Abraham Accords open full peace and trade between Israel and four Arab nations.", A, ["abraham2020"],
      vis=[yr(2020), fo(MIDEAST, 3, ["jerusalem", "abudhabi", "manama", "rabat"])],
      claims=[["Abraham Accords normalization agreements with the UAE, Bahrain, Morocco, and Sudan (2020).", A, ["abraham2020"]]]),
    B("Yet the Palestinian question remains unresolved, and beneath the calm around Gaza a storm is quietly building.", A, ["abraham2020", "hamas2007"],
      vis=[fo(GAZA_VIEW, 7, ["gaza", "sderot"])]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["jerusalem", "gaza", "telaviv"])]),
]
OPENER[0]["chapter"] = "The world of 2000"
INTRO_BEATS = OPENER

ACT1_SECOND_INTIFADA = [
    B("In late September two thousand, after opposition leader Ariel Sharon visits the Temple Mount, protests erupt across Jerusalem, the West Bank, and Gaza, quickly escalating into the Second Intifada.", D, ["intifada2"],
      vis=[yr(2000), fo(JER, 7, ["jerusalem", "gaza"])],
      claims=[["Outbreak of the Second Intifada in September 2000; historians debate whether it was spontaneous or planned.", D, ["intifada2"]]]),
    B("Unlike the stone throwing of the First Intifada, militant factions unleash over one hundred suicide bombings against Israeli buses, cafes, and hotels, including a Passover seder in Netanya in March two thousand two.", A, ["intifada2"],
      vis=[yr(2002), fo(LAND, 6, ["telaviv", "jerusalem", "haifa"])],
      claims=[["Wave of Palestinian suicide bombings and the March 2002 Park Hotel attack in Netanya.", A, ["intifada2"]]]),
    B("Israel launches Operation Defensive Shield into West Bank cities and builds a fortified security barrier. Suicide bombings plummet, though Palestinians and international courts criticize the barrier's route deep inside West Bank land.", D, ["intifada2", "barrier2002"],
      vis=[fo(LAND, 6, ["jerusalem", "hebron"])],
      claims=[["Operation Defensive Shield (2002) and the West Bank security barrier; its security role versus legality remains disputed.", D, ["intifada2", "barrier2002"]]]),
    B("By two thousand five, roughly one thousand Israelis and over three thousand Palestinians have been killed, shattering much of the Israeli public's faith in a near term peace deal.", D, ["intifada2"],
      vis=[yr(2005), fo(LAND, 5, ["jerusalem", "gaza"])],
      claims=[["Second Intifada death toll (2000–2005): ~1,000 Israelis and ~3,000–3,300 Palestinians killed.", D, ["intifada2"]]]),
]

ACT2_GAZA_AND_LEBANON = [
    B("In August two thousand five, Prime Minister Ariel Sharon carries out a dramatic unilateral disengagement, evacuating all twenty one Israeli settlements and every soldier from the Gaza Strip, along with four settlements in the northern West Bank.", A, ["disengagement2005"],
      vis=[yr(2005), fo(GAZA_VIEW, 7, ["gaza", "sderot"])],
      claims=[["Israel's unilateral disengagement removes 21 Gaza settlements (~8,500 residents) and all IDF troops, August 2005.", A, ["disengagement2005"]]]),
    B("A year later, in July two thousand six, Hezbollah militants cross from southern Lebanon, killing eight Israeli soldiers and abducting two. The resulting thirty four day Second Lebanon War sees nearly four thousand rockets hit northern Israel.", A, ["lebanon2006"],
      vis=[yr(2006), fo(NORTH, 6, ["beirut", "haifa"])],
      claims=[["Second Lebanon War (12 July – 14 August 2006) following Hezbollah's cross-border raid.", A, ["lebanon2006"]]]),
    B("Heavy Israeli air strikes devastate Hezbollah strongholds and Lebanese infrastructure, killing over a thousand Lebanese and over one hundred and sixty Israelis before a United Nations truce brings relative quiet to the northern border for seventeen years.", D, ["lebanon2006"],
      vis=[fo(NORTH, 6, ["beirut", "haifa"])],
      claims=[["2006 Lebanon War casualties (~1,100–1,300 Lebanese, ~165 Israelis) and UNSCR 1701 ceasefire.", D, ["lebanon2006"]]]),
    B("Meanwhile in Gaza, Hamas wins Palestinian parliamentary elections in two thousand six and violently seizes full control of the strip from Fatah in June two thousand seven.", A, ["hamas2007"],
      vis=[yr(2007), fo(GAZA_VIEW, 7, ["gaza", "sderot"])],
      claims=[["Hamas wins 2006 Palestinian legislative elections and seizes Gaza from Fatah in June 2007.", A, ["hamas2007"]]]),
    B("As rocket fire intensifies against southern Israeli towns like Sderot, Israel and Egypt impose a tight blockade on Gaza. Critics condemn the humanitarian toll, while Israel argues it is vital to halt weapons smuggling.", D, ["hamas2007", "gaza2014"],
      vis=[fo(GAZA_VIEW, 7, ["gaza", "sderot"])],
      claims=[["Israeli–Egyptian blockade of Gaza since 2007; security necessity versus humanitarian impact remains fiercely disputed.", D, ["hamas2007"]]]),
]

ACT3_IRON_DOME_AND_GROWTH = [
    B("In two thousand eleven, Israel deploys Iron Dome, a mobile air defence system that intercepts short range rockets in mid air, saving countless lives while allowing daily life to continue under fire.", A, ["irondome"],
      vis=[yr(2011), fo(GAZA_VIEW, 6, ["sderot", "telaviv", "gaza"])],
      claims=[["Operational deployment of Israel's Iron Dome missile defence system in March 2011.", A, ["irondome"]]]),
    B("Even so, major wars erupt between Israel and Hamas in two thousand eight, two thousand twelve, and a fifty day conflict in two thousand fourteen, claiming thousands of Palestinian lives and dozens of Israeli lives without ending the stalemate.", D, ["gaza2014", "irondome"],
      vis=[yr(2014), fo(GAZA_VIEW, 7, ["gaza", "sderot"])],
      claims=[["Gaza conflicts of 2008–09, 2012, and 2014; civilian-to-combatant ratios and responsibility remain disputed.", D, ["gaza2014"]]]),
    B("Away from the front lines, Israel's economy surges. Powered by Soviet era engineers, military tech units, and universities, Tel Aviv's Silicon Wadi becomes one of the world's top startup centres.", A, ["startupnation"],
      vis=[fo(TEL, 7, ["telaviv", "haifa", "beersheba"])],
      claims=[["Rise of Israel's 'Startup Nation' high-tech sector, desalination plants, and offshore natural gas.", A, ["startupnation"]]]),
    B("Desalination turns Mediterranean seawater into drinking water, offshore gas fields bring energy independence, and Israel's population climbs past nine million, including a vibrant two million strong Arab citizen minority.", A, ["startupnation"],
      vis=[fo(LAND, 5, ["telaviv", "haifa", "jerusalem", "beersheba"])]),
]

ACT4_EMBASSY_AND_ABRAHAM = [
    B("In May two thousand eighteen, the United States formally moves its embassy to Jerusalem, fulfilling a long Israeli aspiration while sparking angry Palestinian protests and deadly clashes along the Gaza border fence.", D, ["embassy2018"],
      vis=[yr(2018), fo(JER, 7, ["jerusalem", "gaza"])],
      claims=[["US Embassy opens in Jerusalem on 14 May 2018 amid deadly Gaza border protests.", D, ["embassy2018"]]]),
    B("Then in September two thousand twenty, brokered by the United States, the United Arab Emirates and Bahrain sign the Abraham Accords at the White House, establishing full diplomatic relations with Israel.", A, ["abraham2020"],
      vis=[yr(2020), fo(MIDEAST, 3, ["jerusalem", "abudhabi", "manama"])],
      claims=[["Abraham Accords signed by Israel, the UAE, and Bahrain on 15 September 2020.", A, ["abraham2020"]]]),
    B("Within months, Sudan and Morocco join the wave of normalization. Direct flights link Tel Aviv with Dubai and Marrakesh, shattering the old belief that Arab Israeli peace must wait for a Palestinian deal.", A, ["abraham2020"],
      vis=[fo([25.0, 26.0], 2, ["jerusalem", "abudhabi", "manama", "rabat", "khartoum"]),
           {"type": "migration", "path": [P["telaviv"], P["abudhabi"]], "label": "Direct flights (2020)", "mode": "air", "cert": A},
           {"type": "migration", "path": [P["telaviv"], P["rabat"]], "label": "Direct flights (2020)", "mode": "air", "cert": A}],
      claims=[["Normalization agreements with Sudan (Oct 2020) and Morocco (Dec 2020).", A, ["abraham2020"]]]),
]

END = [
    B("By the end of two thousand twenty, Israel looks stronger, wealthier, and more accepted in the Middle East than ever before, even as fierce political polarization divides Israelis at home.", A, ["abraham2020", "startupnation"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem"])]),
    B("Yet across the fence in Gaza, and along the northern border with Iran backed Hezbollah, a far deadlier reckoning is approaching. That is where our next chapter begins.", A, ["hamas2007", "abraham2020"],
      vis=[yr(2023), fo(GAZA_VIEW, 6, ["gaza", "sderot", "jerusalem"])],
      claims=[["The 7 October 2023 attack and multi-front regional war are the subject of the final chapter of Book One.", A, ["hamas2007"]]]),
]

ACT1_SECOND_INTIFADA[0]["chapter"] = "The Second Intifada"
ACT2_GAZA_AND_LEBANON[0]["chapter"] = "Gaza and Lebanon"
ACT3_IRON_DOME_AND_GROWTH[0]["chapter"] = "Iron Dome and growth"
ACT4_EMBASSY_AND_ABRAHAM[0]["chapter"] = "The Abraham Accords"
PLAY = ACT1_SECOND_INTIFADA + ACT2_GAZA_AND_LEBANON + ACT3_IRON_DOME_AND_GROWTH + ACT4_EMBASSY_AND_ABRAHAM + END

DIGITS = [
    ("September two thousand", "September 2000"),
    ("nineteen forty eight", "1948"),
    ("two thousand twenty", "2020"),
    ("one hundred suicide bombings", "100 suicide bombings"),
    ("March two thousand two", "March 2002"),
    ("two thousand five", "2005"),
    ("one thousand Israelis", "1,000 Israelis"),
    ("three thousand Palestinians", "3,000 Palestinians"),
    ("twenty one Israeli settlements", "21 Israeli settlements"),
    ("four settlements", "4 settlements"),
    ("July two thousand six", "July 2006"),
    ("eight Israeli soldiers", "8 Israeli soldiers"),
    ("thirty four day", "34-day"),
    ("four thousand rockets", "4,000 rockets"),
    ("one hundred and sixty Israelis", "160 Israelis"),
    ("seventeen years", "17 years"),
    ("two thousand six", "2006"),
    ("June two thousand seven", "June 2007"),
    ("two thousand eleven", "2011"),
    ("two thousand eight", "2008"),
    ("two thousand twelve", "2012"),
    ("fifty day", "50-day"),
    ("two thousand fourteen", "2014"),
    ("nine million", "9 million"),
    ("two million", "2 million"),
    ("May two thousand eighteen", "May 2018"),
    ("two thousand", "2000"),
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
assert PLAY[-1]["steps"][-1]["text"].endswith("That is where our next chapter begins.")

speech, clean = N1000.speech, N1000.clean

import quick as _quick
def _k(txt):
    i = next(i for i, b in enumerate(PLAY) if b["steps"][-1]["text"].startswith(txt))
    return "pl%02d" % i

QUICK_KEYS = [_k(t) for t in [
    "In late September two thousand",
    "Israel launches Operation Defensive Shield",
    "In August two thousand five",
    "A year later, in July two thousand six",
    "Meanwhile in Gaza, Hamas wins",
    "In two thousand eleven, Israel deploys Iron Dome",
    "Even so, major wars erupt",
    "Away from the front lines, Israel's economy surges",
    "Then in September two thousand twenty",
    "Yet across the fence in Gaza",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 27 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Seven, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
