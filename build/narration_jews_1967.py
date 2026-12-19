"""Narration for the 1967 stop of the Story of the Jews ("Chapter 24", The Six-Day War):
Syrian border clashes, Soviet false intelligence warning, Nasser expelling UNEF and closing the Straits of Tiran,
the waiting weeks, Operation Focus (5 June), Sinai, Jerusalem and the Western Wall (7 June), the Golan Heights
(9–10 June), UN Resolution 242, the Khartoum Three Nos, and the War of Attrition (next chapter: 1973, Yom Kippur
and Peace with Egypt).
"""
import re
import narration_jews_1000 as N1000, narration_jews_1950 as N1950, narration_jews_1665 as N1665
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1950.P, **{
    "golan": [35.75, 33.00],
    "gaza": [34.47, 31.50],
    "khartoum": [32.56, 15.50],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; LAND = [35.10, 31.80]
SINAI = [33.50, 29.80]; GOLAN = [35.70, 33.00]; REGION = [35.0, 30.5]

OPENER = [
    B("The Long Map. The Story of the Jews. The Six Day War.", F,
      vis=[yr(1967), fo(JER, 7, ["jerusalem"])], amb="desert", note="Title card."),
    B("It is May nineteen sixty seven. Across Israel, citizens dig trenches in city parks and fill sandbags, fearing a war of annihilation.", A, ["oren2002", "segev2007"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "haifa"])],
      claims=[["Israeli public mobilisation and fear during the May 1967 waiting period.", A, ["oren2002", "segev2007"]]]),
    B("Egypt has expelled United Nations peacekeepers from Sinai, massed its army on the southern border, and closed the Straits of Tiran to Israeli ships.", A, ["oren2002", "unef1967", "tiran1967"],
      vis=[fo(SINAI, 5, ["cairo", "suez", "sharm", "eilat"])],
      claims=[["Egyptian troop buildup, UNEF withdrawal, and closure of the Straits of Tiran, May 1967.", A, ["oren2002", "tiran1967"]]]),
    B("Our last chapter ended in nineteen sixty six, with Israel thriving at home but locked in growing clashes with Syria over the Jordan River.", F,
      vis=[fo(GOLAN, 6, ["kinneret", "golan", "damascus"])]),
    B("In six extraordinary days in June, Israel defeats the armies of Egypt, Jordan, and Syria, capturing Sinai, Gaza, the West Bank, East Jerusalem, and the Golan Heights.", A, ["oren2002", "sixday"],
      vis=[fo(REGION, 4, ["suez", "sharm", "jerusalem", "golan"])],
      claims=[["Territories captured by Israel between 5 and 10 June 1967.", A, ["oren2002", "sixday"]]]),
    B("For the first time in nineteen years, Jews return to pray at the Western Wall in Jerusalem's Old City.", A, ["westernwall1967", "oren2002"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Israeli paratroopers reached the Western Wall on 7 June 1967.", A, ["westernwall1967"]]]),
    B("Yet the victory also brings a million Palestinians under Israeli military rule, setting the stage for decades of conflict and diplomacy.", A, ["oren2002", "segev2007"],
      vis=[fo(LAND, 5, ["jerusalem", "gaza", "hebron"])],
      claims=[["Approximately one million Palestinians in the West Bank and Gaza came under Israeli military rule.", A, ["oren2002"]]]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["jerusalem", "telaviv"])]),
]
INTRO_BEATS = OPENER
INTRO_BEATS[0]["chapter"] = '1967 · The Six-Day War'

