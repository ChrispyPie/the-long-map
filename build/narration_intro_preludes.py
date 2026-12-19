"""Narration for the site-wide Main Intro and Book One / Book Two Preludes.
Uses the exact same Grant Gravitas voice and beat format as all other chapters.
Run build/narrate.py (with ELEVENLABS_API_KEY in env) to record new/changed lines,
then run python3 build/narration_intro_preludes.py to write:
  - data/site-intro.json
  - data/stories/jews/prelude.json
  - data/stories/persians/prelude.json
"""
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))

A, D, T, S, F = "attested", "disputed", "tradition", "scene", "frame"

def cap(text, cert, src=(), display=None):
    c = {"type": "caption", "text": text, "cert": cert, "src": list(src)}
    if display:
        c["display"] = display
    c["claims"] = [] if cert in (S, F) else [[display or text, cert, list(src)]]
    return c

def fo(c, k, hl=None):
    x = {"type": "focus", "c": c, "k": k}
    if hl:
        x["hl"] = list(hl)
    return x

def mig(path, label, cert=A):
    return {"type": "migration", "path": path, "label": label, "cert": cert}

def beat(chapter, *steps, pauseAfter=650):
    b = {"chapter": chapter, "steps": list(steps), "pauseAfter": pauseAfter}
    return b

def speech(b):
    for s in b["steps"]:
        if s["type"] == "caption":
            return s["text"]
    return ""

SITE_INTRO_BEATS = [
    beat("Welcome to The Long Map",
         fo([42.0, 32.5], 1.8, ["nile", "euphrates", "tigris", "zagros"]),
         cap("Welcome to The Long Map — an independent passion project built to make history visual, clear, and easy to take in.",
             F, []),
         pauseAfter=650),
    beat("One map, many stories",
         fo([44.0, 32.0], 2.1, ["jerusalem", "babylon", "persepolis"]),
         mig([[35.24, 31.78], [44.42, 32.54], [52.89, 29.93]], "Different peoples on one map"),
         cap("Here, different peoples' histories are told as separate books from their own perspective, on the same map, under the same rules for evidence — to help us understand one another better, and leave less room for hate.",
             F, []),
         pauseAfter=700),
    beat("Every line is labelled",
         fo([35.24, 31.78], 4.5, ["jerusalem", "canaanites"]),
         cap("Every narrated line carries a badge: Attested for solid historical evidence, Disputed where scholars disagree, Tradition for cultural memory, and Imagine for pure scene-setting.",
             F, []),
         pauseAfter=650),
    beat("Tap to check the evidence",
         fo([46.5, 32.4], 3.3, ["babylon", "susa"]),
         mig([[48.26, 32.19], [44.42, 32.54]], "Tap any place or source"),
         cap("Tap the source line under any caption to inspect the primary evidence, or tap any glowing place on the map to open its fact box.",
             F, []),
         pauseAfter=650),
    beat("Watch your way",
         fo([53.17, 30.20], 3.2, ["pasargadae", "iranian_plateau"]),
         cap("Open the Book Index to switch between books, jump to any chapter, or pick between a Short overview and the Long version with every scene and detail.",
             F, []),
         pauseAfter=650),
    beat("Make it comfortable",
         fo([43.5, 33.0], 2.2, ["nile", "jerusalem", "babylon", "susa"]),
         cap("In the settings gear at the top, you can adjust text size, playback speed, captions, and sound — and if you ever spot an error, you can flag it right from the player.",
             F, []),
         pauseAfter=650),
    beat("Independent and reader-supported",
         fo([43.0, 33.0], 1.9, []),
         cap("The Long Map is free, with no ads and no paywall — built independently, and kept running by readers who choose to support it with a coffee on Ko-fi. Open the Book Index, pick a book, and begin.",
             F, []),
         pauseAfter=900),
]

