"""Narration for the 37 BC stop of the Story of the Jews ("Chapter 11", Herod the King): the opening film
(transitionIn) and Play, from Herod's taking of Jerusalem in 37 BC to his death (conventionally 4 BC) and the
division of his kingdom among three sons. Same format and rules as build/narration_jews_63.py: one beat = one
spoken line = one mp3. Labels: attested / disputed / tradition / scene ("Imagine ...", no sources) / frame
(opening film only). Spoken text has no digits or brackets; subtitles show digits through "display".

Josephus (Antiquities 15-17, War 1-2), who for Herod drew on the courtier Nicolaus of Damascus, is the main
narrative. Buildings that still stand (the Temple platform, Caesarea's harbour, Herodium, Masada) are attested by
their stones; court killings, motives and speeches are said in Josephus's voice. The New Testament is not used.
The Herodium mausoleum (Netzer) is left disputed; the death year 4 BC is the handbook date, 1 BC a minority view.
The chapter stops at the will and the unrest of 4 BC; Archelaus's exile and the province (AD 6) are the next chapter.
"""
import re
import narration_jews_1000 as N1000, narration_jews_63 as N63
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N63.P, **{
    "caesarea":[34.892,32.501], "herodium":[35.242,31.666], "machaerus":[35.784,31.567], "rhodes":[28.227,36.435],
    "bethlehem":[35.206,31.704], "hebron":[35.10,31.53],
})
# on the map at the start of this chapter (end of Chapter 10): Pompey's smaller Judaea, Galilee, Peraea
END10 = [N63.JUDAEA63, N63.GALILEE63, N63.PERAEA63]

# Herod's kingdom in 37 BC (approximate; dashed): Judaea, Idumea, Samaria, Galilee, Peraea; not the coast
HEROD37 = [[34.55,31.10],[34.80,31.50],[34.95,31.95],[35.00,32.40],[35.15,32.62],[35.15,32.95],[35.30,33.10],
           [35.55,33.10],[35.62,32.75],[35.55,32.40],[35.62,32.30],[35.85,32.25],[35.85,31.50],[35.60,31.30],
           [35.40,30.95],[35.05,30.90],[34.55,31.10]]
HEROD37_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"HEROD'S KINGDOM","labelAt":[35.25,31.85],"coords":HEROD37}],"sfx":"border"}
# after Actium (30 BC) and the grants of 23 and 20 BC: the coast from Gaza to Caesarea, and the north-east toward Damascus
HEROD20 = [[34.25,31.25],[34.55,31.62],[34.75,32.10],[34.88,32.55],[35.10,32.62],[35.15,32.95],[35.30,33.10],
           [35.55,33.30],[35.80,33.38],[36.25,33.30],[36.72,33.00],[36.75,32.60],[36.30,32.55],[35.95,32.62],
           [35.80,32.50],[35.85,32.20],[35.85,31.50],[35.60,31.30],[35.40,30.95],[35.05,30.90],[34.60,31.05],[34.25,31.25]]
HEROD20_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"HEROD'S KINGDOM","labelAt":[35.30,32.00],"coords":HEROD20}],"sfx":"border"}
# the will, confirmed by Augustus (4 BC): three shares under Rome
ARCHELAUS = [[34.55,31.10],[34.72,31.75],[34.80,32.10],[34.88,32.55],[35.15,32.55],[35.50,32.45],[35.55,32.10],
             [35.52,31.75],[35.42,31.20],[35.30,30.95],[35.05,30.90],[34.55,31.10]]
GALILEE4 = [[35.15,32.60],[35.55,32.65],[35.62,32.90],[35.55,33.12],[35.25,33.10],[35.12,32.85],[35.15,32.60]]
PERAEA4 = [[35.58,32.30],[35.80,32.25],[35.85,31.50],[35.62,31.45],[35.57,31.90],[35.58,32.30]]
PHILIP = [[35.65,32.75],[35.62,33.05],[35.70,33.30],[36.20,33.30],[36.70,33.00],[36.75,32.60],[36.30,32.55],
          [35.95,32.70],[35.65,32.75]]
