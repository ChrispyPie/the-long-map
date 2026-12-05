"""Narration for the 1665 stop of the Story of the Jews ("Chapter 18", a false messiah): the opening film and Play,
from the massacres of 1648 through Sabbatai Zevi (1665–1676), Judah he-Hasid and the Hurva (1700–1720), Tiberias
under Zahir al-Umar, the Hasidim (1777) and the Perushim (1808), Acre 1799, Muhammad Ali (1831–1840), Safed 1834
and 1837, to the Damascus affair of 1840 (next chapter: 1882, the first aliyah). Same rules as narration_jews_1517.py.
1648 death tolls are not given (disputed); Napoleon's proclamation is one disputed line.
"""
import re
import narration_jews_1000 as N1000, narration_jews_1517 as N1517
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1517.P, **{"smyrna":[27.14,38.42], "gallipoli":[26.67,40.41]})
PROVINCE = N1517.PROVINCE
zstep, J = N1517.zstep, N1517.J
EGYPT_STEP = zstep("judah","UNDER MUHAMMAD ALI (1831–1840)",PROVINCE,J)
OTTOMAN_STEP = zstep("judah","OTTOMAN EMPIRE",PROVINCE,J)
battle = N1517.battle
PATH_SABBATAI = {"type":"migration","label":"Sabbatai Zevi's road (1665–1666)","cert":"attested",
                 "path":[P["gaza"],P["jerusalem"],[33.5,35.0],P["smyrna"],P["constantinople"],P["gallipoli"]],"sfx":"migration","sfxHold":1800}
PATH_HASIDIM = {"type":"migration","label":"The Hasidim of 1777","cert":"attested",
                "path":[P["constantinople"],[27.5,37.0],[30.0,35.0],[33.5,33.5],P["akko"],P["safed"]],"sfx":"migration","sfxHold":1800}
JER = P["jerusalem"]
MED = [30.0,36.5]

OPENER = [
 B("The Long Map. The Story of the Jews. A false messiah.", F,
   vis=[yr(1665), fo(JER,8,["jerusalem"])], amb="desert", note="Title card."),
 B("It is the year sixteen sixty five. In Gaza, a young rabbi named Nathan says he has seen in a vision that the Messiah has come, and that his name is Sabbatai Zevi.", A, ["scholem1973"],
   vis=[fo(P["gaza"],8,["gaza","jerusalem"])],
   claims=[["Nathan of Gaza proclaimed Sabbatai Zevi the Messiah in 1665.",A,["scholem1973"]]]),
 B("Seventeen years earlier, in Ukraine, Cossack armies killed Jews in town after town. The wound is still open.", A, ["stampfer2003","hannover"],
   vis=[fo(MED,1.3,["constantinople"])],
   claims=[["The massacres of Jews in the Cossack rising of 1648.",A,["stampfer2003","hannover"]],
           ["The number killed is disputed.",D,["stampfer2003"]]]),
 B("Our last chapter ended in Safed, with its printers and its mystics, under the Ottoman sultans.", F,
   vis=[fo(P["safed"],9,["safed","tiberias"])]),
 B("This chapter covers almost two hundred years: a great messianic storm and its collapse, and small groups of Jews who keep going up to the land.", F,
   vis=[fo(MED,1.3,["jerusalem","smyrna","safed"])]),
 B("Our witnesses are the letters of believers and of doubters, chronicles, travellers, and the records of the communities and of the Ottoman state.", F,
   vis=[fo(MED,1.3,["jerusalem","constantinople"])]),
 B("It ends in the nineteenth century, as the great powers of Europe begin to look at Jerusalem.", F,
   vis=[fo(JER,7,["jerusalem"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,32.3],6,["jerusalem","safed","tiberias"])]),
]
OPENER[0]["chapter"] = "The world of 1665"

