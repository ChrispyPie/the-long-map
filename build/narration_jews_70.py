"""Narration for the AD 70 stop of the Story of the Jews ("Chapter 12", The Second Temple destroyed): the opening
film (transitionIn) and Play, from Judaea becoming a Roman province in AD 6 to the burning of the Temple and the fall
of Jerusalem in AD 70. Same format and rules as build/narration_jews_37.py: one beat = one spoken line = one mp3.
Labels: attested / disputed / tradition / scene / frame (opening film only). Spoken text has no digits or brackets.

Josephus (War 2-7, Antiquities 18-20, Life) is the main narrative; he fought in the war and wrote under the Flavians.
Philo (a contemporary), Tacitus, Dio, the Pilate stone, the Arch of Titus and the revolt and Judaea Capta coins stand
beside him where they can. Jesus gets one short, sourced line (Tacitus; Josephus); the Gospels are not told. Who
ordered the fire (Josephus vs Sulpicius Severus) is left open. The fall of Masada belongs to the next chapter.
"""
import re
import narration_jews_1000 as N1000, narration_jews_37 as N37
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N37.P, **{
    "tiberias":[35.542,32.780], "jotapata":[35.278,32.833], "gamla":[35.741,32.903], "gischala":[35.447,33.027],
    "ptolemais":[35.078,32.921],
})
# on the map at the start of this chapter (end of Chapter 11): the three shares
END11 = [N37.ARCHELAUS, N37.GALILEE4, N37.PERAEA4, N37.PHILIP]

PROVINCE6_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"PROVINCE OF JUDAEA","labelAt":[35.12,31.70],"coords":N37.ARCHELAUS},
  {"zone":"judah","certainty":"unsure","label":"ANTIPAS","labelAt":[35.38,32.88],"coords":N37.GALILEE4},
  {"zone":"judah","certainty":"unsure","label":"ANTIPAS","labelAt":[35.72,31.90],"coords":N37.PERAEA4},
  {"zone":"judah","certainty":"unsure","label":"PHILIP","labelAt":[36.15,32.98],"coords":N37.PHILIP}],"sfx":"border"}
AGRIPPA_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"AGRIPPA'S KINGDOM","labelAt":[35.30,32.00],"coords":N37.HEROD20}],"sfx":"border"}
PROV44 = [[34.25,31.25],[34.55,31.62],[34.75,32.10],[34.88,32.55],[35.10,32.62],[35.15,32.95],[35.30,33.10],
          [35.55,33.12],[35.62,32.90],[35.65,32.75],[35.95,32.62],[35.80,32.50],[35.85,32.20],[35.85,31.50],
          [35.60,31.30],[35.40,30.95],[35.05,30.90],[34.60,31.05],[34.25,31.25]]
PROV44_STEP = {"type":"border","fade":[{"zone":"judah"}],"add":[
  {"zone":"judah","certainty":"unsure","label":"PROVINCE OF JUDAEA","labelAt":[35.20,31.80],"coords":PROV44},
  {"zone":"judah","certainty":"unsure","label":"AGRIPPA II","labelAt":[36.15,32.98],"coords":N37.PHILIP}],"sfx":"border"}

PATH_CESTIUS = {"type":"migration","label":"Cestius marches on Jerusalem, and retreats (AD 66)","cert":"attested",
                "path":[P["akko"],P["caesarea"],P["joppa"],P["bethhoron"],P["jerusalem"],P["bethhoron"]],"sfx":"migration","sfxHold":1800}
PATH_VESPASIAN = {"type":"migration","label":"Vespasian's army (AD 67)","cert":"attested",
                  "path":[P["antioch"],[35.9,34.6],P["tyre"],P["akko"],P["sepphoris"],P["jotapata"]],"sfx":"migration","sfxHold":1800}
