"""Narration for the AD 135 stop of the Story of the Jews ("Chapter 13", Bar Kokhba): the opening film and Play,
from the last fortresses after AD 70 (Herodium, Machaerus, Masada) through the Jewish tax, Yavneh, the diaspora
revolt of 115-117, Hadrian and Aelia Capitolina, to the Bar Kokhba war (132-135/6) and the renaming of the province.
Same format and rules as build/narration_jews_70.py. Josephus tells the last forts (he was not at Masada; the last
night is his account). For the later years: Dio, Eusebius, Suetonius, the Historia Augusta (late, unsure), coins,
papyri and Bar Kokhba's own letters. Rabbinic stories (Yavneh, Akiva's star) are labelled tradition.
"""
import re
import narration_jews_1000 as N1000, narration_jews_70 as N70, narration_jews_37 as N37
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N70.P, **{
    "yavneh":[34.745,31.861], "bethar":[35.136,31.726], "hever":[35.38,31.42], "cyrene":[21.86,32.83],
    "leontopolis":[31.33,30.29], "legio":[35.18,32.60], "cyprus":[33.2,35.05], "mesopotamia":[43.5,34.2],
})
# on the map at the start of this chapter (end of Chapter 12): the province and Agrippa II's north-east
END12 = [N70.PROV44, N37.PHILIP]
PROVINCE = N37.HEROD20
PROV_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"PROVINCE OF JUDAEA","labelAt":[35.25,31.95],"coords":PROVINCE}],"sfx":"border"}
REBEL = [[34.95,31.40],[34.98,31.62],[35.08,31.80],[35.22,31.83],[35.38,31.75],[35.42,31.45],[35.38,31.25],
         [35.18,31.20],[34.95,31.40]]
REVOLT_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"PROVINCE OF JUDAEA","labelAt":[35.40,32.45],"coords":PROVINCE},
  {"zone":"judah","certainty":"unsure","label":"REBEL-HELD (APPROX.)","labelAt":[35.15,31.50],"coords":REBEL}],"sfx":"border"}
PALAESTINA_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"SYRIA PALAESTINA","labelAt":[35.25,31.95],"coords":PROVINCE}],"sfx":"border"}
EDOM = [[35.42,31.0],[35.9,30.98],[35.85,30.3],[35.45,29.95],[35.17,30.25],[35.25,30.75],[35.42,31.0]]
NABAT_STEP = {"type":"border","fade":[{"zone":"edom"}],"add":[
  {"zone":"edom","certainty":"unsure","label":"NABATAEANS","labelAt":[35.58,30.5],"coords":EDOM}],"sfx":"border"}
ARABIA_STEP = {"type":"border","fade":[{"zone":"edom"}],"add":[
  {"zone":"edom","certainty":"unsure","label":"PROVINCE OF ARABIA","labelAt":[35.58,30.5],"coords":EDOM}],"sfx":"border"}
def battle(at, label): return {"type":"battle","at":at,"label":label,"cert":"attested","sfx":"battle","sfxHold":1500}
PATH_SEVERUS = {"type":"migration","label":"Julius Severus brings troops (c. AD 133)","cert":"attested",
                "path":[P["antioch"],[35.9,34.6],P["akko"],P["caesarea"],P["bethar"]],"sfx":"migration","sfxHold":1800}

