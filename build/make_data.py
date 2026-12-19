"""Builds the story data. Run from the repo root: python3 build/make_data.py
Outputs:
  data/sources.json              shared source registry (all stories)
  data/objects/near-east.json    shared object library = small fact boxes (all stories)
  data/eras/1207bc.json          shared era layer: zone geometry + which object each zone opens
  data/eras/1150bc.json          the same layer for c. 1150 BC (derived from 1207 + the 1207 Play's border steps)
  data/stories/jews/story.json   the 'Story of the Jews' story: title, intro, stops
  data/stories/jews/1207bc.json  events (big fact boxes) for the 1207 BC stop, told from Israel's perspective
  data/stories/jews/1150bc.json  the c. 1150 BC stop: opening film, explore keys and Play to c. 1000 BC
  data/eras/1000bc.json          c. 1000 BC: the c. 1150 BC layer + dashed Ammon, Moab and Edom
  data/stories/jews/1000bc.json  the c. 1000 BC stop ("Chapter 3"): opening film, fact boxes, explore keys and Play to c. 930 BC
  data/eras/930bc.json           c. 930 BC: the c. 1000 BC layer with the hill country as two kingdoms, Israel and Judah
  data/stories/jews/930bc.json   the c. 930 BC stop ("Chapter 4"): opening film, fact boxes, explore keys and Play to 841 BC
  data/eras/722bc.json           the map as Chapter 4 ended (841 BC): the c. 930 BC layer + dashed Aram-Damascus
  data/stories/jews/722bc.json   the 722 BC stop ("Chapter 5"): opening film, fact boxes, explore keys and Play 841 to 720 BC
  data/eras/701bc.json           the map as Chapter 5 ended (720 BC): Israel and Aram gone, Assyrian provinces, Damascus and Samerina
  data/stories/jews/701bc.json   the 701 BC stop
  data/eras/586bc.json           the map as Chapter 6 ended: a smaller Judah, lowlands given to the Philistine cities
  data/stories/jews/586bc.json   the 586 BC stop ("Chapter 7")
  data/eras/538bc.json           the map as Chapter 7 ended: a remnant in Benjamin ("THOSE WHO REMAINED")
  data/stories/jews/538bc.json   the 538 BC stop ("Chapter 8"): opening film, fact boxes, explore keys and Play c. 556 to 516 BC
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import re
import sources, objects, story_jews, narrate, vignettes
src = sources.export()
objs = objects.O
ids = {o["id"] for o in objs}
assert len(ids) == len(objs), "duplicate object id"
CERT = {"attested","disputed","tradition"}
def chk(keys, where):
    for k in keys: assert k in src, f"unknown source {k} in {where}"
for o in objs:
    chk(o["src"], o["id"]); assert o["cert"] in CERT
    for f in o["facts"]: chk(f[2], o["id"]); assert f[1] in CERT
    if o["pop"]: chk(o["pop"]["src"], o["id"]); assert o["pop"]["cert"] in CERT
    for l in o["later"] or []:   # a newer text from a later stop on (objects.later)
        chk(l["src"], o["id"]); assert l["desc"] and isinstance(l["frm"], int)
        for f in l["facts"]: chk(f[2], o["id"]); assert f[1] in CERT
        for k in [k for k, v in l.items() if v is None or v == []]: del l[k]
    for k in [k for k,v in o.items() if v is None]: del o[k]
    if not o["facts"]: del o["facts"]
era1207 = json.load(open("data/eras/1207bc.json"))   # hand-drawn geometry (read, then rewritten with zoneObjects/labelAt)
# narrated films: the opening film (transitionIn.beats) and Play. Every caption sourced and labelled,
# every id/zone known. Labels: attested / disputed / tradition, "scene" (evocative only: no sources,
# must read as "Imagine ...") and, in the opening film only, "frame" (the film's own framing lines:
# no sources, no facts). Spoken text has no digits or brackets; "display" is the subtitle with digits.
TYPES = {"caption","focus","migration","border","battle","year"}
# pacing (see build/README.md): each beat gets duration = reading time of its line (~2.5 words/s, at
# least 2 s; used when the voice is off) and pauseAfter (0.6 s, 1.5 s before a new chapter) unless set by hand. With the voice
# on the recorded line sets the length: audio + audioMs come from assets/narration/index.json
# (build/narrate.py); a line whose text changed since it was recorded is refused.
NIDX = json.load(open(narrate.IDX)) if os.path.exists(narrate.IDX) else {}
SILENT_OK = os.environ.get("TLM_ALLOW_SILENT") == "1"   # build without the voice for lines not recorded yet
def check_stop(stop, era, reel_prefix):
    """checks one stop's events, keys and films against the era it is drawn on; adds pacing and audio"""
    for e in stop["events"]:
        chk(e["src"], e["id"]); assert e["cert"] in CERT
        for c in e["claims"]: chk(c[2], e["id"]); assert c[1] in CERT
        for i in e["objects"] + e["hl"]: assert i in ids, f"unknown object {i} in {e['id']}"
    for i in stop["keyObjects"]: assert i in ids
    for i in stop["explore"]["key"]: assert i in ids, f"unknown explore key {i}"
    play = stop["play"]; zones_known = {f["properties"]["zone"] for f in era["zones"]["features"]} | set(play["zoneObjects"])
    for v in play["zoneObjects"].values(): assert v in ids
    tin = stop["transitionIn"]
    assert isinstance(tin, str) or (isinstance(tin, dict) and isinstance(tin.get("text"), str)), "transitionIn: a string, or {text, beats}"
    reels = [("play", play["beats"], False)] + ([("intro", tin["beats"], True)] if isinstance(tin, dict) and tin.get("beats") else [])
    # optional quick version of the whole chapter (about two minutes): frame lines allowed, no choice
    if stop.get("quick"): reels.append(("quick", stop["quick"]["beats"], True))
    # optional "The story so far" recap before the chapter (build/recap.py): frame lines allowed, no choice
    if stop.get("recap"): reels.append(("recap", stop["recap"]["beats"], True))
    def check_reel(where, beats, frame_ok):
        where_ = f"{stop['label']} {where}"
        assert beats and "chapter" in beats[0], f"{where_}: the first beat opens a chapter"
        assert not any(b.get("choice") for b in beats), f"{where_}: no choice beats (the choice comes at the end of the chapter, in the app)"
        for n,b in enumerate(beats):
            caps = [x for x in b["steps"] if x["type"]=="caption"]
            assert len(caps) == 1, f"{where_} beat {n} needs exactly one caption"
            if "chapter" in b: assert isinstance(b["chapter"], str) and 2 < len(b["chapter"]) < 40, b["chapter"]
            for x in b["steps"]:
                assert x["type"] in TYPES, x["type"]
                if x["type"]=="caption":
                    assert not re.search(r"[()\d]", x["text"]), f"{where_} beat {n}: spoken text has digits or brackets"
                    if "display" in x: assert isinstance(x["display"], str) and x["display"] != x["text"], f"{where_} beat {n}: display"
                    if "ref" in x: assert isinstance(x["ref"], str) and "bible" in x["src"], f"{where_} beat {n}: ref needs the bible source"
                    if x["cert"]=="scene":
                        assert not x["src"] and x["text"].startswith("Imagine"), f"scene caption in {where_} beat {n} must start with 'Imagine'"
                    elif x["cert"]=="frame":
                        assert frame_ok and not x["src"] and not x.get("claims"), f"frame caption in {where_} beat {n}: opening film only, no sources"
                    else: chk(x["src"], f"{where_} beat {n}"); assert x["cert"] in CERT
                    for c in x.get("claims", []): chk(c[2], f"{where_} beat {n}"); assert c[1] in CERT
                if x["type"] in ("migration","battle"): assert x["cert"] in CERT
                for a in x.get("arrows",[]): assert a["cert"] in CERT and a["side"] in ("egypt","enemy")
                for i in x.get("hl",[]): assert i in ids, f"unknown hl {i} in {where_} beat {n}"
                for f in x.get("fade",[]) + x.get("add",[]): assert f["zone"] in zones_known, f["zone"]
    for where, beats, frame_ok in reels: check_reel(where, beats, frame_ok)
    reel_file = {"intro": reel_prefix + "-in", "play": reel_prefix + "-play", "quick": reel_prefix + "-quick", "recap": reel_prefix + "-recap"}
    for where, beats, _ in reels:
        words = 0
        for n,b in enumerate(beats):
            c = next(x for x in b["steps"] if x["type"]=="caption"); wc = len(c["text"].split()); words += wc
            b.setdefault("duration", max(2000, round(wc / 2.5 * 10) * 100))
            # short natural gap after a line; a longer breath only before a new chapter
            nxt = beats[n + 1] if n + 1 < len(beats) else None
            b.setdefault("pauseAfter", 1500 if nxt and nxt.get("chapter") else 600)
            assert 400 <= b["pauseAfter"] <= 2000, f"pauseAfter out of range in beat"
            fp = narrate.file_of(reel_file[where], n); e = NIDX.get(fp)
            if e and os.path.exists(fp) and e["sha"] == narrate.sha(c["text"]):
                assert os.path.getsize(fp) < 80_000, f"{fp} too big"
                b["audio"] = fp; b["audioMs"] = e["ms"]
            else:
                assert SILENT_OK, f"{stop['label']} {where} beat {n}: no recording for this text, run build/narrate.py (or TLM_ALLOW_SILENT=1)"
                print("warning: no voice for", stop["label"], where, "beat", n)
        {"play": play, "intro": tin, "quick": stop.get("quick"), "recap": stop.get("recap")}[where]["words"] = words
    # vignettes (build/vignettes.py): a picture card on the beat whose line starts with "line"
    for where, beats, _ in reels:
        for v in vignettes.VIGNETTES.get(reel_prefix, {}).get(where, []):
            hit = [b for b in beats if next(x for x in b["steps"] if x["type"]=="caption")["text"].startswith(v["line"])]
            name = v.get("src") or v["images"][0]["src"]
            assert len(hit) == 1, f"vignette {name}: line {v['line']!r} matches {len(hit)} beats in {stop['label']} {where}"
            FX = {"smoke", "fire", "waves", "birds", "dust", "clouds"}
            def pic(p):
                assert os.path.exists(p["src"]) and p["src"].endswith(".webp") and os.path.getsize(p["src"]) < 150_000, f"vignette {p['src']}: missing, not WebP or too big"
                assert p.get("alt"), f"vignette {p['src']}: alt text"
                fx = p.get("fx"); fx = [fx] if isinstance(fx, str) else (fx or [])
                assert set(fx) <= FX and not (fx and p.get("photo")), f"vignette {p['src']}: bad fx (or fx on a photo)"
                out = {k: p[k] for k in ("src", "alt", "caption", "photo") if k in p}
                if fx: out["fx"] = " ".join(fx)
                return out
            if "images" in v:
                assert len(v["images"]) == 2 and "src" not in v, f"vignette {name}: images must be a pair"
                vg = {"images": [pic(p) for p in v["images"]]}
                vg.update({k: v[k] for k in ("caption", "beats") if k in v})
            else:
                vg = pic(v)
                if "beats" in v: vg["beats"] = v["beats"]
            hit[0]["vignette"] = vg