PATH_JOHN = {"type":"migration","label":"John of Gischala flees to Jerusalem","cert":"attested",
             "path":[P["gischala"],[35.40,32.60],[35.35,32.20],P["jerusalem"]],"sfx":"migration","sfxHold":1500}
PATH_TITUS = {"type":"migration","label":"Titus marches on Jerusalem (AD 70)","cert":"attested",
              "path":[P["caesarea"],[35.10,32.20],[35.22,31.90],P["jerusalem"]],"sfx":"migration","sfxHold":1800}
def battle(at, label): return {"type":"battle","at":at,"label":label,"cert":"attested","sfx":"battle","sfxHold":1500}

# ---------------- opening film ----------------
OPENER = [
 B("The Long Map. The Story of the Jews. The Second Temple destroyed.", F,
   vis=[yr(70), fo([35.235,31.777],10,["jerusalem"])], amb="desert", note="Title card."),
 B("It is the year seventy. Jerusalem has been under siege for months, and Jews have fought Jews inside its walls. Now the Temple itself is on fire.", A, ["josephuswar6","dio66","tacitushist5"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["In AD 70, after a siege, the Temple was burned and Jerusalem taken by the Romans under Titus.",A,["josephuswar6","dio66"]],
           ["Rival Jewish factions fought inside the city before and during the siege.",A,["josephuswar5","price1992"]]]),
 B("Josephus, who wrote in Rome under Titus's family, says a soldier threw the fire against the general's will. A later account, which may follow a lost Roman history, says Titus chose to destroy the House.", D, ["josephuswar6","sulpicius","goodman2007"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Josephus says the Temple was fired against Titus's will.",A,["josephuswar6"]],
           ["Sulpicius Severus says Titus's council decided to destroy it; whether Titus ordered the fire is disputed.",D,["sulpicius","goodman2007"]]]),
 B("How did the land come from Herod's divided kingdom to this? We go back, to the year when Rome first ruled Judaea directly.", F,
   vis=[yr(6), fo([35.3,31.9],6,["jerusalem"])]),
 B("Our last chapter ended with Herod's will. Archelaus held Judaea, Samaria and Idumea, but not as king. In the year six he is removed and sent away, and his lands become a Roman province.", A, ["josephusant18","josephuswar2","schurer1973"],
   vis=[fo([35.4,32.1],4.6,["jerusalem","caesarea","samaria"]), PROVINCE6_STEP],
   claims=[["In AD 6 Augustus deposed Archelaus, and Judaea, Samaria and Idumea became a Roman province.",A,["josephusant18","josephuswar2","schurer1973"]],
           ["The borders drawn here are approximate.",D,["schurer1973"]]]),
 B("A census is taken for the tax, under Quirinius, the Roman governor of Syria. Judas the Galilean and a teacher named Zadok rise against it, saying that God alone is the master of this people.", A, ["josephusant18","josephuswar2"],
   vis=[fo([35.3,32.3],5.5,["jerusalem","sepphoris"])],
   claims=[["Quirinius held a census of the new province in AD 6, and Judas the Galilean led resistance to it.",A,["josephusant18","josephuswar2"]]]),
 B("Josephus fought in the war to come, and wrote under the emperors who won it. We will say when Philo, a Roman history, a stone or a coin stands beside him, and when we have only his word.", F,
   vis=[fo([35.2,31.9],5.0,["jerusalem","caesarea"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,32.0],4.6,["jerusalem","caesarea","sepphoris"])]),
]

OPENER[0]["chapter"] = "The world of AD 70"

