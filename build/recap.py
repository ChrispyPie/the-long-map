"""'The story so far': a short recap before Chapters 2-10 (reel jews-<year>-recap, recorded with build/narrate.py).

Very high level, no details: one or two lines per earlier chapter, so the recap grows with the book
(about 20 s before Chapter 2, about a minute and a half before Chapter 6, a little longer before Chapter 7, and longer still before Chapter 8, and longer again before Chapter 9). Newly written lines (not the chapters' own),
labelled and sourced like every other line; tradition stays tradition. Map moves only (no years, no borders),
so the map underneath stays the one the chapter starts on. It plays before the chapter's opening film or its
quick version, has its own Skip, and can be switched off (the ⚙ setting, or the checkbox on the Quick/Full card).
Each chapter's recap is its own recorded reel; no audio is shared between them.
"""
A, D, T, F = "attested", "disputed", "tradition", "frame"
def cap(text, cert, src=(), claims=None, ref=None, display=None):
    c = {"type": "caption", "text": text, "cert": cert, "src": list(src)}
    c["claims"] = claims if claims is not None else ([] if cert == F else [[text, cert, list(src)]])
    if ref: c["ref"] = ref
    if display: c["display"] = display
    return c
def fo(c, k): return {"type": "focus", "c": c, "k": k}
def B(text, cert, src=(), vis=(), **kw): return {"steps": list(vis) + [cap(text, cert, src, **kw)]}

OPEN = lambda: B("The story so far.", F, vis=[fo([35.4, 31.6], 2.4)])
# one block per finished chapter
CH1 = [B("In twelve oh seven BC, an Egyptian victory stone names a people called Israel, in Canaan. It is the oldest known mention of the name.",
         A, ["stele", "kitchen4", "hasel"], vis=[fo([33.2, 30.6], 2.3)],
         display="In 1207 BC, an Egyptian victory stone names a people called Israel, in Canaan. It is the oldest known mention of the name."),
       B("Canaan is ruled by Egypt then, in a world of great empires.", A, ["morris", "bryce2006"])]
CH2 = [B("Then the old world of the Bronze Age breaks down. Philistines settle on the coast, and small villages fill the hills.",
         A, ["cline", "killebrew", "fink2013"], vis=[fo([35.0, 31.9], 4.5)]),
       B("Jewish tradition remembers this as the time of the Judges, and of the first kings.", T, ["bible"], ref="Judges; 1 Samuel 8–10")]
CH3 = [B("The Bible tells of David and Solomon, ruling from Jerusalem, and of the temple Solomon built.", T, ["bible"], ref="2 Samuel 5; 1 Kings 6",
         vis=[fo([35.235, 31.777], 9)]),
       B("How large their kingdom was is debated. But by about nine thirty BC there are two kingdoms: Israel in the north, and Judah in the south.",
         D, ["mazar2010", "finksilb2006", "biran1995"], vis=[fo([35.3, 32.2], 5.0)],
         claims=[["How large their kingdom was is debated.", D, ["mazar2010", "finksilb2006"]],
                 ["By about 930 BC there are two kingdoms: Israel in the north, and Judah in the south.", A, ["biran1995", "mazar2010"]]],
         display="How large their kingdom was is debated. But by about 930 BC there are two kingdoms: Israel in the north, and Judah in the south.")]
CH4 = [B("Pharaoh Sheshonq, the Bible's Shishak, marches through the land, and lists the places he took on a temple wall at Karnak.",
         A, ["wilson2005", "kitchen1996"], vis=[fo([33.5, 31.0], 3.4)]),
       B("Israel grows strong under Omri and Ahab, with its capital at Samaria. Then Assyria arrives, and King Jehu pays it tribute.",
         A, ["franklin2004", "grayson1996", "bmblackobelisk"], vis=[fo([38.5, 33.6], 2.0)])]

