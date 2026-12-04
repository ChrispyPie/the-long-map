"""Narration for the 63 BC stop of the Story of the Jews ("Chapter 10", Rome arrives / Pompey at Jerusalem):
the opening film (transitionIn) and Play, from the death of Queen Salome Alexandra (traditionally 67 BC) to
Herod's taking of Jerusalem with a Roman army in 37 BC. Same format and rules as build/narration_jews_167.py:
one beat = one spoken line = one mp3. Labels: attested / disputed / tradition / scene ("Imagine ...", no sources)
/ frame (opening film only). Spoken text has no digits or brackets; subtitles show digits through "display".

Josephus (Antiquities 13-14, War 1) is the main narrative; where a Roman text (Cicero, Dio, Diodorus, Strabo,
Plutarch), a coin, or the Psalms of Solomon stands beside him the line is attested; vivid details only he tells
(numbers, speeches, motives) are said in his voice or labelled disputed. Whether Pompey took the Temple treasure
is left as a disagreement (Josephus and Cicero against Dio). The Psalms of Solomon's reading of the blow as
judgement is tradition. The chapter ends at 37 BC, on the teaser for Herod's reign (the next chapter).
"""
import re
import narration_jews_1000 as N1000, narration_jews_167 as N167
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N167.P, **{
    "jericho":[35.444,31.856], "petra":[35.444,30.329], "alexandrium":[35.461,32.096],
    "sepphoris":[35.279,32.753], "masada":[35.354,31.316], "pelusium":[32.55,31.05],
    "dor":[34.9175,32.6175], "bethshean":[35.50,32.50], "gadara":[35.682,32.655], "amathus":[35.61,32.18],
    "carrhae":[39.03,36.87],
})
JUDAEA_END9 = N167.JUDAEA   # on the map at the start of this chapter (end of Chapter 9)

# the late Hasmonean kingdom before 63 BC (approximate; dashed): the hills, the coast, Galilee, Idumea, the east bank
HASMONEAN = [[34.25,31.25],[34.50,31.70],[34.75,32.15],[34.90,32.70],[35.05,33.00],[35.55,33.20],[35.80,33.05],
             [35.95,32.70],[36.00,32.10],[35.90,31.45],[35.60,31.00],[35.15,30.95],[34.60,31.05],[34.25,31.25]]
HASMONEAN_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"HASMONEAN KINGDOM","labelAt":[35.25,31.95],"coords":HASMONEAN}],"sfx":"border"}
# after Pompey's settlement (63 BC): Judaea with Idumea, Galilee, and Peraea east of the Jordan; coast and Greek cities gone
JUDAEA63 = [[34.95,32.05],[35.40,32.10],[35.52,31.75],[35.42,31.20],[35.10,31.05],[34.80,31.25],[34.85,31.70],[34.95,32.05]]
GALILEE63 = [[35.15,32.60],[35.50,32.68],[35.62,32.90],[35.55,33.15],[35.25,33.10],[35.12,32.85],[35.15,32.60]]
PERAEA63 = [[35.58,32.30],[35.80,32.25],[35.85,31.75],[35.62,31.55],[35.57,31.90],[35.58,32.30]]
SETTLE_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"people","label":"JUDAEA","labelAt":[35.15,31.62],"coords":JUDAEA63},
  {"zone":"judah","certainty":"people","label":"GALILEE","labelAt":[35.38,32.88],"coords":GALILEE63},
  {"zone":"judah","certainty":"people","label":"PERAEA","labelAt":[35.71,31.95],"coords":PERAEA63}],"sfx":"border"}

PATH_POMPEY = {"type":"migration","label":"Pompey marches south (63 BC)","cert":"attested",
               "path":[P["damascus"],[35.62,32.75],P["alexandrium"],P["jericho"],P["jerusalem"]],"sfx":"migration","sfxHold":2200}
PATH_CAPTIVES = {"type":"migration","label":"Aristobulus taken to Rome","cert":"attested",
                 "path":[P["jerusalem"],P["joppa"],[33.5,33.6],[29.0,35.4],[24.0,36.6]],"sfx":"migration","sfxHold":1600}
