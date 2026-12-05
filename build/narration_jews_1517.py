"""Narration for the 1517 stop of the Story of the Jews ("Chapter 17", the Ottomans arrive): the opening film and
Play, from the Mamluk centuries after 1291 (Estori ha-Parhi, the synagogue dispute of 1474, Obadiah of Bertinoro)
through the expulsions from Spain (1492) and Portugal (1497), the Ottoman conquest (1516–1517), Suleiman's walls,
the Western Wall, Safed (Karo, Alkabetz, Luria) and Tiberias (Dona Gracia and Joseph Nasi), to the eve of the
Sabbatean movement (1665, next chapter). Same rules as narration_jews_1099.py. The sultan's quip about Ferdinand
and the grant of the Western Wall by Suleiman are tradition; expulsion numbers are not used.
"""
import re
import narration_jews_1000 as N1000, narration_jews_1099 as N1099
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1099.P, **{
    "safed":[35.496,32.965], "granada":[-3.59,37.18], "salonica":[22.94,40.64], "lisbon":[-9.14,38.72],
    "marjdabiq":[37.30,36.50], "bethshean":[35.50,32.50],
})
PROVINCE = N1099.PROVINCE
zstep, J = N1099.zstep, N1099.J
OTTOMAN_STEP = zstep("judah","OTTOMAN EMPIRE",PROVINCE,J)
def battle(at, label): return {"type":"battle","at":at,"label":label,"cert":"attested","sfx":"battle","sfxHold":1500}
PATH_EXILE = {"type":"migration","label":"Exiles from Spain (1492 and after)","cert":"attested",
              "path":[P["granada"],[2.0,38.5],[9.0,39.5],[15.5,38.0],[20.0,38.5],P["salonica"],P["constantinople"],[30.0,36.0],P["safed"]],"sfx":"migration","sfxHold":1800}
JER = P["jerusalem"]
MED = [17.0,38.0]

OPENER = [
 B("The Long Map. The Story of the Jews. The Ottomans arrive.", F,
   vis=[yr(1517), fo(JER,8,["jerusalem"])], amb="desert", note="Title card."),
 B("It is the year fifteen seventeen. The Ottoman sultan Selim has destroyed the Mamluk state, and Jerusalem and the land now belong to an empire ruled from Istanbul.", A, ["finkel2005","holt1986"],
   vis=[fo([33.0,36.0],2.0,["jerusalem","constantinople"])],
   claims=[["The Ottomans conquered the Mamluk state, including the land and Egypt, in 1516–1517.",A,["finkel2005","holt1986"]]]),
 B("Twenty five years earlier, the Jews of Spain were driven out. Many of them have found a home in this same empire.", A, ["alhambradecree","ray2013"],
   vis=[fo(MED,1.2,["granada","salonica","constantinople"])],
   claims=[["The Jews were expelled from Spain in 1492; many settled in the Ottoman Empire.",A,["alhambradecree","ray2013","lewis1984"]]]),
 B("Our last chapter ended with the fall of Acre, and the land ruled from Cairo by the Mamluks.", F,
   vis=[fo([33.5,31.5],3.5,["akko","fustat"])]),
 B("This chapter covers almost three hundred years: the quiet Mamluk centuries, the great expulsions, a new empire, new walls for Jerusalem, and a town of mystics in Galilee.", F,
   vis=[fo(MED,1.2,["jerusalem","granada","safed"])]),
 B("Our witnesses are travellers' letters, Hebrew chronicles, Arabic histories, royal decrees, and the tax registers of the Ottoman state.", F,
   vis=[fo(MED,1.2,["jerusalem","constantinople"])]),
 B("It ends in the seventeenth century, when a new hope sweeps the Jewish world.", F,
   vis=[fo(JER,7,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,32.3],6,["jerusalem","safed","tiberias"])]),
]
OPENER[0]["chapter"] = "The world of 1517"

