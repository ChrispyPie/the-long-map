# Shared object library (small fact boxes). Reusable by every story.
# where: {"at":[lon,lat]} point | {"river":"Nile"} | {"lake":"Dead Sea"} | {"line":[[lon,lat],...]} | {"zone":"egypt"} | {} (no map position)
A,D,T = "attested","disputed","tradition"
O = []
def o(id,type,name,where,rank,desc,src,cert=A,people=None,pop=None,facts=(),alt=None,since=None):
    # since: first stop year on whose map the object is drawn (None = every stop)
    O.append(dict(id=id,type=type,name=name,alt=alt,where=where,rank=rank,desc=desc,people=people,pop=pop,facts=[list(f) for f in facts],src=src,cert=cert,since=since,later=None))
def later(id, frm, desc, src, people=None, facts=()):
    """a newer text for an existing fact box, used from stop year frm on (js/app.js objAt): desc and people replace
    the old ones, facts come first; the earlier maps keep the old text"""
    ob = next(x for x in O if x["id"] == id)
    ob["later"] = (ob["later"] or []) + [dict(frm=frm, desc=desc, src=src, people=people, facts=[list(f) for f in facts])]

# ---------- Egypt ----------
o("thebes","city","Thebes",{"at":[32.64,25.70]},1,"Religious capital of New Kingdom Egypt, centre of the god Amun (Karnak, Luxor). The Merneptah Stele was found in Merneptah's mortuary temple on the west bank.",["petrie1897","kuhrt"],people="Egyptians",alt="Waset",
  facts=[("The Israel Stele was found here by Petrie in 1896.",A,["stele","petrie1897"]),("The Great Karnak Inscription of Merneptah (Libyan war, year 5) is carved at Karnak.",A,["kitchen4"])])
o("memphis","city","Memphis",{"at":[31.25,29.85]},1,"Old royal city at the head of the Nile Delta, a main administrative and military centre of Egypt.",["kuhrt","vdm"],people="Egyptians")
o("piramesses","city","Pi-Ramesses",{"at":[31.83,30.80]},2,"Royal residence founded by Ramesses II in the eastern Delta (modern Qantir), close to the roads to Canaan. Its size is debated, but it was very large.",["pusch","kuhrt"],people="Egyptians",
  facts=[("Starting point for armies going to Canaan along the Ways of Horus.",A,["morris"])])
o("napata","city","Napata",{"at":[31.83,18.53]},2,"Egyptian-controlled town at the 4th Nile cataract in Nubia, the far south of Egypt's reach.",["morris","kuhrt"])
# ---------- Canaan ----------
o("gaza","city","Gaza",{"at":[34.46,31.50]},3,"Egypt's main base at the end of the Ways of Horus.",["morris"],people="Canaanites; Egyptian officials and soldiers",
  facts=[("Major Egyptian logistical hub in the 13th century BC.",A,["morris"])])
o("ashkelon","city","Ashkelon",{"at":[34.55,31.66]},3,"Coastal Canaanite city. Named on the Merneptah Stele: 'Ashkelon has been carried off'.",["stele","kitchen4"],people="Canaanites",
  facts=[("Named on the Israel Stele next to Gezer, Yenoam and Israel.",A,["stele","hasel"]),("Whether Merneptah really campaigned here, or the hymn is boastful, is debated.",D,["hasel","kitchen4"])])
o("gezer","city","Gezer",{"at":[34.92,31.86]},3,"Canaanite city where the coastal plain meets the hills. Named on the Merneptah Stele: 'Gezer has been seized'.",["stele","kitchen4"],people="Canaanites",
  facts=[("Its king wrote letters to Pharaoh in the Amarna archive (14th century BC).",A,["moran"])])
o("yenoam","city","Yenoam",{"at":[35.475,32.72]},3,"Canaanite town named on the Merneptah Stele: 'Yenoam is made non-existent'. Where it was is not known for sure.",["stele","abbas"],cert=D,people="Canaanites",
  facts=[("Location disputed: Tel Yin'am, Tell el-'Ubeidiya and Tell esh-Shihab are proposed. Dot placed at Tel Yin'am.",D,["abbas"])])
o("megiddo","city","Megiddo",{"at":[35.185,32.585]},3,"Canaanite city guarding the pass from the coast into the Jezreel Valley, on the main road north.",["killebrew","morris"],people="Canaanites",
  facts=[("Its ruler appears in the Amarna letters as an Egyptian vassal.",A,["moran"])])
o("bethshean","city","Beth-Shean",{"at":[35.50,32.505]},3,"Egyptian garrison town in the Jordan valley, controlling river crossings. Egyptian-style buildings and inscriptions were found.",["morris","killebrew"],people="Egyptians and Canaanites",
  facts=[("Permanent Egyptian base in the Ramesside period.",A,["morris"])])
o("hazor","city","Hazor",{"at":[35.568,33.017]},3,"The largest Canaanite city of the Bronze Age, in upper Galilee. By 1207 BC it had probably already been destroyed by fire.",["zuckerman","fink2005"],people="Canaanites",
  facts=[("Destroyed violently in the 13th century BC.",A,["zuckerman"]),("Exact date and who destroyed it are disputed (Ben-Tor/Zuckerman vs. Finkelstein).",D,["zuckerman","fink2005"]),("The Book of Joshua says Joshua burned it.",T,["bible"])])
o("jerusalem","city","Jerusalem",{"at":[35.235,31.777]},3,"Small hill-country town. In the 14th century BC its ruler Abdi-Heba wrote to Pharaoh (Amarna letters EA 285–290).",["moran","finkelstein"],people="Canaanites (in 1207 BC)",
  facts=[("Abdi-Heba of Jerusalem was an Egyptian vassal.",A,["moran"]),("How large it was in the Late Bronze Age is disputed; little has been found.",D,["finkelstein"])])
o("shechem","city","Shechem",{"at":[35.28,32.21]},3,"Hill-country centre between Mount Ebal and Mount Gerizim. Its 14th-century ruler Lab'ayu appears in the Amarna letters.",["moran","finkelstein"],people="Canaanites",
  facts=[("Lab'ayu of Shechem expanded his power in the hills (14th century BC).",A,["moran"])])
o("hebron","city","Hebron",{"at":[35.10,31.53]},3,"Town in the southern hills. Settlement was thin in the Late Bronze Age.",["finkelstein"],cert=D,
  facts=[("Important in the Abraham stories of Genesis.",T,["bible"])])
o("lachish","city","Lachish",{"at":[34.849,31.565]},3,"Major Canaanite city in the Shephelah (low hills), with Egyptian contacts. Destroyed in the 12th century BC, after this stop.",["killebrew","vdm"],people="Canaanites")
o("izbetsartah","site","Izbet Sartah",{"at":[34.97,32.10]},3,"Small Iron I village on the hill-country edge. A pottery sherd with an early alphabet (abecedary) was found here.",["finkelstein","faust"],
  facts=[("Founded around the late 13th or 12th century BC (Iron I).",D,["finkelstein"])])
o("timna","site","Timna",{"at":[34.96,29.78]},3,"Copper mines in the Arava valley, worked under Egyptian control in the 13th–12th centuries BC.",["killebrew"],cert=D)
# ---------- added for the c. 1150 BC stop (coordinates: Wikipedia / openbible.info, noted per line) ----------
# since=-1150: drawn from the c. 1150 BC map on, so the 1207 BC map stays as it was
o("shiloh","site","Shiloh",{"at": [35.2895, 32.0556]},3,"Hill-country sanctuary town. In tradition the Ark was kept here (1 Samuel 1–4). Iron I settlement burned in the second half of the 11th century BC.",["finkshiloh1993", "finkpiasetzky2006"],alt="Khirbet Seilun / Tel Shiloh",since=-1150)  # Wikipedia 'Shiloh (biblical city)', 32.055556 N, 35.289528 E
o("gibeah","site","Gibeah (Tell el-Ful?)",{"at": [35.231, 31.823]},3,"Saul's home town in tradition. Long identified with Tell el-Ful; the identification is disputed.",["fink2011ful"],cert=D,alt="Tell el-Ful",since=-1150)  # openbible.info / Wikipedia 'Gibeah', c. 31.823 N, 35.231 E
o("qeiyafa","site","Khirbet Qeiyafa",{"at": [34.957, 31.696]},3,"Short-lived fortified town above the Valley of Elah, destroyed c. 1000 BC. Who built it is debated.",["garfinkel2012", "garfinkel2015", "finkfantalkin2012"],since=-1150)  # Wikipedia, 31.6964 N, 34.9572 E
o("dan","site","Dan",{"at": [35.652, 33.249]},3,"City in the far north. A 9th-century BC Aramaic victory stele found here names the 'House of David'.",["biran1993", "biran1995"],alt="Tel Dan",since=-1150)  # Wikipedia 'Dan (ancient city)', 33.249 N, 35.652 E
o("gilboa","region","Mount Gilboa",{"at": [35.414, 32.434]},3,"Ridge above the Jezreel and Jordan valleys. In tradition, where Saul and Jonathan fell (1 Samuel 31).",["bible"],since=-1150)  # Wikipedia, 32.4339 N, 35.4144 E
o("bethlehem","city","Bethlehem",{"at": [35.206, 31.704]},3,"Town south of Jerusalem. In tradition, David's home town (1 Samuel 16; Ruth).",["bible"],since=-1150)  # Wikipedia, 31.7044 N, 35.2064 E (modern town centre)
o("aphek","site","Aphek",{"at": [34.93, 32.105]},3,"Town at the springs of the Yarkon. In tradition, the Philistine camp before the battle where the Ark was taken (1 Samuel 4).",["bible"],alt="Tel Afek / Antipatris",since=-1150)  # Wikipedia 'Antipatris', 32.105 N, 34.9304 E
o("bethshemesh","site","Beth-Shemesh",{"at": [34.975, 31.751]},3,"Border town between the hills and Philistia. In tradition, where the Ark came back (1 Samuel 6).",["bible"],alt="Tel Beit Shemesh",since=-1150)  # Wikipedia, 31.7506 N, 34.975 E
o("kiriathjearim","site","Kiriath-jearim",{"at": [35.104, 31.809]},3,"Hilltop town west of Jerusalem. In tradition, where the Ark stayed for many years (1 Samuel 7).",["bible"],alt="Deir el-Azar",since=-1150)  # openbible.info 'Deir el Azar', 31.80896 N, 35.10378 E
o("telqasile","site","Tell Qasile",{"at": [34.794, 32.101]},3,"Philistine town on the Yarkon, now in Tel Aviv, with a temple rebuilt several times.",["mazar1980"],since=-1150)  # Wikipedia, 32.1014 N, 34.7941 E
o("dor","city","Dor",{"at": [34.9175, 32.6175]},3,"Harbour town on the Carmel coast. The Report of Wenamun calls it a town of the Tjeker.",["lichtheim1976"],alt="Tel Dor",since=-1150)  # Wikipedia 'Tel Dor', 32.6175 N, 34.9175 E
# ---------- Phoenician coast & Syria ----------
o("tyre","city","Tyre",{"at":[35.19,33.27]},3,"Island port city on the Levantine coast, known from the Amarna letters.",["moran","vdm"],people="Canaanites (later called Phoenicians)")
o("sidon","city","Sidon",{"at":[35.37,33.56]},3,"Coastal port city, rival of Tyre.",["moran","vdm"],people="Canaanites (later called Phoenicians)")
o("byblos","city","Byblos",{"at":[35.65,34.12]},2,"Old port with close ties to Egypt; source of cedar timber. Its ruler Rib-Hadda wrote many Amarna letters.",["moran","vdm"],people="Canaanites",alt="Gubla")
o("ugarit","city","Ugarit",{"at":[35.78,35.60]},2,"Rich port kingdom, vassal of the Hittites. Its tablets in an alphabetic script tell of grain shortage and enemy ships at the end. Abandoned c. 1190 BC, after this stop.",["gilibert","cline"],people="Ugaritians (West Semitic), Hurrians and foreign merchants",
  pop={"v":"City c. 6,000–8,000 (one estimate near 10,000); kingdom perhaps c. 25,000–35,000","cert":D,"src":["gilibert","garr"]},
  facts=[("City covered about 28 hectares.",A,["gilibert"])])
o("damascus","city","Damascus",{"at":[36.29,33.51]},2,"Oasis town at the edge of the desert; Egypt's northern frontier province (Upe) in the 13th century BC.",["morris","vdm"],people="Canaanites / Syrians")
o("kadesh","city","Kadesh",{"at":[36.52,34.56]},2,"City on the Orontes (Tell Nebi Mend). The great battle between Ramesses II and the Hittites was fought here in 1274 BC.",["bryce","vdm"],
  facts=[("Under Hittite control after the battle.",A,["bryce"])])
o("carchemish","city","Carchemish",{"at":[38.01,36.83]},2,"Hittite viceroy seat on the Euphrates, governing the Syrian vassals.",["bryce"],people="Hittites, Hurrians, Luwians")
o("emar","city","Emar",{"at":[38.11,35.99]},2,"Trading town on the middle Euphrates, under Hittite control. Its tablets are an important archive. Destroyed c. 1185 BC.",["cline","vdm"],cert=A)
# ---------- Anatolia & Aegean ----------
o("hattusa","city","Hattusa",{"at":[34.62,40.02]},1,"Capital of the Hittite kings in central Anatolia; huge royal archive of clay tablets, including the Akkadian copy of the treaty with Egypt.",["bryce","schachner2024","beckman"],people="Hittites",
  pop={"v":"No reliable count. One estimate is c. 10,000–12,000; newer work suggests much of the walled area was not housing","cert":D,"src":["schachner","schachner2024"]})
o("troy","city","Troy",{"at":[26.24,39.96]},2,"City at Hisarlik near the Dardanelles, probably Hittite 'Wilusa'. Level VIIa was destroyed around 1180 BC.",["bryce","cline"],cert=D,
  facts=[("Homer's Trojan War is a later epic tradition.",T,["cline"])])
o("mycenae","city","Mycenae",{"at":[22.76,37.73]},2,"Leading palace centre of Mycenaean Greece. Palace destructions in Greece came around 1200 BC.",["cline","vdm"],people="Mycenaean Greeks")
# ---------- Mesopotamia & Iran ----------
o("assur","city","Assur",{"at":[43.26,35.46]},1,"Old religious capital of Assyria on the Tigris, home of the god Ashur.",["during","grayson"],people="Assyrians")
o("kartn","city","Kar-Tukulti-Ninurta",{"at":[43.30,35.53]},3,"New capital built by Tukulti-Ninurta I just upstream from Assur. He was killed here.",["grayson","chron"],people="Assyrians")
o("nineveh","city","Nineveh",{"at":[43.15,36.36]},2,"Assyrian city on the Tigris with a temple of Ishtar; capital only centuries later.",["during","vdm"],people="Assyrians")
o("babylon","city","Babylon",{"at":[44.42,32.54]},1,"Capital of Babylonia, ruled by the Kassite dynasty. Tukulti-Ninurta I of Assyria captured it and its king in the 13th century BC.",["brinkman","chron"],people="Babylonians under Kassite kings")
o("nippur","city","Nippur",{"at":[45.23,32.13]},2,"Religious centre of the god Enlil in Babylonia; many Kassite-period texts.",["brinkman"])
o("durkurigalzu","city","Dur-Kurigalzu",{"at":[44.20,33.35]},3,"Kassite royal city with a large ziggurat (Aqar Quf, near Baghdad).",["brinkman","vdm"])
o("susa","city","Susa",{"at":[48.26,32.19]},1,"Lowland capital of Elam; temple of the god Inshushinak.",["potts"],people="Elamites")
o("anshan","city","Anshan",{"at":[52.41,30.01]},2,"Highland capital of Elam (Tal-i Malyan in Fars).",["potts"],people="Elamites")
o("choghazanbil","site","Chogha Zanbil",{"at":[48.52,32.01]},3,"Ziggurat and temple city built by the Elamite king Untash-Napirisha in the 13th century BC.",["potts"])
# ---------- Rivers, lakes ----------
o("nile","river","Nile",{"river":"Nile"},1,"The river that made Egypt possible. The yearly flood fed the grain fields of the valley and Delta.",["butzer"],
  facts=[("Egyptian population depended on the cultivable flood land.",A,["butzer"])])
o("jordan","river","Jordan",{"river":"Jordan"},2,"River running from the Sea of Galilee down to the Dead Sea; a natural boundary between the western hills and Transjordan.",["ne","finkelstein"])
o("euphrates","river","Euphrates",{"river":"Euphrates"},1,"Great river of Syria and Mesopotamia. In 1207 BC it roughly divided the Hittite sphere from Assyria.",["bryce","during"])
o("tigris","river","Tigris",{"river":"Tigris"},1,"River of the Assyrian heartland: Assur and Nineveh lie on it.",["during"])
o("orontes","river","Orontes",{"river":"Orontes"},2,"River of inland Syria flowing north. Kadesh lies on it. Drawn approximately on this map.",["bryce","ne"])
o("halys","river","Halys (Kızılırmak)",{"river":"Kızılırmak (Halys)"},2,"Longest river of Anatolia; it loops around the Hittite heartland and Hattusa.",["bryce"])
o("karkheh","river","Karkheh",{"river":"Karkheh"},3,"River of the Susa plain in Elam.",["potts"])
o("deadsea","lake","Dead Sea",{"lake":"Dead Sea"},2,"Salt lake at the lowest point on land, at the south end of the Jordan.",["ne"])
o("galilee","lake","Sea of Galilee",{"lake":"Sea of Galilee"},3,"Freshwater lake in the north, fed by the Jordan.",["ne"],alt="Lake Kinneret")
# ---------- Seas, regions, routes ----------
o("medsea","sea","Mediterranean Sea",{"at":[30.5,34.2]},1,"The sea linking Egypt, the Levant, Cyprus, Anatolia and Greece. Around 1200 BC, raiders and migrants called 'Sea Peoples' by modern scholars appear in Egyptian texts.",["cline"])
o("redsea","sea","Red Sea",{"at":[35.6,26.2]},2,"Sea between Egypt and Arabia.",["ne"])
o("gulf","sea","Persian Gulf",{"at":[50.6,27.6]},2,"Southern end of Mesopotamia; the 'Sealand' of Babylonian texts lay near its head.",["brinkman"])
o("aegean","sea","Aegean Sea",{"at":[25.0,38.6]},2,"Sea of the Mycenaean palaces and the islands.",["cline"])
o("cyprus","region","Cyprus (Alashiya)",{"at":[33.2,35.05]},2,"Copper-rich island, called Alashiya in Late Bronze Age letters to Egypt, Ugarit and Hatti.",["moran","cline"],
  facts=[("Identification of Alashiya with (part of) Cyprus is widely accepted.",A,["cline"])])
