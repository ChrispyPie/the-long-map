"""Narration for the 1939 stop of the Story of the Jews ("Chapter 21", The White Paper and the Shoah):
the opening film and Play, from the May 1939 British White Paper and the outbreak of the Second World War
through Aliyah Bet (Patria, Struma), the Farhud in Baghdad (1941), El Alamein (1942), the Shoah across Europe,
Jewish resistance (Warsaw Ghetto, camp revolts, partisans, the Jewish Brigade, Hannah Szenes), the Biltmore
Program (1942), liberation and the displaced persons camps in 1945 (next chapter: 1948, Independence).
Same rules as narration_jews_1917.py. Strictly fact-based, dignified, every claim sourced and labelled.
"""
import re
import narration_jews_1000 as N1000, narration_jews_1917 as N1917
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1917.P, **{
    "berlin": [13.40, 52.52],
    "warsaw": [21.01, 52.23],
    "auschwitz": [19.20, 50.03],
    "bergenbelsen": [9.91, 52.76],
    "elalamein": [28.95, 30.83],
})
PATH_ALIYAH_BET = {"type":"migration","label":"Aliyah Bet (clandestine refugee ships, 1939–1945)","cert":"attested",
                   "path":[P["constantinople"],[26.5,39.0],[27.0,36.5],[31.0,34.5],P["haifa"]],"sfx":"migration","sfxHold":1800}
JER = P["jerusalem"]; LAND = [35.1, 31.9]; EUR = [19.0, 48.0]; MED = [27.0, 36.0]