JEWS_PRELUDE_BEATS = [
    beat("The bridge between empires",
         fo([37.5, 32.0], 2.3, ["egypt", "nile", "euphrates", "canaanites"]),
         cap("Between the Nile and the Euphrates lies a narrow coastal bridge of hills, valleys, and desert roads — the land of Canaan.",
             S, []),
         pauseAfter=650),
    beat("The highland spine",
         fo([35.25, 31.9], 6.0, ["jerusalem", "hebron", "shiloh", "megiddo"]),
         cap("Its central highland spine sits above the great trade routes of the Bronze Age, where small terraced villages could endure even as empires rose and fell around them.",
             A, ["finkelstein", "dever2001"]),
         pauseAfter=650),
    beat("1207 BC: A name carved in stone",
         fo([33.8, 29.3], 3.0, ["thebes", "israelp"]),
         mig([[32.64, 25.69], [31.25, 29.85], [35.24, 31.78]], "Merneptah's campaign, 1207 BC"),
         cap("Our story begins in twelve hundred and seven BC, when Pharaoh Merneptah carves a victory hymn on black granite in Thebes — the earliest surviving mention of a people called Israel.",
             A, ["kitchen4", "merneptah"],
             display="Our story begins in 1207 BC, when Pharaoh Merneptah carves a victory hymn on black granite in Thebes — the earliest surviving mention of a people called Israel."),
         pauseAfter=700),
    beat("Kingdoms and crossroads",
         fo([35.24, 32.0], 5.2, ["jerusalem", "samaria", "judah", "israelk"]),
         cap("Across the next three thousand years, we follow this people through the rise of the kingdoms of Israel and Judah, the worlds of the Bible and archaeology, and the collision with Assyria, Babylon, and Rome.",
             A, ["mazar2005", "dever2001"]),
         pauseAfter=650),
    beat("Exile and return",
         fo([40.0, 32.3], 2.8, ["jerusalem", "babylon"]),
         mig([[35.24, 31.78], [44.42, 32.54]], "Babylonian exile"),
         cap("Again and again, conquest scatters communities across the Mediterranean, Mesopotamia, Europe, and beyond — yet memory, language, and law keep a single thread alive.",
             A, ["finkel2013", "briant2002"]),
         pauseAfter=650),
    beat("From ancient hills to the modern world",
         fo([35.2, 31.9], 4.0, ["jerusalem", "israel"]),
         cap("Book One follows that thread across twenty-eight chapters — from the first stone inscription in twelve hundred and seven BC, through two millennia of diaspora, to the twentieth and twenty-first centuries.",
             A, ["brenner1997", "merneptah"],
             display="Book One follows that thread across 28 chapters — from the first stone inscription in 1207 BC, through two millennia of diaspora, to the 20th and 21st centuries."),
         pauseAfter=650),
    beat("Perspective and evidence",
         fo([35.5, 32.2], 3.5, ["jerusalem", "canaanites"]),
         cap("Every chapter is told from the Jewish perspective, while marking clearly what archaeology proves, what scholars debate, and what comes from sacred tradition.",
             F, []),
         pauseAfter=650),
    beat("Into Chapter 1",
         fo([35.6, 33.2], 3.2, ["israelp"]),
         cap("Now let us step back to the late Bronze Age, and meet the world of twelve hundred and seven BC.",
             F, [],
             display="Now let us step back to the late Bronze Age, and meet the world of 1207 BC."),
         pauseAfter=800),
]