o("sinai","region","Sinai",{"at":[33.8,29.6]},2,"Desert peninsula between Egypt and Canaan. The main road ran along its north coast.",["morris"])
o("negev","region","Negev",{"at":[34.85,30.75]},3,"Dry south of Canaan; land of herders.",["finkelstein"])
o("hills","region","Central hill country",{"at":[35.22,31.98]},3,"Hills between Jezreel Valley and Beersheba. Around 1200 BC, many new small villages begin to appear here.",["finkelstein","fink2013","faust"],
  facts=[("13th century BC: c. 30 sites, c. 50 hectares built up.",A,["fink2013"]),("Late Iron I (c. 1000 BC): c. 250 sites, c. 220 hectares.",A,["fink2013"])],
  pop={"v":"13th century BC: about 10,000 (our arithmetic: 50 ha × 200 people/ha, Finkelstein's density). Late Iron I: c. 45,000","cert":D,"src":["fink2013"]})
o("jezreel","region","Jezreel Valley",{"at":[35.30,32.62]},3,"Fertile valley crossing the hills; Megiddo guards its western entrance.",["finkelstein"])
o("lebanon","region","Lebanon mountains",{"at":[35.95,34.05]},2,"Mountain range behind the coast; source of cedar wood.",["vdm"])
o("taurus","region","Taurus mountains",{"at":[33.6,37.35]},2,"Mountain wall of southern Anatolia between the Hittite land and Syria.",["bryce"])
o("zagros","region","Zagros mountains",{"at":[46.9,34.6]},2,"Mountains east of Mesopotamia, between Babylonia/Assyria and the Iranian plateau.",["potts"])
o("syriandesert","region","Syrian desert",{"at":[39.6,33.0]},2,"Steppe and desert between the Levant and the Euphrates.",["vdm"])
o("wayshorus","route","Ways of Horus",{"line":[[31.83,30.80],[32.33,30.92],[32.8,31.07],[33.5,31.12],[33.9,31.16],[34.25,31.30],[34.46,31.50]]},2,"Egypt's fortified military road along north Sinai to Gaza, with forts and wells. Shown in reliefs of Seti I at Karnak. Course drawn approximately.",["morris"],
  facts=[("Line on this map is approximate.",D,["morris"])])
o("coastroad","route","Coastal road north",{"line":[[34.46,31.50],[34.55,31.66],[34.75,31.95],[34.93,32.12],[35.05,32.45],[35.185,32.585],[35.50,32.85],[35.568,33.017],[35.85,33.25],[36.29,33.51]]},2,"The main road from Gaza through Megiddo and Hazor to Damascus. Often called 'Via Maris' today, but that Latin name is much later.",["morris","killebrew"],cert=D,
  facts=[("The name 'Via Maris' is medieval/modern, not from 1207 BC.",A,["killebrew"]),("Exact course is approximate.",D,["morris"])])
# ---------- Peoples ----------
o("israelp","people","Israel",{"zone":"israel"},1,"A people named Israel, the ancestors the Jewish people trace their name and heritage to. In 1207 BC it was a people, not a kingdom, and the Egyptians wrote its name with the sign for a people rather than a city.",["stele","hasel"],people="Israelites",
  facts=[("Named on the Merneptah Stele, c. 1208/1207 BC. This is the oldest known mention of the name outside the Bible.",A,["stele","hasel"]),
         ("Where exactly they lived and how they related to the new hill villages is still debated. Many scholars place them in the central hills.",D,["hasel","faust","fink2013"]),
         ("Worship: there is little direct evidence for 1207 BC. Later Israel worshipped Yahweh, and how early this began is debated.",D,["faust","soleb"]),
         ("In the Hebrew Bible, Israel is the name God gave to Jacob, and his twelve sons are the ancestors of the tribes of Israel (Genesis 32; 35).",T,["bible"])],
  pop={"v":"Unknown. The hill-country villages held perhaps c. 10,000–20,000 people around 1200 BC","cert":D,"src":["fink2013"]})
o("canaanites","people","Canaanites",{"at":[35.05,32.95]},2,"Name for the people of the city-states of Canaan, each with its own ruler under Egyptian overlordship.",["killebrew","moran"],people="Canaanites")
o("bullsite","site","Bull Site",{"at":[35.3236,32.4092]},3,"A small hilltop shrine of the early Iron Age in the northern hills, open to the sky. A bronze figurine of a bull was found there.",["mazar1982"])
o("shasu","people","Shasu",{"at":[35.65,30.45]},2,"Egyptian word for tent-dwelling herders, especially in Edom, the Negev and Transjordan.",["killebrew","soleb"],
  facts=[("A temple list at Soleb names a 'land of the Shasu, yhw'.",A,["soleb"]),("Whether yhw there is the god Yahweh is disputed.",D,["soleb"])])
# ---------- States (open when a coloured area is tapped) ----------
o("egypt","state","Egypt",{"zone":"egypt"},1,"Kingdom of the Nile under the pharaoh, the overlord of Canaan in 1207 BC.",["kuhrt","morris"],people="Egyptians; Canaanites in the vassal cities",
  pop={"v":"Egypt proper: c. 2.9 million (Butzer, for 1250 BC) to c. 2.9–4.5 million (O'Connor). Modern estimates","cert":D,"src":["butzer","oconnor"]},
  facts=[("Ruler: Merneptah, son of Ramesses II (reigned c. 1213–1203 BC; exact dates vary by a few years).",A,["kitchen4","kuhrt"]),("Held Canaan with garrisons at Gaza and Beth-Shean and the Ways of Horus road.",A,["morris"]),("Gods: Amun, Ra, Osiris and many more.",A,["kuhrt"])])
o("hatti","state","Hatti (Hittites)",{"zone":"hatti"},1,"Kingdom of the Hittites in central Anatolia, ruling north Syria through vassals. It collapsed soon after 1200 BC.",["bryce","cline"],people="Hittites, Luwians, Hurrians; Syrian vassals",
  pop={"v":"No reliable count","cert":D,"src":["bryce"]},
  facts=[("King around 1207 BC: Tudhaliya IV or his successors Arnuwanda III and Suppiluliuma II; exact reign dates are uncertain.",D,["bryce"]),("Asked Egypt for grain in a famine; Merneptah says he shipped grain 'to keep alive' Hatti.",A,["kitchen4","cline"])])
o("assyria","state","Assyria",{"zone":"assyria"},1,"Kingdom on the middle Tigris, expanding west and south in the 13th century BC.",["during","grayson"],people="Assyrians (Akkadian-speaking)",
  pop={"v":"No reliable count","cert":D,"src":["during"]},
  facts=[("Tukulti-Ninurta I (c. 1243–1207 BC) died around this time; his son Ashur-nadin-apli followed.",D,["grayson","chron"]),("Main god: Ashur.",A,["during"])])
o("babylon_s","state","Babylonia",{"zone":"babylon"},1,"Southern Mesopotamia under kings of the Kassite dynasty, recently humiliated by Assyria.",["brinkman","chron"],people="Babylonians under Kassite kings",
  pop={"v":"No reliable count","cert":D,"src":["brinkman"]},
  facts=[("Kassite kings ruled Babylonia for more than four centuries and adopted Babylonian language and gods.",A,["brinkman","vdm"]),("Chief god: Marduk of Babylon.",A,["vdm"])])
o("elam","state","Elam",{"zone":"elam"},1,"Kingdom of southwest Iran with two centres, Susa in the lowlands and Anshan in the highlands. Elamites spoke their own language; they were not Persians.",["potts"],people="Elamites",
  pop={"v":"No reliable count","cert":D,"src":["potts"]},
  facts=[("Main god at Susa: Inshushinak.",A,["potts"])])
o("mycenaeans","people","Mycenaeans",{"at":[22.2,37.2]},2,"Greek-speaking palace societies of the Aegean (Linear B script).",["cline"])
o("libyans","people","Libyans (Libu)",{"at":[25.6,30.9]},2,"Peoples west of Egypt. In Merneptah's year 5, the Libyan chief Meryey invaded Egypt with allies from the sea.",["kitchen4","cline"])
o("seapeoples","people","'Sea Peoples'",{"at":[28.5,33.0]},2,"Modern name for groups named in Egyptian texts: in Merneptah's year 5, Ekwesh, Teresh, Lukka, Sherden and Shekelesh fought with the Libyans.",["kitchen4","cline","yasur"],
  facts=[("Named in Merneptah's Great Karnak Inscription.",A,["kitchen4"]),("Where they came from and why they moved is disputed.",D,["cline","yasur"]),("Map position is symbolic only.",A,["cline"])])
o("arameans","people","Arameans",{"at":[40.6,35.3]},2,"Not yet named in 1207 BC. First clearly named c. 1112 BC by Tiglath-pileser I of Assyria. Shown as a reminder of who comes next.",["aram"],cert=D)

# ---------- added for the 1207 -> c. 1150 BC transition ----------
o("ashdod","city","Ashdod",{"at":[34.66,31.76]},3,"Coastal city. Canaanite in the Late Bronze Age; in the 12th century BC it became one of the main Philistine cities.",["killebrew","yasur"],people="Canaanites, later Philistines")
o("ekron","city","Ekron",{"at":[34.85,31.78]},3,"Tel Miqne. A small Canaanite town that grew into a large Philistine city in the 12th century BC.",["killebrew","yasur"],people="Canaanites, later Philistines",alt="Tel Miqne")
o("gath","city","Gath",{"at":[34.85,31.70]},3,"Tell es-Safi. Canaanite city, later one of the Philistine cities.",["killebrew"],people="Canaanites, later Philistines",alt="Tell es-Safi")
o("medinethabu","site","Medinet Habu",{"at":[32.60,25.72]},3,"Mortuary temple of Ramesses III in western Thebes. Its walls show his year 8 battles against the 'Sea Peoples' on land and at sea.",["mhabu","edgerton"],
  facts=[("The reliefs name the Peleset, Tjeker, Shekelesh, Denyen and Weshesh.",A,["edgerton"]),("Year 8 of Ramesses III is c. 1177 BC in the usual chronology; dates differ by a few years.",D,["cline"])])
o("philistines","people","Philistines",{"zone":"philistia"},2,"A people who settled on the southern coast of Canaan in the 12th century BC. Egyptian texts call them Peleset. Their pottery, cooking and weaving show Aegean links.",["killebrew","yasur","feldman"],
  people="Philistines (Egyptian Peleset)",
  facts=[("The Peleset are named among Ramesses III's enemies at Medinet Habu.",A,["edgerton"]),
         ("Aegean-style pottery appears at Ashdod, Ekron, Ashkelon and Gath.",A,["killebrew","yasur"]),
         ("Ancient DNA from Ashkelon shows newcomers with southern European ancestry in the early Iron Age, soon mixed with the local population.",A,["feldman"]),
         ("Whether they settled around 1175 BC or around 1135 BC is disputed.",D,["fink1995","yasur"]),
         ("The Hebrew Bible remembers the Philistines as coming from Caphtor (Amos 9:7; Jeremiah 47:4).",T,["bible"])])

# ---------- c. 1000 to c. 930 BC (Chapter 3). since=-1000: the earlier maps stay as they were ----------
# coordinates checked 28 Oct 2026 (Wikipedia / Wikidata, see comments)
o('gibeon','site','Gibeon',{'at': [35.186, 31.848]},3,'Hill town north-west of Jerusalem. In tradition, where Solomon dreamed and asked for wisdom (1 Kings 3).',['bible'],cert=A,alt='el-Jib',since=-1000)  # Wikipedia "Gibeon (ancient city)": 31.8475 N 35.1864 E (checked 28 Oct 2026)
o('motza','site','Tel Motza',{'at': [35.164, 31.794]},3,'Site 7 km north-west of ancient Jerusalem with an Iron IIA temple (late 10th–early 9th century BC).',['kisilevitz2015'],cert=A,alt='Mozah',since=-1000)  # Wikidata Q16056713 "Tel Motza temple": 31.7945 N 35.1638 E (checked 28 Oct 2026)
o('aindara','site','Ain Dara',{'at': [36.852, 36.459]},3,"Temple in north Syria with a three-part plan and giant carved footprints. Scholars compare that plan with the temple described in 1 Kings 6. Badly damaged in 2018.",['monson2000'],cert=A,since=-1000,  # Wikipedia "Ain Dara (archaeological site)": 36.4594 N 36.8521 E (checked 28 Oct 2026)
  facts=[("The temple has a three-part plan and giant carved footprints.",A,['monson2000']),("Scholars compare that plan with the temple described in 1 Kings 6.",D,['monson2000'])])
o('rabbah','city','Rabbah',{'at': [35.934, 31.955]},3,'Capital of Ammon, on the citadel hill of modern Amman.',['bible'],cert=A,alt='Rabbath-Ammon, Amman citadel',since=-1000)  # Wikidata Q3157009 "Amman Citadel": 31.9547 N 35.9343 E (checked 28 Oct 2026)
o('dibon','city','Dibon',{'at': [35.786, 31.499]},3,'Moabite town; the Mesha stele (9th century BC) was found here in 1868.',['bible'],cert=A,alt='Dhiban',since=-1000)  # Wikipedia "Dhiban, Jordan": 31.4989 N 35.7856 E (modern town beside the tell; checked 28 Oct 2026)
o('bozrah','city','Bozrah',{'at': [35.607, 30.739]},3,'Later capital of Edom, on the plateau above Faynan.',['benyosef2019'],cert=A,alt='Buseirah',since=-1000)  # Wikipedia "Busaira, Jordan": 30.7389 N 35.6072 E (checked 28 Oct 2026)
o('nahas','site','Khirbet en-Nahas',{'at': [35.436, 30.681]},3,'Huge copper-smelting site in Faynan, busiest c. 11th–9th centuries BC.',['levy2014', 'benyosef2019'],cert=A,alt='Faynan',since=-1000)  # Wikipedia "Khirbet en-Nahas": 30.6806 N 35.4361 E (checked 28 Oct 2026)
o('eziongeber','site','Ezion-geber (Tell el-Kheleifeh?)',{'at': [34.98, 29.547]},3,'Port at the head of the Gulf of Aqaba in tradition. The identification with Tell el-Kheleifeh is disputed, and no 10th-century remains are clear.',['bible'],cert=D,alt='Tell el-Kheleifeh',since=-1000)  # Wikipedia "Tell el-Kheleifeh": 29.5472 N 34.9803 E (checked 28 Oct 2026); the identification itself is disputed
o('tanis','city','Tanis',{'at': [31.88, 30.977]},2,"Capital of Egypt's 21st Dynasty in the north-east Delta; royal tombs with silver coffins.",['kitchen1996'],cert=A,alt='San el-Hagar',since=-1000)  # Wikipedia "Tanis": 30.9769 N 31.8800 E (checked 28 Oct 2026)
o('bethel','site','Bethel',{'at': [35.238, 31.928]},3,"Hill town north of Jerusalem. In tradition, one of Jeroboam's two royal shrines (1 Kings 12).",['bible'],cert=A,alt='Beitin',since=-1000)  # Wikipedia "Beitin": 31.9283 N 35.2383 E (village on ancient Bethel; Wikipedia "Bethel" gives 31.9226 N 35.245 E; checked 28 Oct 2026)
o('zobah','region','Aram-Zobah',{'at': [36.1, 33.9]},2,'Aramean kingdom of Hadadezer in tradition, probably in the Beqaa valley of Lebanon. Its extent and exact place are uncertain.',['bible', 'aram'],cert=D,since=-1000)  # approximate, Beqaa valley
o('sheba','city','Sheba (Marib)',{'at': [45.326, 15.463]},1,'Capital of the kingdom of Saba in Yemen. Its inscriptions begin in later centuries.',['simpson2002'],cert=A,alt='Saba',since=-1000)  # Wikidata Q335478 "Marib": 15.4625 N 45.3258 E (modern town; the ancient city lies just beside it; checked 28 Oct 2026). South of the map's default view (lat 24–44): optional, not highlighted in narration.
o('ammon','people','Ammon',{'zone': 'ammon'},2,'People east of the Jordan around Rabbah. A kingdom by the 9th century BC; how organised around 1000 BC is uncertain.',['bible', 'mazar2010'],cert=D)  # zone, dashed
o('moab','people','Moab',{'zone': 'moab'},2,"People on the plateau east of the Dead Sea. Ruth came from Moab in tradition; King Mesha's stele (9th century BC) is Moab's own voice.",['bible', 'mazar2010'],cert=D)  # zone, dashed
o('edom','people','Edom',{'zone': 'edom'},2,'People south-east of the Dead Sea and in the Arabah. Copper production at Faynan suggests strong organisation already in the 10th century BC; whether it was a kingdom is debated.',['benyosef2019', 'levy2014'],cert=D)  # zone, dashed
o('judah','people','Judah',{'zone': 'judah'},1,'Southern kingdom, ruled from Jerusalem by the House of David. Shown from the split (c. 930 BC).',['biran1995', 'mazar2010'],cert=A)  # zone: southern part of the existing 'israel' hill-country zone
# ---------- c. 930 to 841 BC (Chapter 4). since=-930: the earlier maps stay as they were ----------
o('israelk','people','Israel (northern kingdom)',{'zone': 'israel'},1,"The northern kingdom after the split (c. 930 BC), larger and richer than Judah. Capitals Shechem, Tirzah and, from Omri, Samaria. Assyrian texts call it the House of Omri.",['fink2013','grayson1996'],cert=A,
  facts=[("Ahab 'the Israelite' at Qarqar, 853 BC, on the Kurkh Monolith.",A,['grayson1996']),("Named 'Israel' by Mesha of Moab, c. 840 BC.",A,['dearman1989']),("Its kings from Jeroboam to Jehu: 1 Kings 12 to 2 Kings 10.",T,['bible'])])  # zone: northern part of the hill country, as drawn at the end of Chapter 3
o('samaria','city','Samaria',{'at': [35.195, 32.276]},2,"Capital of the kingdom of Israel, founded by Omri on a hill bought from Shemer (1 Kings 16:24). A royal compound of fine cut stone on the summit.",['franklin2004','fink2000','bible'],cert=A,alt='Shomron, Sebastia',since=-930,
  facts=[("First palace (Building Period I) dated to the Omride kings.",D,['franklin2004','fink2000']),("Carved ivory furniture inlays in Phoenician style were found here.",A,['crowfoot1938']),("Omri bought the hill for two talents of silver.",T,['bible']),("Inscriptions at Kuntillet Ajrud name 'Yahweh of Samaria'.",A,['meshel2012'])])  # Wikipedia "Samaria (ancient city)": 32.2764 N 35.1950 E (checked 30 Oct 2026)