NOTE = "Outlines are approximate. Drawn by The Long Map from the sources in each fact box, not traced from one published map. Solid = core area well documented. Dashed = extent uncertain. Coastline and rivers are modern."
zmap = {"egypt":"egypt","hatti":"hatti","assyria":"assyria","babylon":"babylon_s","elam":"elam","israel":"israelp"}
labelAt = {k: c.get("labelAt") for k,c in era1207.get("cards",{}).items()} or era1207.get("labelAt")
# the people label "Israel" sits inside the central hill country (it used to hang out over the sea west of the coast)
labelAt["israel"] = story_jews.NAR.ISRAEL_LABEL
era = {"year":-1207,"label":"1207 BC","zones":era1207["zones"],"zoneObjects":zmap,"labelAt":labelAt,"note":NOTE}
# c. 1150 BC: the map where the 1207 BC Play ends, taken from that Play's own border steps:
# the Hittite empire gone, Egyptian-held Canaan gone, Israel's villages drawn over the central hill country,
# and Philistia (dashed) on the southern coast. Nothing else is redrawn.
def border_adds(beats):
    out = {}
    for b in beats:
        for x in b["steps"]:
            for a in x.get("add", []) if x["type"] == "border" else []: out[a["zone"]] = a
    return out
ADD = border_adds(story_jews.NAR.PLAY)
f1150 = []
for f in era1207["zones"]["features"]:
    z, c = f["properties"]["zone"], f["properties"]["certainty"]
    if z == "hatti" or (z == "egypt" and c == "unsure"): continue
    if z == "israel":
        h = ADD["highlands"]
        f = {"type":"Feature","properties":{"zone":"israel","certainty":"people","part":"Central hill country, Iron I villages (drawn for c. 1150 BC)"},
             "geometry":{"type":"Polygon","coordinates":[h["coords"]]}}
    f1150.append(f)