STORM = [
 B("In sixteen forty eight, the Cossacks of Bohdan Khmelnytsky rise against Polish rule in Ukraine. Jewish communities are destroyed. How many died is disputed, but the losses are terrible.", A, ["stampfer2003","hannover"],
   vis=[yr(1648), fo(MED,1.3,["constantinople"])],
   claims=[["The Khmelnytsky rising of 1648 destroyed many Jewish communities in Ukraine.",A,["stampfer2003","hannover"]],
           ["The death toll is disputed: the chronicles give far higher numbers than modern estimates.",D,["stampfer2003"]]]),
 B("Sabbatai Zevi, born in Smyrna, is a learned young man, by turns joyful and dark. He breaks Jewish laws in public, and the rabbis of Smyrna send him away.", A, ["scholem1973"],
   vis=[fo(P["smyrna"],8,["smyrna"])],
   claims=[["Sabbatai Zevi of Smyrna, his moods and his public breaches of the law, and his banishment.",A,["scholem1973"]]]),
 B("In sixteen sixty five, in Gaza, Nathan proclaims him the Messiah. Sabbatai goes up to Jerusalem, and then home to Smyrna, where crowds hail him as king.", A, ["scholem1973"],
   vis=[fo([31.0,35.0],2.4,["gaza","jerusalem","smyrna"]), PATH_SABBATAI],
   claims=[["Nathan proclaimed Sabbatai the Messiah in 1665; Smyrna acclaimed him that winter.",A,["scholem1973"]]]),
 B("The news runs through the Jewish world. From Amsterdam and Hamburg to Salonica and Yemen, people fast and pray, and some sell their homes, ready to go to the Land of Israel.", A, ["scholem1973","glikl"],
   vis=[fo(MED,1.3,["salonica","constantinople","jerusalem"])],
   claims=[["The Sabbatean excitement spread across the Jewish world in 1665–1666.",A,["scholem1973","glikl"]]]),
 B("Not everyone believes. In Hamburg, Rabbi Jacob Sasportas writes letter after letter against him.", A, ["sasportas","scholem1973"],
   vis=[fo(MED,1.3,["smyrna"])],
   claims=[["Jacob Sasportas opposed the movement in his letters.",A,["sasportas"]]]),
 B("In sixteen sixty six, Sabbatai sails for Istanbul. The Ottoman authorities arrest him and hold him in the fortress of Gallipoli, where believers still flock to see him.", A, ["scholem1973"],
   vis=[yr(1666), fo(P["gallipoli"],8,["gallipoli","constantinople"])],
   claims=[["Sabbatai was arrested in 1666 and held at Gallipoli.",A,["scholem1973"]]]),
 B("In September he is brought before the sultan's court at Edirne. Facing death, he becomes a Muslim, and takes the name Aziz Mehmed Effendi.", A, ["scholem1973","mansel1995"],
   vis=[fo(P["constantinople"],7,["constantinople"])],
   claims=[["Sabbatai converted to Islam in September 1666.",A,["scholem1973"]],
           ["The exact choice put to him is told differently in the sources.",D,["scholem1973"]]]),
 B("The shock is enormous. Most of his followers turn away in shame. Some say it is part of a hidden plan, and keep believing in secret.", A, ["scholem1973"],
   vis=[fo(MED,1.3,["smyrna","salonica"])]),
 B("In Salonica, a group of believers also become Muslims, and keep their own rites for centuries. The Turks call them the Dönme.", A, ["baer2010"],
   vis=[fo(P["salonica"],8,["salonica"])],
   claims=[["The Dönme of Salonica, Sabbatean converts to Islam.",A,["baer2010"]]]),
 B("Sabbatai dies in exile on the Adriatic coast in sixteen seventy six. For a long time after, rabbis are wary of anyone who claims a secret mission.", A, ["scholem1973"],
   vis=[yr(1676), fo(MED,1.3,["constantinople"])]),
]
UP = [
 B("Still, the pull of the land does not end. In seventeen hundred, the preacher Judah the Pious leads a large group from Poland to Jerusalem.", A, ["barnai1992"],
   vis=[yr(1700), fo(JER,10,["jerusalem"])],
   claims=[["Judah he-Hasid's group reached Jerusalem in 1700.",A,["barnai1992"]],
           ["The size of the group is disputed.",D,["barnai1992"]]]),
 B("Days after they arrive, Judah dies. His followers start a synagogue, but they fall deep into debt to Arab lenders.", A, ["barnai1992"],
   vis=[fo(JER,12,["jerusalem"])]),
 B("In seventeen twenty, the lenders burn the unfinished synagogue, and the Ashkenazi Jews are shut out of Jerusalem for about a century. The ruin is called the Hurva, the ruin.", A, ["barnai1992"],
   vis=[yr(1720), fo(JER,13,["jerusalem"])],
   claims=[["The Ashkenazi synagogue was burned in 1720 over unpaid debts; the site became known as the Hurva.",A,["barnai1992"]]]),
 B("The Jews of the land are poor. They live largely on money sent from abroad, the halukka, collected by emissaries who travel from Morocco to Poland.", A, ["barnai1992"],
   vis=[fo(MED,1.3,["jerusalem","hebron","safed","tiberias"])]),
 B("In Galilee, a local strongman, Zahir al-Umar, rules almost on his own. In seventeen forty, he invites the rabbi Haim Abulafia of Smyrna to rebuild the Jewish community of Tiberias.", A, ["philipp2001","barnai1992"],
   vis=[yr(1740), fo(P["tiberias"],10,["tiberias","akko"])],
   claims=[["Zahir al-Umar invited Haim Abulafia to Tiberias in 1740.",A,["philipp2001","barnai1992"]]]),
 B("In seventeen seventy seven, about three hundred Hasidim come from Eastern Europe with Menahem Mendel of Vitebsk. They settle in Safed, and later in Tiberias.", A, ["yivomendel","barnai1992"],
   vis=[yr(1777), fo([33.0,35.0],2.6,["safed","tiberias","akko"]), PATH_HASIDIM],
   claims=[["Menahem Mendel of Vitebsk's group of about three hundred arrived in 1777.",A,["yivomendel","barnai1992"]]]),
]
POWERS = [
 B("In seventeen ninety nine, Napoleon marches up from Egypt and besieges Acre. Its governor, Jezzar Pasha, with British ships offshore, holds out, and the French turn back.", A, ["philipp2001"],
   vis=[yr(1799), fo(P["akko"],9,["akko","joppa"]), battle(P["akko"],"Acre (1799)")],
   claims=[["Napoleon's siege of Acre failed in 1799.",A,["philipp2001"]]]),
 B("Papers of the time report that he called on the Jews to restore Jerusalem, but no such text from him survives, and whether the later letter in his name is genuine is debated.", D, ["moniteur1799","schwarzfuchs1979"],
   vis=[fo(JER,9,["jerusalem","akko"])],
   claims=[["The Moniteur of 22 May 1799 reported a proclamation by Bonaparte to the Jews.",A,["moniteur1799"]],
           ["The authenticity of the 'letter to the Jewish nation' is debated.",D,["schwarzfuchs1979"]]]),
 B("From eighteen oh eight, disciples of the Vilna Gaon, called the Perushim, settle in Safed, and soon in Jerusalem.", A, ["morgenstern2006","benarieh1984"],
   vis=[yr(1808), fo([35.3,32.3],6,["safed","jerusalem"])],
   claims=[["The Perushim, disciples of the Vilna Gaon, came from 1808.",A,["morgenstern2006"]]]),
 B("In eighteen thirty one, Muhammad Ali of Egypt takes the land from the sultan. His rule is harsh, but Jews and Christians may now repair their synagogues and churches.", A, ["fahmy1997","benarieh1984"],
   vis=[yr(1831), fo([34.5,31.5],4,["jerusalem","fustat"]), EGYPT_STEP],
   claims=[["Egypt under Muhammad Ali ruled the land from 1831 to 1840.",A,["fahmy1997"]],
           ["Jews and Christians were allowed to repair places of worship.",A,["benarieh1984"]]]),
 B("In eighteen thirty four, rebels plunder Safed. Then, in eighteen thirty seven, an earthquake destroys much of the town and of Tiberias.", A, ["benarieh1984","amiran1950"],
   vis=[yr(1837), fo(P["safed"],9,["safed","tiberias"])],
   claims=[["The plunder of Safed in 1834.",A,["benarieh1984"]],["The Galilee earthquake of 1837.",A,["amiran1950"]]]),
 B("In eighteen thirty eight, Britain names a consul for Jerusalem, the first European consul in the city.", A, ["frankel1997","benarieh1984"],
   vis=[yr(1838), fo(JER,11,["jerusalem"])]),
 B("In eighteen forty, in Damascus, Jews are falsely accused of murdering a Christian monk for his blood. Their leaders are arrested and tortured.", A, ["frankel1997"],
   vis=[yr(1840), fo(P["damascus"],8,["damascus"])],
   claims=[["The Damascus blood libel of 1840.",A,["frankel1997"]]]),
 B("Moses Montefiore of London and Adolphe Crémieux of Paris go to the East and win the prisoners' release. That year the sultan's rule returns to the land.", A, ["frankel1997","green2010"],
   vis=[fo([34.5,32.5],4,["damascus","jerusalem"]), OTTOMAN_STEP],
   claims=[["Montefiore and Crémieux secured the release of the Damascus prisoners in 1840.",A,["frankel1997","green2010"]],
           ["Ottoman rule was restored in 1840.",A,["fahmy1997"]]]),
]
END = [
 B("From the storm of a false messiah to the poor quarters of Jerusalem, Hebron, Safed and Tiberias, this people has kept a foothold in its land through two hard centuries.", A, ["barnai1992","benarieh1984"],
   vis=[fo([35.3,32.0],5,["jerusalem","hebron","safed","tiberias"])]),
 B("In the next decades, young Jews from Russia will not wait for a messiah. They will come to farm the land. That is where our next chapter begins.", A, ["laqueur1972"],
   vis=[fo([34.8,31.95],8,["joppa","jerusalem"])],
   claims=[["From 1882 young Jews from the Russian empire came to found farming villages: the subject of the next chapter.",A,["laqueur1972"]]], note="Teaser for the next chapter (1882 stop)."),
]
STORM[0]["chapter"] = "The storm"
UP[0]["chapter"] = "Going up"
POWERS[0]["chapter"] = "Acre and the powers"
END[0]["chapter"] = "A foothold"