PERSIANS_PRELUDE_BEATS = [
    beat("The fortress plateau",
         fo([53.0, 32.5], 2.2, ["iranian_plateau", "zagros", "alborz"]),
         cap("East of Mesopotamia, the earth rises abruptly into a vast high plateau, walled in by the Zagros mountains to the west and the snow-capped Alborz to the north.",
             S, []),
         pauseAfter=650),
    beat("Salt deserts and mountain springs",
         fo([55.5, 32.5], 2.8, ["dasht_e_kavir", "dasht_e_lut", "zagros"]),
         cap("At its heart lie two formidable salt deserts — the Dasht-e Kavir and the Dasht-e Lut — pushing cities and caravan roads onto the fertile mountain skirts where snowmelt feeds the plain.",
             A, ["iranica_elam"]),
         pauseAfter=650),
    beat("Ancient Elam",
         fo([50.0, 31.2], 4.4, ["elam", "susa", "choghazanbil", "anshan"]),
         cap("Long before any Persian king ruled here, the Elamites built cities, ziggurats, and royal archives linking the lowlands of Susa with the highland capital of Anshan.",
             A, ["iranica_elam", "unesco_susa"]),
         pauseAfter=650),
    beat("The Iranian arrival",
         fo([55.0, 35.5], 2.3, ["iranian_plateau", "media", "persia"]),
         mig([[63.5, 41.0], [58.5, 37.5], [52.5, 34.5], [52.41, 30.01]], "Indo-Iranian migration"),
         cap("In the second millennium BC, Indo-Iranian peoples moved south from the Eurasian steppe onto the plateau — among them the Medes in the northwest and the Persians in the southern highlands of Fars.",
             A, ["iranica_aryans", "iranica_media"]),
         pauseAfter=700),
    beat("Zarathustra and the moral cosmos",
         fo([56.0, 34.0], 2.7, ["iranian_plateau", "sistan"]),
         cap("Out of this early Iranian world came the hymns of Zarathustra — a vision of truth against falsehood, and of Good Thoughts, Good Words, and Good Deeds, whose echoes still shape Persian culture today.",
             A, ["iranica_gathas", "iranica_ahura", "iranica_asha", "boyce1979"]),
         pauseAfter=650),
    beat("Cyrus and the bridge of empires",
         fo([46.5, 33.0], 2.1, ["pasargadae", "persepolis", "ecbatana", "babylon", "sardis"]),
         mig([[53.17, 30.20], [48.68, 34.80], [44.42, 32.54], [28.04, 38.49]], "Rise of the Achaemenid Empire"),
         cap("From Anshan and Pasargadae, Cyrus the Great united the Medes and Persians and built an empire stretching from the Aegean to Central Asia — the first of several great Iranian worlds.",
             A, ["iranica_cyrus", "unesco_pasargadae", "briant2002"]),
         pauseAfter=650),
    beat("4,700 years on one map",
         fo([53.0, 32.5], 2.3, ["iranian_plateau", "caspian", "gulf"]),
         cap("Book Two tells four thousand seven hundred years of Persian and Iranian history from the Iranian perspective — every claim checked against inscriptions, archaeology, and primary sources.",
             F, [],
             display="Book Two tells 4,700 years of Persian and Iranian history from the Iranian perspective — every claim checked against inscriptions, archaeology, and primary sources."),
         pauseAfter=650),
    beat("Into Chapter 1",
         fo([50.3, 31.1], 3.5, ["susa", "anshan", "elam"]),
         cap("Now let us begin at the very foundations — around twenty-seven hundred BC, in the world of ancient Elam and the high plateau.",
             F, [],
             display="Now let us begin at the very foundations — around 2700 BC, in the world of ancient Elam and the high plateau."),
         pauseAfter=800),
]

def sha(t):
    return hashlib.sha1(t.encode()).hexdigest()[:12]

def attach_audio(reel, beats, idx):
    out = []
    for i, b in enumerate(beats):
        nb = json.loads(json.dumps(b))
        fp = f"assets/narration/{reel}-{i+1:02d}.mp3"
        meta = idx.get(fp)
        if not meta or meta.get("sha") != sha(speech(nb)):
            raise SystemExit(f"Missing or stale audio for {fp}: run build/narrate.py first")
        nb["audio"] = fp
        nb["audioMs"] = meta["ms"]
        out.append(nb)
    return out

def build_jsons():
    idx = json.load(open("assets/narration/index.json"))
    sources = json.load(open("data/sources.json"))
    for name, beats in [("site-intro", SITE_INTRO_BEATS), ("jews-prelude", JEWS_PRELUDE_BEATS), ("persians-prelude", PERSIANS_PRELUDE_BEATS)]:
        for b in beats:
            for s in b["steps"]:
                if s["type"] == "caption":
                    for k in s.get("src", []):
                        if k not in sources:
                            raise SystemExit(f"Unknown source key {k!r} in {name}")

    site_intro = {
        "id": "site-intro",
        "title": "Welcome to The Long Map",
        "regions": ["world"],
        "beats": attach_audio("site-intro", SITE_INTRO_BEATS, idx),
    }
    jews_prelude = {
        "id": "jews-prelude",
        "book": "jews",
        "title": "Prelude · Three Thousand Years on One Map",
        "regions": ["world"],
        "beats": attach_audio("jews-prelude", JEWS_PRELUDE_BEATS, idx),
    }
    persians_prelude = {
        "id": "persians-prelude",
        "book": "persians",
        "title": "Prelude · The Plateau Between East and West",
        "regions": ["world"],
        "beats": attach_audio("persians-prelude", PERSIANS_PRELUDE_BEATS, idx),
    }

    for path, obj in [
        ("data/site-intro.json", site_intro),
        ("data/stories/jews/prelude.json", jews_prelude),
        ("data/stories/persians/prelude.json", persians_prelude),
    ]:
        with open(path, "w") as f:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        tot = sum(b["audioMs"] + b.get("pauseAfter", 600) for b in obj["beats"])
        print(f"Wrote {path}: {len(obj['beats'])} beats, ~{tot/1000:.1f}s")

if __name__ == "__main__":
    build_jsons()