CH5 = [B("Under Jeroboam the Second, Israel grows rich, and the prophets Amos and Hosea speak of justice and faithfulness.",
         T, ["bible", "fink2013"], ref="2 Kings 14:23–29; Amos; Hosea", vis=[fo([35.25, 32.25], 7.0)],
         claims=[["Under Jeroboam the Second, Israel grows rich.", D, ["fink2013", "reisner1924"]],
                 ["The prophets Amos and Hosea speak of justice and faithfulness.", T, ["bible"]]]),
       B("Then Assyria returns to stay. Tiglath-pileser the Third takes Damascus and Galilee, and in seven twenty two BC Samaria falls.",
         A, ["tadmor2011", "grayson1975", "frame2021"], vis=[fo([36.6, 33.4], 3.0)],
         display="Then Assyria returns to stay. Tiglath-pileser III takes Damascus and Galilee, and in 722 BC Samaria falls."),
       B("Many of Israel's people are carried off to Assyria. In the south, Judah survives, as a vassal of the empire.",
         A, ["younger1998", "frame2021"], vis=[fo([35.2, 31.7], 6.0)])]


CH6 = [B("Then Hezekiah of Judah prepares for war, and Sennacherib of Assyria takes Lachish and shuts the king up in Jerusalem like a bird in a cage.",
         A, ["grayson2012", "ussishkin2004"], vis=[fo([35.1, 31.6], 6.0)]),
       B("The Bible and the Assyrian annals tell two different endings. Jerusalem is not taken, and Judah survives, smaller.",
         D, ["grayson2012", "bible", "grabbe2003"],
         claims=[["The Bible and the Assyrian annals tell two different endings.", D, ["grayson2012", "bible", "grabbe2003"]],
                 ["Jerusalem is not taken, and Judah survives, smaller.", A, ["grayson2012", "finknaaman2004"]]]),
       B("Sennacherib is later killed by his own son. The city has been spared.",
         A, ["grayson1975"], vis=[fo([35.235, 31.777], 8)])]

CH7 = [B("Then Babylon takes Jerusalem and burns the city. Many are taken east; a remnant remains in the land of Benjamin.",
         A, ["shiloh1984", "lipschits2005", "barstad1996"], vis=[fo([35.2, 31.7], 6.0)],
         claims=[["Babylon takes Jerusalem and burns the city.", A, ["shiloh1984", "lipschits2005"]],
                 ["Many are taken east; a remnant remains in Benjamin.", A, ["barstad1996", "lipschits2005", "weidner1939"]]]),
       B("Clay tablets in Babylon name Yaukin, king of Judah, still fed at the emperor's table. The Bible says the Temple was destroyed.",
         A, ["weidner1939", "bible"], vis=[fo([44.42, 32.54], 6)],
         claims=[["Tablets in Babylon name Yaukin, king of Judah.", A, ["weidner1939"]],
                 ["The Bible says the Temple was destroyed.", T, ["bible"]]]),
       B("The land is not empty, and a generation later a Persian king will take Babylon itself.",
         A, ["barstad1996", "abc7"], vis=[fo([40.0, 33.0], 1.8)])]

CH8 = [B("Then a Persian king takes Babylon, without a battle in the Babylonian chronicle, and some of Judah's people come home.",
         A, ["abc7", "stern2001"], vis=[fo([40.0, 33.0], 1.8)],
         claims=[["A Persian king takes Babylon without a battle, in the Babylonian chronicle.", A, ["abc7"]],
                 ["Some of Judah's people come home.", A, ["stern2001"]]]),
       B("The land becomes Yehud, a small Persian province, not a restored kingdom of David. A temple stands again in Jerusalem.",
         A, ["stern2001", "grabbe2004", "bible"], vis=[fo([35.2, 31.7], 6.0)],
         claims=[["Yehud is a small Persian province, not a restored kingdom of David.", A, ["stern2001", "grabbe2004"]],
                 ["A temple stands again in Jerusalem, in the biblical account of a Second Temple.", T, ["bible"]]]),
       B("Jewish life now exists in two places: in Yehud, and among families who stay in the east. In time, new empires will come to this land.",
         A, ["stern2001", "alstola2020"], vis=[fo([40.0, 33.0], 1.8)],
         claims=[["Jewish life continues both in Yehud and among families who stay in the east.", A, ["stern2001", "alstola2020"]]])]