PLAY = STORM + UP + POWERS + END
INTRO_BEATS = OPENER

DIGITS = [
    ("It is the year sixteen sixty five.", "It is 1665."),
    ("Seventeen years earlier,", "17 years earlier,"),
    ("almost two hundred years", "almost 200 years"),
    ("In sixteen forty eight,", "In 1648,"),
    ("In sixteen sixty five,", "In 1665,"),
    ("In sixteen sixty six,", "In 1666,"),
    ("in sixteen seventy six.", "in 1676."),
    ("In seventeen hundred,", "In 1700,"),
    ("In seventeen twenty,", "In 1720,"),
    ("In seventeen forty,", "In 1740,"),
    ("In seventeen seventy seven, about three hundred", "In 1777, about 300"),
    ("In seventeen ninety nine,", "In 1799,"),
    ("From eighteen oh eight,", "From 1808,"),
    ("In eighteen thirty one,", "In 1831,"),
    ("In eighteen thirty four,", "In 1834,"),
    ("in eighteen thirty seven,", "in 1837,"),
    ("In eighteen thirty eight,", "In 1838,"),
    ("In eighteen forty,", "In 1840,"),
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
QUICK_KEYS = [_k(t) for t in ["In sixteen forty eight", "In sixteen sixty five, in Gaza",
    "The news runs through", "In September he is brought", "In seventeen twenty",
    "In Galilee, a local strongman", "In seventeen ninety nine", "In eighteen forty, in Damascus",
    "In the next decades"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 18 in brief", QUICK_KEYS,
    ("Chapter Eighteen, in two minutes.", [fo(MED,1.3)]),
    steps_map={_k("In eighteen forty, in Damascus"): [_k("In eighteen thirty one"), _k("Moses Montefiore")]})
QUICK[-1]["pauseAfter"] = 2000
