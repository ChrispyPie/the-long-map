"""Narration for the 1973 stop of the Story of the Jews ("Chapter 25", Yom Kippur and Peace with Egypt):
6 October 1973 surprise attack on Sinai (Bar-Lev Line) and the Golan Heights (Valley of Tears), US airlift,
Israeli counterattack across the Suez Canal (Chinese Farm), Agranat Commission and political earthquake,
Entebbe raid (1976), Anwar Sadat's historic visit to Jerusalem (Nov 1977), Camp David Accords (1978), and
the Egypt–Israel Peace Treaty (1979) (next chapter: 1982, Lebanon, Aliyah Waves, and Oslo).
"""
import re
import narration_jews_1000 as N1000, narration_jews_1665 as N1665
try:
    import narration_jews_1967 as N1967
    _BASE_P = N1967.P
except ImportError:
    import narration_jews_1939 as N1939
    _BASE_P = dict(N1939.P, **{
        "jerusalem": [35.235, 31.777], "telaviv": [34.78, 32.08], "haifa": [34.99, 32.82],
        "gaza": [34.47, 31.50], "suez": [32.55, 29.97], "golan": [35.75, 33.00],
        "kinneret": [35.58, 32.82], "sharm": [34.33, 27.91], "cairo": [31.24, 30.04],
        "damascus": [36.29, 33.51], "amman": [35.93, 31.95], "beirut": [35.50, 33.89],
        "baghdad": [44.37, 33.31], "eilat": [34.95, 29.56],
    })
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(_BASE_P, **{
    "entebbe": [32.44, 0.04],
    "campdavid": [-77.46, 39.65],
    "washington": [-77.04, 38.90],
    "yamit": [34.17, 31.28],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; LAND = [35.10, 31.80]
SINAI = [33.50, 29.80]; GOLAN = [35.75, 33.00]; REGION = [35.0, 30.5]

OPENER = [
    B("The Long Map. The Story of the Jews. Yom Kippur and Peace with Egypt.", F,
      vis=[yr(1973), fo(LAND, 5, ["jerusalem", "suez", "golan"])], amb="desert", note="Title card."),
    B("It is Saturday the sixth of October nineteen seventy three, Yom Kippur, the Day of Atonement. Streets across Israel are silent, and synagogues are full.", A, ["rabinovich2004", "yomkippur"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem"])]),
    B("At two in the afternoon, air raid sirens shatter the quiet. Egypt and Syria have launched a massive surprise attack on two fronts.", A, ["rabinovich2004", "yomkippur"],
      vis=[fo(REGION, 4, ["suez", "golan", "cairo", "damascus"])],
      claims=[["Coordinated Egyptian–Syrian surprise offensive at 14:00 on 6 October 1973.", A, ["rabinovich2004", "yomkippur"]]]),
    B("Our last chapter ended in nineteen seventy, with Israel confident behind the Suez Canal and the Golan Heights after the Six Day War.", F,
      vis=[fo(SINAI, 5, ["suez", "golan"])]),
    B("For three terrifying days, Israel's thin front lines nearly break. Only desperate counterattacks turn the tide and carry Israeli troops across the Suez Canal.", A, ["rabinovich2004", "chinesefarm"],
      vis=[fo(SINAI, 5, ["suez", "cairo"])],
      claims=[["Initial Arab breakthroughs and Israeli counter-offensive across the Suez Canal.", A, ["rabinovich2004", "chinesefarm"]]]),
    B("The trauma shakes Israeli politics to its core, yet it also breaks the diplomatic freeze with the Arab world's most powerful nation.", A, ["agranat", "shlaim2000"],
      vis=[fo(JER, 7, ["jerusalem", "cairo"])]),
    B("Within six years, Egyptian president Anwar Sadat will stand in Jerusalem, and Israel and Egypt will sign the first Arab Israeli peace treaty.", A, ["sadat1977", "campdavid1978", "peacetreaty1979"],
      vis=[yr(1979), fo(REGION, 4, ["jerusalem", "cairo", "suez"])],
      claims=[["Sadat's 1977 Jerusalem visit, 1978 Camp David Accords, and 1979 Peace Treaty.", A, ["campdavid1978", "peacetreaty1979"]]]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["jerusalem", "suez", "golan"])]),
]
INTRO_BEATS = OPENER
INTRO_BEATS[0]["chapter"] = "Yom Kippur and Peace with Egypt"

ACT1_SURPRISE_ATTACK = [
    B("Since nineteen sixty seven, Israeli intelligence has trusted a doctrine called the Concept: Egypt will not dare attack until it can match Israel's air force.", A, ["rabinovich2004", "agranat"],
      vis=[yr(1973), fo(SINAI, 5, ["suez", "cairo"])],
      claims=[["Israeli intelligence doctrine ('the Concept') misread Egyptian war preparations.", A, ["rabinovich2004", "agranat"]]]),
    B("Egyptian president Anwar Sadat, who succeeded Nasser in nineteen seventy, aims not to conquer Israel, but to cross the canal, shatter the stalemate, and force diplomacy.", A, ["rabinovich2004", "shlaim2000"],
      vis=[fo(SINAI, 5, ["cairo", "suez"])],
      claims=[["Sadat's limited-war strategy to break the post-1967 diplomatic freeze.", A, ["rabinovich2004", "shlaim2000"]]]),
    B("At two o'clock on Yom Kippur, Egyptian engineers blast holes in Israel's sand ramparts along the Bar Lev Line with high pressure water cannons and ferry eighty thousand troops across the Suez Canal.", A, ["barlev", "rabinovich2004"],
      vis=[fo(SINAI, 6, ["suez"])],
      claims=[["Operation Badr: Egyptian canal crossing and breaching of the Bar-Lev Line, 6 October 1973.", A, ["barlev", "rabinovich2004"]]]),
    B("New Soviet surface to air missiles and handheld anti tank rockets decimate Israel's first wave of jets and tanks.", A, ["rabinovich2004", "yomkippur"],
      vis=[fo(SINAI, 5, ["suez"])],
      claims=[["Heavy early IDF aircraft and tank losses to Soviet SAM and Sagger missiles.", A, ["rabinovich2004"]]]),
    B("At the same hour in the north, roughly fourteen hundred Syrian tanks roar onto the Golan Heights against fewer than two hundred Israeli tanks.", A, ["valleyoftears", "rabinovich2004"],
      vis=[fo(GOLAN, 6, ["golan", "kinneret", "damascus"])],
      claims=[["Syrian armoured assault on the Golan Heights, 6 October 1973.", A, ["valleyoftears", "rabinovich2004"]]]),
    B("In the northern Golan, Israel's Seventh Armoured Brigade holds a narrow ridge later called the Valley of Tears, fighting for four days until down to their last handful of tanks and shells.", A, ["valleyoftears", "rabinovich2004"],
      vis=[fo(GOLAN, 7, ["golan", "kinneret"])],
      claims=[["Battle of the Valley of Tears, 6–9 October 1973.", A, ["valleyoftears"]]]),
]

ACT2_COUNTERATTACK = [
    B("As reserves rush straight from synagogues to the fronts, the United States launches Operation Nickel Grass, a massive airlift of tanks, missiles, and ammunition to replenish Israel.", A, ["rabinovich2004", "yomkippur"],
      vis=[fo(LAND, 5, ["telaviv", "beersheba"])],
      claims=[["US Operation Nickel Grass airlift beginning 14 October 1973.", A, ["rabinovich2004"]]]),
    B("By the tenth of October, Israeli forces push the Syrians back off the Golan and advance within forty kilometres of Damascus.", A, ["rabinovich2004", "yomkippur"],
      vis=[fo(GOLAN, 6, ["golan", "damascus"])],
      claims=[["Israeli counter-offensive on the Golan Heights, 10–14 October 1973.", A, ["rabinovich2004"]]]),
    B("In Sinai, after Egypt launches a major tank offensive on the fourteenth of October and loses hundreds of vehicles, General Ariel Sharon's division strikes toward the canal.", A, ["chinesefarm", "rabinovich2004"],
      vis=[fo(SINAI, 6, ["suez"])],
      claims=[["14 October Sinai tank battle and Israeli counterattack toward the Suez Canal.", A, ["chinesefarm", "rabinovich2004"]]]),
    B("After ferocious night fighting at the Chinese Farm, Israeli troops cross to the African side of the Suez Canal, destroy Egyptian missile batteries, and cut off Egypt's Third Army.", A, ["chinesefarm", "rabinovich2004"],
      vis=[fo(SINAI, 6, ["suez", "cairo"])],
      claims=[["Battle of the Chinese Farm and IDF crossing of the Suez Canal, 15–24 October 1973.", A, ["chinesefarm", "rabinovich2004"]]]),
    B("With the United States and the Soviet Union threatening superpower confrontation, a United Nations ceasefire halts the fighting on the twenty fifth of October.", A, ["yomkippur", "shlaim2000"],
      vis=[fo(SINAI, 5, ["suez", "cairo", "jerusalem"])],
      claims=[["Superpower nuclear alert and UN ceasefire, 24–25 October 1973.", A, ["yomkippur", "shlaim2000"]]]),
]

ACT3_SHOCK_AND_ENTEBBE = [
    B("Israel wins on the battlefield, yet the country is stunned. Over two thousand six hundred Israeli soldiers are dead, along with an estimated eight thousand to fifteen thousand Egyptian and Syrian troops.", D, ["rabinovich2004", "yomkippur"],
      vis=[fo(LAND, 5, ["jerusalem", "telaviv"])],
      claims=[["~2,656 Israeli deaths; Arab military deaths estimated at 8,000–15,000.", D, ["rabinovich2004", "yomkippur"]]]),
    B("The Agranat Commission investigates the intelligence failure and faults top generals. Public grief and protests force Prime Minister Golda Meir to resign in nineteen seventy four.", A, ["agranat", "shapira2012"],
      vis=[yr(1974), fo(JER, 7, ["jerusalem"])],
      claims=[["Agranat Commission interim report and Golda Meir's resignation, April 1974.", A, ["agranat"]]]),
    B("Yitzhak Rabin becomes prime minister, and in nineteen seventy seven voters elect Menachem Begin's Likud party, ending twenty nine years of uninterrupted Labor rule.", A, ["shapira2012", "shlaim2000"],
      vis=[yr(1977), fo(JER, 7, ["jerusalem", "telaviv"])],
      claims=[["1977 Israeli election ('HaMahapakh') bringing Menachem Begin's Likud to power.", A, ["shapira2012"]]]),
    B("A year earlier, in July nineteen seventy six, Palestinian and German hijackers seize an Air France jet and divert it to Entebbe in Uganda, separating Jewish and Israeli passengers from the rest.", A, ["entebbe"],
      vis=[yr(1976), fo([33.0, 15.0], 3, ["entebbe", "telaviv"])],
      claims=[["Hijacking of Air France Flight 139 to Entebbe, June–July 1976.", A, ["entebbe"]]]),
    B("In Operation Thunderbolt, Israeli commandos fly four thousand kilometres at low altitude, storm the terminal in ninety minutes, and rescue one hundred and two hostages. Their commander, Yonatan Netanyahu, is killed.", A, ["entebbe"],
      vis=[fo([33.0, 15.0], 3, ["entebbe", "telaviv"]), {"type": "migration", "label": "Operation Thunderbolt air raid (1976)", "mode": "air", "cert": A, "path": [P["telaviv"], P["entebbe"]]}],
      claims=[["Entebbe rescue raid on 4 July 1976; 102 hostages freed, Yonatan Netanyahu killed.", A, ["entebbe"]]]),
]

ACT4_PEACE_WITH_EGYPT = [
    B("Imagine the tarmac of Ben Gurion Airport on the night of Saturday the nineteenth of November nineteen seventy seven, as an Egyptian government plane taxis to a stop.", S,
      vis=[yr(1977), fo(TEL, 7, ["telaviv", "jerusalem"])]),
    B("Defying Arab boycotts, President Anwar Sadat flies to Israel and tells the Knesset in Jerusalem: we welcome you to live among us in peace and security.", A, ["sadat1977", "shlaim2000"],
      vis=[fo(JER, 8, ["jerusalem", "cairo"]), {"type": "migration", "label": "Sadat flies to Israel (1977)", "mode": "air", "cert": A, "path": [P["cairo"], P["telaviv"]]}],
      claims=[["Anwar Sadat's historic visit and Knesset address, 19–20 November 1977.", A, ["sadat1977", "shlaim2000"]]]),
    B("In September nineteen seventy eight, United States President Jimmy Carter hosts Begin and Sadat at Camp David for thirteen days of exhausting negotiations.", A, ["campdavid1978", "shlaim2000"],
      vis=[yr(1978), fo(REGION, 4, ["jerusalem", "cairo", "suez"])],
      claims=[["Camp David Accords signed 17 September 1978.", A, ["campdavid1978"]]]),
    B("They sign the Camp David Accords, pairing a framework for peace between Israel and Egypt with a promise of autonomy negotiations for Palestinians in the West Bank and Gaza.", A, ["campdavid1978"],
      vis=[fo(LAND, 5, ["jerusalem", "gaza", "suez"])],
      claims=[["Two frameworks of the 1978 Camp David Accords.", A, ["campdavid1978"]]]),
    B("On the twenty sixth of March nineteen seventy nine, Begin, Sadat, and Carter clasp hands on the White House lawn to sign the Egypt Israel Peace Treaty.", A, ["peacetreaty1979"],
      vis=[yr(1979), fo(REGION, 4, ["cairo", "jerusalem", "suez"])],
      claims=[["Egypt–Israel Peace Treaty signed in Washington on 26 March 1979.", A, ["peacetreaty1979"]]]),
    B("Israel agrees to return every inch of the Sinai Peninsula, uprooting its own settlements like Yamit, in exchange for full diplomatic recognition, open shipping, and peace.", A, ["peacetreaty1979", "shlaim2000"],
      vis=[fo(SINAI, 5, ["yamit", "suez", "sharm", "eilat"])],
      claims=[["Full Israeli withdrawal from Sinai completed in 1982 in exchange for peace and recognition.", A, ["peacetreaty1979"]]]),
    B("Arab states expel Egypt from the Arab League, and Islamist extremists assassinate Sadat in nineteen eighty one, yet the peace treaty endures.", A, ["sadat1977", "peacetreaty1979"],
      vis=[fo(SINAI, 5, ["cairo", "jerusalem"])],
      claims=[["Arab League suspension of Egypt and assassination of Sadat on 6 October 1981.", A, ["sadat1977", "peacetreaty1979"]]]),
]

END = [
    B("For the first time since nineteen forty eight, Israel's southern border is at peace, proving that land for peace can work when leaders take historic risks.", A, ["peacetreaty1979", "shapira2012"],
      vis=[fo(SINAI, 5, ["suez", "sharm", "jerusalem"])]),
    B("Yet to the north in Lebanon, and in the West Bank and Gaza, new storms are gathering, even as a million Jews from the Soviet Union and Ethiopia prepare to come home. That is where our next chapter begins.", A, ["shapira2012", "shlaim2000"],
      vis=[yr(1982), fo(LAND, 5, ["beirut", "jerusalem", "gaza"])],
      claims=[["Lebanon, Soviet and Ethiopian aliyah, the First Intifada, and Oslo are the subject of the next chapter.", A, ["shapira2012"]]]),
]

PLAY = ACT1_SURPRISE_ATTACK + ACT2_COUNTERATTACK + ACT3_SHOCK_AND_ENTEBBE + ACT4_PEACE_WITH_EGYPT + END
PLAY[0]["chapter"] = "The surprise attack"

DIGITS = [
    ("sixth of October nineteen seventy three", "6 October 1973"),
    ("two in the afternoon", "2:00 PM"),
    ("nineteen seventy", "1970"),
    ("six years", "6 years"),
    ("nineteen sixty seven", "1967"),
    ("two o'clock", "2:00 PM"),
    ("eighty thousand troops", "80,000 troops"),
    ("fourteen hundred Syrian tanks", "1,400 Syrian tanks"),
    ("two hundred Israeli tanks", "200 Israeli tanks"),
    ("Seventh Armoured Brigade", "7th Armoured Brigade"),
    ("four days", "4 days"),
    ("tenth of October", "10 October"),
    ("forty kilometres", "40 kilometres"),
    ("fourteenth of October", "14 October"),
    ("twenty fifth of October", "25 October"),
    ("two thousand six hundred", "2,600"),
    ("eight thousand to fifteen thousand", "8,000 to 15,000"),
    ("nineteen seventy four", "1974"),
    ("nineteen seventy seven", "1977"),
    ("twenty nine years", "29 years"),
    ("July nineteen seventy six", "July 1976"),
    ("four thousand kilometres", "4,000 kilometres"),
    ("ninety minutes", "90 minutes"),
    ("one hundred and two hostages", "102 hostages"),
    ("nineteenth of November", "19 November"),
    ("September nineteen seventy eight", "September 1978"),
    ("thirteen days", "13 days"),
    ("twenty sixth of March nineteen seventy nine", "26 March 1979"),
    ("nineteen eighty one", "1981"),
    ("nineteen forty eight", "1948"),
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
    "At two o'clock on Yom Kippur",
    "In the northern Golan",
    "After ferocious night fighting",
    "Israel wins on the battlefield",
    "The Agranat Commission investigates",
    "In Operation Thunderbolt",
    "Defying Arab boycotts",
    "In September nineteen seventy eight",
    "On the twenty sixth of March",
    "Yet to the north in Lebanon",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 25 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Five, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
