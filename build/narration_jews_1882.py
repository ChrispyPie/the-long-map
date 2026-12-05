"""Narration for the 1882 stop of the Story of the Jews ("Chapter 19", the first aliyah): the opening film and Play,
from the pogroms of 1881 through Bilu, Rishon LeZion, Petah Tikva, Zikhron Ya'akov, Baron Rothschild, Ben-Yehuda,
Herzl and the Basel congress (1897), Kishinev (1903), and the second aliyah to 1914 (next chapter: 1917, the Balfour
Declaration). Same rules as narration_jews_1665.py. Arab responses are told from their own press and petitions;
the weight of the Dreyfus affair in Herzl's turn is disputed; no population figures are given.
"""
import re
import narration_jews_1000 as N1000, narration_jews_1665 as N1665
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1665.P, **{"odessa":[30.73,46.48], "kishinev":[28.86,47.01], "basel":[7.59,47.56], "rishon":[34.80,31.96],
                     "petahtikva":[34.89,32.09], "zikhron":[34.95,32.57], "telaviv":[34.77,32.08], "degania":[35.57,32.71]})
battle = N1665.battle
PATH_ALIYAH = {"type":"migration","label":"The first aliyah (1882 and after)","cert":"attested",
               "path":[P["odessa"],[30.0,43.5],P["constantinople"],[27.5,37.0],[30.5,34.5],P["joppa"]],"sfx":"migration","sfxHold":1800}
JER = P["jerusalem"]
COAST = [34.85,32.1]
EUR = [24.0,42.0]