o('tirzah','city','Tirzah',{'at': [35.338, 32.287]},3,"Early capital of the northern kingdom, before Samaria. Usually identified with Tell el-Far'ah (North), near the head of Wadi Far'ah.",['bible'],cert=A,alt="Tell el-Far'ah (North)",since=-930,
  facts=[("Zimri ruled here for seven days and burned the palace around himself.",T,['bible'])])  # Wikipedia "Tell el-Far'ah (North)": 32.2874 N 35.3378 E (checked 30 Oct 2026)
o('jezreelcity','site','Jezreel',{'at': [35.328, 32.558]},3,"Royal town of the Omride kings above the Jezreel Valley. A large enclosure with a casemate wall, towers and a moat, built in the 9th century BC and destroyed soon after.",['ussishkin1997','fink2000'],cert=A,alt='Tel Jezreel',since=-930,
  facts=[("Excavated by D. Ussishkin and J. Woodhead, 1990–1996.",A,['ussishkin1997']),("Naboth's vineyard; Jehu kills Joram and Jezebel here.",T,['bible'])])  # Wikipedia "Tel Jezreel": 32.5579 N 35.3279 E (checked 30 Oct 2026)
o('ramah','site','Ramah',{'at': [35.232, 31.85]},3,"Town of Benjamin on the road north of Jerusalem. In the Bible, Baasha of Israel fortified it against Judah (1 Kings 15:17).",['bible'],cert=A,alt='er-Ram',since=-930)  # Wikipedia "Ramah in Benjamin": 31.8500 N 35.2317 E (checked 30 Oct 2026)
o('carmel','region','Mount Carmel',{'at': [35.05, 32.733]},2,"Mountain ridge above the coast, by modern Haifa. In the Bible, where Elijah challenged the prophets of Baal (1 Kings 18).",['bible'],cert=T,since=-930,
  facts=[("'The Lord, He is God' (1 Kings 18:39) is said seven times at the end of Yom Kippur.",A,['neilah623'])])  # Wikipedia "Mount Carmel": 32°44' N 35°03' E (checked 30 Oct 2026)
o('zarephath','city','Zarephath',{'at': [35.296, 33.458]},3,"Phoenician coastal town between Tyre and Sidon. In the Bible, where a widow fed Elijah in the drought (1 Kings 17:9–16).",['bible'],cert=A,alt='Sarepta, Sarafand',since=-930)  # Wikipedia "Sarepta": 33°27'27" N 35°17'45" E (checked 30 Oct 2026)
o('ajrud','site','Kuntillet Ajrud',{'at': [34.428, 30.186]},3,"Way station in north-east Sinai, c. 800 BC, with inscriptions and drawings on large jars and plaster: blessings by 'Yahweh of Samaria and his Asherah' and 'Yahweh of Teman and his Asherah'.",['meshel2012'],cert=A,alt='Horvat Teman',since=-930,
  facts=[("What 'his Asherah' means, a goddess or a cult symbol, is debated.",D,['meshel2012','smith2002'])])  # Wikipedia "Kuntillet Ajrud": 30.1861 N 34.4281 E (checked 30 Oct 2026)
o('ramothgilead','city','Ramoth-gilead',{'at': [36.017, 32.5]},3,"Israelite town in Gilead, east of the Jordan, fought over with Aram. In the Bible, where Ahab fell in battle (1 Kings 22). Its exact site is disputed.",['bible'],cert=D,alt='Tell er-Rumeith?',since=-930)  # Wikipedia "Ramoth-Gilead": 32.5000 N 36.0167 E (checked 30 Oct 2026); identification disputed
o('qarqar','site','Qarqar',{'at': [36.33, 35.743]},2,"Town on the Orontes, where Shalmaneser III fought a coalition of twelve kings in 853 BC. Identified with Tell Qarqur.",['grayson1996','yamada2000'],cert=A,alt='Tell Qarqur',since=-930,
  facts=[("Ahab the Israelite brought 2,000 chariots and 10,000 troops, by the Assyrian count.",A,['grayson1996']),("The chariot number may be a scribal error.",D,['naaman1976']),("Gindibu the Arab brought 1,000 camels: the earliest mention of Arabs.",A,['grayson1996','ephal1982']),("Shalmaneser claims victory but fought the same alliance again in 849, 848 and 845 BC.",D,['yamada2000'])])  # Wikipedia "Tell Qarqur": 35.7431 N 36.3303 E (checked 30 Oct 2026)
o('hamath','city','Hamath',{'at': [36.75, 35.135]},2,"Capital of a kingdom on the Orontes in central Syria. Its king Irhuleni co-led the coalition at Qarqar.",['grayson1996'],cert=A,alt='Hama',since=-930,
  facts=[("Irhuleni the Hamathite: 700 chariots, 700 cavalry and 10,000 troops at Qarqar.",A,['grayson1996'])])  # Wikipedia "Hama": 35.1350 N 36.7500 E (checked 30 Oct 2026)
o('kurkh','site','Kurkh',{'at': [40.54, 37.825]},3,"Site on the upper Tigris where the Kurkh Monolith of Shalmaneser III was found in 1861. It tells of Qarqar and names Ahab.",['bmkurkh','grayson1996'],cert=A,alt='Üçtepe',since=-930,
  facts=[("Now in the British Museum (118884).",A,['bmkurkh']),("Carved in haste, with many scribal errors.",A,['grayson1996'])])  # Wikipedia "Üçtepe": 37.8250 N 40.5400 E (checked 30 Oct 2026)
o('kalhu','city','Kalhu (Nimrud)',{'at': [43.329, 36.098]},2,"Royal city of Assyria on the Tigris under Ashurnasirpal II and Shalmaneser III. The Black Obelisk, with the tribute of Jehu, was found here in 1846.",['bmblackobelisk','grayson1996'],cert=A,alt='Calah, Nimrud',since=-930,
  facts=[("Black Obelisk: 'tribute of Jehu of the house of Omri', 841 BC.",A,['grayson1996','bmblackobelisk'])])  # Wikipedia "Nimrud": 36.0981 N 43.3289 E (checked 30 Oct 2026)
o('ataroth','site','Ataroth',{'at': [35.665, 31.574]},3,"Town in Moab where, says Mesha, the men of Gad had lived from of old and the king of Israel had built for them. Usually identified with Khirbat Ataruz.",['dearman1989'],cert=A,alt='Khirbat Ataruz',since=-930)  # Wikipedia "Ataruz": 31.5744 N 35.6648 E (checked 30 Oct 2026)
o('nebo','site','Nebo',{'at': [35.725, 31.767]},3,"Town and mountain above the Dead Sea. Mesha took it from Israel and carried off 'the vessels of Yahweh'. In tradition, Moses saw the Promised Land from Mount Nebo.",['dearman1989','bible'],cert=A,since=-930,
  facts=[("Mesha: 'Go, take Nebo from Israel'.",A,['dearman1989']),("Moses dies on Mount Nebo (Deuteronomy 34).",T,['bible'])])  # Wikipedia "Mount Nebo": 31.7667 N 35.7250 E (checked 30 Oct 2026); the town's exact site is uncertain
o('medeba','city','Medeba',{'at': [35.80, 31.717]},3,"Town on the Moabite plateau. Mesha says Omri held it 'his days and half the days of his son, forty years'.",['dearman1989'],cert=A,alt='Madaba',since=-930)  # Wikipedia "Madaba": 31.7167 N 35.8000 E (checked 30 Oct 2026)
o('aramdamascus','state','Aram-Damascus',{'zone': 'aram'},2,"Aramean kingdom ruled from Damascus. Under Hazael (c. 842–800 BC) it pressed hard on Israel. Its borders are uncertain.",['grayson1996','biran1995','aram'],cert=D,
  facts=[("Shalmaneser III: 'Hazael, son of a nobody, took the throne'.",A,['grayson1996']),("The Tel Dan stele, very likely Hazael's, claims the deaths of the kings of Israel and of the House of David.",D,['biran1995','schniedewind1996']),("Hazael takes Gilead (2 Kings 10:32–33).",T,['bible'])])  # zone, dashed (border step in the Play)
# ---------- c. 841 to 720 BC (Chapter 5). since=-722: the earlier maps stay as they were ----------
o('tekoa','site','Tekoa',{'at': [35.22, 31.633]},3,"Village on the edge of the Judean desert, south of Bethlehem. In the Bible, the home of the prophet Amos, 'among the herdsmen of Tekoa' (Amos 1:1).",['bible'],cert=A,alt='Khirbet Tequ',since=-722)  # Wikipedia "Tekoa (ancient)": Khirbet Tequ' c. 31.63 N 35.22 E (approximate)
o('rimah','site','Tell al-Rimah',{'at': [42.449, 36.257]},3,"Ancient mound west of Mosul. A stele of Adad-nirari III found here in 1967 lists 'Joash the Samarian' among the kings who paid him tribute.",['page1968','grayson1996'],cert=A,since=-722,
  facts=[("Joash of Israel paid tribute, c. 796 BC.",A,['page1968','grayson1996']),("Israel is called after its capital here, not 'House of Omri'.",A,['page1968'])])  # Wikipedia "Tell al-Rimah": 36.2567 N 42.4492 E (checked 31 Oct 2026)
o('gozan','city','Gozan',{'at': [40.04, 36.827]},3,"Aramean city on the Khabur (Habor) river, an Assyrian provincial capital. In the Bible, one of the places where Israel was exiled (2 Kings 17:6).",['younger1998','becking1992','bible'],cert=A,alt='Guzana, Tell Halaf',since=-722,
  facts=[("Documents from here name people with Yahwistic names after 720 BC.",A,['becking1992','younger1998']),("'On the Habor, the river of Gozan' (2 Kings 17:6).",T,['bible'])])  # Wikipedia "Tell Halaf": 36.827 N 40.040 E (known value; API returned none)
o('media','region','Media',{'at': [48.5, 34.8]},2,"Mountain land of the Medes in western Iran, around Ecbatana (Hamadan). Assyria made part of it into provinces under Sargon II.",['frame2021'],cert=A,since=None,
  facts=[("'The cities of the Medes': one of the places of Israel's exile (2 Kings 17:6).",T,['bible'])])  # label point near Ecbatana/Hamadan, 34.80 N 48.52 E (approximate)
o('dursharrukin','city','Dur-Sharrukin (Khorsabad)',{'at': [43.229, 36.509]},3,"New royal city built by Sargon II north-east of Nineveh. On the walls of its palace he claims the conquest of Samaria.",['fuchs1994','frame2021'],cert=A,alt='Khorsabad',since=-722,
  facts=[("Sargon: 'I besieged and conquered Samaria, I carried off 27,290 people'.",A,['fuchs1994','frame2021'])])  # Wikipedia "Dur-Sharrukin": 36.5092 N 43.2289 E (checked 31 Oct 2026)
o('cuthah','city','Cuthah',{'at': [44.613, 32.76]},3,"Babylonian city of the god Nergal. In the Bible, one of the cities whose people were settled in Samaria (2 Kings 17:24, 30).",['bible','pummer2016'],cert=A,alt='Kutha, Tell Ibrahim',since=-722,
  facts=[("Rabbinic writings call the Samaritans 'Kutim' after it.",A,['pummer2016'])])  # Wikipedia "Kutha": 32.7600 N 44.6133 E (checked 31 Oct 2026)
o('gerizim','region','Mount Gerizim',{'at': [35.273, 32.201]},3,"Mountain above Shechem (Nablus). The holy mountain of the Samaritans, whose small community still lives on and near it.",['pummer2016'],cert=A,since=-722,
  facts=[("Samaritans see themselves as descendants of Israelites who were never exiled.",A,['pummer2016']),("Later Jewish tradition saw them as foreign settlers (2 Kings 17:24–41).",T,['bible'])])  # Wikipedia "Mount Gerizim": 32.2011 N 35.2731 E (checked 31 Oct 2026)

# ---------- c. 720 to 701 BC (Chapter 6: Hezekiah and Sennacherib). since=-701: the earlier maps stay as they were ----------
o('azekah','site','Azekah',{'at': [34.936, 31.700]},3,"Fortress of Judah on a high hill above the Elah valley. A broken Assyrian tablet tells how Sennacherib's army took it with ramps and battering rams.",['naaman1974'],cert=A,alt='Tel Azekah',since=-701,
  facts=[("The 'Azekah inscription' joins two fragments into one report of the campaign of 701 BC.",A,['naaman1974'])])  # Wikipedia "Tel Azekah": 31.700 N 34.936 E (approximate)
o('beersheba','city','Beersheba',{'at': [34.840, 31.245]},3,"Small walled town of Judah in the Negev, today Tel Sheva. Stones of a large horned altar were found reused in the wall of a storehouse.",['aharoni1974','herzog2010'],cert=A,alt="Tel Be'er Sheva",since=-701,
  facts=[("The altar was taken apart in the late 8th century BC.",A,['aharoni1974','herzog2010']),("Whether this was part of Hezekiah's reform is debated.",D,['herzog2010','naaman1995']),("'From Dan to Beersheba': the Bible's phrase for the whole land (e.g. 1 Samuel 3:20).",T,['bible'])])  # Wikipedia "Tel Be'er Sheva": 31.2448 N 34.8403 E (checked 10 Nov 2026)
o('siloamtunnel','site','Siloam tunnel',{'at': [35.2357, 31.7718]},3,"Tunnel about 533 metres long, cut through the rock under the City of David, carrying the water of the Gihon spring to the Pool of Siloam inside the walls. An inscription found in it in 1880 tells how two teams met in the middle.",['frumkin2003','siloam'],cert=A,alt="Hezekiah's tunnel",since=-701,
  facts=[("Radiometric dates point to about 700 BC.",A,['frumkin2003']),("An earlier start, in the late 9th or early 8th century BC, has been argued.",D,['reich2011']),("'He made the pool and the conduit, and brought water into the city' (2 Kings 20:20).",T,['bible'])])  # Wikipedia "Siloam tunnel": 31.7724 N 35.2357 E (checked 10 Nov 2026), dot set a little south, between spring and pool

later('jerusalem', -701, "Capital of the kingdom of Judah under Hezekiah. In the late 8th century BC it spread from the old City of David onto the western hill and was surrounded by a new wall. In 701 BC Sennacherib shut Hezekiah up here 'like a bird in a cage', but did not take the city.",
  ['broshi1992','avigad1983','grayson2012'], people="Judahites",
  facts=[("A wall about 7 m thick, the 'Broad Wall', was built over demolished houses on the western hill.",A,['avigad1983']),("Sennacherib: 'like a bird in a cage'; he does not claim to have taken it.",A,['grayson2012']),("A seal impression of 'Hezekiah [son of] Ahaz, king of Judah' was found on the Ophel.",A,['mazar2015'])])
later('lachish', -701, "Judah's second city in the late 8th century BC, a great walled town guarding the road from the coast into the hills. Sennacherib besieged and took it in 701 BC, and had the siege carved on the walls of his palace at Nineveh.",
  ['ussishkin2004','barnett1998'], people="Judahites",
  facts=[("The Assyrian siege ramp at the south-west corner is the oldest known.",A,['ussishkin2004','garfinkel2021']),("Level III ended in fire in 701 BC.",A,['ussishkin2004']),("Sennacherib was at Lachish when he sent his officers to Jerusalem (2 Kings 18:14, 17).",T,['bible'])])
later('nineveh', -701, "Sennacherib made Nineveh the capital of Assyria and built his 'Palace without Rival' there. One of its rooms was lined with carved panels showing the siege of Lachish.",
  ['grayson2012','barnett1998'], people="Assyrians",
  facts=[("Hezekiah's tribute was sent after Sennacherib to Nineveh.",A,['grayson2012']),("The Lachish reliefs, dug up by Layard, are now in the British Museum.",A,['bmlachish'])])
later('ekron', -701, "Large Philistine city on the edge of the coastal plain. In 704–701 BC its nobles handed their pro-Assyrian king, Padi, to Hezekiah; Sennacherib took the city and put Padi back on the throne.",
  ['grayson2012'], people="Philistines",
  facts=[("Sennacherib gave Padi part of Judah's land.",A,['grayson2012'])])
later('ashdod', -701, "Philistine city on the coast. In 712–711 BC its king Yamani rebelled against Sargon II and fled to Kush; in 701 BC its king Mitinti brought tribute to Sennacherib and was given part of Judah's land.",
  ['frame2021','frame1999','grayson2012'], people="Philistines",
  facts=[("Shebitku of Kush sent Yamani back to Assyria in chains.",A,['frame1999']),("Isaiah walks barefoot as a sign against trusting Egypt and Kush (Isaiah 20).",T,['bible'])])

# ---------- 586 BC (Chapter 7) ----------
o("ketefhinnom","site","Ketef Hinnom",{"at":[35.226,31.768]},3,"A family tomb just outside Jerusalem, on the slope west of the Hinnom Valley. In 1979 two tiny silver scrolls were found here, rolled up as amulets, with the priestly blessing scratched into the silver.",["barkay2004"],people="Judahites",since=-586,
  facts=[("The scrolls are the oldest known text of the blessing in Numbers 6:24–26.",A,["barkay2004"]),("The tomb belongs to the late 7th or early 6th century BC.",A,["barkay2004"])])
o("arad","city","Arad",{"at":[35.146,31.281]},3,"A Judahite fortress in the south, today Tel Arad. Inside it stood a small temple with a courtyard, a hall and a holy of holies, later carefully taken apart and buried.",["herzog2010"],people="Judahites",since=-586,
  facts=[("The shrine was dismantled and buried, not burnt.",A,["herzog2010"]),("Some link the burial with Josiah's reform; others date it earlier, to Hezekiah's time.",D,["herzog2010","naaman1991"])])
o("mizpah","city","Mizpah",{"at":[35.217,31.885]},2,"A town of Benjamin north of Jerusalem, today Tell en-Nasbeh. The Bible says the Babylonians made it the seat of Gedaliah, the governor they appointed after Jerusalem fell.",["bible","lipschits2005"],people="Judahites",since=-586,
  facts=[("Gedaliah son of Ahikam sat at Mizpah (2 Kings 25:22–24).",T,["bible"]),("The site flourishes in the Babylonian period, which fits a centre of government there.",A,["lipschits2005"])])
o("riblah","city","Riblah",{"at":[36.52,34.43]},3,"A town on the Orontes, in the land of Hamath, used as a headquarters by Pharaoh Neco and then by Nebuchadnezzar. The Bible says Zedekiah was judged here after the fall of Jerusalem.",["bible","wiseman1956"],cert=T,people=None,since=-586,
  facts=[("Zedekiah was brought to the king of Babylon at Riblah; his sons were killed and he was blinded (2 Kings 25:6–7).",T,["bible"])])