PROVINCE = [
 B("From now on a Roman governor sits at Caesarea, on the coast Herod built. He has troops, he appoints the high priests, and at times he keeps the high priest's robes in the fortress beside the Temple. The Temple service goes on.", A, ["josephusant18","josephuswar2","smallwood1976"],
   vis=[fo(P["caesarea"],9,["caesarea","jerusalem"])],
   claims=[["From AD 6 a Roman prefect governed Judaea from Caesarea, with auxiliary troops, and appointed the high priests.",A,["josephusant18","smallwood1976"]],
           ["The high priest's vestments were kept for a time in the Antonia under Roman control.",A,["josephusant18"]]]),
 B("The province is only the south. Galilee and the land beyond the Jordan stay with Herod's son Antipas, and the north-east with Philip. Antipas builds a new capital on the lake, and names it Tiberias, for the emperor.", A, ["josephusant18","schurer1973"],
   vis=[yr(20), fo(P["tiberias"],8,["tiberias","sepphoris"])],
   claims=[["Antipas ruled Galilee and Peraea, and Philip the north-east, after AD 6.",A,["josephusant18","schurer1973"]],
           ["Antipas founded Tiberias around AD 18–20, named for the emperor Tiberius.",A,["josephusant18","schurer1973"]]]),
 B("Josephus later looks back on Judas and Zadok as the start of a teaching that would bear no mortal master, and that led in the end to war. That is his judgement, written after the Temple fell.", A, ["josephusant18","josephuswar2","goodman2007"],
   vis=[fo(P["jerusalem"],7,["jerusalem"])],
   claims=[["Josephus links the resistance of AD 6 to the later revolt.",A,["josephusant18"]],
           ["How direct that line really is, and what to call that teaching, is debated.",D,["goodman2007","mason2016"]]]),
]
PILATE = [
 B("Under the emperor Tiberius, a governor named Pontius Pilate is sent to the land. A stone found at Caesarea names him, with his title, prefect of Judaea. It is the only inscription of his time that bears his name.", A, ["pilatestone","josephusant18","bond1998"],
   vis=[yr(26), fo(P["caesarea"],10,["caesarea"])],
   claims=[["Pontius Pilate was the Roman prefect of Judaea, usually dated AD 26 to 36.",A,["pilatestone","josephusant18","philoembassy","bond1998"]],
           ["The Pilate stone from Caesarea names him as prefect of Judaea.",A,["pilatestone"]]]),
 B("Pilate brings into Jerusalem things that carry the emperor's image or name: army standards, Josephus says, or gilded shields, says Philo, who lived at the time. The people protest, and the objects are taken away.", A, ["josephusant18","josephuswar2","philoembassy"],
   vis=[fo(P["jerusalem"],9,["jerusalem","caesarea"])],
   claims=[["Pilate brought objects honouring the emperor into Jerusalem and withdrew them after Jewish protest.",A,["josephusant18","josephuswar2","philoembassy"]],
           ["Whether Josephus and Philo describe one episode or two is debated.",D,["bond1998"]]]),
 B("He also takes money from the Temple treasury to build an aqueduct. A crowd protests, and his soldiers beat it down.", A, ["josephusant18","josephuswar2"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Josephus says Pilate used Temple funds for an aqueduct and violently put down the protest.",A,["josephusant18","josephuswar2"]]]),
 B("In these years a Jewish teacher from Galilee, Jesus, is put to death in Jerusalem, by crucifixion, under Pilate. The Roman historian Tacitus records it. His followers' later writings tell a much longer story, which is not told here.", A, ["tacitusannals","josephusant20","meier1991"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["Jesus of Nazareth, a Jewish teacher, was crucified in Jerusalem under Pontius Pilate.",A,["tacitusannals","josephusant20","meier1991"]],
           ["The passage on Jesus in Josephus, Antiquities 18, was expanded by Christian copyists and cannot be read as it stands.",D,["josephusant18","meier1991"]],
           ["The Gospel narratives of his life and death are religious tradition.",T,["ntgospels"]]]),
 B("Pilate later sends troops against a gathering of Samaritans on Mount Gerizim, and many are killed. The Samaritans complain to the governor of Syria, and Pilate is sent to Rome to answer for it.", A, ["josephusant18","bond1998"],
   vis=[yr(36), fo(P["gerizim"],9,["gerizim","samaria"])],
   claims=[["After Pilate's attack on a Samaritan gathering at Gerizim, Vitellius sent him to Rome, around AD 36/37.",A,["josephusant18","bond1998"]]]),
]
STATUE = [
 B("Then the emperor Gaius, called Caligula, orders a statue of himself set up in the Temple in Jerusalem. His governor in Syria, Petronius, is to see it done, even by force.", A, ["philoembassy","josephusant18","josephuswar2"],
   vis=[yr(40), fo([35.8,33.6],3.2,["jerusalem","antioch"])],
   claims=[["Gaius (Caligula) ordered his statue placed in the Jerusalem Temple, around AD 39–40.",A,["philoembassy","josephusant18","josephuswar2"]]]),
 B("Philo, who was in Rome with an embassy at the time, writes of the horror among the Jews. Josephus says crowds came to Petronius and told him they would die before they let it happen.", A, ["philoembassy","josephusant18"],
   vis=[fo([35.2,32.6],5.5,["akko","tiberias","jerusalem"])],
   claims=[["Philo, a contemporary, describes the Jewish reaction to the order.",A,["philoembassy"]],
           ["The mass protests before Petronius are told by Josephus.",A,["josephusant18","josephuswar2"]]]),
 B("Petronius delays. Agrippa, Herod's grandson and a friend of the emperor, pleads with him. Before the order can be forced through, Gaius is murdered in Rome, and the statue is never set up.", A, ["philoembassy","josephusant18","josephusant19"],
   vis=[yr(41), fo(P["jerusalem"],7,["jerusalem"])],
   claims=[["Petronius delayed, Agrippa intervened, and Gaius was assassinated in AD 41; the statue was never set up.",A,["philoembassy","josephusant18","josephusant19"]]]),
 B("The new emperor, Claudius, makes Agrippa king of all the land his grandfather had ruled. For three years there is a Jewish king in Jerusalem again.", A, ["josephusant19","josephuswar2","schurer1973"],
   vis=[fo([35.6,32.3],4.4,["jerusalem","caesarea"]), AGRIPPA_STEP],
   claims=[["Claudius gave Agrippa I a kingdom about as large as Herod's, which he ruled from AD 41 to 44.",A,["josephusant19","josephuswar2","schurer1973"]],
           ["The borders drawn here are approximate.",D,["schurer1973"]]]),
 B("Josephus says he was careful of the Temple and the Law, and that he began a new wall on the north side of the city, which was never finished.", A, ["josephusant19","josephuswar5"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["Josephus describes Agrippa I as observant and says he began a third, northern wall that was not completed in his reign.",A,["josephusant19","josephuswar5"]]]),
 B("In the year forty four Agrippa dies suddenly at Caesarea, after a festival where he is hailed as more than a man. The book of Acts tells a similar end, in its own way.", A, ["josephusant19","ntgospels"],
   vis=[yr(44), fo(P["caesarea"],9,["caesarea"])],
   claims=[["Agrippa I died at Caesarea in AD 44.",A,["josephusant19"]],
           ["Josephus and Acts 12 give parallel but different accounts of his last days.",T,["josephusant19","ntgospels"]]]),
]
ROAD = [
 B("After him the whole land becomes a province, under governors at Caesarea. Later his son, Agrippa the Second, is given lands in the north. High priests are made and unmade, and the peace grows thinner.", A, ["josephusant20","josephuswar2","smallwood1976"],
   vis=[fo([35.6,32.3],4.4,["caesarea","jerusalem"]), PROV44_STEP],
   claims=[["After AD 44 the kingdom became a Roman province under procurators; Agrippa II later received territories in the north.",A,["josephusant20","josephuswar2","smallwood1976"]],
           ["The borders drawn here are approximate.",D,["smallwood1976"]]]),
 B("There are quarrels over land and over civic rights, at Caesarea and elsewhere. Men whom Josephus calls Sicarii kill in the city with hidden daggers. Prophets lead crowds into the wilderness, and are cut down.", A, ["josephuswar2","josephusant20","goodman2007"],
   vis=[fo([35.1,32.0],6,["caesarea","jerusalem"])],
   claims=[["Josephus describes civic conflict at Caesarea, the Sicarii, and prophetic movements under the procurators.",A,["josephuswar2","josephusant20"]],
           ["Josephus's labels for these groups are his own; how they relate is debated.",D,["goodman2007","mason2016"]]]),
 B("Not every Jew is part of this. Most go on farming, trading, and going up to the Temple at the festivals, and many leading men want peace with Rome.", A, ["josephuswar2","goodman2007"],
   vis=[fo(P["jerusalem"],8,["jerusalem"])],
   claims=[["Josephus shows leading priests and notables working to keep the peace with Rome up to AD 66.",A,["josephuswar2","goodman2007"]]]),
 B("In the year sixty two, Josephus says, the high priest Ananus has James, the brother of Jesus, put to death, and some leading men protest that it was against the law.", A, ["josephusant20","meier1991"],
   vis=[yr(62), fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Josephus says James, the brother of Jesus who was called Christ, was executed under the high priest Ananus in AD 62.",A,["josephusant20","meier1991"]]]),
 B("The last governor before the war, Gessius Florus, is in Josephus's telling the worst. He takes money from the Temple treasury, and when Jerusalem protests, his troops kill people in the streets.", A, ["josephuswar2","mason2016"],
   vis=[yr(66), fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Conflict with the procurator Florus in AD 66 opened the revolt.",A,["josephuswar2"]],
           ["Josephus's hostile portrait of Florus has no second source.",D,["mason2016","goodman2007"]]]),
 B("Then Eleazar, the captain of the Temple and a high priest's son, stops the daily sacrifice offered for the emperor. It had been a way of living with Rome. Ending it is a break.", A, ["josephuswar2","goodman2007"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["In AD 66 Eleazar son of Ananias stopped the sacrifices offered for the emperor.",A,["josephuswar2"]]]),
 B("Rebels seize Masada, on its rock above the Dead Sea. In Jerusalem the Roman garrison is overcome. The war has begun.", A, ["josephuswar2"],
   vis=[fo(P["masada"],9,["masada","jerusalem"]), battle(P["masada"],"Rebels take Masada (AD 66)")],
   claims=[["Rebels seized Masada and overcame the Roman garrison in Jerusalem in AD 66.",A,["josephuswar2"]]]),
 B("The governor of Syria, Cestius Gallus, marches south with a legion and more, reaches Jerusalem, and then turns back. In the pass of Beth-horon his army is badly beaten.", A, ["josephuswar2","mason2016"],
   vis=[fo([35.1,32.3],5.4,["akko","jerusalem","bethhoron"]), PATH_CESTIUS, battle(P["bethhoron"],"Beth-horon (AD 66)")],
   claims=[["Cestius Gallus withdrew from Jerusalem in autumn AD 66 and was defeated at Beth-horon.",A,["josephuswar2"]],
           ["Josephus's numbers for the Roman dead are his.",D,["mason2016"]]]),
 B("A rebel government is formed in Jerusalem. It strikes silver shekels with the words Jerusalem the Holy, and counts the years of its freedom.", A, ["josephuswar2","meshorer2001"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["The rebels struck silver shekels dated by years of the revolt, reading 'Jerusalem the Holy'.",A,["meshorer2001"]]]),
]
GALILEE = [
 B("In the year sixty seven Nero sends Vespasian, an experienced general, with a large army. He gathers it at Ptolemais on the coast and marches into Galilee.", A, ["josephuswar3","mason2016"],
   vis=[yr(67), fo([35.6,33.6],3.4,["antioch","akko"]), PATH_VESPASIAN],
   claims=[["Vespasian assembled his army at Ptolemais and invaded Galilee in AD 67.",A,["josephuswar3"]]]),
 B("Not every town resists. Sepphoris, the largest city in Galilee, opens its gates to Rome. Others fight.", A, ["josephuswar3","josephuslife"],
   vis=[fo(P["sepphoris"],9,["sepphoris","jotapata","tiberias"])],
   claims=[["Sepphoris sided with Rome and received a Roman garrison.",A,["josephuswar3","josephuslife"]]]),
 B("At Jotapata, a hill town, a young priest named Joseph son of Matthias leads the defence. After a siege of some seven weeks the town falls, and he surrenders.", A, ["josephuswar3","josephuslife"],
   vis=[fo(P["jotapata"],11,["jotapata"]), battle(P["jotapata"],"Siege of Jotapata (AD 67)")],
   claims=[["Josephus commanded at Jotapata, which fell to Vespasian in AD 67 after a siege of 47 days, and then surrendered.",A,["josephuswar3"]],
           ["His own account of how he survived is not independently confirmed.",D,["mason2016"]]]),
 B("That man is Josephus. He will live, become a client of Vespasian's family, and write in Greek the history we are following. He is a Jew, a priest, a defeated general and a Roman client, all at once.", A, ["josephuswar3","josephuslife","mason2016"],
   vis=[fo(P["jotapata"],9,["jotapata"])],
   claims=[["Josephus became a client of the Flavians and wrote the Jewish War in Rome in the 70s.",A,["josephuslife","mason2016"]]]),
 B("Gamla, a town on a steep ridge in the Golan, falls after a hard siege. Arrowheads, sling stones and a breach in its wall have been found there.", A, ["josephuswar4","syon2014"],
   vis=[fo(P["gamla"],11,["gamla"]), battle(P["gamla"],"Siege of Gamla (AD 67)")],
   claims=[["Gamla fell to the Romans in AD 67.",A,["josephuswar4"]],
           ["Excavation found arrowheads, ballista stones and a breach in the wall.",A,["syon2014"]]]),
 B("John of Gischala escapes to Jerusalem. By the end of that year, Galilee is lost to the revolt.", A, ["josephuswar4"],
   vis=[fo([35.4,32.4],5.2,["gischala","jerusalem"]), PATH_JOHN],
   claims=[["John of Gischala fled to Jerusalem; by the end of AD 67 Galilee was in Roman hands.",A,["josephuswar4"]]]),
 B("Then Nero dies, and Rome falls into civil war. In the year sixty nine Vespasian is proclaimed emperor. He leaves the war in Judaea to his son Titus.", A, ["josephuswar4","dio66","tacitushist5"],
   vis=[yr(69), fo([34.0,32.8],2.6,["alexandria","caesarea"])],
   claims=[["After Nero's death in AD 68 and the civil war, Vespasian became emperor in AD 69 and gave the Judaean command to Titus.",A,["josephuswar4","dio66","tacitushist5"]]]),
]
CITY = [
 B("Inside Jerusalem the revolt has become a war among Jews. Zealots hold the inner Temple. John of Gischala leads another party, and Simon son of Giora a third.", A, ["josephuswar4","josephuswar5","price1992"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Rival factions under the Zealots, John of Gischala and Simon son of Giora fought for Jerusalem in AD 68–70.",A,["josephuswar5","price1992"]]]),
 B("They fight in the streets and in the courts, and, Josephus says, they burn stores of grain that could have fed the city for years. The siege has not begun, and the city is already hungry.", A, ["josephuswar5","price1992"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["The factions destroyed grain stores in the city.",A,["josephuswar5","price1992"]],
           ["The amount Josephus gives is his.",D,["price1992","mason2016"]]]),
 B("At the Passover season of the year seventy, Titus arrives with four legions and surrounds the city.", A, ["josephuswar5","tacitushist5"],
   vis=[yr(70), fo([35.1,31.9],7,["caesarea","jerusalem"]), PATH_TITUS],
   claims=[["Titus began the siege of Jerusalem in spring AD 70 with four legions.",A,["josephuswar5","tacitushist5"]]]),
 B("The Romans break the outer walls one by one. A siege wall is built around the city, and those caught slipping out are killed. Josephus gives numbers for the dead, which are his alone.", A, ["josephuswar5","josephuswar6","mason2016"],
   vis=[fo(P["jerusalem"],11,["jerusalem"]), battle(P["jerusalem"],"Siege of Jerusalem (AD 70)")],
   claims=[["The Romans breached the outer walls and built a circumvallation around the city.",A,["josephuswar5"]],
           ["Josephus's casualty figures are not independently confirmed.",D,["mason2016"]]]),
 B("Hunger spreads through the city. Josephus tells terrible stories of it, and not all of them can be checked.", A, ["josephuswar5","josephuswar6","mason2016"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Famine struck besieged Jerusalem.",A,["josephuswar5","josephuswar6"]],
           ["Josephus's most terrible individual stories cannot be verified.",D,["mason2016"]]]),
 B("In the summer the Antonia fortress falls. The fighting moves into the Temple courts, and the daily offering stops, Josephus says, for want of men to bring it.", A, ["josephuswar6"],
   vis=[fo(P["jerusalem"],13,["jerusalem"])],
   claims=[["The Antonia fell and the Temple courts became the battlefield; Josephus says the daily sacrifice ceased.",A,["josephuswar6"]]]),
]
BURN = [
 B("Then the Temple is set on fire. The house Herod had rebuilt, still being finished within living memory, burns.", A, ["josephuswar6","dio66"],
   vis=[fo(P["jerusalem"],13,["jerusalem"])],
   claims=[["The Temple was destroyed by fire in the summer of AD 70.",A,["josephuswar6","dio66"]]]),
 B("Josephus says Titus wanted to spare the House, and that a soldier threw the fire against orders. A later Christian chronicle, which many think follows a lost Roman history, says Titus chose to destroy it. We cannot settle that here.", D, ["josephuswar6","sulpicius","goodman2007"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Josephus: the fire was against Titus's will.",A,["josephuswar6"]],
           ["Sulpicius Severus, perhaps after Tacitus: Titus chose destruction.",D,["sulpicius","goodman2007"]]]),
 B("Josephus dates the fire to the tenth day of the month of Av, the same day, he says, on which the First Temple had burned. Jewish tradition mourns both on the Ninth of Av, a fast still kept today.", T, ["josephuswar6","mishnahtaanit4"],
   vis=[fo(P["jerusalem"],10,["jerusalem"])],
   claims=[["Josephus dates the burning to 10 Av and links it to the First Temple.",A,["josephuswar6"]],
           ["The Mishnah sets the mourning for both destructions on the Ninth of Av.",T,["mishnahtaanit4"]]]),
 B("The upper city falls a month later. Jerusalem is torn down, except for three of Herod's towers and part of the wall, left for a Roman garrison.", A, ["josephuswar6","josephuswar7"],
   vis=[fo(P["jerusalem"],11,["jerusalem"])],
   claims=[["Jerusalem was razed except for three towers and part of the western wall, which sheltered a Roman garrison.",A,["josephuswar7"]]]),
 B("The great platform Herod raised survives. Its walls still stand today.", A, ["netzer2006","roller1998"],
   vis=[fo(P["jerusalem"],12,["jerusalem"])],
   claims=[["Herod's retaining walls of the Temple platform, among them the Western Wall, still stand.",A,["netzer2006","roller1998"]]]),
 B("In Rome, Vespasian and Titus hold a triumph. An arch later built for Titus still shows soldiers carrying the lampstand and the table from the Temple.", A, ["josephuswar7","archtitus"],
   vis=[yr(71), fo([31.0,34.2],1.8,["alexandria","jerusalem"])],
   claims=[["Vespasian and Titus celebrated a triumph in AD 71, displaying the Temple spoils.",A,["josephuswar7"]],
           ["The Arch of Titus, set up after AD 81, shows the menorah carried in the triumph.",A,["archtitus"]]]),
 B("Coins are struck across the empire with the words Judaea Capta, Judaea taken: a palm tree, and a woman seated in mourning beneath it.", A, ["meshorer2001","goodman2007"],
   vis=[fo([33.5,32.5],2.4,["jerusalem","alexandria"])],
   claims=[["'Judaea Capta' coins were issued under Vespasian and his sons.",A,["meshorer2001","goodman2007"]]]),
]
END = [
 B("Yet the war is not over. Herodium still holds. Machaerus still holds. And on its rock, Masada still holds.", A, ["josephuswar7"],
   vis=[fo([35.5,31.5],8.5,["herodium","machaerus","masada"])],
   claims=[["After AD 70, Herodium, Machaerus and Masada remained in rebel hands for a time.",A,["josephuswar7"]]]),
 B("A Temple had stood on this mount for nearly six hundred years, raised again after the exile and rebuilt by Herod. Now it is gone. The people who prayed there are not.", A, ["josephuswar6","schurer1973"],
   vis=[fo(P["jerusalem"],9,["jerusalem"])],
   claims=[["The Second Temple stood from the late sixth century BC until AD 70.",A,["schurer1973","josephuswar6"]]]),
 B("How will this people live without the House, and what becomes of the last fortresses? That is where our next chapter begins.", A, ["josephuswar7","goodman2007"],
   vis=[fo([35.3,31.6],6.5,["jerusalem","masada"])],
   claims=[["The last fortresses and Jewish life after the Temple are the subject of the next chapter.",A,["josephuswar7","goodman2007"]]],
   note="Teaser for the next chapter (AD 135 stop)."),
]
PROVINCE[0]["chapter"] = "A Roman province"
PILATE[0]["chapter"] = "Pilate"
STATUE[0]["chapter"] = "A statue, and a king again"
ROAD[0]["chapter"] = "The road to war"
GALILEE[0]["chapter"] = "Galilee, and Josephus"
CITY[0]["chapter"] = "The city against itself"
BURN[0]["chapter"] = "The House is burned"
END[0]["chapter"] = "The last fortresses"

PLAY = PROVINCE + PILATE + STATUE + ROAD + GALILEE + CITY + BURN + END
INTRO_BEATS = OPENER

DIGITS = [
    ("In the year sixty seven", "In AD 67"),
    ("In the year sixty nine", "In AD 69"),
    ("In the year sixty two", "In AD 62"),
    ("In the year forty four", "In AD 44"),
    ("of the year seventy", "of AD 70"),
    ("It is the year seventy", "It is AD 70"),
    ("In the year six", "In AD 6"),
    ("nearly six hundred years", "nearly 600 years"),
    ("three years", "3 years"),
    ("seven weeks", "7 weeks"),
    ("four legions", "4 legions"),
    ("three of Herod's towers", "3 of Herod's towers"),
    ("tenth day of the month of Av", "10th of Av"),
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
QUICK_KEYS = [_k(t) for t in ["Under the emperor Tiberius", "The new emperor, Claudius",
    "Then Eleazar", "Rebels seize Masada", "The governor of Syria, Cestius", "At Jotapata, a hill town",
    "Inside Jerusalem the revolt", "At the Passover season", "Then the Temple is set on fire",
    "Josephus says Titus wanted", "Yet the war is not over", "How will this people"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 12 in brief", QUICK_KEYS,
    ("Chapter Twelve, in two minutes.", [fo([35.3,32.0],2.4)]),
    steps_map={"pl19": ["pl14"]},
    )
QUICK[-1]["pauseAfter"] = 2000
