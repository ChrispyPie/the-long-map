import narration_jews_1207 as NAR
import narration_jews_1150 as NAR1150
import narration_jews_1000 as NAR1000
import narration_jews_930 as NAR930
import narration_jews_722 as NAR722
import narration_jews_701 as NAR701
import narration_jews_586 as NAR586
import narration_jews_538 as NAR538
import narration_jews_167 as NAR167
import narration_jews_63 as NAR63
import narration_jews_37 as NAR37
A,D,T = "attested","disputed","tradition"
STORY = {
 "id":"jews","title":"Story of the Jews","site":"The Long Map",
 "book":"Book One",
 "series":"A series of histories, each told from the perspective of a different people. Later books (Book Two: Story of the Arabs, then Story of the Persians) are coming later and not yet written.",
 "theme":{"accent":"#b8893a","accent-ink":"#7a5614","accent-soft":"#f0dfb4","accent-map":"#e2b45a","accent-foil":"#e0bd72"},
 "perspective":"Told from the perspective of Israel and the Jewish people. Other peoples appear as the world around them.",
 "intro":"This is the story of the Jewish people, told on a map. It begins with a name carved in stone. Around 1208 BC an Egyptian king listed his enemies in Canaan, and among them was a people called Israel. Jewish tradition remembers this early world through the Torah: the patriarchs, slavery in Egypt, the Exodus and the covenant at Sinai. Ancient inscriptions and archaeology add their own evidence. Here both are told side by side, and every line says whether it is attested, disputed, or tradition.",
 "from":-1400,"to":2030,
 "stops":[
  {"year":-1207,"label":"1207 BC","title":"Israel is named","era":"data/eras/1207bc.json","file":"data/stories/jews/1207bc.json",
   "years":"1207–c. 1150 BC","summary":"Around 1208 BC Pharaoh Merneptah names a people called Israel on a stone, the oldest known mention of the name. Then the palace world of the Late Bronze Age falls, the Sea Peoples arrive, and new villages spread across the hills of Canaan."},
  {"year":-1150,"label":"c. 1150 BC","title":"Villages in the hills","era":"data/eras/1150bc.json","file":"data/stories/jews/1150bc.json",
   "years":"c. 1150–1000 BC","summary":"The Philistines hold five cities on the coast while the hill villages of Israel grow. Jewish tradition tells of Shiloh, the Judges and Saul, the first king; the chapter ends with what can and cannot be known about David."},
  {"year":-1000,"label":"c. 1000 BC","title":"David and Solomon: tradition and evidence","era":"data/eras/1000bc.json","file":"data/stories/jews/1000bc.json",
   "years":"c. 1000–930 BC","summary":"The Bible tells of David's Jerusalem and Solomon's temple, and archaeologists still debate how large their kingdom was. Tradition and evidence are told side by side, until the kingdom divides into Israel and Judah."},
  {"year":-930,"label":"c. 930 BC","title":"Israel and Judah","era":"data/eras/930bc.json","file":"data/stories/jews/930bc.json",
   "years":"c. 930–841 BC","summary":"Israel and Judah live side by side among Aram, Moab and a rising Assyria. Omri makes Samaria a capital, and stones from Qarqar, Moab, Dan and Nimrud name Israel's kings, down to Jehu's tribute in 841 BC."},
  {"year":-722,"label":"722 BC","title":"Fall of Samaria","era":"data/eras/722bc.json","file":"data/stories/jews/722bc.json",
   "years":"c. 841–722 BC","summary":"Aram presses on Israel, then Assyria returns to stay. Jeroboam II's Israel prospers and Amos and Hosea speak out, until Tiglath-pileser III takes Galilee and Samaria falls. Its people are carried off, and Judah stands alone."},
  {"year":-701,"label":"701 BC","title":"Sennacherib at Jerusalem","era":"data/eras/701bc.json","file":"data/stories/jews/701bc.json",
   "years":"c. 715–701 BC","summary":"Hezekiah rules Judah, Ashdod's revolt fails, and when Sargon dies the west rises. Sennacherib marches, takes Lachish and shuts Hezekiah up in Jerusalem 'like a bird in a cage'. The Bible and Assyria tell two different endings, and Judah survives, smaller."},
  {"year":-586,"label":"586 BC","title":"The First Temple destroyed","era":"data/eras/586bc.json","file":"data/stories/jews/586bc.json",
   "years":"c. 687–586 BC","summary":"Assyria falls and Babylon rises. Josiah is killed at Megiddo, Nebuchadnezzar takes Jerusalem in 597 BC, and in 586 or 587 BC the city is burned. The Temple is destroyed, many are taken to Babylon, and a remnant remains in the land."},
  {"year":-538,"label":"538 BC","title":"Return under Persia","era":"data/eras/538bc.json","file":"data/stories/jews/538bc.json",
   "years":"c. 556–516 BC","summary":"Cyrus takes Babylon in 539 BC. The Cyrus Cylinder records a policy of return; the Bible tells a specific decree for Jerusalem. Some Judean families come home to a small Persian province called Yehud, and in 516 BC, the Bible says, a Second Temple is dedicated."},
  {"year":-516,"label":"516 BC","title":"The Second Temple"},
  {"year":-167,"label":"167 BC","title":"The Maccabees","era":"data/eras/167bc.json","file":"data/stories/jews/167bc.json",
   "years":"c. 332–140s BC","summary":"Alexander takes the Persian empire. Judaea passes from the Ptolemies to the Seleucids. A crisis in 167 BC, told in the books of the Maccabees, leads to a revolt in the hills, the rededication of the Second Temple, and the rise of a Hasmonean house. In time, Rome will come."},
  {"year":-63,"label":"63 BC","title":"Rome arrives","era":"data/eras/63bc.json","file":"data/stories/jews/63bc.json",
   "years":"c. 67–37 BC","summary":"Two Hasmonean brothers fight for the throne, and both look to Rome. In 63 BC Pompey takes the Temple mount after a three-month siege. Judaea becomes a smaller land paying tribute, Rome's civil wars sweep over it, and in 37 BC Herod, named king by the Roman Senate, takes Jerusalem."},
  {"year":-37,"label":"37 BC","title":"Herod the King","era":"data/eras/37bc.json","file":"data/stories/jews/37bc.json",
   "years":"37–4 BC","summary":"Herod, named king by Rome, rules Judaea for more than thirty years. He survives the fall of Antony, rebuilds the Temple on a vast platform whose walls still stand, founds Caesarea, and builds Herodium and the palaces of Masada, while killing much of his own family. At his death his kingdom is split between three sons."},
  {"year":70,"label":"AD 70","title":"The Second Temple destroyed",
   "summary":"Coming soon. Judaea comes under Roman governors, a great revolt breaks out, and in AD 70 the Temple is destroyed.",
   "soon":{"title":"The Second Temple destroyed","text":"Next chapter coming soon. Herod's kingdom has been split in three under Rome. What becomes of those shares, and of this people under the emperors, is where the next chapter begins.",
     "hl":["jerusalem"],"focus":{"c":[35.2,31.7],"k":6}}},
  {"year":135,"label":"AD 135","title":"Bar Kokhba revolt ends"},
  {"year":638,"label":"AD 638","title":"Arab conquest of Jerusalem"},
  {"year":1948,"label":"1947–48","title":"Partition and war"},
  {"year":1979,"label":"1979","title":"Egypt–Israel peace"}]
}
STOP = {
 "story":"jews","year":-1207,"label":"1207 BC","title":"Israel is named",
 "keyObjects":["israelp","hills","jerusalem","shechem","ashkelon","gezer","yenoam","jordan"],
 # the opening film: a short opener and a bridge line, then chapters 2 and 3 (see narration_jews_1207.py)
 "transitionIn":{"text":"The first chapter of the Jewish story on this map. Egypt, Hatti, Assyria and Babylon are the great powers. In the hills of Canaan lives a people called Israel.",
   "title":"The world of 1207 BC","ambient":"desert","beats":NAR.clean(NAR.INTRO_BEATS)},
 "transitionOut":{"to":-1150,"text":"Next: the hill villages grow over the following generations. In Jewish memory this is the time of the Judges, when the tribes lived without a king."},
 "events":[
  {"id":"kadesh","kicker":"Background","title":"A land between empires","date":"1274 BC","cert":A,
   "text":"At Kadesh in Syria, Ramesses II of Egypt fought the Hittite king Muwatalli II in one of the largest chariot battles of the ancient world. Both kings claimed victory. In the years that followed, the frontier settled: the Hittites kept Syria, and Egypt kept Canaan.",
   "why":"The land where Israel would soon appear lay on Egypt's side of this line. Again and again in Jewish history, life in this narrow land would be shaped by the great powers on either side.",
   "claims":[["Battle of Kadesh, year 5 of Ramesses II (1274 BC in the usual chronology).",A,["bryce","kuhrt"]],["Ramesses' own account of personal triumph is royal propaganda. Most historians see a stalemate.",D,["bryce","vdm"]]],
   "src":["bryce","kuhrt","vdm"],"objects":["kadesh","orontes","hatti","egypt","piramesses"],"focus":{"c":[36.0,33.8],"k":2.6},"hl":["kadesh","orontes"]},
  {"id":"treaty","kicker":"Background","title":"Peace between Egypt and Hatti","date":"c. 1259 BC","cert":A,
   "text":"In Ramesses II's 21st year, Egypt and the Hittite king Hattusili III made one of the oldest peace treaties known. It was written on silver tablets. Copies survive in hieroglyphs on temple walls at Karnak and the Ramesseum, and in Akkadian on clay tablets found at Hattusa.",
   "why":"The peace held for the rest of the century. Canaan stayed under Egyptian rule, with its roads, garrisons and tribute. This is the world in which Israel's name first enters writing.",
   "claims":[["Treaty of year 21 of Ramesses II with Hattusili III.",A,["bryce2006","beckman"]],["Egyptian copies at Karnak and the Ramesseum; Akkadian tablets at Hattusa.",A,["bryce2006","beckman"]]],
   "src":["bryce2006","beckman"],"objects":["hattusa","thebes","egypt","hatti","carchemish"],"focus":{"c":[34.5,34.0],"k":1.3},"hl":["hattusa","thebes"]},
  {"id":"canaan","kicker":"The land","title":"Canaan under Egypt","date":"13th century BC","cert":A,
   "text":"Canaan was a patchwork of small city-states, each with its own ruler and Egypt as overlord. Egyptian troops sat at Gaza and Beth-Shean, and a fortified road, the Ways of Horus, linked Egypt to Canaan. A century earlier, local rulers of Jerusalem, Shechem, Gezer and Megiddo wrote clay letters to Pharaoh, each asking for his favour.",
   "why":"Many of these names run through the Hebrew Bible: Jerusalem, Shechem, Hebron, Megiddo, Hazor, Gezer. They were already old towns long before Israel had kings. The great city of Hazor in the north had probably already been destroyed.",
   "claims":[["Egyptian garrisons at Gaza and Beth-Shean; forts along the Ways of Horus.",A,["morris"]],["Amarna letters from rulers of Jerusalem, Shechem, Gezer and Megiddo (14th century BC).",A,["moran"]],["Hazor was destroyed in the 13th century BC. Who destroyed it, and exactly when, is disputed.",D,["zuckerman","fink2005"]],["The Book of Joshua tells that Joshua conquered Hazor and burned it.",T,["bible"]]],
   "src":["morris","moran","killebrew","zuckerman"],"objects":["gaza","bethshean","megiddo","jerusalem","shechem","gezer","hazor","wayshorus","coastroad","canaanites"],"focus":{"c":[35.1,32.2],"k":5.5},"hl":["gaza","bethshean","jerusalem","shechem","megiddo"]},
  {"id":"exodus","kicker":"Jewish tradition","title":"The memory of Egypt","date":"Tradition, no fixed date","cert":T,
   "text":"The Hebrew Bible tells how the children of Israel, descendants of Abraham, Isaac and Jacob, went down to Egypt and were enslaved there. God brought them out under the leadership of Moses. At Mount Sinai they received the Torah, and after forty years in the wilderness they came to the land of Canaan.",
   "why":"For Jews, the Exodus is the founding memory: the story of becoming a free people bound by a covenant with God. It is retold every year at the Passover Seder, and it shapes prayer and law: 'you shall not wrong a stranger, for you were strangers in the land of Egypt' (Exodus 22:21 (22:20 in the Hebrew numbering)).",
   "claims":[["The account of slavery, Exodus, Sinai and the wilderness is told in the Torah (Exodus to Deuteronomy).",T,["bible"]],["Exodus 1:11 names the store-cities Pithom and Raamses. Many scholars connect Raamses with Pi-Ramesses, the residence of Ramesses II.",D,["killebrew","pusch"]],["People from Canaan did live and work in New Kingdom Egypt, and Egypt ruled Canaan, so contact between the two lands was real.",A,["killebrew","morris"]],["No Egyptian text found so far mentions Moses or the Exodus. Scholars differ on how the memory relates to history, from a large historical exodus to the experience of a smaller group.",D,["killebrew","faust","finkelstein"]]],
   "src":["bible","killebrew","faust"],"objects":["piramesses","sinai","nile","egypt","israelp"],"focus":{"c":[32.6,30.2],"k":2.6},"hl":["piramesses","sinai"]},
  {"id":"assyria","kicker":"The wider world","title":"Assyria on the rise","date":"c. 1243–1207 BC","cert":A,
   "text":"Far to the east, Tukulti-Ninurta I of Assyria defeated the Hittites near Nihriya, captured the Babylonian king Kashtiliashu IV and plundered Babylon, carrying off the statue of the god Marduk. He built himself a new capital, Kar-Tukulti-Ninurta. Around 1207 BC he was killed there by one of his sons.",
   "why":"For now Assyria is far away. Five centuries later Assyria would conquer the kingdom of Israel and take Samaria (722 BC), one of the great turning points in Jewish history.",
   "claims":[["Reign c. 1243–1207 BC; capture of Kashtiliashu IV and of Babylon.",A,["grayson","chron","brinkman"]],["Killed by his son(s) in a revolt; Ashur-nadin-apli followed.",A,["chron","grayson"]],["His claim to have carried off '28,800 Hittites' is a royal boast; the number cannot be checked.",D,["riao"]]],
   "src":["grayson","chron","brinkman","during"],"objects":["assyria","assur","kartn","babylon","babylon_s","tigris","euphrates"],"focus":{"c":[43.8,34.3],"k":2.8},"hl":["assur","kartn","babylon"]},
  {"id":"year5","kicker":"Crisis","title":"Famine, war and the 'Sea Peoples'","date":"c. 1208 BC","cert":A,
   "text":"In Merneptah's fifth year, Libyans under their chief Meryey invaded Egypt with allies the Egyptians named Ekwesh, Teresh, Lukka, Sherden and Shekelesh, groups modern scholars call 'Sea Peoples'. Merneptah defeated them. In the same years he sent grain to the Hittites, as he says, 'to keep alive' the land of Hatti in a famine.",
   "why":"The old order was starting to break. Over the next decades, palaces fell from Greece to Syria. In the hills of Canaan, a new village society would grow in the gap that opened up, and among the later newcomers on the coast were the Philistines, well known from the Bible.",
   "claims":[["The Libyan war of year 5 and the named allies come from Merneptah's Great Karnak Inscription.",A,["kitchen4","cline"]],["Grain shipped to Hatti 'to keep alive' the land.",A,["kitchen4","cline"]],["The Bronze Age collapse had many causes, including drought, earthquakes, war and broken trade. How much each mattered is disputed.",D,["cline"]],["The Peleset (Philistines) appear under Ramesses III, a generation later.",A,["yasur","cline"]]],
   "src":["kitchen4","cline","yasur"],"objects":["seapeoples","libyans","medsea","ugarit","cyprus","hatti"],"focus":{"c":[30.5,33.0],"k":1.3},"hl":["seapeoples","libyans","ugarit"]},
  {"id":"stele","kicker":"The first mention","title":"'Israel' in stone","date":"c. 1208/1207 BC","cert":A,
   "text":"In the same year Merneptah set up a victory hymn in his temple at Thebes. Near its end come a few lines about Canaan: 'Canaan is plundered with every evil. Ashkelon is carried off, Gezer is seized, Yenoam is made non-existent. Israel is laid waste, its seed is not.' The cities are written with the sign for a foreign land. Israel is written with the sign for a people.",
   "why":"This is the oldest known mention of Israel outside the Bible. It shows that a group called Israel lived in Canaan around 1208 BC, distinct enough for Egypt to name it beside the old cities. Pharaoh's boast that Israel was finished did not come true: more than 3,200 years later the name of Israel lives on in the Jewish people.",
   "claims":[["Text of the Merneptah Stele, year 5. Quotation in standard translation.",A,["stele","kitchen4"]],["Israel is written with the determinative for a people, the cities with the sign for a foreign land.",A,["hasel"]],["Whether 'seed' means grain or descendants is debated.",D,["hasel"]],["The stele does not say where Israel lived. Most scholars place it in Canaan, many in the central hill country.",D,["hasel","fink2013"]],["Found by Flinders Petrie in 1896 in Merneptah's mortuary temple in western Thebes; the stone is a reused stele of Amenhotep III.",A,["petrie1897","stele"]]],
   "src":["stele","kitchen4","hasel","petrie1897"],"pic":{"src":"images/merneptah.webp","cap":"The Merneptah Stele, Egyptian Museum, Cairo. Photograph by Onceinawhile, 2022. CC BY-SA 4.0."},
   "objects":["israelp","ashkelon","gezer","yenoam","thebes"],"focus":{"c":[35.0,31.95],"k":5.5},"hl":["israelp","ashkelon","gezer","yenoam"]},
  {"id":"villages","kicker":"The land of Israel","title":"New villages in the hills","date":"c. 1200–1000 BC","cert":D,
   "text":"Over the next two centuries, small farming villages spread across the central hill country, where few people had lived before. Surveys count about 30 sites there in the 13th century BC and about 250 by the end of the Iron Age I, around 1000 BC.",
   "why":"These hills, around Shechem, Shiloh, Jerusalem and Hebron, became the heartland of the later kingdoms of Israel and Judah. Jewish tradition remembers this as the time of the Judges: 'In those days there was no king in Israel' (Judges 21:25).",
   "claims":[["About 30 sites and 50 hectares in the 13th century BC; about 250 sites and 220 hectares in late Iron I.",A,["fink2013"]],["Population about 10,000 rising to about 45,000. These figures are calculated from built-up area, so they are rough.",D,["fink2013"]],["Many archaeologists identify these villagers with early Israel. Others caution that pottery and houses alone cannot show who people felt they were.",D,["faust","fink2013","killebrew"]],["Few or no pig bones are found at these hill sites, and some scholars link this to Israelite identity.",D,["faust"]],["The Book of Judges tells of tribes led by judges such as Deborah and Gideon.",T,["bible"]]],
   "src":["fink2013","finkelstein","faust"],"objects":["hills","izbetsartah","shechem","jerusalem","hebron","jordan","deadsea","jezreel"],"focus":{"c":[35.25,31.95],"k":6.5},"hl":["hills","izbetsartah","shechem","jerusalem","hebron"]}
 ]
}