o("alyahudu","site","Al-Yahudu",{"at":[45.15,32.15]},3,"A town in the Babylonian countryside whose name means 'the city of Judah'. Cuneiform tablets name Judean families living here in the 6th and 5th centuries BC, farming and paying taxes a generation after the exile.",["pearce2014","alstola2020"],people="Judean exiles",since=-586,cert=A,
  facts=[("The tablets belong to a larger archive of Judean and West Semitic families in rural Babylonia.",A,["pearce2014","alstola2020"]),("The exact site of the town is not known; the dot is placed in the alluvial countryside near Nippur.",D,["pearce2014"])])

later('jerusalem', -586, "Capital of Judah until the Babylonian conquest. In 597 BC the Babylonian Chronicle records that Nebuchadnezzar took the city and seized its king. In 586 or 587 BC the city was taken again and burnt. Archaeologists have found the fire in the City of David and on the western hill. The Bible says the Temple was burned then; no stone of the Temple itself has been identified.",
  ['wiseman1956','shiloh1984','lipschits2005','bible'], people="Judahites; then a remnant in the land and exiles in Babylonia",
  facts=[("The Chronicle: capture of 'the city of Judah' and its king, 2 Adar, year 7 (16 March 597 BC).",A,['wiseman1956']),("Burnt rooms, ash and Babylonian-type arrowheads in the City of David.",A,['shiloh1984','lipschits2005']),("The burning of the Temple: 2 Kings 25:9. No identified Temple remains of the fire.",T,['bible'])])
later('lachish', -586, "Rebuilt after Sennacherib's siege of 701 BC, Lachish was Judah's strong town in the lowlands when Babylon came. Letters written in ink on pottery were found in its gate, including one that watches for the fire signals of Lachish because Azekah can no longer be seen. Level II ended in a great fire, in the same campaign that destroyed Jerusalem.",
  ['torczyner1938','ahituv2008','ussishkin2004'], people="Judahites",
  facts=[("The Lachish letters are from the last days of Level II.",A,['torczyner1938','ahituv2008','ussishkin2004']),("Letter IV: 'we cannot see Azekah'.",A,['torczyner1938','ahituv2008']),("Level II was destroyed by fire, dated to the Babylonian campaign of 586/587 BC.",A,['ussishkin2004'])])
later('babylon', -586, "Capital of the Neo-Babylonian empire under Nabopolassar and his son Nebuchadnezzar II. From here the campaigns of 605, 597 and 586 BC were launched. Clay tablets from the city list rations of oil for 'Yaukin, king of the land of Judah' and his sons, years after Jerusalem had fallen.",
  ['wiseman1956','weidner1939','alstola2020'], people="Babylonians; Judean exiles",
  facts=[("The Nebuchadnezzar Chronicle records Carchemish, Ashkelon and the 597 capture of Jerusalem.",A,['wiseman1956']),("The Jehoiachin ration tablets name Ya'u-kīnu, king of Judah.",A,['weidner1939','alstola2020'])])
later('nineveh', -586, "The great capital Sennacherib had built. In 612 BC it was taken and burned by the Babylonians and the Medes, an event recorded in a Babylonian chronicle. The last Assyrian resistance then moved west, to the Euphrates.",
  ['wiseman1956','grayson1975'], people="Assyrians (until 612 BC)",
  facts=[("Nineveh fell in 612 BC to the Babylonians and the Medes.",A,['wiseman1956','grayson1975'])])
later('megiddo', -586, "The fortress at the pass from the coast into the Jezreel Valley, on the road north. The Bible says King Josiah of Judah was killed here in 609 BC, going out to meet Pharaoh Neco as Neco marched north to help the last Assyrians. Neco's campaign is known from Egyptian and Greek writers; Josiah's death is told only in the Bible.",
  ['bible','herodotusneco','kitchen1996'], people=None,
  facts=[("Josiah's death at Megiddo: 2 Kings 23:29.",T,['bible']),("Neco's march north is mentioned by Herodotus and in Egyptian evidence.",A,['herodotusneco','kitchen1996'])])
later('ashkelon', -586, "Philistine port on the coast. A Babylonian chronicle and the excavations of Lawrence Stager show that it was taken and burned by Nebuchadnezzar in Kislev 604 BC, the year after Carchemish.",
  ['wiseman1956','stager1996'], people="Philistines",
  facts=[("The chronicle records a campaign to the Hatti-country in year 1; Ashkelon's destruction is dated to Kislev 604 BC.",A,['wiseman1956','stager1996'])])

# ---------- 538 BC (Chapter 8): Persia, return, Second Temple ----------
o("persia","state","Persia (Parsa)",{"zone":"persia"},1,"The highland homeland of the Persians in south-western Iran (modern Fars), centred on Anshan and Pasargadae. From here Cyrus II united the Medes and Persians and founded the Achaemenid Empire.",["briant2002","kuhrt2007","iranica_cyrus"],people="Persians; Elamites",facts=[("Cyrus's royal cylinder calls him 'King of Anshan', linking his dynasty to the old highland realm in Fars.",A,["cylinder","potts"]),("Old Persian 'Parsa' gives us the name Persia and the modern Iranian province of Fars.",A,["briant2002","iranica_cyrus"])])
o("lydia","state","Lydia",{"zone":"lydia"},2,"Rich kingdom of western Anatolia centred on Sardis, famous in Greek memory for King Croesus and early electrum and gold coinage. Conquered by Cyrus around 547–546 BC.",["briant2002","kuhrt2007","herodotus"],people="Lydians; Ionian Greeks on the coast",facts=[("Herodotus tells how Croesus crossed the Halys River and lost Sardis to Cyrus.",T,["herodotus"]),("The Nabonidus Chronicle records a campaign west of the Tigris in 547 BC, though the country's name is partly broken on the tablet.",D,["abc7","briant2002"])])
o("pasargadae","city","Pasargadae",{"at":[53.17,30.20]},2,"The royal residence of Cyrus in the Persian highlands, in Fars, with his tomb and palaces in a garden setting. It is the first great seat of the Achaemenid kings, before Darius founded Persepolis.",["briant2002","kuhrt2007"],people="Persians",since=-550,cert=A,
  facts=[("Pasargadae was Cyrus's royal residence in Fars; his tomb stands there.",A,["briant2002","kuhrt2007"])])
o("ecbatana","city","Ecbatana",{"at":[48.68,34.80]},2,"Capital of the Medes, later a summer residence of the Persian kings, at today's Hamadan in the Zagros. The book of Ezra says a scroll of Cyrus's decree was found here in the reign of Darius; that find is told only in Ezra.",["briant2002","bible"],people="Medes, then Persians",since=None,cert=A,
  facts=[("Ecbatana was the Median capital, later a Persian royal residence.",A,["briant2002"]),("Ezra 6 says a scroll of Cyrus's decree was found here.",T,["bible"])])
o("persepolis","city","Persepolis",{"at":[52.89,29.93]},2,"A new ceremonial capital founded by Darius I in Fars, with great palaces and reliefs of subject peoples bringing gifts. Yehud was a small corner of this empire.",["briant2002","kuhrt2007"],people="Persians",since=-550,cert=A)
o("opis","city","Opis",{"at":[44.70,33.20]},3,"A town on the Tigris north of Babylon. The Nabonidus Chronicle says Cyrus fought the army of Akkad here in 539 BC, and that the people of Akkad retreated, shortly before Babylon itself was entered.",["abc7","briant2002"],people=None,since=-550,cert=A)
o("sippar","city","Sippar",{"at":[44.25,33.06]},3,"An ancient cult city of the sun god Shamash, on the Euphrates north of Babylon. The Nabonidus Chronicle says it was taken by Cyrus without a battle, just before the entry into Babylon in 539 BC.",["abc7"],people=None,since=-550,cert=A)
o("sardis","city","Sardis",{"at":[28.04,38.49]},2,"Capital of Lydia in western Anatolia. Greek tradition, told by Herodotus, says Cyrus took it and captured King Croesus, bringing the Aegean seaboard into the Persian empire.",["herodotuscyrus","briant2002"],people="Lydians",since=-550,cert=T,
  facts=[("Herodotus tells of Cyrus's capture of Croesus and Sardis.",T,["herodotuscyrus"]),("Lydia became part of the Persian empire.",A,["briant2002"])])
o("teima","city","Teima",{"at":[38.61,27.63]},3,"An oasis in north-western Arabia. The Nabonidus Chronicle says that Nabonidus, the last king of Babylon, spent years here, and that the New Year festival in Babylon was not held.",["abc7","kuhrt2007"],people=None,since=-538,cert=A)
o("behistun","site","Behistun",{"at":[47.44,34.39]},2,"A cliff in the Zagros, above the road from Babylon to Ecbatana. Darius I had a great inscription cut here in Old Persian, Elamite and Babylonian, telling how he took the throne and put down revolts.",["behistun","kuhrt2007"],people=None,since=-538,cert=A)
later('babylon', -538, "The great city on the Euphrates, taken by Cyrus of Persia in 539 BC, according to the Nabonidus Chronicle, without a battle. The Cyrus Cylinder, found here, presents Cyrus as a king chosen by Marduk who sent captive people home and restored temples. Judean families went on living in the countryside around it.",
  ['abc7','cylinder','pearce2014'], people="Babylonians, under Persia; Judean exiles",
  facts=[("Babylon was entered in Tashritu 539 BC without a battle, according to the Nabonidus Chronicle.",A,['abc7']),("The Cyrus Cylinder was found here.",A,['cylinder','finkel2013'])])
later('jerusalem', -538, "The reduced city to which some Judean families returned under Persian rule. The Bible says an altar was built, and later, in the sixth year of Darius (usually 516 BC), a Second Temple was dedicated. No certain stone of that first Second Temple has been identified. The city was the centre of a small Persian province called Yehud.",
  ['bible','stern2001','lipschits2005'], people="Judeans, in the province of Yehud",
  facts=[("Jerusalem in the early Persian period was a much reduced city.",A,['lipschits2005','stern2001']),("The dedication of a Second Temple in the sixth year of Darius: Ezra 6.",T,['bible']),("No certain remains of that first phase of the Temple have been identified.",A,['stern2001','lipschits2005'])])
later('alyahudu', -538, "A town in the Babylonian countryside whose name means 'the city of Judah'. Cuneiform tablets name Judean families still farming and paying taxes here under Persian rule, decades after some of their kin had returned to Zion. The exile did not simply end.",
  ['pearce2014','alstola2020'], people="Judean exiles, under Persia",
  facts=[("The Al-Yahudu tablets continue into the Persian period.",A,['pearce2014','alstola2020'])])
later('mizpah', -538, "A town of Benjamin north of Jerusalem, which had been a Babylonian administrative centre after 586 BC. In the early Persian period, life in Benjamin continued, as Yehud took shape as a small province around Jerusalem.",
  ['lipschits2005','stern2001'], people="Judahites, then Yehud",
  facts=[("Life continued in Benjamin into the Persian period.",A,['lipschits2005','barstad1996'])])
later('susa', -538, "The old lowland capital of Elam, which became one of the great residences of the Persian kings, alongside Ecbatana, Babylon and, later, Persepolis.",
  ['briant2002','potts'], people="Elamites, under Persia")
later('anshan', -538, "The highland Elamite city (Tal-i Malyan in Fars) from which Cyrus's family took the title 'king of Anshan' before the rise of the Persian empire.",
  ['cylinder','potts','briant2002'], people="Elamites, then Persians",
  facts=[("Cyrus is called king of Anshan in his own inscriptions.",A,['cylinder','kuhrt2007'])])


o("modein","city","Modein",{"at":[35.017,31.933]},2,"A town in the western hills of Judaea. The first book of the Maccabees says the revolt began here, when a priest called Mattathias refused a royal command. Several ruins in these hills have been proposed, and the identification is not settled.",["maccabees","goldstein1976","barkochva1989"],people="Jews of the hill country",since=-167,cert=D,alt="Modi'in, Modein",
  facts=[("1 Maccabees says the revolt begins at Modein.",T,["maccabees"]),("The site of Modein is disputed; several ruins in the western hills have been proposed.",D,["goldstein1976","barkochva1989"])])
o("bethzur","site","Beth-zur",{"at":[35.101,31.592]},3,"A fortress on the road south of Jerusalem, identified with Khirbet et-Tubeiqa. The first book of the Maccabees places a siege and a garrison here in the war after the Temple was rededicated.",["maccabees","barkochva1989"],people=None,since=-167,cert=A,alt="Khirbet et-Tubeiqa",
  facts=[("Beth-zur is a real fortress site on the road south of Jerusalem.",A,["barkochva1989"]),("1 Maccabees places a siege and a garrison here.",T,["maccabees"])])
o("bethhoron","site","Beth-horon",{"at":[35.110,31.878]},3,"The ascent of Beth-horon, a steep road from the coastal plain into the hills north-west of Jerusalem. The first book of the Maccabees tells of an early victory here.",["maccabees","barkochva1989"],people=None,since=-167,cert=A,alt="Beit Ur",
  facts=[("1 Maccabees tells of a victory at Beth-horon.",T,["maccabees"])])
o("emmaus","site","Emmaus",{"at":[34.989,31.839]},3,"A place in the western approaches to the Judaean hills. The first book of the Maccabees says Judah surprised a royal camp here. More than one ruin has been proposed, and the identification is not certain. The dot is placed near Emmaus-Nicopolis, one of the candidates.",["maccabees","barkochva1989","goldstein1976"],people=None,since=-167,cert=D,alt="Emmaus-Nicopolis (one candidate)",
  facts=[("1 Maccabees says Judah surprises a royal camp at Emmaus.",T,["maccabees"]),("The identification of this Emmaus is not certain.",D,["barkochva1989","goldstein1976"])])
o("elasa","site","Elasa",{"at":[35.16,31.90]},3,"A place in the hills north of Jerusalem, in the tradition of 1 Maccabees the site of the battle in which Judah falls. The identification is uncertain; the dot is only a conventional marker in these hills.",["maccabees","barkochva1989"],people=None,since=-167,cert=D,
  facts=[("1 Maccabees places Judah's death in a battle at Elasa; the site is not certainly identified.",D,["maccabees","barkochva1989"])])
o("paneas","site","Paneas",{"at":[35.695,33.249]},2,"A shrine and spring of the god Pan at the foot of Mount Hermon, later called Caesarea Philippi. In about 200 BC a battle here, recorded by Polybius, passed the land from the Ptolemies to the Seleucid kings.",["polybius","tcherikover1959"],people=None,since=-167,cert=A,alt="Panium, Banias, later Caesarea Philippi",
  facts=[("Polybius records a battle at Paneas (Panium), c. 200 BC.",A,["polybius"]),("After that battle the land passed from the Ptolemies to the Seleucids.",A,["polybius","tcherikover1959"])])
o("antioch","city","Antioch",{"at":[36.162,36.201]},1,"The great Seleucid capital on the Orontes, in northern Syria, founded after Alexander's death. From here the Seleucid kings ruled a realm that, after Paneas, included Judaea.",["tcherikover1959","grabbe2008"],people="Greeks, Syrians, and many others",since=-167,cert=A,alt="Antioch on the Orontes, Antakya",
  facts=[("Antioch was the royal capital of the Seleucids in Syria.",A,["tcherikover1959","grabbe2008"])])
o("alexandria","city","Alexandria",{"at":[29.909,31.201]},1,"The new capital of the Ptolemies, founded by Alexander on the Egyptian coast. For about a century after Alexander, Judaea was taxed from here. Jewish communities already lived in the city in this age.",["tcherikover1959","grabbe2008"],people="Greeks, Egyptians, and Jews",since=-167,cert=A,
  facts=[("The Ptolemies ruled Judaea from Alexandria in the third century BC.",A,["tcherikover1959","grabbe2008"]),("Jewish communities lived in Alexandria in the Hellenistic period.",A,["tcherikover1959","grabbe2008"])])
o("joppa","city","Joppa",{"at":[34.751,32.053]},2,"The port of Jaffa, on the coast west of Jerusalem. The first book of the Maccabees says the early Hasmoneans took it, and so gained a door to the sea.",["maccabees","tcherikover1959"],people=None,since=-167,cert=A,alt="Jaffa, Yafo",
  facts=[("1 Maccabees says the Hasmoneans take the port of Joppa.",T,["maccabees"])])
o("akko","city","Akko (Ptolemais)",{"at":[35.082,32.928]},2,"An old coastal city, refounded in the Hellenistic period as Ptolemais. It was one of the Greek-speaking ports of the Phoenician coast, a royal harbour under the Ptolemies and then the Seleucids.",["tcherikover1959","grabbe2008"],people="Phoenicians, under Hellenistic kings",since=-167,cert=A,alt="Acre, Ptolemais",
  facts=[("Akko was refounded as Ptolemais and was a major Hellenistic port on this coast.",A,["tcherikover1959","grabbe2008"])])
later('jerusalem', -167, "The city of the Second Temple, under the Ptolemies and then the Seleucids. In the books of the Maccabees it is torn by a struggle over the high priesthood and, in 167 BC, by a remembered crisis: the law forbidden, and an alien altar on the mount. In 164 BC, in the usual reckoning, the first book says the Temple is dedicated again. A family from the western hills, later called Hasmonean, then becomes the ruling house.",
  ['maccabees','josephusant','schwartz2008','honigman2014'], people="Jews, under Hellenistic kings, then early Hasmoneans",
  facts=[("A struggle over the high priesthood in Jerusalem in the 170s BC is widely accepted; the details follow 2 Maccabees.",D,['maccabees','tcherikover1959','schwartz2008']),("1 and 2 Maccabees date a crisis in 167 BC; whether it was mainly a royal persecution or a civil conflict later told as one is disputed.",D,['maccabees','bickerman1979','honigman2014','schwartz2008']),("1 Maccabees dates a rededication of the Temple to 164 BC in the usual reckoning.",T,['maccabees','schwartz2008']),("No certain remains of that 164 BC restoration have been identified on the Temple mount.",A,['stern2001'])])
later('samaria', -167, "The old capital of the northern kingdom, refounded in the Hellenistic period as a Greek-style city, later called Sebaste under Herod. It remained a separate centre from Jerusalem in the age of the Ptolemies, the Seleucids, and the early Hasmoneans.",
  ['tcherikover1959','grabbe2008'], people="Samaritans and a Hellenistic population",
  facts=[("Samaria is a Hellenistic city in this period, distinct from Jerusalem.",A,['tcherikover1959','grabbe2008'])])
