"""Narration for the 1917 stop of the Story of the Jews ("Chapter 20", the Balfour Declaration): the opening film and
Play, from the First World War (Nili, the Jewish Legion, Allenby in Jerusalem, the Balfour Declaration) through San
Remo and the Mandate (1920-1922), the third aliyah, the riots of 1920, 1921 and 1929, the Arab revolt and the Peel
Commission of 1937 (next chapter: 1939, the White Paper). Same rules as narration_jews_1882.py. Contested period:
death tolls come from the British commissions; the McMahon letters' meaning is disputed; Arab and Jewish views of
the Declaration and of partition are both told.
"""
import re
import narration_jews_1000 as N1000, narration_jews_1882 as N1882, narration_jews_1665 as N1665
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1882.P, **{"sanremo":[7.78,43.82], "telhai":[35.58,33.23], "haifa":[34.99,32.82]})
zstep, J, PROVINCE = N1665.zstep, N1665.J, N1665.PROVINCE
BRITISH_STEP = zstep("judah","BRITISH RULE (FROM 1917)",PROVINCE,J)
MANDATE_STEP = zstep("judah","BRITISH MANDATE",PROVINCE,J)
# British Mandate west of the Jordan and the Emirate of Transjordan set apart east of the Jordan (1921–1922)
MANDATE_WEST = [[34.22,31.32],[34.55,31.65],[34.77,32.08],[34.97,32.82],[35.11,33.09],[35.58,33.28],
                [35.57,32.70],[35.55,31.80],[35.42,31.10],[34.98,29.55],[34.55,30.40],[34.22,31.32]]
TRANSJORDAN = [[35.57,32.70],[36.85,32.35],[38.80,33.30],[39.20,32.00],[37.90,30.50],[36.50,29.35],
               [34.98,29.55],[35.42,31.10],[35.55,31.80],[35.57,32.70]]
TRANSJORDAN_STEP = {"type":"border","fade":[{"zone":"edom"},{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"BRITISH MANDATE","labelAt":[34.95,32.05],"coords":MANDATE_WEST},
  {"zone":"transjordan","certainty":"unsure","label":"TRANSJORDAN (1921)","labelAt":[36.50,31.55],"coords":TRANSJORDAN}],"sfx":"border"}
JER = P["jerusalem"]; COAST = [34.85,32.1]; LAND = [35.1,31.9]; EUR = [24.0,42.0]