CH9 = [B("Then Alexander's empire takes the land, and Greek-speaking kings rule it. In a crisis remembered in the books of the Maccabees, a revolt begins in the hills.",
         A, ["arrian", "maccabees", "schwartz2008"], vis=[fo([35.2, 31.8], 5.0)],
         claims=[["Alexander's empire and the Greek-speaking kingdoms after him rule the land.", A, ["arrian", "grabbe2008"]],
                 ["The books of the Maccabees remember a crisis and a revolt in the hills.", T, ["maccabees", "schwartz2008"]]]),
       B("The Temple is dedicated again, a memory kept in the festival of Hanukkah, and a priestly family, the Hasmoneans, becomes a ruling house.",
         A, ["maccabees", "josephusant", "tcherikover1959"], vis=[fo([35.235, 31.777], 8)],
         claims=[["The rededication of the Temple is remembered in Hanukkah.", T, ["maccabees", "schwartz2008"]],
                 ["The Hasmonean family becomes a ruling house.", A, ["josephusant", "tcherikover1959"]]])]

CH10 = [B("Then Rome comes. In sixty three BC Pompey takes the Temple mount, and Judaea becomes a smaller land, paying tribute to Rome.",
          A, ["josephusant14", "cassiusdio"], vis=[fo([35.235, 31.777], 8)],
          display="Then Rome comes. In 63 BC Pompey takes the Temple mount, and Judaea becomes a smaller land, paying tribute to Rome."),
        B("Rome's civil wars sweep over the land, and in thirty seven BC Herod, named king by the Roman Senate, takes Jerusalem.",
          A, ["josephusant14", "appian"], vis=[fo([35.3, 31.9], 5.0)],
          display="Rome's civil wars sweep over the land, and in 37 BC Herod, named king by the Roman Senate, takes Jerusalem.")]

CH11 = [B("Herod rules for more than thirty years. He rebuilds the Temple on a vast platform, and when he dies his kingdom is split among three sons, under Rome.",
          A, ["josephusant15", "josephusant17", "richardson1996"], vis=[fo([35.235, 31.777], 8)],
          display="Herod rules for more than 30 years. He rebuilds the Temple on a vast platform, and when he dies his kingdom is split among three sons, under Rome.")]

CH12 = [B("Judaea becomes a Roman province. A great revolt breaks out, and in the year seventy the Romans burn the Second Temple and destroy Jerusalem.",
          A, ["josephuswar2", "josephuswar6", "dio66"], vis=[fo([35.235, 31.777], 8)],
          display="Judaea becomes a Roman province. A great revolt breaks out, and in AD 70 the Romans burn the Second Temple and destroy Jerusalem.")]

CH13 = [B("After Masada falls, a last revolt under Bar Kokhba is crushed in the year one hundred and thirty five. Jerusalem becomes a Roman colony, closed to Jews.",
          A, ["josephuswar7", "dio69", "eusebiushe4"], vis=[fo([35.235, 31.777], 8)],
          display="After Masada falls, a last revolt under Bar Kokhba is crushed in AD 135. Jerusalem becomes a Roman colony, closed to Jews.")]

CH14 = [B("Without the Temple, the sages write down the Mishnah, and later the two Talmuds. Rome turns Christian, and for a time Persia takes Jerusalem.",
          A, ["mishnah", "stemberger1996", "sebeos"], vis=[fo([38.5, 32.3], 2.8)])]

CH15 = [B("Arab armies take Jerusalem, and Jews may live in the city again. The Dome of the Rock rises on the mount, and the Bible is pointed in Tiberias.",
          A, ["theophanes", "gil1992", "domeinscription", "yeivin1980"], vis=[fo([35.235, 31.777], 8)])]