PATH_PARTHIANS = {"type":"migration","label":"The Parthians come west (40 BC)","cert":"attested",
                  "path":[[39.8,36.2],[37.5,35.0],P["damascus"],[35.62,32.75],P["jerusalem"]],"sfx":"migration","sfxHold":2000}
PATH_FLIGHT = {"type":"migration","label":"Herod's flight (40 BC)","cert":"attested",
               "path":[P["jerusalem"],P["masada"],P["petra"],P["pelusium"],P["alexandria"],[26.0,34.5]],"sfx":"migration","sfxHold":2000}

# ---------------- opening film ----------------
OPENER = [
 B("The Long Map. The Story of the Jews. Rome arrives.", F,
   vis=[yr(-63), fo([35.235,31.777],9,["jerusalem"])], amb="desert", note="Title card."),
 B("It is sixty three BC. One party in Jerusalem has opened the city to a Roman army. The other holds the Temple mount, and will not come down.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["In 63 BC the party of Hyrcanus admitted Pompey to the city, while the party of Aristobulus held the Temple and was besieged.",A,["josephusant14","josephuswar","cassiusdio"]]]),
 B("How did a free Jewish kingdom come to this? To find out, we go back a little, to the house our last chapter left upon the throne.", F,
   vis=[yr(-76), fo([35.3,31.9],4.5,["jerusalem"])]),
 B("The heirs of the Maccabees had made themselves kings as well as high priests. They had taken the coast and lands across the Jordan, and the kingdom stood in its own name.", A, ["josephusant14","schurer1973","grabbe2020"],
   vis=[fo([35.25,31.95],4.0,["jerusalem","gaza","samaria","bethshean"]), HASMONEAN_STEP],
   claims=[["The later Hasmoneans ruled as kings and high priests over a kingdom that included the coast, Idumea, Galilee and lands east of the Jordan.",A,["josephusant14","schurer1973","grabbe2020"]],
           ["The kingdom's borders here are approximate.",D,["schurer1973","atkinson2016"]]]),
 B("Then a queen ruled in Jerusalem: Salome Alexandra, called Shelamzion. When she died, she left two sons. The elder was Hyrcanus. The younger, Aristobulus.", A, ["josephusant14","atkinson2012","grabbe2020"],
   vis=[fo(P["jerusalem"],8,["jerusalem"])],
   claims=[["Queen Salome Alexandra ruled after her husband, and left two sons, Hyrcanus and Aristobulus. Her death is usually dated to 67 BC.",A,["josephusant14","atkinson2012","grabbe2020"]]]),
 B("The brothers fought for the kingdom and the high priesthood. Far to the north, Rome had come into Syria, and in the end both of them would look to Rome.", A, ["josephusant14","cassiusdio","sharon2017"],
   vis=[fo([36.0,33.6],2.6,["damascus","antioch","jerusalem"])],
   claims=[["Hyrcanus and Aristobulus fought over the kingship, and both appealed to Rome's generals in Syria.",A,["josephusant14","cassiusdio","sharon2017"]]]),
 B("Our main storyteller here is Josephus, a Jewish historian of the next century. We will say when a Roman writer, a coin, or a Jewish poem of the time stands beside him, and when we have only his word.", F,
   vis=[fo([35.3,32.0],4.0,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.2,31.8],6,["jerusalem"])], note="Locked closer; Play follows with no choice in between."),
]
OPENER[0]["chapter"] = "The world of 63 BC"