SPLIT_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"ARCHELAUS","labelAt":[35.12,31.70],"coords":ARCHELAUS},
  {"zone":"judah","certainty":"unsure","label":"ANTIPAS","labelAt":[35.38,32.88],"coords":GALILEE4},
  {"zone":"judah","certainty":"unsure","label":"ANTIPAS","labelAt":[35.72,31.90],"coords":PERAEA4},
  {"zone":"judah","certainty":"unsure","label":"PHILIP","labelAt":[36.20,32.95],"coords":PHILIP}],"sfx":"border"}

PATH_RHODES = {"type":"migration","label":"Herod sails to Octavian at Rhodes (30 BC)","cert":"attested",
               "path":[P["jerusalem"],P["joppa"],[33.6,33.4],[31.0,35.3],P["rhodes"]],"sfx":"migration","sfxHold":1800}
PATH_ACTIUM = {"type":"migration","label":"Actium, far to the west (31 BC)","cert":"attested",
               "path":[P["alexandria"],[27.0,33.6],[23.0,35.6]],"sfx":"migration","sfxHold":1500}
PATH_GRAIN = {"type":"migration","label":"Grain from Egypt","cert":"attested",
              "path":[P["alexandria"],[31.8,31.8],[33.6,32.2],P["joppa"],P["jerusalem"]],"sfx":"migration","sfxHold":1800}
PATH_FUNERAL = {"type":"migration","label":"The funeral road to Herodium","cert":"attested",
                "path":[P["jericho"],[35.36,31.72],P["herodium"]],"sfx":"migration","sfxHold":1500}

# ---------------- opening film ----------------
OPENER = [
 B("The Long Map. The Story of the Jews. Herod the King.", F,
   vis=[yr(-20), fo([35.235,31.777],10,["jerusalem"])], amb="desert", note="Title card."),
 B("It is about twenty BC. In Jerusalem, King Herod begins to rebuild the Temple, and to enlarge the courts around it. The great platform he raised can still be walked today.", A, ["josephusant15","netzer2006","roller1998"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["Herod began a great rebuilding of the Temple and its platform around 20/19 BC; its retaining walls still stand.",A,["josephusant15","netzer2006"]],
           ["Josephus gives the eighteenth year of the reign in one book and the fifteenth in the other.",D,["josephusant15","josephuswarherod","roller1998"]]]),
 B("How did this man come to hold Jerusalem, and to build like this? We go back a little, to the day he took the city.", F,
   vis=[yr(-37), fo([35.3,31.9],6,["jerusalem"])]),
 B("Our last chapter ended in thirty seven BC. Herod, named king in Rome, took Jerusalem with a Roman army, and the last Hasmonean king was put to death.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[fo(P["jerusalem"],8,["jerusalem"]), HEROD37_STEP],
   claims=[["In 37 BC Herod took Jerusalem with Roman help, and Antigonus, the last Hasmonean king, was executed.",A,["josephusant14","josephuswar","cassiusdio"]],
           ["The borders of Herod's first kingdom are approximate.",D,["schurer1973","richardson1996"]]]),
 B("He is the son of Antipater, from Idumea in the south, whose people the Hasmoneans had brought into Judaism. He has married into the Hasmonean house, and he rules at the pleasure of Rome.", A, ["josephusant14","richardson1996","grabbe2020"],
   vis=[fo([35.2,31.6],5.5,["jerusalem","hebron"])],
   claims=[["Herod was the son of Antipater, of an Idumean family brought into Judaism under the Hasmoneans, and he married the Hasmonean Mariamne.",A,["josephusant14","richardson1996","grabbe2020"]],
           ["How Jewish Herod was in the eyes of his subjects is debated by historians.",D,["richardson1996","kokkinos1998"]]]),
 B("Josephus, a Jewish historian of the next century, is our main storyteller for the court. The walls, the harbour and the palaces we can still see. We will say when the stones stand beside him, and when we have only his word.", F,
   vis=[fo([35.2,31.9],5.0,["jerusalem","masada","caesarea"])]),
 B("This chapter is his reign: the Temple, Caesarea, Herodium and Masada, his family, and the end of this king.", F,
   vis=[fo([35.2,31.9],4.6,["jerusalem","caesarea","herodium","masada"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.2,31.8],6,["jerusalem"])], note="Locked closer; Play follows with no choice in between."),
]
OPENER[0]["chapter"] = "The world of King Herod"

