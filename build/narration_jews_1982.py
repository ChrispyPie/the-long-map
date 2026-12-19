"""Narration for the 1982 stop of the Story of the Jews ("Chapter 26", Lebanon, Aliyah Waves, and Oslo):
First Lebanon War (1982), Sabra & Shatila and the Kahan Commission (1982-83), Ethiopian Jewish aliyah
(Operation Moses 1984-85, Operation Solomon 1991), First Intifada (1987-93), massive post-Soviet Jewish
aliyah (~1 million, 1989-2000), Gulf War Scuds (1991), Oslo Accords (1993), Israel-Jordan Peace Treaty
(1994), assassination of Yitzhak Rabin (1995), and the Camp David 2000 breakdown
(next chapter: 2000, Second Intifada, Gaza, and the Abraham Accords).
"""
import re
import narration_jews_1000 as N1000, narration_jews_1973 as N1973
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(N1973.P, **{
    "addisababa": [38.75, 9.03],
    "moscow": [37.62, 55.75],
    "oslo": [10.75, 59.91],
    "arava": [35.02, 29.59],
    "baghdad": [44.37, 33.31],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; LAND = [35.10, 31.80]
NORTH = [35.55, 33.40]; REGION = [35.50, 31.50]; WIDE = [36.0, 28.0]

OPENER = [
    B("The Long Map. The Story of the Jews. Lebanon, Aliyah Waves, and Oslo.", F,
      vis=[yr(1982), fo(LAND, 5, ["jerusalem", "beirut", "telaviv"])], amb="desert", note="Title card."),
    B("It is June nineteen eighty two. Israel's southern border with Egypt is finally at peace, yet its northern border with Lebanon is ablaze.", A, ["lebanon1982", "shapira2012"],
      vis=[fo(NORTH, 5, ["beirut", "haifa", "damascus"])]),
    B("Our last chapter ended with the nineteen seventy nine Egypt Israel peace treaty, proving that diplomacy could end decades of war.", F,
      vis=[fo(LAND, 5, ["jerusalem", "cairo"])]),
    B("Over the next eighteen years, Israel faces a brutal war in Lebanon, a Palestinian uprising, and Iraqi missile fire.", A, ["lebanon1982", "intifada1", "gulfwar1991"],
      vis=[fo(REGION, 4, ["beirut", "jerusalem", "gaza", "baghdad"])],
      claims=[["First Lebanon War (1982), First Intifada (1987–1993), and 1991 Gulf War Scud attacks.", A, ["lebanon1982", "intifada1", "gulfwar1991"]]]),
    B("At the same time, two extraordinary rescues reshape the country: covert airlifts bring Ethiopian Jews home, and a million Jews arrive from the collapsing Soviet Union.", A, ["solomon1991", "soviet_aliyah"],
      vis=[fo(WIDE, 2, ["addisababa", "moscow", "telaviv"])],
      claims=[["Operations Moses and Solomon and the ~1 million post-Soviet Jewish aliyah.", A, ["solomon1991", "soviet_aliyah"]]]),
    B("In nineteen ninety three, Israel and the Palestine Liberation Organization shake hands on the White House lawn, and Jordan signs a peace treaty a year later.", A, ["oslo1993", "jordan1994"],
      vis=[yr(1993), fo(LAND, 5, ["jerusalem", "amman", "arava"])],
      claims=[["Oslo Accords (1993) and Israel–Jordan Peace Treaty (1994).", A, ["oslo1993", "jordan1994"]]]),
    B("Yet terror attacks, the assassination of Prime Minister Yitzhak Rabin, and the failure of Camp David in two thousand leave the peace process hanging by a thread.", A, ["rabin1995", "campdavid2000"],
      vis=[yr(2000), fo(JER, 7, ["jerusalem", "telaviv"])],
      claims=[["Rabin assassination (1995) and breakdown of the Camp David Summit (July 2000).", A, ["rabin1995", "campdavid2000"]]]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["jerusalem", "beirut", "telaviv"])]),
]
INTRO_BEATS = OPENER
INTRO_BEATS[0]["chapter"] = "Lebanon, Aliyah Waves, and Oslo"