OPENER = [
 B("The Long Map. The Story of the Jews. The Balfour Declaration.", F,
   vis=[yr(1917), fo(JER,7,["jerusalem"])], amb="desert", note="Title card."),
 B("It is the year nineteen seventeen. In London, the British government promises to favour a national home for the Jewish people in Palestine.", A, ["balfour1917","stein1961"],
   vis=[fo(LAND,5,["jerusalem","joppa"])],
   claims=[["The Balfour Declaration of 2 November 1917.",A,["balfour1917","stein1961"]]]),
 B("A month later, British troops take Jerusalem from the Ottomans.", A, ["grainger2006"],
   vis=[fo(JER,8,["jerusalem"])]),
 B("Our last chapter ended in nineteen fourteen, with new villages, a revived Hebrew, and a growing Arab opposition.", F,
   vis=[fo(COAST,6,["telaviv","degania","rishon"])]),
 B("This chapter covers twenty years: a world war, a British mandate, a third wave of pioneers, riots, and a first plan to divide the land.", F,
   vis=[fo(LAND,5,["jerusalem","hebron","telaviv"])]),
 B("Our witnesses are the declaration itself, the mandate, the reports of British commissions, and Jewish and Arab memoirs and newspapers.", F,
   vis=[fo(EUR,1.6,["jerusalem","sanremo"])]),
 B("It ends in nineteen thirty seven, with a British plan to divide the land.", F,
   vis=[fo(JER,7,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo(LAND,5,["jerusalem","joppa","hebron"])]),
]
OPENER[0]["chapter"] = "The world of 1917"

WAR = [
 B("In nineteen fourteen the Ottoman empire enters the war against Britain. Its governor deports or drives out thousands of Jews who hold foreign passports.", A, ["segev2000","shapira2012"],
   vis=[yr(1914), fo(COAST,6,["joppa","telaviv"])],
   claims=[["Ottoman authorities expelled many foreign Jews in 1914 and 1915.",A,["segev2000","shapira2012"]]]),
 B("Some Jews fight for Britain. At Gallipoli, in nineteen fifteen, a Zion Mule Corps carries supplies under fire. Later, Jewish battalions of the Royal Fusiliers, the Jewish Legion, join the war in Palestine.", A, ["jabotinsky1945","shapira2012"],
   vis=[yr(1915), fo(P["gallipoli"],7,["gallipoli"])],
   claims=[["The Zion Mule Corps at Gallipoli (1915) and the Jewish battalions of the Royal Fusiliers (1917-1919).",A,["jabotinsky1945","shapira2012"]]]),
 B("In Zikhron Ya'akov, the agronomist Aaron Aaronsohn and his sister Sarah run a spy ring for Britain, called Nili.", A, ["engle1959","segev2000"],
   vis=[fo(P["zikhron"],10,["zikhron"])],
   claims=[["The Nili spy ring of the Aaronsohn family.",A,["engle1959"]]]),
 B("In nineteen seventeen the Turks catch them. Sarah is tortured, and takes her own life. Many in the yishuv fear the ring will bring revenge on them all.", A, ["engle1959","segev2000"],
   vis=[yr(1917), fo(P["zikhron"],10,["zikhron"])],
   claims=[["Sarah Aaronsohn died in October 1917 after torture; the ring was controversial among Jews at the time.",A,["engle1959","segev2000"]]]),
 B("In April the Ottomans also expel the Jews of Jaffa and Tel Aviv. Many die of hunger and disease in Galilee.", A, ["segev2000","shapira2012"],
   vis=[fo(P["telaviv"],10,["telaviv","joppa"])],
   claims=[["The Ottoman evacuation of Jaffa and Tel Aviv in April 1917.",A,["segev2000","shapira2012"]]]),
 B("Britain has made more than one promise. Letters to Sharif Hussein of Mecca speak of Arab independence, and a secret pact with France divides the region. Whether Palestine was promised to the Arabs is still disputed.", D, ["kedourie1976","schneer2010"],
   vis=[fo([38.0,30.0],2.4,["jerusalem","damascus"])],
   claims=[["The McMahon-Hussein letters of 1915-1916 and the Sykes-Picot agreement of 1916.",A,["kedourie1976","schneer2010"]],
           ["Whether the McMahon letters included Palestine is disputed.",D,["kedourie1976","schneer2010"]]]),
 B("On the second of November, Arthur Balfour writes to Lord Rothschild: Britain views with favour a national home for the Jewish people in Palestine.", A, ["balfour1917","stein1961"],
   vis=[fo(LAND,5,["jerusalem"])],
   claims=[["Text of the Balfour Declaration.",A,["balfour1917"]]]),
 B("The same letter says nothing shall be done to harm the civil and religious rights of the existing non-Jewish communities. For Jews it is a door opening; for most Arabs, a promise of their land to others.", A, ["balfour1917","porath1974","schneer2010"],
   vis=[fo(LAND,5,["jerusalem","joppa"])],
   claims=[["The Declaration's safeguard clause.",A,["balfour1917"]],
           ["Arab leaders opposed the Declaration from the start.",A,["porath1974"]]]),
 B("On the eleventh of December, General Allenby enters Jerusalem on foot, through the Jaffa Gate. Four centuries of Ottoman rule in Jerusalem are over.", A, ["grainger2006","segev2000"],
   vis=[fo(JER,11,["jerusalem"]), BRITISH_STEP],
   claims=[["Allenby entered Jerusalem on foot on 11 December 1917.",A,["grainger2006","segev2000"]]]),
]
MANDATE = [
 B("In April nineteen twenty, at the Nebi Musa festival in Jerusalem, a crowd attacks Jews in the Old City. Five Jews and four Arabs are killed.", A, ["segev2000","porath1974"],
   vis=[yr(1920), fo(JER,11,["jerusalem"])],
   claims=[["The Nebi Musa riots of April 1920.",A,["segev2000","porath1974"]]]),
 B("A month earlier, Joseph Trumpeldor and seven others fall defending Tel Hai, a Jewish outpost in the far north, in a clash with Arab fighters.", A, ["segev2000","shapira2012"],
   vis=[fo(P["telhai"],9,["telhai"])],
   claims=[["Tel Hai, March 1920.",A,["segev2000","shapira2012"]]]),
 B("That April, at San Remo, the Allies give Britain the mandate over Palestine. In nineteen twenty two the League of Nations confirms it, with the Balfour promise written in.", A, ["sanremo1920","mandate1922"],
   vis=[fo(P["sanremo"],7,["sanremo"]), MANDATE_STEP],
   claims=[["The San Remo conference (April 1920) and the League of Nations Mandate (July 1922).",A,["sanremo1920","mandate1922"]]]),
 B("In nineteen twenty one, Britain gives the land east of the Jordan to Emir Abdullah. The mandate's promise of a Jewish national home will not apply there.", A, ["mandate1922","segev2000"],
   vis=[yr(1921), fo([35.8,31.5],4.2), TRANSJORDAN_STEP],
   claims=[["Transjordan was set apart under Article 25 of the Mandate and the memorandum of September 1922.",A,["mandate1922"]]]),
 B("A third wave of young pioneers arrives. They drain swamps, build roads, and found a labour federation, the Histadrut.", A, ["shapira2012","near1992"],
   vis=[fo([35.3,32.6],6,["degania","telaviv"])],
   claims=[["The third aliyah (1919-1923) and the Histadrut (1920).",A,["shapira2012"]]]),
 B("In May nineteen twenty one, riots in Jaffa leave forty seven Jews and forty eight Arabs dead, most Arabs killed by police and troops. The writer Yosef Haim Brenner is among the dead.", A, ["haycraft1921","segev2000"],
   vis=[fo(P["joppa"],10,["joppa","telaviv"])],
   claims=[["The Jaffa riots of May 1921 and their casualties, per the Haycraft report.",A,["haycraft1921"]]]),
 B("In the first British census, in nineteen twenty two, about one in nine people in the land is Jewish.", A, ["barron1923"],
   vis=[yr(1922), fo(LAND,5,["jerusalem","joppa","hebron"])],
   claims=[["Census of 1922: about 84,000 Jews of about 752,000 people.",A,["barron1923"]]]),
]
HEBRON = [
 B("In August nineteen twenty nine, a quarrel over prayer at the Western Wall turns into riots across the land.", A, ["shaw1930","cohen2015"],
   vis=[yr(1929), fo(JER,11,["jerusalem"])],
   claims=[["The Western Wall dispute and the riots of August 1929.",A,["shaw1930","cohen2015"]]]),
 B("In Hebron, sixty seven Jews are killed. Some Arab families hide Jewish neighbours and save them. The ancient community leaves the city.", A, ["segev2000","cohen2015"],
   vis=[fo(P["hebron"],10,["hebron"])],
   claims=[["Sixty-seven Jews were killed in Hebron on 24 August 1929.",A,["segev2000","cohen2015"]],
           ["Arab families sheltered many Hebron Jews.",A,["segev2000","cohen2015"]]]),
 B("A British commission counts one hundred and thirty three Jews and one hundred and sixteen Arabs killed that week, most Arabs by police and troops.", A, ["shaw1930"],
   vis=[fo(LAND,5,["hebron","jerusalem","safed"])],
   claims=[["Casualty figures of the Shaw Commission.",A,["shaw1930"]]]),
 B("In the nineteen thirties, Jews flee Nazi Germany, and many reach the land. In nineteen thirty six, the Arabs begin a general strike, then a revolt against the British and the Jews.", A, ["segev2000","porath1974","peel1937"],
   vis=[yr(1936), fo(LAND,5,["jerusalem","joppa","haifa"])],
   claims=[["The fifth aliyah from Germany and the Arab revolt of 1936.",A,["segev2000","peel1937"]]]),
 B("In nineteen thirty seven, the Peel Commission says the mandate cannot work. It proposes to divide the land: a small Jewish state, an Arab state joined to Transjordan, and British rule over Jerusalem.", A, ["peel1937"],
   vis=[yr(1937), fo(LAND,5,["jerusalem","joppa","haifa"])],
   claims=[["The Peel Commission's partition proposal, July 1937.",A,["peel1937"]]]),
 B("The Zionist Congress, after a bitter debate, agrees to talk about it. The Arab Higher Committee rejects it outright, and the revolt flares again.", A, ["shapira2012","porath1974","segev2000"],
   vis=[fo(LAND,5,["jerusalem"])],
   claims=[["Zionist and Arab responses to the Peel plan.",A,["shapira2012","segev2000"]]]),
]
END = [
 B("In twenty years, a promise has become a mandate, and a small community has grown into the beginnings of a nation, and an Arab national movement set against it.", A, ["segev2000","shapira2012"],
   vis=[fo(LAND,5,["jerusalem","telaviv","haifa","hebron"])]),
 B("In Europe, the danger to the Jews grows every month. In nineteen thirty nine, Britain will sharply limit Jewish immigration. That is where our next chapter begins.", A, ["segev2000"],
   vis=[yr(1939), fo(JER,7,["jerusalem"])],
   claims=[["The White Paper of May 1939 is the subject of the next chapter.",A,["segev2000"]]],
   note="Teaser for the next chapter (1939 stop)."),
]
WAR[0]["chapter"] = "The war"
MANDATE[0]["chapter"] = "The mandate"
HEBRON[0]["chapter"] = "Riots and a revolt"
END[0]["chapter"] = "On the eve of war"

PLAY = WAR + MANDATE + HEBRON + END
INTRO_BEATS = OPENER

DIGITS = [
    ("It is the year nineteen seventeen.", "It is 1917."),
    ("in nineteen fourteen,", "in 1914,"),
    ("twenty years:", "20 years:"),
    ("in nineteen thirty seven,", "in 1937,"),
    ("In nineteen fourteen the Ottoman", "In 1914 the Ottoman"),
    ("in nineteen fifteen,", "in 1915,"),
    ("In nineteen seventeen the Turks", "In 1917 the Turks"),
    ("On the second of November,", "On 2 November,"),
    ("On the eleventh of December,", "On 11 December,"),
    ("In April nineteen twenty,", "In April 1920,"),
    ("Five Jews and four Arabs", "5 Jews and 4 Arabs"),
    ("and seven others", "and 7 others"),
    ("In nineteen twenty two the League", "In 1922 the League"),
    ("In nineteen twenty one, Britain", "In 1921, Britain"),
    ("In May nineteen twenty one,", "In May 1921,"),
    ("forty seven Jews and forty eight Arabs", "47 Jews and 48 Arabs"),
    ("in nineteen twenty two, about one in nine", "in 1922, about 1 in 9"),
    ("In August nineteen twenty nine,", "In August 1929,"),
    ("sixty seven Jews", "67 Jews"),
    ("one hundred and thirty three Jews and one hundred and sixteen Arabs", "133 Jews and 116 Arabs"),
    ("In the nineteen thirties,", "In the 1930s,"),
    ("In nineteen thirty six,", "In 1936,"),
    ("In nineteen thirty seven, the Peel", "In 1937, the Peel"),
    ("In twenty years,", "In 20 years,"),
    ("In nineteen thirty nine,", "In 1939,"),
]
def displayed(t):
    for a, b in DIGITS: t = t.replace(a, b)
    return t
for b in INTRO_BEATS + PLAY:
    c = b["steps"][-1]; assert c["type"] == "caption"
    assert not re.search(r"[()\d]", c["text"]), c["text"]
    d = displayed(c["text"])
    if d != c["text"]: c["display"] = d
for a, _ in DIGITS: assert any(a in b["steps"][-1]["text"] for b in INTRO_BEATS + PLAY), a
assert len(INTRO_BEATS) == 8, len(INTRO_BEATS)
assert PLAY[-1]["steps"][-1]["text"].endswith("That is where our next chapter begins.")

speech, clean = N1000.speech, N1000.clean

import quick as _quick
def _k(txt):
    i = next(i for i, b in enumerate(PLAY) if b["steps"][-1]["text"].startswith(txt)); return "pl%02d" % i
QUICK_KEYS = [_k(t) for t in ["Some Jews fight for Britain", "In Zikhron Ya'akov", "On the second of November",
    "The same letter says", "On the eleventh of December", "That April, at San Remo",
    "In Hebron, sixty seven", "In nineteen thirty seven, the Peel", "In Europe, the danger"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 20 in brief", QUICK_KEYS,
    ("Chapter Twenty, in two minutes.", [fo(LAND,5)]),
    )
QUICK[-1]["pauseAfter"] = 2000
