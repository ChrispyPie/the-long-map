"""Narration for the 1099 stop of the Story of the Jews ("Chapter 16", the Crusaders take Jerusalem): the opening
film and Play, from the call to crusade (1095) and the Rhineland attacks on Jews (1096) through the fall of Jerusalem
(1099), the Latin kingdom, Benjamin of Tudela, the Second Crusade, Maimonides, Saladin and Hattin (1187), the
Third Crusade and Acre, the thirteenth-century immigration, Nahmanides (1267), to the fall of Acre (1291).
Same format and rules as narration_jews_638.py. Death tolls are not used; motives of crusaders are not judged
in one word; contemporary Muslim, Christian and Jewish witnesses are named.
"""
import re
import narration_jews_1000 as N1000, narration_jews_638 as N638
A,D,T,S,F = "attested","disputed","tradition","scene","frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N638.P, **{
    "mainz":[8.27,50.00], "worms":[8.36,49.63], "speyer":[8.43,49.32], "clermont":[3.08,45.78],
    "constantinople":[28.97,41.01], "hattin":[35.45,32.80],
})
PROVINCE = N638.PROVINCE
zstep, J = N638.zstep, N638.J
CRUSADER_STEP = zstep("judah","KINGDOM OF JERUSALEM",PROVINCE,J)
SALADIN_STEP = zstep("judah","SALADIN (AYYUBIDS)",PROVINCE,J)
COAST_STEP = zstep("judah","FRANKS ON THE COAST",PROVINCE,J)
MAMLUK_STEP = zstep("judah","MAMLUK RULE",PROVINCE,J)
def battle(at, label): return {"type":"battle","at":at,"label":label,"cert":"attested","sfx":"battle","sfxHold":1500}
PATH_CRUSADE = {"type":"migration","label":"First Crusade (1096–1099)","cert":"attested",
              "path":[P["mainz"],[16.4,48.2],[20.5,44.8],P["constantinople"],[32.5,37.9],P["antioch"],[35.5,33.9],P["jerusalem"]],"sfx":"migration","sfxHold":1800}
JER = P["jerusalem"]
RHINE = [8.35,49.7]

OPENER = [
 B("The Long Map. The Story of the Jews. The Crusaders take Jerusalem.", F,
   vis=[yr(1099), fo(JER,8,["jerusalem"])], amb="desert", note="Title card."),
 B("It is the summer of the year ten ninety nine. An army from western Europe, marching under the sign of the cross, storms Jerusalem.", A, ["gestafrancorum","ibnqalanisi","asbridge2004"],
   vis=[fo(JER,9,["jerusalem"])],
   claims=[["The armies of the First Crusade took Jerusalem in July 1099.",A,["gestafrancorum","ibnqalanisi","asbridge2004"]]]),
 B("Muslims and Jews in the city are killed or taken captive. For the Jews of Europe the war had begun three years earlier, at home.", A, ["ibnqalanisi","goitein1952","chazan1987"],
   vis=[fo([22.0,42.0],1.4,["jerusalem","mainz"])],
   claims=[["Muslims and Jews of Jerusalem were killed or captured in 1099.",A,["ibnqalanisi","goitein1952"]],
           ["Crusading bands attacked Jewish communities in the Rhineland in 1096.",A,["hebrewchronicles","chazan1987"]]]),
 B("Our last chapter ended with a Frankish army on the road to Jerusalem.", F,
   vis=[fo([33.0,34.5],2,["jerusalem"])]),
 B("This chapter covers almost two hundred years: the Rhineland, the fall of the city, a Christian kingdom, Maimonides, Saladin, and the last Crusader port.", F,
   vis=[fo([24.0,41.0],1.3,["jerusalem","mainz","akko"])]),
 B("Our witnesses are Latin chronicles, Arabic histories, Hebrew chronicles of the Rhineland, letters from the Cairo Geniza, and Jewish travellers.", F,
   vis=[fo([24.0,41.0],1.3,["jerusalem","mainz","fustat"])]),
 B("It ends when the last Crusader city falls, and the land is ruled from Cairo.", F,
   vis=[fo([33.5,31.5],3.5,["akko","fustat"])]),
 B("That is the world of this chapter. Now the story begins.", F,
   vis=[fo([35.3,31.9],6,["jerusalem","akko","ashkelon"])]),
]
OPENER[0]["chapter"] = "The world of 1099"