ph = ADD["philistia"]
f1150.append({"type":"Feature","properties":{"zone":"philistia","certainty":"unsure","part":"Philistine cities of the southern coast (drawn for c. 1150 BC; extent uncertain)"},
              "geometry":{"type":"Polygon","coordinates":[ph["coords"]]}})
z1150 = {k: v for k, v in zmap.items() if k != "hatti"}; z1150["philistia"] = "philistines"
l1150 = {k: v for k, v in labelAt.items() if k != "hatti"}; l1150["israel"] = ADD["highlands"]["labelAt"]; l1150["philistia"] = ph["labelAt"]
# the same words the Play wrote on the map, so the label does not change at the hand-over
zl1150 = {"israel": ADD["highlands"]["label"], "philistia": ph["label"]}
era1150 = {"year":-1150,"label":"c. 1150 BC","zones":{"type":"FeatureCollection","features":f1150},"zoneObjects":z1150,"labelAt":l1150,"zoneLabels":zl1150,"note":NOTE}
# c. 1000 BC: the c. 1150 BC map (no border for David or Solomon) plus the neighbours east of the Jordan,
# dashed because their extent around 1000 BC is uncertain. The Play draws the split of c. 930 BC itself.
NEIGH = {
 "ammon":([[35.62,32.30],[35.95,32.38],[36.25,32.18],[36.25,31.85],[36.0,31.72],[35.72,31.78],[35.6,32.0],[35.62,32.30]],"Ammon, around Rabbah (drawn for c. 1000 BC; extent uncertain)",[36.02,32.06],"AMMON"),
 "moab":([[35.6,31.7],[35.95,31.7],[36.12,31.4],[36.0,31.06],[35.62,31.06],[35.58,31.4],[35.6,31.7]],"Moab, the plateau east of the Dead Sea (drawn for c. 1000 BC; extent uncertain)",[35.86,31.33],"MOAB"),
 "edom":([[35.42,31.0],[35.9,30.98],[35.85,30.3],[35.45,29.95],[35.17,30.25],[35.25,30.75],[35.42,31.0]],"Edom, the highlands and Arabah south-east of the Dead Sea (drawn for c. 1000 BC; extent uncertain)",[35.58,30.5],"EDOM")}
f1000 = [dict(f) for f in f1150] + [{"type":"Feature","properties":{"zone":z,"certainty":"unsure","part":p},"geometry":{"type":"Polygon","coordinates":[c]}} for z,(c,p,_,_) in NEIGH.items()]
z1000 = dict(z1150, ammon="ammon", moab="moab", edom="edom")
l1000 = dict(l1150, **{z: v[2] for z, v in NEIGH.items()})
zl1000 = dict(zl1150, **{z: v[3] for z, v in NEIGH.items()})
era1000 = {"year":-1000,"label":"c. 1000 BC","zones":{"type":"FeatureCollection","features":f1000},"zoneObjects":z1000,"labelAt":l1000,"zoneLabels":zl1000,"note":NOTE}
# c. 930 BC: the c. 1000 BC map with the hill country redrawn as the two kingdoms, exactly as the end of the
# Chapter 3 Play left it (ISRAEL north, JUDAH south, a small gap just north of Jerusalem, dashed edges)
import narration_jews_1000 as N1000
f930 = [dict(f) for f in f1000 if f["properties"]["zone"] != "israel"] + [
 {"type":"Feature","properties":{"zone":"israel","certainty":"people","kingdom":True,"part":"Kingdom of Israel, the north (drawn for c. 930 BC; borders uncertain)"},"geometry":{"type":"Polygon","coordinates":[N1000.NORTH]}},
 {"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":"Kingdom of Judah, the south (drawn for c. 930 BC; borders uncertain)"},"geometry":{"type":"Polygon","coordinates":[N1000.SOUTH]}}]
