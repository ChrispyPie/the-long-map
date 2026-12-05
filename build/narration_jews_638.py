"""Narration for the AD 638 stop of the Story of the Jews ("Chapter 15", Umar in Jerusalem): the opening film and
Play, from the Arab conquest and the surrender of Jerusalem (637/638) through the return of Jews to the city, the
dhimma, the Dome of the Rock, the Umayyads and Abbasids, the geonim, the Karaites, the Tiberian Masoretes and the
Aleppo Codex, the Fatimids and the Cairo Geniza, al-Hakim, and the Seljuks, to the eve of the Crusade (1099, next
chapter). Same format and rules as narration_jews_200.py. Arabic histories written later (al-Tabari, al-Baladhuri)
are labelled as such; the seventy families from Tiberias and the Pact of Umar's attribution are tradition/disputed.
"""
import re
import narration_jews_1000 as N1000, narration_jews_200 as N200
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N200.P, **{
    "ramla":[34.87,31.93], "baghdad":[44.42,33.34], "fustat":[31.23,30.00], "medina":[39.61,24.47],
})
PROVINCE = N200.PROVINCE
BABYLONIA = N200.BABYLONIA
def zstep(zone, label, coords, at):
    return {"type":"border","fade":[{"zone":zone}],"add":[{"zone":zone,"certainty":"unsure","label":label,"labelAt":at,"coords":coords}],"sfx":"border"}
J = [35.25,31.95]
CONQ_STEP = zstep("judah","UNDER THE CALIPHS",PROVINCE,J)
IRAQ_STEP = zstep("babylon","CALIPHATE (IRAQ)",BABYLONIA,[45.6,31.6])
FATIMID_STEP = zstep("judah","FATIMID RULE",PROVINCE,J)
SELJUK_STEP = zstep("judah","SELJUK RULE",PROVINCE,J)
FATIMID98_STEP = zstep("judah","FATIMID AGAIN (1098)",PROVINCE,J)
def battle(at, label): return {"type":"battle","at":at,"label":label,"cert":"attested","sfx":"battle","sfxHold":1500}
PATH_ARABS = {"type":"migration","label":"Arab armies (AD 634–638)","cert":"attested",
              "path":[P["medina"],[37.5,28.0],[35.9,30.6],[35.7,31.6],P["jerusalem"]],"sfx":"migration","sfxHold":1800}
JER = P["jerusalem"]

OPENER = [
 B("The Long Map. The Story of the Jews. Umar in Jerusalem.", F,
   vis=[yr(638), fo(JER,8,["jerusalem"])], amb="desert", note="Title card."),
 B("It is the year six hundred and thirty seven, or thirty eight. The armies of a new faith from Arabia stand at Jerusalem, and the city surrenders by treaty, by later accounts to the caliph Umar himself.", A, ["theophanes","tabari","gil1992"],
   vis=[fo(JER,9,["jerusalem"])],
   claims=[["Jerusalem surrendered to the Arab Muslim armies in 637 or 638.",A,["theophanes","tabari","gil1992"]],
           ["The exact year is debated.",D,["gil1992"]]]),
 B("Under Christian rule, Jews had been barred from living in the city. Under the new rulers they come back to live there.", A, ["gil1992"],
   vis=[fo(JER,10,["jerusalem"])],
   claims=[["Jews resettled in Jerusalem under early Islamic rule.",A,["gil1992"]]]),
 B("Our last chapter ended with the Persians gone, Heraclius in the city, and a new power rising in the south.", F,
   vis=[fo([37.0,29.5],2.6,["jerusalem"])]),
 B("This chapter covers more than four hundred years: a new rule and a new status, a Dome on the mount, scholars in Baghdad and Tiberias, and a room of papers in Cairo.", F,
   vis=[fo([38.0,31.5],2.4,["jerusalem","baghdad","fustat"])]),
 B("Our witnesses are Arabic histories written down later, Christian chronicles, inscriptions, and thousands of Jewish letters kept in Cairo.", F,
   vis=[fo([33.5,31.0],4,["fustat","jerusalem"])]),
 B("It ends when a Frankish army is on its way to Jerusalem.", F,
   vis=[fo(JER,7,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,31.9],6,["jerusalem","tiberias","ramla"])]),
]
OPENER[0]["chapter"] = "The world of AD 638"