ACT1_LEBANON = [
    B("Since nineteen seventy, the Palestine Liberation Organization has built a state within a state in southern Lebanon, firing rockets and launching raids into northern Israel.", A, ["lebanon1982", "shapira2012"],
      vis=[yr(1982), fo(NORTH, 6, ["beirut", "haifa"])],
      claims=[["PLO armed presence in southern Lebanon and cross-border attacks before 1982.", A, ["lebanon1982"]]]),
    B("On the sixth of June nineteen eighty two, after the attempted assassination of Israel's ambassador in London, Israeli troops cross into Lebanon in Operation Peace for Galilee.", A, ["lebanon1982", "shapira2012"],
      vis=[fo(NORTH, 6, ["beirut", "haifa", "damascus"])],
      claims=[["Israel launches Operation Peace for Galilee on 6 June 1982.", A, ["lebanon1982"]]]),
    B("Israeli forces push all the way to West Beirut, destroy Syrian missile batteries in the Bekaa Valley, and force Yasser Arafat and thousands of PLO fighters to evacuate to Tunisia.", A, ["lebanon1982"],
      vis=[fo(NORTH, 6, ["beirut", "damascus"])],
      claims=[["Siege of West Beirut and evacuation of PLO leadership to Tunis, August 1982.", A, ["lebanon1982"]]]),
    B("In September nineteen eighty two, after Lebanon's Christian president elect Bashir Gemayel is assassinated, Phalangist militiamen enter the Sabra and Shatila refugee camps while Israeli troops surround the perimeter.", A, ["kahan1983", "lebanon1982"],
      vis=[fo(NORTH, 7, ["beirut"])],
      claims=[["Lebanese Phalangist militia enters Sabra and Shatila camps, 16–18 September 1982.", A, ["kahan1983"]]]),
    B("The militia massacres hundreds of Palestinian and Lebanese civilians, with estimates ranging from several hundred to over three thousand. Four hundred thousand Israelis protest in Tel Aviv.", D, ["kahan1983", "lebanon1982"],
      vis=[fo(TEL, 7, ["telaviv", "beirut"])],
      claims=[["Sabra and Shatila death toll estimates range from ~460–800 (Israeli/Lebanese inquiries) to 2,000–3,500 (Palestinian/other estimates).", D, ["kahan1983", "lebanon1982"]]]),
    B("Israel's Kahan Commission finds Defense Minister Ariel Sharon indirectly responsible for failing to anticipate the bloodshed and recommends his removal. Israel withdraws to a southern security zone in nineteen eighty five.", A, ["kahan1983", "lebanon1982"],
      vis=[yr(1985), fo(NORTH, 6, ["beirut", "haifa"])],
      claims=[["Kahan Commission report (February 1983) and IDF withdrawal to the southern Lebanon security zone (1985).", A, ["kahan1983", "lebanon1982"]]]),
]

ACT2_ALIYAH_WAVES = [
    B("Even in difficult years, Israel's founding mission as a refuge endures. In nineteen eighty four and eighty five, Operation Moses airlifts roughly eight thousand Ethiopian Jews from famine and civil war via Sudan.", A, ["moses1984", "solomon1991"],
      vis=[yr(1984), fo([36.0, 18.0], 3, ["addisababa", "telaviv"])],
      claims=[["Operation Moses airlifts ~8,000 Beta Israel (Ethiopian Jews) via Sudan, Nov 1984–Jan 1985.", A, ["moses1984"]]]),
    B("In May nineteen ninety one, as rebels close in on Addis Ababa, Operation Solomon flies over fourteen thousand Ethiopian Jews to Israel in thirty six hours, setting a world record for passengers on one jet.", A, ["solomon1991"],
      vis=[yr(1991), fo([36.0, 18.0], 3, ["addisababa", "telaviv"]), {"type": "migration", "label": "Operation Solomon airlift (1991)", "mode": "air", "cert": A, "path": [P["addisababa"], P["telaviv"]]}],
      claims=[["Operation Solomon airlifts 14,325 Ethiopian Jews in 36 hours, 24–25 May 1991.", A, ["solomon1991"]]]),
    B("An even larger wave arrives from the north. As Mikhail Gorbachev lifts emigration bans and the Soviet Union collapses, roughly one million Jews and family members move to Israel between nineteen eighty nine and two thousand.", A, ["soviet_aliyah", "shapira2012"],
      vis=[yr(1990), fo([36.0, 42.0], 2, ["moscow", "telaviv", "haifa"]), {"type": "migration", "label": "Post-Soviet aliyah (1989–2000)", "mode": "air", "cert": A, "path": [P["moscow"], P["telaviv"]]}],
      claims=[["~1 million post-Soviet Jewish immigrants and relatives arrive in Israel, 1989–2000.", A, ["soviet_aliyah"]]]),
    B("Doctors, engineers, musicians, and scientists swell Israel's population by nearly a fifth, laying the human foundation for Israel's high tech boom.", A, ["soviet_aliyah", "shapira2012"],
      vis=[fo(LAND, 5, ["telaviv", "haifa", "beersheba"])]),
]