z930 = dict(z1000, israel="israelk", judah="judah")
l930 = dict(l1000, israel=[35.24,32.22], judah=[35.13,31.62])
zl930 = dict(zl1000, israel="ISRAEL", judah="JUDAH")
era930 = {"year":-930,"label":"c. 930 BC","zones":{"type":"FeatureCollection","features":f930},"zoneObjects":z930,"labelAt":l930,"zoneLabels":zl930,"note":NOTE}
# 722 BC stop: the map as the Chapter 4 Play left it in 841 BC (Israel, Judah and a dashed Aram-Damascus).
# The Chapter 5 Play itself draws the Assyrian provinces (732 BC) and Samerina (722-720 BC).
import narration_jews_930 as N930
f722 = [dict(f) for f in f930] + [{"type":"Feature","properties":{"zone":"aram","certainty":"unsure","part":"Aram-Damascus (drawn for c. 841 BC; extent uncertain)"},"geometry":{"type":"Polygon","coordinates":[N930.ARAM_RING]}}]
z722 = dict(z930, aram="aramdamascus")
l722 = dict(l930, aram=[36.65,33.55])
zl722 = dict(zl930, aram="ARAM-DAMASCUS")
era722 = {"year":-722,"label":"722 BC","zones":{"type":"FeatureCollection","features":f722},"zoneObjects":z722,"labelAt":l722,"zoneLabels":zl722,"note":NOTE}
# 701 BC stop: the map as the Chapter 5 Play left it in 720 BC: Israel and Aram are gone, and the same three Assyrian
# shapes the Play drew (the provinces of 732 BC, Damascus, Samerina) are in their place, with the same labels.
import narration_jews_722 as N722
ASSY_PARTS = {"prov":(N722.NORTHPROV,"Assyrian provinces in Galilee and Gilead (from 732 BC; borders uncertain)",[35.55,32.85],"ASSYRIAN PROVINCES"),
              "damascus":(N930.ARAM_RING,"Damascus, an Assyrian province from 732 BC (extent uncertain)",[36.65,33.55],"DAMASCUS"),
              "samerina":(N1000.NORTH,"Samerina, the Assyrian province around Samaria (from c. 720 BC; borders uncertain)",[35.24,32.22],"SAMERINA")}
f701 = [dict(f) for f in f722 if f["properties"]["zone"] not in ("israel","aram")] + [
 {"type":"Feature","properties":{"zone":z,"certainty":"unsure","part":p},"geometry":{"type":"Polygon","coordinates":[c]}} for z,(c,p,_,_) in ASSY_PARTS.items()]
z701 = {k: v for k, v in z722.items() if k not in ("israel","aram")}; z701.update({z: "assyria" for z in ASSY_PARTS})
l701 = {k: v for k, v in l722.items() if k not in ("israel","aram")}; l701.update({z: v[2] for z, v in ASSY_PARTS.items()})
zl701 = {k: v for k, v in zl722.items() if k not in ("israel","aram")}; zl701.update({z: v[3] for z, v in ASSY_PARTS.items()})
era701 = {"year":-701,"label":"701 BC","zones":{"type":"FeatureCollection","features":f701},"zoneObjects":z701,"labelAt":l701,"zoneLabels":zl701,"note":NOTE}

# 586 BC stop: the map as the Chapter 6 Play left it in 701 BC: a smaller Judah (the lowlands given to Ashdod,
# Ekron and Gaza), Assyrian provinces still in the north. The Chapter 7 Play then takes Assyria down and Babylon up.
import narration_jews_701 as N701
JUDAH_AFTER, SHEPH = N701.JUDAH_AFTER, N701.SHEPH
f586 = []
for f in f701:
    f = dict(f); f["properties"] = dict(f["properties"]); f["geometry"] = dict(f["geometry"])
    if f["properties"]["zone"] == "judah":
        f["geometry"] = {"type":"Polygon","coordinates":[JUDAH_AFTER]}
        f["properties"]["part"] = "Kingdom of Judah after 701 BC, the lowlands lost (borders uncertain)"
    f586.append(f)
f586.append({"type":"Feature","properties":{"zone":"philistia","certainty":"unsure","part":"Judah's lowlands given to Ashdod, Ekron and Gaza after 701 BC (extent uncertain)"},"geometry":{"type":"Polygon","coordinates":[SHEPH]}})
z586 = dict(z701); l586 = dict(l701, judah=[35.2,31.55]); zl586 = dict(zl701)
era586 = {"year":-586,"label":"586 BC","zones":{"type":"FeatureCollection","features":f586},"zoneObjects":z586,"labelAt":l586,"zoneLabels":zl586,"note":NOTE}
BENJAMIN = story_jews.NAR586.BENJAMIN
f538 = []
for f in f586:
    f = dict(f); f["properties"] = dict(f["properties"]); f["geometry"] = dict(f["geometry"])
    if f["properties"]["zone"] == "judah":
        f["geometry"] = {"type":"Polygon","coordinates":[BENJAMIN]}
        f["properties"]["part"] = "Remnant in Benjamin after 586 BC (those who remained; no restored kingdom border)"
        f["properties"]["certainty"] = "people"
    f538.append(f)