# ---------------- opening film ----------------
OPENER = [
 B("The Long Map. The Story of the Jews. Bar Kokhba.", F,
   vis=[yr(135), fo([35.235,31.777],8,["jerusalem"])], amb="desert", note="Title card."),
 B("It is about the year one hundred and thirty five. A second great revolt in the land has been crushed. Its leader, in his own letters, is Simon son of Kosiba. Later memory will call him Bar Kokhba.", A, ["dio69","eusebiushe4","bkletters"],
   vis=[fo(P["bethar"],9,["bethar","jerusalem"])],
   claims=[["The revolt led by Simon bar Kosiba was crushed in about AD 135.",A,["dio69","eusebiushe4"]],
           ["Whether the last fighting ended in 135 or 136 is debated.",D,["eck1999"]]]),
 B("Jerusalem is now a Roman colony, Aelia Capitolina, and the province is soon written as Syria Palaestina.", A, ["dio69","eck1999","weksler2020"],
   vis=[fo(P["jerusalem"],8,["jerusalem"])],
   claims=[["Jerusalem became the colony Aelia Capitolina, and the province was renamed Syria Palaestina.",A,["dio69","eck1999","weksler2020"]]]),
 B("How did the land come from a burned Temple to this? We go back, to the years just after seventy.", F,
   vis=[yr(71), fo([35.4,31.6],7,["masada","herodium","machaerus"]), NABAT_STEP]),
 B("Our last chapter ended with the House in ruins, and with Herodium, Machaerus and Masada still held by rebels.", A, ["josephuswar7"],
   vis=[fo([35.5,31.5],8.5,["herodium","machaerus","masada"])],
   claims=[["After AD 70 Herodium, Machaerus and Masada remained in rebel hands for a time.",A,["josephuswar7"]]]),
 B("Josephus will tell us the last forts, though he was not on the rock when it fell. After him, we have Roman histories, coins, papyri, letters from the caves, and later Jewish memory.", F,
   vis=[fo([35.3,31.6],6,["masada","jerusalem"])]),
 B("This chapter is sixty years without the Temple: a rock in the desert, a new kind of teaching, two more wars, and a city given another name.", F,
   vis=[fo([35.3,31.8],4.6,["jerusalem","masada","yavneh"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,31.8],4.6,["jerusalem","masada"])]),
]
OPENER[0]["chapter"] = "The world of AD 135"

