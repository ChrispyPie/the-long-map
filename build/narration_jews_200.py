"""Narration for the AD 200 stop of the Story of the Jews ("Chapter 14", The Mishnah): the opening film and Play,
from Galilee after the Bar Kokhba war, through the patriarchs, Judah the Prince and the Mishnah (c. 200), the
Babylonian academies under the Sasanians, Dura-Europos, the Christian empire (Constantine, Julian, the law codes,
the end of the patriarchate), the two Talmuds and the synagogue floors, to the Persian capture of Jerusalem in 614
and Heraclius. The Arab conquest (637/638) is the next chapter. Same format and rules as narration_jews_135.py.
The sages' own books are edited, later works: stories about Rabbi and Antoninus, or the Sanhedrin's journeys, are
labelled tradition. The Christian accounts of 614 are hostile; their death tolls are not used.
"""
import re
import narration_jews_1000 as N1000, narration_jews_135 as N135
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N135.P, **{
    "usha":[35.15,32.80], "beitshearim":[35.129,32.705], "beitalpha":[35.430,32.516], "dura":[40.730,34.747],
    "sura":[44.45,31.88], "pumbedita":[43.78,33.35], "nehardea":[43.31,33.42], "ctesiphon":[44.58,33.09],
    "galilee2":[35.35,32.78], "babylonia":[44.2,32.6],
})
PROVINCE = N135.PROVINCE
# Babylonia, as the Kassite-era outline in data/eras/538bc.json (approximate)
BABYLONIA = [[42.4,33.4],[43.2,32.4],[44.2,31.4],[45.3,30.9],[46.5,30.25],[47.9,29.95],[48.2,30.6],[47.2,31.8],
             [46.2,32.8],[45.2,33.9],[44.0,34.3],[42.9,34.1],[42.4,33.4]]
SASANIAN_STEP = {"type":"border","fade":[{"zone":"babylon"}],"add":[
  {"zone":"babylon","certainty":"unsure","label":"SASANIAN PERSIA","labelAt":[45.6,31.6],"coords":BABYLONIA}],"sfx":"border"}
PERSIAN614_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"UNDER PERSIA (614–629)","labelAt":[35.25,31.95],"coords":PROVINCE}],"sfx":"border"}
ROMAN630_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"PALAESTINA","labelAt":[35.25,31.95],"coords":PROVINCE}],"sfx":"border"}
def battle(at, label): return {"type":"battle","at":at,"label":label,"cert":"attested","sfx":"battle","sfxHold":1500}
PATH_PERSIA = {"type":"migration","label":"Persian army (AD 613–614)","cert":"attested",
               "path":[P["ctesiphon"],[41.0,35.5],[38.5,35.2],P["damascus"],P["caesarea"],P["jerusalem"]],"sfx":"migration","sfxHold":1800}
NORTH = [35.35,32.75]

# ---------------- opening film ----------------
OPENER = [
 B("The Long Map. The Story of the Jews. The Mishnah.", F,
   vis=[yr(200), fo(NORTH,8,["sepphoris","beitshearim"])], amb="desert", note="Title card."),
 B("It is about the year two hundred. In Galilee, Rabbi Judah, called the Prince, and the sages around him have gathered the oral teaching of generations into a book in Hebrew: the Mishnah.", A, ["mishnah","stemberger1996"],
   vis=[fo(NORTH,9,["sepphoris","beitshearim"])],
   claims=[["Around AD 200 the Mishnah was completed in the circle of Judah the Prince.",A,["mishnah","stemberger1996"]],
           ["The exact year, and how the work was fixed and handed on, are debated.",D,["stemberger1996"]]]),
 B("Jerusalem is a Roman colony, and Jews may not live there. But this people is still in the land, above all in Galilee, and still in Babylonia, where they have lived since the first exile.", A, ["eusebiushe4","schwartz2001","gafni1990"],
   vis=[fo([39.5,32.6],3.2,["jerusalem","sepphoris","babylon"])],
   claims=[["Jews were barred from Aelia Capitolina after the Bar Kokhba war.",A,["eusebiushe4"]],
           ["Jewish life continued in Galilee and in Babylonia.",A,["schwartz2001","gafni1990"]]]),
 B("Our last chapter ended with a failed revolt, and a province with a new name. The story did not end there. It moved north.", F,
   vis=[yr(136), fo([35.3,32.2],6.5,["jerusalem","tiberias"])]),
 B("This chapter covers more than four hundred years: a law gathered into a book, schools in two empires, an empire that turns Christian, two Talmuds, and synagogues of paint and stone.", F,
   vis=[fo([39.5,33.0],2.6,["sepphoris","dura","babylon"])]),
 B("For this age our witnesses change. The sages' own books were edited long after; beside them stand Roman laws, a pagan historian, inscriptions, mosaics, and Christian chroniclers.", F,
   vis=[fo(NORTH,7,["sepphoris","tiberias"])]),
 B("It ends when Persians take Jerusalem, and a new army is about to come out of Arabia.", F,
   vis=[fo([37.5,32.0],3.6,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,32.4],6,["sepphoris","tiberias","jerusalem"])]),
]
OPENER[0]["chapter"] = "The world of AD 200"