# ---------- explore progress: the key objects of this stop ----------
STOP["explore"] = {
 "key":["israelp","hills","izbetsartah","jerusalem","shechem","jordan","gezer","ashkelon","yenoam","megiddo","egypt","seapeoples"],
 "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device. When you are ready, press Play to move on to c. 1150 BC."
}

# ---------- play: timed transition 1207 BC -> c. 1150 BC ----------
# A beat runs its steps together; beats run one after another.
# Step types: caption, focus, migration, border, battle, year (+ optional audio cue on any beat: "audio":"path.mp3").
# Every caption carries cert + sources. Uncertain movements are dashed and marked Disputed.
STOP["play"] = {
 "to":-1150, "title":"From 1207 BC to c. 1150 BC",
 "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
 "zoneObjects":{"philistia":"philistines","highlands":"israelp"},
 # sound (js/app.js, assets/sfx/README.md): the scene's ambient loop; battle, migration, border and year
 # steps get a default effect; "sfx" overrides it (null = none) and "sfxHold" (ms) lets it play out
 "ambient":"desert",
 # the narrated beats, one recorded line each (build/narration_jews_1207.py, audio from build/narrate.py)
 "beats":NAR.clean(NAR.PLAY)
}


# ---------- quick version: the whole chapter in about two minutes (build/narration_jews_1207.py QUICK) ----------
# Offered next to the full film when the chapter starts ("Quick" or "Full"); deep link ?ch=1&quick=1.
# It ends on the same map as Play, so Chapter 2 follows on. A later "story so far" recap would be one more reel like this.
STOP["quick"] = {"title":"Chapter 1 in brief", "ambient":"desert", "beats":NAR.clean(NAR.QUICK)}