CH16 = [B("Crusaders attack the Jews of the Rhineland and take Jerusalem in the year ten ninety nine. Saladin takes it back, and Jews return.",
          A, ["hebrewchronicles", "gestafrancorum", "ibnathir", "prawer1988"], vis=[fo([35.235, 31.777], 8)],
          display="Crusaders attack the Jews of the Rhineland and take Jerusalem in 1099. Saladin takes it back, and Jews return.")]

CH17 = [B("Spain expels its Jews in fourteen ninety two, and many find refuge with the Ottomans, who take the land in fifteen seventeen. Safed becomes a town of law and mysticism.",
          A, ["alhambradecree", "ray2013", "finkel2005", "david1999"], vis=[fo([30.0, 37.0], 1.4)],
          display="Spain expels its Jews in 1492, and many find refuge with the Ottomans, who take the land in 1517. Safed becomes a town of law and mysticism.")]

CH18 = [B("A false messiah, Sabbatai Zevi, stirs the Jewish world in sixteen sixty five and then converts. Small groups keep going up to Jerusalem, Safed, Tiberias and Hebron.",
          A, ["scholem1973", "barnai1992"], vis=[fo([33.0, 35.0], 2.4)],
          display="A false messiah, Sabbatai Zevi, stirs the Jewish world in 1665 and then converts. Small groups keep going up to Jerusalem, Safed, Tiberias and Hebron.")]

CH19 = [B("After pogroms in Russia, pioneers found farming villages from eighteen eighty two. Herzl calls the first Zionist congress, Hebrew is spoken again, and Tel Aviv and the first kibbutz are born.",
          A, ["klier2011", "vital1975", "baselprogram", "fellman1973", "near1992"], vis=[fo([34.9, 32.2], 5)],
          display="After pogroms in Russia, pioneers found farming villages from 1882. Herzl calls the first Zionist congress, Hebrew is spoken again, and Tel Aviv and the first kibbutz are born.")]

CH20 = [B("In nineteen seventeen Britain promises a Jewish national home in Palestine and takes Jerusalem. Under the Mandate, settlement grows, riots break out in nineteen twenty nine, and Britain proposes partition.",
          A, ["balfour1917", "mandate1922", "shaw1930", "peel1937"], vis=[fo([35.1, 31.9], 5)],
          display="In 1917 Britain promises a Jewish national home in Palestine and takes Jerusalem. Under the Mandate, settlement grows, riots break out in 1929, and Britain proposes partition.")]