ACT3_INTIFADA_AND_GULF = [
    B("Meanwhile, tension in the West Bank and Gaza boils over. In December nineteen eighty seven, a fatal traffic crash in Gaza sparks the First Intifada, a mass Palestinian uprising of strikes, protests, and stone throwing.", A, ["intifada1", "shlaim2000"],
      vis=[yr(1987), fo(LAND, 6, ["gaza", "jerusalem", "hebron"])],
      claims=[["First Intifada begins in December 1987 across Gaza and the West Bank.", A, ["intifada1"]]]),
    B("Over six years, roughly two hundred Israelis and over one thousand Palestinians are killed in clashes, alongside hundreds of Palestinians slain in internal rivalries, convincing many leaders that military rule alone cannot hold.", D, ["intifada1", "shapira2012"],
      vis=[fo(LAND, 6, ["gaza", "jerusalem"])],
      claims=[["First Intifada casualties (1987–1993): ~160–200 Israelis and ~1,100–1,300 Palestinians killed by Israeli forces, plus internal Palestinian killings.", D, ["intifada1"]]]),
    B("In January nineteen ninety one, during the Gulf War, Iraq fires thirty nine Scud missiles at Tel Aviv and Haifa to drag Israel into the war. Under American pressure, Israel holds its fire.", A, ["gulfwar1991"],
      vis=[yr(1991), fo(REGION, 4, ["baghdad", "telaviv", "haifa"])],
      claims=[["Iraq fires 39–42 Scud missiles at Israel in Jan–Feb 1991; Israel refrains from retaliating.", A, ["gulfwar1991"]]]),
]

ACT4_OSLO_JORDAN_RABIN = [
    B("With the Cold War over, secret Israeli Palestinian talks open in Oslo, Norway. On the thirteenth of September nineteen ninety three, Yitzhak Rabin and Yasser Arafat sign the Oslo Accords in Washington.", A, ["oslo1993"],
      vis=[yr(1993), fo(LAND, 5, ["jerusalem", "gaza", "telaviv"])],
      claims=[["Declaration of Principles (Oslo I) signed at the White House on 13 September 1993.", A, ["oslo1993"]]]),
    B("The PLO recognizes Israel's right to exist in peace, and Israel recognizes the PLO as the Palestinian representative, creating the Palestinian Authority to govern parts of Gaza and the West Bank.", A, ["oslo1993"],
      vis=[fo(LAND, 6, ["gaza", "jerusalem"])],
      claims=[["Mutual recognition letters and creation of the Palestinian Authority (1993–1994).", A, ["oslo1993"]]]),
    B("On the twenty sixth of October nineteen ninety four, Rabin and King Hussein sign the Israel Jordan Peace Treaty in the Arava desert, making Jordan the second Arab nation to make peace with Israel.", A, ["jordan1994"],
      vis=[yr(1994), fo(LAND, 5, ["arava", "amman", "jerusalem"])],
      claims=[["Israel–Jordan Peace Treaty signed on 26 October 1994.", A, ["jordan1994"]]]),
    B("Yet extremists on both sides strike back. In February nineteen ninety four, an Israeli settler murders twenty nine worshippers in Hebron, while Hamas and Islamic Jihad unleash devastating suicide bombings on Israeli buses.", A, ["oslo1993", "shapira2012"],
      vis=[fo(LAND, 6, ["hebron", "telaviv", "jerusalem"])],
      claims=[["Cave of the Patriarchs massacre (Feb 1994) and Hamas/PIJ suicide bombings against Israeli civilians.", A, ["oslo1993", "shapira2012"]]]),
    B("On the fourth of November nineteen ninety five, after a massive peace rally in Tel Aviv, a Jewish extremist shoots Prime Minister Yitzhak Rabin dead, plunging the country into grief and division.", A, ["rabin1995"],
      vis=[yr(1995), fo(TEL, 7, ["telaviv", "jerusalem"])],
      claims=[["Assassination of Prime Minister Yitzhak Rabin by Yigal Amir on 4 November 1995.", A, ["rabin1995"]]]),
]