MAMLUK = [
 B("After the Crusaders are gone, the Mamluks rule the land from Cairo for more than two hundred years. Jerusalem is a small town of pilgrims and scholars, with no walls.", A, ["holt1986","peters1985"],
   vis=[yr(1300), fo(JER,9,["jerusalem","fustat"])],
   claims=[["The Mamluks ruled the land from 1291 to 1516; Jerusalem was then unwalled and small.",A,["holt1986","peters1985"]]]),
 B("Jews keep coming, a few at a time. Estori ha-Parhi, driven out of France, settles at Beth Shean and writes the first Hebrew book on the land's geography.", A, ["estori"],
   vis=[yr(1322), fo(P["bethshean"],9,["bethshean","jerusalem"])],
   claims=[["Estori ha-Parhi, expelled from France, wrote Kaftor va-Ferah in 1322.",A,["estori"]]]),
 B("In Jerusalem, a synagogue stands beside a small mosque. In the year fourteen seventy four, after a long dispute, a crowd tears it down. The sultan in Cairo orders that it may be rebuilt.", A, ["mujiraldin","peters1985"],
   vis=[yr(1474), fo(JER,12,["jerusalem"])],
   claims=[["Mujir al-Din describes the destruction of the synagogue in 1474 and the sultan's ruling.",A,["mujiraldin"]]]),
 B("In fourteen eighty eight, the Italian rabbi Obadiah of Bertinoro arrives. He writes to his father that he found about seventy Jewish families, many of them poor widows.", A, ["bertinoro"],
   vis=[yr(1488), fo(JER,11,["jerusalem"])],
   claims=[["Obadiah of Bertinoro found about seventy Jewish households in Jerusalem in 1488.",A,["bertinoro"]]]),
]
SPAIN = [
 B("In Europe, Jews have been expelled from England and from France. In Spain, riots in thirteen ninety one force thousands to be baptised.", A, ["beinart2002","ray2013"],
   vis=[yr(1391), fo([-3.0,40.0],4,["granada"])],
   claims=[["Jews were expelled from England (1290) and France (1306, 1394); the riots of 1391 in Spain led to mass conversion.",A,["beinart2002","ray2013"]]]),
 B("From fourteen seventy eight, a royal Inquisition hunts converts suspected of keeping Jewish ways in secret. Many are burned.", A, ["beinart2002"],
   vis=[yr(1478), fo([-3.0,40.0],4,["granada"])],
   claims=[["The Spanish Inquisition, founded in 1478, prosecuted converts accused of secretly practising Judaism.",A,["beinart2002"]]]),
 B("On the last day of March fourteen ninety two, in Granada, Ferdinand and Isabella order every Jew in their kingdoms to be baptised or to leave within four months.", A, ["alhambradecree","beinart2002"],
   vis=[yr(1492), fo(P["granada"],8,["granada"])],
   claims=[["The Alhambra Decree of 31 March 1492 expelled the Jews of Castile and Aragon.",A,["alhambradecree","beinart2002"]],
           ["How many left and how many converted is disputed.",D,["beinart2002"]]]),
 B("Isaac Abravanel, a scholar who served the king and queen as a financier, pleads with them to cancel the order. He fails, and goes into exile with his people.", A, ["ray2013","beinart2002"],
   vis=[fo(P["granada"],8,["granada"])],
   claims=[["Isaac Abravanel tried to have the decree revoked and left Spain in 1492.",A,["ray2013","beinart2002"]]]),
 B("Many go to Portugal. Five years later, there too, they are forced to become Christians. Others sail east, to Italy, North Africa, and the lands of the Ottoman sultan.", A, ["ray2013","beinart2002"],
   vis=[yr(1497), fo(MED,1.2,["granada","lisbon","salonica","constantinople"]), PATH_EXILE],
   claims=[["The Jews of Portugal were forcibly converted in 1497.",A,["ray2013"]],
           ["Many Spanish exiles settled in Ottoman lands.",A,["ray2013","lewis1984"]]]),
 B("Later Jewish memory gives the sultan a famous joke: that the king of Spain had made his own land poor and the sultan's rich.", T, ["capsali","lewis1984"],
   vis=[fo(P["constantinople"],7,["constantinople","salonica"])],
   claims=[["The sultan's saying about Ferdinand is a later tradition.",T,["lewis1984"]]]),
 B("At the sultan's court in Istanbul, Jewish doctors such as Moses Hamon serve the sultans themselves.", A, ["lewis1984"],
   vis=[fo(P["constantinople"],8,["constantinople"])],
   claims=[["Jewish physicians, among them Moses Hamon, served the Ottoman sultans.",A,["lewis1984"]]]),
 B("In Salonica and Istanbul the exiles build new communities, speaking their own Spanish and printing Hebrew books. They are called Sephardim, the Jews of Spain.", A, ["ray2013","lewis1984"],
   vis=[fo([26.0,40.8],5,["salonica","constantinople"])],
   claims=[["Sephardi exiles formed large communities in Salonica and Istanbul.",A,["ray2013","lewis1984"]]]),
]
OTTOMANS = [
 B("In August fifteen sixteen, at Marj Dabiq north of Aleppo, the Ottoman sultan Selim the First defeats the Mamluk army. By December Jerusalem has opened its gates, and in January Cairo falls.", A, ["finkel2005","holt1986"],
   vis=[yr(1516), fo([36.0,33.5],3,["jerusalem","damascus","fustat"]), battle(P["marjdabiq"],"Marj Dabiq (1516)"), OTTOMAN_STEP],
   claims=[["Selim I defeated the Mamluks at Marj Dabiq in 1516 and took Cairo in January 1517.",A,["finkel2005","holt1986"]]]),
 B("His son, Suleiman the Magnificent, rebuilds the walls of Jerusalem between fifteen thirty seven and fifteen forty one. Their gates still carry his name.", A, ["walls1541","peters1985"],
   vis=[yr(1541), fo(JER,12,["jerusalem"])],
   claims=[["Suleiman rebuilt the walls of Jerusalem, 1537–1541, as their inscriptions record.",A,["walls1541"]]]),
 B("The Ottoman tax registers count the people. In Jerusalem the Jewish households grow from about two hundred to over three hundred in a generation.", A, ["cohenlewis1978"],
   vis=[fo(JER,11,["jerusalem"])],
   claims=[["Ottoman tax registers record a growing number of Jewish households in Jerusalem in the sixteenth century.",A,["cohenlewis1978"]]]),
 B("In this century the western wall of the Temple mount becomes the Jews' place of prayer. A later story says Suleiman himself gave it to them.", A, ["peters1985"],
   vis=[fo(JER,13,["jerusalem"])],
   claims=[["Jewish prayer at the Western Wall is attested from the sixteenth century.",A,["peters1985"]],
           ["The story that Suleiman granted the site is tradition.",T,["peters1985"]]]),
]
SAFED = [
 B("In Galilee the hill town of Safed grows fast. Exiles from Spain weave wool and dye cloth, and scholars gather from across the Jewish world.", A, ["david1999","cohenlewis1978"],
   vis=[yr(1540), fo(P["safed"],10,["safed","tiberias"])],
   claims=[["Safed became a centre of textile work and Jewish learning in the sixteenth century.",A,["david1999","cohenlewis1978"]]]),
 B("In fifteen thirty eight, the rabbi Jacob Berab tries to revive the ancient ordination of rabbis, lost since the days of the Sanhedrin. The rabbis of Jerusalem object, and the plan fails.", A, ["david1999"],
   vis=[yr(1538), fo(P["safed"],10,["safed","jerusalem"])],
   claims=[["Jacob Berab attempted to renew rabbinic ordination in Safed in 1538.",A,["david1999"]]]),
 B("There, Joseph Karo writes the Shulchan Aruch, the Set Table, a short code of Jewish law. Printed in Venice in fifteen sixty five, it is still the guide to Jewish practice.", A, ["shulchanaruch","david1999"],
   vis=[yr(1565), fo(P["safed"],11,["safed"])],
   claims=[["Joseph Karo wrote the Shulchan Aruch in Safed; it was printed in 1565.",A,["shulchanaruch"]]]),
 B("Safed is also a town of mystics. Solomon Alkabetz writes the hymn Lekha Dodi, sung on Friday evenings to welcome the Sabbath.", A, ["scholem1941","fine2003"],
   vis=[fo(P["safed"],11,["safed"])],
   claims=[["Solomon Alkabetz of Safed wrote Lekha Dodi.",A,["scholem1941"]]]),
 B("In fifteen seventy, Isaac Luria arrives from Egypt. In two years, before he dies, he teaches a new kabbalah of exile and repair that spreads across the Jewish world.", A, ["fine2003","scholem1941"],
   vis=[yr(1570), fo(P["safed"],11,["safed"])],
   claims=[["Isaac Luria taught in Safed from 1570 until his death in 1572.",A,["fine2003"]]]),
 B("In fifteen seventy seven, a Hebrew printing press opens in Safed, the first press in the land.", A, ["david1999"],
   vis=[yr(1577), fo(P["safed"],11,["safed"])],
   claims=[["A Hebrew press operated in Safed from 1577.",A,["david1999"]]]),
 B("By the lake, Doña Gracia Mendes, a banker who had escaped the Inquisition, and her nephew Joseph Nasi obtain Tiberias from Suleiman. In fifteen sixty four its walls are rebuilt, to make a home for Jews.", A, ["josephhakohen","roth1948"],
   vis=[yr(1564), fo(P["tiberias"],10,["tiberias","safed"])],
   claims=[["Joseph Nasi received Tiberias from Suleiman and had its walls rebuilt around 1564.",A,["josephhakohen","roth1948"]],
           ["How far the plan was meant as a Jewish settlement is debated.",D,["roth1948","david1999"]]]),
]
END = [
 B("By the end of the century, wars, taxes and plague weaken Safed, and the Tiberias plan fades. But the books and prayers made in Galilee have gone out to every Jewish home.", A, ["david1999","fine2003"],
   vis=[yr(1600), fo([35.4,32.9],8,["safed","tiberias"])],
   claims=[["Safed declined from the late sixteenth century.",A,["david1999"]]]),
 B("From the ruined synagogue of Mamluk Jerusalem to the presses of Salonica and the mystics of Safed, this people, driven from the west, has found room under a new empire in the east.", A, ["ray2013","lewis1984"],
   vis=[fo(MED,1.2,["jerusalem","salonica","safed"])],
   claims=[["Many Jews found refuge in the Ottoman Empire after the expulsions.",A,["ray2013","lewis1984"]]]),
 B("In the next century, a young man from Smyrna will say that he is the Messiah, and Jews from Amsterdam to Yemen will believe him. That is where our next chapter begins.", A, ["scholem1941"],
   vis=[fo([27.14,38.42],5,["constantinople"])],
   claims=[["Sabbatai Zevi of Smyrna was proclaimed Messiah in 1665, the subject of the next chapter.",A,["scholem1941"]]],
   note="Teaser for the next chapter (1665 stop)."),
]
MAMLUK[0]["chapter"] = "The Mamluk centuries"
SPAIN[0]["chapter"] = "Out of Spain"
OTTOMANS[0]["chapter"] = "A new empire"
SAFED[0]["chapter"] = "Safed and Tiberias"
END[0]["chapter"] = "A wider world"