z538 = dict(z586); l538 = dict(l586, judah=[35.20,31.88]); zl538 = dict(zl586, judah="THOSE WHO REMAINED")
era538 = {"year":-538,"label":"538 BC","zones":{"type":"FeatureCollection","features":f538},"zoneObjects":z538,"labelAt":l538,"zoneLabels":zl538,"note":NOTE}
YEHUD = story_jews.NAR538.YEHUD
f167 = []
for f in f538:
    f = dict(f); f["properties"] = dict(f["properties"]); f["geometry"] = dict(f["geometry"])
    if f["properties"]["zone"] == "judah":
        f["geometry"] = {"type":"Polygon","coordinates":[YEHUD]}
        f["properties"]["part"] = "Yehud, a small Persian province around Jerusalem (end of Chapter 8)"
        f["properties"]["certainty"] = "people"
    f167.append(f)
z167 = dict(z538); l167 = dict(l538, judah=[35.22,31.72]); zl167 = dict(zl538, judah="YEHUD")
era167 = {"year":-167,"label":"167 BC","zones":{"type":"FeatureCollection","features":f167},"zoneObjects":z167,"labelAt":l167,"zoneLabels":zl167,"note":NOTE}
JUD9 = story_jews.NAR63.JUDAEA_END9
f63 = []
for f in f167:
    f = dict(f); f["properties"] = dict(f["properties"]); f["geometry"] = dict(f["geometry"])
    if f["properties"]["zone"] == "judah":
        f["geometry"] = {"type":"Polygon","coordinates":[JUD9]}
        f["properties"]["part"] = "Judaea under the early Hasmoneans (end of Chapter 9)"
        f["properties"]["certainty"] = "people"
    f63.append(f)
z63 = dict(z167); l63 = dict(l167, judah=[35.18,31.72]); zl63 = dict(zl167, judah="JUDAEA")
era63 = {"year":-63,"label":"63 BC","zones":{"type":"FeatureCollection","features":f63},"zoneObjects":z63,"labelAt":l63,"zoneLabels":zl63,"note":NOTE}
# Late eras: the Assyrian and Kassite-era shapes carried over from the earlier maps are no longer true after 539 BC
# (Assyria fell in 612-609 BC; Elam, Babylonia, Ammon, Moab and the old provinces were absorbed by Persia and then
# the Hellenistic kingdoms). Drop them, keep only shapes that still hold, and relabel the rest for their time.
def trim_era(e, drop, labels=None, objs=None):
    e["zones"]["features"] = [f for f in e["zones"]["features"] if f["properties"]["zone"] not in drop]
    for k in ("zoneObjects","labelAt","zoneLabels"):
        e[k] = {z: v for z, v in e[k].items() if z not in drop}
    e["zoneLabels"].update(labels or {}); e["zoneObjects"].update(objs or {})
    for f in e["zones"]["features"]:
        if f["properties"]["zone"] == "samerina": f["properties"]["part"] = "Samaria, the district around the old northern capital (borders uncertain)"
        if f["properties"]["zone"] == "edom" and e["year"] >= -167: f["properties"]["part"] = "Land of the Nabataeans around Petra (extent uncertain)"
trim_era(era538, {"assyria","prov","damascus"}, {"samerina":"SAMARIA"}, {"samerina":"samaria"})
trim_era(era167, {"assyria","babylon","elam","prov","damascus","ammon","moab","philistia"}, {"samerina":"SAMARIA","edom":"NABATAEANS"}, {"samerina":"samaria"})
trim_era(era63, {"assyria","babylon","elam","prov","damascus","ammon","moab","philistia","samerina"}, {"edom":"NABATAEANS"})
# 37 BC stop: the map as the Chapter 10 Play left it (Pompey's smaller Judaea, Galilee and Peraea; JUDAEA label)
f37 = [dict(f) for f in era63["zones"]["features"] if f["properties"]["zone"] != "judah"] + [
 {"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":p},"geometry":{"type":"Polygon","coordinates":[c]}}
 for c, p in zip(story_jews.NAR37.END10, ["Judaea after Pompey's settlement (end of Chapter 10)", "Galilee (end of Chapter 10)", "Peraea, east of the Jordan (end of Chapter 10)"])]
era37 = {"year":-37,"label":"37 BC","zones":{"type":"FeatureCollection","features":f37},"zoneObjects":dict(era63["zoneObjects"]),
         "labelAt":dict(era63["labelAt"], judah=[35.15,31.62]),"zoneLabels":dict(era63["zoneLabels"], judah="JUDAEA"),"note":NOTE}
# AD 70 stop: the map as the Chapter 11 Play left it (Herod's kingdom in three shares; JUDAEA label)
f70 = [dict(f) for f in era37["zones"]["features"] if f["properties"]["zone"] != "judah"] + [
 {"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":p},"geometry":{"type":"Polygon","coordinates":[c]}}
 for c, p in zip(story_jews.NAR70.END11, ["Judaea, Samaria and Idumea under Archelaus (end of Chapter 11)", "Galilee under Antipas (end of Chapter 11)", "Peraea under Antipas (end of Chapter 11)", "The north-east under Philip (end of Chapter 11)"])]
era70 = {"year":70,"label":"AD 70","zones":{"type":"FeatureCollection","features":f70},"zoneObjects":dict(era37["zoneObjects"]),
         "labelAt":dict(era37["labelAt"], judah=[35.12,31.70]),"zoneLabels":dict(era37["zoneLabels"], judah="JUDAEA"),"note":NOTE}
# AD 135 stop: the map as the Chapter 12 Play left it (the province, Agrippa II's north-east)
f135 = [dict(f) for f in era70["zones"]["features"] if f["properties"]["zone"] != "judah"] + [
 {"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":p},"geometry":{"type":"Polygon","coordinates":[c]}}
 for c, p in zip(story_jews.NAR135.END12, ["The Roman province of Judaea (end of Chapter 12)", "The north-east under Agrippa II (end of Chapter 12)"])]