# From Chapter 18 on, the first thirteen chapters are told as five eras (new lines, new recording), so the recap
# stays well under 200 s however long the book grows.
ERAS = [B("In twelve oh seven BC, an Egyptian stone names a people called Israel, in Canaan. Tradition remembers judges, and the kings David and Solomon. By about nine thirty BC there are two kingdoms, Israel and Judah.",
          D, ["stele", "bible", "mazar2010", "finksilb2006"], vis=[fo([35.3, 31.9], 4.5)],
          claims=[["An Egyptian stone of 1207 BC names Israel.", A, ["stele", "kitchen4"]],
                  ["The judges and the united kingdom of David and Solomon are tradition; its size is debated.", T, ["bible", "mazar2010", "finksilb2006"]],
                  ["By about 930 BC there are two kingdoms.", A, ["biran1995", "mazar2010"]]],
          display="In 1207 BC, an Egyptian stone names a people called Israel, in Canaan. Tradition remembers judges, and the kings David and Solomon. By about 930 BC there are two kingdoms, Israel and Judah."),
        B("Assyria destroys the northern kingdom in seven twenty two BC. Judah survives, until Babylon burns Jerusalem and carries many into exile. The Bible says the Temple fell too.",
          A, ["tadmor2011", "frame2021", "lipschits2005", "bible"], vis=[fo([40.0, 33.0], 1.8)],
          claims=[["Assyria destroys Israel in 722 BC.", A, ["tadmor2011", "frame2021"]],
                  ["Babylon burns Jerusalem and deports many.", A, ["lipschits2005", "shiloh1984"]],
                  ["The Bible says the Temple was destroyed.", T, ["bible"]]],
          display="Assyria destroys the northern kingdom in 722 BC. Judah survives, until Babylon burns Jerusalem and carries many into exile. The Bible says the Temple fell too."),
        B("Persia lets exiles return to a small province, Yehud. Greek kings follow, and a revolt remembered at Hanukkah makes the Hasmoneans a ruling house.",
          A, ["stern2001", "abc7", "maccabees", "josephusant"], vis=[fo([35.2, 31.8], 5.0)],
          claims=[["Persia rules Yehud, a small province.", A, ["stern2001", "abc7"]],
                  ["The revolt is remembered in Hanukkah.", T, ["maccabees"]],
                  ["The Hasmoneans become a ruling house.", A, ["josephusant", "tcherikover1959"]]]),
        B("Rome takes control in sixty three BC, and Herod, its client king, rebuilds the Temple on a vast platform.",
          A, ["josephusant14", "josephusant15", "richardson1996"], vis=[fo([35.235, 31.777], 8)],
          display="Rome takes control in 63 BC, and Herod, its client king, rebuilds the Temple on a vast platform."),
        B("In the year seventy Rome destroys the Temple, and after Bar Kokhba's revolt Jerusalem is closed to Jews.",
          A, ["josephuswar6", "dio66", "dio69"], vis=[fo([35.235, 31.777], 8)],
          display="In AD 70 Rome destroys the Temple, and after Bar Kokhba's revolt Jerusalem is closed to Jews.")]
CH21 = [B("In nineteen thirty nine Britain shuts the gates of Palestine just as Nazi Germany murders six million European Jews in the Shoah, leaving survivors demanding a state.",
          A, ["whitepaper1939", "yadvashem", "ushmm"], vis=[fo([19.2, 50.0], 2.2)],
          display="In 1939 Britain shuts the gates of Palestine just as Nazi Germany murders six million European Jews in the Shoah, leaving survivors demanding a state.")]
CH22 = [B("After the United Nations votes for partition, Israel declares independence in nineteen forty eight and survives the war that follows.",
          A, ["shapira2012", "shlaim2000"], vis=[fo([35.0, 31.8], 5)],
          display="After the UN votes for partition, Israel declares independence in 1948 and survives the war that follows.")]
CH23 = [B("Through the nineteen fifties and sixties, mass immigration from Europe and Arab lands doubles Israel's population as it builds a state and fights in Sinai.",
          A, ["lawofreturn", "stillman1991", "suez1956"], vis=[fo([35.0, 31.5], 4)],
          display="Through the 1950s and 1960s, mass immigration from Europe and Arab lands doubles Israel's population as it builds a state and fights in Sinai.")]

CH21_M = [B("In nineteen thirty nine Britain closes Palestine's doors just before the Holocaust murders six million European Jews.",
          A, ["whitepaper1939", "yadvashem", "ushmm"], vis=[fo([21.0, 50.5], 2.5)],
          display="In 1939 Britain closes Palestine's doors just before the Holocaust murders six million European Jews.")]
CH22_M = [B("After the United Nations votes for partition, Israel declares independence in nineteen forty eight and survives the war that follows.",
          A, ["shapira2012", "shlaim2000"], vis=[fo([35.0, 31.8], 5)],
          display="After the UN votes for partition, Israel declares independence in 1948 and survives the war that follows.")]
CH23_M = [B("Through the nineteen fifties and sixties, mass immigration from Europe and Arab lands doubles Israel's population as it builds a state.",
          A, ["shapira2012", "shlaim2000"], vis=[fo([35.0, 31.5], 4)],
          display="Through the 1950s and 1960s, mass immigration from Europe and Arab lands doubles Israel's population as it builds a state.")]