later('tyre', -167, "The old Phoenician island city. Arrian records that Alexander took it in 332 BC after a long siege, on his way to Egypt. It remained a great port of the Hellenistic world.",
  ['arrian','tcherikover1959'], people="Phoenicians, under Hellenistic kings",
  facts=[("Alexander takes Tyre in 332 BC after a long siege, in the Greek historians.",A,['arrian'])])

# ---------- 63 BC (Chapter 10): Rome arrives ----------
o("jericho","city","Jericho",{"at":[35.444,31.856]},3,"An oasis town in the Jordan valley, north of the Dead Sea. The Hasmonean kings built winter palaces here, with pools and gardens; Josephus says the brothers Hyrcanus and Aristobulus fought near Jericho in 67 BC, and Pompey passed through on his way to Jerusalem.",["netzer2001","josephusant14"],people="Jews",since=-63,alt="Tulul Abu al-'Alayiq (the palaces)",
  facts=[("Hasmonean winter palaces with pools have been excavated here.",A,["netzer2001"]),("Josephus says Aristobulus defeated Hyrcanus near Jericho.",A,["josephusant14","josephuswar"]),("Jericho was one of Gabinius's five council seats, Josephus says.",A,["josephusant14"])])
o("petra","city","Petra",{"at":[35.444,30.329]},2,"Capital of the Nabataean kings, an Arab kingdom of caravan trade east and south of the Dead Sea. Its king Aretas III took the side of Hyrcanus and besieged Jerusalem in about 65 BC. The famous carved facades are mostly later.",["josephusant14","atkinson2016"],people="Nabataeans",since=-63,alt="Raqmu",
  facts=[("Aretas, king of the Nabataeans, helped Hyrcanus besiege Aristobulus in Jerusalem, until Rome ordered him away.",A,["josephusant14","josephuswar"]),("Herod passed this way in his flight of 40 BC, Josephus says.",A,["josephusant14"])])
o("alexandrium","site","Alexandrium",{"at":[35.461,32.096]},3,"A Hasmonean fortress on the sharp hill of Qarn Sartaba, high above the Jordan valley. Josephus says Aristobulus met Pompey here in 63 BC, and that the fortress was fought over again in the revolts that followed.",["josephusant14","atkinson2016"],people=None,since=-63,alt="Qarn Sartaba",
  facts=[("Josephus places Aristobulus here on the eve of the siege of 63 BC.",A,["josephusant14","josephuswar"])])
o("sepphoris","city","Sepphoris",{"at":[35.279,32.753]},3,"A town in the hills of Galilee. Josephus says the Roman governor Gabinius made it one of the five council seats in about 57 BC. In 47 BC a young Herod was set over Galilee.",["josephusant14","sharon2017"],people="Jews",since=-63,alt="Tzippori",
  facts=[("One of Gabinius's five council seats, Josephus says.",A,["josephusant14"])])
o("gadara","city","Gadara",{"at":[35.682,32.655]},4,"A Greek city east of the Jordan, above the Yarmuk. Pompey freed it from Jewish rule in 63 BC, and Josephus says Gabinius made it one of his five council seats.",["josephusant14","schurer1973"],people="Greek-speaking townspeople",since=-63,alt="Umm Qais",
  facts=[("Detached from Jewish rule by Pompey in 63 BC.",A,["josephusant14","schurer1973"])])
o("amathus","site","Amathus",{"at":[35.61,32.18]},4,"A fortified town east of the Jordan, in Peraea. Josephus names it as one of Gabinius's five council seats.",["josephusant14","sharon2017"],people="Jews",since=-63,alt="Tell Ammata",
  facts=[("One of Gabinius's five council seats, Josephus says.",A,["josephusant14"])])
o("masada","site","Masada",{"at":[35.354,31.316]},3,"A flat-topped rock fortress above the Dead Sea. Josephus says Herod left his family here when he fled the Parthians in 40 BC, and that they held out until he returned. His great palaces on the rock came later.",["josephusant14","josephuswar"],people=None,since=-63,
  facts=[("Herod's family held out here in 40–39 BC, Josephus says.",A,["josephusant14","josephuswar"])])
o("pelusium","city","Pelusium",{"at":[32.55,31.05]},3,"Egypt's eastern gateway city on the coast, at the mouth of the easternmost branch of the Nile. Pompey was killed near here when he landed in Egypt in 48 BC.",["plutarch","cassiusdio"],people="Egyptians",since=-63,alt="Tell el-Farama",
  facts=[("Pompey was killed on landing near Pelusium in 48 BC.",A,["plutarch","cassiusdio"])])
later('jerusalem', -63, "The city of the Second Temple and of the Hasmonean kings. In 63 BC one party opened it to Pompey and the other held the Temple mount for about three months, until the Romans broke in. In 40 BC the Parthians and Antigonus took it, and in 37 BC Herod took it with a Roman army.",
  ['josephusant14','josephuswar','cassiusdio'], people="Jews, under Rome",
  facts=[("Pompey took the Temple mount in 63 BC after a siege of about three months.",A,['josephusant14','cassiusdio']),("Herod and Sosius took the city in 37 BC.",A,['josephusant14','cassiusdio'])])
later('damascus', -63, "A great Syrian city, now in the Roman province of Syria. Pompey's officer Scaurus came here, and in 63 BC Pompey himself heard the envoys of the two brothers here, and of a third party that wanted no king.",
  ['josephusant14','diodorus40'], people="Syrians, under Rome",
  facts=[("Pompey heard the Jewish envoys at Damascus in 63 BC.",A,['josephusant14','diodorus40'])])
later('samaria', -63, "A Hellenistic city taken from Jewish rule by Pompey in 63 BC and rebuilt by the Roman governor Gabinius. Herod will later rebuild it again as Sebaste.",
  ['josephusant14','schurer1973'], people="A Hellenistic population and Samaritans",
  facts=[("Detached from Jewish rule by Pompey, and rebuilt by Gabinius.",A,['josephusant14','schurer1973'])])
later('bethshean', -63, "Called Scythopolis by the Greeks. Pompey freed it from Jewish rule in 63 BC, and Gabinius rebuilt it. It is grouped with the Greek cities east of the Jordan.",
  ['josephusant14','schurer1973'], people="Greek-speaking townspeople",
  facts=[("Detached from Jewish rule by Pompey in 63 BC.",A,['josephusant14','schurer1973'])])
later('gaza', -63, "A Greek city on the coast road to Egypt. Pompey took it from Jewish rule in 63 BC and placed it under the province of Syria; Gaza later counted its years from the coming of Rome.",
  ['josephusant14','schurer1973','meshorer2001'], people="Greek-speaking townspeople",
  facts=[("Detached by Pompey in 63 BC; later coins count years from the Roman era.",A,['schurer1973','meshorer2001'])])
later('joppa', -63, "Judaea's port. Pompey took it from Jewish rule in 63 BC; Josephus says Caesar later gave it back to Hyrcanus.",
  ['josephusant14','pucci1998'], people="Jews and Greeks",
  facts=[("Josephus quotes a decree of Caesar returning Joppa to the Jews.",D,['josephusant14','pucci1998'])])
later('dor', -63, "A harbour town on the Carmel coast. Pompey took it from Jewish rule in 63 BC.",
  ['josephusant14','schurer1973'], people="Greek-speaking townspeople",
  facts=[("Detached by Pompey in 63 BC.",A,['josephusant14','schurer1973'])])
later('alexandria', -63, "Capital of Ptolemaic Egypt and home to a great Jewish community. In 48–47 BC Julius Caesar was trapped here in a hard war, and Antipater brought him help from Judaea.",
  ['josephusant14','plutarch'], people="Greeks, Egyptians and Jews",
  facts=[("Antipater helped Caesar in the Alexandrian war, Josephus says.",A,['josephusant14','josephuswar'])])
later('egypt', -167, "Egypt under the Ptolemies, a Greek-Macedonian dynasty founded after the death of Alexander and ruled from Alexandria. The Ptolemies held Judaea until about 200 BC, when the Seleucid king Antiochus III took it from them. By the first century BC the dynasty leaned more and more on Rome.", ["grabbe2008","grabbe2020"], people="Egyptians; Greeks and Macedonians; a large Jewish community in Alexandria")
later('edom', -167, "By the Hellenistic period the land around Petra is held by the Nabataeans, an Arab people grown rich on the caravan trade in incense and spices. Many Edomites had moved west into the southern hills of Judah, a land the Greeks called Idumea; the Hasmonean John Hyrcanus conquered it in the late second century BC.", ["josephusant","josephusant14","grabbe2008"], people="Nabataeans")


# ---------- Chapter 11 (37 BC, Herod the King) ----------
o("caesarea","city","Caesarea",{"at":[34.892,32.501]},2,"A city Herod built on the coast from about 22 BC, on the site of a small harbour called Strato's Tower, and named for Caesar Augustus. Its harbour, Sebastos, was built out into the open sea with concrete that set under water. Above it stood a temple to Rome and Augustus, with a theatre and a hippodrome nearby.",["josephusant15","raban2009","netzer2006"],people="Greeks, Jews and others",since=-37,alt="Caesarea Maritima",
  facts=[("Underwater excavations have found the harbour's concrete blocks on the sea floor.",A,["raban2009"]),
         ("Josephus says the city was dedicated with games, usually dated 10/9 BC.",A,["josephusant16"])])
o("herodium","site","Herodium",{"at":[35.242,31.666]},2,"A palace-fortress Herod built south-east of Bethlehem on a hill he shaped into a great cone, with a round palace on top and a large palace complex below. Josephus says Herod was buried here.",["josephusant15","josephusant17","netzer2006"],since=-37,alt="Herodion",
  facts=[("In 2007 Ehud Netzer found a mausoleum on the slope and identified it as Herod's tomb.",A,["netzer2010"]),
         ("Other archaeologists argue the tomb is not Herod's.",D,["patrich2015"])])
o("machaerus","site","Machaerus",{"at":[35.784,31.567]},3,"A Hasmonean fortress east of the Dead Sea, on a hill above the gorges of Moab. Josephus says Herod rebuilt it with a palace and great cisterns.",["josephuswarherod","netzer2006"],since=-37)
o("rhodes","city","Rhodes",{"at":[28.227,36.435]},3,"A Greek island city in the eastern Aegean. In 30 BC, after Actium, Herod met Octavian here, laid aside his crown, and was confirmed as king, Josephus says. Herod later gave Rhodes gifts for its buildings.",["josephusant15","josephuswarherod"],people="Greeks",since=-37)
later('jerusalem', -37, "Herod's capital. From about 20 BC he rebuilt the Temple and enlarged the Temple mount with massive retaining walls, still standing in part, among them the Western Wall. He also built a palace on the western hill with three towers, and the fortress Antonia at the north-west corner of the mount.", ["josephusant15","josephuswarherod","netzer2006"], people="Jews",
  facts=[("Josephus says the sanctuary was built in eighteen months; work on the whole complex went on into the 60s AD.",A,["josephusant15","josephusant20"]),
         ("The base of one of Herod's towers survives in the Citadel near Jaffa Gate; which of the three is not certain.",D,["netzer2006"])])
later('samaria', -37, "Herod rebuilt Samaria from about 27 BC and named it Sebaste, from the Greek for Augustus. A temple to Augustus stood on the hill, and veterans loyal to the king were settled there. Herod had married Mariamne here, and later had their two sons executed here.", ["josephusant15","josephusant16","netzer2006"], people="Greek-speaking settlers and Samaritans")
later('jericho', -37, "Antony gave the Jericho oasis, with its palms and balsam, to Cleopatra, and Herod leased it back. After Actium it returned to him. He built new winter palaces with gardens and pools beside the Hasmonean ones, and he died here.", ["josephusant15","josephusant17","netzer2001"], people="Jews")
later('masada', -37, "Herod turned the rock into a royal refuge: a palace hanging on three terraces down the northern cliff, a larger western palace, storerooms, and great cisterns fed by winter floods. The remains have been excavated.", ["josephuswarherod","netzer1991","magness2019"])
later('joppa', -37, "Taken from Herod by Antony for Cleopatra, and given back by Octavian after Actium. It remained a port of Herod's kingdom, though his new harbour at Caesarea soon outshone it.", ["josephusant15"], people="Jews and Greeks")
later('gaza', -37, "Added to Herod's kingdom by Octavian in 30 BC. After Herod's death Augustus detached it again and placed it under the province of Syria.", ["josephusant15","josephusant17"], people="Greeks")
later('paneas', -37, "Augustus gave Herod this land near the springs of the Jordan in 20 BC. Josephus says Herod built a white marble temple to Augustus here.", ["josephusant15","josephuswarherod"])
# ---------- Chapter 12 (AD 70): new places and later texts ----------
o("tiberias","city","Tiberias",{"at":[35.542,32.780]},3,"A city Herod Antipas founded on the west shore of the Sea of Galilee around AD 18–20 and named for the emperor Tiberius. It was his capital, and in the war of 66–67 it was divided between rebels and those who wanted peace.",["josephusant18","josephuslife","schurer1973"],people="Jews and Greeks",since=70)
o("jotapata","city","Jotapata",{"at":[35.278,32.833]},3,"A fortified hill town in Lower Galilee (Yodefat). In AD 67 Josephus led its defence against Vespasian; it fell after a siege of 47 days, and Josephus surrendered.",["josephuswar3","mason2016"],people="Jews",alt="Yodefat",since=70)
o("gamla","city","Gamla",{"at":[35.741,32.903]},3,"A Jewish town on a camel-backed ridge in the Golan. Josephus fortified it in 66; it fell to Vespasian in 67 after a hard siege. Excavations found a synagogue, arrowheads, ballista stones and the breach in the wall.",["josephuswar4","syon2014"],people="Jews",since=70)
o("gischala","city","Gischala",{"at":[35.447,33.027]},3,"A town in Upper Galilee (Gush Halav), home of John of Gischala, a rebel leader who escaped to Jerusalem when it fell in AD 67.",["josephuswar4","josephuslife"],people="Jews",alt="Gush Halav",since=70)
o("rome","city","Rome",{"at":[12.4964,41.9028]},1,"The capital of the Roman Empire, on the Tiber in Italy. In AD 71 Vespasian and Titus celebrated their triumph over Judaea here, and the lampstand and table from the Temple were carried in the procession. The Arch of Titus, set up after AD 81, still shows the scene.",["josephuswar7","archtitus"],people="Romans and many others",since=70)   # coordinates: Wikipedia
later('jerusalem', 70, "Herod's city, with its rebuilt Temple, was the centre of Jewish life under the Roman governors. From 66 it was held by the rebels and torn by rival factions. In AD 70 Titus besieged it; the Temple was burned and the city destroyed, except for three towers and part of the wall left for a Roman garrison. The retaining walls of the Temple platform still stand.", ["josephuswar5","josephuswar6","josephuswar7","netzer2006"], people="Jews",
      facts=[("The Temple was burned in the summer of AD 70.",A,["josephuswar6","dio66"]),("Whether Titus ordered the burning is disputed.",D,["josephuswar6","sulpicius"])])
later('caesarea', 70, "The seat of the Roman governors of Judaea from AD 6. The Pilate stone, naming Pontius Pilate as prefect, was found in its theatre. Quarrels between Jews and Greeks over the city's civic rights helped spark the revolt of 66.", ["pilatestone","josephuswar2","josephusant20"], people="Greeks, Jews, Samaritans and Roman officials")
later('masada', 70, "Herod's palace-fortress on the rock was seized by rebels in AD 66 and was still held after Jerusalem fell in 70. Its end belongs to the next chapter.", ["josephuswar2","josephuswar7","magness2019"])
later('sepphoris', 70, "The largest city of Galilee. In AD 67 it did not join the revolt, and opened its gates to Vespasian, who gave it a Roman garrison.", ["josephuswar3","josephuslife"], people="Jews")
# ---------- Chapter 13 (AD 135): new places and later texts ----------
o("yavneh","city","Yavneh",{"at":[34.745,31.861]},3,"A town on the coastal plain (Greek Jamnia). Later Jewish tradition says Yohanan ben Zakkai was allowed to found a centre of teaching here after AD 70, and the sages who met here began to shape a Judaism without the Temple.",["bgittin","cohen1984"],people="Jews and others",alt="Jamnia",since=135,
  facts=[("The founding story is rabbinic tradition, written down later.",T,["bgittin"]),("A single 'Council of Yavneh' that closed the Bible is a modern overstatement.",D,["cohen1984"])])
o("bethar","site","Bethar",{"at":[35.136,31.726]},3,"A fortified hilltop at Khirbet el-Yahud near Battir, south-west of Jerusalem. The last stronghold of the Bar Kokhba revolt, besieged and taken by the Romans in about AD 135. Remains of the Roman siege wall survive around it.",["eusebiushe4","eck1999"],people="Jews",alt="Betar",since=135,
  facts=[("Jewish tradition remembers its fall on the Ninth of Av.",T,["mishnahtaanit4"])])
o("hever","site","Nahal Hever caves",{"at":[35.38,31.42]},3,"Caves high in the cliffs of a ravine west of the Dead Sea, south of En-Gedi. In the Cave of Letters refugees of the Bar Kokhba revolt hid letters of Simon bar Kosiba and the legal papers of Babatha.",["bkletters","babatha","yadin1971"],people="Jewish refugees",alt="Cave of Letters",since=135)
o("cyrene","city","Cyrene",{"at":[21.86,32.83]},2,"A Greek city in Cyrenaica (eastern Libya) with a large Jewish community. In AD 115 the Jews of Cyrene rose under a leader called Lukuas or Andreas; the revolt spread to Egypt and Cyprus and was crushed.",["dio68","eusebiushe4","pucci2005"],people="Greeks and Jews",since=135)
o("leontopolis","site","Leontopolis",{"at":[31.33,30.29]},3,"A Jewish settlement in the Nile Delta (Tell el-Yahudiya) where the priest Onias built a temple in the second century BC. Vespasian ordered it closed after the war of 66–70.",["josephuswar7"],people="Jews",since=135)
o("legio","site","Legio",{"at":[35.18,32.60]},3,"A Roman legionary camp near Megiddo (Caparcotna), home of a second legion in the province, probably the Sixth Ferrata, by the early second century AD. The modern name Lajjun comes from Legio.",["eck1999"],people="Roman soldiers",alt="Caparcotna",since=135)
later('jerusalem', 135, "After AD 70 a Roman legion camped among the ruins. Around 130 Hadrian founded a Roman colony here, Aelia Capitolina; after the Bar Kokhba war, Christian writers say, Jews were forbidden to enter it. Herod's platform stood without a Temple.", ["dio69","eusebiushe4","weksler2020"], people="Roman colonists and soldiers",
      facts=[("Whether a temple of Jupiter stood on the Temple Mount is debated.",D,["weksler2020"])])