era135 = {"year":135,"label":"AD 135","zones":{"type":"FeatureCollection","features":f135},"zoneObjects":dict(era70["zoneObjects"]),
         "labelAt":dict(era70["labelAt"], judah=[35.20,31.80]),"zoneLabels":dict(era70["zoneLabels"], judah="JUDAEA", edom="ARABIA"),"note":NOTE}
# by AD 135 the Nabataean kingdom is the Roman province of Arabia (annexed 106); the opener goes back to 71 and redraws NABATAEANS
for f in era135["zones"]["features"]:
    if f["properties"]["zone"] == "edom": f["properties"] = dict(f["properties"], part="Roman province of Arabia, the former Nabataean kingdom around Petra (annexed AD 106; extent approximate)")
# AD 200 stop: the map as the Chapter 13 Play left it (Syria Palaestina), Arabia a Roman province since 106, Babylonia under the Parthians
N200 = story_jews.NAR200
f200 = [dict(f) for f in era135["zones"]["features"] if f["properties"]["zone"] not in ("judah", "edom")]
f200 += [dict(f, properties=dict(f["properties"], part="Roman province of Arabia (annexed AD 106; extent approximate)")) for f in era135["zones"]["features"] if f["properties"]["zone"] == "edom"]
f200 += [{"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":"Syria Palaestina (end of Chapter 13)"},"geometry":{"type":"Polygon","coordinates":[N200.PROVINCE]}},
         {"type":"Feature","properties":{"zone":"babylon","certainty":"unsure","part":"Babylonia under the Parthian kings (approximate)"},"geometry":{"type":"Polygon","coordinates":[N200.BABYLONIA]}}]
era200 = {"year":200,"label":"AD 200","zones":{"type":"FeatureCollection","features":f200},"zoneObjects":dict(era135["zoneObjects"], babylon="babylon"),
         "labelAt":dict(era135["labelAt"], judah=[35.25,31.95], babylon=[45.6,31.6]),"zoneLabels":dict(era135["zoneLabels"], judah="SYRIA PALAESTINA", edom="ARABIA", babylon="PARTHIANS"),"note":NOTE}
# AD 638 stop: the map as the Chapter 14 Play left it (Palaestina back under Rome, Persia in Babylonia), Arabia approximate
f638 = [dict(f) for f in era200["zones"]["features"] if f["properties"]["zone"] not in ("judah", "babylon")]
f638 += [{"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":"Palaestina, Roman again after the Persian war (end of Chapter 14)"},"geometry":{"type":"Polygon","coordinates":[N200.PROVINCE]}},
         {"type":"Feature","properties":{"zone":"babylon","certainty":"unsure","part":"Babylonia under the Sasanian Persian kings (approximate)"},"geometry":{"type":"Polygon","coordinates":[N200.BABYLONIA]}}]
era638 = {"year":638,"label":"AD 638","zones":{"type":"FeatureCollection","features":f638},"zoneObjects":dict(era200["zoneObjects"]),
         "labelAt":dict(era200["labelAt"]),"zoneLabels":dict(era200["zoneLabels"], judah="PALAESTINA", babylon="SASANIAN PERSIA"),"note":NOTE}
# 1099 stop: the map as the Chapter 15 Play left it (Fatimids again in 1098, caliphate in Iraq)
N638 = story_jews.NAR638
f1099 = [dict(f) for f in era638["zones"]["features"] if f["properties"]["zone"] not in ("judah", "babylon")]
f1099 += [{"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":"Under the Fatimids again from 1098 (end of Chapter 15)"},"geometry":{"type":"Polygon","coordinates":[N638.PROVINCE]}},
         {"type":"Feature","properties":{"zone":"babylon","certainty":"unsure","part":"Iraq under the Abbasid caliphs and Seljuk sultans (approximate)"},"geometry":{"type":"Polygon","coordinates":[N638.BABYLONIA]}}]
era1099 = {"year":1099,"label":"1099","zones":{"type":"FeatureCollection","features":f1099},"zoneObjects":dict(era638["zoneObjects"]),
         "labelAt":dict(era638["labelAt"]),"zoneLabels":dict(era638["zoneLabels"], judah="FATIMID AGAIN (1098)", babylon="CALIPHATE (IRAQ)"),"note":NOTE}
# 1517 stop: the map as the Chapter 16 Play left it (Mamluk rule)
f1517 = [dict(f) for f in era1099["zones"]["features"] if f["properties"]["zone"] not in ("judah", "babylon")]
f1517 += [{"type":"Feature","properties":{"zone":"babylon","certainty":"unsure","part":"Iraq under the Safavid shahs of Persia from 1508; the Ottomans take Baghdad in 1534 (approximate)"},"geometry":{"type":"Polygon","coordinates":[N638.BABYLONIA]}}]
f1517 += [{"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":"Under the Mamluk sultans of Cairo (end of Chapter 16)"},"geometry":{"type":"Polygon","coordinates":[N638.PROVINCE]}}]
era1517 = {"year":1517,"label":"1517","zones":{"type":"FeatureCollection","features":f1517},"zoneObjects":dict(era1099["zoneObjects"]),
         "labelAt":dict(era1099["labelAt"]),"zoneLabels":dict(era1099["zoneLabels"], judah="MAMLUK RULE", babylon="SAFAVID PERSIA (IRAQ)"),"note":NOTE}