OPENER = [
 B("The Long Map. The Story of the Jews. The White Paper and the Shoah.", F,
   vis=[yr(1939), fo(JER,7,["jerusalem"])], amb="desert", note="Title card."),
 B("It is May nineteen thirty nine. In London, the British government publishes a White Paper that sharply limits Jewish immigration to Palestine.", A, ["whitepaper1939","segev2000"],
   vis=[fo(LAND,5,["jerusalem","haifa","telaviv"])],
   claims=[["The British White Paper of May 1939.",A,["whitepaper1939","segev2000"]]]),
 B("Four months later, Nazi Germany invades Poland, and the Second World War begins.", A, ["friedlander2007","ushmm"],
   vis=[fo(EUR,1.8,["berlin","warsaw"])]),
 B("Our last chapter ended in nineteen thirty seven, with the Arab revolt and a British plan to divide the land.", F,
   vis=[fo(LAND,5,["jerusalem","hebron","haifa"])]),
 B("This chapter covers six terrible years: the gates closing in Palestine, the murder of six million Jews in Europe, Jewish resistance, and the survivors who emerge in nineteen forty five.", F,
   vis=[fo(EUR,1.6,["warsaw","auschwitz","jerusalem"])]),
 B("Our witnesses are the White Paper itself, Nazi records, ghetto diaries, survivor testimonies, and Allied archives.", F,
   vis=[fo(EUR,1.8,["berlin","warsaw","bergenbelsen"])]),
 B("It ends in nineteen forty five, with a shattered people and a question that can no longer wait.", F,
   vis=[fo(LAND,5,["jerusalem","haifa"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo(LAND,5,["jerusalem","haifa","telaviv"])]),
]
OPENER[0]["chapter"] = "The world of 1939"

GATES = [
 B("In May nineteen thirty nine, with war looming in Europe, Britain publishes a White Paper. It limits Jewish immigration to Palestine to seventy five thousand over five years, and after that only with Arab consent.", A, ["whitepaper1939","segev2000"],
   vis=[yr(1939), fo(LAND,5,["jerusalem","haifa"])],
   claims=[["The White Paper of May 1939 capped Jewish immigration at 75,000 over five years and restricted land sales.",A,["whitepaper1939"]]]),
 B("The yishuv is caught in a cruel bind. David Ben-Gurion puts it plainly: we will fight the White Paper as if there were no war, and fight the war as if there were no White Paper.", A, ["shapira2012","segev2000"],
   vis=[fo(P["telaviv"],9,["telaviv","jerusalem"])],
   claims=[["Ben-Gurion's formula of September 1939 on fighting both the war and the White Paper.",A,["shapira2012","segev2000"]]]),
 B("On the first of September, Germany invades Poland. Over three million Polish Jews fall under German and Soviet rule. The Germans herd Jews into walled ghettos, marked with yellow stars.", A, ["hilberg2003","friedlander2007"],
   vis=[fo(EUR,2.0,["berlin","warsaw"])],
   claims=[["Germany invaded Poland on 1 September 1939 and established ghettos across occupied Poland.",A,["hilberg2003","friedlander2007"]]]),
 B("Desperate refugees try to reach Palestine by sea without visas, in voyages called Aliyah Bet. In November nineteen forty, in Haifa harbour, the ship Patria sinks after a Haganah bomb meant to disable it tears a huge hole. Over two hundred and fifty refugees and crew drown.", A, ["ofer1990","segev2000"],
   vis=[yr(1940), fo(MED,2.2,["constantinople","haifa"]), PATH_ALIYAH_BET],
   claims=[["The Patria sank in Haifa harbour on 25 November 1940 after a Haganah sabotage charge miscalculated; over 250 died.",A,["ofer1990","segev2000"]]]),
 B("In February nineteen forty two, the refugee ship Struma, refused entry to Palestine and towed back into the Black Sea, is torpedoed by a Soviet submarine. Over seven hundred and sixty refugees die; only one survives.", A, ["frantz2003","ofer1990"],
   vis=[yr(1942), fo(P["constantinople"],5,["constantinople"])],
   claims=[["The Struma was sunk in the Black Sea on 24 February 1942, with over 760 dead and one survivor.",A,["frantz2003","ofer1990"]]]),
 B("The war reaches the Middle East too. In June nineteen forty one, in Baghdad, after a pro-Axis coup collapses, mobs attack the city's ancient Jewish community in the Farhud. About one hundred and eighty Jews are killed; some Muslim neighbours shelter Jews.", A, ["cohen1966","bashkin2012"],
   vis=[yr(1941), fo(P["baghdad"],7,["baghdad"])],
   claims=[["The Farhud pogrom in Baghdad, 1-2 June 1941, killed about 180 Jews; some Muslim neighbours sheltered Jews.",A,["cohen1966","bashkin2012"]]]),
 B("In nineteen forty two, German forces under Rommel push across North Africa toward Egypt. In Palestine, the yishuv prepares for a last stand on Mount Carmel, until the British halt Rommel at El Alamein.", A, ["segev2000","shapira2012"],
   vis=[yr(1942), fo(P["elalamein"],5,["elalamein","alexandria","haifa"])],
   claims=[["The 1942 threat from Rommel's Afrika Korps and the British victory at El Alamein.",A,["segev2000","shapira2012"]]]),
]

SHOAH = [
 B("In June nineteen forty one, Germany invades the Soviet Union. Mobile killing units, the Einsatzgruppen, shoot Jewish men, women and children in ravines and forests from the Baltic to Ukraine, at Ponary, Babi Yar and hundreds of towns.", A, ["browning2004","ushmm"],
   vis=[yr(1941), fo(EUR,1.8,["warsaw","odessa"])],
   claims=[["The Einsatzgruppen mass shootings across occupied Soviet territory from June 1941.",A,["browning2004","ushmm"]]]),
 B("In January nineteen forty two, senior Nazi officials meet at Wannsee, near Berlin, to coordinate what they call the Final Solution: the murder of every Jew in Europe.", A, ["browning2004","friedlander2007"],
   vis=[yr(1942), fo(P["berlin"],6,["berlin"])],
   claims=[["The Wannsee Conference of 20 January 1942 coordinated the Final Solution.",A,["browning2004","friedlander2007"]]]),
 B("Across occupied Poland, Germany builds extermination camps: Chelmno, Belzec, Sobibor, Treblinka, Majdanek, and Auschwitz-Birkenau. Trains carry Jews from every corner of occupied Europe to the gas chambers.", A, ["hilberg2003","yadvashem"],
   vis=[fo(P["auschwitz"],6,["auschwitz","warsaw"])],
   claims=[["The six Nazi extermination camps in occupied Poland.",A,["hilberg2003","yadvashem"]]]),
 B("Ancient communities are wiped out. In nineteen forty three, almost the entire Sephardi community of Salonica, tens of thousands of Ladino-speaking Jews, is deported to Auschwitz.", A, ["mazower2004","friedlander2007"],
   vis=[yr(1943), fo(P["salonica"],6,["salonica","auschwitz"])],
   claims=[["The deportation of the Jews of Salonica to Auschwitz in 1943.",A,["mazower2004","friedlander2007"]]]),
 B("In nineteen forty four, even as Germany is losing the war, more than four hundred thousand Hungarian Jews are deported to Auschwitz in less than two months.", A, ["friedlander2007","yadvashem"],
   vis=[yr(1944), fo(P["auschwitz"],5,["auschwitz"])],
   claims=[["Over 430,000 Hungarian Jews were deported to Auschwitz in spring and summer 1944.",A,["friedlander2007","yadvashem"]]]),
 B("Historians agree that about six million European Jews were murdered in the Shoah, two thirds of Europe's Jews, including about one and a half million children.", A, ["hilberg2003","yadvashem","ushmm"],
   vis=[fo(EUR,1.6,["berlin","warsaw","auschwitz","salonica"])],
   claims=[["Approximately six million Jews were murdered in the Holocaust, including about 1.5 million children.",A,["hilberg2003","yadvashem","ushmm"]]]),
 B("Most of the world's doors stayed shut. Yet across Europe, some non-Jews risked their lives to save Jews, from Denmark, where almost the whole Jewish community was ferried to Sweden, to individuals honoured as Righteous Among the Nations.", A, ["yadvashem","friedlander2007"],
   vis=[fo(EUR,1.6,["berlin","warsaw"])],
   claims=[["The rescue of Danish Jews in October 1943 and the Righteous Among the Nations.",A,["yadvashem","friedlander2007"]]]),
]

RESIST = [
 B("Jews also resist. In April nineteen forty three, as the Germans move to empty the Warsaw Ghetto, young fighters with smuggled pistols and homemade bombs hold off German troops for nearly a month before the ghetto is burned.", A, ["gutman1994","ushmm"],
   vis=[yr(1943), fo(P["warsaw"],7,["warsaw"])],
   claims=[["The Warsaw Ghetto Uprising of April-May 1943.",A,["gutman1994","ushmm"]]]),
 B("Prisoners revolt even inside the death camps, at Treblinka and Sobibor in nineteen forty three, and at Auschwitz in nineteen forty four, while tens of thousands fight as partisans in the forests of Eastern Europe.", A, ["gutman1994","yadvashem"],
   vis=[fo(P["auschwitz"],5,["auschwitz","warsaw"])],
   claims=[["Uprisings at Treblinka (1943), Sobibor (1943) and Auschwitz-Birkenau (1944), and Jewish partisan units.",A,["gutman1994","yadvashem"]]]),
 B("From Palestine, more than thirty thousand Jewish volunteers join the British forces. In nineteen forty four, Britain forms a Jewish Brigade Group, fighting under a blue and white flag in Italy.", A, ["beckman1998","shapira2012"],
   vis=[yr(1944), fo(MED,2.0,["haifa","sanremo"])],
   claims=[["Over 30,000 Jews from Palestine volunteered for the British forces; the Jewish Brigade was formed in September 1944.",A,["beckman1998","shapira2012"]]]),
 B("Small teams of Jewish parachutists from Palestine, including Hannah Szenes, drop behind German lines in Europe to aid Allied flyers and try to reach trapped Jewish communities; several are caught and executed.", A, ["shapira2012","yadvashem"],
   vis=[fo(EUR,1.8,["auschwitz","salonica"])],
   claims=[["Jewish parachutists from Mandate Palestine dropped into Axis-occupied Europe in 1944.",A,["shapira2012","yadvashem"]]]),
 B("Meanwhile, in Palestine, the Haganah and its striking force, the Palmach, grow, while smaller underground groups, the Irgun and Lehi, turn to attacks on British rule even before the war ends.", A, ["shapira2012","segev2000"],
   vis=[fo(LAND,5,["jerusalem","telaviv","haifa"])],
   claims=[["Growth of the Haganah and Palmach, and anti-British attacks by the Irgun and Lehi.",A,["shapira2012","segev2000"]]]),
 B("In May nineteen forty two, Zionist leaders meeting at the Biltmore Hotel in New York adopt a new goal: no longer just a national home, but a Jewish commonwealth in Palestine, with open immigration.", A, ["biltmore1942","shapira2012"],
   vis=[yr(1942), fo(LAND,5,["jerusalem","telaviv"])],
   claims=[["The Biltmore Program of May 1942 called for a Jewish commonwealth in Palestine.",A,["biltmore1942","shapira2012"]]]),
]

LIBERATION = [
 B("In early nineteen forty five, Allied armies reach the camps: the Red Army at Auschwitz in January, British troops at Bergen-Belsen in April, American troops at Buchenwald and Dachau. The world sees the starving survivors.", A, ["friedlander2007","ushmm"],
   vis=[yr(1945), fo(EUR,1.8,["auschwitz","bergenbelsen"])],
   claims=[["Allied liberation of Auschwitz (January 1945), Bergen-Belsen, Buchenwald and Dachau (April 1945).",A,["friedlander2007","ushmm"]]]),
 B("In May nineteen forty five, Germany surrenders. The war in Europe is over, yet for hundreds of thousands of Jewish survivors, there is no home to return to.", A, ["brenner1997","ushmm"],
   vis=[fo(P["bergenbelsen"],6,["bergenbelsen","berlin"])]),
 B("Many who go back to their towns in Eastern Europe find their homes taken and face new violence. Hundreds of thousands gather in displaced persons camps in Germany, Austria and Italy.", A, ["brenner1997","ushmm"],
   vis=[fo(EUR,1.8,["bergenbelsen","warsaw"])],
   claims=[["Jewish displaced persons camps in Germany, Austria and Italy after May 1945.",A,["brenner1997","ushmm"]]]),
 B("Soldiers of the Jewish Brigade meet the survivors in Europe and help organize secret routes south to Mediterranean ports, a movement called the Bricha, the flight.", A, ["beckman1998","brenner1997"],
   vis=[fo(MED,1.8,["bergenbelsen","sanremo","haifa"])],
   claims=[["The Bricha movement organized clandestine migration of Holocaust survivors toward Palestine.",A,["beckman1998","brenner1997"]]]),
 B("In London, the new Labour government keeps the White Paper's gates closed, fearing Arab revolt and needing Arab oil and bases in the Middle East.", A, ["segev2000","shapira2012"],
   vis=[fo(LAND,5,["haifa","jerusalem"])],
   claims=[["Britain's post-war Labour government maintained the 1939 White Paper immigration limits.",A,["segev2000","shapira2012"]]]),
 B("In six years, a third of the Jewish people has been murdered. Survivors in Europe and the community in Palestine now demand a state of their own, while the Arabs of Palestine refuse to pay for Europe's crime.", A, ["shapira2012","segev2000"],
   vis=[fo(LAND,5,["jerusalem","telaviv","haifa"])]),
 B("By the end of nineteen forty five, Britain can no longer hold the mandate together. Within two years, the question will go to the United Nations. That is where our next chapter begins.", A, ["shapira2012","segev2000"],
   vis=[yr(1945), fo(JER,7,["jerusalem"])],
   claims=[["The end of the war left the British Mandate untenable; the UN partition vote of 1947 is the subject of the next chapter.",A,["shapira2012","segev2000"]]],
   note="Teaser for the next chapter (1948 stop)."),
]

GATES[0]["chapter"] = "The gates close"
SHOAH[0]["chapter"] = "The Shoah"
RESIST[0]["chapter"] = "Resistance and the Brigade"
LIBERATION[0]["chapter"] = "Liberation, 1945"

PLAY = GATES + SHOAH + RESIST + LIBERATION
INTRO_BEATS = OPENER

DIGITS = [
    ("It is May nineteen thirty nine.", "It is May 1939."),
    ("in nineteen thirty seven,", "in 1937,"),
    ("in nineteen forty five.", "in 1945."),
    ("in nineteen forty five,", "in 1945,"),
    ("In May nineteen thirty nine,", "In May 1939,"),
    ("seventy five thousand over five years,", "75,000 over 5 years,"),
    ("On the first of September,", "On 1 September,"),
    ("Over three million", "Over 3 million"),
    ("In November nineteen forty,", "In November 1940,"),
    ("Over two hundred and fifty", "Over 250"),
    ("In February nineteen forty two,", "In February 1942,"),
    ("Over seven hundred and sixty", "Over 760"),
    ("In June nineteen forty one, in Baghdad,", "In June 1941, in Baghdad,"),
    ("About one hundred and eighty", "About 180"),
    ("In nineteen forty two, German forces", "In 1942, German forces"),
    ("In June nineteen forty one, Germany", "In June 1941, Germany"),
    ("In January nineteen forty two,", "In January 1942,"),
    ("In nineteen forty three,", "In 1943,"),
    ("In nineteen forty four, even", "In 1944, even"),
    ("more than four hundred thousand", "more than 400,000"),
    ("about six million European", "about 6 million European"),
    ("about one and a half million children.", "about 1.5 million children."),
    ("In April nineteen forty three,", "In April 1943,"),
    ("in nineteen forty three, and at Auschwitz in nineteen forty four,", "in 1943, and at Auschwitz in 1944,"),
    ("more than thirty thousand", "more than 30,000"),
    ("In nineteen forty four, Britain", "In 1944, Britain"),
    ("In May nineteen forty two,", "In May 1942,"),
    ("In early nineteen forty five,", "In early 1945,"),
    ("In May nineteen forty five,", "In May 1945,"),
    ("By the end of nineteen forty five,", "By the end of 1945,"),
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
QUICK_KEYS = [_k(t) for t in [
    "In May nineteen thirty nine, with war",
    "On the first of September, Germany",
    "Desperate refugees try to reach",
    "In January nineteen forty two, senior",
    "Historians agree that about six million",
    "Jews also resist. In April",
    "From Palestine, more than thirty thousand",
    "In early nineteen forty five, Allied",
    "By the end of nineteen forty five,",
]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 21 in brief", QUICK_KEYS,
    ("Chapter Twenty One, in two minutes.", [fo(EUR,1.6)]),
    )
QUICK[-1]["pauseAfter"] = 2000