FORTS = [
 B("A new Roman governor, Lucilius Bassus, takes the last forts one by one. Herodium surrenders. Machaerus, on its height east of the Dead Sea, is besieged and given up.", A, ["josephuswar7"],
   vis=[fo([35.5,31.6],9,["herodium","machaerus"]), battle(P["machaerus"],"Machaerus taken (c. AD 72)")],
   claims=[["Herodium and Machaerus fell to Lucilius Bassus before the siege of Masada.",A,["josephuswar7"]]]),
 B("Then Flavius Silva marches on the last fortress: Masada, the rock Herod built on, held by the men Josephus calls Sicarii, under Eleazar son of Yair.", A, ["josephuswar7","magness2019"],
   vis=[fo(P["masada"],11,["masada"])],
   claims=[["Flavius Silva besieged Masada, held by Eleazar son of Yair.",A,["josephuswar7"]]]),
 B("The Romans throw a wall around the rock and build camps at its foot. On the west they raise a great ramp, and bring a tower and a ram against the wall. The wall, the camps and the ramp can still be seen.", A, ["josephuswar7","magness2019","yadin1966"],
   vis=[fo(P["masada"],12,["masada"]), battle(P["masada"],"Siege of Masada")],
   claims=[["The siege wall, the camps and the western ramp at Masada survive and match Josephus's outline.",A,["josephuswar7","magness2019"]]]),
 B("Josephus, who was not there, says that when the wall was about to fall, Eleazar spoke to his people, and that they chose to die by their own hands rather than be taken. Two women and five children, he says, hid and lived to tell it.", D, ["josephuswar7","cohen1982","magness2019"],
   vis=[fo(P["masada"],13,["masada"])],
   claims=[["Josephus narrates a mass suicide on Masada after Eleazar's speech.",A,["josephuswar7"]],
           ["How the defenders died is not independently confirmed.",D,["cohen1982","magness2019"]]]),
 B("He gives a day in spring, but not the year. It was long put at seventy three; papyri found on the rock have led many to prefer seventy four.", D, ["josephuswar7","cotton1989"],
   vis=[yr(74), fo(P["masada"],11,["masada"])],
   claims=[["Masada fell in the spring of AD 73 or 74.",D,["cotton1989","magness2019"]]]),
 B("In the nineteen sixties Yigael Yadin dug the rock. Among the finds were small sherds with names written on them, one of them ben Yair. Whose name it is, no one can say.", A, ["yadin1966","magness2019"],
   vis=[fo(P["masada"],12,["masada"])],
   claims=[["Yadin excavated Masada in 1963–65 and found ostraca with names, one reading 'ben Yair'.",A,["yadin1966","magness2019"]],
           ["Whether the ostraca were lots of the last night is doubted.",D,["magness2019","cohen1982"]]]),
 B("In Egypt, on Vespasian's order, the Jewish temple at Leontopolis, a House in the diaspora older than this war, is closed.", A, ["josephuswar7"],
   vis=[fo(P["leontopolis"],7,["leontopolis","alexandria"])],
   claims=[["Vespasian had the temple of Onias at Leontopolis closed after the war.",A,["josephuswar7"]]]),
]
AFTER = [
 B("The tax that Jews had paid to the Temple is not abolished. Vespasian orders that it be paid to Jupiter on the Capitol in Rome, by Jews wherever they live.", A, ["josephuswar7","dio66"],
   vis=[fo([33.0,32.0],3.2,["jerusalem","alexandria"])],
   claims=[["After AD 70 the Temple tax was redirected to Jupiter Capitolinus as a tax on all Jews.",A,["josephuswar7","dio66"]]]),
 B("Under Domitian it is collected harshly. Suetonius saw, as a young man, an old man of ninety examined in court to see if he was a Jew. Under Nerva a coin is struck to say such false charges are over. The tax itself goes on.", A, ["suetonius","nervacoin","heemstra2010"],
   vis=[yr(96), fo([33.0,32.0],3.2,["jerusalem","alexandria"])],
   claims=[["Suetonius describes the harsh collection of the Jewish tax under Domitian.",A,["suetonius"]],
           ["Nerva's coins announce the end of false accusations under the Jewish tax.",A,["nervacoin","heemstra2010"]]]),
 B("In the land a Roman legion stays at Jerusalem. Life goes on in towns and villages, without a Temple and without a king.", A, ["josephuswar7","smallwood1976"],
   vis=[fo([35.3,32.2],5.0,["jerusalem","sepphoris","tiberias"])],
   claims=[["The Tenth Legion was stationed in Jerusalem, and Jewish life continued in the land.",A,["josephuswar7","smallwood1976"]]]),
 B("Later Jewish memory tells of a teacher, Yohanan ben Zakkai, carried out of the dying city in a coffin, who asks the Roman general for Yavneh and its sages. The story is told in more than one form, and written down much later.", T, ["bgittin"],
   vis=[fo(P["yavneh"],9,["yavneh","jerusalem"])],
   claims=[["Rabbinic tradition sets the start of a centre of teaching at Yavneh in Yohanan ben Zakkai's request.",T,["bgittin"]]]),
 B("What can be said more quietly is this. After the Temple, teachers later called rabbis begin to shape a Jewish life around law, prayer and study, without sacrifice. How wide their authority was at first is debated.", A, ["cohen1984","schwartz2001"],
   vis=[fo([35.0,31.9],6,["yavneh","jerusalem"])],
   claims=[["After 70 forms of Judaism developed that did not depend on the Temple, associated in later memory with Yavneh.",A,["cohen1984","schwartz2001"]],
           ["A single 'Council of Yavneh' that settled the Bible is a modern overstatement.",D,["cohen1984"]]]),
]
DIASPORA = [
 B("A generation later, in the last years of the emperor Trajan, while he is at war in the east, Jews rise in Cyrene, in Egypt, on Cyprus and in Mesopotamia.", A, ["dio68","eusebiushe4","pucci2005"],
   vis=[yr(116), fo([32.0,33.5],1.25,["cyrene","alexandria","cyprus"]),
        battle(P["cyrene"],"Cyrene (AD 115)"), battle(P["alexandria"],"Egypt (AD 116)"), battle(P["cyprus"],"Cyprus (AD 116)"), battle(P["mesopotamia"],"Mesopotamia (AD 116)"), ARABIA_STEP],
   claims=[["In AD 115–117 Jews rose in Cyrenaica, Egypt, Cyprus and Mesopotamia.",A,["dio68","eusebiushe4","pucci2005"]],
           ["Map: Trajan had annexed the Nabataean kingdom as the Roman province of Arabia in AD 106.",A,["dio68"]]]),
 B("The Greek and Roman writers describe slaughter and the ruin of cities. Their numbers are not counts. The papyri from Egypt are quieter and harder: fields and villages damaged, and Jewish communities in the countryside that do not recover.", A, ["dio68","cpj","pucci2005"],
   vis=[fo([30.5,30.5],3.2,["alexandria","leontopolis"])],
   claims=[["The revolt was very destructive in Egypt, Cyrenaica and Cyprus.",A,["dio68","cpj"]],
           ["Dio's casualty figures are not reliable.",D,["pucci2005"]]]),
 B("Afterwards, Dio says, no Jew may set foot on Cyprus. In the east, the general Lusius Quietus crushes the rising. Whether Judaea itself rose in these years is far less clear.", A, ["dio68","eusebiushe4","pucci2005"],
   vis=[fo([36.0,33.8],2.2,["cyprus","jerusalem"])],
   claims=[["Dio reports Jews were banned from Cyprus.",A,["dio68"]],
           ["A full war in Judaea in 115–117 is doubtful.",D,["pucci2005"]]]),
 B("Trajan dies, and Hadrian becomes emperor. By about this time a second legion is stationed in the north of the land, at Legio, near Megiddo. Rome is not leaving.", A, ["dio68","eck1999"],
   vis=[yr(117), fo(P["legio"],8,["legio","jerusalem"]), PROV_STEP],
   claims=[["Hadrian succeeded Trajan in AD 117.",A,["dio68"]],
           ["A second legion was based at Legio in the early second century.",A,["eck1999"]],
           ["The borders drawn here are approximate.",D,["smallwood1976"]]]),
]
HADRIAN = [
 B("About the year one hundred and thirty, Hadrian travels in the east. He is a builder of cities. At Jerusalem a Roman colony is planned, named for his family and for Jupiter of the Capitol: Aelia Capitolina.", A, ["dio69","weksler2020"],
   vis=[yr(130), fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Hadrian visited the region around AD 129–130 and founded the colony of Aelia Capitolina.",A,["dio69","weksler2020"]]]),
 B("Dio says the new city, with a temple to Jupiter, brought on a great war. Eusebius, a later Christian historian, puts the colony after the war, as a punishment. Coins of the colony found with coins of the revolt suggest it came first.", D, ["dio69","eusebiushe4","weksler2020"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Dio and Eusebius disagree on whether Aelia came before or after the war.",D,["dio69","eusebiushe4","weksler2020"]]]),
 B("A much later Roman book says the Jews went to war because they were forbidden to circumcise their sons. That book is not a sure witness, and whether such a ban was a cause of the war or a punishment after it is not settled.", D, ["hahadrian","schafer2003"],
   vis=[fo([35.2,31.8],7,["jerusalem"])],
   claims=[["A circumcision ban as the cause of the war rests on the Historia Augusta and later memory.",D,["hahadrian","schafer2003"]]]),
]
PRINCE = [
 B("In the year one hundred and thirty two a revolt begins in the land. Its leader is Simon son of Kosiba, who calls himself, in his letters, prince of Israel.", A, ["bkletters","eck1999"],
   vis=[yr(132), fo([35.15,31.55],8,["bethar","herodium","hebron"]), REVOLT_STEP],
   claims=[["Simon bar Kosiba led a revolt from AD 132 and styled himself prince of Israel.",A,["bkletters"]],
           ["The area the rebels held is approximate.",D,["eck1999","schafer2003"]]]),
 B("His people strike coins over Roman silver, in the old Hebrew script, with a year count of the freedom of Israel, and the words for the freedom of Jerusalem. Some show the front of the Temple.", A, ["mildenberg1984","meshorer2001"],
   vis=[fo([35.15,31.6],9,["bethar","jerusalem"])],
   claims=[["The rebels overstruck Roman coins with Hebrew legends dated to the freedom of Israel, some showing the Temple facade.",A,["mildenberg1984","meshorer2001"]]]),
 B("Later Jewish memory calls him Bar Kokhba, son of a star, after a verse in the Book of Numbers. In that telling Rabbi Akiva hails him as king and messiah, and another sage answers that grass will grow from Akiva's cheeks before the son of David comes.", T, ["ytaanit","bible"], ref="Numbers 24:17",
   vis=[fo([35.15,31.6],8,["bethar"])],
   claims=[["The name Bar Kokhba and Akiva's acclamation are rabbinic tradition.",T,["ytaanit"]]]),
 B("Whether the rebels ever held Jerusalem is not known. Their coins name it as the prize, but almost none have been found in the city.", D, ["mildenberg1984","schafer2003"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Whether Bar Kokhba took Jerusalem is disputed.",D,["mildenberg1984","schafer2003"]]]),
 B("His letters, found in caves by the Dead Sea, are not slogans. He writes as a commander, sometimes sharply. In one he asks for palm branches, citrons, myrtle and willow, for the feast of Sukkot.", A, ["bkletters","yadin1971"],
   vis=[fo(P["hever"],10,["hever","masada"])],
   claims=[["Bar Kokhba's letters show an administration at war, and one arranges the four species for Sukkot.",A,["bkletters","yadin1971"]]]),
 B("In the same cave a Jewish woman, Babatha, hid her papers: marriage contracts, deeds and lawsuits from a life under Roman law. She did not come back for them.", A, ["babatha","yadin1971"],
   vis=[fo(P["hever"],11,["hever"])],
   claims=[["The Babatha archive, dated AD 94–132, was hidden in the Cave of Letters during the revolt.",A,["babatha","yadin1971"]]]),
 B("Rome sends its best general, Julius Severus, from Britain, with troops from many provinces. Dio says Hadrian, writing to the Senate, left out the usual words that he and the army were well.", A, ["dio69","eck1999"],
   vis=[yr(133), fo([35.6,33.0],3.0,["antioch","bethar"]), PATH_SEVERUS],
   claims=[["Julius Severus was brought from Britain to crush the revolt.",A,["dio69","eck1999"]],
           ["Dio reports that Hadrian's letter omitted the usual greeting.",A,["dio69"]]]),
 B("The last fortress is Bethar, on a height south-west of Jerusalem. Eusebius says the leader died there. Jewish tradition remembers its fall on the Ninth of Av, the day of both Temples.", A, ["eusebiushe4","mishnahtaanit4"],
   vis=[yr(135), fo(P["bethar"],11,["bethar","jerusalem"]), battle(P["bethar"],"Fall of Bethar")],
   claims=[["Bethar was the last fortress of the revolt, where Bar Kokhba died, says Eusebius.",A,["eusebiushe4"]],
           ["The Mishnah remembers Bethar's fall on the Ninth of Av.",T,["mishnahtaanit4"]],
           ["The war may have ended only in AD 136.",D,["eck1999"]]]),
 B("Later memory also tells that Rabbi Akiva was put to death by the Romans for teaching the Law, and died saying the Shema, Hear O Israel.", T, ["berakhot61b"],
   vis=[fo([35.2,31.8],7,["jerusalem"])],
   claims=[["Akiva's martyrdom is told in the Talmud.",T,["berakhot61b"]]]),
]
AELIA = [
 B("Jerusalem is rebuilt as a Roman city, Aelia Capitolina. Jews, the Christian historians say, are forbidden to enter it. The House is not rebuilt.", A, ["dio69","eusebiushe4","weksler2020"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["Jerusalem was the Roman colony Aelia Capitolina.",A,["dio69","weksler2020"]],
           ["A ban on Jews entering the city is reported by Eusebius; how strict it was is debated.",D,["eusebiushe4","weksler2020"]]]),
 B("The province itself is renamed. Roman documents no longer call it Judaea, but Syria Palaestina. Why the name was chosen, no surviving decree says.", A, ["eck1999","smallwood1976"],
   vis=[fo([35.4,32.1],4.6,["jerusalem","caesarea"]), PALAESTINA_STEP],
   claims=[["The province was renamed Syria Palaestina around the end of the war.",A,["eck1999"]],
           ["The motive for the new name is debated.",D,["eck1999","smallwood1976"]]]),
 B("The land is not emptied of this people. Many have died, been sold, or fled. Others remain, above all in Galilee, and the diaspora lives on.", A, ["schwartz2001","smallwood1976"],
   vis=[fo([35.4,32.7],7,["sepphoris","tiberias"])],
   claims=[["Jewish life continued after 135, especially in Galilee.",A,["schwartz2001","smallwood1976"]],
           ["Dio's picture of near-total desolation is exaggerated.",D,["eck1999","schwartz2001"]]]),
 B("A rock in the desert had held, and fallen. A prince of Israel had struck coins and written letters. The city has another name. The people who remember the House are still here.", A, ["schwartz2001","goodman2007"],
   vis=[fo([35.3,31.8],5,["jerusalem","masada","bethar"])],
   claims=[["The Jewish people survived the defeats of 70 and 135.",A,["schwartz2001","goodman2007"]]]),
 B("In Galilee, teachers will gather what they remember of the Law. How does it become a book, the Mishnah? That is where our next chapter begins.", A, ["schwartz2001","cohen1984"],
   vis=[fo([35.4,32.8],7,["sepphoris","tiberias"])],
   claims=[["Rabbinic teaching continued in Galilee and led to the Mishnah, the subject of the next chapter.",A,["schwartz2001"]]],
   note="Teaser for the next chapter (AD 200 stop)."),
]
FORTS[0]["chapter"] = "The last forts"
AFTER[0]["chapter"] = "Life after the House"
DIASPORA[0]["chapter"] = "The diaspora in revolt"
HADRIAN[0]["chapter"] = "Hadrian, and a new city"
PRINCE[0]["chapter"] = "A prince of Israel"
AELIA[0]["chapter"] = "Aelia, and a new name"

PLAY = FORTS + AFTER + DIASPORA + HADRIAN + PRINCE + AELIA
INTRO_BEATS = OPENER

DIGITS = [
    ("about the year one hundred and thirty five", "about AD 135"),
    ("About the year one hundred and thirty,", "About AD 130,"),
    ("In the year one hundred and thirty two", "In AD 132"),
    ("the years just after seventy", "the years just after AD 70"),
    ("put at seventy three", "put at AD 73"),
    ("prefer seventy four", "prefer AD 74"),
    ("nineteen sixties", "1960s"),
    ("sixty years", "60 years"),
    ("an old man of ninety", "an old man of 90"),
    ("Two women and five children", "2 women and 5 children"),
    ("Ninth of Av", "9th of Av"),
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
QUICK_KEYS = [_k(t) for t in ["Then Flavius Silva", "Josephus, who was not there",
    "A generation later",
    "About the year one hundred", "In the year one hundred and thirty two", "Later Jewish memory calls him",
    "The last fortress is Bethar", "The province itself is renamed", "The land is not emptied",
    "In Galilee, teachers"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 13 in brief", QUICK_KEYS,
    ("Chapter Thirteen, in two minutes.", [fo([35.3,32.0],2.4)]),
    steps_map={"pl16": ["pl15"]},
    )
QUICK[-1]["pauseAfter"] = 2000