# ---------------- Play ----------------
HOUSE = [
 B("After the queen's death, in sixty seven BC, her elder son Hyrcanus is high priest, and for a short time he is king as well.", A, ["josephusant14","josephuswar"],
   vis=[yr(-67), fo(P["jerusalem"],8,["jerusalem"]), HASMONEAN_STEP],
   claims=[["After Salome Alexandra's death, Hyrcanus II was high priest and briefly king.",A,["josephusant14","josephuswar"]],
           ["Josephus's own dates for these months do not line up cleanly; 67 BC is the usual reckoning.",D,["josephusant14","schurer1973"]]]),
 B("Hyrcanus's younger brother, Aristobulus, raises an army. They meet near Jericho. Many of Hyrcanus's men go over, and Hyrcanus gives up the kingdom.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["jericho"],8,["jericho","jerusalem"]),
        {"type":"battle","at":P["jericho"],"label":"Near Jericho (67 BC)","cert":"attested","sfx":"battle","sfxHold":1400}],
   claims=[["Aristobulus defeated Hyrcanus near Jericho and took the kingship.",A,["josephusant14","josephuswar"]],
           ["The size of the armies and the number who deserted are Josephus's figures only.",D,["josephusant14"]]]),
 B("In the oasis of Jericho, archaeologists have found the winter palaces of this royal house, with pools and gardens below the desert hills.", A, ["netzer2001"],
   vis=[fo(P["jericho"],10,["jericho"])],
   claims=[["Hasmonean winter palaces with pools have been excavated at Jericho.",A,["netzer2001"]]]),
 B("The brothers make peace at the Temple. Aristobulus is to be king and high priest. Hyrcanus is to live as a private man.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])]),
 B("It does not last. Antipater, a leading man of Idumea in the south, and a friend of Hyrcanus, urges him not to accept the loss.", A, ["josephusant14","josephuswar","sharon2017"],
   vis=[fo([35.0,31.4],6.5,["hebron","jerusalem"])],
   claims=[["Antipater, an Idumean notable, backed Hyrcanus against Aristobulus.",A,["josephusant14","josephuswar"]],
           ["Josephus's picture of Antipater's motives comes partly from a writer at the court of Antipater's son, Herod, and is read with care.",D,["sharon2017","grabbe2020"]]]),
 B("Antipater takes Hyrcanus south to Petra, to Aretas, king of the Nabataeans, and promises him land if he will restore Hyrcanus.", A, ["josephusant14","josephuswar"],
   vis=[fo([35.4,30.9],5.0,["petra","jerusalem"])]),
 B("Aretas comes north with Hyrcanus and defeats Aristobulus. Aristobulus shuts himself up on the Temple mount, and the city is besieged.", A, ["josephusant14","josephuswar"],
   vis=[yr(-65), fo(P["jerusalem"],9,["jerusalem"]),
        {"type":"battle","at":P["jerusalem"],"label":"Siege of the Temple (c. 65 BC)","cert":"attested","sfx":"battle","sfxHold":1400}]),
 B("Josephus tells of a righteous man named Onias, whose prayer for rain had once been answered. Hyrcanus's men want him to curse those inside. He prays instead that God will not hear either side, and they stone him.", A, ["josephusant14"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus tells of Onias, killed during the siege for refusing to curse the besieged.",A,["josephusant14"]],
           ["Whether this Onias is Honi the Circle-Drawer of later rabbinic tradition is disputed.",D,["mishnahtaanit","atkinson2016"]]]),
]
ROME = [
 B("In these same years Rome's great general, Pompey, is in the east. Syria becomes a Roman province.", A, ["josephusant14","plutarch","cassiusdio","schurer1973"],
   vis=[yr(-64), fo([36.3,34.5],2.2,["antioch","damascus"])],
   claims=[["Pompey campaigned in the east and made Syria a Roman province, usually dated 64 BC.",A,["plutarch","cassiusdio","schurer1973"]]]),
 B("His officer, Scaurus, comes to Damascus and hears of the war in Judaea. Both brothers send to him, and both offer him money.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["damascus"],7,["damascus"])],
   claims=[["Both brothers appealed to Pompey's legate Scaurus with offers of money.",A,["josephusant14","josephuswar"]],
           ["The sums Josephus gives are his figures.",D,["josephusant14"]]]),
 B("Scaurus takes the side of Aristobulus, and orders Aretas to lift the siege or be an enemy of Rome. Aretas goes home.", A, ["josephusant14","josephuswar"],
   vis=[fo([35.4,31.2],5.0,["jerusalem","petra"])]),
 B("Then Pompey himself comes to Damascus. Envoys of Hyrcanus and of Aristobulus put their cases before him.", A, ["josephusant14","diodorus40"],
   vis=[yr(-63), fo(P["damascus"],7,["damascus"])],
   claims=[["In 63 BC Pompey heard the two brothers' envoys at Damascus.",A,["josephusant14","diodorus40"]]]),
 B("And a third group comes: men of the nation who ask to be ruled by no king at all, but by their priests, in the way of their fathers.", A, ["josephusant14","diodorus40","grabbe2020"],
   vis=[fo(P["damascus"],7,["damascus"])],
   claims=[["A third delegation asked Pompey for rule by priests rather than by a king. Diodorus, a Greek writer of the same century, reports it independently of Josephus.",A,["josephusant14","diodorus40","grabbe2020"]]]),
 B("Josephus, quoting the Greek writer Strabo, says a golden vine had been sent from Judaea as a gift, and that it was later shown in Rome, in the temple of Jupiter on the Capitol.", A, ["josephusant14","strabo16"],
   vis=[fo(P["damascus"],6,["damascus"])],
   claims=[["Josephus, citing Strabo, says a golden vine from Judaea was displayed on the Capitol in Rome.",A,["josephusant14","strabo16"]]]),
 B("Pompey hears them all, and puts off his judgement.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["damascus"],6,["damascus"])]),
]
SIEGE = [
 B("He marches south. At the fortress of Alexandrium, above the Jordan valley, Aristobulus comes down to meet him, then goes back up, then slips away to Jerusalem.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["alexandrium"],8,["alexandrium","jericho"]), PATH_POMPEY]),
 B("Pompey follows by way of Jericho. Aristobulus comes out and promises money and the city. When Pompey's men arrive, the city is not handed over, and Aristobulus is held.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[fo([35.35,31.82],8,["jericho","jerusalem"])],
   claims=[["Aristobulus promised to surrender Jerusalem and money; when this did not happen, Pompey detained him.",A,["josephusant14","josephuswar","cassiusdio"]]]),
 B("Inside Jerusalem the people are divided. The party of Hyrcanus opens the gates to Rome. The party of Aristobulus cuts the bridge to the Temple, and holds the mount.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["Hyrcanus's party admitted the Romans to the city; Aristobulus's party held the Temple.",A,["josephusant14","josephuswar","cassiusdio"]]]),
 B("Pompey camps on the north side, where the mount is not guarded by deep valleys. Siege engines are brought up from Tyre.", A, ["josephusant14","josephuswar"],
   vis=[fo([35.236,31.782],12,["jerusalem"])]),
 B("The defenders will fight when they are attacked, but on the Sabbath they will not go out just to stop the building work. The Romans notice, and on that day they raise their earthworks closer.", A, ["josephusant14","josephuswar","cassiusdio","strabo16"],
   vis=[fo([35.236,31.782],12,["jerusalem"])],
   claims=[["The Romans used the Sabbath, when the defenders would not interfere with construction, to advance the siege works. Dio, Strabo and Josephus all say so.",A,["josephusant14","josephuswar","cassiusdio","strabo16"]]]),
 B("After about three months the wall is broken and the Romans come in. Many defenders are killed; the priests, Josephus says, keep up the offerings until they are cut down.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[fo([35.236,31.782],12,["jerusalem"]),
        {"type":"battle","at":P["jerusalem"],"label":"Pompey takes the Temple mount (63 BC)","cert":"attested","sfx":"battle","sfxHold":1800}],
   claims=[["The Temple mount was taken after a siege of about three months, with heavy killing.",A,["josephusant14","josephuswar","cassiusdio"]],
           ["Josephus's figure of twelve thousand dead is his alone, and the exact day is disputed.",D,["josephusant14","sharon2017"]]]),
]
HOLY = [
 B("Josephus says that Pompey went into the innermost room of the Temple, where only the high priest might go, and saw what was inside.", A, ["josephusant14","josephuswar"],
   vis=[fo([35.235,31.778],13,["jerusalem"])],
   claims=[["Josephus says Pompey entered the Holy of Holies.",A,["josephusant14","josephuswar"]]]),
 B("Josephus also says that Pompey touched nothing: not the golden table, the lampstand, or the sacred money. Cicero, who knew Pompey, said the same a few years later.", A, ["josephusant14","cicero"],
   vis=[fo([35.235,31.778],13,["jerusalem"])],
   claims=[["Josephus and Cicero both say Pompey took nothing from the Temple.",A,["josephusant14","cicero"]]]),
 B("But a later Roman history, by Cassius Dio, says that when the mount was taken, all its wealth was plundered. The sources do not agree.", D, ["cassiusdio","josephusant14","cicero"],
   vis=[fo([35.235,31.778],12,["jerusalem"])],
   claims=[["Whether the Temple treasure was taken in 63 BC is disputed: Josephus and Cicero say no, Dio says it was plundered.",D,["cassiusdio","josephusant14","cicero"]]]),
 B("A Jewish poem of these years, in the Psalms of Solomon, never names Pompey. But it remembers foreigners going up onto the altar, and treading it with their sandals.", A, ["psalmssolomon","sharon2017"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["The Psalms of Solomon, Jewish poems of the first century BC, describe foreigners on the altar after the capture of Jerusalem.",A,["psalmssolomon","sharon2017"]]]),
 B("The poet reads the blow as judgement on Jerusalem and its rulers, and still prays for a king of David's line to come.", T, ["psalmssolomon"],
   vis=[fo(P["jerusalem"],8,["jerusalem"])],
   claims=[["The poems interpret the disaster as God's judgement and hope for a Davidic king.",T,["psalmssolomon"]]]),
]
SETTLE = [
 B("Pompey makes Hyrcanus high priest again, but not king. The land is to pay tribute to Rome.", A, ["josephusant14","josephuswar","smallwood1976"],
   vis=[fo(P["jerusalem"],7,["jerusalem"])],
   claims=[["After 63 BC Hyrcanus is high priest, not king, and Judaea pays tribute to Rome.",A,["josephusant14","josephuswar","smallwood1976"]],
           ["Whether he already held the title ethnarch in 63 BC, or only later under Caesar, is disputed.",D,["sharon2017","smallwood1976"]]]),
 B("The coastal cities, from Gaza up to Dor, are taken from Jewish rule and placed under Syria. So are Samaria, Beth-Shean, and the Greek towns east of the Jordan.", A, ["josephusant14","josephuswar","schurer1973"],
   vis=[fo([35.1,32.2],4.2,["gaza","ashdod","joppa","dor","samaria","bethshean","gadara"]), SETTLE_STEP],
   claims=[["Pompey detached the coastal cities and the main Hellenistic cities, including Samaria and Scythopolis, and placed them under the province of Syria.",A,["josephusant14","josephuswar","schurer1973"]],
           ["Several of these cities later counted their years from this liberation, as their coins show.",A,["meshorer2001","schurer1973"]]]),
 B("What remains is Judaea itself, with Idumea, Galilee, and Jewish lands across the Jordan. The kingdom of the Maccabees is over.", A, ["josephusant14","smallwood1976","sharon2017"],
   vis=[fo([35.3,32.0],4.4,["jerusalem","sepphoris"])],
   claims=[["The reduced territory still included Judaea, Idumea, Galilee and Peraea.",A,["josephusant14","smallwood1976"]],
           ["Its exact borders are discussed.",D,["sharon2017"]]]),
 B("Aristobulus and his children are taken to Rome, to be shown in Pompey's triumph. Hyrcanus stays in the land, a high priest under the eye of Syria.", A, ["josephusant14","josephuswar","plutarch"],
   vis=[fo([31.0,33.5],1.4,["jerusalem"]), PATH_CAPTIVES],
   claims=[["Aristobulus and his family were taken to Rome; Pompey's triumph is recorded by Plutarch.",A,["josephusant14","josephuswar","plutarch"]]]),
 B("Within four years, the Roman orator Cicero speaks of a crowd of Jews in Rome itself. A later Jewish writer, Philo, says many of them had come as captives, and were later freed.", A, ["cicero","philolegatio","smallwood1976"],
   vis=[fo([30.0,34.5],1.1,["jerusalem"])],
   claims=[["Cicero speaks of many Jews in Rome in 59 BC.",A,["cicero","smallwood1976"]],
           ["Philo, in the first century AD, says most Jews of Rome were freed captives.",A,["philolegatio","smallwood1976"]]]),
]
UNREST = [
 B("The settlement does not bring quiet. Alexander, a son of Aristobulus, escapes, raises the country, and is beaten by the Roman governor of Syria, Gabinius.", A, ["josephusant14","josephuswar","grabbe2020"],
   vis=[yr(-57), fo([35.35,31.95],6,["jerusalem","alexandrium"])],
   claims=[["Alexander son of Aristobulus revolted and was defeated by Gabinius.",A,["josephusant14","josephuswar"]]]),
 B("Gabinius divides the land among five councils, Josephus says: at Jerusalem, at Jericho, at Sepphoris in Galilee, and at Gadara and Amathus beyond the Jordan.", A, ["josephusant14","josephuswar","sharon2017"],
   vis=[fo([35.45,32.3],4.6,["jerusalem","jericho","sepphoris","gadara","amathus"])],
   claims=[["Josephus says Gabinius set up five councils, at Jerusalem, Gadara, Amathus, Jericho and Sepphoris.",A,["josephusant14","josephuswar"]],
           ["What these councils were, and how long they lasted, is discussed.",D,["sharon2017","schurer1973"]]]),
 B("He also rebuilds Greek cities that the Hasmonean wars had left in ruins, among them Samaria and Beth-Shean.", A, ["josephusant14","schurer1973"],
   vis=[fo([35.35,32.4],6.0,["samaria","bethshean"])]),
 B("Aristobulus himself escapes from Rome, tries again, and is taken back in chains.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["alexandrium"],7,["alexandrium","jerusalem"])]),
 B("In fifty four BC, Crassus, Rome's richest man, comes through on his way to fight the Parthians. He enters the Temple and takes its gold, Josephus says.", A, ["josephusant14","josephuswar","plutarch"],
   vis=[yr(-54), fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus says Crassus took the Temple treasure in 54 BC, on his way to the Parthian war.",A,["josephusant14","josephuswar"]],
           ["Crassus's Parthian campaign is told by Plutarch and Dio.",A,["plutarch","cassiusdio"]]]),
 B("The next year Crassus is killed, with much of his army, at Carrhae, far to the east.", A, ["plutarch","cassiusdio"],
   vis=[fo([37.5,35.0],2.2,["damascus","antioch"]),
        {"type":"battle","at":P["carrhae"],"label":"Carrhae (53 BC)","cert":"attested","sfx":"battle","sfxHold":1400}]),
 B("Then Rome itself falls into civil war. The men who had settled Judaea now fight one another, and the land is pulled along with them.", A, ["plutarch","cassiusdio"],
   vis=[fo([31.0,33.5],1.3,["jerusalem","alexandria","antioch"])]),
]
CAESAR = [
 B("Pompey is beaten by Julius Caesar, flees to Egypt, and is killed on the shore as he lands.", A, ["plutarch","cassiusdio"],
   vis=[yr(-48), fo(P["pelusium"],6,["pelusium","alexandria"])],
   claims=[["Pompey was killed on landing in Egypt in 48 BC.",A,["plutarch","cassiusdio"]]]),
 B("The Psalms of Solomon seem to remember it too: the proud one struck down in Egypt, his body tossed on the waves, with no one to bury him.", A, ["psalmssolomon","sharon2017"],
   vis=[fo(P["pelusium"],6,["pelusium"])],
   claims=[["Psalm of Solomon 2 describes the death of an unnamed proud conqueror in Egypt, usually read as Pompey.",A,["psalmssolomon","sharon2017"]]]),
 B("Caesar is caught in a hard war at Alexandria. Antipater brings him help from Judaea: soldiers, and a way through the borderlands. Hyrcanus, Josephus says, stands behind that help.", A, ["josephusant14","josephuswar"],
   vis=[yr(-47), fo(P["alexandria"],5.5,["alexandria","pelusium","jerusalem"])],
   claims=[["Antipater brought troops to help Caesar in the Alexandrian war of 47 BC, with Hyrcanus's support.",A,["josephusant14","josephuswar"]]]),
 B("In return Caesar confirms Hyrcanus as high priest and as ethnarch, ruler of the people, though not king. Antipater holds the real power under him.", A, ["josephusant14","josephuswar","pucci1998"],
   vis=[fo(P["jerusalem"],8,["jerusalem","joppa"])],
   claims=[["Caesar confirmed Hyrcanus as high priest and ethnarch, and Antipater as the effective governor.",A,["josephusant14","josephuswar"]],
           ["Josephus quotes Roman decrees for this settlement; how far their wording is original is discussed.",D,["pucci1998","sharon2017"]]]),
 B("Antipater sets his sons over parts of the land: Phasael over Jerusalem, and a young man named Herod over Galilee.", A, ["josephusant14","josephuswar"],
   vis=[fo([35.3,32.3],5.0,["jerusalem","sepphoris"])]),
 B("In Galilee Herod hunts down armed bands that Josephus calls brigands, and kills their leader. He is called before the council in Jerusalem to answer for it, and walks away free.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["sepphoris"],7,["sepphoris","jerusalem"])],
   claims=[["Herod killed a rebel leader in Galilee and was summoned to Jerusalem to answer for it.",A,["josephusant14","josephuswar"]],
           ["The details of the trial are told only by Josephus, writing with Herod's later reign in mind.",D,["josephusant14","sharon2017"]]]),
 B("In forty four BC Caesar is murdered in Rome. The next year Antipater is poisoned at a feast. His sons remain.", A, ["josephusant14","josephuswar","plutarch"],
   vis=[yr(-43), fo(P["jerusalem"],8,["jerusalem"])],
   claims=[["Caesar was murdered in 44 BC; Antipater was poisoned in 43 BC.",A,["plutarch","josephusant14","josephuswar"]]]),
]
LAST = [
 B("Mark Antony, now Rome's strong man in the east, makes Phasael and Herod rulers over parts of the land. Hyrcanus is still high priest.", A, ["josephusant14","josephuswar","plutarch"],
   vis=[yr(-41), fo([35.3,32.1],5.0,["jerusalem","sepphoris"])],
   claims=[["In 41 BC Antony made Phasael and Herod tetrarchs.",A,["josephusant14","josephuswar"]]]),
 B("Then the Parthians sweep west across Syria. With them comes Antigonus, son of Aristobulus, the Hasmonean claimant, and together they take Jerusalem.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[yr(-40), fo([36.8,33.6],2.2,["damascus","jerusalem"]), PATH_PARTHIANS],
   claims=[["In 40 BC the Parthians and Antigonus took Jerusalem.",A,["josephusant14","josephuswar","cassiusdio"]]]),
 B("Hyrcanus is taken captive, and his ears are cut, Josephus says, so that he can never again serve as high priest. Phasael dies in captivity.", A, ["josephusant14","josephuswar"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Josephus says Hyrcanus was mutilated so he could no longer serve as high priest, and that Phasael died in captivity.",A,["josephusant14","josephuswar"]],
           ["Josephus tells Phasael's death in more than one way.",D,["josephusant14","josephuswar"]]]),
 B("Herod escapes by night. He leaves his family at the desert fortress of Masada. Turned away by the Nabataean king, he goes on through Egypt, and by sea to Rome.", A, ["josephusant14","josephuswar"],
   vis=[fo([33.5,31.4],2.2,["masada","petra","alexandria"]), PATH_FLIGHT]),
 B("Antigonus now rules in Jerusalem as king and high priest. His coins name him in Hebrew, Mattathias the high priest, and in Greek, King Antigonus.", A, ["meshorer2001","josephusant14"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Antigonus issued coins naming him Mattathias the high priest in Hebrew and King Antigonus in Greek.",A,["meshorer2001"]]]),
 B("Some of his small bronze coins show the Temple's lampstand and its table, the first Jewish coins to picture them.", A, ["meshorer2001"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Small bronze coins of Antigonus show the menorah and the showbread table, the earliest Jewish coins to depict them.",A,["meshorer2001"]]]),
 B("In Rome, the Senate, urged by Antony and by Caesar's heir Octavian, names Herod king of Judaea. He has a title, but not yet the city.", A, ["josephusant14","josephuswar","appian"],
   vis=[fo([30.0,34.0],1.2,["jerusalem","alexandria"])],
   claims=[["In 40 BC the Roman Senate named Herod king, while Antigonus still held Jerusalem.",A,["josephusant14","josephuswar","appian"]]]),
 B("For three years he fights for the land, with Roman help. In thirty seven BC, with the Roman general Sosius, he besieges Jerusalem and takes it.", A, ["josephusant14","josephuswar","cassiusdio"],
   vis=[yr(-37), fo(P["jerusalem"],10,["jerusalem"]),
        {"type":"battle","at":P["jerusalem"],"label":"Herod and Sosius take Jerusalem (37 BC)","cert":"attested","sfx":"battle","sfxHold":1800}],
   claims=[["Herod and Sosius took Jerusalem in 37 BC.",A,["josephusant14","josephuswar","cassiusdio"]],
           ["Josephus's siege details and casualty figures are his own.",D,["josephusant14","grabbe2020"]]]),
 B("Antigonus is handed over to Antony and put to death. The line of Hasmonean kings is finished.", A, ["josephusant14","cassiusdio","plutarch"],
   vis=[fo(P["jerusalem"],8,["jerusalem"])],
   claims=[["Antigonus was executed on Antony's orders, ending the Hasmonean monarchy.",A,["josephusant14","cassiusdio","plutarch"]]]),
 B("A Jewish kingdom had stood free in this land, and had torn itself apart. Rome came in, and has now put a new king over Jerusalem, not of the house of the Maccabees.", A, ["josephusant14","sharon2017","grabbe2020"],
   vis=[fo([35.3,31.9],5.0,["jerusalem"])],
   claims=[["Between 63 and 37 BC the Hasmonean state lost its independence, and Rome installed Herod, who was not of that house.",A,["josephusant14","sharon2017","grabbe2020"]]]),
 B("What will that king make of the land, and of the Temple? That is where our next chapter begins.", A, ["josephusant14","grabbe2020"],
   vis=[fo(P["jerusalem"],7,["jerusalem"])],
   claims=[["Herod's reign, from 37 BC, belongs to the next chapter.",A,["josephusant14","grabbe2020"]]],
   note="Teaser for the next chapter (Herod the King, 37 BC)."),
]
HOUSE[0]["chapter"] = "A house divided"
ROME[0]["chapter"] = "Rome in Syria"
SIEGE[0]["chapter"] = "Pompey comes south"
HOLY[0]["chapter"] = "The holy place"
SETTLE[0]["chapter"] = "A smaller land"
UNREST[0]["chapter"] = "Unrest, and Crassus"
CAESAR[0]["chapter"] = "Caesar and Antipater"
LAST[0]["chapter"] = "The last Hasmonean king"

PLAY = HOUSE + ROME + SIEGE + HOLY + SETTLE + UNREST + CAESAR + LAST
INTRO_BEATS = OPENER

DIGITS = [
    ("sixty three BC", "63 BC"),
    ("sixty seven BC", "67 BC"),
    ("fifty four BC", "54 BC"),
    ("forty four BC", "44 BC"),
    ("thirty seven BC", "37 BC"),
    ("about three months", "about 3 months"),
    ("three years", "3 years"),
    ("five councils", "5 councils"),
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
assert PLAY[-1]["steps"][-1]["text"].endswith("next chapter begins.")

speech, clean = N1000.speech, N1000.clean

import quick as _quick
QUICK_KEYS = ["pl01","pl04","pl11","pl17","pl20","pl22","pl23","pl26","pl27","pl42","pl46","pl51","pl52","pl55"]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 10 in brief", QUICK_KEYS,
    ("Chapter Ten, in two minutes.", [fo([35.3,32.0],2.4)]), steps_map={"pl01":["pl00"]})
QUICK[-1]["pauseAfter"] = 2000