PLAY = MAMLUK + SPAIN + OTTOMANS + SAFED + END
INTRO_BEATS = OPENER

DIGITS = [
    ("It is the year fifteen seventeen.", "It is 1517."),
    ("Twenty five years earlier,", "25 years earlier,"),
    ("almost three hundred years", "almost 300 years"),
    ("more than two hundred years.", "more than 200 years."),
    ("In the year fourteen seventy four,", "In 1474,"),
    ("In fourteen eighty eight,", "In 1488,"),
    ("about seventy Jewish families", "about 70 Jewish families"),
    ("riots in thirteen ninety one", "riots in 1391"),
    ("On the last day of March fourteen ninety two,", "On 31 March 1492,"),
    ("Five years later,", "In 1497,"),
    ("In August fifteen sixteen,", "In August 1516,"),
    ("between fifteen thirty seven and fifteen forty one.", "between 1537 and 1541."),
    ("from about two hundred to over three hundred", "from about 200 to over 300"),
    ("in fifteen sixty five,", "in 1565,"),
    ("In fifteen seventy,", "In 1570,"),
    ("In fifteen sixty four", "In 1564"),
    ("From fourteen seventy eight,", "From 1478,"),
    ("In fifteen thirty eight,", "In 1538,"),
    ("In fifteen seventy seven,", "In 1577,"),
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
QUICK_KEYS = [_k(t) for t in ["In fourteen eighty eight", "On the last day of March",
    "Many go to Portugal", "In August fifteen sixteen", "His son, Suleiman",
    "In this century the western wall", "There, Joseph Karo", "In fifteen seventy, Isaac Luria",
    "In the next century"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 17 in brief", QUICK_KEYS,
    ("Chapter Seventeen, in two minutes.", [fo(MED,1.2)]),
    )
QUICK[-1]["pauseAfter"] = 2000
