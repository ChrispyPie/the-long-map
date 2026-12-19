"""Narration for the 1950 stop of the Story of the Jews ("Chapter 23", Mass Aliyah and Building a State):
Law of Return (1950), Operation Magic Carpet (Yemen), Operation Ezra and Nehemiah (Iraq), North African aliyah,
ma'abarot transit camps and austerity, West German reparations agreement (1952), Suez Crisis / Sinai Campaign (1956),
the Eichmann trial in Jerusalem (1961), and the National Water Carrier (1964) (next chapter: 1967, The Six-Day War).
"""
import re
import narration_jews_1000 as N1000, narration_jews_1665 as N1665
try:
    import narration_jews_1948 as N1948
    _BASE_P = N1948.P
except ImportError:
    import narration_jews_1939 as _N1939
    _BASE_P = dict(_N1939.P, latrun=[34.98, 31.84], kfaretzion=[35.12, 31.65], eilat=[34.95, 29.56], amman=[35.93, 31.95], cairo=[31.24, 30.04], beirut=[35.5, 33.89])
A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"
cap, fo, yr, B = N1000.cap, N1000.fo, N1000.yr, N1000.B

P = dict(_BASE_P, **{
    "aden": [45.03, 12.79],
    "casablanca": [-7.59, 33.57],
    "suez": [32.55, 29.97],
    "sharm": [34.33, 27.91],
    "luxembourg": [6.13, 49.61],
    "kinneret": [35.58, 32.82],
})
JER = P["jerusalem"]; TEL = P["telaviv"]; COAST = [34.85, 32.05]; LAND = [35.05, 31.65]
SINAI = [33.50, 29.80]; REGION = [36.0, 28.0]; NORTH = [35.55, 32.85]

OPENER = [
    B("The Long Map. The Story of the Jews. Mass Aliyah and Building a State.", F,
      vis=[yr(1950), fo(COAST, 6, ["haifa", "telaviv"])], amb="desert", note="Title card."),
    B("It is nineteen fifty. The war for independence has ended in fragile armistice lines, and a tiny new state faces an astonishing test.", A, ["shapira2012", "segev1986"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "haifa"])]),
    B("In July, Israel's parliament passes the Law of Return, granting every Jew in the world the right to immigrate and become a citizen.", A, ["lawofreturn", "shapira2012"],
      vis=[fo(JER, 7, ["jerusalem"])],
      claims=[["The Knesset passed the Law of Return on 5 July 1950.", A, ["lawofreturn"]]]),
    B("Our last chapter ended in nineteen forty nine, with Israel established on the map and hundreds of thousands of refugees uprooted across the region.", F,
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "beersheba"])]),
    B("Now ships and transport planes bring Holocaust survivors from Europe and ancient Jewish communities from Yemen, Iraq, and North Africa.", A, ["stillman1991", "segev1986"],
      vis=[fo(REGION, 3, ["aden", "baghdad", "telaviv", "haifa"])],
      claims=[["Mass Jewish immigration from Europe, Yemen, Iraq, and North Africa, 1948–1956.", A, ["stillman1991", "segev1986"]]]),
    B("In three years, the young country's Jewish population more than doubles, living in tent camps under strict food rationing.", A, ["segev1986", "maabarot"],
      vis=[fo(COAST, 6, ["telaviv", "haifa"])],
      claims=[["Israel's Jewish population roughly doubled from ~650,000 in 1948 to ~1.4 million by 1951.", A, ["segev1986"]]]),
    B("Over sixteen intense years, Israel builds its economy, fights a desert campaign in Sinai, puts Adolf Eichmann on trial, and pipes water to the desert.", A, ["shapira2012", "suez1956", "eichmann1961"],
      vis=[fo(LAND, 5, ["jerusalem", "telaviv", "kinneret", "eilat"])]),
    B("That is the world of this chapter. Now the story begins.", F,
      vis=[fo(LAND, 5, ["haifa", "telaviv", "jerusalem"])]),
]
INTRO_BEATS = OPENER
INTRO_BEATS[0]["chapter"] = '1950 · Mass Aliyah and Building a State'