CH24 = [B("In June nineteen sixty seven, Israel defeats Egypt, Jordan, and Syria in six days, taking Sinai, the West Bank, East Jerusalem, and the Golan Heights.",
          A, ["shapira2012", "shlaim2000"], vis=[fo([35.0, 31.5], 4.5)],
          display="In June 1967, Israel defeats Egypt, Jordan, and Syria in six days, taking Sinai, the West Bank, East Jerusalem, and the Golan Heights.")]
CH25 = [B("In October nineteen seventy three Egypt and Syria strike on Yom Kippur; Israel turns the tide, and in nineteen seventy nine signs peace with Egypt.",
          A, ["rabinovich2004", "peacetreaty1979"], vis=[fo([33.5, 30.8], 4.5)],
          display="In October 1973 Egypt and Syria strike on Yom Kippur; Israel turns the tide, and in 1979 signs peace with Egypt.")]

# Compressed medieval-to-modern bridge for chapters 25+ so the recap stays well under 200 seconds
ERAS_LATE = [
    B("Through Roman, Arab, Crusader, and Ottoman rule, Jewish learning endures in the Talmud, Safed, and communities across the diaspora.",
      A, ["mishnah", "gil1992", "cohen1984"], vis=[fo([35.2, 31.8], 4.5)]),
    B("From the eighteen eighties pioneers revive Hebrew and build new towns, and in nineteen seventeen Britain issues the Balfour Declaration.",
      A, ["shapira2012", "balfour1917"], vis=[fo([35.0, 32.0], 5)],
      display="From the 1880s pioneers revive Hebrew and build new towns, and in 1917 Britain issues the Balfour Declaration."),
]

def recap_modern(n_done):
    """from Chapter 25: ancient eras + compressed medieval/modern bridge + one beat per chapter from 21 on"""
    blocks = [CH21_M, CH22_M, CH23_M, CH24, CH25][:n_done - 20]
    beats = [OPEN()] + ERAS + ERAS_LATE + [b for blk in blocks for b in blk]
    import copy; beats = copy.deepcopy(beats)
    beats[0]["chapter"] = "The story so far"; beats[0]["ambient"] = "desert"
    beats[-1]["pauseAfter"] = 1200
    return beats

def recap_eras(n_done):
    """from Chapter 18: eras for Chapters 1-13, then one block per later chapter"""
    blocks = [CH14, CH15, CH16, CH17, CH18, CH19, CH20, CH21, CH22, CH23][:n_done - 13]
    beats = [OPEN()] + ERAS + [b for blk in blocks for b in blk]
    import copy; beats = copy.deepcopy(beats)
    beats[0]["chapter"] = "The story so far"; beats[0]["ambient"] = "desert"
    beats[-1]["pauseAfter"] = 1200
    return beats

# from Chapter 10 on the recap must stay under about 200 s, so a few early detail lines are left out (chapter, line)
TRIM = {9: {(3, 0), (4, 0), (5, 2), (6, 2)}, 10: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2)},
        11: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2), (7, 1)},
        12: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2), (7, 1), (1, 1)},
        13: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2), (7, 1), (1, 1), (3, 1), (8, 1)},
        14: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2), (7, 1), (1, 1), (3, 1), (8, 1)},
        15: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2), (7, 1), (1, 1), (3, 1), (8, 1), (2, 1)},
        16: {(0, 1), (3, 0), (4, 0), (5, 2), (6, 1), (6, 2), (7, 1), (1, 1), (3, 1), (8, 1), (2, 1), (5, 1)}}
def recap(n_done):
    """the recap before chapter n_done + 1"""
    drop = TRIM.get(n_done, set())
    blocks = [CH1, CH2, CH3, CH4, CH5, CH6, CH7, CH8, CH9, CH10, CH11, CH12, CH13, CH14, CH15, CH16][:n_done]
    beats = [OPEN()] + [b for c, blk in enumerate(blocks) for i, b in enumerate(blk) if (c, i) not in drop]
    import copy; beats = copy.deepcopy(beats)
    beats[0]["chapter"] = "The story so far"; beats[0]["ambient"] = "desert"
    beats[-1]["pauseAfter"] = 1200
    return beats