NORTHL = [
 B("After the war, Galilee is where Jewish life is densest: towns and villages, farms and markets, and in time the seats of the teachers. Jerusalem is a Roman colony, closed to Jews.", A, ["schwartz2001","sivan2008","eusebiushe4"],
   vis=[yr(140), fo(NORTH,8,["sepphoris","tiberias","usha"])],
   claims=[["After 135 Galilee was the main centre of Jewish life in the land.",A,["schwartz2001","sivan2008"]],
           ["Jews were barred from Aelia.",A,["eusebiushe4"]]]),
 B("Later memory says the council of sages, the Sanhedrin, met again at Usha, then moved from town to town: to Shefar'am, to Beit She'arim, to Sepphoris, and at last to Tiberias. The route is a later telling; that the teachers gathered in this north is the solid core.", T, ["brh31","levine1989","goodblatt1994"],
   vis=[fo(NORTH,9.5,["usha","beitshearim","sepphoris","tiberias"])],
   claims=[["The journeys of the Sanhedrin from Usha to Tiberias are rabbinic tradition.",T,["brh31"]],
           ["Rabbinic teachers were active in Galilee after 135.",A,["levine1989","goodblatt1994"]]]),
 B("Over these generations, the Jews of the land have a leader whom Rome accepts: the nasi, or patriarch. Origen, a Christian scholar of the third century, writes that the Jewish ethnarch judges his people, differing little from a king.", A, ["origenafricanus","goodblatt1994"],
   vis=[fo(NORTH,8.5,["sepphoris","tiberias"])],
   claims=[["Origen describes the power of the Jewish ethnarch (patriarch) in the third century.",A,["origenafricanus"]],
           ["How much power the patriarchs had in practice is debated.",D,["goodblatt1994","schwartz2001"]]]),
 B("At Beit She'arim, a great burial ground is cut into the hillside. Inscriptions in Greek, Hebrew and Aramaic name the dead. Menorahs are carved on the walls, and so are figures from Greek myth.", A, ["avigad1976","fine2005"],
   vis=[fo(P["beitshearim"],11,["beitshearim"])],
   claims=[["The Beit She'arim catacombs hold Greek, Hebrew and Aramaic inscriptions, menorahs and mythological scenes.",A,["avigad1976","fine2005"]]]),
 B("Jews were brought here for burial from as far as Tyre, Sidon and Palmyra. The dead of this people speak more than one language.", A, ["avigad1976"],
   vis=[fo([35.6,33.4],5,["beitshearim","tyre","sidon"])],
   claims=[["Inscriptions at Beit She'arim name Jews from Tyre, Sidon, Palmyra and elsewhere.",A,["avigad1976"]]]),
]
PRINCE = [
 B("The best remembered patriarch is Judah, son of Simeon, called the Prince, or simply Rabbi. Jewish memory places him at Beit She'arim, and in his last years at Sepphoris.", T, ["levine1989","bketubot103"],
   vis=[yr(190), fo(P["sepphoris"],10,["sepphoris","beitshearim"])],
   claims=[["Judah the Prince led the Jews of the land around AD 200.",A,["levine1989","stemberger1996"]],
           ["His seats at Beit She'arim and Sepphoris are known from rabbinic tradition.",T,["bketubot103"]]]),
 B("Around the year two hundred, he and his circle complete the Mishnah: rulings and arguments in Hebrew, in six orders, on farming and feasts, on marriage, damages, the Temple and purity.", A, ["mishnah","stemberger1996"],
   vis=[yr(200), fo(P["sepphoris"],10.5,["sepphoris"])],
   claims=[["The Mishnah was redacted around AD 200 in the circle of Judah the Prince.",A,["mishnah","stemberger1996"]],
           ["The Mishnah has six orders.",A,["mishnah"]]]),
 B("It keeps the views that lost beside the ones that won, with the names of the teachers. It is not a story book, and not only a law code. It becomes the base on which later study will stand.", A, ["mishnah","stemberger1996"],
   vis=[fo(P["sepphoris"],10,["sepphoris"])],
   claims=[["The Mishnah records disputed opinions under the names of the sages.",A,["mishnah","stemberger1996"]]]),
 B("Much of it still discusses the Temple and its offerings, though the House is gone. The teaching is kept, so that it can be learned, argued and handed on.", A, ["mishnah","cohen1984","schwartz2001"],
   vis=[fo([35.3,32.3],7,["sepphoris","jerusalem"])],
   claims=[["Large parts of the Mishnah deal with the Temple and sacrifices.",A,["mishnah","stemberger1996"]]]),
 B("In the year two hundred and twelve, the emperor Caracalla makes almost every free person in the empire a Roman citizen, Jews among them. Later stories tell of a friendship between Rabbi and an emperor they call Antoninus. That is a tale, not a record.", A, ["constitutio","bavodahzarah10"],
   vis=[yr(212), fo([33.0,34.5],2.2,["sepphoris"])],
   claims=[["In AD 212 Caracalla granted Roman citizenship to nearly all free inhabitants of the empire.",A,["constitutio"]],
           ["The friendship of Rabbi and 'Antoninus' is rabbinic tradition.",T,["bavodahzarah10"]]]),
]
EAST = [
 B("East of the Euphrates, in Babylonia, Jews have lived since the first exile, more than seven hundred years. They live along the canals, in towns of their own, under a head of the exile, the exilarch.", A, ["gafni1990","sherira"],
   vis=[fo(P["babylonia"],5.5,["babylon","nehardea","sura"])],
   claims=[["A large Jewish community lived in Babylonia from the exile onward.",A,["gafni1990"]],
           ["The exilarch led the Jews of Babylonia.",A,["gafni1990","sherira"]]]),
 B("In the year two hundred and twenty four, a new Persian house, the Sasanians, overthrows the Parthian kings. The Jews of Babylonia now live under Persian rulers again.", A, ["gafni1990","sherira"],
   vis=[yr(224), fo(P["babylonia"],4.5,["ctesiphon"]), SASANIAN_STEP],
   claims=[["In AD 224 Ardashir, the first Sasanian king, defeated the last Parthian king.",A,["gafni1990"]]]),
 B("At Sura, Rav, a pupil of Rabbi Judah, opens a school. At Nehardea, Samuel teaches; when that city is wrecked in war, the school moves to Pumbedita.", A, ["bavli","sherira","gafni1990"],
   vis=[yr(230), fo(P["babylonia"],6.5,["sura","nehardea","pumbedita"])],
   claims=[["Rav and Samuel led the sages of Babylonia in the third century.",A,["bavli","gafni1990"]],
           ["The founding of the schools of Sura and Pumbedita is told in Sherira's later chronicle.",T,["sherira"]]]),
 B("So there are now two lands of teaching: Galilee under Rome, and Babylonia under Persia. They study the same Mishnah, and do not always reach the same answer.", A, ["gafni1990","stemberger1996"],
   claims=[["The sages of the land and of Babylonia both built on the Mishnah, often reaching different rulings.",A,["stemberger1996","gafni1990"]]],
   vis=[fo([39.5,32.8],2.8,["tiberias","sura","pumbedita"])]),
]
DURA = [
 B("On the Euphrates, in the frontier town of Dura-Europos, a small synagogue is rebuilt in the year two hundred and forty four, and painted from floor to ceiling with this people's stories: the Exodus, Ezekiel among the dry bones, Esther before the king.", A, ["kraeling1956","fine2005"],
   vis=[yr(244), fo(P["dura"],9,["dura"])],
   claims=[["The Dura-Europos synagogue was renovated in AD 244/245 and painted with biblical scenes.",A,["kraeling1956","fine2005"]]]),
 B("About twelve years later, the Persians take the town. The synagogue, filled with earth to strengthen the wall, lies buried until it is found in nineteen thirty two.", A, ["kraeling1956"],
   vis=[yr(256), fo(P["dura"],9.5,["dura"]), battle(P["dura"],"Dura falls (c. AD 256)")],
   claims=[["Dura-Europos fell to the Sasanians around AD 256; the synagogue was buried in the defensive embankment.",A,["kraeling1956"]]]),
]
EMPIRE = [
 B("In the fourth century, the emperor Constantine favours the Christian church. In Jerusalem he builds the great church of the Holy Sepulchre, and pilgrims begin to come.", A, ["eusebiusvc","wilken1992"],
   vis=[yr(330), fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Constantine built the Church of the Holy Sepulchre in Jerusalem.",A,["eusebiusvc","wilken1992"]]]),
 B("A pilgrim from Bordeaux, in the year three hundred and thirty three, notes that Jews come once a year to a stone near the old Temple site, anoint it, and mourn.", A, ["bordeaux","wilken1992"],
   vis=[yr(333), fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["The Bordeaux pilgrim (AD 333) saw Jews come yearly to anoint a pierced stone and lament.",A,["bordeaux"]]]),
 B("In the year three hundred and sixty three, the emperor Julian, who has turned back to the old gods, orders the Temple rebuilt. Ammianus, an officer who served him, says balls of fire burst from the foundations, and the work stops.", A, ["ammianus23"],
   vis=[yr(363), fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["Julian ordered the rebuilding of the Temple in AD 363; the work stopped.",A,["ammianus23"]]]),
 B("Some historians think an earthquake that spring explains the fire. Julian dies on campaign in Persia that summer, and the House is not rebuilt.", D, ["russell1980","ammianus23"],
   vis=[fo([39.0,32.8],2.8,["jerusalem","ctesiphon"])],
   claims=[["An earthquake in May 363 has been proposed as the cause.",D,["russell1980"]],
           ["Julian died in Persia in June 363.",A,["ammianus23"]]]),
 B("Christian emperors still treat Judaism as a lawful religion: synagogues are protected, and the Sabbath is respected in law. But the laws close in: Jews may not own Christian slaves, marry Christians, build new synagogues, or hold many offices.", A, ["cth168","linder1987"],
   vis=[yr(400), fo([35.3,32.4],6.5,["jerusalem","tiberias","sepphoris"])],
   claims=[["Roman law protected synagogues and recognised Judaism as lawful.",A,["cth168","linder1987"]],
           ["The same laws restricted Jews in marriage, slave owning, synagogue building and office.",A,["cth168","linder1987"]]]),
 B("In the year four hundred and fifteen, the patriarch Gamaliel is stripped of his rank. By four hundred and twenty nine, the office is gone, and the patriarchs' tax goes to the treasury.", A, ["cth168","goodblatt1994"],
   vis=[yr(429), fo(P["tiberias"],10,["tiberias"])],
   claims=[["Gamaliel VI was demoted in AD 415; by 429 the patriarchate had ended.",A,["cth168","goodblatt1994"]]]),
 B("Under Justinian, in the year five hundred and fifty three, a law tells the synagogues how Scripture may be read, and forbids the second teaching, the oral law. Yet in the land, Jews go on building and paving houses of prayer.", A, ["novella146","linder1987","levine2005"],
   vis=[yr(553), fo([35.4,32.6],7.5,["tiberias","beitalpha"])],
   claims=[["Justinian's Novella 146 (AD 553) regulated synagogue readings and forbade the deuterosis.",A,["novella146","linder1987"]],
           ["Synagogues continued to be built in the land in the sixth century.",A,["levine2005"]]]),
]
TALMUDS = [
 B("In Galilee, around the year four hundred, the sages' discussions of the Mishnah are gathered into the Talmud of the land of Israel. It is called the Jerusalem Talmud, though it was made mostly in Tiberias.", A, ["yerushalmi","stemberger1996"],
   vis=[yr(400), fo(P["tiberias"],10,["tiberias"])],
   claims=[["The Jerusalem Talmud was compiled in Galilee, mainly Tiberias, around AD 400.",A,["yerushalmi","stemberger1996"]]]),
 B("In Babylonia the work goes on longer. Tradition says the Babylonian Talmud was closed around the year five hundred, under Rav Ashi and Ravina; many scholars think its anonymous layers were still being written after that.", D, ["bavli","sherira","halivni2013"],
   vis=[yr(500), fo(P["babylonia"],6.5,["sura","pumbedita"])],
   claims=[["Tradition dates the closing of the Babylonian Talmud to about AD 500.",T,["sherira"]],
           ["Its final editing may have continued later.",D,["halivni2013","stemberger1996"]]]),
 B("Of the two, it is the Babylonian Talmud that later Jews everywhere will study first and longest. In this age, both are living works, west and east.", A, ["stemberger1996"],
   vis=[fo([39.5,32.8],2.8,["tiberias","sura","pumbedita"])],
   claims=[["The Babylonian Talmud became the more authoritative of the two.",A,["stemberger1996"]]]),
]
FLOORS = [
 B("This people does not live only in schools. At Sardis, in Asia Minor, a Jewish community takes over a huge hall of the city's bath complex, with donors' names set into its floor. When it became a synagogue is debated: the fourth century, or later.", A, ["magness2005","levine2005"],
   vis=[fo(P["sardis"],8,["sardis"])],
   claims=[["A large synagogue with donor inscriptions stood in the Sardis bath-gymnasium complex.",A,["levine2005"]],
           ["Its date is debated.",D,["magness2005"]]]),
 B("In the land, at Hamat Tiberias and at Sepphoris, synagogue floors show the wheel of the zodiac, and at its centre, the sun.", A, ["fine2005","weiss2005","hachlili2009"],
   vis=[fo([35.4,32.77],10.5,["tiberias","sepphoris"])],
   claims=[["Zodiac mosaics with the sun appear in the synagogues of Hamat Tiberias and Sepphoris.",A,["fine2005","weiss2005"]]]),
 B("At Beit Alpha, below Mount Gilboa, a sixth century floor is signed by the craftsmen Marianos and his son Hanina, and dated to the reign of an emperor Justin. It shows the binding of Isaac, the zodiac, and the Ark of the Law between menorahs.", A, ["sukenik1932","hachlili2009"],
   vis=[yr(520), fo(P["beitalpha"],11,["beitalpha"])],
   claims=[["The Beit Alpha mosaic names Marianos and Hanina and dates to the reign of Justin.",A,["sukenik1932"]],
           ["It shows the binding of Isaac, the zodiac and the Torah shrine.",A,["sukenik1932","hachlili2009"]]]),
 B("What the sun and the stars meant to those who prayed here is still argued. They do not make these houses any less Jewish.", D, ["fine2005","hachlili2009","levine2005"],
   vis=[fo([35.4,32.6],8,["beitalpha","tiberias","sepphoris"])],
   claims=[["The meaning of the synagogue zodiacs is debated.",D,["fine2005","hachlili2009"]]]),
]
PERSIANS = [
 B("In the early seventh century, the eastern Roman empire and Persia fight their last great war. In the year six hundred and fourteen, a Persian army takes Jerusalem after a short siege.", A, ["sebeos","strategius","theophanes","sivan2008"],
   vis=[yr(614), fo([39.0,33.5],2.6,["ctesiphon","jerusalem"]), PATH_PERSIA, PERSIAN614_STEP],
   claims=[["The Persians took Jerusalem in AD 614.",A,["sebeos","strategius","theophanes"]]]),
 B("Many are killed, churches are damaged, and the relic Christians call the True Cross is carried off to Persia.", A, ["sebeos","strategius"],
   vis=[fo(P["jerusalem"],10,["jerusalem"]), battle(P["jerusalem"],"Jerusalem taken (AD 614)")],
   claims=[["The Persians carried off the relic of the True Cross.",A,["sebeos","strategius"]],
           ["The death tolls in the chronicles are not reliable.",D,["horowitz1998"]]]),
 B("Christian writers say Jews of the land fought on the Persian side and took revenge on Christians. Their accounts are hostile, and their numbers cannot be used as counts. How far Jews took part, and what they hoped for, is hard to know.", D, ["sebeos","strategius","horowitz1998"],
   vis=[fo(P["jerusalem"],9,["jerusalem","tiberias"])],
   claims=[["Christian sources accuse Jews of siding with the Persians and of violence after the fall.",A,["sebeos","strategius"]],
           ["The extent of Jewish involvement is disputed.",D,["horowitz1998","sivan2008"]]]),
 B("The Persian hold does not last. The emperor Heraclius wins the war, and around the year six hundred and thirty he brings the Cross back to Jerusalem. Christian writers say harsh measures against the Jews followed.", A, ["theophanes","sebeos","sivan2008"],
   vis=[yr(630), fo(P["jerusalem"],8,["jerusalem"]), ROMAN630_STEP],
   claims=[["Heraclius restored the Cross to Jerusalem around AD 630.",A,["theophanes","sebeos"]],
           ["Measures against the Jews followed, according to Christian sources.",A,["theophanes","sivan2008"]]]),
 B("From Usha to Tiberias, from Sura to Pumbedita, from painted walls on the Euphrates to a zodiac on a village floor: this people has kept its law without its House.", A, ["schwartz2001","levine2005"],
   claims=[["Jewish learning and community life went on in the land and in Babylonia through late antiquity.",A,["schwartz2001","levine2005","gafni1990"]]],
   vis=[fo([39.5,32.8],2.6,["tiberias","sura","dura","beitalpha"])]),
 B("Far to the south, in Arabia, a new faith and a new army are rising. In a few years they will stand before Jerusalem. That is where our next chapter begins.", A, ["sivan2008","theophanes"],
   vis=[fo([38.0,29.5],2.4,["jerusalem"])],
   claims=[["Arab Muslim armies took Jerusalem in AD 637 or 638, the subject of the next chapter.",A,["sivan2008","theophanes"]]],
   note="Teaser for the next chapter (AD 638 stop)."),
]
NORTHL[0]["chapter"] = "After the war, the north"
PRINCE[0]["chapter"] = "Rabbi, and a book"
EAST[0]["chapter"] = "Two lands of teaching"
DURA[0]["chapter"] = "A painted house"
EMPIRE[0]["chapter"] = "A Christian empire"
TALMUDS[0]["chapter"] = "Two Talmuds"
FLOORS[0]["chapter"] = "Houses of prayer"
PERSIANS[0]["chapter"] = "The Persians"

PLAY = NORTHL + PRINCE + EAST + DURA + EMPIRE + TALMUDS + FLOORS + PERSIANS
INTRO_BEATS = OPENER

DIGITS = [
    ("It is about the year two hundred.", "It is about AD 200."),
    ("Around the year two hundred,", "Around AD 200,"),
    ("In the year two hundred and twelve,", "In AD 212,"),
    ("In the year two hundred and twenty four,", "In AD 224,"),
    ("in the year two hundred and forty four,", "in AD 244,"),
    ("nineteen thirty two", "1932"),
    ("About twelve years later", "About 12 years later"),
    ("in the year three hundred and thirty three,", "in AD 333,"),
    ("In the year three hundred and sixty three,", "In AD 363,"),
    ("In the year four hundred and fifteen,", "In AD 415,"),
    ("By four hundred and twenty nine,", "By AD 429,"),
    ("in the year five hundred and fifty three,", "in AD 553,"),
    ("around the year four hundred,", "around AD 400,"),
    ("around the year five hundred,", "around AD 500,"),
    ("In the year six hundred and fourteen,", "In AD 614,"),
    ("around the year six hundred and thirty", "around AD 630"),
    ("more than four hundred years", "more than 400 years"),
    ("more than seven hundred years", "more than 700 years"),
    ("a sixth century floor", "a 6th-century floor"),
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
QUICK_KEYS = [_k(t) for t in ["Around the year two hundred, he", "In the year two hundred and twenty four",
    "At Sura, Rav", "On the Euphrates, in the frontier", "In the year three hundred and sixty three",
    "In Galilee, around the year four hundred", "At Beit Alpha",
    "In the early seventh century", "Far to the south"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 14 in brief", QUICK_KEYS,
    ("Chapter Fourteen, in two minutes.", [fo([39.5,32.8],2.6)]),
    steps_map={_k("Far to the south"): [_k("The Persian hold")]},
    )
QUICK[-1]["pauseAfter"] = 2000