RHINELAND = [
 B("In the year ten ninety five, at Clermont in France, Pope Urban the Second calls on Christians to march east, help the Byzantines and free Jerusalem from Muslim rule.", A, ["rileysmith1986","asbridge2004"],
   vis=[yr(1095), fo(P["clermont"],5,["clermont"])],
   claims=[["Pope Urban II preached the crusade at Clermont in November 1095.",A,["rileysmith1986","asbridge2004"]],
           ["Why so many took the cross (faith, penance, land, adventure) is debated.",D,["rileysmith1986","asbridge2004"]]]),
 B("In the spring of ten ninety six, bands on their way east turn on the Jews of the Rhineland. Some say: why go far to fight enemies of Christ, when Jews live among us?", A, ["hebrewchronicles","albertaachen","chazan1987"],
   vis=[yr(1096), fo(RHINE,9,["speyer","worms","mainz"])],
   claims=[["Crusading bands attacked the Jews of Speyer, Worms and Mainz in 1096.",A,["hebrewchronicles","albertaachen"]],
           ["The Hebrew chronicles report this argument of the crusaders.",A,["hebrewchronicles","chazan1987"]]]),
 B("At Speyer the bishop protects most of the Jews. At Worms and at Mainz, the bishops' walls do not hold. Jews are offered baptism or death.", A, ["hebrewchronicles","albertaachen","chazan1987"],
   vis=[fo(RHINE,10,["speyer","worms","mainz"]), battle(P["mainz"],"Mainz (May 1096)")],
   claims=[["The bishop of Speyer protected the Jews; at Worms and Mainz communities were destroyed.",A,["hebrewchronicles","albertaachen"]]]),
 B("Many refuse. The Hebrew chronicles tell of parents who took their own children's lives and their own, rather than be baptised by force. Jews remember them for the sanctification of the Name.", A, ["hebrewchronicles","chazan1987"],
   vis=[fo(P["mainz"],11,["mainz"])],
   claims=[["The chronicles describe martyrdom, including killing of family members to avoid forced baptism.",A,["hebrewchronicles","chazan1987"]]]),
 B("Others are baptised by force. A year later, the emperor Henry the Fourth lets them return to Judaism. The dead of these towns are still named in prayers.", A, ["chazan1987"],
   vis=[fo(RHINE,9,["speyer","worms","mainz"])],
   claims=[["Henry IV allowed the forcibly baptised to return to Judaism in 1097.",A,["chazan1987"]]]),
]
SIEGE = [
 B("The main armies cross to Constantinople and Anatolia, take Antioch after a long siege, and reach Jerusalem in June of ten ninety nine.", A, ["gestafrancorum","asbridge2004"],
   vis=[yr(1099), fo([28.0,38.5],1.8,["constantinople","antioch","jerusalem"]), PATH_CRUSADE],
   claims=[["The crusaders took Antioch in 1098 and reached Jerusalem in June 1099.",A,["gestafrancorum","asbridge2004"]]]),
 B("The Fatimid garrison holds the walls, and the Jews of the city help defend them. On the fifteenth of July the Franks break in.", A, ["gestafrancorum","ibnathir","goitein1952","prawer1988"],
   vis=[fo(JER,11,["jerusalem"]), battle(JER,"Jerusalem (July 1099)"), CRUSADER_STEP],
   claims=[["Jerusalem fell on 15 July 1099.",A,["gestafrancorum","ibnathir"]],
           ["Jews took part in the city's defence.",A,["goitein1952","prawer1988"]]]),
 B("Christian and Muslim writers alike describe a great slaughter of Muslims, on the Temple mount and in the streets. The numbers they give cannot be trusted.", A, ["gestafrancorum","ibnathir","asbridge2004"],
   vis=[fo(JER,12,["jerusalem"])],
   claims=[["A massacre of Muslims followed the fall of the city.",A,["gestafrancorum","ibnathir"]],
           ["The death tolls in the chronicles are disputed.",D,["asbridge2004"]]]),
 B("A chronicler of Damascus writes that the Franks burned the synagogue with Jews inside it.", A, ["ibnqalanisi","prawer1988"],
   vis=[fo(JER,12,["jerusalem"])],
   claims=[["Ibn al-Qalanisi reports that the synagogue was burned with Jews inside.",A,["ibnqalanisi"]],
           ["How many Jews died is not known.",D,["goitein1952","prawer1988"]]]),
 B("Letters found in the Cairo Geniza show that others were taken captive. The Jews of Ascalon and Egypt raised money to ransom them, and to buy back Torah scrolls and books.", A, ["goitein1952","gil1992"],
   vis=[fo([33.5,31.0],5,["ashkelon","fustat","jerusalem"])],
   claims=[["Geniza letters describe the ransom of Jewish captives and books after 1099.",A,["goitein1952"]]]),
]
KINGDOM = [
 B("The Franks found the Kingdom of Jerusalem. For decades, Jews and Muslims are not allowed to live in the holy city.", A, ["prawer1988"],
   vis=[fo(JER,8,["jerusalem","akko","tyre"])],
   claims=[["Jews and Muslims were barred from living in Crusader Jerusalem.",A,["prawer1988"]]]),
 B("Jews go on living in the land's towns: in Tyre, Acre, Ascalon, and the villages of Galilee. They are dyers, glassmakers, merchants and doctors.", A, ["prawer1988","benjamintudela"],
   vis=[fo([35.1,32.6],7,["akko","tyre","ashkelon","tiberias"])],
   claims=[["Jews lived in the coastal towns and Galilee under the Franks.",A,["prawer1988","benjamintudela"]]]),
 B("Around the year eleven seventy, the traveller Benjamin of Tudela comes from Spain. In Jerusalem he finds a few Jewish dyers by the Tower of David, who rent the dye works from the king.", A, ["benjamintudela","prawer1988"],
   vis=[yr(1170), fo(JER,11,["jerusalem"])],
   claims=[["Benjamin of Tudela found a small number of Jewish dyers in Jerusalem around 1170.",A,["benjamintudela"]],
           ["His numbers differ between manuscripts.",D,["prawer1988"]]]),
 B("In Tyre, a port of the kingdom, he counts about five hundred Jews, among them makers of the famous Tyrian glass, and shipowners.", A, ["benjamintudela","prawer1988"],
   vis=[fo(P["tyre"],10,["tyre","akko"])],
   claims=[["Benjamin of Tudela reports about 500 Jews in Tyre, including glassmakers.",A,["benjamintudela"]]]),
 B("In Europe, a second crusade is preached in eleven forty six. A monk stirs up attacks on Jews in the Rhineland, and the abbot Bernard of Clairvaux comes to stop him.", A, ["ephraimbonn","chazan1987"],
   vis=[yr(1146), fo(RHINE,8,["mainz","worms"])],
   claims=[["Bernard of Clairvaux opposed the attacks on Jews during the Second Crusade.",A,["ephraimbonn","chazan1987"]]]),
]
RAMBAM = [
 B("Moses son of Maimon, Maimonides, is born in Córdoba in Spain. His family flees a harsh new rule in Spain and North Africa, and in the year eleven sixty five he sails to Acre.", A, ["kraemer2008"],
   vis=[yr(1165), fo(P["akko"],9,["akko"])],
   claims=[["Maimonides, born in Córdoba, came to Acre in 1165.",A,["kraemer2008"]]]),
 B("He visits Jerusalem and Hebron to pray, then settles in Fustat in Egypt. There he becomes a court doctor and the leader of the Jews.", A, ["kraemer2008"],
   vis=[fo([33.5,31.0],4,["jerusalem","hebron","fustat"])],
   claims=[["Maimonides visited Jerusalem and Hebron, and settled in Fustat.",A,["kraemer2008"]]]),
 B("He writes a code of all Jewish law, the Mishneh Torah, and a work of philosophy, the Guide for the Perplexed. His letters fill the Geniza.", A, ["kraemer2008","goitein1967"],
   vis=[fo(P["fustat"],9,["fustat"])],
   claims=[["Maimonides wrote the Mishneh Torah and the Guide for the Perplexed.",A,["kraemer2008"]]]),
]
SALADIN = [
 B("In Egypt and Syria a new ruler rises, the Kurdish sultan Saladin. In July eleven eighty seven he destroys the Frankish army at the Horns of Hattin, above the Sea of Galilee.", A, ["ibnathir","lyons1982"],
   vis=[yr(1187), fo(P["hattin"],10,["hattin","tiberias"]), battle(P["hattin"],"Hattin (1187)")],
   claims=[["Saladin defeated the Franks at Hattin in July 1187.",A,["ibnathir","lyons1982"]]]),
 B("In October he takes Jerusalem by surrender. The Franks are allowed to buy their freedom, and Muslims return to the mount.", A, ["ibnathir","lyons1982"],
   vis=[fo(JER,10,["jerusalem"]), SALADIN_STEP],
   claims=[["Saladin took Jerusalem by surrender in October 1187.",A,["ibnathir","lyons1982"]]]),
 B("Jews may live in the city again. A generation later the poet Judah al-Harizi praises Saladin for calling them back, and finds communities from Ascalon, North Africa and France.", A, ["harizi","prawer1988"],
   vis=[fo(JER,11,["jerusalem","ashkelon"])],
   claims=[["Jews resettled in Jerusalem after 1187.",A,["prawer1988"]],
           ["Al-Harizi credits Saladin with inviting them back.",A,["harizi"]]]),
 B("A third crusade, under Richard of England, wins back the coast. Acre becomes the capital of a smaller Frankish kingdom, and Jerusalem stays in Muslim hands, apart from a short Frankish return.", A, ["lyons1982","prawer1988"],
   vis=[yr(1191), fo([35.0,32.6],6,["akko","jerusalem"]), COAST_STEP],
   claims=[["The Third Crusade retook Acre in 1191; Acre became the Frankish capital.",A,["lyons1982"]],
           ["The Franks held Jerusalem again by treaty from 1229 to 1244.",A,["prawer1988"]]]),
]
RETURN = [
 B("In the year twelve eleven, a group of rabbis from France and England comes to settle in the land. Later memory says there were three hundred.", A, ["prawer1988"],
   vis=[yr(1211), fo(P["akko"],8,["akko","jerusalem"])],
   claims=[["Rabbis from France and England immigrated around 1211.",A,["prawer1988"]],
           ["The number three hundred is later tradition.",T,["prawer1988"]]]),
 B("In the year twelve sixty, Mongol armies sweep into Syria and the land. At Ain Jalut, in the valley of Jezreel, the Mamluk army of Egypt stops them.", A, ["holt1986"],
   vis=[yr(1260), fo([35.36,32.55],8,["jerusalem","akko"]), battle([35.36,32.55],"Ain Jalut (1260)")],
   claims=[["The Mamluks defeated the Mongols at Ain Jalut in 1260.",A,["holt1986"]]]),
 B("In the year twelve sixty seven, the great rabbi of Catalonia, Nahmanides, reaches Jerusalem. He writes to his son that the city is a ruin, with hardly any Jews.", A, ["nahmanides1267"],
   vis=[yr(1267), fo(JER,11,["jerusalem"])],
   claims=[["Nahmanides came to Jerusalem in 1267 and described it as desolate.",A,["nahmanides1267"]]]),
 B("He gathers a congregation and sets up a synagogue in a ruined house, so that there will be prayer in Jerusalem. He dies in the land a few years later.", A, ["nahmanides1267","prawer1988"],
   vis=[fo(JER,12,["jerusalem"])],
   claims=[["Nahmanides set up a synagogue in Jerusalem.",A,["nahmanides1267"]]]),
 B("By now a new power rules from Cairo: the Mamluks, slave soldiers who became sultans. They take the Frankish towns one by one.", A, ["holt1986"],
   vis=[yr(1265), fo([34.0,31.5],4,["fustat","akko"])],
   claims=[["The Mamluk sultans conquered the Crusader towns in the later thirteenth century.",A,["holt1986"]]]),
 B("In the year twelve ninety one, Acre falls. The age of the Crusades in the land is over.", A, ["holt1986"],
   vis=[yr(1291), fo(P["akko"],9,["akko"]), battle(P["akko"],"Acre (1291)"), MAMLUK_STEP],
   claims=[["The Mamluks took Acre in 1291, ending the Crusader states in the land.",A,["holt1986"]]]),
 B("From the fires of the Rhineland to the ruined synagogue Nahmanides found, this people has lost Jerusalem again, and come back to it again, through two hundred years of holy war.", A, ["prawer1988","chazan1987"],
   vis=[fo([24.0,41.0],1.3,["jerusalem","mainz","akko"])],
   claims=[["Jewish life in the land continued, in small communities, through the Crusader period.",A,["prawer1988"]]]),
 B("For more than two centuries now, the land will be ruled from Cairo, by the Mamluks. How do Jews live under them, and who comes after? That is where our next chapter begins.", A, ["holt1986"],
   vis=[fo([33.5,31.5],3.5,["jerusalem","fustat"])],
   claims=[["The Mamluks ruled the land from the 1260s to 1516–1517.",A,["holt1986"]]],
   note="Teaser for the next chapter (1517 stop)."),
]
RHINELAND[0]["chapter"] = "A war of the cross"
KINGDOM[0]["chapter"] = "A Frankish kingdom"
RAMBAM[0]["chapter"] = "Maimonides"
SALADIN[0]["chapter"] = "Saladin"
RETURN[0]["chapter"] = "Coming back"
SIEGE[0]["chapter"] = "Jerusalem, 1099"