ACT1_BUILDUP = [
    B("Through the spring of nineteen sixty seven, Syrian artillery on the Golan Heights shells Israeli kibbutzim in the valley below. In April, Israeli jets shoot down six Syrian fighters near Damascus.", A, ["oren2002", "sixday"],
      vis=[yr(1967), fo(GOLAN, 6, ["kinneret", "golan", "damascus"])],
      claims=[["Israeli–Syrian border clashes and the 7 April 1967 air battle.", A, ["oren2002"]]]),
    B("In mid May, the Soviet Union passes Cairo an intelligence report claiming Israel has massed ten or more brigades to invade Syria. United Nations observers find the report is false.", A, ["oren2002", "shlaim2000"],
      vis=[fo(REGION, 4, ["cairo", "damascus", "jerusalem"])],
      claims=[["False Soviet intelligence report of May 1967 warning Egypt of an imminent Israeli attack on Syria.", A, ["oren2002", "shlaim2000"]]]),
    B("Whether fearing for Syria or seizing a moment of prestige, Egyptian president Nasser orders his army into Sinai and demands the withdrawal of the United Nations Emergency Force.", A, ["oren2002", "unef1967"],
      vis=[fo(SINAI, 5, ["cairo", "suez", "sharm"])],
      claims=[["Egyptian deployment in Sinai and UNEF withdrawal, May 1967.", A, ["oren2002", "unef1967"]]]),
    B("On the twenty second of May, Nasser closes the Straits of Tiran to Israeli shipping, cutting off the port of Eilat. Israel had warned since nineteen fifty seven that a blockade would mean war.", A, ["tiran1967", "oren2002"],
      vis=[fo(SINAI, 5, ["sharm", "eilat"])],
      claims=[["Closure of the Straits of Tiran on 22 May 1967.", A, ["tiran1967", "oren2002"]]]),
    B("On the thirtieth of May, King Hussein of Jordan flies to Cairo and signs a defence pact with Nasser, placing Jordanian troops under Egyptian command. Iraqi forces move west toward Jordan.", A, ["oren2002", "shlaim2000"],
      vis=[fo(REGION, 4, ["cairo", "amman", "baghdad", "jerusalem"])],
      claims=[["Egyptian–Jordanian defence pact of 30 May 1967.", A, ["oren2002"]]]),
    B("For three agonising weeks, Israel calls up its reserves and forms a national unity government, naming Moshe Dayan defence minister. Diplomacy stalls, and Israel decides to strike first.", A, ["oren2002", "segev2007"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem"])],
      claims=[["The May 1967 waiting period, national unity government, and cabinet decision to launch a pre-emptive strike.", A, ["oren2002", "segev2007"]]]),
]

ACT2_AIR_AND_SINAI = [
    B("At seven forty five on the morning of Monday the fifth of June, almost the entire Israeli Air Force flies out low over the Mediterranean to evade radar, then turns south toward Egypt.", A, ["opfocus", "oren2002"],
      vis=[fo(SINAI, 5, ["telaviv", "cairo", "suez"])],
      claims=[["Operation Focus pre-emptive air strike launched at 07:45 on 5 June 1967.", A, ["opfocus", "oren2002"]]]),
    B("In Operation Focus, Israeli pilots catch Egyptian warplanes parked wing to wing on their runways. Within three hours, more than three hundred Egyptian aircraft are destroyed.", A, ["opfocus", "oren2002"],
      vis=[fo(SINAI, 5, ["cairo", "suez"]), {"type": "battle", "at": P["cairo"], "label": "Operation Focus", "cert": A, "arrows": [{"path": [P["telaviv"], P["cairo"]], "side": "egypt", "label": "Operation Focus (5 June 1967)", "cert": A, "mode": "air"}]}],
      claims=[["Destruction of over 300 Egyptian aircraft in the opening hours of 5 June.", A, ["opfocus"]]]),
    B("When Syria and Jordan open fire later that morning, Israeli jets turn east and north, wiping out their air forces too. Israel wins total command of the skies on day one.", A, ["opfocus", "oren2002"],
      vis=[fo(REGION, 4, ["amman", "damascus", "jerusalem"])],
      claims=[["Destruction of Jordanian and Syrian air forces on 5 June 1967.", A, ["opfocus", "oren2002"]]]),
    B("On the ground, three Israeli armoured divisions smash through Egyptian defences in Gaza and northern Sinai, racing across the desert passes.", A, ["oren2002", "sixday"],
      vis=[fo(SINAI, 5, ["gaza", "beersheba", "suez"])],
      claims=[["IDF armoured breakthrough across Gaza and Sinai, 5–8 June 1967.", A, ["oren2002"]]]),
    B("Caught without air cover, Egypt's retreat turns into a rout at the Mitla Pass. By the eighth of June, Israeli tanks stand on the east bank of the Suez Canal and at Sharm el Sheikh.", A, ["oren2002", "sixday"],
      vis=[fo(SINAI, 5, ["suez", "sharm", "eilat"])],
      claims=[["IDF reached the Suez Canal and Sharm el-Sheikh by 8 June 1967.", A, ["oren2002"]]]),
]

ACT3_JERUSALEM_AND_GOLAN = [
    B("On the morning of the fifth of June, Israel sends an urgent message through the United Nations to King Hussein: stay out of the war, and Israel will not attack Jordan.", A, ["oren2002", "shlaim2000"],
      vis=[fo(LAND, 5, ["jerusalem", "amman"])],
      claims=[["Israeli message via UN General Odd Bull urging Jordan not to enter the war.", A, ["oren2002", "shlaim2000"]]]),
    B("Bound by his pact with Egypt and misled by Cairo's early claims of victory, Hussein orders Jordanian artillery to shell West Jerusalem and Tel Aviv's outskirts.", A, ["oren2002", "shlaim2000"],
      vis=[fo(JER, 7, ["jerusalem", "amman"])],
      claims=[["Jordanian shelling of West Jerusalem on 5 June 1967.", A, ["oren2002"]]]),
    B("Israeli paratroopers counterattack in Jerusalem. On the night of the sixth of June, they fight hand to hand in narrow concrete trenches to take Ammunition Hill, at heavy cost to both sides.", A, ["ammunitionhill", "oren2002"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Battle of Ammunition Hill, 6 June 1967.", A, ["ammunitionhill", "oren2002"]]]),
    B("Imagine the morning of Wednesday the seventh of June: dust rising over the limestone walls as paratroopers sprint through Lions' Gate into the Old City.", S,
      vis=[fo(JER, 8, ["jerusalem"])]),
    B("Colonel Motta Gur radios three words that echo across Israel: the Temple Mount is in our hands. Hardened soldiers weep and touch the stones of the Western Wall.", A, ["westernwall1967", "oren2002"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Capture of the Old City and Western Wall on 7 June 1967.", A, ["westernwall1967", "oren2002"]]]),
    B("That same day, Israeli forces capture Hebron, Bethlehem, Nablus, and Jericho, reaching the Jordan River. Defence Minister Dayan leaves day to day administration of the Temple Mount under the Muslim Waqf.", A, ["oren2002", "segev2007"],
      vis=[fo(LAND, 6, ["jerusalem", "hebron"])],
      claims=[["Capture of the West Bank and Dayan's status quo arrangement on the Temple Mount.", A, ["oren2002", "segev2007"]]]),
    B("On the ninth of June, after days of Syrian shelling, Israeli troops storm the steep basalt cliffs of the Golan Heights, taking Quneitra before a ceasefire halts the fighting on the tenth of June.", A, ["golan1967", "oren2002"],
      vis=[fo(GOLAN, 6, ["kinneret", "golan", "damascus"])],
      claims=[["Capture of the Golan Heights, 9–10 June 1967, and UN ceasefire on 10 June.", A, ["golan1967", "oren2002"]]]),
]

ACT4_AFTERMATH_AND_ATTRITION = [
    B("In six days, nearly eight hundred Israelis are killed, along with an estimated fifteen thousand to twenty thousand Egyptian, Jordanian, and Syrian soldiers.", D, ["oren2002", "sixday"],
      vis=[fo(REGION, 4, ["jerusalem", "suez", "golan"])],
      claims=[["~776–800 Israeli deaths; Arab military deaths estimated at 15,000–20,000.", D, ["oren2002", "sixday"]]]),
    B("Between two hundred thousand and three hundred thousand Palestinians flee or are displaced from the West Bank to Jordan, and roughly eighty thousand to a hundred thousand Syrians leave the Golan Heights.", D, ["oren2002", "segev2007"],
      vis=[fo(LAND, 5, ["jerusalem", "amman", "golan", "damascus"])],
      claims=[["Displacement of ~200,000–300,000 Palestinians and ~80,000–100,000 Syrians in 1967.", D, ["oren2002", "segev2007"]]]),
    B("Israel extends its law over unified East and West Jerusalem, while debating what to do with the rest of the captured land: trade it for peace, or settle it for security and historic ties.", A, ["segev2007", "shapira2012"],
      vis=[fo(LAND, 5, ["jerusalem", "hebron", "gaza"])],
      claims=[["Israeli annexation/extension of jurisdiction in East Jerusalem and internal debate over the territories.", A, ["segev2007", "shapira2012"]]]),
    B("In September nineteen sixty seven, Arab leaders meet in Khartoum and issue the famous Three Nos: no peace with Israel, no recognition of Israel, and no negotiations with Israel.", A, ["khartoum1967", "shlaim2000"],
      vis=[fo([34.0, 22.0], 3, ["khartoum", "cairo", "damascus"])],
      claims=[["The Khartoum Resolution of 1 September 1967.", A, ["khartoum1967"]]]),
    B("In November, the United Nations Security Council passes Resolution Two Four Two, calling for Israeli withdrawal from territories occupied in the war in exchange for secure borders and peace.", D, ["un242", "oren2002"],
      vis=[fo(REGION, 4, ["jerusalem", "suez", "golan"])],
      claims=[["UNSC Resolution 242 (22 Nov 1967); wording of 'territories' vs 'the territories' remains disputed.", D, ["un242", "oren2002"]]]),
    B("Along the Suez Canal, Egypt soon launches the War of Attrition, three years of artillery duels, commando raids, and dogfights that kill hundreds on both sides before a nineteen seventy ceasefire.", A, ["attrition", "shlaim2000"],
      vis=[yr(1969), fo(SINAI, 5, ["suez", "cairo"])],
      claims=[["The War of Attrition along the Suez Canal, 1967–1970.", A, ["attrition"]]]),
]

END = [
    B("Israel now holds defensible lines far from its cities, and a new confidence sweeps the country, along with a dangerous belief that no Arab army can surprise it.", A, ["segev2007", "shapira2012"],
      vis=[yr(1970), fo(SINAI, 5, ["suez", "jerusalem", "golan"])]),
    B("Six years later, on the holiest day of the Jewish calendar, Egypt and Syria will shatter that certainty. That is where our next chapter begins.", A, ["shlaim2000", "shapira2012"],
      vis=[yr(1973), fo(REGION, 4, ["suez", "golan", "jerusalem"])],
      claims=[["The Yom Kippur War of October 1973 is the subject of the next chapter.", A, ["shlaim2000"]]]),
]

PLAY = ACT1_BUILDUP + ACT2_AIR_AND_SINAI + ACT3_JERUSALEM_AND_GOLAN + ACT4_AFTERMATH_AND_ATTRITION + END
PLAY[0]["chapter"] = 'The Road to War'

DIGITS = [
    ("May nineteen sixty seven", "May 1967"),
    ("nineteen sixty six", "1966"),
    ("six extraordinary days", "6 extraordinary days"),
    ("nineteen years", "19 years"),
    ("spring of nineteen sixty seven", "spring of 1967"),
    ("six Syrian fighters", "6 Syrian fighters"),
    ("ten or more brigades", "10 or more brigades"),
    ("twenty second of May", "22 May"),
    ("nineteen fifty seven", "1957"),
    ("thirtieth of May", "30 May"),
    ("three agonising weeks", "3 agonising weeks"),
    ("seven forty five", "7:45"),
    ("fifth of June", "5 June"),
    ("three hours", "3 hours"),
    ("three hundred Egyptian aircraft", "300 Egyptian aircraft"),
    ("eighth of June", "8 June"),
    ("sixth of June", "6 June"),
    ("seventh of June", "7 June"),
    ("ninth of June", "9 June"),
    ("tenth of June", "10 June"),
    ("eight hundred Israelis", "800 Israelis"),
    ("fifteen thousand to twenty thousand", "15,000 to 20,000"),
    ("two hundred thousand and three hundred thousand", "200,000 and 300,000"),
    ("eighty thousand to a hundred thousand", "80,000 to 100,000"),
    ("September nineteen sixty seven", "September 1967"),
    ("Resolution Two Four Two", "Resolution 242"),
    ("nineteen seventy", "1970"),
    ("Six years later", "6 years later"),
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
    "In mid May, the Soviet Union",
    "On the twenty second of May",
    "In Operation Focus",
    "Caught without air cover",
    "Israeli paratroopers counterattack",
    "Colonel Motta Gur radios",
    "On the ninth of June",
    "In September nineteen sixty seven",
    "In November, the United Nations",
    "Six years later",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 24 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Four, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