# ---------------- Play ----------------
KING = [
 B("In thirty seven BC Herod holds Jerusalem. The Temple of the Hasmonean age still stands. The king is in his thirties, and not yet secure.", A, ["josephusant15","josephuswarherod"],
   vis=[yr(-37), fo(P["jerusalem"],9,["jerusalem"]), HEROD37_STEP],
   claims=[["In 37 BC Herod ruled from Jerusalem as a client king of Rome.",A,["josephusant15","josephuswarherod"]]]),
 B("Josephus says he puts to death many of the leading men who had sided with Antigonus, and takes their wealth.", A, ["josephusant15"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus says Herod executed leading supporters of Antigonus and seized their property.",A,["josephusant15"]],
           ["The number, forty five in Josephus, is his figure.",D,["josephusant15","richardson1996"]]]),
 B("His wife Mariamne is of the Hasmonean house, a granddaughter of Hyrcanus. The marriage joins his power to that old blood. It will not bring peace in his house.", A, ["josephusant15","josephuswarherod","richardson1996"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Herod's wife Mariamne was a Hasmonean, granddaughter of Hyrcanus II.",A,["josephusant15","josephuswarherod"]]]),
 B("The old high priest Hyrcanus is allowed home from Babylonia, and lives at Herod's court. But the king now chooses the high priests himself, and changes them when he wishes.", A, ["josephusant15","grabbe2020"],
   vis=[fo([38.5,33.0],2.0,["jerusalem","babylon"])],
   claims=[["Hyrcanus II returned from the Parthian east to Herod's court.",A,["josephusant15"]],
           ["Herod appointed and removed high priests at will, starting with Ananel, a priest from Babylonia.",A,["josephusant15","grabbe2020"]]]),
 B("Mariamne's young brother Aristobulus is made high priest, and the people love him. Within a year he is drowned in a pool at Jericho. Josephus says it was Herod's doing.", A, ["josephusant15","josephuswarherod","netzer2001"],
   vis=[yr(-35), fo(P["jericho"],10,["jericho"])],
   claims=[["Josephus says Herod had the young high priest Aristobulus III drowned at Jericho, around 35 BC.",A,["josephusant15","josephuswarherod"]],
           ["The secret order and the motive are Josephus's account; we have no second narrative.",D,["richardson1996","grabbe2020"]]]),
]
ANTONY = [
 B("In these years the master of the Roman east is Mark Antony, and with him Cleopatra, queen of Egypt.", A, ["plutarchantony","dioaugustus"],
   vis=[fo([32.5,32.0],2.4,["alexandria","jerusalem"])],
   claims=[["Mark Antony ruled the Roman east in the 30s BC, allied with Cleopatra VII of Egypt.",A,["plutarchantony","dioaugustus"]]]),
 B("Antony gives Cleopatra lands that had been Herod's: parts of the coast, and the rich palms and balsam of Jericho. Herod must lease his own oasis back from her.", A, ["josephusant15","plutarchantony"],
   vis=[fo([35.0,31.8],6.5,["jericho","gaza","joppa"])],
   claims=[["Antony granted Cleopatra parts of Herod's territory, including the Jericho oasis, which Herod then leased.",A,["josephusant15","plutarchantony"]]]),
 B("Then, in thirty one BC, Antony and Cleopatra are defeated by Caesar's heir Octavian at Actium, far to the west. The man Herod has served has lost.", A, ["plutarchantony","dioaugustus","josephusant15"],
   vis=[yr(-31), fo([28.0,34.0],1.4,["alexandria","rhodes"]), PATH_ACTIUM],
   claims=[["Octavian defeated Antony and Cleopatra at Actium in 31 BC.",A,["plutarchantony","dioaugustus"]]]),
 B("Herod sails to Rhodes, and stands before Octavian without his crown. Josephus says he does not deny his loyalty to Antony, and offers the same loyalty now.", A, ["josephusant15","josephuswarherod"],
   vis=[yr(-30), fo([31.5,34.5],1.6,["rhodes","jerusalem"]), PATH_RHODES],
   claims=[["In 30 BC Herod met Octavian at Rhodes.",A,["josephusant15","josephuswarherod"]],
           ["The speech Josephus gives him is not a transcript.",D,["josephusant15","richardson1996"]]]),
 B("Octavian confirms him as king. When Egypt falls, he gives back Jericho, and adds the coast: Gaza, Joppa, and a small harbour called Strato's Tower.", A, ["josephusant15","josephuswarherod"],
   vis=[fo([34.8,31.9],5.5,["jericho","gaza","joppa","caesarea"]), HEROD20_STEP],
   claims=[["Octavian confirmed Herod as king and, after Egypt fell in 30 BC, returned Jericho and added Gaza, Joppa, Strato's Tower and other cities.",A,["josephusant15","josephuswarherod"]],
           ["The kingdom's borders drawn here are approximate.",D,["schurer1973","richardson1996"]]]),
 B("Before he left for Rhodes, Josephus says, Herod had the aged Hyrcanus put to death, so that no Hasmonean could be raised against him.", A, ["josephusant15","josephuswarherod"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus says Herod had Hyrcanus II executed in 30 BC.",A,["josephusant15","josephuswarherod"]]]),
 B("A year later, he has Mariamne herself put to death, on a charge Josephus thinks was false, and then grieves for her. Her mother soon follows her.", A, ["josephusant15","josephuswarherod","grabbe2020"],
   vis=[yr(-29), fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus says Herod executed Mariamne around 29 BC, and later her mother Alexandra.",A,["josephusant15","josephuswarherod"]],
           ["The palace psychology in Josephus is not independently confirmed.",D,["grabbe2020","richardson1996"]]]),
]
BUILDER = [
 B("Now, secure under Octavian, who becomes the emperor Augustus, Herod builds, in the land and beyond it, on a scale no Jewish ruler had attempted.", A, ["josephusant15","netzer2006","roller1998"],
   vis=[fo([35.2,31.9],4.6,["jerusalem","caesarea","samaria","herodium","masada"])],
   claims=[["Herod's building programme was the largest of any ruler of Judaea.",A,["netzer2006","roller1998"]]]),
 B("He rebuilds Samaria, and names it Sebaste, from the Greek for Augustus. A temple to the emperor rises on the hill, and loyal veterans are settled there.", A, ["josephusant15","netzer2006"],
   vis=[yr(-27), fo(P["samaria"],10,["samaria"])],
   claims=[["Herod refounded Samaria as Sebaste, with a temple to Augustus whose podium survives.",A,["josephusant15","netzer2006"]]]),
 B("In Jerusalem he builds a palace on the western hill, guarded by three great towers, named for his brother Phasael, his friend Hippicus, and Mariamne.", A, ["josephuswarherod","netzer2006"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Josephus describes Herod's palace and three towers, Phasael, Hippicus and Mariamne.",A,["josephuswarherod"]],
           ["The base of one tower survives in today's Citadel; which of the three it was is not certain.",D,["netzer2006"]]]),
 B("At the north-west corner of the Temple mount he rebuilds a fortress, and calls it Antonia, after Antony, a name from before Actium that it keeps.", A, ["josephusant15","netzer2006"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Herod rebuilt the fortress at the Temple's north-west corner and named it Antonia after Mark Antony.",A,["josephusant15","netzer2006"]]]),
 B("Josephus also tells of a theatre and games near Jerusalem, and of trophies some saw as images, a thing the Law forbids. Herod has the trophies stripped to show they are only wood.", A, ["josephusant15","richardson1996"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Josephus says Herod built a theatre and held games near Jerusalem, and that trophies there caused protest as supposed images.",A,["josephusant15"]],
           ["Archaeology of Herod's Jerusalem theatre is thin.",D,["netzer2006","richardson1996"]]]),
 B("In a famine, in the thirteenth year of the reign, Josephus says, Herod melts down the gold and silver of his palace, buys grain from Egypt, and feeds the land.", A, ["josephusant15","richardson1996"],
   vis=[yr(-25), fo([33.0,31.6],3.0,["alexandria","jerusalem"]), PATH_GRAIN],
   claims=[["Josephus describes a severe famine around 25 BC, met by Herod with grain bought from Egypt.",A,["josephusant15"]],
           ["Its scale and the turn in public feeling are Josephus's telling.",D,["josephusant15","richardson1996"]]]),
 B("Augustus gives him more land in the north-east, toward Damascus: Trachonitis, Batanea and Auranitis, wild country, to be kept quiet.", A, ["josephusant15","josephuswarherod"],
   vis=[yr(-23), fo([36.1,32.9],5.5,["damascus","paneas"])],
   claims=[["Augustus granted Herod Trachonitis, Batanea and Auranitis around 23 BC, and later the area of Paneas.",A,["josephusant15","josephuswarherod"]]]),
 B("Later, Josephus says, Herod settles there Jewish families from Babylonia, under a leader named Zamaris, to guard the roads.", A, ["josephusant17","richardson1996"],
   vis=[fo([36.1,32.9],6,["damascus"])],
   claims=[["Josephus says Herod settled Babylonian Jews under Zamaris in Batanea.",A,["josephusant17"]]]),
]
TEMPLE = [
 B("And in about twenty BC, in what Josephus calls the eighteenth year of the reign, Herod begins the greatest work of all: a new Temple.", A, ["josephusant15","roller1998"],
   vis=[yr(-20), fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Herod began rebuilding the Temple around 20/19 BC.",A,["josephusant15","roller1998"]],
           ["The War gives the fifteenth year instead; the two counts are reconciled in different ways.",D,["josephuswarherod","roller1998"]]]),
 B("The mount is enlarged on every side, held up by massive retaining walls of great dressed stones. Parts of those walls stand today; the Western Wall is one of them.", A, ["netzer2006","josephusant15"],
   vis=[fo(P["jerusalem"],13,["jerusalem"])],
   claims=[["Herod enlarged the Temple platform with massive retaining walls; the Western Wall is part of them.",A,["netzer2006","josephusant15"]]]),
 B("Josephus says a thousand priests are trained as masons and carpenters, so that only priests build the holy house itself.", A, ["josephusant15"],
   vis=[fo(P["jerusalem"],13,["jerusalem"])],
   claims=[["Josephus says priests were trained to build the sanctuary itself.",A,["josephusant15"]]]),
 B("The house itself, he says, is finished in a year and a half, the courts and porticoes in eight years. Building on the mount goes on long after the king is dead.", A, ["josephusant15","josephusant20"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Josephus says the sanctuary took eighteen months and the porticoes eight years.",A,["josephusant15"]],
           ["Work on the Temple complex went on into the 60s AD.",A,["josephusant20"]]]),
 B("Along the south runs a great royal portico. Later rabbis will remember: whoever has not seen Herod's building has never seen a beautiful building.", T, ["talmudbababatra","netzer2006"],
   vis=[fo(P["jerusalem"],13,["jerusalem"])],
   claims=[["The Royal Stoa ran along the southern side of the platform.",A,["josephusant15","netzer2006"]],
           ["The saying is from the Babylonian Talmud, written down centuries later.",T,["talmudbababatra"]]]),
 B("Josephus adds a pious memory: that it rained only at night while the Temple was built, so the work was never held up.", T, ["josephusant15"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Josephus's report that rain fell only by night during the work is his pious tradition.",T,["josephusant15"]]]),
]
COAST = [
 B("On the coast, at Strato's Tower, he builds a new city, and names it Caesarea, for Caesar Augustus.", A, ["josephusant15","josephuswarherod","raban2009"],
   vis=[yr(-22), fo(P["caesarea"],10,["caesarea"])],
   claims=[["Herod founded Caesarea on the site of Strato's Tower, from about 22 BC.",A,["josephusant15","josephuswarherod"]]]),
 B("Its harbour, Sebastos, is built out into the open sea, with great blocks of concrete that set under water. Divers have found them on the sea floor.", A, ["raban2009","netzer2006"],
   vis=[fo(P["caesarea"],11,["caesarea"])],
   claims=[["Caesarea's harbour was built with hydraulic concrete set under water; its remains have been excavated underwater.",A,["raban2009","netzer2006"]]]),
 B("Above the harbour, facing the sea, stands a temple to Rome and Augustus. The king who rebuilt the house of the God of Israel also built a house for the emperor.", A, ["josephusant15","josephuswarherod","netzer2006"],
   vis=[fo(P["caesarea"],11,["caesarea"])],
   claims=[["A temple to Roma and Augustus stood above Caesarea's harbour.",A,["josephusant15","netzer2006"]]]),
 B("He opens the city with games in the Roman manner. To many of his own people this is the way of the nations. To Rome, he is a loyal friend.", A, ["josephusant16","richardson1996"],
   vis=[yr(-10), fo(P["caesarea"],10,["caesarea"])],
   claims=[["Josephus describes the dedication of Caesarea with games, usually dated 10/9 BC.",A,["josephusant16"]],
           ["The exact years of the building and the dedication are discussed.",D,["roller1998","richardson1996"]]]),
 B("Beyond his land he gives gifts to Greek cities: colonnades, temples, even help for the games at Olympia. He is a Jewish king, and a king of the Augustan world.", A, ["josephuswarherod","josephusant16","roller1998"],
   vis=[fo([33.0,34.0],1.8,["tyre","sidon","rhodes","antioch"])],
   claims=[["Josephus lists Herod's gifts to many cities outside his kingdom, including Olympia.",A,["josephuswarherod","josephusant16"]]]),
]
FORTS = [
 B("South-east of Bethlehem he shapes a hill into a great cone, with a round palace on top and another below. He names it Herodium, after himself.", A, ["josephusant15","josephuswarherod","netzer2006"],
   vis=[fo(P["herodium"],11,["herodium","bethlehem"])],
   claims=[["Herod built the palace-fortress of Herodium on an artificial cone.",A,["josephusant15","netzer2006"]]]),
 B("On the rock of Masada, above the Dead Sea, he builds palaces, storerooms and huge cisterns, with a palace hanging on terraces down the northern cliff.", A, ["josephuswarherod","netzer1991","magness2019"],
   vis=[fo(P["masada"],11,["masada"])],
   claims=[["Herod built palaces, storerooms and cisterns at Masada, including the terraced northern palace; they have been excavated.",A,["netzer1991","magness2019"]],
           ["Josephus says Herod built it as a refuge from his own people or from Cleopatra; the motive is his.",D,["josephuswarherod","magness2019"]]]),
 B("Across the Jordan he rebuilds Machaerus, and at Jericho he adds new winter palaces, with gardens and pools, beside those of the Hasmoneans.", A, ["josephuswarherod","netzer2001"],
   vis=[fo([35.6,31.7],7,["machaerus","jericho"])],
   claims=[["Herod rebuilt Machaerus and added palaces at Jericho, next to the Hasmonean ones.",A,["josephuswarherod","netzer2001"]]]),
 B("His coins show anchors, horns of plenty, and a helmet, but never his own face. On this point, at least, he keeps the Law.", A, ["meshorer2001"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Herod's coins carry symbols such as anchors and cornucopias, never a human portrait.",A,["meshorer2001"]]]),
]
HOUSE = [
 B("The same years that raise the Temple and Caesarea tear the king's house apart. For this we have, almost only, Josephus.", A, ["josephusant16","grabbe2020"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Herod's family conflicts are known almost entirely from Josephus.",A,["grabbe2020","kokkinos1998"]]]),
 B("Mariamne's sons, Alexander and Aristobulus, are raised in Rome as princes. When they come home, the court splits around them and around Antipater, Herod's eldest son by an earlier wife.", A, ["josephusant16","kokkinos1998"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Alexander and Aristobulus, Mariamne's sons, were educated in Rome; Antipater was Herod's son by his first wife Doris.",A,["josephusant16","kokkinos1998"]]]),
 B("Charges of plots follow, and trials. Augustus himself tries to make peace between father and sons.", A, ["josephusant16"],
   vis=[fo([33.0,34.0],1.6,["jerusalem"])],
   claims=[["Josephus says Augustus reconciled Herod with his sons for a time.",A,["josephusant16"]]]),
 B("In the end, in about seven BC, Herod has Alexander and Aristobulus strangled at Sebaste, the city where he had married their mother.", A, ["josephusant16","josephuswarherod"],
   vis=[yr(-7), fo(P["samaria"],10,["samaria"])],
   claims=[["Josephus says Herod had Alexander and Aristobulus executed at Sebaste around 7 BC.",A,["josephusant16","josephuswarherod"]]]),
 B("Then Antipater too is accused, of plotting to poison his father, and is put in chains.", A, ["josephusant17","josephuswarherod"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus says Antipater was tried and imprisoned for plotting against Herod.",A,["josephusant17","josephuswarherod"]]]),
]
END = [
 B("Near the end, Josephus says, a golden eagle is set over a great gate of the Temple. Two teachers of the Law, Judas and Matthias, urge their students to pull it down.", A, ["josephusant17","josephuswarherod"],
   vis=[yr(-4), fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Josephus says students of the teachers Judas and Matthias pulled down a golden eagle from a Temple gate.",A,["josephusant17","josephuswarherod"]]]),
 B("They cut it down in the light of day. The king, already very ill, has the teachers and the young men burned alive.", A, ["josephusant17","josephuswarherod"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Josephus says Herod had the leaders burned alive.",A,["josephusant17","josephuswarherod"]]]),
 B("The builder of the house is also the man who set a figure over its gate. Both belong to his memory.", A, ["richardson1996","grabbe2020"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Herod's reign combined the Temple's rebuilding with Roman and Hellenistic honours that offended many Jews.",A,["richardson1996","grabbe2020"]]]),
 B("Five days before his own death, Josephus says, Herod has Antipater put to death.", A, ["josephusant17","josephuswarherod"],
   vis=[fo(P["jericho"],9,["jericho"])],
   claims=[["Josephus says Antipater was executed five days before Herod died.",A,["josephusant17","josephuswarherod"]]]),
 B("Herod dies at Jericho, after a long and painful illness, usually dated to four BC. Some scholars argue for a few years later.", A, ["josephusant17","schurer1973"],
   vis=[fo(P["jericho"],10,["jericho"])],
   claims=[["Herod died at Jericho.",A,["josephusant17","josephuswarherod"]],
           ["The usual date is 4 BC; a minority puts his death in 1 BC.",D,["schurer1973","filmer1966","steinmann2009"]]]),
 B("His body is carried in a great procession to Herodium, and buried there, Josephus says.", A, ["josephusant17","josephuswarherod"],
   vis=[fo([35.35,31.75],9,["jericho","herodium"]), PATH_FUNERAL],
   claims=[["Josephus says Herod was buried at Herodium.",A,["josephusant17","josephuswarherod"]]]),
 B("In two thousand seven, the archaeologist Ehud Netzer found a royal tomb on the slope of Herodium, and said it was Herod's. Others doubt it.", D, ["netzer2010","patrich2015"],
   vis=[fo(P["herodium"],12,["herodium"])],
   claims=[["Netzer identified a mausoleum found on Herodium's slope in 2007 as Herod's tomb.",A,["netzer2010"]],
           ["Patrich and Arubas argue it is not Herod's tomb.",D,["patrich2015"]]]),
 B("He leaves a will, and Augustus confirms it. The land is not given to one son. Archelaus is to rule Judaea, Samaria and Idumea, though not as king.", A, ["josephusant17","josephuswarherod","schurer1973"],
   vis=[fo([35.6,32.2],4.6,["jerusalem","samaria"]), SPLIT_STEP],
   claims=[["Augustus confirmed Herod's will: Archelaus received Judaea, Samaria and Idumea as ethnarch.",A,["josephusant17","josephuswarherod"]],
           ["The borders drawn here are approximate.",D,["schurer1973"]]]),
 B("Antipas is to have Galilee and the land beyond the Jordan. Philip is to have the north-east, toward Damascus.", A, ["josephusant17","josephuswarherod","schurer1973"],
   vis=[fo([35.8,32.5],4.6,["sepphoris","paneas"])],
   claims=[["Antipas received Galilee and Peraea, and Philip the north-eastern lands, each as tetrarch.",A,["josephusant17","schurer1973"]]]),
 B("The land is not quiet. There is fighting in the Temple courts and risings in the country, until the Roman governor of Syria, Varus, marches south and crushes them.", A, ["josephusant17","josephuswarherod","smallwood1976"],
   vis=[fo([35.6,32.5],4.0,["jerusalem","sepphoris","damascus"])],
   claims=[["After Herod's death there were risings, put down by Varus, the Roman governor of Syria.",A,["josephusant17","josephuswarherod","smallwood1976"]],
           ["Josephus's figure of two thousand crucified is his.",D,["josephusant17","smallwood1976"]]]),
 B("A king not of the old house has held this land for more than thirty years. He leaves a Temple still being finished, a harbour named for Caesar, and a kingdom cut in three, under Rome.", A, ["richardson1996","grabbe2020"],
   vis=[fo([35.3,31.9],4.8,["jerusalem","caesarea","herodium"])],
   claims=[["Herod reigned from 37 BC until his death, conventionally 4 BC; the Temple works continued after him.",A,["richardson1996","grabbe2020"]]]),
 B("What will become of those three shares, and of this people under the emperors? That is where our next chapter begins.", A, ["josephusant17","smallwood1976"],
   vis=[fo(P["jerusalem"],7,["jerusalem"])],
   claims=[["The division of Herod's kingdom leads to Roman direct rule of Judaea, the subject of the next chapter.",A,["josephusant17","smallwood1976"]]],
   note="Teaser for the next chapter (AD 70 stop)."),
]
KING[0]["chapter"] = "A king at Rome's pleasure"
ANTONY[0]["chapter"] = "Antony, Cleopatra, Actium"
BUILDER[0]["chapter"] = "The builder"
TEMPLE[0]["chapter"] = "The Temple"
COAST[0]["chapter"] = "Caesarea"
FORTS[0]["chapter"] = "Herodium and Masada"
HOUSE[0]["chapter"] = "The house consumes itself"
END[0]["chapter"] = "The eagle, the death, the will"

PLAY = KING + ANTONY + BUILDER + TEMPLE + COAST + FORTS + HOUSE + END
INTRO_BEATS = OPENER

DIGITS = [
    ("about twenty BC", "about 20 BC"),
    ("thirty seven BC", "37 BC"),
    ("thirty one BC", "31 BC"),
    ("seven BC", "7 BC"),
    ("four BC", "4 BC"),
    ("two thousand seven", "2007"),
    ("thirteenth year", "13th year"),
    ("eighteenth year", "18th year"),
    ("eight years", "8 years"),
    ("thirty years", "30 years"),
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
QUICK_KEYS = [_k(t) for t in ["In thirty seven BC Herod holds", "Then, in thirty one BC",
    "Octavian confirms him", "A year later, he has Mariamne", "And in about twenty BC",
    "The mount is enlarged", "On the coast, at Strato's Tower", "Above the harbour", "On the rock of Masada",
    "In the end, in about seven BC", "Herod dies at Jericho", "He leaves a will",
    "What will become of"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 11 in brief", QUICK_KEYS,
    ("Chapter Eleven, in two minutes.", [fo([35.3,32.0],2.4)]),
    )
QUICK[-1]["pauseAfter"] = 2000