PLAY = RHINELAND + SIEGE + KINGDOM + RAMBAM + SALADIN + RETURN
INTRO_BEATS = OPENER

DIGITS = [
    ("the summer of the year ten ninety nine.", "the summer of 1099."),
    ("almost two hundred years", "almost 200 years"),
    ("In the year ten ninety five,", "In 1095,"),
    ("In the spring of ten ninety six,", "In the spring of 1096,"),
    ("in June of ten ninety nine.", "in June 1099."),
    ("On the fifteenth of July", "On 15 July"),
    ("Around the year eleven seventy,", "Around 1170,"),
    ("in eleven forty six.", "in 1146."),
    ("in the year eleven sixty five", "in 1165"),
    ("In July eleven eighty seven", "In July 1187"),
    ("In the year twelve eleven,", "In 1211,"),
    ("there were three hundred.", "there were 300."),
    ("In the year twelve sixty seven,", "In 1267,"),
    ("In the year twelve sixty,", "In 1260,"),
    ("about five hundred Jews", "about 500 Jews"),
    ("In the year twelve ninety one,", "In 1291,"),
    ("through two hundred years", "through 200 years"),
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
QUICK_KEYS = [_k(t) for t in ["In the spring of ten ninety six", "Many refuse.",
    "The Fatimid garrison", "A chronicler of Damascus", "The Franks found",
    "Moses son of Maimon", "In October he takes", "In the year twelve sixty seven",
    "For more than two centuries"]]
QUICK, QUICK_FROM = _quick.build(__import__(__name__), "Chapter 16 in brief", QUICK_KEYS,
    ("Chapter Sixteen, in two minutes.", [fo([24.0,41.0],1.3)]),
    steps_map={_k("In October he takes"): [_k("A third crusade")],
               _k("For more than two centuries"): [_k("In the year twelve ninety one")]},
    )
QUICK[-1]["pauseAfter"] = 2000