ACT1_MASS_ALIYAH = [
    B("On the fifth of July nineteen fifty, the Knesset passes the Law of Return unanimously. David Ben Gurion calls it the very purpose of the state.", A, ["lawofreturn", "shapira2012"],
      vis=[yr(1950), fo(JER, 7, ["jerusalem"])],
      claims=[["Law of Return enacted 5 July 1950.", A, ["lawofreturn"]]]),
    B("From displaced persons camps in Europe, tens of thousands of Holocaust survivors board crowded ships for Haifa, determined to rebuild broken families.", A, ["segev1986", "shapira2012"],
      vis=[fo(COAST, 6, ["haifa", "telaviv"])],
      claims=[["Post-war immigration of European Holocaust survivors.", A, ["segev1986"]]]),
    B("Far to the south, in Yemen, nearly forty nine thousand Jews walk across mountains and desert to British controlled Aden.", A, ["magiccarpet", "stillman1991"],
      vis=[fo(REGION, 3, ["aden", "eilat", "telaviv"])],
      claims=[["Operation Magic Carpet airlifted ~49,000 Yemenite Jews in 1949–1950.", A, ["magiccarpet", "stillman1991"]]]),
    B("In Operation Magic Carpet, American and British transport planes fly them north in three hundred and eighty secret flights. Many have never seen an aircraft before.", A, ["magiccarpet"],
      vis=[fo(REGION, 3, ["aden", "telaviv"]), {"type": "migration", "path": [P["aden"], P["telaviv"]], "label": "Operation Magic Carpet (1949–1950)", "cert": A, "mode": "air"}],
      claims=[["Approximately 380 flights carried Yemenite Jews to Israel.", A, ["magiccarpet"]]]),
    B("In Iraq, where Jews have lived since the Babylonian exile two and a half millennia earlier, anti Jewish laws, arrests, and bombings shatter the community.", A, ["ezranehemiah", "stillman1991"],
      vis=[yr(1951), fo(REGION, 4, ["baghdad", "telaviv"])],
      claims=[["Persecution and denaturalisation of Iraqi Jews in 1950–1951.", A, ["ezranehemiah", "stillman1991"]]]),
    B("When Iraq allows Jews to leave on condition they forfeit citizenship and property, Operation Ezra and Nehemiah airlifts about one hundred and twenty thousand people to Israel.", A, ["ezranehemiah", "stillman1991"],
      vis=[fo(REGION, 4, ["baghdad", "telaviv", "haifa"]), {"type": "migration", "path": [P["baghdad"], P["telaviv"]], "label": "Operation Ezra & Nehemiah (1950–1952)", "cert": A, "mode": "air"}],
      claims=[["Operation Ezra and Nehemiah (1950–1952) airlifted ~120,000 Iraqi Jews.", A, ["ezranehemiah"]]]),
    B("Over the nineteen fifties and sixties, hundreds of thousands more arrive from Morocco, Tunisia, Libya, Algeria, and Egypt, transforming Israel into a Middle Eastern society as much as a European one.", A, ["stillman1991", "shapira2012"],
      vis=[fo([15.0, 32.0], 3, ["casablanca", "cairo", "telaviv"])],
      claims=[["North African and Egyptian Jewish aliyah in the 1950s–1960s.", A, ["stillman1991", "shapira2012"]]]),
]

ACT2_MAABAROT_AND_REPARATIONS = [
    B("Imagine winter rain hammering on rows of canvas tents and tin shacks at Rosh Ha Ayin, mud ankle deep between the communal taps.", S,
      vis=[fo(COAST, 7, ["telaviv"])]),
    B("To house the flood of newcomers, the government sets up more than a hundred transit camps called ma'abarot. At their peak, over two hundred thousand people live inside them.", A, ["maabarot", "segev1986"],
      vis=[fo(LAND, 5, ["telaviv", "haifa", "beersheba"])],
      claims=[["Over 100 ma'abarot transit camps housed >200,000 immigrants in the early 1950s.", A, ["maabarot", "segev1986"]]]),
    B("Food, shoes, and furniture are strictly rationed under a policy called tzena, austerity. Newcomers from Arab lands often face poverty, rough treatment, and cultural condescension from veteran European officials.", A, ["segev1986", "shapira2012"],
      vis=[fo(LAND, 5, ["telaviv", "jerusalem", "beersheba"])],
      claims=[["Austerity (tzena) and Ashkenazi–Mizrahi social tensions in the 1950s.", A, ["segev1986", "shapira2012"]]]),
    B("Gradually, the camps give way to concrete apartments and new development towns across the Negev and the Galilee, though social gaps linger for decades.", A, ["shapira2012", "maabarot"],
      vis=[fo(LAND, 5, ["beersheba", "haifa"])],
      claims=[["Replacement of ma'abarot with permanent housing and development towns.", A, ["shapira2012", "maabarot"]]]),
    B("Nearly bankrupt in nineteen fifty two, Israel opens negotiations with West Germany for financial reparations to help absorb Holocaust survivors.", A, ["reparations1952", "segev1986"],
      vis=[yr(1952), fo([20.0, 42.0], 3, ["luxembourg", "jerusalem"])],
      claims=[["1952 Luxembourg Reparations Agreement between Israel and West Germany.", A, ["reparations1952"]]]),
    B("The proposal tears the country in two. Opposition leader Menachem Begin denounces taking German money as blood money, and angry crowds throw stones at the Knesset.", A, ["reparations1952", "shapira2012"],
      vis=[fo(JER, 7, ["jerusalem"])],
      claims=[["Violent Knesset protests against the German reparations agreement, January 1952.", A, ["reparations1952", "shapira2012"]]]),
    B("Ben Gurion argues that the murderers must not also inherit the victims' property. The treaty passes, delivering ships, power stations, and machinery worth three billion German marks.", A, ["reparations1952"],
      vis=[fo(COAST, 6, ["haifa", "telaviv"])],
      claims=[["West Germany paid 3 billion Deutschmarks in goods and services under the 1952 pact.", A, ["reparations1952"]]]),
]