CONQUEST = [
 B("In the years after six hundred and thirty four, Arab armies, united by Islam under the caliphs of Medina, defeat the Roman forces in Syria and Palestine. In six hundred and thirty six they win a great battle at the Yarmuk.", A, ["theophanes","tabari","kennedy2004"],
   vis=[yr(636), fo([36.5,31.0],3,["jerusalem","damascus"]), PATH_ARABS, battle([35.95,32.8],"Yarmuk (AD 636)")],
   claims=[["Arab Muslim armies defeated the Romans at the Yarmuk in 636.",A,["theophanes","tabari","kennedy2004"]]]),
 B("Jerusalem holds out for a time. Its patriarch, Sophronius, had already lamented that the Saracens blocked the road to Bethlehem.", A, ["sophronius","gil1992"],
   vis=[fo(JER,10,["jerusalem","bethlehem"])],
   claims=[["Sophronius's sermon of 634 describes the Arabs blocking the road to Bethlehem.",A,["sophronius"]]]),
 B("Then the city surrenders by agreement, not by storm. Arabic histories, written down two centuries later, give the terms, and tell that the caliph Umar came in person.", A, ["tabari","baladhuri","theophanes","gil1992"],
   vis=[yr(638), fo(JER,10,["jerusalem"]), CONQ_STEP],
   claims=[["Jerusalem surrendered by treaty.",A,["theophanes","tabari","baladhuri"]],
           ["The text of Umar's covenant and the details of his visit come from later histories.",D,["gil1992"]]]),
 B("They say Umar went up to the Temple mount, then a field of ruins, and had it cleared for prayer.", T, ["tabari","gil1992"],
   vis=[fo(JER,12,["jerusalem"])],
   claims=[["Umar's visit to the Temple mount is told in later Muslim tradition.",T,["tabari","elad1995"]]]),
 B("For five hundred years, under Rome and then the Christian empire, Jews had been barred from living in Jerusalem. Now a Jewish community settles there again, south of the mount.", A, ["gil1992","mann1920"],
   vis=[fo(JER,12,["jerusalem"])],
   claims=[["A Jewish community lived in Jerusalem again from the early Islamic period.",A,["gil1992","mann1920"]]]),
 B("A Jewish letter of a later age says Umar let seventy families come from Tiberias. That is how the return was remembered; no edict from Umar survives.", T, ["gil1992"],
   vis=[fo([35.4,32.3],8,["tiberias","jerusalem"])],
   claims=[["The story of seventy families from Tiberias comes from a later Geniza letter.",T,["gil1992"]]]),
]
DHIMMA = [
 B("Under the new rule, Jews and Christians are people of the book. They are protected, may keep their faith, and must pay a poll tax, the jizya, and accept a lower place. This status is called the dhimma.", A, ["quran","cohen1994","gil1992"],
   vis=[fo([38.0,31.5],2.4,["jerusalem","damascus"])],
   claims=[["Jews and Christians under Islamic rule were protected 'dhimmis' who paid the jizya.",A,["quran","cohen1994"]]]),
 B("A text later called the Pact of Umar lists rules on dress, on new houses of prayer, and on riding horses. Many scholars think it took its classical form a century or two after Umar.", D, ["levyrubin2011","cohen1994"],
   vis=[fo([38.0,31.5],2.4,["jerusalem","damascus"])],
   claims=[["The Pact of Umar lists restrictions on non-Muslims.",A,["levyrubin2011"]],
           ["Its date and link to Umar I are disputed.",D,["levyrubin2011","cohen1994"]]]),
 B("It is not the equality of a modern state, and not a sentence of exile. Over the centuries the rules loosen and tighten, with times of calm and times of fear.", A, ["cohen1994","goitein1967"],
   vis=[fo([38.0,31.5],2.4,["jerusalem","fustat","baghdad"])],
   claims=[["The position of Jews under Islamic rule varied by time and place.",A,["cohen1994","goitein1967"]]]),
]
DOME = [
 B("The first dynasty of caliphs, the Umayyads, rules from Damascus. Around the year six hundred and ninety one, the caliph Abd al-Malik raises a shrine over the rock on the Temple mount: the Dome of the Rock.", A, ["domeinscription","grabar2006"],
   vis=[yr(691), fo(JER,12,["jerusalem","damascus"])],
   claims=[["The Dome of the Rock was built under Abd al-Malik and dated AH 72 (AD 691/692).",A,["domeinscription","grabar2006"]]]),
 B("Its inscription, in Arabic, quotes the Qur'an and speaks to Christians about Jesus. It is a new holy place of Islam, on the platform where the Temple had stood.", A, ["domeinscription","grabar2006"],
   vis=[fo(JER,13,["jerusalem"])],
   claims=[["The inscription quotes the Qur'an and addresses Christian beliefs about Jesus.",A,["domeinscription","grabar2006"]]]),
 B("In Jewish memory the rock is the foundation stone, the place of the Holy of Holies. In Muslim memory the mount and the mosque of al-Aqsa, built on its south side, are tied to the Prophet's night journey.", A, ["mishnah","elad1995","quran"],
   vis=[fo(JER,13,["jerusalem"])],
   claims=[["The Mishnah calls the rock in the Holy of Holies the foundation stone.",T,["mishnah"]],
           ["Al-Aqsa was built in the Umayyad period; Muslim tradition links the site to the night journey.",A,["elad1995","quran"]]]),
 B("The Umayyads found a new capital for the province, Ramla, on the coastal plain. A Jewish community grows there too.", A, ["gil1992"],
   vis=[yr(715), fo(P["ramla"],10,["ramla","jerusalem"])],
   claims=[["The Umayyads founded Ramla in the early eighth century; it had a Jewish community.",A,["gil1992"]]]),
 B("In the year seven hundred and fifty the Abbasids take the caliphate, and build a new capital on the Tigris, Baghdad.", A, ["kennedy2004"],
   vis=[yr(762), fo(P["baghdad"],7,["baghdad"]), IRAQ_STEP],
   claims=[["The Abbasids took power in 750 and founded Baghdad in 762.",A,["kennedy2004"]]]),
]
GEONIM = [
 B("In Iraq, the old academies of Sura and Pumbedita go on, and later move to Baghdad. Their heads, the geonim, answer questions in letters from Jews across the world, from Spain to Yemen.", A, ["brody1998","sherira"],
   vis=[fo([44.0,32.8],6.5,["sura","pumbedita","baghdad"])],
   claims=[["The geonim of Sura and Pumbedita answered legal questions from distant communities.",A,["brody1998"]]]),
 B("Through these letters, the Babylonian Talmud becomes the law of a people spread across many lands.", A, ["brody1998"],
   vis=[fo([33.0,31.0],1.6,["baghdad","fustat","jerusalem"])],
   claims=[["The geonic responsa spread the authority of the Babylonian Talmud.",A,["brody1998"]]]),
 B("The best known gaon is Saadia, head of Sura in the tenth century. He translates the Torah into Arabic and writes philosophy. Hai, at Pumbedita, is remembered as the last great gaon.", A, ["malter1921","brody1998"],
   vis=[yr(930), fo(P["sura"],8,["sura","pumbedita"])],
   claims=[["Saadia Gaon headed Sura from 928 and translated the Torah into Arabic.",A,["malter1921","brody1998"]],
           ["Hai Gaon died in 1038.",A,["brody1998"]]]),
 B("In the land itself there is also a yeshiva, first at Tiberias and later in Jerusalem. It competes with Baghdad for the loyalty of distant communities.", A, ["gil1992","mann1920"],
   vis=[fo([35.4,32.3],8,["tiberias","jerusalem"])],
   claims=[["The yeshiva of the Land of Israel sat in Tiberias and later Jerusalem.",A,["gil1992"]]]),
 B("A new movement, later called the Karaites, rejects the oral law of the rabbis and holds to the written Bible alone. Later memory names Anan son of David, in Iraq, as its founder.", A, ["rustow2008","gil1992"],
   vis=[yr(770), fo(P["baghdad"],7,["baghdad"])],
   claims=[["The Karaites rejected rabbinic oral law.",A,["rustow2008"]],
           ["Anan ben David as sole founder is a simplification.",D,["rustow2008"]]]),
 B("Karaites settle in Jerusalem and in Egypt. They and the Rabbanites argue, trade and marry, as neighbours and rivals.", A, ["rustow2008","gil1992"],
   vis=[fo([33.5,31.0],4,["jerusalem","fustat"])],
   claims=[["Karaites lived in Jerusalem and Egypt alongside Rabbanites.",A,["rustow2008","gil1992"]]]),
]
TEXT = [
 B("In Tiberias, over generations, scholars called Masoretes add vowel signs and accents to the Hebrew Bible, and write notes to guard every word.", A, ["yeivin1980"],
   vis=[yr(900), fo(P["tiberias"],10,["tiberias"])],
   claims=[["The Tiberian Masoretes created the vowel and accent signs of the Hebrew Bible.",A,["yeivin1980"]]]),
 B("Around the year nine hundred and thirty, Aaron son of Asher, of a Tiberian family of Masoretes, points and corrects a great Bible. Later named for the city where it was kept, it is called the Aleppo Codex.", A, ["aleppocodex","yeivin1980"],
   vis=[yr(930), fo(P["tiberias"],10,["tiberias"])],
   claims=[["The Aleppo Codex was pointed by Aaron ben Asher in Tiberias, c. 930.",A,["aleppocodex"]]]),
 B("In the year one thousand and eight, a scribe in Egypt copies a whole Bible from books corrected by ben Asher. Now called the Leningrad Codex, it is the oldest complete Hebrew Bible that survives.", A, ["yeivin1980"],
   vis=[yr(1008), fo(P["fustat"],8,["fustat","tiberias"])],
   claims=[["The Leningrad Codex, copied around 1008/1009, is the oldest complete Hebrew Bible manuscript.",A,["yeivin1980"]]]),
]
CAIRO = [
 B("In the year nine hundred and sixty nine, a new caliphate, the Fatimids, takes Egypt and founds Cairo beside the old town of Fustat. Soon they also rule the land and Jerusalem.", A, ["kennedy2004","gil1992"],
   vis=[yr(969), fo([33.0,31.0],4,["fustat","jerusalem"]), FATIMID_STEP],
   claims=[["The Fatimids conquered Egypt in 969 and then Palestine.",A,["kennedy2004","gil1992"]]]),
 B("In Fustat, in the synagogue later called Ben Ezra, worn papers bearing the name of God are not thrown away. They are stored in a geniza, a storeroom.", A, ["goitein1967","reif2000"],
   vis=[fo(P["fustat"],10,["fustat"])],
   claims=[["Papers were stored for centuries in the geniza of the Ben Ezra synagogue.",A,["goitein1967","reif2000"]]]),
 B("Found in modern times, the Cairo Geniza holds hundreds of thousands of fragments: letters, contracts, poems and accounts, from Spain to India. They show a people at home in the Arabic speaking world.", A, ["goitein1967","reif2000"],
   vis=[fo([33.0,30.5],2,["fustat","jerusalem","baghdad"])],
   claims=[["The Cairo Geniza holds hundreds of thousands of fragments, mostly from the tenth to thirteenth centuries.",A,["goitein1967","reif2000"]]]),
 B("Around the year one thousand, the Fatimid caliph al-Hakim turns on Christians and Jews. Churches and synagogues are destroyed, and in the year one thousand and nine the Church of the Holy Sepulchre is torn down on his order. Later he relents.", A, ["yahya","gil1992"],
   vis=[yr(1009), fo(JER,10,["jerusalem","fustat"])],
   claims=[["Al-Hakim ordered the destruction of churches and synagogues, including the Holy Sepulchre in 1009.",A,["yahya","gil1992"]]]),
 B("In the year one thousand and thirty three, a strong earthquake shakes the land and breaks parts of Jerusalem's walls. Letters from the city ask Egypt for help.", A, ["gil1992"],
   vis=[yr(1033), fo(JER,9,["jerusalem","ramla"])],
   claims=[["An earthquake in 1033 damaged Jerusalem and the land.",A,["gil1992"]]]),
]
TURKS = [
 B("In the year one thousand and seventy three, the Seljuk Turks, new masters of Baghdad, take Jerusalem from the Fatimids. Geniza letters tell of hunger, ransoms and fear, and the yeshiva leaves Jerusalem for Tyre.", A, ["gil1992","goitein1967"],
   vis=[yr(1073), fo(JER,8,["jerusalem","tyre"]), SELJUK_STEP],
   claims=[["Seljuk forces took Jerusalem around 1073.",A,["gil1992"]],
           ["The yeshiva of the land moved from Jerusalem to Tyre.",A,["gil1992"]]]),
 B("In the year one thousand and ninety eight, the Fatimids take the city back. Far away in Europe, a holy war has been preached.", A, ["gil1992","kennedy2004"],
   vis=[yr(1098), fo(JER,8,["jerusalem"]), FATIMID98_STEP],
   claims=[["The Fatimids retook Jerusalem in 1098.",A,["gil1992"]]]),
 B("From a treaty at the walls to a Dome on the mount, from letters to Baghdad to a pointed Bible in Tiberias, this people has come back to the city and lives in a wide Arabic speaking world.", A, ["gil1992","goitein1967"],
   vis=[fo([36.0,31.5],2.4,["jerusalem","tiberias","fustat","baghdad"])],
   claims=[["Jewish life flourished across the Islamic Near East in this period.",A,["gil1992","goitein1967","cohen1994"]]]),
 B("Now a Frankish army is marching toward Jerusalem. What happens when it reaches the walls? That is where our next chapter begins.", A, ["gil1992"],
   vis=[fo([33.0,34.5],2,["jerusalem"])],
   claims=[["The armies of the First Crusade reached Jerusalem in 1099, the subject of the next chapter.",A,["gil1992"]]],
   note="Teaser for the next chapter (1099 stop)."),
]
CONQUEST[0]["chapter"] = "The city surrenders"
DHIMMA[0]["chapter"] = "Protected, and lower"
DOME[0]["chapter"] = "A Dome on the mount"
GEONIM[0]["chapter"] = "Geonim and Karaites"
TEXT[0]["chapter"] = "The text, pointed"
CAIRO[0]["chapter"] = "Cairo, and a room of papers"
TURKS[0]["chapter"] = "The Turks"