MODERN_ERAS = [
    B("From the Mishnah through Arab, Crusader, and Ottoman rule, Jewish learning and diaspora life endure across the Mediterranean and Europe, while small communities keep returning to the land.",
      A, ["shapira2012"], vis=[fo([35.2, 31.8], 4.0)]),
    B("In the late nineteenth and early twentieth centuries, Zionist pioneers build new towns and farms, Britain issues the Balfour Declaration, and the Shoah murders six million European Jews.",
      A, ["balfour1917", "friedlander2007"], vis=[fo([35.1, 31.9], 5.0)]),
    B("In nineteen forty eight, Israel declares independence and absorbs refugees from Europe and the Arab world. In nineteen sixty seven, the Six Day War brings Jerusalem's Old City, the West Bank, Gaza, Sinai, and the Golan under Israeli control.",
      A, ["shapira2012"], vis=[fo([35.2, 31.8], 5.0)],
      display="In 1948, Israel declares independence and absorbs refugees from Europe and the Arab world. In 1967, the Six-Day War brings Jerusalem's Old City, the West Bank, Gaza, Sinai, and the Golan under Israeli control."),
    B("After the Yom Kippur War, Israel makes peace with Egypt and later Jordan, absorbs huge waves of Soviet and Ethiopian Jews, fights in Lebanon, and tries the Oslo Accords — which stall at Camp David in two thousand.",
      A, ["shapira2012"], vis=[fo([35.2, 31.8], 5.0)],
      display="After the Yom Kippur War, Israel makes peace with Egypt and later Jordan, absorbs huge waves of Soviet and Ethiopian Jews, fights in Lebanon, and tries the Oslo Accords — which stall at Camp David in 2000."),
]
CH27_RECAP = [
    B("From two thousand to two thousand twenty, Israel endures the Second Intifada, leaves Gaza unilaterally, fights Hezbollah and Hamas behind the shield of Iron Dome, builds a booming tech economy, and signs the Abraham Accords with four Arab states.",
      A, ["intifada2", "disengagement2005", "abraham2020"], vis=[fo([42.0, 27.0], 3.0)],
      display="From 2000 to 2020, Israel endures the Second Intifada, leaves Gaza unilaterally, fights Hezbollah and Hamas behind the shield of Iron Dome, builds a booming tech economy, and signs the Abraham Accords with four Arab states."),
]
def recap_finale(include_ch27=False):
    beats = [OPEN()] + ERAS + MODERN_ERAS + (CH27_RECAP if include_ch27 else [])
    import copy; beats = copy.deepcopy(beats)
    beats[0]["chapter"] = "The story so far"; beats[0]["ambient"] = "desert"
    beats[-1]["pauseAfter"] = 1200
    return beats

RECAPS = {1150: recap(1), 1000: recap(2), 930: recap(3), 722: recap(4), 701: recap(5), 586: recap(6), 538: recap(7), 167: recap(8), 63: recap(9), 37: recap(10), 70: recap(11), 135: recap(12), 200: recap(13), 638: recap(14), 1099: recap(15), 1517: recap(16), 1665: recap_eras(17), 1882: recap_eras(18), 1917: recap_eras(19), 1939: recap_eras(20), 1948: recap_eras(21), 1950: recap_eras(22), 1967: recap_eras(23), 1973: recap_modern(24), 1982: recap_modern(25), 2000: recap_finale(False), 2023: recap_finale(True)}
speech = lambda b: b["steps"][-1]["text"]
for bs in RECAPS.values():
    for b in bs:
        c = b["steps"][-1]; import re
        assert not re.search(r"[()\d]", c["text"]), c["text"]