ACT3_SUEZ_1956 = [
    B("Along the armistice lines, peace remains distant. Armed raiders called fedayeen cross from Egyptian held Gaza and Jordan to attack Israeli farms and roads, drawing sharp Israeli reprisals.", A, ["shlaim2000", "suez1956"],
      vis=[yr(1955), fo(LAND, 5, ["beersheba", "jerusalem"])],
      claims=[["Fedayeen raids and Israeli reprisal operations in the mid-1950s.", A, ["shlaim2000"]]]),
    B("Egyptian president Gamal Abdel Nasser buys modern Soviet weapons through Czechoslovakia, blocks Israeli ships from the Suez Canal and the Straits of Tiran, and nationalises the canal in July nineteen fifty six.", A, ["suez1956", "shlaim2000"],
      vis=[yr(1956), fo(SINAI, 5, ["cairo", "suez", "sharm", "eilat"])],
      claims=[["1955 Czech arms deal, Tiran blockade, and Suez Canal nationalisation (July 1956).", A, ["suez1956", "shlaim2000"]]]),
    B("In secret talks near Paris, Britain, France, and Israel plan a joint strike. On the twenty ninth of October, Israeli paratroopers drop into Sinai at the Mitla Pass.", A, ["suez1956", "shlaim2000"],
      vis=[fo(SINAI, 5, ["suez", "sharm", "eilat"])],
      claims=[["Protocol of Sèvres and Israeli Sinai offensive launched 29 October 1956.", A, ["suez1956", "shlaim2000"]]]),
    B("Within a week, Israeli columns capture the Gaza Strip and nearly all of Sinai down to Sharm el Sheikh, while British and French forces land at Port Said.", A, ["suez1956"],
      vis=[fo(SINAI, 5, ["suez", "sharm", "beersheba"])],
      claims=[["IDF capture of Gaza and Sinai in October–November 1956.", A, ["suez1956"]]]),
    B("Both the United States and the Soviet Union condemn the invasion and demand withdrawal. By March nineteen fifty seven, Israel pulls back behind the armistice line.", A, ["suez1956", "shlaim2000"],
      vis=[yr(1957), fo(SINAI, 5, ["sharm", "eilat", "suez"])],
      claims=[["US–Soviet diplomatic pressure and Israeli withdrawal completed March 1957.", A, ["suez1956", "shlaim2000"]]]),
    B("Yet Israel gains two vital prizes: United Nations peacekeepers patrol the Sinai border, and the Straits of Tiran open, turning Eilat into a gateway to Africa and Asia.", A, ["suez1956", "shapira2012"],
      vis=[fo(SINAI, 5, ["sharm", "eilat"])],
      claims=[["UNEF deployment in Sinai and opening of the Straits of Tiran to Israeli shipping.", A, ["suez1956"]]]),
]