PLAY = CONQUEST + DHIMMA + DOME + GEONIM + TEXT + CAIRO + TURKS
INTRO_BEATS = OPENER

DIGITS = [
    ("It is the year six hundred and thirty seven, or thirty eight.", "It is AD 637 or 638."),
    ("more than four hundred years", "more than 400 years"),
    ("In the years after six hundred and thirty four,", "In the years after AD 634,"),
    ("In six hundred and thirty six", "In AD 636"),
    ("For five hundred years,", "For 500 years,"),
    ("seventy families", "70 families"),
    ("Around the year six hundred and ninety one,", "Around AD 691,"),
    ("In the year seven hundred and fifty", "In AD 750"),
    ("Around the year nine hundred and thirty,", "Around AD 930,"),
    ("In the year nine hundred and sixty nine,", "In AD 969,"),
    ("Around the year one thousand,", "Around AD 1000,"),
    ("In the year one thousand and eight,", "In 1008,"),
    ("In the year one thousand and thirty three,", "In 1033,"),
    ("in the year one thousand and nine", "in 1009"),
    ("In the year one thousand and seventy three,", "In 1073,"),
    ("In the year one thousand and ninety eight,", "In 1098,"),
    ("in the tenth century", "in the 10th century"),
    ("two centuries later", "2 centuries later"),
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
QUICK_KEYS = [_k(t) for t in ["Then the city surrenders", "For five hundred years",
    "Under the new rule, Jews and Christians", "The first dynasty of caliphs",
    "In Iraq, the old academies", "Around the year nine hundred and thirty",
    "In Fustat, in the synagogue", "In the year one thousand and seventy three",
    "Now a Frankish army"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 15 in brief", QUICK_KEYS,
    ("Chapter Fifteen, in two minutes.", [fo([36.0,31.5],2.4)]),
    steps_map={_k("In Iraq, the old academies"): [_k("In the year seven hundred and fifty")],
               _k("In Fustat, in the synagogue"): [_k("In the year nine hundred and sixty nine")],
               _k("Now a Frankish army"): [_k("In the year one thousand and ninety eight")]},
    )
QUICK[-1]["pauseAfter"] = 2000
