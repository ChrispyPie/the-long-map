"""Narration for the 1948 stop of the Story of the Jews ("Chapter 22", Independence and War):
UN Partition Plan (Resolution 181, Nov 1947), civil war phase, 14 May 1948 Declaration of Independence,
invasion by neighbouring Arab armies, Jerusalem corridor & Burma Road, Kfar Etzion, Altalena, Negev & Galilee,
1949 Armistice Agreements, Palestinian displacement (causes disputed), and the beginning of the Jewish exodus
from Arab lands (next chapter: 1950, Mass Aliyah and Building a State).
"""
import re
import narration_jews_1000 as N1000, narration_jews_1917 as N1917, narration_jews_1665 as N1665
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1917.P, **{
    "latrun": [34.98, 31.84],
    "kfaretzion": [35.12, 31.65],
    "beersheba": [34.79, 31.25],
    "eilat": [34.95, 29.56],
    "rhodes": [28.22, 36.44],
    "rabbah": [35.93, 31.95],
    "cairo": [31.24, 30.04],
    "damascus": [36.29, 33.51],
    "beirut": [35.50, 33.89],
    "baghdad": [44.37, 33.31],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; COAST = [34.85, 32.05]; LAND = [35.05, 31.65]
NEGEV = [34.90, 30.70]; GALILEE = [35.40, 32.85]; REGION = [35.5, 31.5]

OPENER = [
    B("The Long Map. The Story of the Jews. Independence and War.", F,
      vis=[yr(1948), fo(TEL, 6, ["telaviv", "jerusalem"])], amb="desert", note="Title card."),
    B("It is May nineteen forty eight. After two thousand years without a state of their own, Jews in Tel Aviv proclaim the State of Israel.", A, ["decl1948", "morris2008"],
      vis=[fo(TEL, 7, ["telaviv"])],
      claims=[["The Declaration of Independence, 14 May 1948.", A, ["decl1948"]]]),
    B("Within hours, armies from five Arab states cross the borders of the former British mandate.", A, ["morris2008", "shlaim2000"],
      vis=[fo(REGION, 4, ["cairo", "rabbah", "damascus", "beirut", "jerusalem"])],
      claims=[["Invasion by Egypt, Transjordan, Syria, Lebanon and Iraq, May 1948.", A, ["morris2008", "shlaim2000"]]]),
    B("Our last chapter ended in nineteen forty five, with six million European Jews murdered in the Holocaust and survivors desperate for a home.", F,
      vis=[fo(LAND, 5, ["haifa", "telaviv", "jerusalem"])]),
    B("In nineteen forty seven, exhausted by war and unrest, Britain hands the question of Palestine to the new United Nations.", A, ["un181", "morris2008"],
      vis=[yr(1947), fo(LAND, 5, ["jerusalem", "haifa"])],
      claims=[["Britain referred the Palestine mandate to the United Nations in 1947.", A, ["un181", "morris2008"]]]),
    B("The United Nations votes to divide the land into a Jewish state and an Arab state. Jewish leaders accept the plan; Arab leaders reject it.", A, ["un181", "morris2008", "khalidi1997"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "haifa"])],
      claims=[["UN General Assembly Resolution 181, 29 November 1947.", A, ["un181"]]]),
    B("What follows is a bitter war of survival that creates a new state, redraws the map, and leaves hundreds of thousands of refugees on both sides.", A, ["morris2008", "stillman1991"],
      vis=[fo(REGION, 4, ["jerusalem", "telaviv", "beersheba", "rhodes"])]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["telaviv", "jerusalem"])]),
]
INTRO_BEATS = OPENER