ACT4_EICHMANN_AND_WATER = [
    B("In May nineteen sixty, Israeli Mossad agents capture Adolf Eichmann, a chief organiser of the Holocaust, on a suburban street in Buenos Aires and fly him secretly to Israel.", A, ["eichmann1961", "arendt1963"],
      vis=[yr(1960), fo(JER, 7, ["jerusalem"])],
      claims=[["Mossad capture of Adolf Eichmann in Argentina, May 1960.", A, ["eichmann1961"]]]),
    B("In April nineteen sixty one, Eichmann stands inside a bulletproof glass booth in Jerusalem. For the first time, the world hears Holocaust survivors testify live on radio and film.", A, ["eichmann1961", "arendt1963"],
      vis=[yr(1961), fo(JER, 8, ["jerusalem"])],
      claims=[["The Eichmann trial in Jerusalem, April–December 1961.", A, ["eichmann1961"]]]),
    B("For young Israelis who had struggled to understand why European Jews did not fight back, the testimony breaks a painful silence and reshapes national memory.", A, ["shapira2012", "eichmann1961"],
      vis=[fo(JER, 7, ["jerusalem", "telaviv"])],
      claims=[["Impact of the Eichmann trial on Israeli public memory of the Holocaust.", A, ["shapira2012", "eichmann1961"]]]),
    B("Found guilty of crimes against the Jewish people and against humanity, Eichmann is hanged in nineteen sixty two, the only judicial execution in Israel's history.", A, ["eichmann1961"],
      vis=[yr(1962), fo(TEL, 7, ["telaviv", "jerusalem"])],
      claims=[["Conviction and execution of Adolf Eichmann, 31 May 1962.", A, ["eichmann1961"]]]),
    B("Meanwhile, Israeli engineers complete the country's largest public work: the National Water Carrier, opened in nineteen sixty four.", A, ["watercarrier", "shapira2012"],
      vis=[yr(1964), fo(NORTH, 6, ["kinneret", "haifa"])],
      claims=[["Completion of Israel's National Water Carrier in June 1964.", A, ["watercarrier"]]]),
    B("Giant pipes, canals, and tunnels pump fresh water from the Sea of Galilee all the way south to the farms and towns of the arid Negev.", A, ["watercarrier"],
      vis=[fo(LAND, 5, ["kinneret", "telaviv", "beersheba"])],
      claims=[["Route of the National Water Carrier from Lake Kinneret to the Negev.", A, ["watercarrier"]]]),
    B("Arab leaders denounce the project as a theft of Jordan River waters. Syria tries to divert the river's northern headwaters, sparking tank duels and air clashes along the Golan border.", A, ["watercarrier", "shlaim2000"],
      vis=[yr(1965), fo(NORTH, 6, ["kinneret", "damascus", "safed"])],
      claims=[["Arab Headwater Diversion Plan and Israeli–Syrian border clashes, 1964–1966.", A, ["watercarrier", "shlaim2000"]]]),
]

END = [
    B("By nineteen sixty six, Israel has grown from a beleaguered outpost into a bustling nation of two and a half million people, with universities, factories, and a shared Hebrew culture.", A, ["shapira2012"],
      vis=[yr(1966), fo(LAND, 5, ["telaviv", "jerusalem", "haifa", "beersheba"])]),
    B("Yet along the Syrian hills and the Sinai desert, tensions are climbing toward a sudden crisis. In June nineteen sixty seven, six days of war will transform the entire Middle East. That is where our next chapter begins.", A, ["shlaim2000", "shapira2012"],
      vis=[yr(1967), fo(LAND, 5, ["jerusalem", "kinneret", "sharm"])],
      claims=[["The Six-Day War of June 1967 is the subject of the next chapter.", A, ["shlaim2000"]]]),
]

PLAY = ACT1_MASS_ALIYAH + ACT2_MAABAROT_AND_REPARATIONS + ACT3_SUEZ_1956 + ACT4_EICHMANN_AND_WATER + END
PLAY[0]["chapter"] = 'Mass Aliyah'

DIGITS = [
    ("nineteen fifty", "1950"),
    ("nineteen forty nine", "1949"),
    ("three years", "3 years"),
    ("sixteen intense years", "16 intense years"),
    ("fifth of July", "5 July"),
    ("forty nine thousand", "49,000"),
    ("three hundred and eighty", "380"),
    ("two and a half millennia", "2,500 years"),
    ("one hundred and twenty thousand", "120,000"),
    ("nineteen fifties and sixties", "1950s and 1960s"),
    ("two hundred thousand", "200,000"),
    ("nineteen fifty two", "1952"),
    ("three billion German marks", "3 billion Deutschmarks"),
    ("July nineteen fifty six", "July 1956"),
    ("twenty ninth of October", "29 October"),
    ("March nineteen fifty seven", "March 1957"),
    ("May nineteen sixty", "May 1960"),
    ("April nineteen sixty one", "April 1961"),
    ("nineteen sixty two", "1962"),
    ("nineteen sixty four", "1964"),
    ("nineteen sixty six", "1966"),
    ("two and a half million", "2.5 million"),
    ("June nineteen sixty seven", "June 1967"),
    ("six days", "6 days"),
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
    "On the fifth of July",
    "In Operation Magic Carpet",
    "When Iraq allows Jews",
    "To house the flood",
    "Nearly bankrupt in nineteen fifty two",
    "In secret talks near Paris",
    "Yet Israel gains two vital prizes",
    "In April nineteen sixty one",
    "Meanwhile, Israeli engineers complete",
    "Yet along the Syrian hills",
]]
QUICK, QUICK_FROM = _quick.build(
    __import__(__name__),
    "Chapter 23 in brief",
    QUICK_KEYS,
    ("Chapter Twenty Three, in two minutes.", [fo(LAND, 5)]),
)
QUICK[-1]["pauseAfter"] = 2000