# 1665 stop: the map as the Chapter 17 Play left it (Ottoman empire; Iraq Ottoman again from 1638)
f1665 = [dict(f) for f in era1517["zones"]["features"] if f["properties"]["zone"] not in ("judah", "babylon")]
f1665 += [{"type":"Feature","properties":{"zone":"babylon","certainty":"unsure","part":"Iraq under the Ottomans (Baghdad retaken from Persia in 1638) (approximate)"},"geometry":{"type":"Polygon","coordinates":[N638.BABYLONIA]}}]
f1665 += [{"type":"Feature","properties":{"zone":"judah","certainty":"people","kingdom":True,"part":"Under the Ottoman sultans (end of Chapter 17)"},"geometry":{"type":"Polygon","coordinates":[N638.PROVINCE]}}]
era1665 = {"year":1665,"label":"1665","zones":{"type":"FeatureCollection","features":f1665},"zoneObjects":dict(era1517["zoneObjects"]),
         "labelAt":dict(era1517["labelAt"]),"zoneLabels":dict(era1517["zoneLabels"], judah="OTTOMAN EMPIRE", babylon="OTTOMAN IRAQ"),"note":NOTE}
# 1882 stop: the map as the Chapter 18 Play left it (Ottoman rule restored in 1840)
f1882 = [dict(f) for f in era1665["zones"]["features"]]
era1882 = {"year":1882,"label":"1882","zones":{"type":"FeatureCollection","features":f1882},"zoneObjects":dict(era1665["zoneObjects"]),
         "labelAt":dict(era1665["labelAt"]),"zoneLabels":dict(era1665["zoneLabels"]),"note":NOTE}
# 1917 stop: the map as the Chapter 19 Play left it (still Ottoman); the Play steps to British rule and the Mandate
f1917 = [dict(f) for f in era1882["zones"]["features"]]
era1917 = {"year":1917,"label":"1917","zones":{"type":"FeatureCollection","features":f1917},"zoneObjects":dict(era1882["zoneObjects"]),
         "labelAt":dict(era1882["labelAt"]),"zoneLabels":dict(era1882["zoneLabels"]),"note":NOTE}
# 1939 stop: British Mandate west of the Jordan + Transjordan east of the Jordan (as Chapter 20 Play left it)
import narration_jews_1917 as N1917
f1939 = [dict(f) for f in era1917["zones"]["features"] if f["properties"]["zone"] not in ("edom", "judah")] + [
    {"type":"Feature","properties":{"zone":"judah","certainty":"unsure","part":"British Mandate for Palestine (west of the Jordan, 1922-1948)"},"geometry":{"type":"Polygon","coordinates":[N1917.MANDATE_WEST]}},
    {"type":"Feature","properties":{"zone":"transjordan","certainty":"unsure","part":"Emirate of Transjordan (set apart east of the Jordan, 1921)"},"geometry":{"type":"Polygon","coordinates":[N1917.TRANSJORDAN]}},
]
era1939 = {"year":1939,"label":"1939","zones":{"type":"FeatureCollection","features":f1939},
         "zoneObjects":dict(era1917["zoneObjects"], transjordan="rabbah"),
         "labelAt":dict(era1917["labelAt"], judah=[34.95, 32.05], transjordan=[36.50, 31.55]),
         "zoneLabels":dict(era1917["zoneLabels"], judah="BRITISH MANDATE", transjordan="TRANSJORDAN", babylon="IRAQ"),"note":NOTE}
# 1948, 1950, 1967 stops: State of Israel and modern borders
era1948 = json.load(open(os.path.join(os.path.dirname(__file__), "era_1948.json")))
era1950 = json.load(open("data/eras/1950ad.json"))
era1967 = json.load(open("data/eras/1967ad.json"))
stop = story_jews.STOP; stop1150 = story_jews.STOP1150; stop1000 = story_jews.STOP1000; stop930 = story_jews.STOP930; stop722 = story_jews.STOP722; stop701 = story_jews.STOP701; stop586 = story_jews.STOP586; stop538 = story_jews.STOP538; stop167 = story_jews.STOP167; stop63 = story_jews.STOP63; stop37 = story_jews.STOP37; stop70 = story_jews.STOP70; stop135 = story_jews.STOP135; stop200 = story_jews.STOP200; stop638 = story_jews.STOP638; stop1099 = story_jews.STOP1099; stop1517 = story_jews.STOP1517; stop1665 = story_jews.STOP1665; stop1882 = story_jews.STOP1882; stop1917 = story_jews.STOP1917; stop1939 = story_jews.STOP1939; stop1948 = story_jews.STOP1948; stop1950 = story_jews.STOP1950; stop1967 = story_jews.STOP1967
era1973 = json.load(open("data/eras/1973ad.json"))
era1982 = json.load(open("data/eras/1982ad.json"))
stop1973 = story_jews.STOP1973; stop1982 = story_jews.STOP1982
era2000 = json.load(open("data/eras/2000ad.json"))
era2023 = json.load(open("data/eras/2023ad.json"))
stop2000 = story_jews.STOP2000; stop2023 = story_jews.STOP2023
check_stop(stop, era, "jews-1207")
check_stop(stop1150, era1150, "jews-1150")
check_stop(stop1000, era1000, "jews-1000")
check_stop(stop930, era930, "jews-930")
check_stop(stop722, era722, "jews-722")
check_stop(stop701, era701, "jews-701")
check_stop(stop586, era586, "jews-586")
check_stop(stop538, era538, "jews-538")
check_stop(stop167, era167, "jews-167")
check_stop(stop63, era63, "jews-63")
check_stop(stop37, era37, "jews-37")
check_stop(stop70, era70, "jews-70")
check_stop(stop135, era135, "jews-135")
check_stop(stop200, era200, "jews-200")
check_stop(stop638, era638, "jews-638")
check_stop(stop1099, era1099, "jews-1099")
check_stop(stop1517, era1517, "jews-1517")
check_stop(stop1665, era1665, "jews-1665")
check_stop(stop1882, era1882, "jews-1882")
check_stop(stop1917, era1917, "jews-1917")
check_stop(stop1939, era1939, "jews-1939")
check_stop(stop1948, era1948, "jews-1948")
check_stop(stop1950, era1950, "jews-1950")
check_stop(stop1967, era1967, "jews-1967")
check_stop(stop1973, era1973, "jews-1973")
check_stop(stop1982, era1982, "jews-1982")
check_stop(stop2000, era2000, "jews-2000")
check_stop(stop2023, era2023, "jews-2023")
import story_persians
check_stop(story_persians.STOP_2700, story_persians.ERA_2700, "persians-2700")
check_stop(story_persians.STOP_1000, story_persians.ERA_1000, "persians-1000")
check_stop(story_persians.STOP_550, story_persians.ERA_550, "persians-550")
def w(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p,"w"), ensure_ascii=False, separators=(",",":"))
    print(p, os.path.getsize(p))