ACT1_UN_AND_CIVIL_WAR = [
    B("On the twenty ninth of November nineteen forty seven, the United Nations General Assembly passes Resolution One Eighty One by thirty three votes to thirteen.", A, ["un181"],
      vis=[yr(1947), fo(LAND, 5, ["telaviv", "jerusalem", "haifa"])],
      claims=[["UN Resolution 181 passed 33 to 13 with 10 abstentions.", A, ["un181"]]]),
    B("The plan divides Palestine into two states, with Jerusalem placed under international administration. In Tel Aviv, Jews dance in the streets through the night.", A, ["un181", "morris2008", "shapira2012"],
      vis=[fo(TEL, 7, ["telaviv", "jerusalem"])],
      claims=[["Partition boundaries and international zone for Jerusalem.", A, ["un181"]]]),
    B("Arab leaders in Palestine and neighbouring states reject partition as unjust, arguing that the Arab majority is asked to give up more than half the land.", A, ["morris2008", "khalidi1997"],
      vis=[fo(LAND, 5, ["jerusalem", "joppa", "haifa"])],
      claims=[["Arab rejection of the UN partition plan.", A, ["morris2008", "khalidi1997"]]]),
    B("The very next morning, gunfire breaks out. For five months, while British troops prepare to leave, Jewish and Arab militias fight a brutal civil war.", A, ["morris2008", "civil1947"],
      vis=[fo(LAND, 5, ["jerusalem", "telaviv", "haifa"])],
      claims=[["The 1947–1948 civil war phase in Mandatory Palestine.", A, ["morris2008", "civil1947"]]]),
    B("Arab irregulars cut the steep mountain road to Jerusalem. A hundred thousand Jewish residents in the city face hunger and dwindling water.", A, ["morris2008", "burmaroad"],
      vis=[yr(1948), fo(JER, 7, ["jerusalem", "latrun"])],
      claims=[["Siege of Jewish Jerusalem and convoy battles in spring 1948.", A, ["morris2008"]]]),
    B("Armoured trucks try to force convoys up the gorge past Bab el Wad. Burned out chassis line the roadside as volunteers fight to keep the city alive.", A, ["morris2008", "shapira2012"],
      vis=[fo(JER, 7, ["latrun", "jerusalem"])]),
    B("In April, the Jewish Haganah launches Plan Dalet to secure roads and borders before the British depart. Fighting spreads to Haifa, Jaffa, and Tiberias.", A, ["morris2008", "shlaim2000"],
      vis=[fo(LAND, 5, ["haifa", "joppa", "telaviv"])],
      claims=[["Plan Dalet and the April 1948 Haganah offensives.", A, ["morris2008"]]]),
    B("At Deir Yassin near Jerusalem, fighters from the Irgun and Lehi kill more than a hundred Arab villagers, an atrocity condemned by the Jewish Agency.", A, ["morris2008", "shapira2012"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Deir Yassin massacre, 9 April 1948.", A, ["morris2008"]]]),
    B("Four days later, Arab fighters ambush a medical convoy heading to Hadassah Hospital on Mount Scopus, killing seventy eight doctors, nurses, and staff.", A, ["morris2008"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Hadassah medical convoy massacre, 13 April 1948.", A, ["morris2008"]]]),
    B("On the thirteenth of May, the isolated Jewish kibbutz of Kfar Etzion south of Jerusalem falls to Arab Legion forces and local irregulars; most of its defenders are killed after surrendering.", A, ["morris2008", "kfaretzion"],
      vis=[fo(JER, 7, ["kfaretzion", "hebron", "jerusalem"])],
      claims=[["Fall of Kfar Etzion and massacre of defenders, 13 May 1948.", A, ["morris2008", "kfaretzion"]]]),
]

ACT2_DECLARATION_AND_INVASION = [
    B("Imagine the small hall of the Tel Aviv Museum on the afternoon of Friday the fourteenth of May, crowded under a portrait of Theodor Herzl.", S,
      vis=[fo(TEL, 8, ["telaviv"])]),
    B("Hours before the British mandate expires at midnight, David Ben Gurion stands and reads the Declaration of the Establishment of the State of Israel.", A, ["decl1948", "shapira2012"],
      vis=[fo(TEL, 8, ["telaviv", "israel"])],
      claims=[["Ben-Gurion read the Declaration of Independence on 14 May 1948.", A, ["decl1948"]]]),
    B("The text anchors the new state in Jewish history and the UN vote, promises equal rights to all citizens, and extends a hand of peace to neighbouring nations.", A, ["decl1948"],
      vis=[fo(TEL, 7, ["telaviv", "jerusalem"])],
      claims=[["Text and civic commitments of the Declaration of Independence.", A, ["decl1948"]]]),
    B("Eleven minutes after midnight, the United States recognises the provisional government. Three days later, the Soviet Union follows with full recognition.", A, ["morris2008", "decl1948"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem"])],
      claims=[["US de facto recognition and Soviet de jure recognition, May 1948.", A, ["morris2008", "decl1948"]]]),
    B("At dawn on the fifteenth of May, Egyptian planes bomb Tel Aviv, and regular armies from Egypt, Transjordan, Syria, Lebanon, and Iraq enter the land.", A, ["morris2008", "shlaim2000"],
      vis=[fo(REGION, 4, ["cairo", "rabbah", "damascus", "beirut", "baghdad", "telaviv"])],
      claims=[["Five Arab states intervened militarily on 15 May 1948.", A, ["morris2008", "shlaim2000"]]]),
    B("The new Israel Defense Forces, forged from the Haganah and rival underground groups, face tanks, artillery, and aircraft with scarce rifles and almost no heavy weapons.", A, ["morris2008", "shapira2012"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "haifa"])],
      claims=[["Formation of the IDF and initial weapons imbalance in May 1948.", A, ["morris2008"]]]),
    B("In Jerusalem, Transjordan's British trained Arab Legion enters the Old City. On the twenty eighth of May, the Jewish Quarter surrenders after fierce house to house fighting.", A, ["morris2008", "shlaim2000"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Fall of the Jewish Quarter of Jerusalem's Old City, 28 May 1948.", A, ["morris2008"]]]),
    B("Its ancient synagogues are destroyed, and for the next nineteen years Jews are barred from praying at the Western Wall.", A, ["morris2008", "shapira2012"],
      vis=[fo(JER, 8, ["jerusalem"])],
      claims=[["Destruction of Old City synagogues and denial of Jewish access to the Western Wall, 1948–1967.", A, ["morris2008"]]]),
    B("To save West Jerusalem when the main road at Latrun stays blocked, Israeli engineers and labourers carve a secret dirt bypass through the rocky hills in three weeks.", A, ["morris2008", "burmaroad"],
      vis=[fo(JER, 7, ["latrun", "jerusalem"])],
      claims=[["Construction of the Burma Road to relieve West Jerusalem, May–June 1948.", A, ["morris2008", "burmaroad"]]]),
    B("They call it the Burma Road. Mules, jeeps, and trucks haul food and ammunition through the night, breaking the siege before the first United Nations truce.", A, ["morris2008", "burmaroad"],
      vis=[fo(JER, 7, ["latrun", "jerusalem"])]),
]

ACT3_TURNING_POINT = [
    B("During the June truce, Israel buys rifles, artillery, and fighter planes from Czechoslovakia, turning a desperate defence into a modern army.", A, ["morris2008", "shapira2012"],
      vis=[fo(COAST, 6, ["telaviv", "haifa"])],
      claims=[["Czechoslovak arms shipments during the first truce, June 1948.", A, ["morris2008"]]]),
    B("That same month, a crisis tests whether the new state will have one army or many. The Irgun brings an arms ship, the Altalena, to the Tel Aviv shore.", A, ["morris2008", "altalena"],
      vis=[fo(TEL, 8, ["telaviv"])],
      claims=[["The Altalena affair, June 1948.", A, ["morris2008", "altalena"]]]),
    B("Ben Gurion orders the ship shelled to enforce a single national command. Sixteen Irgun fighters and three IDF soldiers die, but a civil war among Jews is averted.", A, ["morris2008", "altalena"],
      vis=[fo(TEL, 8, ["telaviv"])],
      claims=[["Casualties and outcome of the Altalena confrontation.", A, ["morris2008", "altalena"]]]),
    B("When fighting resumes in July and October, Israeli forces push back on every front, securing the Galilee in the north and driving Egyptian armies out of the Negev.", A, ["morris2008", "shlaim2000"],
      vis=[fo(GALILEE, 6, ["haifa", "safed", "degania"])],
      claims=[["Operations Dani, Hiram and Yoav in summer–autumn 1948.", A, ["morris2008"]]]),
    B("Beersheba falls in October, and in March nineteen forty nine Israeli troops reach the Red Sea at Umm Rashrash, raising a hand drawn ink flag where Eilat stands today.", A, ["morris2008"],
      vis=[yr(1949), fo(NEGEV, 5, ["beersheba", "eilat"])],
      claims=[["Capture of Beersheba (Oct 1948) and Operation Uvda reaching Eilat (Mar 1949).", A, ["morris2008"]]]),
    B("On the Greek island of Rhodes, United Nations mediator Ralph Bunche brokers armistice agreements between Israel and Egypt, Lebanon, Jordan, and Syria.", A, ["armistice1949", "morris2008"],
      vis=[fo(REGION, 4, ["rhodes", "cairo", "rabbah", "damascus", "beirut"])],
      claims=[["The 1949 Armistice Agreements mediated by Ralph Bunche.", A, ["armistice1949"]]]),
    B("The armistice lines, drawn in green ink on the map, leave Israel with about seventy eight percent of Mandatory Palestine. Jordan annexes the West Bank and East Jerusalem, while Egypt holds Gaza.", A, ["armistice1949", "shlaim2000"],
      vis=[fo(LAND, 5, ["jerusalem", "telaviv", "beersheba", "haifa"])],
      claims=[["The 1949 Green Line, Jordanian West Bank and Egyptian Gaza.", A, ["armistice1949", "shlaim2000"]]]),
]

ACT4_HUMAN_COST_AND_REFUGEES = [
    B("The victory comes at a heavy price. About six thousand Israelis are killed, nearly one percent of the entire Jewish population of the new state.", A, ["morris2008", "shapira2012"],
      vis=[fo(LAND, 5, ["jerusalem", "telaviv", "haifa"])],
      claims=[["Approximately 6,000 Jewish/Israeli deaths in the 1948 war (~1% of the population).", A, ["morris2008"]]]),
    B("For Palestinian Arabs, the war is remembered as the Nakba, the catastrophe. Between six hundred and fifty thousand and seven hundred and fifty thousand people become refugees.", D, ["morris2008", "exodus_pal", "khalidi1997"],
      vis=[fo(LAND, 5, ["jerusalem", "joppa", "haifa", "rabbah"])],
      claims=[["Scholarly range of 650,000–750,000 Palestinian Arab refugees in 1947–1949.", D, ["morris2008", "exodus_pal"]]]),
    B("Historians still debate why so many left: most agree it was born of war, fear of fighting, economic collapse, Arab leadership flight, and direct Israeli expulsions in towns like Lydda and Ramle.", D, ["morris2008", "exodus_pal", "shlaim2000"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "haifa"])],
      claims=[["Causes of the 1948 Palestinian flight and expulsion remain debated among historians.", D, ["morris2008", "exodus_pal"]]]),
    B("Israel refuses to allow the refugees to return without peace, fearing a hostile population inside its fragile borders; most remain in camps in Jordan, Gaza, Lebanon, and Syria.", A, ["morris2008", "shlaim2000"],
      vis=[fo(REGION, 4, ["rabbah", "beirut", "damascus", "jerusalem"])],
      claims=[["Israel barred general return in 1948–1949; refugees settled in neighbouring territories.", A, ["morris2008"]]]),
    B("At the same time, another vast upheaval begins across the Middle East and North Africa. Ancient Jewish communities in Arab countries face riots, arrests, and property seizures.", A, ["stillman1991", "exodus_jew"],
      vis=[fo(REGION, 4, ["baghdad", "cairo", "damascus", "telaviv"])],
      claims=[["Persecution and flight of Jews from Arab lands after 1948.", A, ["stillman1991", "exodus_jew"]]]),
    B("Over the next two decades, about eight hundred thousand to eight hundred and fifty thousand Jews flee or are expelled from Arab states and Iran, more than half finding refuge in Israel.", D, ["stillman1991", "exodus_jew", "shapira2012"],
      vis=[fo(REGION, 4, ["baghdad", "cairo", "telaviv", "haifa"])],
      claims=[["Roughly 800,000–850,000 Jews left Arab states and Iran from 1948 onward.", D, ["stillman1991", "exodus_jew"]]]),
]

END = [
    B("By nineteen forty nine, the armistice lines are quiet, not peaceful. No Arab state recognises Israel, yet a Jewish state stands on the map for the first time since antiquity.", A, ["armistice1949", "shapira2012"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "haifa", "beersheba"])]),
    B("Now ships and planes begin arriving from Europe, Yemen, and Iraq, doubling the young country's population in three years. That is where our next chapter begins.", A, ["shapira2012", "segev1986"],
      vis=[yr(1950), fo(COAST, 6, ["haifa", "telaviv"])],
      claims=[["Mass aliyah of 1948–1951 is the subject of the next chapter.", A, ["shapira2012", "segev1986"]]]),
]

PLAY = ACT1_UN_AND_CIVIL_WAR + ACT2_DECLARATION_AND_INVASION + ACT3_TURNING_POINT + ACT4_HUMAN_COST_AND_REFUGEES + END

DIGITS = [
    ("May nineteen forty eight", "May 1948"),
    ("two thousand years", "2,000 years"),
    ("nineteen forty five", "1945"),
    ("six million", "6 million"),
    ("nineteen forty seven", "1947"),
    ("twenty ninth of November", "29 November"),
    ("Resolution One Eighty One", "Resolution 181"),
    ("thirty three votes to thirteen", "33 votes to 13"),
    ("five months", "5 months"),
    ("A hundred thousand", "100,000"),
    ("seventy eight doctors", "78 doctors"),
    ("thirteenth of May", "13 May"),
    ("fourteenth of May", "14 May"),
    ("Eleven minutes", "11 minutes"),
    ("Three days", "3 days"),
    ("fifteenth of May", "15 May"),
    ("twenty eighth of May", "28 May"),
    ("nineteen years", "19 years"),
    ("three weeks", "3 weeks"),
    ("Sixteen Irgun fighters and three IDF soldiers", "16 Irgun fighters and 3 IDF soldiers"),
    ("nineteen forty nine", "1949"),
    ("seventy eight percent", "78%"),
    ("six thousand Israelis", "6,000 Israelis"),
    ("one percent", "1%"),
    ("six hundred and fifty thousand and seven hundred and fifty thousand", "650,000 and 750,000"),
    ("eight hundred thousand to eight hundred and fifty thousand", "800,000 to 850,000"),
    ("three years", "3 years"),
]

def displayed(t):
    for a, b in DIGITS:
        t = t.replace(a, b)
    return t

INTRO_BEATS[0]["chapter"] = "1948: Independence and War"
PLAY[0]["chapter"] = "Partition and Civil War"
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
    "On the twenty ninth of November",
    "The very next morning",
    "Hours before the British mandate",
    "At dawn on the fifteenth of May",
    "To save West Jerusalem",
    "When fighting resumes in July",
    "On the Greek island of Rhodes",
    "For Palestinian Arabs",
    "Over the next two decades",
    "Now ships and planes",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 22 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Two, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