later('masada', 135, "Herod's palace-fortress, the last rebel stronghold of the first revolt. Flavius Silva took it in AD 73 or 74 after building a siege wall, camps and a great ramp, all still visible. Josephus says the defenders died by their own hands; that is his account. Excavated by Yigael Yadin in 1963–65.", ["josephuswar7","magness2019","yadin1966"],
      facts=[("The year of the fall, 73 or 74, is debated.",D,["cotton1989"]),("The mass suicide is told only by Josephus.",D,["cohen1982"])])
later('herodium', 135, "Herod's hill-fortress surrendered to Lucilius Bassus after AD 70. In the Bar Kokhba revolt it was again a rebel base; letters name it, and rebels dug tunnels inside the hill.", ["josephuswar7","bkletters","netzer2010"])
# ---------- Chapter 14 (AD 200): new places and later texts ----------
o("usha","site","Usha",{"at":[35.15,32.80]},3,"A village in the lower hills of western Galilee (Horvat Usha, near Shefar'am). Rabbinic tradition says the sages gathered here after the Bar Kokhba war, the first stop of the Sanhedrin in Galilee. The pin is approximate.",["brh31","levine1989"],people="Jews",cert=T,since=200)
o("beitshearim","site","Beit She'arim",{"at":[35.129,32.705]},3,"A Jewish town and great necropolis on a hill at the edge of the Jezreel Valley. Its rock-cut catacombs, mainly of the 2nd to 4th centuries AD, hold hundreds of inscriptions in Greek, Hebrew and Aramaic, and the tombs of Jews brought from as far as Tyre, Sidon and Palmyra. Tradition places the tomb of Judah the Prince here. A UNESCO World Heritage Site.",["avigad1976","bketubot103"],people="Jews",alt="Besara",since=200,
  facts=[("The catacombs mix menorahs with scenes from Greek myth.",A,["avigad1976","fine2005"]),("Judah the Prince's burial here is rabbinic tradition.",T,["bketubot103"])])
o("beitalpha","site","Beit Alpha",{"at":[35.430,32.516]},3,"A 6th-century synagogue at the foot of Mount Gilboa, found by kibbutz members in 1928. Its mosaic, signed by Marianos and his son Hanina, shows the binding of Isaac, a zodiac wheel with the sun, and the Ark of the Law.",["sukenik1932","hachlili2009"],people="Jews",since=200)
o("dura","city","Dura-Europos",{"at":[40.730,34.747]},2,"A Roman frontier town on the Euphrates. Its synagogue, renovated in AD 244/245, was painted with biblical scenes; it was buried in the defensive embankment before the Sasanians took the town around 256, and found in 1932. The paintings are in the National Museum in Damascus.",["kraeling1956","fine2005"],people="Greeks, Romans, Jews, Christians and others",since=200)
o("sura","city","Sura",{"at":[44.45,31.88]},3,"A town on a branch of the Euphrates in Babylonia, where, by tradition, Rav founded a school in the 3rd century AD; one of the two great academies of the Babylonian Talmud. The location is a conventional identification; the pin is approximate.",["sherira","gafni1990"],people="Jews and Persians",since=200)
o("pumbedita","city","Pumbedita",{"at":[43.78,33.35]},3,"A town in Babylonia, near modern Fallujah, where the school of Nehardea moved after that city was destroyed in the mid-3rd century. With Sura, the great centre of the Babylonian Talmud. The pin is approximate.",["sherira","gafni1990"],people="Jews and Persians",since=200)
o("nehardea","city","Nehardea",{"at":[43.31,33.42]},3,"An old Jewish town on the Euphrates in Babylonia, seat of the sage Samuel in the 3rd century AD, destroyed in war around 259. The pin is approximate.",["sherira","gafni1990"],people="Jews",since=200)
o("ctesiphon","city","Ctesiphon",{"at":[44.58,33.09]},2,"Capital of the Parthian and then the Sasanian kings, on the Tigris, beside the Jewish town of Mahoza. Its great vaulted hall still stands in part.",["gafni1990"],people="Persians, Aramaeans and Jews",since=200)
later('jerusalem', 200, "The Roman colony of Aelia Capitolina, closed to Jews after 135. From the 320s Constantine built the Church of the Holy Sepulchre, and the city became a Christian holy city full of pilgrims. In 363 Julian ordered the Temple rebuilt, but the work stopped. Persians took the city in 614; Heraclius brought back the Cross around 630.", ["eusebiusvc","bordeaux","ammianus23","sebeos","wilken1992"], people="Romans, then Christians",
      facts=[("A pilgrim of AD 333 saw Jews mourn at a stone near the Temple site once a year.",A,["bordeaux"])])
later('sepphoris', 200, "A mixed city of Jews and pagans, later Christians, called Diocaesarea by the Romans. Rabbinic tradition says Judah the Prince spent his last years here. A 5th-century synagogue mosaic shows the zodiac and the sun.", ["weiss2005","bketubot103"], people="Jews, pagans and Christians")
later('tiberias', 200, "From the 3rd century the main seat of the sages and the patriarchs in the land. The Jerusalem Talmud was compiled here around AD 400. At nearby Hamat Tiberias a 4th-century synagogue floor shows the zodiac with the sun god at its centre.", ["yerushalmi","levine1989","fine2005"], people="Jews")
later('sardis', 200, "A great city of Roman Asia. A Jewish community used a huge hall in the bath-gymnasium complex as a synagogue, with donor inscriptions in its floor. Its date is debated: the 4th century or later.", ["magness2005","levine2005"], people="Greeks and Jews")
later('babylon', 200, "The old city is largely abandoned. In Jewish usage 'Babylonia' now means the land of the canals around it, home to a large Jewish community since the exile, with academies at Sura and Pumbedita.", ["gafni1990"], people="Persians, Aramaeans and Jews")

# ---------- AD 638 (Chapter 15): Umar in Jerusalem, to the eve of 1099 ----------
o("ramla","city","Ramla",{"at":[34.87,31.93]},3,"A city founded by the Umayyad prince (later caliph) Sulayman in the early 8th century as the capital of the province of Filastin, on the coastal plain. It had Rabbanite, Karaite and Samaritan communities.",["gil1992"],people="Arabs, Christians, Jews and Samaritans",since=638)
o("baghdad","city","Baghdad",{"at":[44.42,33.34]},2,"The round city on the Tigris founded by the Abbasid caliph al-Mansur in 762. From the late 9th century the heads of the academies of Sura and Pumbedita, the geonim, lived here, and the exilarch held court.",["kennedy2004","brody1998"],people="Arabs, Persians, Jews and Christians",since=638)
o("fustat","city","Fustat (Old Cairo)",{"at":[31.23,30.00]},2,"The Arab garrison town founded in Egypt after the conquest of 641. Its Ben Ezra synagogue kept a geniza, a storeroom of worn papers, found in modern times: hundreds of thousands of fragments, mostly from the 10th to 13th centuries. Cairo was founded beside it by the Fatimids in 969.",["goitein1967","reif2000"],people="Arabs, Copts, Jews",since=638)
later('jerusalem', 638, "Surrendered by treaty to the Arab Muslim armies in 637 or 638. Jews were allowed to live in the city again. Under Abd al-Malik the Dome of the Rock was built on the Temple mount (691/692). Under the Fatimid caliph al-Hakim the Church of the Holy Sepulchre was destroyed (1009); the Seljuk Turks held the city from about 1073 to 1098.",["gil1992","domeinscription","yahya"],people="Arabs, Christians, Jews (Rabbanites and Karaites)",
      facts=[("The Dome of the Rock's inscription is dated AH 72 (AD 691/692).",A,["domeinscription","grabar2006"]),
             ("The text of 'Umar's covenant' comes from later Arabic histories.",D,["tabari","levyrubin2011"])])
later('tiberias', 638, "Under Islamic rule, the home of the Masoretes who gave the Hebrew Bible its vowel signs and accents; Aaron ben Asher pointed the Aleppo Codex here around 930. The yeshiva of the Land sat here before moving to Jerusalem.",["yeivin1980","aleppocodex","gil1992"],people="Arabs and Jews")

# ---------- 1099 (Chapter 16): the Crusades ----------
o("mainz","city","Mainz",{"at":[8.27,50.00]},2,"A Rhineland city with one of the oldest Jewish communities of Germany, home of the Kalonymus family and of great teachers. In May 1096 crusading bands destroyed the community; the Hebrew chronicles record its martyrs.",["hebrewchronicles","chazan1987"],people="Germans and Jews",since=1099)
o("worms","city","Worms",{"at":[8.36,49.63]},3,"A Rhineland city whose Jewish community was attacked by crusaders in May 1096; many were killed despite the bishop's protection. Rashi is said to have studied here.",["hebrewchronicles","chazan1987"],people="Germans and Jews",since=1099)
o("speyer","city","Speyer",{"at":[8.43,49.32]},3,"A Rhineland city where Bishop John protected most of the Jews from the crusaders in 1096.",["hebrewchronicles","chazan1987"],people="Germans and Jews",since=1099)
o("clermont","city","Clermont",{"at":[3.08,45.78]},3,"A town in central France where Pope Urban II called for the First Crusade in November 1095.",["rileysmith1986"],people="Franks",since=1099)
o("constantinople","city","Constantinople",{"at":[28.97,41.01]},1,"Capital of the Byzantine (East Roman) empire on the Bosporus. The armies of the First Crusade crossed here into Asia in 1097.",["asbridge2004"],people="Byzantine Greeks",since=1099)
o("hattin","site","Horns of Hattin",{"at":[35.45,32.80]},3,"A double hill west of Tiberias where Saladin destroyed the army of the Kingdom of Jerusalem in July 1187.",["ibnathir","lyons1982"],since=1099)
later('jerusalem', 1099, "Taken by the First Crusade on 15 July 1099, with a massacre of Muslims and Jews; capital of the Latin Kingdom of Jerusalem, where Jews were not allowed to live. Saladin took it in 1187 and Jews returned. In 1267 Nahmanides found it ruined and set up a synagogue.",["gestafrancorum","ibnqalanisi","prawer1988","nahmanides1267"],people="Franks, then Muslims; a small Jewish community after 1187",
      facts=[("Ibn al-Qalanisi reports the synagogue burned with Jews inside in 1099.",A,["ibnqalanisi"]),
             ("Geniza letters tell of Jewish captives ransomed by the Jews of Ascalon and Egypt.",A,["goitein1952"])])
later('akko', 1099, "The main port of the Crusader states, capital of the Kingdom of Jerusalem after 1191, with a Jewish community and scholars from France after 1211. Maimonides landed here in 1165. The Mamluks took it in 1291.",["prawer1988","kraemer2008","holt1986"],people="Franks, Italians, Jews and Muslims")
later('fustat', 1099, "Maimonides settled here around 1168, as doctor at the court of Saladin's family and head of the Jews of Egypt; his autographs survive in the Geniza.",["kraemer2008","goitein1967"],people="Arabs, Copts, Jews")