END = [
    B("In May two thousand, Israel unilaterally withdraws its last troops from southern Lebanon. Two months later, Prime Minister Ehud Barak and Yasser Arafat meet President Bill Clinton at Camp David for a final status deal.", A, ["campdavid2000", "lebanon1982"],
      vis=[yr(2000), fo(NORTH, 5, ["beirut", "jerusalem"])],
      claims=[["IDF withdrawal from southern Lebanon (May 2000) and Camp David Summit (July 2000).", A, ["campdavid2000"]]]),
    B("The summit collapses without agreement, with Israelis, Palestinians, and historians still debating why. Within weeks, violence erupts across Jerusalem and the territories. That is where our next chapter begins.", D, ["campdavid2000", "shlaim2000"],
      vis=[fo(JER, 7, ["jerusalem", "gaza"])],
      claims=[["Breakdown of Camp David 2000; responsibility for the failure remains debated among participants and historians.", D, ["campdavid2000"]]]),
]

PLAY = ACT1_LEBANON + ACT2_ALIYAH_WAVES + ACT3_INTIFADA_AND_GULF + ACT4_OSLO_JORDAN_RABIN + END
PLAY[0]["chapter"] = "War in Lebanon"

DIGITS = [
    ("June nineteen eighty two", "June 1982"),
    ("nineteen seventy nine", "1979"),
    ("eighteen years", "18 years"),
    ("nineteen ninety three", "1993"),
    ("two thousand", "2000"),
    ("nineteen seventy", "1970"),
    ("sixth of June nineteen eighty two", "6 June 1982"),
    ("September nineteen eighty two", "September 1982"),
    ("three thousand", "3,000"),
    ("Four hundred thousand", "400,000"),
    ("nineteen eighty five", "1985"),
    ("nineteen eighty four and eighty five", "1984–1985"),
    ("eight thousand", "8,000"),
    ("May nineteen ninety one", "May 1991"),
    ("fourteen thousand", "14,000"),
    ("thirty six hours", "36 hours"),
    ("nineteen eighty nine", "1989"),
    ("December nineteen eighty seven", "December 1987"),
    ("six years", "6 years"),
    ("two hundred Israelis", "200 Israelis"),
    ("one thousand Palestinians", "1,000 Palestinians"),
    ("January nineteen ninety one", "January 1991"),
    ("thirty nine Scud missiles", "39 Scud missiles"),
    ("thirteenth of September nineteen ninety three", "13 September 1993"),
    ("twenty sixth of October nineteen ninety four", "26 October 1994"),
    ("February nineteen ninety four", "February 1994"),
    ("twenty nine worshippers", "29 worshippers"),
    ("fourth of November nineteen ninety five", "4 November 1995"),
]

def displayed(t):
    for a, b in DIGITS:
        t = t.replace(a, b)
    return t

for b in INTRO_BEATS + PLAY:
    c = b["steps"][-1]; assert c["type"] == "caption"
    assert not re.search(r"[()\d]", c["text"]), c["text"]
    d = displayed(c["text"])
    if d != c["text"]:
        c["display"] = d
for a, _ in DIGITS:
    assert any(a in b["steps"][-1]["text"] for b in INTRO_BEATS + PLAY), f"Unused DIGITS entry: {a}"
assert len(INTRO_BEATS) == 8, len(INTRO_BEATS)
assert INTRO_BEATS[-1]["steps"][-1]["text"] == "That is the world of this chapter. Now the story begins."
assert PLAY[-1]["steps"][-1]["text"].endswith("That is where our next chapter begins.")

speech, clean = N1000.speech, N1000.clean

import quick as _quick
def _k(txt):
    i = next(i for i, b in enumerate(PLAY) if b["steps"][-1]["text"].startswith(txt))
    return "pl%02d" % i

QUICK_KEYS = [_k(t) for t in [
    "On the sixth of June nineteen eighty two",
    "The militia massacres hundreds",
    "In May nineteen ninety one",
    "An even larger wave arrives from the north",
    "Meanwhile, tension in the West Bank",
    "In January nineteen ninety one",
    "With the Cold War over",
    "On the twenty sixth of October",
    "On the fourth of November",
    "The summit collapses without agreement",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 26 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Six, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