w("data/sources.json", src)
w("data/objects/near-east.json", {"library":"near-east","note":"Shared by all stories. Each object is one small fact box.","objects":objs})
w("data/eras/1207bc.json", era)
w("data/eras/1150bc.json", era1150)
w("data/eras/1000bc.json", era1000)
w("data/eras/930bc.json", era930)
w("data/eras/722bc.json", era722)
w("data/eras/701bc.json", era701)
w("data/eras/586bc.json", era586)
w("data/eras/538bc.json", era538)
w("data/eras/167bc.json", era167)
w("data/eras/63bc.json", era63)
w("data/eras/37bc.json", era37)
w("data/eras/70ad.json", era70)
w("data/eras/135ad.json", era135)
w("data/eras/200ad.json", era200)
w("data/eras/638ad.json", era638)
w("data/eras/1099ad.json", era1099)
w("data/eras/1517ad.json", era1517)
w("data/eras/1665ad.json", era1665)
w("data/eras/1882ad.json", era1882)
w("data/eras/1917ad.json", era1917)
w("data/eras/1939ad.json", era1939)
w("data/eras/1948ad.json", era1948)
w("data/stories/jews/story.json", story_jews.STORY)
w("data/stories/jews/1207bc.json", stop)
w("data/stories/jews/1150bc.json", stop1150)
w("data/stories/jews/1000bc.json", stop1000)
w("data/stories/jews/930bc.json", stop930)
w("data/stories/jews/722bc.json", stop722)
w("data/stories/jews/701bc.json", stop701)
w("data/stories/jews/586bc.json", stop586)
w("data/stories/jews/538bc.json", stop538)
w("data/stories/jews/167bc.json", stop167)
w("data/stories/jews/63bc.json", stop63)
w("data/stories/jews/37bc.json", stop37)
w("data/stories/jews/70ad.json", stop70)
w("data/stories/jews/135ad.json", stop135)
w("data/stories/jews/200ad.json", stop200)
w("data/stories/jews/638ad.json", stop638)
w("data/stories/jews/1099ad.json", stop1099)
w("data/stories/jews/1517ad.json", stop1517)
w("data/stories/jews/1665ad.json", stop1665)
w("data/stories/jews/1882ad.json", stop1882)
w("data/stories/jews/1917ad.json", stop1917)
w("data/stories/jews/1939ad.json", stop1939)
w("data/stories/jews/1948ad.json", stop1948)
w("data/stories/jews/1950ad.json", stop1950)
w("data/stories/jews/1967ad.json", stop1967)
w("data/stories/jews/1973ad.json", stop1973)
w("data/stories/jews/1982ad.json", stop1982)
w("data/stories/jews/2000ad.json", stop2000)
w("data/stories/jews/2023ad.json", stop2023)
w("data/eras/persians-2700bc.json", story_persians.ERA_2700)
w("data/eras/persians-1000bc.json", story_persians.ERA_1000)
w("data/eras/persians-550bc.json", story_persians.ERA_550)
w("data/stories/persians/story.json", story_persians.STORY)
w("data/stories/persians/2700bc.json", story_persians.STOP_2700)
w("data/stories/persians/1000bc.json", story_persians.STOP_1000)
w("data/stories/persians/550bc.json", story_persians.STOP_550)
for st in (stop, stop1150, stop1000, stop930, stop722, stop701, stop586, stop538, stop167, stop63, stop37, stop70, stop135, stop200, stop638, stop1099, stop1517, stop1665, stop1882, stop1917, stop1939, stop1948, stop1950, stop1967, stop1973, stop1982, stop2000, stop2023):
    play, tin = st["play"], st["transitionIn"]
    print(st["label"], "events", len(st["events"]), "play beats", len(play["beats"]), "words", play["words"], "voice min", round(sum(b.get("audioMs", b["duration"])+b["pauseAfter"] for b in play["beats"])/60000, 1),
          "opening beats", len(tin["beats"]) if isinstance(tin, dict) else 0, "explore keys", len(st["explore"]["key"]))
    if st.get("quick"):
        q = st["quick"]; print(st["label"], "QUICK beats", len(q["beats"]), "words", q["words"], "voice min", round(sum(b.get("audioMs", b["duration"])+b["pauseAfter"] for b in q["beats"])/60000, 2))
    if st.get("recap"):
        q = st["recap"]; print(st["label"], "RECAP beats", len(q["beats"]), "words", q["words"], "voice s", round(sum(b.get("audioMs", b["duration"])+b["pauseAfter"] for b in q["beats"])/1000, 1))
print("objects", len(objs), "sources", len(src))