# ---------- 1517 (Chapter 17): the Ottomans ----------
o("safed","city","Safed",{"at":[35.496,32.965]},3,"A hill town in upper Galilee. In the 16th century, under the Ottomans, exiles from Spain made it a centre of wool weaving and of Jewish learning: Joseph Karo wrote the Shulchan Aruch here, and Isaac Luria taught kabbalah. A Hebrew press worked here from 1577.",["david1999","cohenlewis1978","fine2003"],people="Jews and Muslims",since=1517)
o("granada","city","Granada",{"at":[-3.59,37.18]},2,"The last Muslim kingdom in Spain, taken by Ferdinand and Isabella in January 1492. In its palace, the Alhambra, they signed the decree expelling the Jews on 31 March 1492.",["alhambradecree","beinart2002"],people="Spaniards (Castilians), Moors, Jews",since=1517)
o("salonica","city","Salonica (Thessaloniki)",{"at":[22.94,40.64]},2,"An Ottoman port in Macedonia. After 1492 exiles from Spain and Portugal made it one of the largest Jewish cities in the world, speaking Judeo-Spanish (Ladino).",["ray2013","lewis1984"],people="Jews, Greeks, Turks",since=1517)
o("lisbon","city","Lisbon",{"at":[-9.14,38.72]},3,"Capital of Portugal, where many Jews from Spain fled in 1492; in 1497 King Manuel I forced the Jews of Portugal to convert.",["ray2013"],people="Portuguese",since=1517)
o("marjdabiq","site","Marj Dabiq",{"at":[37.30,36.50]},3,"A plain north of Aleppo where Sultan Selim I defeated the Mamluk army in August 1516.",["finkel2005"],since=1517)
later('bethshean', 1517, "A small town in the Jordan valley. Estori ha-Parhi, expelled from France, settled here and wrote the first Hebrew geography of the land, Kaftor va-Ferah (1322).",["estori"],people="Arabs and Jews")
later('jerusalem', 1517, "A small Mamluk town without walls; a synagogue destroyed in 1474 was allowed again by the sultan. Obadiah of Bertinoro found about 70 Jewish households in 1488. The Ottomans took the city in 1516; Suleiman built its present walls (1537–1541), and Jews prayed at the Western Wall.",["mujiraldin","bertinoro","walls1541","peters1985"],people="Muslims, Christians and Jews")
later('tiberias', 1517, "Largely in ruins until Joseph Nasi and Doña Gracia obtained it from Suleiman; its walls were rebuilt around 1564 for Jewish settlement.",["josephhakohen","roth1948"],people="Jews and Arabs")
later('constantinople', 1517, "Istanbul, capital of the Ottoman Empire since 1453. Exiles from Spain founded new congregations and Hebrew presses here; Jewish doctors served at the sultans' court.",["lewis1984","ray2013"],people="Turks, Greeks, Armenians, Jews")
# ---------- 1665 (Chapter 18): a false messiah ----------
o("smyrna","city","Smyrna (Izmir)",{"at":[27.14,38.42]},2,"An Ottoman port on the Aegean coast of Anatolia, with a large Jewish community. Sabbatai Zevi was born here in 1626 and was acclaimed as Messiah here in the winter of 1665.",["scholem1973"],people="Turks, Greeks, Jews, Armenians",since=1665)
o("gallipoli","city","Gallipoli",{"at":[26.67,40.41]},3,"A fortress town on the Dardanelles where the Ottomans held Sabbatai Zevi in 1666, before he converted to Islam that September.",["scholem1973"],people="Turks and Greeks",since=1665)
later('jerusalem', 1665, "Judah the Pious arrived with a large group in 1700; their unfinished synagogue was burned in 1720 over debts and became the Hurva, the ruin. The Perushim came from 1808; Britain named a consul here in 1838.",["barnai1992","benarieh1984","morgenstern2006"],people="Arabs, Jews, Christians")
later('tiberias', 1665, "Rebuilt from 1740 when Zahir al-Umar invited Rabbi Haim Abulafia of Smyrna; the Hasidim of 1777 settled here; much of it fell in the earthquake of 1837.",["philipp2001","barnai1992","amiran1950"],people="Arabs and Jews")
later('safed', 1665, "Hasidim settled here in 1777 and Perushim from 1808. Rebels plundered it in 1834 and the earthquake of 1 January 1837 destroyed much of the town.",["yivomendel","benarieh1984","amiran1950"],people="Arabs and Jews")
later('akko', 1665, "Capital of Zahir al-Umar and then of Jezzar Pasha, who held it against Napoleon's siege in 1799.",["philipp2001"],people="Arabs, Jews, Christians")
later('damascus', 1665, "In 1840 Jews here were falsely accused of murdering a Capuchin monk; leaders were tortured until Montefiore and Crémieux won their release.",["frankel1997"],people="Arabs, Jews, Christians")
# ---------- 1882 (Chapter 19): the first aliyah ----------
o("odessa","city","Odessa",{"at":[30.73,46.48]},2,"A Black Sea port of the Russian empire with a large Jewish community; scene of a pogrom in 1881 and home of Leon Pinsker and the Lovers of Zion committee. Many pioneers sailed from here.",["klier2011","pinsker1882"],people="Russians, Ukrainians, Jews",since=1882)
o("kishinev","city","Kishinev",{"at":[28.86,47.01]},3,"A town in Bessarabia, in the Russian empire, where a pogrom at Easter 1903 killed dozens of Jews and shocked the world.",["judge1992"],people="Moldovans, Russians, Jews",since=1882)
o("basel","city","Basel",{"at":[7.59,47.56]},2,"A Swiss city where Theodor Herzl convened the First Zionist Congress, 29–31 August 1897; it adopted the Basel Program.",["baselprogram","vital1982"],people="Swiss",since=1882)
o("rishon","city","Rishon LeZion",{"at":[34.80,31.96]},3,"'First in Zion', founded in 1882 by Jews from Russia south east of Jaffa; saved by Baron Rothschild, who built its winery.",["vital1975","aaronsohn2000"],people="Jews",since=1882)
o("petahtikva","city","Petah Tikva",{"at":[34.89,32.09]},3,"'Gate of Hope', started in 1878 by Jews from Jerusalem, abandoned because of malaria, and resettled in 1883.",["vital1975","shapira2012"],people="Jews",since=1882)
o("zikhron","city","Zikhron Ya'akov",{"at":[34.95,32.57]},3,"Founded on the Carmel in 1882 by Jews from Romania and named by Baron Rothschild after his father, James (Ya'akov).",["aaronsohn2000"],people="Jews",since=1882)
o("telaviv","city","Tel Aviv",{"at":[34.77,32.08]},2,"Begun in 1909 as Ahuzat Bayit, a garden quarter north of Jaffa whose 66 families drew lots for their plots; named Tel Aviv in 1910.",["azaryahu2007"],people="Jews",since=1882)
o("degania","city","Degania",{"at":[35.57,32.71]},3,"Founded in 1910 by the Sea of Galilee by a small group who shared all property and work: the first kibbutz.",["near1992"],people="Jews",since=1882)
later('jerusalem', 1882, "By the late 19th century Jews were the largest group in the city, and new neighbourhoods grew outside the walls. Eliezer Ben-Yehuda revived spoken Hebrew here; Yemenite Jews settled by Silwan from 1882.",["fellman1973","nini1996","shapira2012"],people="Jews, Arabs, Christians")
later('rabbah', 1917, "Amman, capital of the Emirate of Transjordan from 1921 under Emir Abdullah, east of the Jordan River.",["mandate1922","segev2000"])
later('joppa', 1882, "Jaffa, the port where most pioneers landed. Tel Aviv began on the sands to its north in 1909. The Arab newspaper Filastin was founded here in 1911.",["shapira2012","azaryahu2007","khalidi1997"],people="Arabs and Jews")
# ---------- 1917 (Chapter 20): the Balfour Declaration and the Mandate ----------
o("sanremo","city","San Remo",{"at":[7.78,43.82]},3,"An Italian Riviera town where the Allied Supreme Council met in April 1920 and gave Britain the mandate for Palestine, with the Balfour Declaration written in.",["sanremo1920"],people="Italians",since=1917)
o("telhai","city","Tel Hai",{"at":[35.58,33.23]},3,"A small Jewish outpost in the far north of Galilee. On 1 March 1920 Joseph Trumpeldor and seven others were killed defending it in a clash with Arab fighters.",["segev2000","shapira2012"],people="Jews",since=1917)
o("haifa","city","Haifa",{"at":[34.99,32.82]},2,"A port below Mount Carmel that grew fast under the British, with a mixed Arab and Jewish population; the Arab newspaper al-Karmil was published here.",["segev2000","mandel1976"],people="Arabs and Jews",since=1917)
later('jerusalem', 1917, "Taken by the British in December 1917; General Allenby entered on foot through the Jaffa Gate. Under the Mandate it was the seat of government, and the scene of the riots of 1920 and of the Western Wall dispute of 1929.",["grainger2006","segev2000","shaw1930"],people="Jews, Arabs (Muslim and Christian) and others")
later('hebron', 1917, "In August 1929, 67 Jews were killed in Hebron; Arab families sheltered many others. The old Jewish community left the city.",["segev2000","cohen2015"],people="Arabs, and Jews until 1929")
# ---------- 1939 (Chapter 21): the White Paper and the Shoah ----------
o("berlin","city","Berlin",{"at":[13.40,52.52]},2,"Capital of Nazi Germany. On 20 January 1942 senior Nazi officials met at nearby Wannsee to coordinate the Final Solution, the murder of European Jewry.",["browning2004","friedlander2007"],people="Germans",since=1939)
o("warsaw","city","Warsaw",{"at":[21.01,52.23]},2,"Home to Europe's largest Jewish community before 1939. The Nazis walled hundreds of thousands into the Warsaw Ghetto; in April–May 1943 young fighters held off German troops for nearly a month.",["gutman1994","ushmm"],people="Poles and Jews",since=1939)
o("auschwitz","city","Auschwitz-Birkenau",{"at":[19.20,50.03]},2,"The largest Nazi concentration and extermination camp complex, in German-occupied Poland. Over one million people, the vast majority Jews from across Europe, were murdered here before liberation in January 1945.",["hilberg2003","yadvashem","ushmm"],people="Camp prisoners",since=1939)
o("bergenbelsen","city","Bergen-Belsen",{"at":[9.91,52.76]},3,"A Nazi concentration camp in northern Germany liberated by British troops in April 1945. It later became one of the largest Jewish displaced persons camps in Europe.",["brenner1997","ushmm"],people="Survivors",since=1939)
o("elalamein","city","El Alamein",{"at":[28.95,30.83]},3,"Desert railway station in Egypt where British and Commonwealth forces halted Rommel's Afrika Korps in autumn 1942, ending the direct German threat to Palestine.",["segev2000","shapira2012"],people="Allied and Axis forces",since=1939)
later('haifa', 1939, "Main port of Mandate Palestine and destination of clandestine Aliyah Bet refugee ships. The Patria sank in Haifa harbour in November 1940 with over 250 dead.",["ofer1990","segev2000"],people="Arabs and Jews")
later('baghdad', 1939, "In June 1941, after a pro-Axis coup collapsed, mobs attacked Baghdad's ancient Jewish community in the Farhud, killing about 180 Jews; some Muslim neighbours sheltered Jews.",["cohen1966","bashkin2012"],people="Arabs, Jews and Christians")
later('salonica', 1939, "Almost the entire Ladino-speaking Sephardi community of Salonica — tens of thousands of Jews — was deported by German occupiers to Auschwitz in 1943.",["mazower2004","friedlander2007"],people="Greeks, and Jews until 1943")
# ---------- how long a place lasted ----------
# until: the last year the place still stood as a living town or working site. js/app.js drops it from the maps of
# later chapters (stop year > until), so a chapter's map does not show places that were gone by then. If a later
# chapter names it (a focus or key object of that stop), it is drawn dimmed, as a ruin. Only clear, well-known ends
# are listed (sources already on each fact box); places that lived on in a smaller form are left on every map.
# ---------- Chapter 22 (1948: Independence and War) ----------
o("latrun","city","Latrun",{"at":[34.98,31.84]},3,"A strategic ridge and British police fort commanding the main highway from Tel Aviv to Jerusalem; fierce battles were fought here in 1948, prompting the Burma Road bypass.",["morris2008","burmaroad"],people="Arabs and Jews",since=1948)
o("kfaretzion","city","Kfar Etzion",{"at":[35.12,31.65]},3,"A religious kibbutz in the Judean Hills south of Jerusalem. Cut off in the 1948 war, it fell on 13 May 1948 and most of its defenders were killed after surrendering.",["morris2008","kfaretzion"],people="Jews",since=1948)
o("eilat","city","Eilat",{"at":[34.95,29.56]},3,"Israel's southernmost port on the Gulf of Aqaba (Red Sea), reached by Israeli troops at Umm Rashrash in March 1949.",["morris2008"],people="Jews",since=1948)
o("cairo","city","Cairo",{"at":[31.24,30.04]},1,"Capital of Egypt, founded beside Fustat in 969. In May 1948 Egypt dispatched armies north into Palestine and held the Gaza Strip under the February 1949 armistice.",["morris2008","armistice1949"],people="Egyptians; Jews until 1950s",since=1948)
o("beirut","city","Beirut",{"at":[35.50,33.89]},2,"Capital of Lebanon on the Mediterranean coast. Lebanese forces crossed into northern Galilee in 1948 and signed an armistice with Israel in March 1949.",["morris2008","armistice1949"],people="Arabs (Christians and Muslims)",since=1948)
o("israel","state","State of Israel",{"zone":"israel"},1,"Independent Jewish state proclaimed by David Ben-Gurion in Tel Aviv on 14 May 1948. Under the 1949 Armistice Agreements (the Green Line), Israel held roughly 78% of Mandatory Palestine.",["decl1948","armistice1949","morris2008"],people="Jews and Arab citizens",since=1948)
o("west_bank","region","West Bank",{"zone":"west_bank"},2,"Central hill country west of the Jordan River, including East Jerusalem, occupied by Transjordan's Arab Legion in 1948 and annexed by Jordan in 1950.",["morris2008","armistice1949"],people="Palestinian Arabs",since=1948)
o("jordan_state","state","Jordan",{"zone":"jordan"},2,"Hashemite Kingdom of Transjordan (renamed Jordan in 1949), independent from Britain in 1946. Its Arab Legion fought in the 1948 war and held East Jerusalem and the West Bank.",["morris2008","armistice1949"],people="Arabs",since=1948)
o("syria","state","Syria",{"zone":"syria"},2,"Syrian Republic, independent from the French Mandate in 1946. Syrian forces invaded northern Israel in May 1948 and signed an armistice in July 1949.",["morris2008","armistice1949"],people="Arabs, Kurds, minorities",since=1948)
o("lebanon_state","state","Lebanon",{"zone":"lebanon"},2,"Lebanese Republic, independent from France in 1943. Lebanese forces crossed into northern Galilee in 1948 and signed an armistice in March 1949.",["morris2008","armistice1949"],people="Arabs (Christians and Muslims)",since=1948)
o("iraq","state","Iraq",{"zone":"iraq"},2,"Hashemite Kingdom of Iraq. Sent an expeditionary force to Palestine in May 1948; Iraq did not sign a 1949 armistice, and over 120,000 Iraqi Jews left for Israel in 1950–1951.",["morris2008","stillman1991"],people="Arabs, Kurds, Jews (until 1951)",since=1948)
o("saudi_arabia","state","Saudi Arabia",{"zone":"saudi_arabia"},2,"Kingdom of Saudi Arabia, unified in 1932; sent a small contingent under Egyptian command in the 1948 war.",["morris2008"],people="Arabs",since=1948)
later("telaviv", 1948, "On 14 May 1948 David Ben-Gurion proclaimed the State of Israel at the Tel Aviv Museum on Rothschild Boulevard. In June 1948 the Altalena arms ship was shelled off its shore.",["decl1948","altalena"],people="Jews")
later("jerusalem", 1948, "Besieged in spring 1948 and relieved by the Burma Road; the Old City Jewish Quarter fell to Transjordan's Arab Legion on 28 May 1948, dividing the city along the Green Line until 1967.",["morris2008","burmaroad","armistice1949"],people="Jews and Arabs")
later("beersheba", 1948, "Ancient desert crossroads in the northern Negev, taken by Israeli forces in October 1948 and later developed as the capital of the Negev.",["morris2008"],people="Arabs and Jews")
later("rhodes", 1948, "Greek island in the Aegean where UN mediator Ralph Bunche hosted the 1949 armistice talks between Israel and Egypt, Lebanon, Jordan, and Syria.",["armistice1949"],people="Greeks")
later("rabbah", 1948, "Amman, capital of the Hashemite Kingdom of Transjordan (renamed Jordan in 1949), whose Arab Legion held the West Bank and East Jerusalem after the 1948 war.",["morris2008","armistice1949"],people="Arabs")
later("gaza", 1948, "Coastal city and surrounding strip administered by Egypt after the 1948–1949 war, absorbing roughly 200,000 Palestinian Arab refugees.",["morris2008","armistice1949"],people="Arabs")
later("egypt", 1948, "Kingdom of Egypt. Invaded southern Palestine in May 1948 and administered the Gaza Strip under the February 1949 Rhodes armistice.",["morris2008","armistice1949"],people="Egyptians; Jews until 1950s")


# ---------- Chapters 23-24 (1950-1967): modern states, regions, and places ----------
o("yemen","state","Yemen & Aden",{"zone":"yemen"},2,"Southern tip of the Arabian Peninsula, home to an ancient Jewish community; ~49,000 Yemenite Jews were airlifted to Israel from Aden in 1949–1950.",["magiccarpet","stillman1991"],people="Yemenis and Jews",since=1948)
o("amman","city","Amman",{"at":[35.93,31.95]},2,"Capital of Jordan; King Hussein ruled East Jerusalem and the West Bank from Amman until June 1967.",["shlaim2000","oren2002"],people="Jordanians",since=1948)
o("aden","city","Aden",{"at":[45.03,12.79]},3,"British-controlled port on the southern tip of Arabia; staging point where ~49,000 Yemenite Jews boarded planes for Israel during Operation Magic Carpet (1949–1950).",["magiccarpet"],people="Arabs and British",since=1950)
o("casablanca","city","Casablanca",{"at":[-7.59,33.57]},3,"Morocco's largest port and centre of Moroccan Jewry, from which tens of thousands of Jews emigrated to Israel in the 1950s and 1960s.",["stillman1991"],people="Moroccans and Jews",since=1950)
o("suez","city","Suez Canal",{"at":[32.55,29.97]},2,"Strategic waterway linking the Mediterranean and Red Sea; nationalised by Nasser in July 1956 and the front line of the 1967–1970 War of Attrition.",["suez1956","attrition"],people="Egyptians",since=1950)
o("sharm","city","Sharm el-Sheikh",{"at":[34.33,27.91]},3,"Coastal outpost at the southern tip of Sinai commanding the Straits of Tiran; taken by Israel in 1956, patrolled by UNEF until May 1967, and retaken in June 1967.",["suez1956","tiran1967"],people="Egyptians",since=1950)
o("luxembourg","city","Luxembourg",{"at":[6.13,49.61]},3,"European capital where Israel and West Germany signed the 1952 Reparations Agreement.",["reparations1952"],people="Luxembourgers",since=1950)
o("kinneret","city","Sea of Galilee",{"at":[35.58,32.82]},2,"Israel's primary freshwater lake (Lake Kinneret), intake point of the 1964 National Water Carrier pumping water south to the Negev.",["watercarrier"],people="Jews",since=1950)
o("golan","region","Golan Heights",{"at":[35.75,33.00]},2,"Basalt plateau overlooking the Sea of Galilee and northern Israel; captured from Syria on 9–10 June 1967.",["golan1967","oren2002"],people="Syrians, Druze, and Jews",since=1967)
o("khartoum","city","Khartoum",{"at":[32.56,15.50]},3,"Capital of Sudan, where the Arab League summit of September 1967 issued the 'Three Nos' resolution.",["khartoum1967"],people="Sudanese",since=1967)
later("jerusalem", 1950, "Seat of the Knesset, which passed the Law of Return in 1950, saw fierce protests over German reparations in 1952, and hosted the 1961 trial of Adolf Eichmann.",["lawofreturn","reparations1952","eichmann1961"],people="Jews and Arabs")
later("jerusalem", 1967, "Following fierce fighting at Ammunition Hill, Israeli paratroopers entered the Old City on 7 June 1967 and reached the Western Wall for the first time in 19 years; Israel unified the city under its jurisdiction.",["ammunitionhill","westernwall1967","oren2002"],people="Jews and Arabs")
later("gaza", 1967, "Coastal strip held by Egypt from 1948 to 1967 and captured by Israel in June 1967.",["oren2002"],people="Palestinian Arabs")
# ---------- Modern states & places needed by Chapters 25-26 (1973-2000) ----------
o("entebbe","city","Entebbe",{"at":[32.44,0.04]},3,"Airport on Lake Victoria in Uganda where Israeli commandos rescued 102 hijacked Air France hostages in Operation Thunderbolt on 4 July 1976.",["entebbe"],people="Ugandans",since=1973)
o("yamit","city","Yamit",{"at":[34.17,31.28]},3,"Israeli town built in northeastern Sinai in the 1970s and evacuated and dismantled in 1982 under the Egypt–Israel Peace Treaty.",["peacetreaty1979"],people="Jews",since=1973)
o("addisababa","city","Addis Ababa",{"at":[38.75,9.03]},3,"Capital of Ethiopia, departure point for the 36-hour Operation Solomon airlift of 14,325 Ethiopian Jews to Israel in May 1991.",["solomon1991"],people="Ethiopians and Jews",since=1982)
o("moscow","city","Moscow",{"at":[37.62,55.75]},3,"Capital of the USSR and Russia; departure hub for the ~1 million post-Soviet Jewish aliyah wave to Israel (1989–2000).",["soviet_aliyah"],people="Russians and Jews",since=1982)
o("arava","region","Arava Valley",{"at":[35.02,29.59]},3,"Desert border valley between Israel and Jordan where Yitzhak Rabin and King Hussein signed the Israel–Jordan Peace Treaty on 26 October 1994.",["jordan1994"],people="Israelis and Jordanians",since=1982)
later("jerusalem", 1973, "Scene of the Agranat Commission protests (1974), the 1977 Likud election victory, and President Anwar Sadat's historic address to the Knesset on 20 November 1977.",["agranat","sadat1977"],people="Jews and Arabs")
later("suez", 1973, "Crossed by Egyptian forces on 6 October 1973 and counter-crossed by Israeli forces on 15–16 October; reopened to Israeli shipping under the 1979 peace treaty.",["barlev","chinesefarm","peacetreaty1979"],people="Egyptians")
later("beirut", 1982, "Besieged by Israeli forces in 1982, forcing the PLO evacuation to Tunis; site of the Sabra and Shatila massacre (Sept 1982).",["lebanon1982","kahan1983"],people="Lebanese and Palestinians")
later("telaviv", 1982, "Site of the 400,000-strong 1982 protest, target of 1991 Iraqi Scud missiles, and scene of Yitzhak Rabin's assassination on 4 November 1995.",["kahan1983","gulfwar1991","rabin1995"],people="Jews and Arabs")


# ---------- Book Two (Persians, 550 BC): Iranian geography, western & eastern campaigns ----------
o("alborz","region","Alborz mountains",{"at":[51.9,36.2]},2,"High mountain wall along Iran's northern rim between the Iranian Plateau and the Caspian Sea.",["briant2002","potts"],cert=A)
o("caspian","sea","Caspian Sea",{"at":[51.5,40.5]},2,"Vast inland sea bordering northern Iran and the steppes of Central Asia.",["briant2002"],cert=A)
o("iranian_plateau","region","Iranian Plateau",{"at":[54.8,33.2]},2,"High arid plateau framed by the Zagros and Alborz ranges, linking Mesopotamia to Central Asia.",["briant2002","potts"],cert=A)
o("dasht_e_kavir","region","Dasht-e Kavir",{"at":[54.8,34.8]},3,"Great salt desert at the heart of the Iranian Plateau, forcing ancient caravan and royal roads around its northern and western rim.",["briant2002"],cert=A)
o("pteria","site","Pteria (Halys)",{"at":[34.85,40.02]},3,"Fortified Anatolian site east of the Halys River where Herodotus places the indecisive clash between Croesus of Lydia and Cyrus II (c. 547 BC).",["herodotus","briant2002"],since=-550,cert=T)
o("delphi","site","Delphi",{"at":[22.50,38.48]},3,"Sanctuary and oracle of Apollo in central Greece. In Greek tradition, King Croesus consulted Delphi before marching against Cyrus.",["herodotus","briant2002"],since=-550,cert=T)
o("miletus","city","Miletus (Ionia)",{"at":[27.28,37.53]},3,"Leading Ionian Greek port of the Aegean coast; came under Persian rule after Cyrus took Sardis.",["herodotus","briant2002"],people="Ionian Greeks",since=-550,cert=A)
o("tayma","city","Tayma",{"at":[38.55,27.63]},3,"Oasis city in northern Arabia where Babylon's king Nabonidus stayed for ten years, leaving Belshazzar in Babylon and alienating the priests of Marduk.",["abc7","kuhrt2007"],since=-550,cert=A)
o("parthia","region","Parthia",{"at":[58.0,37.2]},3,"North-eastern Iranian highland province along the route from Media toward Bactria and Central Asia.",["briant2002","kuhrt2007"],since=-550,cert=A)
o("bactria","city","Bactria (Balkh)",{"at":[66.90,36.76]},2,"Wealthy eastern Iranian heartland north of the Hindu Kush, incorporated into Cyrus's empire during his eastern campaigns.",["briant2002","kuhrt2007"],since=None,cert=A)
o("sogdia","region","Sogdia",{"at":[66.96,39.65]},3,"Fertile Central Asian frontier between the Oxus (Amu Darya) and Jaxartes (Syr Darya), marking the north-eastern edge of the Achaemenid Empire.",["briant2002","kuhrt2007"],since=None,cert=A)
o("jaxartes","site","Jaxartes (Syr Darya)",{"at":[69.62,40.28]},2,"North-eastern steppe frontier along the Syr Darya, where classical sources place Cyrus's final campaign against the Massagetae in 530 BC.",["herodotus","briant2002","iranica_cyrus"],since=-550,cert=D)
o("oxus","river","Oxus (Amu Darya)",{"at":[63.5,38.8]},3,"Great river of Central Asia flowing from the Pamir mountains past Bactria and Sogdia toward the Aral Sea.",["briant2002"],since=None,cert=A)