OPENER = [
 B("The Long Map. The Story of the Jews. The first aliyah.", F,
   vis=[yr(1882), fo(P["joppa"],8,["joppa","jerusalem"])], amb="desert", note="Title card."),
 B("It is the year eighteen eighty two. A small group of Jewish students from Russia steps ashore at Jaffa. They call themselves Bilu, and they have come to farm.", A, ["vital1975","shapira2012"],
   vis=[fo(P["joppa"],9,["joppa"])],
   claims=[["The first Bilu pioneers landed at Jaffa in 1882.",A,["vital1975","shapira2012"]]]),
 B("A year earlier, after the murder of the tsar, a wave of pogroms swept the south of the Russian empire.", A, ["klier2011"],
   vis=[fo(EUR,1.6,["odessa","kishinev"])]),
 B("Our last chapter ended in eighteen forty, with small poor communities in the four holy cities, under the Ottoman sultan.", F,
   vis=[fo([35.3,32.0],5,["jerusalem","hebron","safed","tiberias"])]),
 B("This chapter covers about thirty years: the first farming villages, a revived language, a political movement, and a second wave of young pioneers.", F,
   vis=[fo(COAST,6,["joppa","rishon","petahtikva"])]),
 B("Our witnesses are the settlers' letters and memoirs, the speeches of the Zionist congresses, the Ottoman records, and the Arab press of the time.", F,
   vis=[fo(EUR,1.6,["basel","jerusalem"])]),
 B("It ends in nineteen fourteen, as a world war reaches the land.", F,
   vis=[fo(JER,7,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo(COAST,6,["joppa","jerusalem","rishon"])]),
]
OPENER[0]["chapter"] = "The world of 1882"

FIRST = [
 B("In March eighteen eighty one, revolutionaries kill Tsar Alexander the Second. Within weeks, mobs attack Jews in Elisavetgrad, Kiev, Odessa and hundreds of towns.", A, ["klier2011"],
   vis=[yr(1881), fo(EUR,1.6,["odessa","kishinev"])],
   claims=[["Pogroms followed the assassination of Alexander II in 1881.",A,["klier2011"]]]),
 B("In eighteen eighty two, new rules bar Jews from settling in villages. Most Jews who leave Russia in the next decades go to America.", A, ["klier2011","shapira2012"],
   vis=[yr(1882), fo(EUR,1.6,["odessa"])],
   claims=[["The May Laws of 1882 restricted Jewish settlement.",A,["klier2011"]],
           ["Most Jewish emigrants from Russia went to America.",A,["shapira2012","vital1975"]]]),
 B("A doctor in Odessa, Leon Pinsker, writes that Jews will never be safe as guests in other lands. They need a land of their own.", A, ["pinsker1882"],
   vis=[fo(P["odessa"],7,["odessa"])],
   claims=[["Pinsker published Autoemancipation in 1882.",A,["pinsker1882"]]]),
 B("Societies called Lovers of Zion spring up. A few thousand Jews go to the land itself. This is remembered as the first aliyah, the first going up.", A, ["vital1975","shapira2012"],
   vis=[fo(EUR,1.6,["odessa","constantinople","joppa"]), PATH_ALIYAH],
   claims=[["The Hovevei Zion societies and the first aliyah, from 1882.",A,["vital1975","shapira2012"]]]),
 B("That summer, settlers found Rishon LeZion, First in Zion, on the dunes south east of Jaffa. Romanian Jews found Zikhron Ya'akov on the Carmel.", A, ["vital1975","aaronsohn2000"],
   vis=[fo(COAST,7,["rishon","zikhron","joppa"])],
   claims=[["Rishon LeZion and Zikhron Ya'akov were founded in 1882.",A,["vital1975","aaronsohn2000"]]]),
 B("Petah Tikva, the Gate of Hope, was started by Jews from Jerusalem a few years before. Fever drove them off; in eighteen eighty three they come back.", A, ["vital1975","shapira2012"],
   vis=[fo(P["petahtikva"],10,["petahtikva"])],
   claims=[["Petah Tikva was founded in 1878, abandoned, and resettled in 1883.",A,["vital1975","shapira2012"]]]),
 B("Also in eighteen eighty two, Jews from Yemen walk and sail to Jerusalem, and settle by the village of Silwan.", A, ["nini1996"],
   vis=[fo(JER,11,["jerusalem"])],
   claims=[["Yemenite Jews came to Jerusalem from 1882.",A,["nini1996"]]]),
 B("The settlers know little of farming. Drought, malaria and debt nearly ruin them. Baron Edmond de Rothschild of Paris steps in.", A, ["aaronsohn2000"],
   vis=[fo(COAST,7,["rishon","zikhron"])]),
 B("He pays for vineyards, a winery and wells, and sends officials to run the villages. Many settlers resent their control. In nineteen hundred he hands the villages to a Jewish colonisation society.", A, ["aaronsohn2000"],
   vis=[yr(1900), fo(COAST,7,["rishon","zikhron","petahtikva"])],
   claims=[["Rothschild financed and administered the villages, and transferred them to the ICA in 1900.",A,["aaronsohn2000"]]]),
 B("In Jerusalem, Eliezer Ben-Yehuda speaks only Hebrew at home, so that his son grows up with it as his mother tongue. He begins a great dictionary of the language.", A, ["fellman1973"],
   vis=[fo(JER,11,["jerusalem"])],
   claims=[["Ben-Yehuda raised his son in Hebrew and compiled a modern Hebrew dictionary.",A,["fellman1973"]]]),
]
HERZL = [
 B("In Paris, a Jewish officer, Alfred Dreyfus, is falsely convicted of treason. A Viennese journalist, Theodor Herzl, reports on the case. How much it changed him is debated.", A, ["kornberg1993","vital1975"],
   vis=[yr(1894), fo(EUR,1.6,["basel"])],
   claims=[["Herzl reported on the Dreyfus affair as a correspondent in Paris.",A,["kornberg1993"]],
           ["How far the affair caused Herzl's turn to Zionism is debated.",D,["kornberg1993"]]]),
 B("In eighteen ninety six he publishes The Jewish State. The Jewish question, he writes, is a national question, and needs a political answer.", A, ["herzl1896"],
   vis=[yr(1896), fo(EUR,1.6,["basel"])]),
 B("In August eighteen ninety seven, about two hundred delegates meet in Basel, in Switzerland. They adopt a programme: a home for the Jewish people in Palestine, secured by public law.", A, ["baselprogram","vital1982"],
   vis=[yr(1897), fo(P["basel"],7,["basel"])],
   claims=[["The First Zionist Congress met in Basel in August 1897 and adopted the Basel Program.",A,["baselprogram","vital1982"]]]),
 B("In his diary Herzl writes that at Basel he founded the Jewish state, and that in fifty years everyone would see it.", A, ["herzldiaries"],
   vis=[fo(P["basel"],7,["basel"])],
   claims=[["Herzl's diary entry of September 1897.",A,["herzldiaries"]]]),
 B("He seeks a charter from the sultan and the kaiser, and fails. In nineteen oh three, after a pogrom in Kishinev kills dozens of Jews, Britain offers land in East Africa.", A, ["vital1982","judge1992"],
   vis=[yr(1903), fo(P["kishinev"],7,["kishinev"])],
   claims=[["The Kishinev pogrom of April 1903.",A,["judge1992"]],
           ["The British East Africa offer of 1903.",A,["vital1982"]]]),
 B("The movement nearly splits over it. Herzl dies in nineteen oh four, and the offer is turned down: only the Land of Israel will do.", A, ["vital1982"],
   vis=[yr(1904), fo(EUR,1.6,["basel","jerusalem"])],
   claims=[["Herzl died in 1904; the Zionist Congress rejected the East Africa scheme in 1905.",A,["vital1982"]]]),
]
SECOND = [
 B("From nineteen oh four, a second wave arrives, many of them young socialists from Russia. They want Jews to work the land with their own hands.", A, ["shapira2012","shafir1989"],
   vis=[yr(1904), fo(COAST,6,["joppa","petahtikva"])]),
 B("In nineteen oh nine, watchmen form a society called Hashomer, to guard the Jewish villages themselves.", A, ["shapira2012"],
   vis=[yr(1909), fo([35.3,32.6],6,["zikhron","degania"])]),
 B("That same year, sixty six families draw lots for plots on the sand north of Jaffa. Their new quarter will become Tel Aviv.", A, ["azaryahu2007"],
   vis=[fo(P["telaviv"],11,["telaviv","joppa"])],
   claims=[["The Ahuzat Bayit lottery of 1909, the beginning of Tel Aviv.",A,["azaryahu2007"]]]),
 B("In nineteen ten, a small group by the Sea of Galilee founds Degania, a village where everything is shared. It is the first kibbutz.", A, ["near1992"],
   vis=[yr(1910), fo(P["degania"],10,["degania","tiberias"])],
   claims=[["Degania, founded 1910, the first kvutza (kibbutz).",A,["near1992"]]]),
 B("Arab peasants lose land sold by absent owners to the newcomers, and quarrels turn violent. Arab newspapers in Haifa and Jaffa warn against Zionism.", A, ["mandel1976","khalidi1997"],
   vis=[fo(COAST,6,["joppa","zikhron"])],
   claims=[["Land sales displaced some Arab tenants and led to clashes.",A,["mandel1976","shafir1989"]],
           ["Al-Karmil and Filastin campaigned against Zionism before 1914.",A,["mandel1976","khalidi1997"]]]),
 B("In nineteen thirteen, teachers and pupils win a fight to make Hebrew the language of the new schools.", A, ["fellman1973","shapira2012"],
   vis=[yr(1913), fo(P["telaviv"],9,["telaviv","jerusalem"])]),
]
END = [
 B("From the pogroms of Russia to the dunes of Jaffa, a few thousand dreamers have turned an old longing into villages, a language and a movement.", A, ["shapira2012","vital1982"],
   vis=[fo(COAST,6,["joppa","rishon","petahtikva","degania"])]),
 B("In nineteen fourteen the world goes to war, and the Ottoman empire joins it. Three years later, a British promise will change everything. That is where our next chapter begins.", A, ["shapira2012"],
   vis=[yr(1914), fo(JER,7,["jerusalem"])],
   claims=[["The Ottoman Empire entered the First World War in 1914; the Balfour Declaration followed in 1917, the subject of the next chapter.",A,["shapira2012"]]],
   note="Teaser for the next chapter (1917 stop)."),
]
FIRST[0]["chapter"] = "The first aliyah"
HERZL[0]["chapter"] = "Herzl"
SECOND[0]["chapter"] = "The second aliyah"
END[0]["chapter"] = "On the eve of war"

PLAY = FIRST + HERZL + SECOND + END
INTRO_BEATS = OPENER

DIGITS = [
    ("It is the year eighteen eighty two.", "It is 1882."),
    ("in eighteen forty,", "in 1840,"),
    ("about thirty years", "about 30 years"),
    ("in nineteen fourteen,", "in 1914,"),
    ("In March eighteen eighty one,", "In March 1881,"),
    ("In eighteen eighty two, new rules", "In 1882, new rules"),
    ("in eighteen eighty three", "in 1883"),
    ("Also in eighteen eighty two,", "Also in 1882,"),
    ("In nineteen hundred", "In 1900"),
    ("In eighteen ninety six", "In 1896"),
    ("In August eighteen ninety seven, about two hundred", "In August 1897, about 200"),
    ("in fifty years", "in 50 years"),
    ("In nineteen oh three,", "In 1903,"),
    ("in nineteen oh four,", "in 1904,"),
    ("From nineteen oh four,", "From 1904,"),
    ("In nineteen oh nine,", "In 1909,"),
    ("sixty six families", "66 families"),
    ("In nineteen ten,", "In 1910,"),
    ("In nineteen thirteen,", "In 1913,"),
    ("In nineteen fourteen the world", "In 1914 the world"),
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
QUICK_KEYS = [_k(t) for t in ["In March eighteen eighty one", "Societies called Lovers of Zion",
    "That summer, settlers found", "He pays for vineyards", "In Jerusalem, Eliezer Ben-Yehuda",
    "In August eighteen ninety seven", "From nineteen oh four", "Arab peasants lose land",
    "In nineteen fourteen the world"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 19 in brief", QUICK_KEYS,
    ("Chapter Nineteen, in two minutes.", [fo(EUR,1.6)]),
    )
QUICK[-1]["pauseAfter"] = 2000