# ---------- c. 1150 BC: villages in the hills (opening film + Play to c. 1000 BC, build/narration_jews_1150.py) ----------
# No big fact boxes (events) yet: this stop is told by its two films. The map is the end state of the
# 1207 BC Play (data/eras/1150bc.json, built in make_data.py). David's kingdom gets no border.
STOP1150 = {
 "story":"jews","year":-1150,"label":"c. 1150 BC","title":"Villages in the hills",
 "keyObjects":["israelp","hills","shiloh","philistines","ashdod","ekron","gath","jerusalem","telqasile","dor"],
 "transitionIn":{"text":"About 1150 BC. Egypt's empire is gone from Canaan. Philistine cities lie on the coast, Israelite villages in the hills, and Jewish tradition remembers this as the age of the Judges.",
   "title":"c. 1150 BC: villages, judges and the first kings","ambient":"desert","beats":NAR1150.clean(NAR1150.INTRO_BEATS)},
 "transitionOut":{"to":-1000,"text":"Next: the Philistine cities, Shiloh and the Judges, Saul and David. Tradition and archaeology are told side by side, and where scholars disagree, each view is given."},
 "events":[],
 "explore":{
  "key":["israelp","hills","shiloh","philistines","ashdod","ashkelon","ekron","gath","gaza","telqasile","dor","jerusalem"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device. When you are ready, press Play to move on to c. 1000 BC."},
 "play":{
  "to":-1000, "title":"From c. 1150 BC to c. 1000 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","israel":"israelp"},
  "ambient":"desert",
  "beats":NAR1150.clean(NAR1150.PLAY)}
}
# quick version of Chapter 2 (build/narration_jews_1150.py QUICK), offered next to the full film
STOP1150["quick"] = {"title":"Chapter 2 in brief", "ambient":"desert", "beats":NAR1150.clean(NAR1150.QUICK)}


# ---------- c. 1000 BC: David and Solomon (Chapter 3: opening film + Play to c. 930 BC, build/narration_jews_1000.py) ----------
# The map is the end state of the c. 1150 BC Play plus dashed Ammon, Moab and Edom (data/eras/1000bc.json, make_data.py).
# No border for David or Solomon. The Play draws the split of c. 930 BC (ISRAEL north, JUDAH south) and ends on a teaser.
STOP1000 = {
 "story":"jews","year":-1000,"label":"c. 1000 BC","title":"David and Solomon: tradition and evidence",
 "keyObjects":["jerusalem","hebron","gibeon","motza","gezer","megiddo","hazor","nahas","rabbah","tyre","israelp","philistines"],
 "transitionIn":{"text":"About 1000 BC. No empire rules the land. Philistine cities hold the coast, Tyre trades across the sea, and in the Hebrew Bible David is king in Jerusalem.",
   "title":"c. 1000 BC: David, Solomon and the split","ambient":"desert","beats":NAR1000.clean(NAR1000.INTRO_BEATS)},
 "transitionOut":{"to":-930,"text":"Next: David's Jerusalem, his wars and heirs, Solomon's temple and gates, and the split into Israel and Judah. Tradition and archaeology are told side by side, and where scholars disagree, each view is given."},
 "events":[
  {"id":"gates","kicker":"Archaeology","title":"The six-chambered gates","date":"10th–9th century BC","cert":D,
   "text":"The Bible says Solomon built Hazor, Megiddo and Gezer. In the 1950s Yigael Yadin found city gates of the same plan at all three, each with six chambers, and called them Solomon's gates. Israel Finkelstein later moved them about a century down, to the kings of the northern kingdom. At Gezer, radiocarbon dates published in 2023 put the level with the gate back in the 10th century BC.",
   "why":"Was Solomon a great builder, as the Bible says? The gates are one of the main tests. They show planned building in these years, but not who ordered it, and Hazor and Megiddo are still argued over.",
   "claims":[["'Solomon built Hazor, Megiddo and Gezer' (1 Kings 9:15).",T,["bible"]],["Yadin identified the six-chambered gates at Hazor, Megiddo and Gezer as Solomonic.",A,["yadin1958"]],["Finkelstein's 'low chronology' dates these levels to the 9th century BC.",D,["fink1996"]],["Radiocarbon dates for Gezer Stratum 8, with the gate: built c. 998–957 BC, destroyed c. 969–940 BC (68% ranges). Similar gates are also found elsewhere, so the plan alone does not prove a single builder.",D,["webster2023"]]],
   "src":["yadin1958","fink1996","webster2023","bible"],"objects":["gezer","megiddo","hazor"],"focus":{"c":[35.2,32.45],"k":4.2},"hl":["gezer","megiddo","hazor"]},
  {"id":"copper","kicker":"The neighbours","title":"The copper of Edom","date":"c. 1100–850 BC","cert":A,
   "text":"After Egypt left Canaan, copper smelting in the Arabah valley did not stop. At Khirbet en-Nahas in Faynan and at Timna, huge slag heaps and radiocarbon dates show production on a large scale in the 11th to 9th centuries BC, run by people who mostly lived in tents.",
   "why":"Archaeologists look for stone palaces to find kingdoms. Edom's copper shows that a strong, organised society can leave few buildings. Some scholars call this the 'architectural bias', and it matters for how we judge David's kingdom too.",
   "claims":[["Large-scale smelting at Khirbet en-Nahas and Timna in the 11th–9th centuries BC, dated by radiocarbon.",A,["levy2014","benyosef2019"]],["That this was run by an Edomite polity of largely nomadic people, and what that says about early kingdoms, is debated.",D,["benyosef2019"]],["The Bible says David put garrisons in Edom (2 Samuel 8:14).",T,["bible"]]],
   "src":["levy2014","benyosef2019"],"objects":["nahas","timna","edom","bozrah"],"focus":{"c":[35.3,30.4],"k":5},"hl":["nahas","timna","bozrah"]},
  {"id":"temple","kicker":"Jewish tradition","title":"The temple: text and parallels","date":"Tradition: 10th century BC","cert":T,
   "text":"The Book of Kings describes Solomon's temple in detail: a porch, a great hall and an inner room, the Holy of Holies, where the Ark of the Covenant stood. No trace of it has been found, because the Temple Mount is a holy place and cannot be excavated. Temples with a three-part plan are known from this wider world, including at Ain Dara in Syria. Scholars compare that plan with the one described in 1 Kings 6. A small temple of this age was found at Tel Motza, just outside Jerusalem.",
   "why":"The Temple in Jerusalem became the centre of Jewish worship. After it was destroyed, prayer took its place: Jews still face Jerusalem when they pray, as Solomon asks in his dedication prayer.",
   "claims":[["The building and dedication of the temple: 1 Kings 6–8.",T,["bible"]],["The temple at Ain Dara has a three-part plan.",A,["monson2000"]],["Scholars compare that plan with the one described in 1 Kings 6.",D,["monson2000"]],["Tel Motza: an Iron IIA temple with altar and courtyard, late 10th–early 9th century BC.",A,["kisilevitz2015"]],["A stone shrine model from Khirbet Qeiyafa has a recessed doorframe that some compare with 1 Kings 6:31.",D,["garfinkelmumcuoglu2016"]],["Facing Jerusalem in prayer, from 1 Kings 8.",T,["berakhot30a"]]],
   "src":["bible","monson2000","kisilevitz2015","garfinkelmumcuoglu2016","berakhot30a"],"objects":["jerusalem","motza","aindara","qeiyafa"],"focus":{"c":[35.2,31.8],"k":9},"hl":["jerusalem","motza"]},
  {"id":"monarchy","kicker":"The big question","title":"Was there a united monarchy?","date":"c. 1000–930 BC","cert":D,
   "text":"The Bible tells of one kingdom of all Israel under Saul, David and Solomon, which split in two after Solomon. Some historians, such as Israel Finkelstein, think the north and Judah were separate from the start, and that the 'united monarchy' is a later ideal. Others, such as Amihai Mazar, think a modest kingdom ruled from Jerusalem is the best reading of the evidence.",
   "why":"A 9th-century BC stele from Tel Dan names the 'House of David', so a dynasty named after David ruled Judah within about a century and a half. How large and how rich that kingdom was at the start is still open.",
   "claims":[["One kingdom under David and Solomon, split after Solomon: 2 Samuel to 1 Kings 12.",T,["bible"]],["The north and Judah were separate from the start; the united monarchy is a later ideal.",D,["finksilb2006","fink2013"]],["A modest united kingdom in the 10th century BC is the best reading of the evidence.",D,["mazar2010"]],["The Tel Dan stele names the 'House of David' (9th century BC).",A,["biran1993","biran1995"]]],
   "src":["finksilb2006","mazar2010","biran1995","bible"],"objects":["jerusalem","shechem","dan","israelp"],"focus":{"c":[35.3,32.3],"k":4},"hl":["jerusalem","shechem","dan"]},
  {"id":"mesha","kicker":"A neighbour's voice","title":"The Mesha stele","date":"c. 840 BC","cert":A,
   "text":"About a century after the split, Mesha, king of Moab, set up a stone at Dibon boasting that he had thrown off the rule of Israel's king Omri and his son. It was found in 1868 and is now in the Louvre. In a broken line near the end, André Lemaire proposed reading 'House of David'. Others read a king's name, Balak, instead.",
   "why":"It is Moab's own side of a story the Bible tells too (2 Kings 3). If the reading is right, it is a second 9th-century witness to a dynasty named after David.",
   "claims":[["Mesha of Moab's inscription from Dibon, naming Omri king of Israel.",A,["lemaire1994","langlois2019"]],["Line 31 reads 'House of David': hypothetical but the most probable reading.",D,["lemaire1994","langlois2019"]],["Line 31 cannot read 'House of David'; the name may be Balak.",D,["finknaamanromer2019"]],["Mesha's revolt against Israel: 2 Kings 3.",T,["bible"]]],
   "src":["lemaire1994","langlois2019","finknaamanromer2019","bible"],"objects":["dibon","moab"],"focus":{"c":[35.78,31.5],"k":8},"hl":["dibon"]}
 ],
 "explore":{
  "key":["jerusalem","hebron","gibeon","tyre","rabbah","nahas","gezer","megiddo","hazor","motza","philistines","israelp"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device. When you are ready, press Play to move on to c. 930 BC."},
 "play":{
  "to":-930, "title":"From c. 1000 BC to c. 930 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","israel":"israelp","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah"},
  "ambient":"desert",
  "beats":NAR1000.clean(NAR1000.PLAY)}
}

STOP930 = {
 "story":"jews","year":-930,"label":"c. 930 BC","title":"Israel and Judah",
 "keyObjects":["israelk","judah","samaria","jerusalem","jezreelcity","tirzah","dan","damascus","qarqar","dibon","kalhu","tyre"],
 "transitionIn":{"text":"About 930 BC. Two kingdoms share the hills: Israel in the north and Judah in the south, ruled from Jerusalem by the House of David. Egypt's Shoshenq has passed through, and Assyria is about to march west.",
   "title":"c. 930 BC: Israel and Judah","ambient":"desert","beats":NAR930.clean(NAR930.INTRO_BEATS)},
 "transitionOut":{"to":-722,"text":"Next: wars between the two kingdoms, the House of Omri and its capital Samaria, Elijah in tradition, Ahab at Qarqar, Mesha's revolt in Moab, and Jehu and Hazael. Here, for the first time, Israel's neighbours name its kings in their own inscriptions."},
 "events":[
  {"id":"shoshenq","kicker":"Egypt's side","title":"The pharaoh's list at Karnak","date":"c. 925 BC","cert":A,
   "text":"On the Bubastite Portal at Karnak, Shoshenq I, founder of Egypt's 22nd Dynasty, carved a long list of places in the land. Many names can be read: Megiddo, Taanach, Beth-shean, Gibeon, Mahanaim and Penuel across the Jordan, and many small places in the Negev. Jerusalem is not among the names that survive. A fragment of a stone with his name was found at Megiddo.",
   "why":"The Bible says Shishak came up against Jerusalem and took the temple treasures (1 Kings 14:25–26). Karnak is Egypt's own record of a campaign the Bible also tells, so the two can be read side by side.",
   "claims":[["Shoshenq I's list at Karnak names Megiddo, Taanach, Beth-shean, Gibeon and places east of the Jordan and in the Negev.",A,["wilson2005","kitchen1996"]],["Jerusalem is not among the names that survive; the list is partly damaged.",A,["wilson2005"]],["Rehoboam paid tribute and Jerusalem was spared.",D,["kitchen1996"]],["Shishak takes the treasures of the temple: 1 Kings 14:25–26.",T,["bible"]],["A Shoshenq fragment was found at Megiddo in 1925–26; perhaps from a building inscription rather than a stele.",A,["bendorfink2023"]]],
   "src":["wilson2005","kitchen1996","bendorfink2023","bible"],"objects":["thebes","megiddo","gibeon","bethshean","negev"],"focus":{"c":[34.0,29.5],"k":1.9},"hl":["thebes","megiddo","gibeon"]},
  {"id":"samaria","kicker":"Archaeology","title":"Samaria, Omri's capital","date":"c. 880–841 BC","cert":A,
   "text":"Omri moved Israel's capital from Tirzah to a new site, Samaria. On the summit, excavators found a royal compound with walls of finely cut stone and, nearby, carved ivories in Phoenician style. Jezreel, above the great valley, had a large enclosure with a moat. Israel Finkelstein groups these sites as 'Omride architecture'.",
   "why":"The Bible gives Omri only a few verses and judges him harshly. Archaeology and his neighbours show a strong king: Assyria called Israel 'the House of Omri', and Moab remembered his rule.",
   "claims":[["Omri bought the hill of Samaria from Shemer for two talents of silver: 1 Kings 16:24.",T,["bible"]],["The first palace on the summit (Building Period I) is Omride.",D,["franklin2004","fink2000"]],["Phoenician-style ivories from Samaria.",A,["crowfoot1938"]],["The royal enclosure at Jezreel: 9th century BC, short-lived.",A,["ussishkin1997"]],["Assyrian texts call Israel the House of Omri.",A,["grayson1996"]]],
   "src":["franklin2004","fink2000","crowfoot1938","ussishkin1997","grayson1996","bible"],"objects":["samaria","jezreelcity","tirzah","megiddo"],"focus":{"c":[35.27,32.42],"k":9},"hl":["samaria","jezreelcity","tirzah"]},
  {"id":"elijah","kicker":"Jewish tradition","title":"Elijah the prophet","date":"Tradition: 9th century BC","cert":T,
   "text":"In the Book of Kings, Elijah confronts Ahab and Jezebel. He calls the people to choose on Mount Carmel, hears a 'still small voice' at Horeb, condemns the killing of Naboth at Jezreel, and is taken to heaven in a chariot of fire. The prophet Malachi says God will send Elijah before the great day of the Lord.",
   "why":"Elijah lives on in Jewish practice: a cup of wine is poured for him at every Passover Seder, a chair is set for him at every circumcision, and the words of the people on Carmel, 'The Lord, He is God', close the Yom Kippur prayers. Many scholars think the stories took their present shape long after Ahab's time.",
   "claims":[["Elijah's stories: 1 Kings 17–19, 21 and 2 Kings 1–2; Malachi 3:23.",T,["bible"]],["The cup of Elijah at the Passover Seder.",A,["ejelijahcup"]],["The chair of Elijah at circumcision.",A,["jeelijahchair"]],["'The Lord, He is God' said seven times at the end of Yom Kippur.",A,["neilah623"]],["The Elijah–Elisha stories were added to Kings in the exilic and post-exilic periods.",D,["otto2003"]]],
   "src":["bible","ejelijahcup","jeelijahchair","neilah623","otto2003"],"objects":["carmel","zarephath","jezreelcity","samaria"],"focus":{"c":[35.2,32.9],"k":6},"hl":["carmel","zarephath","jezreelcity"]},
  {"id":"qarqar","kicker":"Assyria's side","title":"Qarqar, 853 BC: Ahab on an Assyrian stone","date":"853 BC","cert":A,
   "text":"Shalmaneser III of Assyria marched west and met a coalition of twelve kings at Qarqar on the Orontes. His Kurkh Monolith lists them: Hadad-ezer of Damascus, Irhuleni of Hamath, and 'Ahab the Israelite' with 2,000 chariots and 10,000 soldiers, as well as troops from Egypt and Byblos, and Gindibu the Arab with 1,000 camels. Shalmaneser claims a great victory, but he did not take Damascus or Hamath and fought the same alliance again in 849, 848 and 845 BC.",
   "why":"It is one of the earliest records outside the Bible to name a king of Israel, and it shows Israel as a major power of its day. The Bible does not mention the battle.",
   "claims":[["Kurkh Monolith: the coalition at Qarqar, with Ahab the Israelite, 2,000 chariots and 10,000 troops.",A,["grayson1996","bmkurkh"]],["The 2,000 chariots may be a scribal error, perhaps for 200.",D,["naaman1976"]],["Gindibu the Arab, the earliest mention of Arabs.",A,["ephal1982"]],["Qarqar was a check on Assyria; Shalmaneser came back in 849, 848 and 845 BC.",D,["yamada2000"]],["Ahab dies in battle at Ramoth-gilead: 1 Kings 22.",T,["bible"]]],
   "src":["grayson1996","bmkurkh","yamada2000","naaman1976","ephal1982","bible"],"objects":["qarqar","hamath","kurkh","damascus","byblos"],"focus":{"c":[37.5,35.6],"k":3.2},"hl":["qarqar","hamath","kurkh"]},
  {"id":"mesharevolt","kicker":"A neighbour's voice","title":"Mesha's revolt: Moab's side","date":"c. 850–840 BC","cert":A,
   "text":"Mesha of Moab wrote that Omri had oppressed Moab 'for many days' and that he himself had beaten Omri's son. He took Ataroth, where 'the men of Gad' had lived from of old, and Nebo, from where he carried off 'the vessels of Yahweh'. He also took Medeba and Yahaz. The Bible tells of a campaign by Israel, Judah and Edom against him, which ended when Mesha offered his eldest son on the wall.",
   "why":"It is one of the oldest mentions of the name of Israel's God outside the Bible, and a rare case where both sides of a war speak. Mesha boasts that 'Israel has perished forever'; it had not.",
   "claims":[["Omri, his son, Ataroth and the men of Gad, Nebo and the vessels of Yahweh, Medeba: the Mesha stele.",A,["dearman1989","louvremesha"]],["Which son of Omri is meant, and how Mesha's 40 years fit, is debated.",D,["dearman1989"]],["Mesha the sheep breeder, the campaign of three kings and the end on the wall: 2 Kings 3.",T,["bible"]],["Found at Dhiban in 1868; broken in 1869; restored from a squeeze.",A,["louvremesha","dearman1989"]]],
   "src":["dearman1989","louvremesha","bible"],"objects":["dibon","ataroth","nebo","medeba","moab"],"focus":{"c":[35.75,31.6],"k":8},"hl":["dibon","ataroth","nebo","medeba"]},
  {"id":"teldanjehu","kicker":"Aram's side","title":"Who killed the two kings?","date":"841 BC","cert":D,
   "text":"The Bible says the army commander Jehu killed Joram, king of Israel, and Ahaziah, king of Judah, at Jezreel, and ended the House of Omri. A broken Aramaic stele from Tel Dan, very likely set up by Hazael of Damascus, has its king claim that he killed '[Jo]ram son of [Ahab], king of Israel' and '[Ahaz]iah ... of the House of David'. The names are partly restored.",
   "why":"Two sources, two killers. William Schniedewind suggests both may be partly right: Jehu may have acted as Hazael's ally. Either way, the stele is the clearest early text naming the House of David.",
   "claims":[["Jehu kills Joram and Ahaziah: 2 Kings 9.",T,["bible"]],["The Tel Dan stele: a king of Aram claims to have killed the king of Israel and the king of the House of David.",A,["biran1995"]],["The names Joram and Ahaziah are restored.",D,["biran1995","schniedewind1996"]],["Hazael as author; Jehu as his agent.",D,["schniedewind1996"]]],
   "src":["biran1995","schniedewind1996","bible"],"objects":["dan","jezreelcity","damascus","aramdamascus"],"focus":{"c":[35.6,32.9],"k":6},"hl":["dan","jezreelcity","damascus"]},
  {"id":"blackobelisk","kicker":"Assyria's side","title":"The Black Obelisk: Jehu's tribute","date":"841 BC","cert":A,
   "text":"In 841 BC Shalmaneser III marched west again, shut Hazael up in Damascus, and took tribute from Tyre, Sidon and 'Jehu of the house of Omri'. On his Black Obelisk from Nimrud, a panel shows a man kneeling before the king, with the words 'tribute of Jehu ... silver, gold, a gold bowl ... tin ... spears'.",
   "why":"It shows Israel's new place in the world: a small kingdom paying a great empire. And Assyria still called Israel 'the house of Omri', though Jehu had just ended Omri's line.",
   "claims":[["Year 18 (841 BC): Hazael at Damascus, and tribute of Tyre, Sidon and Jehu.",A,["grayson1996"]],["The Black Obelisk epigraph of Jehu's tribute; now in the British Museum.",A,["grayson1996","bmblackobelisk"]],["Whether the kneeling man is Jehu himself or his envoy is not certain.",D,["bmblackobelisk"]],["Jehu's coup ends the House of Omri: 2 Kings 9–10.",T,["bible"]]],
   "src":["grayson1996","bmblackobelisk","bible"],"objects":["kalhu","samaria","damascus","tyre"],"focus":{"c":[39.5,34.5],"k":2.2},"hl":["kalhu","samaria","damascus"]},
  {"id":"ajrud","kicker":"Archaeology","title":"Yahweh and his Asherah","date":"c. 800 BC","cert":D,
   "text":"At Kuntillet Ajrud, a way station in the Sinai from about 800 BC, travellers left inscriptions on large jars and on plaster. Some bless 'by Yahweh of Samaria and his Asherah', others 'by Yahweh of Teman and his Asherah'.",
   "why":"They show that worship of Israel's God was more varied than the Bible's ideal, in the same century as Elijah and the prophets who fought against Baal. What 'his Asherah' meant, a goddess or a sacred symbol, is debated.",
   "claims":[["Blessings by 'Yahweh of Samaria and his Asherah' and 'Yahweh of Teman and his Asherah', c. 800 BC.",A,["meshel2012"]],["Whether Asherah here is a goddess or a cult object is debated.",D,["meshel2012","smith2002"]]],
   "src":["meshel2012","smith2002"],"objects":["ajrud","samaria"],"focus":{"c":[34.8,31.2],"k":3.4},"hl":["ajrud","samaria"]}
 ],
 "explore":{
  "key":["israelk","judah","samaria","jerusalem","jezreelcity","tirzah","dan","damascus","qarqar","dibon","kalhu","tyre"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device. When you are ready, press Play to follow the story to 841 BC."},
 "play":{
  "to":-722, "title":"From c. 930 BC to 841 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","israel":"israelk","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","aram":"aramdamascus"},
  "ambient":"desert",
  "beats":NAR930.clean(NAR930.PLAY)}
}

STOP722 = {
 "story":"jews","year":-722,"label":"722 BC","title":"Fall of Samaria",
 "keyObjects":["israelk","judah","samaria","jerusalem","damascus","assyria","rimah","bethel","hazor","dursharrukin","gozan","gerizim"],
 "transitionIn":{"text":"722 BC. Samaria, the capital of Israel, is under Assyrian siege. To see how it came to this, the chapter goes back to 841 BC, where Chapter 4 ended.",
   "title":"722 BC: Fall of Samaria","ambient":"desert","beats":NAR722.clean(NAR722.INTRO_BEATS)},
 "transitionOut":{"to":-701,"text":"Next: Aram's pressure and Joash on an Assyrian stele, Jeroboam II's Israel and the prophets Amos and Hosea, Tiglath-pileser III, the fall of Damascus and Galilee, the siege and fall of Samaria, the exile of its people, and Judah left alone."},
 "events":[
  {"id":"rimahjoash","kicker":"Assyria's side","title":"Joash the Samarian","date":"c. 796 BC","cert":A,
   "text":"Around 796 BC Adad-nirari III of Assyria marched west and took a great tribute from the king of Damascus. A stele found at Tell al-Rimah in northern Iraq in 1967 lists another king who paid: 'Joash the Samarian'. He is Jehu's grandson, the king who, says the Bible, won back Israel's towns from Aram.",
   "why":"It ties a king of the Bible to an Assyrian text, and shows the pattern of the century: when Assyria struck Damascus, Israel could breathe again. Assyria now names Israel after its capital, Samaria.",
   "claims":[["Tribute of Joash (Iu'asu) the Samarian on the Tell al-Rimah stele of Adad-nirari III.",A,["page1968","grayson1996"]],["Hazael and his son oppress Israel; a 'deliverer'; Joash wins back the towns: 2 Kings 13.",T,["bible"]],["Assyria's campaigns against Damascus gave Israel room to recover.",D,["fink2013","grayson1996"]]],
   "src":["page1968","grayson1996","fink2013","bible"],"objects":["rimah","damascus","samaria","aramdamascus"],"focus":{"c":[39.0,34.6],"k":2.2},"hl":["rimah","damascus","samaria"]},
  {"id":"jeroboam2","kicker":"Archaeology","title":"Jeroboam II: oil, wine and a lion seal","date":"c. 788–747 BC","cert":D,
   "text":"The Bible gives Jeroboam II 41 years and a border from Lebo-hamath to the Dead Sea, in just a few verses. At Samaria, the Harvard expedition found over a hundred inscribed sherds, the Samaria Ostraca, recording wine and oil sent to the capital. At Megiddo in 1904, a jasper seal with a roaring lion was found, reading 'belonging to Shema, servant of Jeroboam'.",
   "why":"Israel Finkelstein sees these years as the peak of the northern kingdom. The ostraca's personal names, some built with Yahu and some with Baal, give a rare glimpse of ordinary faith.",
   "claims":[["Jeroboam II reigns 41 years and restores the border: 2 Kings 14:23–29.",T,["bible"]],["The Samaria Ostraca record deliveries of wine and oil; names with Yahu and Baal.",A,["reisner1924"]],["The ostraca date to the first half of the 8th century BC.",D,["fink2013","reisner1924"]],["The Shema seal, found in 1904, is lost and known from casts; its 'Jeroboam' is probably Jeroboam II.",D,["ussishkin1994"]],["The 8th century BC as the peak of the northern kingdom.",D,["fink2013"]]],
   "src":["reisner1924","ussishkin1994","fink2013","bible"],"objects":["samaria","megiddo","israelk"],"focus":{"c":[35.2,32.45],"k":10},"hl":["samaria","megiddo"]},
  {"id":"amoshosea","kicker":"Jewish tradition","title":"Amos and Hosea","date":"Tradition: c. 760–725 BC","cert":T,
   "text":"Amos, a herdsman from Tekoa in Judah, speaks at the royal shrine of Bethel against those who 'lie on beds of ivory' while the poor are crushed: 'Let justice roll down like waters'. Hosea, from the north, speaks of Israel as an unfaithful wife whom God still loves. Their books are among the oldest of the prophets.",
   "why":"Their words, against wealth without justice and faith without loyalty, became part of the Hebrew Bible and are still read in synagogues today. Ivory inlays like those Amos condemns were found at Samaria.",
   "claims":[["Amos at Bethel; beds of ivory; 'Let justice roll down': Amos 1:1; 5:24; 6:4–6; 7:10–15.",T,["bible"]],["Hosea's marriage and God's love: Hosea 1–3; 11.",T,["bible"]],["Ivory furniture inlays from Samaria.",A,["crowfoot1938"]],["Yadin linked a destruction at Hazor with the earthquake of Amos 1:1.",D,["yadin1972"]]],
   "src":["bible","crowfoot1938","yadin1972"],"objects":["bethel","tekoa","samaria","hazor"],"focus":{"c":[35.3,32.2],"k":7},"hl":["bethel","tekoa","samaria"]},
  {"id":"tiglath","kicker":"Assyria's side","title":"Tiglath-pileser III names three kings","date":"745–727 BC","cert":A,
   "text":"Tiglath-pileser III made the conquered lands into provinces and moved whole peoples. His annals and lists of tribute name Menahem of Samaria, Jehoahaz (Ahaz) of Judah, and Pekah, whom 'they overthrew', and Hoshea, whom 'I set as king over them'. In Babylon he ruled under the name Pulu, the 'Pul' of the Bible.",
   "why":"For the first time, Assyrian texts and the Book of Kings can be read almost year by year side by side. Each king of Israel and Judah had to choose between paying Assyria and resisting it.",
   "claims":[["Menahem of Samaria, Jehoahaz of Judah, Pekah and Hoshea in Tiglath-pileser III's inscriptions.",A,["tadmor2011"]],["Tiglath-pileser III's accession in 745 BC.",A,["millard1994","tadmor2011"]],["His policy of provinces and two-way deportations.",A,["tadmor2011","oded1979"]],["Menahem pays Pul a thousand talents; Ahaz: 'I am your servant and your son': 2 Kings 15:19–20; 16:7–8.",T,["bible"]],["Rezin and Pekah against Ahaz; the sign of Immanuel: Isaiah 7.",T,["bible"]]],
   "src":["tadmor2011","millard1994","oded1979","bible"],"objects":["kalhu","samaria","jerusalem","damascus"],"focus":{"c":[39.0,34.2],"k":2.1},"hl":["kalhu","samaria","jerusalem"]},
  {"id":"galilee732","kicker":"Archaeology","title":"732 BC: Damascus, Galilee and Hazor","date":"733–732 BC","cert":A,
   "text":"After campaigns 'to Damascus' in 733 and 732 BC, Tiglath-pileser took Damascus and made Aram a province. Israel lost Galilee and Gilead. At Hazor, the city of this time ended in fire under a thick layer of ash. The Bible names the towns taken, from Ijon to Hazor, and says their people were carried off to Assyria.",
   "why":"Within a few years the northern kingdom shrank to the hills around Samaria. It was the first great deportation of Israelites.",
   "claims":[["Campaigns 'to Damascus' in 733 and 732 BC.",A,["millard1994"]],["Damascus becomes an Assyrian province.",A,["tadmor2011"]],["Hazor Stratum V destroyed by fire, with a thick ash layer, in 732 BC.",A,["yadin1972"]],["Ijon, Abel-beth-maacah, Hazor, Gilead, Galilee and Naphtali taken and deported: 2 Kings 15:29.",T,["bible"]]],
   "src":["millard1994","tadmor2011","yadin1972","bible"],"objects":["damascus","hazor","aramdamascus","israelk"],"focus":{"c":[35.9,33.0],"k":5.5},"hl":["damascus","hazor"]},
  {"id":"samariafall","kicker":"Two kings, one city","title":"Who took Samaria?","date":"722–720 BC","cert":D,
   "text":"The Bible says Shalmaneser V besieged Samaria for three years and took it. A Babylonian chronicle says only that Shalmaneser 'ravaged Shamara'in'. His successor Sargon II claims the conquest for himself: '27,290 people' in his palace at Khorsabad, '27,280' and 200 chariots on a prism from Nimrud. In 720 BC Samaria joined a revolt led by Hamath, which Sargon crushed at Qarqar.",
   "why":"Hayim Tadmor proposed that Samaria was taken twice, by Shalmaneser in 722 and again by Sargon in 720 BC, and many follow him. On the summit itself, Ron Tappy found little sign of a great burning.",
   "claims":[["The siege of three years: 2 Kings 17:5–6; 18:9–10.",T,["bible"]],["'He ravaged Shamara'in': Babylonian Chronicle 1.",A,["grayson1975"]],["Sargon's Khorsabad inscriptions: Samaria conquered, 27,290 deported, 50 chariots.",A,["fuchs1994","frame2021"]],["The Nimrud Prism: 27,280 deported and 200 chariots; Samaria resettled 'greater than before'.",A,["gadd1954"]],["The revolt of 720 BC crushed at Qarqar.",A,["frame2021","naaman1990"]],["Two conquests, 722 and 720 BC.",D,["tadmor1958","becking1992"]],["No clear destruction layer on the summit.",D,["tappy2001"]]],
   "src":["grayson1975","fuchs1994","frame2021","gadd1954","tadmor1958","becking1992","naaman1990","tappy2001","bible"],"objects":["samaria","dursharrukin","kalhu","qarqar"],"focus":{"c":[39.0,34.6],"k":2.1},"hl":["samaria","dursharrukin","qarqar"]},
  {"id":"deportations","kicker":"Exile","title":"Carried off: Israel in Assyria","date":"732–c. 700 BC","cert":A,
   "text":"The Bible says Israel was settled 'in Halah, on the Habor, the river of Gozan, and in the cities of the Medes'. Assyrian documents bear it out: Israelite names, built with the name of Israel's God, appear in the following decades at Gozan, Kalhu and other cities, and a unit of Samarian charioteers served in the Assyrian army.",
   "why":"Scholars think many Israelites stayed on the land; Assyria's own figure covers only part of the population. But those who were taken away mostly vanish from history, and that became the tradition of the ten lost tribes.",
   "claims":[["Halah, Habor, Gozan and the cities of the Medes: 2 Kings 17:6.",T,["bible"]],["Israelite names in Assyrian documents after 720 BC.",A,["becking1992","younger1998","oded1979"]],["Samarian charioteers in the Nimrud Horse Lists.",A,["dalley1985"]],["The deportations were partial; many stayed.",D,["younger1998"]]],
   "src":["becking1992","younger1998","oded1979","dalley1985","bible"],"objects":["gozan","media","kalhu"],"focus":{"c":[42.0,35.6],"k":1.9},"hl":["gozan","media","kalhu"]},
  {"id":"samaritans","kicker":"Two traditions","title":"The Samaritans and the ten tribes","date":"After 720 BC","cert":T,
   "text":"The Bible says Assyria brought people from Babylon, Cuthah, Hamath and other places to Samaria, and that they learned to fear the God of the land from a priest at Bethel. Later Jewish writings call the Samaritans 'Kutim'. The Samaritans tell a different story: they are Israelites who never left, keepers of the Torah on Mount Gerizim. A small community still lives there today.",
   "why":"Jewish tradition remembers the exiles as the ten lost tribes. Rabbi Akiva taught in the Mishnah that they would not return; others hoped they would. The same events gave rise to two traditions that still live.",
   "claims":[["Settlers from Babylon, Cuthah, Avva, Hamath and Sepharvaim; the priest at Bethel: 2 Kings 17:24–28.",T,["bible"]],["Sargon settled conquered peoples, and later Arabs, in Samaria.",A,["frame2021"]],["Samaritan self-understanding; 'Kutim'; Mount Gerizim; the community today.",A,["pummer2016"]],["Rabbi Akiva: the ten tribes will not return (Mishnah Sanhedrin 10:3).",T,["mishnahsanh"]],["Traditions of the ten lost tribes.",T,["je1906lost"]]],
   "src":["pummer2016","frame2021","mishnahsanh","je1906lost","bible"],"objects":["gerizim","cuthah","bethel","samaria"],"focus":{"c":[39.5,33.0],"k":2.0},"hl":["gerizim","cuthah","samaria"]},
  {"id":"jerusalemgrows","kicker":"Archaeology","title":"Jerusalem grows","date":"Late 8th century BC","cert":D,
   "text":"In the late 8th century BC Jerusalem spread from the old City of David onto the western hill and grew several times over. Magen Broshi and Israel Finkelstein linked the growth with refugees from the fallen north. Nadav Na'aman argues it had other causes and began later.",
   "why":"Whatever its cause, Jerusalem became Judah's great city just as Israel disappeared, and the traditions of the north, carried south, became part of Judah's story.",
   "claims":[["Jerusalem's growth onto the western hill, late 8th century BC.",A,["broshi1992","naaman2007"]],["Refugees from the north as the cause.",D,["broshi1992"]],["Na'aman's doubts.",D,["naaman2007"]],["Hezekiah invites Ephraim and Manasseh to the Passover: 2 Chronicles 30.",T,["bible"]]],
   "src":["broshi1992","naaman2007","bible"],"objects":["jerusalem","judah"],"focus":{"c":[35.2,31.75],"k":12},"hl":["jerusalem"]}
 ],
 "explore":{
  "key":["israelk","judah","samaria","jerusalem","damascus","assyria","rimah","bethel","hazor","dursharrukin","gozan","gerizim"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device. When you are ready, press Play to follow the story from 841 BC to the fall of Samaria."},
 "play":{
  "to":-701, "title":"From 841 BC to 720 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","israel":"israelk","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","aram":"aramdamascus","assyria":"assyria"},
  "ambient":"desert",
  "beats":NAR722.clean(NAR722.PLAY)}
}

# quick versions of Chapters 3-5 (build/quick.py), offered next to the full film
STOP1000["quick"] = {"title":"Chapter 3 in brief", "ambient":"desert", "beats":NAR1000.clean(NAR1000.QUICK)}
STOP930["quick"] = {"title":"Chapter 4 in brief", "ambient":"desert", "beats":NAR930.clean(NAR930.QUICK)}
STOP722["quick"] = {"title":"Chapter 5 in brief", "ambient":"desert", "beats":NAR722.clean(NAR722.QUICK)}

# "The story so far" before Chapters 2-5 (build/recap.py), newly written and recorded (reel jews-<year>-recap)
import recap as _RECAP
for _st, _y in ((STOP1150, 1150), (STOP1000, 1000), (STOP930, 930), (STOP722, 722)):
    _st["recap"] = {"title": "The story so far", "ambient": "desert", "beats": _RECAP.RECAPS[_y]}


# ---------- 701 BC: Sennacherib at Jerusalem (Chapter 6: opening film + Play c. 715 to 701 BC, epilogue 681 BC; build/narration_jews_701.py) ----------
# The map is the end state of the Chapter 5 Play (data/eras/701bc.json, make_data.py): Israel and Aram gone, the Assyrian
# provinces and Samerina in their place. The opener redraws Judah with its lowlands and the Negev; the Play takes the
# lowlands away again (given to Ashdod, Ekron and Gaza) and ends on a teaser for Babylon (586 BC).
STOP701 = {
 "story":"jews","year":-701,"label":"701 BC","title":"Sennacherib at Jerusalem",
 "keyObjects":["judah","jerusalem","lachish","azekah","siloamtunnel","beersheba","ekron","ashdod","sidon","nineveh","assyria","egypt"],
 "transitionIn":{"text":"701 BC. Sennacherib of Assyria is camped at Lachish, and Hezekiah is shut up in Jerusalem. To see how it came to this, the chapter goes back to the first years of Hezekiah's reign.",
   "title":"701 BC: Sennacherib at Jerusalem","ambient":"desert","beats":NAR701.clean(NAR701.INTRO_BEATS)},
 "transitionOut":{"to":-586,"text":"Next: Hezekiah's Judah, Ashdod's revolt, the great revolt after Sargon's death, the wall and the tunnel in Jerusalem, Sennacherib's march, the siege of Lachish, Hezekiah 'like a bird in a cage', and the two endings, the Bible's and Assyria's."},
 "events":[
  {"id":"ashdod712","kicker":"Assyria's side","title":"Ashdod's revolt and a king sent back in chains","date":"c. 712–706 BC","cert":A,
   "text":"Ashdod rose against Sargon II and looked to Egypt for help. Sargon took the city, and its king Yamani fled to the land of Kush. A rock inscription of Sargon at Tang-i Var in Iran, published in 1999, tells the end: Shebitku, king of Kush, put Yamani in fetters and sent him to Assyria.",
   "why":"It showed every small king in the region what trusting Egypt was worth. The Bible gives the same years a prophet's sign: Isaiah walking barefoot for three years, so that whoever relied on Egypt and Kush would be put to shame.",
   "claims":[["Ashdod's revolt and Sargon's capture of the city.",A,["frame2021"]],["Shebitku of Kush extradites Yamani to Sargon.",A,["frame1999"]],["Isaiah's sign against Egypt and Kush, the only place in the Bible that names Sargon: Isaiah 20.",T,["bible"]]],
   "src":["frame2021","frame1999","bible"],"objects":["ashdod","egypt","napata"],"focus":{"c":[33.5,30.6],"k":2.4},"hl":["ashdod","egypt"]},
  {"id":"hezreform","kicker":"Jewish tradition","title":"Hezekiah's reform","date":"Tradition: late 8th century BC","cert":T,
   "text":"The Book of Kings praises Hezekiah above all the kings of Judah. He removed the high places, smashed the sacred pillars, and broke the bronze serpent called Nehushtan, to which the people burned incense. Chronicles adds a great Passover in Jerusalem, to which he invited the north as well.",
   "why":"At Beersheba the stones of a large horned altar were found taken apart and reused in a storehouse wall, and at Arad a small shrine went out of use around the same time. Ze'ev Herzog links both with Hezekiah. Nadav Na'aman doubts that a reform as broad as the one in Kings took place.",
   "claims":[["The reform, the high places and Nehushtan: 2 Kings 18:3–6.",T,["bible"]],["Hezekiah's Passover: 2 Chronicles 30.",T,["bible"]],["The dismantled horned altar of Beersheba.",A,["aharoni1974"]],["Arad and Beersheba as evidence of a reform.",D,["herzog2010"]],["The historicity of the reform doubted.",D,["naaman1995"]]],
   "src":["bible","aharoni1974","herzog2010","naaman1995"],"objects":["beersheba","jerusalem","judah"],"focus":{"c":[35.0,31.5],"k":6},"hl":["beersheba","jerusalem"]},
  {"id":"hezseal","kicker":"Archaeology","title":"A king's seal: Hezekiah son of Ahaz","date":"Found 2009, published 2015","cert":A,
   "text":"In a refuse heap on the Ophel, below the Temple Mount, Eilat Mazar's team found a clay seal impression about one centimetre across. It reads 'Belonging to Hezekiah [son of] Ahaz, king of Judah', beside a two-winged sun flanked by signs of life. On its back are the marks of the papyrus it once sealed.",
   "why":"It is the first impression of a seal of a king of Israel or Judah found in a scientific excavation. The Egyptian-style winged sun shows a royal emblem shared across the region.",
   "claims":[["Text, emblem and find-spot of the bulla.",A,["mazar2015"]],["Royal seals and their inscriptions.",A,["ahituv2008"]]],
   "src":["mazar2015","ahituv2008"],"objects":["jerusalem"],"focus":{"c":[35.235,31.776],"k":14},"hl":["jerusalem"]},
  {"id":"tunnel","kicker":"Archaeology","title":"The Siloam tunnel","date":"c. 700 BC (debated)","cert":D,
   "text":"A tunnel about 533 metres long winds through the rock under the City of David, from the Gihon spring to the Pool of Siloam. In 1880 an inscription was found cut into its wall near the exit: the diggers 'struck each man towards his fellow, axe against axe, and the water flowed from the spring to the pool'.",
   "why":"The Bible says Hezekiah 'made the pool and the conduit and brought water into the city', and stopped the springs outside so that Assyria would find no water. Radiometric dates from the plaster point to about 700 BC; Ronny Reich and Eli Shukron argue the work began earlier.",
   "claims":[["The tunnel and its inscription; now in the Istanbul Archaeology Museums.",A,["siloam","ahituv2008"]],["Radiocarbon and uranium-thorium dates of about 700 BC.",A,["frumkin2003"]],["An earlier start, late 9th or early 8th century BC.",D,["reich2011"]],["Hezekiah's conduit and the stopped springs: 2 Kings 20:20; 2 Chronicles 32:3–4, 30.",T,["bible"]]],
   "src":["siloam","frumkin2003","reich2011","ahituv2008","bible"],"objects":["siloamtunnel","jerusalem"],"focus":{"c":[35.2357,31.774],"k":18},"hl":["siloamtunnel","jerusalem"]},
  {"id":"broadwall","kicker":"Archaeology","title":"The Broad Wall and the royal jars","date":"Late 8th century BC","cert":D,
   "text":"In the Jewish Quarter, Nahman Avigad found a city wall about seven metres thick, built straight over houses that had been knocked down. All over Judah, handles of large storage jars carry a royal stamp, 'lmlk', 'belonging to the king', with one of four names: Hebron, Ziph, Socoh or MMST.",
   "why":"Both are often read as Hezekiah's preparations for war. Avigad compared the wall with Isaiah's words, 'you broke down the houses to fortify the wall'. Oded Lipschits and colleagues think the royal jar system began earlier, when Judah first became Assyria's vassal.",
   "claims":[["The Broad Wall, about 7 m thick, over demolished houses.",A,["avigad1983"]],["Its link with Isaiah 22:10.",D,["avigad1983"]],["'You broke down the houses to fortify the wall' (Isaiah 22:10).",T,["bible"]],["The lmlk stamps and their four place names.",A,["lipschits2010","ahituv2008"]],["The lmlk system began after 732 BC, not only for 704–701 BC.",D,["lipschits2010"]]],
   "src":["avigad1983","lipschits2010","ahituv2008","bible"],"objects":["jerusalem","hebron","judah"],"focus":{"c":[35.1,31.6],"k":7},"hl":["jerusalem","hebron"]},
  {"id":"lachish701","kicker":"Two sides of a siege","title":"The siege of Lachish","date":"701 BC","cert":A,
   "text":"Lachish, Judah's second city, was taken by Sennacherib in 701 BC. On the mound archaeologists found the Assyrian siege ramp, the defenders' counter-ramp, hundreds of arrowheads and a city burnt to the ground. At Nineveh, Sennacherib lined a room of his palace with carved panels of the siege, with the caption: 'Sennacherib, king of the world, king of Assyria, sat on his throne and the booty of Lachish passed before him.'",
   "why":"It is one of the few battles of the ancient world seen from both sides: in the ground at Lachish and on the walls of the conqueror's palace. The panels show the families of Lachish going into exile.",
   "claims":[["Level III destroyed in 701 BC; the siege ramp and counter-ramp.",A,["ussishkin2004"]],["The oldest siege ramp known.",A,["garfinkel2021"]],["The Lachish room and its epigraph.",A,["barnett1998","bmlachish"]],["Sennacherib at Lachish: 2 Kings 18:14, 17.",T,["bible"]]],
   "src":["ussishkin2004","garfinkel2021","barnett1998","bmlachish","bible"],"pic":{"src":"images/lachish-relief.webp","cap":"Assyrian archers attack Lachish: relief from Sennacherib's palace at Nineveh, British Museum. Photograph by Mike Peel (www.mikepeel.net), CC BY-SA 4.0."},
   "objects":["lachish","azekah","nineveh"],"focus":{"c":[34.85,31.6],"k":12},"hl":["lachish","azekah"]},
  {"id":"birdcage","kicker":"Two accounts","title":"Like a bird in a cage","date":"701 BC","cert":D,
   "text":"Sennacherib says he took 46 walled cities of Judah and shut Hezekiah up in Jerusalem 'like a bird in a cage', and that Hezekiah later sent 30 talents of gold, 800 of silver, his daughters and his singers after him to Nineveh. The Bible says Hezekiah paid 300 talents of silver and 30 of gold, but that the angel of the Lord struck the Assyrian camp, and Sennacherib went home.",
   "why":"Both agree that Jerusalem was not taken and that Hezekiah stayed on his throne. Why Sennacherib left is still debated: disease, news from elsewhere, or simply a deal that suited him. Herodotus heard an Egyptian version, in which mice ate the Assyrians' bowstrings.",
   "claims":[["46 cities, the bird in a cage, and the tribute sent to Nineveh: Sennacherib's annals.",A,["grayson2012"]],["The payment, the Rabshakeh, Isaiah and the angel: 2 Kings 18–19; Isaiah 36–37.",T,["bible"]],["Why Jerusalem was not taken.",D,["grabbe2003","matty2016"]],["The mice at Pelusium: Herodotus 2.141.",T,["herodotus"]]],
   "src":["grayson2012","grabbe2003","matty2016","herodotus","bible"],"objects":["jerusalem","nineveh"],"focus":{"c":[39.0,33.9],"k":2.0},"hl":["jerusalem","nineveh"]},
  {"id":"after701","kicker":"Aftermath","title":"A smaller Judah","date":"701–681 BC","cert":A,
   "text":"Sennacherib cut off the towns he had taken and gave them to Mitinti of Ashdod, Padi of Ekron and Silli-Bel of Gaza. In the lowlands many towns lay in ruins and were only partly rebuilt in the following decades. In 681 BC Sennacherib was murdered by his own son, as a Babylonian chronicle and the Bible both record.",
   "why":"Jerusalem had survived, and Jewish tradition remembered its rescue as a sign of God's care. The Talmud says God wished to make Hezekiah the Messiah. But Judah now lived as a small vassal of Assyria, in the hills around its capital.",
   "claims":[["Judah's towns given to Ashdod, Ekron and Gaza.",A,["grayson2012"]],["Lowland towns destroyed in 701 BC and partly reoccupied under Manasseh.",A,["finknaaman2004"]],["Sennacherib killed by his son in 681 BC.",A,["grayson1975"]],["Killed by his sons in the house of his god: 2 Kings 19:37.",T,["bible"]],["Hezekiah and the Messiah: Sanhedrin 94a.",T,["sanh94a"]]],
   "src":["grayson2012","finknaaman2004","grayson1975","sanh94a","bible"],"objects":["judah","ashdod","ekron","gaza"],"focus":{"c":[34.9,31.6],"k":6},"hl":["ashdod","ekron","gaza","judah"]}
 ],
 "explore":{
  "key":["judah","jerusalem","siloamtunnel","lachish","azekah","beersheba","ekron","ashdod","sidon","nineveh","assyria","egypt"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device."},
 "play":{
  "to":-586, "title":"From c. 715 BC to 701 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","assyria":"assyria","prov":"assyria","samerina":"assyria"},
  "ambient":"desert",
  "beats":NAR701.clean(NAR701.PLAY)}
}
STOP701["quick"] = {"title":"Chapter 6 in brief", "ambient":"desert", "beats":NAR701.clean(NAR701.QUICK)}
STOP701["recap"] = {"title": "The story so far", "ambient": "desert", "beats": _RECAP.RECAPS[701]}

# ---------- 586 BC: The First Temple destroyed (Chapter 7: opening film + Play c. 687 to 586 BC; build/narration_jews_586.py) ----------
# The map is the end state of the Chapter 6 Play (data/eras/586bc.json, make_data.py): a smaller Judah, the lowlands
# given to Ashdod, Ekron and Gaza, Assyrian provinces still in the north. The Play takes Assyria down, Babylon up,
# and ends on a teaser for Persia (538 BC).
STOP586 = {
 "story":"jews","year":-586,"label":"586 BC","title":"The First Temple destroyed",
 "keyObjects":["judah","jerusalem","lachish","azekah","mizpah","megiddo","carchemish","babylon","nineveh","riblah","arad","ketefhinnom"],
 "transitionIn":{"text":"586 BC. A Babylonian army is at Jerusalem, and the Temple is about to fall. To see how it came to this, the chapter goes back to the years after Sennacherib, when Judah lived as a vassal of Assyria.",
   "title":"586 BC: The First Temple destroyed","ambient":"desert","beats":NAR586.clean(NAR586.INTRO_BEATS)},
 "transitionOut":{"to":-538,"text":"Next: Cyrus of Persia, the fall of Babylon, the Cyrus Cylinder, the return to Zion, and the building of the Second Temple."},
 "events":[
  {"id":"manassehvassal","kicker":"Assyria's side","title":"Manasseh, a vassal of Assyria","date":"c. 687–642 BC","cert":A,
   "text":"Hezekiah's son Manasseh ruled Judah for many years as a vassal of Assyria. His name, 'Manasseh of Judah', is written on the inscriptions of Esarhaddon and of Ashurbanipal, among the western kings who brought them tribute. In the lowlands, towns Sennacherib had ruined began to live again.",
   "why":"The Bible paints Manasseh as the worst of Judah's kings, who rebuilt the high places and shed innocent blood. Chronicles adds a story, not in Kings, that he was taken in chains to Babylon and there repented. The inscriptions show a long, quiet vassalage.",
   "claims":[["Manasseh of Judah named among Esarhaddon's and Ashurbanipal's western vassals.",A,["leichty2011","novotny2018"]],["Lowland towns destroyed in 701 BC were partly reoccupied under Manasseh.",A,["finknaaman2004"]],["He rebuilt the high places and shed innocent blood: 2 Kings 21.",T,["bible"]],["Taken to Babylon, he repented: 2 Chronicles 33. Kings says nothing of this.",T,["bible"]]],
   "src":["leichty2011","novotny2018","finknaaman2004","bible"],"objects":["jerusalem","judah","assyria"],"focus":{"c":[38.0,33.2],"k":2.0},"hl":["jerusalem","nineveh"]},
  {"id":"ketef","kicker":"Archaeology","title":"A blessing on silver","date":"Late 7th or early 6th century BC","cert":A,
   "text":"In a family tomb at Ketef Hinnom, just outside Jerusalem, archaeologists found two tiny silver scrolls, rolled up as amulets. Scratched into the silver is a blessing: 'The Lord bless you and keep you.' It is the oldest known text of a passage that still stands in the Hebrew Bible, the priestly blessing of Numbers 6.",
   "why":"The tomb belongs to the last generations before the city fell. The words were already being worn as a charm, close to the body, in Josiah's or Zedekiah's day.",
   "claims":[["Two silver amulets from a tomb at Ketef Hinnom.",A,["barkay2004"]],["They carry the priestly blessing of Numbers 6:24–26, the oldest known text of this biblical passage.",A,["barkay2004","bible"]]],
   "src":["barkay2004","bible"],"objects":["ketefhinnom","jerusalem"],"focus":{"c":[35.226,31.768],"k":18},"hl":["ketefhinnom","jerusalem"]},
  {"id":"josiahreform","kicker":"Jewish tradition","title":"Josiah and the book of the law","date":"Tradition: 622 BC","cert":T,
   "text":"The Book of Kings says that in Josiah's eighteenth year a book of the law was found in the Temple. The king tore his clothes and began a reform: the high places were pulled down, worship was gathered to Jerusalem, and a great Passover was kept. At Arad, in the south, a small temple in the fortress was carefully taken apart and buried.",
   "why":"How much of the story of the lost book is memory, and how much is a later telling, is debated. Some link the buried shrine at Arad with Josiah; others date that burial earlier, to Hezekiah's time.",
   "claims":[["The finding of the book and Josiah's reform: 2 Kings 22–23.",T,["bible"]],["The shrine at Arad was dismantled and buried.",A,["herzog2010"]],["Whether the burial belongs to Josiah's reform, or earlier, is debated.",D,["herzog2010","naaman1991"]],["How much of the lost-book story is history is debated.",D,["naaman1991"]]],
   "src":["bible","herzog2010","naaman1991"],"objects":["jerusalem","arad","judah"],"focus":{"c":[35.0,31.5],"k":6},"hl":["jerusalem","arad"]},
  {"id":"carchemish605","kicker":"Babylon's side","title":"Nineveh falls, and Carchemish","date":"612–605 BC","cert":A,
   "text":"In 612 BC the Babylonians and the Medes took Nineveh, the great Assyrian capital, and burned it. Pharaoh Neco marched north to help the last Assyrians. In 605 BC, at Carchemish on the Euphrates, Nebuchadnezzar broke the Egyptian army. A Babylonian chronicle records the battle. The west, including Judah, passed into Babylon's hand. The next year Ashkelon was taken and burned.",
   "why":"The Bible says Josiah went out to meet Neco at Megiddo and was killed. Neco's campaign is known from Egyptian and Greek writers; Josiah's death is told only in the Bible.",
   "claims":[["Nineveh fell in 612 BC to the Babylonians and the Medes.",A,["wiseman1956","grayson1975"]],["Nebuchadnezzar defeated Egypt at Carchemish in 605 BC.",A,["wiseman1956","grayson1975"]],["Ashkelon was destroyed in 604 BC.",A,["wiseman1956","stager1996"]],["Josiah's death at Megiddo: 2 Kings 23:29.",T,["bible"]],["Neco's march is known from Egyptian and Greek writers.",A,["herodotusneco","kitchen1996"]]],
   "src":["wiseman1956","grayson1975","stager1996","bible","herodotusneco","kitchen1996"],"objects":["nineveh","carchemish","megiddo","ashkelon","egypt","babylon"],"focus":{"c":[38.0,35.5],"k":2.2},"hl":["nineveh","carchemish","megiddo"]},
  {"id":"chronicle597","kicker":"Two witnesses","title":"The first exile, 597 BC","date":"16 March 597 BC","cert":A,
   "text":"A Babylonian chronicle says that in Nebuchadnezzar's seventh year he encamped against 'the city of Judah', and on the second day of Adar he took the city and seized its king. He appointed a king of his own choosing and took a heavy tribute to Babylon. The Bible names the young king Jehoiachin, says he had ruled three months, and that the officers, the craftsmen and the king himself were taken east. Zedekiah, his uncle, was put on the throne.",
   "why":"This is one of the closest agreements between a biblical narrative and a cuneiform chronicle in the whole story. The book that bears Ezekiel's name says he was among those taken, and that he would prophesy by a canal in Babylonia.",
   "claims":[["The Chronicle: capture of the city of Judah and its king, 2 Adar, year 7 (16 March 597 BC).",A,["wiseman1956","grayson1975"]],["Jehoiachin, the craftsmen and the officers taken; Zedekiah made king: 2 Kings 24:12–17.",T,["bible"]],["Ezekiel among the exiles: Ezekiel 1:1–3.",T,["bible"]]],
   "src":["wiseman1956","grayson1975","bible"],"objects":["jerusalem","babylon"],"focus":{"c":[40.0,33.0],"k":1.9},"hl":["jerusalem","babylon"]},
  {"id":"lachishletters","kicker":"A letter in the gate","title":"The Lachish letters","date":"c. 589–586 BC","cert":A,
   "text":"Lachish, rebuilt after Sennacherib's siege, was again Judah's strong town in the lowlands when Babylon came. In its gatehouse excavators found letters written in ink on broken pottery. One officer writes to his lord: 'we are watching for the fire signals of Lachish, according to the signs you gave, for we cannot see Azekah.'",
   "why":"The usual reading is that Azekah had already fallen, and that these are the last days of Judah's defence in the lowlands. The city itself, Level II, ended in a great fire in the same campaign that destroyed Jerusalem.",
   "claims":[["The ostraca from the gate of Lachish Level II.",A,["torczyner1938","ahituv2008","ussishkin2004"]],["Letter IV: 'we cannot see Azekah'.",A,["torczyner1938","ahituv2008"]],["That Azekah had already fallen is the usual inference.",D,["torczyner1938"]],["Level II was destroyed by fire in the Babylonian campaign.",A,["ussishkin2004"]]],
   "src":["torczyner1938","ahituv2008","ussishkin2004"],"objects":["lachish","azekah"],"focus":{"c":[34.89,31.63],"k":12},"hl":["lachish","azekah"]},
  {"id":"cityburned","kicker":"Two accounts","title":"Jerusalem burned, and the Temple","date":"586 or 587 BC","cert":D,
   "text":"In 586 BC, or, as some scholars reckon, 587 BC, Jerusalem fell. In the City of David and on the western hill, archaeologists have found rooms blackened by a great fire, arrowheads of a Babylonian type, and a layer of ash. The Bible says that in the fifth month the house of the Lord was burned, and the king's house, and every great house, and the walls were pulled down. Of the Temple itself, no burnt stone has been found that we can point to and say: this was Solomon's house.",
   "why":"The destruction of the city is attested in the ground. The burning of the Temple is told in the Bible, and in a memory that never let it go. The exact year depends on how the kings' reigns are counted.",
   "claims":[["The city was destroyed in a great fire at the end of the Iron Age.",A,["shiloh1984","lipschits2005"]],["The exact year, 586 or 587 BC, is disputed.",D,["galil1996","cogan1988"]],["The Temple, the palaces and the walls were burned: 2 Kings 25:8–10.",T,["bible"]],["No identified remains of the Temple itself from the fire.",A,["lipschits2005"]]],
   "src":["shiloh1984","lipschits2005","galil1996","cogan1988","bible"],"objects":["jerusalem"],"focus":{"c":[35.235,31.777],"k":16},"hl":["jerusalem"]},
  {"id":"yaukin","kicker":"In exile","title":"Yaukin, king of Judah, at the emperor's table","date":"c. 592–569 BC and after","cert":A,
   "text":"In Babylon, unbaked clay tablets list rations of oil for 'Yaukin, king of the land of Judah' and for his five sons, years after Jerusalem had fallen. A king of Judah was still being fed at the emperor's table, in exile. Other tablets, from a town in the Babylonian countryside called Al-Yahudu, 'the city of Judah', name Judean families farming and paying taxes a generation on.",
   "why":"The books themselves give different figures for those taken to Babylon. 2 Kings 24 speaks of ten thousand, and also of seven thousand fighting men and a thousand craftsmen. Jeremiah 52 lists three deportations that add up to four thousand six hundred. That is a difference between the texts, not a quarrel about the tablets. The tablets show a real community in exile, and a king who had lost his city but not his title. Over those who remained, the Bible says, the Babylonians appointed Gedaliah at Mizpah. Archaeology finds life going on in Benjamin; the land was not empty.",
   "claims":[["The ration tablets name Ya'u-kīnu, king of the land of Judah, and his sons.",A,["weidner1939","alstola2020"]],["Judean families at Āl-Yāḫūdu in rural Babylonia.",A,["pearce2014","alstola2020"]],["2 Kings 24 and Jeremiah 52 give different numbers for those taken to Babylon.",A,["bible"]],["Gedaliah at Mizpah: 2 Kings 25:22–24.",T,["bible"]],["Life continued in Benjamin under Babylonian rule.",A,["barstad1996","lipschits2005"]]],
   "src":["weidner1939","alstola2020","pearce2014","bible","barstad1996","lipschits2005"],"objects":["babylon","alyahudu","mizpah","jerusalem"],"focus":{"c":[44.4,32.5],"k":4},"hl":["babylon","alyahudu"]},
 ],
 "explore":{
  "key":["judah","jerusalem","lachish","azekah","mizpah","megiddo","carchemish","babylon","nineveh","riblah","arad","ketefhinnom"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device."},
 "play":{
  "to":-538, "title":"From c. 687 BC to 586 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","assyria":"assyria","prov":"assyria","samerina":"assyria","babylon":"babylon_s","egypt":"egypt"},
  "ambient":"desert",
  "beats":NAR586.clean(NAR586.PLAY)}
}
STOP586["quick"] = {"title":"Chapter 7 in brief", "ambient":"desert", "beats":NAR586.clean(NAR586.QUICK)}
STOP586["recap"] = {"title": "The story so far", "ambient": "desert", "beats": _RECAP.RECAPS[586]}

# ---------- 538 BC: Return under Persia (Chapter 8: opening film + Play c. 556 to 516 BC; build/narration_jews_538.py) ----------
# The map is the end state of the Chapter 7 Play: a Benjamin remnant ("THOSE WHO REMAINED"). The Play takes
# Babylon from Nabonidus to Cyrus, shows the Cylinder and the biblical decree side by side, follows a modest
# return, and ends on the dedication of the Second Temple and a teaser for a later struggle over it (167 BC).
STOP538 = {
 "story":"jews","year":-538,"label":"538 BC","title":"Return under Persia",
 "keyObjects":["judah","jerusalem","mizpah","babylon","alyahudu","pasargadae","opis","sippar","ecbatana","behistun","persepolis","sardis"],
 "transitionIn":{"text":"539 BC. A Persian king is moving on Babylon, and the city that took Jerusalem is about to fall in its turn. To see how some of the exiles came home, and how a Second Temple was built, the chapter goes back to the last kings of Babylon.",
   "title":"538 BC: Return under Persia","ambient":"desert","beats":NAR538.clean(NAR538.INTRO_BEATS)},
 "transitionOut":{"to":-167,"text":"Next: new empires in this land, and a struggle over the Second Temple."},
 "events":[
  {"id":"babylon539","kicker":"Babylon's side","title":"Babylon falls, 539 BC","date":"Tashritu 539 BC","cert":A,
   "text":"The Nabonidus Chronicle says that in 539 BC Cyrus fought the army of Akkad at Opis on the Tigris, took Sippar without a battle, and that in the month of Tashritu Ugbaru and the Persian army entered Babylon, also without a battle. Cyrus himself entered a few days later, and peace was imposed. Herodotus, a century later, tells a different tale: that Cyrus diverted the river and came in by a dry bed.",
   "why":"The chronicle is close to the event and does not mention a diverted river. The two accounts of how the city fell do not agree.",
   "claims":[["The chronicle: battle at Opis, Sippar taken, Babylon entered in Tashritu 539 BC without a battle.",A,["abc7","briant2002"]],["Herodotus says Cyrus diverted the river and took the city by a dry bed.",T,["herodotusbabylon"]],["The two accounts do not agree.",D,["abc7","herodotusbabylon"]]],
   "src":["abc7","briant2002","herodotusbabylon"],"objects":["babylon","opis","sippar"],"focus":{"c":[44.4,32.8],"k":4.5},"hl":["babylon","opis"]},
  {"id":"cylinder","kicker":"A Persian inscription","title":"The Cyrus Cylinder","date":"c. 539–530 BC","cert":A,
   "text":"A clay cylinder found in Babylon, now in the British Museum, is inscribed in the name of Cyrus. He speaks as a Babylonian king, says that Marduk chose him and took him into the city without a fight, and that he returned gods to their cities and let displaced people go home and rebuild their temples. The cylinder does not name Judah, Jerusalem, or the god of Israel.",
   "why":"It is a real court inscription, written in the traditional language of Babylonian kingship, for the cults of Mesopotamia. What it does not say matters as much as what it does.",
   "claims":[["The Cyrus Cylinder is a real inscription from the court of Cyrus, found in Babylon.",A,["cylinder","finkel2013"]],["It records a policy of returning cult images and displaced people.",A,["cylinder","kuhrt1983"]],["It does not name Judah, Jerusalem, or the god of Israel.",A,["cylinder","kuhrt1983","finkel2013"]]],
   "src":["cylinder","finkel2013","kuhrt1983"],"objects":["babylon"],"focus":{"c":[44.42,32.54],"k":14},"hl":["babylon"]},
  {"id":"ezradecree","kicker":"Two voices","title":"The decree in Ezra","date":"Tradition: first year of Cyrus","cert":D,
   "text":"The book of Ezra, and the end of Chronicles, say that Cyrus issued a decree: the Lord, the god of heaven, had given him all the kingdoms of the earth and had charged him to build a house in Jerusalem. Some scholars read this as a later memory of the general policy on the cylinder, written in the language of Judah. Others think a specific permission for Jerusalem may have been given, and is now lost.",
   "why":"The cylinder is attested. The decree in Ezra is a biblical tradition. How the two relate is the open question.",
   "claims":[["Ezra 1 and 2 Chronicles 36 tell of a decree of Cyrus for a house in Jerusalem.",T,["bible"]],["Whether that decree is a later memory of a general policy, or a lost specific permission, is disputed.",D,["grabbe2004","bedford2001","kuhrt1983"]]],
   "src":["bible","grabbe2004","bedford2001","kuhrt1983","cylinder"],"objects":["babylon","jerusalem"],"focus":{"c":[40.0,33.0],"k":1.8},"hl":["babylon","jerusalem"]},
  {"id":"returnyehud","kicker":"A modest homecoming","title":"The return, and a small province","date":"From 538 BC","cert":D,
   "text":"The Bible says that in the first year of Cyrus, families of Judah and Benjamin rose up to go, and that Sheshbazzar brought back the Temple vessels. It gives a great number of those who returned. Archaeology does not show a sudden flood of people in Judah at this time. The land becomes a small Persian province, later called Yehud, under a governor, paying tax to the great king.",
   "why":"A return happened; its scale is the disagreement. Many families also stayed in Babylonia, as the Al-Yahudu tablets show for decades under Persian rule.",
   "claims":[["Ezra describes a return led in part by Sheshbazzar, with a large listed number.",T,["bible"]],["Archaeology shows a small, poor Persian province, not a sudden flood of people.",A,["stern2001","lipschits2005","grabbe2004"]],["The size of the first return is disputed.",D,["bible","grabbe2004","lipschits2005"]],["Judean families stayed in Babylonia under Persian rule.",A,["pearce2014","alstola2020"]]],
   "src":["bible","stern2001","lipschits2005","grabbe2004","pearce2014","alstola2020"],"objects":["jerusalem","alyahudu","babylon","mizpah"],"focus":{"c":[40.0,33.0],"k":1.8},"hl":["jerusalem","alyahudu"]},
  {"id":"sheshzerub","kicker":"Jewish tradition","title":"Sheshbazzar and Zerubbabel","date":"Early Persian period","cert":D,
   "text":"The Bible names two leaders in these years: Sheshbazzar, who is said to have laid a foundation, and Zerubbabel, a grandson of King Jehoiachin, with the priest Jeshua. How the two men relate, and whether both belong to the first years of Cyrus, is disputed. Ezra says neighbours offered to help, were refused, and then worked to stop the building, and that the work ceased for years.",
   "why":"The quarrel may remember real tension between returnees and those who had remained, or between Jerusalem and Samaria. Scholars do not agree how much of Ezra 4 is of this time.",
   "claims":[["Ezra names Sheshbazzar and Zerubbabel, a grandson of Jehoiachin, with the priest Jeshua.",T,["bible"]],["How the two leaders relate is disputed.",D,["grabbe2004","bedford2001"]],["Ezra 4 tells of opposition and a halt; how much is of this time is disputed.",D,["grabbe2004","bedford2001","lipschits2005"]]],
   "src":["bible","grabbe2004","bedford2001","lipschits2005"],"objects":["jerusalem"],"focus":{"c":[35.235,31.777],"k":12},"hl":["jerusalem"]},
  {"id":"behistun","kicker":"The empire","title":"Darius at Behistun","date":"c. 522–520 BC","cert":A,
   "text":"Cyrus dies on campaign; his son Cambyses takes Egypt. After a crisis Darius, of another branch of the royal house, takes the throne and cuts a great trilingual inscription on the rock at Behistun, telling how he put down revolts across the empire. Yehud is a small corner of this world, which now stretches from the Aegean to the highlands of Iran.",
   "why":"The details of Cyrus's death are told in more than one way. The Behistun inscription is Darius's own account of how he came to rule.",
   "claims":[["Cyrus dies on campaign; Cambyses takes Egypt.",A,["briant2002"]],["The details of Cyrus's death are told in more than one way.",D,["briant2002","herodotuscyrus"]],["Darius cuts a trilingual inscription at Behistun after taking the throne.",A,["behistun","kuhrt2007","briant2002"]]],
   "src":["behistun","kuhrt2007","briant2002","herodotuscyrus"],"objects":["behistun","pasargadae","persepolis"],"focus":{"c":[47.44,34.39],"k":6},"hl":["behistun"]},
  {"id":"secondtemple","kicker":"Jewish tradition","title":"The Second Temple","date":"Tradition: 516 BC, year 6 of Darius","cert":T,
   "text":"The books of Haggai and Zechariah present themselves as words spoken in the second year of Darius, urging Zerubbabel and the high priest to finish the house of the Lord. Many scholars accept that setting; it is not independently confirmed on a Persian inscription. Ezra says the work resumes, that a scroll is found at Ecbatana, and that in the sixth year of Darius, usually 516 BC, the house is finished and dedicated with joy. No certain stone of that first Second Temple has been identified.",
   "why":"The dedication is a biblical tradition. The mount would later be rebuilt on a far greater scale under Herod, and what lies under it is not open to us.",
   "claims":[["Haggai and Zechariah present themselves as words in the second year of Darius.",T,["bible"]],["Whether that date is historical is not independently confirmed on a Persian inscription.",D,["grabbe2004","bedford2001"]],["Ezra 6 says the house was finished in the sixth year of Darius and dedicated.",T,["bible"]],["No certain remains of that first phase have been identified.",A,["stern2001","lipschits2005"]]],
   "src":["bible","grabbe2004","bedford2001","stern2001","lipschits2005"],"objects":["jerusalem","ecbatana"],"focus":{"c":[35.235,31.777],"k":16},"hl":["jerusalem"]},
  {"id":"lifeintwoplaces","kicker":"A people in two lands","title":"Life in two places","date":"From the late 6th century BC","cert":A,
   "text":"Yehud is a small Persian province, with a governor, a priest and a tax, not a restored kingdom of David. Coins and seals from a little later name the province and its governors; they do not restore a king. In Babylonia, Judean families still live by the canals, and will for generations. The exile did not simply end. It became a life in two places.",
   "why":"The Bible remembers a return after seventy years. Seventy years is a round number, counted in more than one way, and archaeology does not show an empty land for seventy years.",
   "claims":[["Yehud is a small Persian province, not a restored kingdom.",A,["stern2001","grabbe2004"]],["Judean families continued in Babylonia under Persia.",A,["pearce2014","alstola2020"]],["Seventy years is a biblical round number; the land was not empty for seventy years.",D,["bible","barstad1996","lipschits2005"]]],
   "src":["stern2001","grabbe2004","pearce2014","alstola2020","bible","barstad1996","lipschits2005"],"objects":["jerusalem","alyahudu","babylon"],"focus":{"c":[40.0,33.0],"k":1.8},"hl":["jerusalem","alyahudu"]},
 ],
 "explore":{
  "key":["judah","jerusalem","mizpah","babylon","alyahudu","pasargadae","opis","sippar","ecbatana","behistun","persepolis","sardis"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device."},
 "play":{
  "to":-167, "title":"From c. 556 BC to 516 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","assyria":"assyria","prov":"assyria","samerina":"assyria","babylon":"babylon_s","egypt":"egypt"},
  "ambient":"desert",
  "beats":NAR538.clean(NAR538.PLAY)}
}
STOP538["quick"] = {"title":"Chapter 8 in brief", "ambient":"desert", "beats":NAR538.clean(NAR538.QUICK)}
STOP538["recap"] = {"title": "The story so far", "ambient": "desert", "beats": _RECAP.RECAPS[538]}

STOP167 = {
 "story":"jews","year":-167,"label":"167 BC","title":"The Maccabees",
 "keyObjects":["jerusalem","modein","bethzur","bethhoron","emmaus","paneas","antioch","alexandria","joppa","akko","samaria","tyre"],
 "transitionIn":{"text":"167 BC. The Second Temple has stood for generations in a small province. New empires have come, and a crisis is about to break over the way of life of this people. To see how it began, the chapter goes back to Alexander.",
   "title":"167 BC: The Maccabees","ambient":"desert","beats":NAR167.clean(NAR167.INTRO_BEATS)},
 "transitionOut":{"to":-63,"text":"Next: a Roman general in Jerusalem, and the end of Hasmonean independence."},
 "events":[
  {"id":"alexander332","kicker":"A new world","title":"Alexander and the new world","date":"332–323 BC","cert":A,
   "text":"In 332 BC Alexander of Macedon takes the Persian empire. The Greek historian Arrian records his long sieges of Tyre and of Gaza, on the road to Egypt. The story that he visited Jerusalem and honoured the Temple is told by Josephus, writing centuries later; it is not in the Greek historians of Alexander. When Alexander dies in 323 BC, his generals divide the lands.",
   "why":"The sieges of Tyre and Gaza are in a Greek historian of Alexander. The visit to Jerusalem is a later Jewish tradition.",
   "claims":[["In 332 BC Alexander takes Tyre and Gaza on his way to Egypt.",A,["arrian"]],
             ["Josephus says Alexander visited Jerusalem and honoured the Temple.",T,["josephusant"]],
             ["The Greek historians of Alexander do not tell that visit.",A,["arrian","grabbe2008"]]],
   "src":["arrian","josephusant","grabbe2008"],"objects":["tyre","gaza","jerusalem","alexandria"],"focus":{"c":[34.6,32.2],"k":3.5},"hl":["tyre","gaza"]},
  {"id":"paneas200","kicker":"Two kingdoms","title":"From Ptolemy to Seleucus","date":"c. 200 BC","cert":A,
   "text":"Judaea first lies under the Ptolemies, who rule from Alexandria in Egypt. In about 200 BC, after a battle at Paneas under Mount Hermon, recorded by Polybius, the land passes to the Seleucid kings, who rule from Antioch in Syria. For a time, Jewish life in Jerusalem goes on: a high priest, the Second Temple, a small people under a distant king.",
   "why":"The change of empire is in a Greek historian who knew this world. The daily life of the province is reconstructed from later Jewish books and from the pattern of Hellenistic rule.",
   "claims":[["In the third century BC Judaea lies under the Ptolemies, ruling from Alexandria.",A,["tcherikover1959","grabbe2008"]],
             ["After the battle of Paneas, c. 200 BC, the land passes from the Ptolemies to the Seleucids.",A,["polybius","tcherikover1959"]]],
   "src":["polybius","tcherikover1959","grabbe2008"],"objects":["paneas","alexandria","antioch","jerusalem"],"focus":{"c":[35.7,33.25],"k":6},"hl":["paneas"]},
  {"id":"jasonmenelaus","kicker":"Inside Jerusalem","title":"Jason, Menelaus, and a Greek Jerusalem","date":"From 175 BC","cert":D,
   "text":"The second book of the Maccabees says that in 175 BC a man called Jason, of the priestly house, obtains the high priesthood from Antiochus and seeks to make Jerusalem more like a Greek city, with a gymnasium. He is later displaced, in that account, by Menelaus, who is not of the old high-priestly line. How far this was a culture war, and how far a fight among priestly families for power and tax, scholars do not agree.",
   "why":"A struggle over the high priesthood in these years is widely accepted. The details, and what they meant, follow later Jewish books and are read in more than one way.",
   "claims":[["2 Maccabees says Jason obtains the high priesthood in 175 BC and promotes Greek ways in Jerusalem.",T,["maccabees"]],
             ["2 Maccabees says Menelaus, not of the old high-priestly line, displaces Jason.",T,["maccabees"]],
             ["Scholars disagree on whether the conflict was mainly cultural, or a struggle among priestly families for power and revenue.",D,["bickerman1979","tcherikover1959","hengel1974","honigman2014"]]],
   "src":["maccabees","bickerman1979","tcherikover1959","hengel1974","honigman2014","schwartz2008"],"objects":["jerusalem"],"focus":{"c":[35.235,31.777],"k":8},"hl":["jerusalem"]},
  {"id":"heliodorus","kicker":"A royal letter on stone","title":"The Heliodorus stele","date":"Years before the revolt","cert":A,
   "text":"A royal letter on stone, first published in 2007 and with further fragments later found at Maresha in the southern lowlands, shows Seleucid officials already watching over temples and revenues in this region, in the years before the revolt. It does not mention a persecution. Antiochus IV, called Epiphanes, is a real king: his coins, and the historian Polybius, show him campaigning in Egypt.",
   "why":"The stele is independent evidence of royal oversight of sacred funds. It is not evidence of the later crisis itself.",
   "claims":[["The Heliodorus stele shows Seleucid oversight of temples and revenues in the region, in the years before the revolt.",A,["cotton2007"]],
             ["Antiochus IV is attested on coins and in Polybius, including campaigns in Egypt.",A,["polybius"]]],
   "src":["cotton2007","polybius"],"objects":["jerusalem"],"focus":{"c":[34.89,31.63],"k":7},"hl":["jerusalem"]},
  {"id":"crisis167","kicker":"The remembered crisis","title":"The crisis of 167","date":"167 BC","cert":D,
   "text":"In 167 BC, in the usual reckoning, the books of the Maccabees say a persecution begins in Judaea: the law is forbidden, and an alien altar is set upon the altar of the Lord. The book of Daniel and Josephus tell related stories. No royal edict of persecution has been found on stone. Some scholars read a royal attack on Jewish law; others read a civil conflict in Jerusalem, later told as a persecution from outside.",
   "why":"Several Jewish books close to the time remember a crisis. The inner motives of the king, and the exact acts, are harder to fix, and modern historians do not agree on the balance between royal policy and conflict inside the city.",
   "claims":[["1 and 2 Maccabees date a persecution in Judaea to 167 BC, in the usual reckoning.",T,["maccabees","schwartz2008"]],
             ["2 Maccabees and Daniel describe a desolating sacrilege and an alien altar on the Temple altar.",T,["maccabees","bible"]],
             ["No royal edict of persecution from 167 BC has been found on stone.",A,["honigman2014","grabbe2008"]],
             ["Whether 167 BC was mainly a royal persecution or a civil conflict later told as one is disputed.",D,["bickerman1979","tcherikover1959","honigman2014","schwartz2008"]]],
   "src":["maccabees","bible","josephusant","bickerman1979","honigman2014","schwartz2008","grabbe2008"],"objects":["jerusalem"],"focus":{"c":[35.235,31.777],"k":9},"hl":["jerusalem"]},
  {"id":"revoltmodein","kicker":"The hills","title":"The revolt in the hills","date":"From 167 BC","cert":D,
   "text":"The first book of the Maccabees says the revolt begins at Modein, when a priest called Mattathias refuses a royal command and flees to the hills with his sons. His son Judah, later called Maccabee, becomes the military leader in that tradition. The book tells of fights at Beth-horon and Emmaus. The identification of Modein is not certain, and the troop numbers are often thought to be inflated. A hill war in this landscape is real enough.",
   "why":"The early battles are told only in later Jewish books. The landscape of a hill war is clear; the heroic numbers and some of the places are not.",
   "claims":[["1 Maccabees says the revolt begins at Modein, when Mattathias refuses a royal command.",T,["maccabees"]],
             ["The site of Modein is disputed.",D,["goldstein1976","barkochva1989"]],
             ["Troop numbers and the heroic shape of the early battles in 1 Maccabees are disputed; a hill war in this landscape is plausible.",D,["barkochva1989","goldstein1976"]]],
   "src":["maccabees","goldstein1976","barkochva1989"],"objects":["modein","bethhoron","emmaus","jerusalem"],"focus":{"c":[35.05,31.88],"k":8},"hl":["modein","bethhoron"]},
  {"id":"temple164","kicker":"The Temple","title":"The Temple rededicated","date":"164 BC (usual reckoning)","cert":T,
   "text":"In 164 BC, in the usual reckoning, the first book says Jerusalem is retaken, the altar is rebuilt, and the Temple is dedicated again, for eight days. That memory will become the festival of Dedication, later called Hanukkah. The later festival is real; the exact calendar of the first dedication is a traditional reckoning. No certain stone of that restoration has been identified on the mount.",
   "why":"The dedication is told in 1 Maccabees and remembered in a living festival. Archaeology has not identified the first restored altar.",
   "claims":[["1 Maccabees dates a rededication of the Temple, for eight days, to 164 BC in the usual reckoning.",T,["maccabees","schwartz2008"]],
             ["The festival of Dedication (Hanukkah) remembers this story; the exact calendar of the first dedication is a traditional reckoning.",T,["maccabees","schwartz2008"]],
             ["No certain remains of the 164 BC restoration have been identified on the Temple mount.",A,["stern2001"]]],
   "src":["maccabees","schwartz2008","stern2001"],"objects":["jerusalem"],"focus":{"c":[35.235,31.777],"k":10},"hl":["jerusalem"]},
  {"id":"hasmoneanhouse","kicker":"A ruling house","title":"A Hasmonean house","date":"From the 150s–140s BC","cert":A,
   "text":"Judah falls in battle, in this tradition, and his brothers Jonathan and Simon take up the lead. In time they are recognised as high priest, and a family from the western hills becomes the ruling house, later called Hasmonean. The first book claims that in Simon's days the yoke of the nations is lifted, and that this house takes the port of Joppa. Later coins will mark the house; the first coins that name it come after these opening years. A reported treaty with Rome is not confirmed by a Roman record of the same years.",
   "why":"That a Hasmonean house came to rule is not in serious doubt. The first book's claim of independence, the early coins, and the Roman treaty are each read with care.",
   "claims":[["1 Maccabees and Josephus say Jonathan, then Simon, are recognised as high priest, and that their house later called Hasmonean rules.",T,["maccabees","josephusant"]],
             ["1 Maccabees claims that in Simon's days, usually 142 BC, the yoke of the nations is lifted.",T,["maccabees","goldstein1976"]],
             ["Hasmonean coins appear after the opening years of the revolt, not at its very beginning.",A,["tcherikover1959"]],
             ["1 Maccabees describes a treaty with Rome; it is not confirmed by a Roman record of those years, and its form is disputed.",D,["maccabees","goldstein1976"]]],
   "src":["maccabees","josephusant","goldstein1976","tcherikover1959"],"objects":["jerusalem","modein","joppa"],"focus":{"c":[35.1,31.85],"k":5.5},"hl":["jerusalem","modein","joppa"]},
 ],
 "explore":{
  "key":["jerusalem","modein","bethzur","bethhoron","emmaus","paneas","antioch","alexandria","joppa","akko","samaria","tyre"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device."},
 "play":{
  "to":-63, "title":"From c. 332 BC to the 140s BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","assyria":"assyria","prov":"assyria","samerina":"assyria","babylon":"babylon_s","egypt":"egypt"},
  "ambient":"desert",
  "beats":NAR167.clean(NAR167.PLAY)}
}
STOP167["quick"] = {"title":"Chapter 9 in brief", "ambient":"desert", "beats":NAR167.clean(NAR167.QUICK)}
STOP167["recap"] = {"title": "The story so far", "ambient":"desert", "beats": _RECAP.RECAPS[167]}

STOP63 = {
 "story":"jews","year":-63,"label":"63 BC","title":"Rome arrives",
 "keyObjects":["jerusalem","jericho","damascus","petra","alexandrium","tyre","gaza","samaria","bethshean","sepphoris","masada","alexandria"],
 "transitionIn":{"text":"63 BC. A Roman general stands at the wall of the Temple. One party has opened Jerusalem to him; the other holds the mount. To see how a free Jewish kingdom came to this, the chapter goes back to the death of a queen.",
   "title":"63 BC: Rome arrives","ambient":"desert","beats":NAR63.clean(NAR63.INTRO_BEATS)},
 "transitionOut":{"to":-37,"text":"Next: Herod, king of Judaea by the grace of Rome."},
 "events":[
  {"id":"twobrothers","kicker":"A house divided","title":"The two brothers","date":"67–65 BC","cert":A,
   "text":"After Queen Salome Alexandra dies, usually dated 67 BC, her elder son Hyrcanus is high priest and briefly king. His brother Aristobulus defeats him near Jericho and takes the throne. Then Antipater, an Idumean notable, brings Hyrcanus to Aretas, king of the Nabataeans, who besieges Aristobulus on the Temple mount. Josephus tells of a pious man, Onias, stoned in that siege for refusing to curse either side.",
   "why":"The outline is in both of Josephus's histories. Army sizes, speeches and motives are his, partly from a writer at Herod's court, and are read with care.",
   "claims":[["Aristobulus defeated Hyrcanus near Jericho and took the kingship.",A,["josephusant14","josephuswar"]],
             ["Antipater and Aretas of the Nabataeans backed Hyrcanus and besieged Aristobulus in the Temple.",A,["josephusant14","josephuswar"]],
             ["Josephus tells of Onias, stoned for refusing to curse the besieged; whether he is Honi the Circle-Drawer of the Mishnah is disputed.",D,["josephusant14","mishnahtaanit","atkinson2016"]],
             ["Josephus's chronology for these months has a small inconsistency; 67 BC is the usual date.",D,["josephusant14","schurer1973"]]],
   "src":["josephusant14","josephuswar","atkinson2012","mishnahtaanit","schurer1973"],"objects":["jerusalem","jericho","petra"],"focus":{"c":[35.4,31.3],"k":5},"hl":["jericho","petra","jerusalem"]},
  {"id":"thirdembassy","kicker":"Two voices","title":"The third embassy","date":"63 BC, Damascus","cert":A,
   "text":"At Damascus, Pompey hears envoys of both brothers. A third group comes too: leading men of the nation who ask to be ruled by no king, but by their priests, as in the days of their fathers. Josephus tells it, and so does the Greek historian Diodorus, writing in the same century. Josephus, quoting Strabo, adds that a golden vine sent from Judaea was later shown on the Capitol in Rome.",
   "why":"Two independent writers report the third embassy. It matters: the brothers' civil war was not the will of the whole people.",
   "claims":[["Pompey heard the brothers' envoys at Damascus in 63 BC.",A,["josephusant14","diodorus40"]],
             ["A third delegation asked for rule by priests rather than kings.",A,["josephusant14","diodorus40"]],
             ["A golden vine from Judaea was displayed on the Capitol, Josephus says, quoting Strabo.",A,["josephusant14","strabo16"]]],
   "src":["josephusant14","diodorus40","strabo16","grabbe2020"],"objects":["damascus"],"focus":{"c":[36.3,33.5],"k":6},"hl":["damascus"]},
  {"id":"pompey63","kicker":"The city and the mount","title":"Pompey takes the Temple, 63 BC","date":"63 BC","cert":A,
   "text":"Hyrcanus's party opens the city to Rome; Aristobulus's party cuts the bridge and holds the Temple mount. Pompey attacks from the north, with engines brought from Tyre. The defenders fight when attacked, but will not go out on the Sabbath to stop the siege works, and the Romans use those days. After about three months the wall falls and many are killed. Josephus says the priests kept up the offerings to the end.",
   "why":"Josephus, Strabo and Cassius Dio all describe the siege and the Sabbath. Josephus's figure of twelve thousand dead, and the exact day, are not independently fixed.",
   "claims":[["Hyrcanus's party admitted the Romans; Aristobulus's party held the Temple mount.",A,["josephusant14","josephuswar","cassiusdio"]],
             ["The Romans used the Sabbath to advance their works.",A,["josephusant14","cassiusdio","strabo16"]],
             ["The mount fell after about three months with heavy loss of life.",A,["josephusant14","josephuswar","cassiusdio"]],
             ["Josephus's figure of twelve thousand dead and the exact day of the capture are disputed.",D,["josephusant14","sharon2017"]]],
   "src":["josephusant14","josephuswar","cassiusdio","strabo16","sharon2017"],"objects":["jerusalem","tyre"],"focus":{"c":[35.236,31.78],"k":11},"hl":["jerusalem"]},
  {"id":"holyplace","kicker":"What was seen, what was taken","title":"The holy place","date":"63 BC","cert":D,
   "text":"Josephus says Pompey entered the Holy of Holies, where only the high priest might go, but touched nothing: not the golden table, the lampstand, or the sacred money. Cicero, speaking in Rome in 59 BC, says the same. Cassius Dio, two and a half centuries later, says all the wealth was plundered. A Jewish poem of the time, in the Psalms of Solomon, remembers foreigners treading the altar, and reads the blow as judgement.",
   "why":"Same event, several voices. The entry into the sanctuary is Josephus's account; whether the treasure was taken is disputed between Josephus and Cicero on one side and Dio on the other.",
   "claims":[["Josephus says Pompey entered the Holy of Holies.",A,["josephusant14","josephuswar"]],
             ["Josephus and Cicero say Pompey took nothing; Dio says the wealth was plundered.",D,["josephusant14","cicero","cassiusdio"]],
             ["The Psalms of Solomon lament foreigners on the altar and read the disaster as judgement.",T,["psalmssolomon"]]],
   "src":["josephusant14","josephuswar","cicero","cassiusdio","psalmssolomon","sharon2017"],"objects":["jerusalem"],"focus":{"c":[35.235,31.778],"k":12},"hl":["jerusalem"]},
  {"id":"smallerjudaea","kicker":"The settlement","title":"A smaller Judaea","date":"63 BC","cert":A,
   "text":"Pompey leaves Hyrcanus as high priest, not king, and the land pays tribute to Rome. The coastal cities from Gaza to Dor, Samaria, Beth-Shean and the Greek towns east of the Jordan are taken from Jewish rule and put under the new province of Syria; several later count their years from this 'liberation' on their coins. Judaea keeps Idumea, Galilee and the Jewish lands across the Jordan. Aristobulus and his children are taken to Rome for Pompey's triumph.",
   "why":"The list of detached cities is in Josephus and confirmed by the cities' own later coin eras. Whether Hyrcanus already held the title ethnarch in 63 BC is disputed.",
   "claims":[["Hyrcanus remained high priest, not king, and Judaea paid tribute.",A,["josephusant14","smallwood1976"]],
             ["Pompey detached the coastal and Hellenistic cities and placed them under Syria.",A,["josephusant14","schurer1973"]],
             ["Several of these cities later dated their coins from the Pompeian era.",A,["meshorer2001","schurer1973"]],
             ["Whether the title ethnarch belongs to 63 BC or only to Caesar's grant of 47 BC is disputed.",D,["sharon2017","smallwood1976"]]],
   "src":["josephusant14","josephuswar","schurer1973","smallwood1976","meshorer2001","sharon2017"],"objects":["gaza","dor","samaria","bethshean","gadara","joppa"],"focus":{"c":[35.1,32.2],"k":4.5},"hl":["gaza","dor","samaria","bethshean","gadara"]},
  {"id":"crassus54","kicker":"A second blow","title":"Crassus and the treasure","date":"57–53 BC","cert":A,
   "text":"Revolts by Aristobulus's son Alexander, and then by Aristobulus himself, are put down by Gabinius, governor of Syria, who divides the land among five councils and rebuilds Greek cities. In 54 BC Crassus, on his way to war with Parthia, takes the Temple's gold, Josephus says. The next year Crassus dies with much of his army at Carrhae.",
   "why":"The Temple robbery is told by Josephus; the Parthian campaign and Carrhae are told by Plutarch and Dio. Josephus's story of a priest and a golden beam is his alone.",
   "claims":[["Gabinius put down revolts and set up five councils, Josephus says.",A,["josephusant14","josephuswar"]],
             ["Crassus took the Temple treasure in 54 BC, Josephus says.",A,["josephusant14","josephuswar"]],
             ["Crassus was defeated and killed at Carrhae in 53 BC.",A,["plutarch","cassiusdio"]]],
   "src":["josephusant14","josephuswar","plutarch","cassiusdio","sharon2017"],"objects":["jerusalem","sepphoris","gadara","amathus","jericho"],"focus":{"c":[35.45,32.2],"k":5},"hl":["jerusalem","sepphoris","gadara","amathus","jericho"]},
  {"id":"caesarantipater","kicker":"Rome's civil war","title":"Caesar and Antipater","date":"48–43 BC","cert":A,
   "text":"Pompey, beaten by Caesar, is killed as he lands in Egypt in 48 BC. In 47 BC Antipater brings troops to help Caesar in his war at Alexandria. Caesar confirms Hyrcanus as high priest and ethnarch, and Antipater holds the real power; Antipater sets his sons Phasael over Jerusalem and Herod over Galilee. After Caesar's murder in 44 BC, Antipater is poisoned in 43 BC.",
   "why":"Pompey's death is in Plutarch and Dio. The grants to Hyrcanus are in decrees Josephus quotes; how far their wording is original is discussed.",
   "claims":[["Pompey was killed in Egypt in 48 BC.",A,["plutarch","cassiusdio"]],
             ["Antipater helped Caesar at Alexandria; Caesar confirmed Hyrcanus as high priest and ethnarch.",A,["josephusant14","josephuswar"]],
             ["The wording of the Roman decrees Josephus quotes is discussed.",D,["pucci1998"]],
             ["Antipater was poisoned in 43 BC.",A,["josephusant14","josephuswar"]]],
   "src":["plutarch","cassiusdio","josephusant14","josephuswar","pucci1998"],"objects":["pelusium","alexandria","jerusalem","sepphoris"],"focus":{"c":[33.5,31.5],"k":3.2},"hl":["pelusium","alexandria","jerusalem"]},
  {"id":"kinginrome","kicker":"The end of the house","title":"A king named in Rome","date":"40–37 BC","cert":A,
   "text":"In 40 BC the Parthians and Antigonus, son of Aristobulus, take Jerusalem. Hyrcanus is mutilated so he can no longer be high priest; Phasael dies. Antigonus rules as king and high priest, and his coins name him so, some with the Temple lampstand and table. Herod flees to Rome, where the Senate names him king. In 37 BC, with the Roman general Sosius, he takes Jerusalem; Antigonus is executed, and the Hasmonean kings are finished.",
   "why":"Josephus, Dio and Plutarch tell the events; the coins of Antigonus are real objects. This box is the hinge to the next chapter, Herod's reign.",
   "claims":[["In 40 BC the Parthians and Antigonus took Jerusalem.",A,["josephusant14","cassiusdio"]],
             ["Antigonus's coins name him high priest (Hebrew) and king (Greek); some show the menorah and table.",A,["meshorer2001"]],
             ["The Roman Senate named Herod king in 40 BC.",A,["josephusant14","appian"]],
             ["Herod and Sosius took Jerusalem in 37 BC, and Antigonus was executed.",A,["josephusant14","cassiusdio","plutarch"]]],
   "src":["josephusant14","josephuswar","cassiusdio","plutarch","appian","meshorer2001"],"objects":["jerusalem","masada","petra"],"focus":{"c":[35.235,31.777],"k":8},"hl":["jerusalem","masada"]},
 ],
 "explore":{
  "key":["jerusalem","jericho","damascus","petra","alexandrium","tyre","gaza","samaria","bethshean","sepphoris","masada","alexandria"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device."},
 "play":{
  "to":-37, "title":"From c. 67 BC to 37 BC",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"philistia":"philistines","ammon":"ammon","moab":"moab","edom":"edom","judah":"judah","assyria":"assyria","prov":"assyria","samerina":"assyria","babylon":"babylon_s","egypt":"egypt"},
  "ambient":"desert",
  "beats":NAR63.clean(NAR63.PLAY)}
}
STOP63["quick"] = {"title":"Chapter 10 in brief", "ambient":"desert", "beats":NAR63.clean(NAR63.QUICK)}
STOP63["recap"] = {"title": "The story so far", "ambient":"desert", "beats": _RECAP.RECAPS[63]}

STOP37 = {
 "story":"jews","year":-37,"label":"37 BC","title":"Herod the King",
 "keyObjects":["jerusalem","caesarea","herodium","masada","jericho","samaria","machaerus","joppa","gaza","paneas","rhodes","alexandria"],
 "transitionIn":{"text":"About 20 BC. King Herod begins to rebuild the Temple in Jerusalem, on a platform whose walls still stand. To see how he came to hold the city, the chapter goes back to 37 BC.",
   "title":"37 BC: Herod the King","ambient":"desert","beats":NAR37.clean(NAR37.INTRO_BEATS)},
 "transitionOut":{"to":70,"text":"Next: Roman governors, a great revolt, and the fall of the Temple."},
 "events":[
  {"id":"herodfamily","kicker":"Josephus's account","title":"The Hasmonean family","date":"35–c. 28 BC, and after","cert":A,
   "text":"Herod married Mariamne, a Hasmonean princess. Josephus says her brother Aristobulus, made high priest at seventeen and loved by the crowds, was drowned in a pool at Jericho on Herod's orders. Her grandfather Hyrcanus II was executed in 30 BC, Mariamne herself about 29 BC, and her mother Alexandra soon after. Later her two sons were killed too.",
   "why":"The sequence is the standard one, and it should be told. But it comes almost entirely from Josephus, who used a court historian, Nicolaus of Damascus; motives, speeches and secret orders are his account, not a second source.",
   "claims":[["Josephus says Herod had Aristobulus III drowned at Jericho, around 35 BC.",A,["josephusant15","josephuswarherod"]],
             ["Josephus says Herod executed Hyrcanus II (30 BC), Mariamne (c. 29 BC) and her mother Alexandra.",A,["josephusant15"]],
             ["The motives and palace intrigues are known only from Josephus.",D,["richardson1996","grabbe2020"]]],
   "src":["josephusant15","josephuswarherod","richardson1996","grabbe2020","kokkinos1998"],"objects":["jerusalem","jericho"],"focus":{"c":[35.35,31.82],"k":8},"hl":["jerusalem","jericho"]},
  {"id":"rhodes","kicker":"A client of Augustus","title":"Confirmed at Rhodes","date":"31–30 BC","cert":A,
   "text":"Herod had been Mark Antony's man, and Antony had given Cleopatra parts of his land, even the Jericho oasis. When Octavian defeated Antony and Cleopatra at Actium in 31 BC, Herod sailed to Rhodes, laid down his crown before the victor, and was confirmed as king. After Egypt fell he got back Jericho and gained Gaza, Joppa, Strato's Tower and other cities; later Augustus added lands in the north-east.",
   "why":"This is the hinge of the reign: from now on Herod is Augustus's man. The Roman writers confirm Actium; the meeting at Rhodes and Herod's speech are told by Josephus, and the speech is not a transcript.",
   "claims":[["Octavian defeated Antony and Cleopatra at Actium in 31 BC.",A,["plutarchantony","dioaugustus"]],
             ["Herod met Octavian at Rhodes in 30 BC and was confirmed as king.",A,["josephusant15","josephuswarherod"]],
             ["Octavian returned Jericho and added coastal cities; Augustus later added Trachonitis, Batanea, Auranitis and Paneas.",A,["josephusant15"]],
             ["The words of Herod's speech are Josephus's.",D,["josephusant15","richardson1996"]]],
   "src":["josephusant15","josephuswarherod","plutarchantony","dioaugustus","richardson1996"],"objects":["rhodes","jericho","gaza","joppa"],"focus":{"c":[31.5,34.2],"k":1.6},"hl":["rhodes","jerusalem"]},
  {"id":"temple","kicker":"The House in Jerusalem","title":"The Temple rebuilt","date":"from 20/19 BC; finished in the 60s AD","cert":A,
   "text":"In about 20/19 BC Herod began to rebuild the Temple. He doubled the platform of the mount, holding it up with retaining walls of huge dressed stones; long stretches still stand, among them the Western Wall. Josephus says a thousand priests were trained to build the sanctuary itself, which took eighteen months; the porticoes took eight years, and work on the whole went on into the 60s AD. Along the south ran the Royal Stoa.",
   "why":"The stones attest the platform. Josephus gives the eighteenth year of the reign in the Antiquities and the fifteenth in the War. The Mishnah's later description of the Temple, and the Talmud's praise of it, are tradition, written down long afterwards.",
   "claims":[["Herod enlarged the Temple platform with retaining walls that still stand; the Western Wall is part of them.",A,["netzer2006","josephusant15"]],
             ["Josephus says the sanctuary took eighteen months and the porticoes eight years.",A,["josephusant15"]],
             ["Work on the Temple complex went on into the 60s AD.",A,["josephusant20"]],
             ["Josephus dates the start to Herod's eighteenth year in one book and the fifteenth in the other.",D,["josephusant15","josephuswarherod","roller1998"]],
             ["Whoever has not seen Herod's building has never seen a beautiful building, says the Talmud.",T,["talmudbababatra"]]],
   "src":["josephusant15","josephusant20","josephuswarherod","netzer2006","roller1998","talmudbababatra"],"objects":["jerusalem"],"focus":{"c":[35.235,31.778],"k":12},"hl":["jerusalem"]},
  {"id":"caesarea","kicker":"A city for Caesar","title":"Caesarea and Sebastos","date":"c. 22–10/9 BC","cert":A,
   "text":"On the coast, at the small harbour of Strato's Tower, Herod built a new city and named it Caesarea. Its harbour, Sebastos, was built out into the open sea with concrete poured into wooden forms that set under water. Above the harbour stood a temple to Rome and Augustus; the city also had a theatre and games in the Roman manner.",
   "why":"Underwater archaeology stands beside Josephus here. The same king built the house of the God of Israel in Jerusalem and a temple to the emperor on the coast; both belong to his reign. The exact years of building and dedication are discussed.",
   "claims":[["Herod founded Caesarea at Strato's Tower, with an artificial harbour called Sebastos.",A,["josephusant15","josephuswarherod","raban2009"]],
             ["The harbour was built with hydraulic concrete set under water.",A,["raban2009","netzer2006"]],
             ["A temple to Roma and Augustus stood above the harbour.",A,["josephusant15","netzer2006"]],
             ["The exact years of building and dedication are discussed.",D,["roller1998","richardson1996"]]],
   "src":["josephusant15","josephusant16","josephuswarherod","raban2009","netzer2006","roller1998"],"objects":["caesarea"],"focus":{"c":[34.892,32.501],"k":10},"hl":["caesarea"]},
  {"id":"herodium","kicker":"The king's hill","title":"Herodium, and a tomb","date":"from the 20s BC; burial c. 4 BC","cert":D,
   "text":"South-east of Bethlehem Herod shaped a hill into a cone and crowned it with a round palace-fortress, with a great palace complex below. He named it after himself, and Josephus says he was buried there. In 2007 Ehud Netzer found a mausoleum on the slope and identified it as Herod's tomb; Joseph Patrich and Benjamin Arubas have argued that it is not.",
   "why":"The site and Josephus's burial notice are firm. Whether the excavated mausoleum is Herod's own tomb is disputed, so both views are shown.",
   "claims":[["Herod built Herodium, a palace-fortress on an artificial cone.",A,["josephusant15","netzer2006"]],
             ["Josephus says Herod was buried at Herodium.",A,["josephusant17"]],
             ["Netzer identified the slope mausoleum as Herod's tomb; Patrich and Arubas dispute it.",D,["netzer2010","patrich2015"]]],
   "src":["josephusant15","josephusant17","netzer2006","netzer2010","patrich2015"],"objects":["herodium"],"focus":{"c":[35.242,31.666],"k":11},"hl":["herodium"]},
  {"id":"masada","kicker":"A refuge on the rock","title":"Masada","date":"later 1st century BC","cert":A,
   "text":"On the rock of Masada, above the Dead Sea, Herod built a palace hanging on three terraces down the northern cliff, a larger western palace, storerooms, and great cisterns filled by winter floods. Josephus says he built it as a refuge, against his own people or against Cleopatra.",
   "why":"The buildings were excavated in the 1960s and are visible today. This box is about Herod's building; the later siege belongs to another chapter. The motive is Josephus's.",
   "claims":[["Herod built palaces, storerooms and cisterns at Masada; they have been excavated.",A,["netzer1991","magness2019"]],
             ["Josephus says Herod built Masada as a refuge; the motive is his.",D,["josephuswarherod","magness2019"]]],
   "src":["josephuswarherod","netzer1991","netzer2006","magness2019"],"objects":["masada"],"focus":{"c":[35.354,31.316],"k":11},"hl":["masada"]},
  {"id":"famine","kicker":"A king's provision","title":"Famine and Egyptian grain","date":"c. 25/24 BC","cert":A,
   "text":"In the thirteenth year of the reign, Josephus says, drought and disease struck the land. Herod melted down the gold and silver of his palace, bought grain from Egypt, fed the people, and gave seed for the next year.",
   "why":"Fairness: the reign is not only palaces and killings. The outline is plausible; the numbers, and the change in public feeling Josephus describes, are his telling.",
   "claims":[["Josephus describes a famine around 25/24 BC, relieved with grain bought from Egypt.",A,["josephusant15"]],
             ["Its scale and the people's change of heart are Josephus's account.",D,["josephusant15","richardson1996"]]],
   "src":["josephusant15","richardson1996"],"objects":["alexandria","jerusalem"],"focus":{"c":[33.0,31.6],"k":3},"hl":["alexandria","jerusalem"]},
  {"id":"deathwill","kicker":"Four BC, by the usual count","title":"The eagle, the death and the will","date":"4 BC (usual date)","cert":A,
   "text":"Near the end, students of two teachers, Judas and Matthias, pulled down a golden eagle Herod had set over a Temple gate; the dying king had them burned alive. Days before his death he had his son Antipater executed. He died at Jericho and was buried at Herodium. Augustus confirmed his will: Archelaus got Judaea, Samaria and Idumea as ethnarch, Antipas Galilee and Peraea, and Philip the north-east, each as tetrarch. Risings followed, crushed by Varus, the governor of Syria.",
   "why":"4 BC is the handbook date (Schürer); 1 BC is a serious minority view. All of this is told by Josephus; this box stops before Judaea became a Roman province, which is the next chapter.",
   "claims":[["Josephus says Herod had the leaders of the eagle protest burned alive.",A,["josephusant17","josephuswarherod"]],
             ["Herod died at Jericho and was buried at Herodium, Josephus says.",A,["josephusant17"]],
             ["The usual date of his death is 4 BC; some argue for 1 BC.",D,["schurer1973","filmer1966","steinmann2009"]],
             ["Augustus divided the kingdom between Archelaus, Antipas and Philip.",A,["josephusant17","schurer1973"]],
             ["Varus, governor of Syria, put down the risings after Herod's death.",A,["josephusant17","smallwood1976"]]],
   "src":["josephusant17","josephuswarherod","schurer1973","smallwood1976","filmer1966","steinmann2009"],"objects":["jericho","herodium","jerusalem"],"focus":{"c":[35.5,32.3],"k":4.6},"hl":["jericho","herodium","jerusalem"]},
 ],
 "explore":{
  "key":["jerusalem","caesarea","herodium","masada","jericho","samaria","machaerus","joppa","gaza","paneas","rhodes","alexandria"],
  "text":"Open each key place or people on the map to read its fact box. Unexplored ones glow; explored ones get a check. Your progress is saved on this device."},
 "play":{
  "to":70, "title":"From 37 BC to the death of Herod",
  "intro":"Plays full screen like a short narrated film, with subtitles (CC). Pause, step back or forward, or change speed at any time. Stop whenever you like: it remembers your chapter.",
  "zoneObjects":{"edom":"edom","judah":"judah","egypt":"egypt"},
  "ambient":"desert",
  "beats":NAR37.clean(NAR37.PLAY)}
}
STOP37["quick"] = {"title":"Chapter 11 in brief", "ambient":"desert", "beats":NAR37.clean(NAR37.QUICK)}
STOP37["recap"] = {"title": "The story so far", "ambient":"desert", "beats": _RECAP.RECAPS[37]}