UNTIL = {
    "pteria": -400,
    "tayma": 700,
    "piramesses": -1070,    # abandoned at the end of the 20th dynasty; its stones reused at Tanis (Bietak; Kitchen)
    "hattusa": -1180,       # the Hittite capital burned and was abandoned c. 1180 BC (Bryce; Schachner)
    "ugarit": -1185,        # destroyed c. 1185 BC and never rebuilt (Yon)
    "emar": -1185,          # destroyed c. 1185 BC
    "izbetsartah": -1000,   # the Iron I village was abandoned around 1000 BC
    "qeiyafa": -970,        # a short-lived town of the early 10th century BC
    "choghazanbil": -640,    # sacked by Ashurbanipal c. 640 BC
    "dursharrukin": -705,   # Sargon's new capital, left unfinished and abandoned after his death in 705 BC
    "kalhu": -612,          # sacked with the fall of Assyria, 614-612 BC
    "ekron": -604,          # destroyed by Nebuchadnezzar in 604 BC, not rebuilt as a city
    "ajrud": -750,          # Kuntillet Ajrud: a way station of c. 800 BC
    "persepolis": -330,     # burned by Alexander in 330 BC
    "jotapata": 67,         # taken and razed by Vespasian in AD 67
    "gamla": 67,            # taken by the Romans in AD 67 and never resettled
    "machaerus": 72,        # taken and destroyed by Lucilius Bassus c. AD 72
    "herodium": 135,        # last held by the Bar Kokhba rebels
    "bethar": 135,          # fell in AD 135
    # peoples whose name had left the map (their label would be an anachronism later)
    "mycenaeans": -1100,    # the palace societies of Greece were gone by c. 1100 BC
    "seapeoples": -1150,    # last named in the reign of Ramesses III (c. 1180s-1150s BC)
    "shasu": -1100,         # the Egyptian term fades from the texts after the 20th dynasty
    "canaanites": -1000,    # the Late Bronze Canaanite city-state world ended in Iron I
    "arameans": -732,       # the last great Aramean kingdom, Damascus, fell to Assyria in 732 BC
    "israelk": -722,        # the northern kingdom fell to Assyria in 722 BC
    "philistines": -604,    # Ashkelon and Ekron destroyed by Nebuchadnezzar in 604 BC; the Philistines vanish as a people
    "ammon": -582,          # Ammon and Moab subdued by Nebuchadnezzar in 582 BC (Josephus, Ant. 10.181)
    "moab": -582,
    # checked for the late maps (638, 1099, 1517): ancient places that were gone or deserted by then
    "thebes": -30,          # after the Ptolemaic revolts Strabo (17.1.46, c. 25 BC) found only villages on the site
    "memphis": 700,         # eclipsed by Fustat after the Arab conquest (641); its ruins were quarried for Cairo
    "napata": 350,          # the Kushite town faded with the kingdom of Meroe in the 4th century AD
    "assur": 240,           # the Parthian city was sacked by the Sasanian Ardashir I c. AD 240 and never recovered (Andrae; Hauser)
    "nippur": 900,          # abandoned around the 9th century AD (Gibson, Oriental Institute excavations)
    "ctesiphon": 900,       # declined after Baghdad was founded in 762 and was deserted by the 10th century
    "dura": 257,            # taken by the Sasanians c. AD 256 and abandoned (Kraeling)
    "nehardea": 259,        # destroyed in war in 259 (Sherira Gaon)
    "anshan": -500,         # Tal-i Malyan / highland realm of Anshan: Cyrus II still styled himself King of Anshan (559–530 BC)
    "kartn": -1000,         # Kar-Tukulti-Ninurta declined after its founder's murder c. 1197 BC; only small later traces
    "yenoam": -1100,        # named only in New Kingdom Egyptian texts
    "megiddo": -350,        # the mound was abandoned in the Persian period, 4th century BC (Finkelstein)
    "hazor": -150,          # last a small Hellenistic citadel, 2nd century BC (Yadin; Ben-Tor)
    "lachish": -150,        # deserted after the Hellenistic period (Ussishkin)
    "gath": -800,           # Tell es-Safi was destroyed c. 830 BC, probably by Hazael, and never recovered (Maeir)
    "tirzah": -600,         # Tell el-Far'ah North was abandoned around 600 BC (de Vaux)
    "mycenae": 160,         # destroyed by Argos in 468 BC; Pausanias (2.16) saw only ruins c. AD 160
    "troy": 1350,           # Ilion shrank after the 6th century AD and was deserted in the late Byzantine period (Rose)
    "gadara": 749,          # ruined by the earthquake of 749
    "petra": 700,           # largely deserted by the 7th-8th century after the earthquakes of 363 and 551
    "sheba": 600,           # Marib declined after the final breach of its great dam, c. AD 570
    "caesarea": 1265,       # taken and razed by Baybars in 1265
    "ashkelon": 1270,       # razed by Baybars in 1270 and left empty
    "sardis": 1402,         # destroyed by Timur in 1402
    # checked on the 1517 map: more ancient names that had long left the map
    "libyans": -715,        # 'Libu' as Egypt's Libyan enemies and then dynasts; the Libyan dynasties ended c. 715 BC
    "zobah": -732,          # an Aramean kingdom; the Aramean states were absorbed by Assyria by 732 BC
    "wayshorus": -1000,     # the New Kingdom name of the fortified Sinai road (Hoffmeier)
    "cyrene": 700,          # declined after the Arab conquest of 643 and was deserted by the 8th century
    "pelusium": 1118,       # burned by Baldwin I of Jerusalem in 1118 and abandoned
    "tanis": 700,           # its last town faded in late antiquity; the site became the village of San el-Hagar
    "sippar": 200,          # occupation ends in the Parthian period
    "opis": 200,            # no longer named after the Seleucid period (Seleucia took over this stretch of the Tigris)
    # checked on the 1882 and 1917 maps
    "mizpah": -400,         # Tell en-Nasbeh lost its role once Jerusalem was restored and declined in the Persian period (Lipschits 2005)
    "leontopolis": 73,      # Vespasian had the Onias temple closed in AD 73 (Josephus, War 7.433-436)
    "hever": 135,           # the refugees' caves of the Bar Kokhba revolt, AD 132-135 (Yadin 1971)
    "fustat": 1517,         # after the fire of 1168 Fustat shrank into Old Cairo, a quarter of Cairo (Goitein 1967); no separate town later
    # checked on the 1917 map (Jerusalem zoom and Near East overview)
    "gezer": 100,           # Tell Gezer was abandoned as a town in the early Roman period (Dever 1993)
    "modein": 600,          # ancient Modi'in faded after the Byzantine period; modern Modi'in was founded in 1996 (Goldstein 1976; Bar-Kochva 1989)
    "dibon": 1400,          # ancient Dhiban was abandoned in the Mamluk period before modern resettlement in the 1950s (Tushingham 1972)
    "medeba": 800,          # ancient Medeba was deserted after the 8th-century earthquakes; modern Madaba was refounded in 1880 (Dearman 1989)
    "amathus": 600,         # Tell Ammata east of the Jordan faded in late antiquity (Josephus, Ant. 14; Sharon 2017)
    "kadesh": 300,          # Tell Nebi Mend on the Orontes faded after the Roman period (Bryce)
    "carchemish": 600,      # Europos/Carchemish declined after the Byzantine period (Bryce)
    "durkurigalzu": -500,   # Kassite royal city abandoned in the first millennium BC (Brinkman)
    "bozrah": -400,         # Edomite capital Busayra was abandoned in the Persian period (Ben-Yosef 2019)
    "pasargadae": -300,     # Cyrus's capital faded after the Achaemenid period (Briant 2002)
    "gozan": 100,           # Tell Halaf had no major city after the Hellenistic/Roman period (Younger 1998)
    "cuthah": 1000,         # Tell Ibrahim declined in the Islamic Middle Ages (Pummer 2016)
    "riblah": -500,         # ancient camp on the Orontes (Wiseman 1956)
    "ramothgilead": -500,   # Iron Age border fortress in Gilead
    "qarqar": -700,         # ancient Aramean/Assyrian battle site at Tell Qarqur (Yamada 2000)
    "behistun": -400,       # Achaemenid rock inscription of Darius I, 520 BC (Kuhrt 2007)
    "dor": 1291,            # Tel Dor / Crusader Merle deserted after the late 13th century
    "sura": 1050,           # Babylonian Talmudic academy ended in the 11th century (Sherira; Gafni 1990)
    "pumbedita": 1038,      # Babylonian Talmudic academy ended with Hai Gaon in 1038 (Sherira; Gafni 1990)
}
for _id, _y in UNTIL.items():
    next(x for x in O if x["id"] == _id)["until"] = _y   # an unknown id stops the build

# ---------- the name a place went by from a stop year on (map label and fact box title; js/app.js objAt) ----------
NAMES = {
    "akko": [(1099, "Acre (Akko)")],                                   # Crusader Acre (Saint-Jean d'Acre); Ptolemais is the Hellenistic-Roman name
    "bethshean": [(-167, "Scythopolis (Beth-Shean)"), (638, "Beisan (Beth-Shean)")],   # Greek Scythopolis from the 3rd c. BC; Arabic Baysan
    "joppa": [(638, "Jaffa (Joppa)")],                                 # Arabic Yafa
    "paneas": [(638, "Banias (Paneas)")],                              # Arabic Baniyas
    "rabbah": [(-167, "Philadelphia (Rabbah)"), (638, "Amman (Rabbah)")],   # renamed Philadelphia under Ptolemy II; Arabic Amman
    "constantinople": [(1453, "Constantinople (Istanbul)")],           # Ottoman capital from 1453; Kostantiniyye officially, Istanbul in common use
    "shechem": [(638, "Nablus (Shechem)")],                            # Flavia Neapolis / Arabic Nablus from late antiquity on
    "hamath": [(638, "Hama (Hamath)")],                                # Arabic Hama
    "ecbatana": [(638, "Hamadan (Ecbatana)")],                         # Persian Hamadan
    "smyrna": [(1930, "Izmir (Smyrna)")],
    "cyprus": [(-1000, "Cyprus")],                                     # Alashiya is the Late Bronze Age name (14th-12th c. BC)                              # official Turkish name from 1930
}
for _id, _ns in NAMES.items():
    next(x for x in O if x["id"] == _id)["names"] = [list(n) for n in _ns]   # an unknown id stops the build

# ---------- 2000-2026 (Chapters 27-28): Second Intifada, Abraham Accords, October 7 & Book One Finale ----------
later("beirut", 2000, "Capital of Lebanon on the Mediterranean coast, centre of Lebanese politics and a major focus of the 1982, 2006, and 2024 conflicts involving Israel and Hezbollah.", ["lebanon2006","lebanon2024"], people="Lebanese")
later("cairo", 2000, "Capital of Egypt on the Nile, heir to ancient Fustat and home to a major Jewish community until the mid-20th century; site of Arab–Israeli diplomacy from 1979 onward.", ["abraham2020"], people="Egyptians")
o("sderot","city","Sderot",{"at":[34.60,31.52]},3,"An Israeli town in the western Negev, less than two kilometres from the Gaza Strip. Sderot endured years of rocket fire after 2005 and was attacked on 7 October 2023.",["hamas2007","irondome","oct7"],people="Israelis",since=2000,cert=A,
  facts=[("Sderot was among the communities most heavily hit by Gaza rocket fire from 2005 onward, prompting the development of Iron Dome.",A,["hamas2007","irondome"]),("Hamas gunmen infiltrated Sderot on 7 October 2023, killing civilians and police.",A,["oct7"])])
o("abudhabi","city","Abu Dhabi",{"at":[54.37,24.45]},2,"Capital of the United Arab Emirates. In September 2020 the UAE became the first Gulf state to normalize relations with Israel under the Abraham Accords.",["abraham2020"],people="Emiratis",since=2000,cert=A,
  facts=[("The UAE signed the Abraham Accords with Israel on 15 September 2020, opening embassies, trade, and direct flights.",A,["abraham2020"])])
o("manama","city","Manama",{"at":[50.58,26.22]},2,"Capital of Bahrain, which signed the Abraham Accords alongside the UAE on 15 September 2020.",["abraham2020"],people="Bahrainis",since=2000,cert=A,
  facts=[("Bahrain normalized diplomatic relations with Israel in September 2020 under the Abraham Accords.",A,["abraham2020"])])
o("rabat","city","Rabat",{"at":[-6.84,34.02]},2,"Capital of Morocco, home to one of the largest historic Jewish communities in the Arab world. Morocco normalized relations with Israel in December 2020.",["abraham2020"],people="Moroccans",since=2000,cert=A,
  facts=[("Morocco agreed to normalize relations with Israel in December 2020, restoring direct flights and diplomatic ties.",A,["abraham2020"])])
later("khartoum", 2000, "Capital of Sudan, where the Arab League issued its 1967 'Three Noes' resolution. In October 2020 Sudan agreed to normalize relations with Israel.", ["abraham2020"], people="Sudanese")
o("reim","site","Re'im (Nova site)",{"at":[34.46,31.38]},3,"A kibbutz and nearby open ground in Israel's Gaza envelope where the Supernova music festival was held on 7 October 2023. Over 360 people were killed at the festival and dozens taken hostage.",["oct7","hostages2023"],people="Israelis",since=2023,cert=A,
  facts=[("The Nova music festival near Kibbutz Re'im was the single deadliest site of the 7 October 2023 attack.",A,["oct7"])])
o("sanaa","city","Sana'a",{"at":[44.21,15.37]},2,"Capital of Yemen, held by the Iran-backed Houthi movement. From late 2023 Houthi forces fired long-range missiles and drones at Israel and attacked Red Sea shipping.",["iran2025"],people="Yemenis",since=2023,cert=A,
  facts=[("Houthi forces in Yemen launched missile and drone attacks toward Israel and Red Sea shipping from October 2023 onward.",A,["iran2025"])])
o("tehran","city","Tehran",{"at":[51.39,35.69]},2,"Capital of Iran. Long-running shadow conflict between Iran and Israel escalated into direct missile and air strikes in 2024, the June 2025 Twelve-Day War, and renewed wider war in February 2026.",["iran2025","iran2026"],people="Iranians",since=2023,cert=A,
  facts=[("Iran and Israel traded direct strikes in April and October 2024, fought the June 2025 Twelve-Day War, and entered a wider US–Israel–Iran war in February 2026.",A,["iran2025","iran2026"])])

o("beeri","site","Kibbutz Be'eri",{"at":[34.49,31.42]},3,"A kibbutz in Israel's Gaza envelope, four kilometres east of the Gaza Strip. On 7 October 2023 Hamas-led gunmen overran Be'eri, killing over 100 residents and taking dozens hostage.",["oct7","hostages2023"],people="Israelis",since=2023,cert=A,
  facts=[("Kibbutz Be'eri was among the communities worst hit in the 7 October 2023 attack.",A,["oct7"])])

# ---------- Book Two Chapters 1–2 (c. 2700 BC Elam & Indo-Iranians; c. 1000 BC Zarathustra & Media) ----------
o("dasht_e_lut","region","Dasht-e Lut",{"at":[58.80,30.60]},2,"A vast salt and sand desert in south-eastern Iran. Together with the Dasht-e Kavir to the north, it forms the arid heart of the Iranian Plateau, channelling ancient towns and caravan roads along the wetter mountain rims.",["iranica_elam"],cert=A,
  facts=[("Iran's central deserts — Dasht-e Kavir and Dasht-e Lut — pushed early cities and trade corridors into the foothills of the Zagros and Alborz mountains.",A,["iranica_elam"])])
o("damavand","site","Mount Damavand",{"at":[52.11,35.95]},2,"Iran's highest peak (5,610 m), a snow-capped volcanic cone rising in the Alborz range south of the Caspian Sea. Damavand is both a defining geographic landmark and a sacred mountain in Iranian epic tradition.",["iranica_elam"],cert=A,
  facts=[("At 5,610 metres, Mount Damavand is the highest peak in the Middle East and an enduring emblem of the Iranian highlands.",A,["iranica_elam"])])
o("steppe","region","Central Asian Steppe",{"at":[64.00,44.50]},2,"The northern Eurasian grasslands of the Bronze Age Sintashta and Andronovo archaeological horizons (c. 2100–1400 BC), linked by archaeologists and linguists to the early Indo-Iranian chariot-using pastoralists who moved south toward the Oxus and Iran.",["sintashta2007","iranica_aryans"],cert=D,
  facts=[("Archaeological and linguistic evidence points to Indo-Iranian pastoralists moving south from the Sintashta-Andronovo steppe zone toward Central Asia and Iran during the second millennium BC.",D,["sintashta2007","iranica_aryans"])])
o("sistan","region","Sistan (Eastern Iran)",{"at":[61.50,31.00]},2,"An oasis basin around Lake Hamun on the eastern rim of the Iranian Plateau. Old Avestan geography and Zoroastrian tradition associate eastern Iran and neighbouring Bactria with the early community of Zarathustra.",["iranica_gathas","zoroaster_date"],cert=D,
  facts=[("The archaic Old Avestan language of the Gathas points to an eastern Iranian / Central Asian homeland for Zarathustra's community.",D,["iranica_gathas","zoroaster_date"])])
o("yazd","city","Yazd",{"at":[54.36,31.90]},2,"An ancient desert-edge oasis city in central Iran and the historic heart of Iran's living Zoroastrian community, home to the Atash Behram fire temple whose sacred flame has been tended for centuries.",["boyce1979","iranica_atas"],people="Persians",cert=A,
  facts=[("Yazd preserves Iran's oldest surviving Zoroastrian community and the Atash Behram fire temple, where sacred fire symbolises Asha (truth and light).",A,["boyce1979","iranica_atas"])])
o("parsua","region","Parsua",{"at":[46.50,35.30]},2,"A highland district in the central Zagros named alongside the Medes (Madai) in the 844 and 835 BC annals of Assyrian king Shalmaneser III — the earliest surviving written mention of Persians in history.",["black_obelisk","iranica_media"],people="Persians",cert=A,
  facts=[("Assyrian king Shalmaneser III's annals of 844 BC record tribute from twenty-seven rulers of Parsua, the earliest written reference to the Persians.",A,["black_obelisk","iranica_media"])])
