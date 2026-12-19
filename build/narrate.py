"""Records the narration: one mp3 per beat, in assets/narration/. Run from the repo root:
  ELEVENLABS_API_KEY=... python3 build/narrate.py            (records only lines that are new or changed)
The key is read from the environment only and is never written or printed.
Voice: Grant Gravitas (ElevenLabs VC6vCXhVaI8BZefRtXZV), eleven_multilingual_v2, the voice's own settings
but speed 1.0 for a calm pace. Mono mp3, 22.05 kHz, 32 kbit/s.
Continuity: each line is sent with the request ids of up to three lines before it (request stitching)
and the text of the next line, so the reel sounds like one read.
Writes assets/narration/index.json: file -> {ms, sha} (ms from ffprobe, sha of the spoken text);
make_data.py uses ms as the line's real length and refuses lines whose text no longer matches.
"""
import hashlib, json, os, subprocess, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
import recap as R
import narration_persians_2700 as P2700, narration_persians_1000 as P1000, narration_persians_550 as P550
import narration_intro_preludes as NIP
import narration_jews_1207 as N, narration_jews_1150 as N1150, narration_jews_1000 as N1000, narration_jews_930 as N930, narration_jews_722 as N722, narration_jews_701 as N701, narration_jews_586 as N586, narration_jews_538 as N538, narration_jews_167 as N167, narration_jews_63 as N63, narration_jews_37 as N37, narration_jews_70 as N70, narration_jews_135 as N135, narration_jews_200 as N200, narration_jews_638 as N638, narration_jews_1099 as N1099, narration_jews_1517 as N1517, narration_jews_1665 as N1665, narration_jews_1882 as N1882, narration_jews_1917 as N1917, narration_jews_1939 as N1939, narration_jews_1948 as N1948, narration_jews_1950 as N1950, narration_jews_1967 as N1967, narration_jews_1973 as N1973, narration_jews_1982 as N1982, narration_jews_2000 as N2000, narration_jews_2023 as N2023
VOICE = "VC6vCXhVaI8BZefRtXZV"; MODEL = "eleven_multilingual_v2"; FMT = "mp3_22050_32"
SETTINGS = {"stability": 0.32, "similarity_boost": 0.75, "style": 0.47, "use_speaker_boost": True, "speed": 1.0}
OUT = "assets/narration"; IDX = f"{OUT}/index.json"
# reel name -> (narration module, beats); the reel name is the mp3 file prefix
REELS = {"jews-1207-in": (N, N.INTRO_BEATS), "jews-1207-play": (N, N.PLAY), "jews-1207-quick": (N, N.QUICK),
         "jews-1150-in": (N1150, N1150.INTRO_BEATS), "jews-1150-play": (N1150, N1150.PLAY), "jews-1150-quick": (N1150, N1150.QUICK),
         "jews-1000-in": (N1000, N1000.INTRO_BEATS), "jews-1000-play": (N1000, N1000.PLAY), "jews-1000-quick": (N1000, N1000.QUICK),
         "jews-930-in": (N930, N930.INTRO_BEATS), "jews-930-play": (N930, N930.PLAY), "jews-930-quick": (N930, N930.QUICK),
         "jews-722-in": (N722, N722.INTRO_BEATS), "jews-722-play": (N722, N722.PLAY), "jews-722-quick": (N722, N722.QUICK),
         "jews-701-in": (N701, N701.INTRO_BEATS), "jews-701-play": (N701, N701.PLAY), "jews-701-quick": (N701, N701.QUICK),
         "jews-586-in": (N586, N586.INTRO_BEATS), "jews-586-play": (N586, N586.PLAY), "jews-586-quick": (N586, N586.QUICK),
         "jews-538-in": (N538, N538.INTRO_BEATS), "jews-538-play": (N538, N538.PLAY), "jews-538-quick": (N538, N538.QUICK),
         "jews-167-in": (N167, N167.INTRO_BEATS), "jews-167-play": (N167, N167.PLAY), "jews-167-quick": (N167, N167.QUICK),
         "jews-63-in": (N63, N63.INTRO_BEATS), "jews-63-play": (N63, N63.PLAY), "jews-63-quick": (N63, N63.QUICK),
         "jews-37-in": (N37, N37.INTRO_BEATS), "jews-37-play": (N37, N37.PLAY), "jews-37-quick": (N37, N37.QUICK),
         "jews-70-in": (N70, N70.INTRO_BEATS), "jews-70-play": (N70, N70.PLAY), "jews-70-quick": (N70, N70.QUICK),
         "jews-135-in": (N135, N135.INTRO_BEATS), "jews-135-play": (N135, N135.PLAY), "jews-135-quick": (N135, N135.QUICK),
         "jews-200-in": (N200, N200.INTRO_BEATS), "jews-200-play": (N200, N200.PLAY), "jews-200-quick": (N200, N200.QUICK),
         "jews-638-in": (N638, N638.INTRO_BEATS), "jews-638-play": (N638, N638.PLAY), "jews-638-quick": (N638, N638.QUICK),
         "jews-1099-in": (N1099, N1099.INTRO_BEATS), "jews-1099-play": (N1099, N1099.PLAY), "jews-1099-quick": (N1099, N1099.QUICK),
         "jews-1517-in": (N1517, N1517.INTRO_BEATS), "jews-1517-play": (N1517, N1517.PLAY), "jews-1517-quick": (N1517, N1517.QUICK),
         "jews-1665-in": (N1665, N1665.INTRO_BEATS), "jews-1665-play": (N1665, N1665.PLAY), "jews-1665-quick": (N1665, N1665.QUICK),
         "jews-1882-in": (N1882, N1882.INTRO_BEATS), "jews-1882-play": (N1882, N1882.PLAY), "jews-1882-quick": (N1882, N1882.QUICK),
         "jews-1917-in": (N1917, N1917.INTRO_BEATS), "jews-1917-play": (N1917, N1917.PLAY), "jews-1917-quick": (N1917, N1917.QUICK),
         "jews-1939-in": (N1939, N1939.INTRO_BEATS), "jews-1939-play": (N1939, N1939.PLAY), "jews-1939-quick": (N1939, N1939.QUICK),
         "jews-1948-in": (N1948, N1948.INTRO_BEATS), "jews-1948-play": (N1948, N1948.PLAY), "jews-1948-quick": (N1948, N1948.QUICK),
         "jews-1950-in": (N1950, N1950.INTRO_BEATS), "jews-1950-play": (N1950, N1950.PLAY), "jews-1950-quick": (N1950, N1950.QUICK),
         "jews-1967-in": (N1967, N1967.INTRO_BEATS), "jews-1967-play": (N1967, N1967.PLAY), "jews-1967-quick": (N1967, N1967.QUICK),
         "jews-1973-in": (N1973, N1973.INTRO_BEATS), "jews-1973-play": (N1973, N1973.PLAY), "jews-1973-quick": (N1973, N1973.QUICK),
         "jews-1982-in": (N1982, N1982.INTRO_BEATS), "jews-1982-play": (N1982, N1982.PLAY), "jews-1982-quick": (N1982, N1982.QUICK),
         "jews-2000-in": (N2000, N2000.INTRO_BEATS), "jews-2000-play": (N2000, N2000.PLAY), "jews-2000-quick": (N2000, N2000.QUICK),
         "jews-2023-in": (N2023, N2023.INTRO_BEATS), "jews-2023-play": (N2023, N2023.PLAY), "jews-2023-quick": (N2023, N2023.QUICK),
         "persians-2700-in": (P2700, P2700.INTRO_BEATS), "persians-2700-play": (P2700, P2700.PLAY), "persians-2700-quick": (P2700, P2700.QUICK),
         "persians-1000-in": (P1000, P1000.INTRO_BEATS), "persians-1000-play": (P1000, P1000.PLAY), "persians-1000-quick": (P1000, P1000.QUICK),
         "persians-550-in": (P550, P550.INTRO_BEATS), "persians-550-play": (P550, P550.PLAY), "persians-550-quick": (P550, P550.QUICK),
         "site-intro": (NIP, NIP.SITE_INTRO_BEATS),
         "jews-prelude": (NIP, NIP.JEWS_PRELUDE_BEATS),
         "persians-prelude": (NIP, NIP.PERSIANS_PRELUDE_BEATS),
         **{f"jews-{y}-recap": (R, R.RECAPS[y]) for y in (1150, 1000, 930, 722, 701, 586, 538, 167, 63, 37, 70, 135, 200, 638, 1099, 1517, 1665, 1882, 1917, 1939, 1948, 1950, 1967, 1973, 1982, 2000, 2023)}}
def sha(t): return hashlib.sha1(t.encode()).hexdigest()[:12]
def ms(fp):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",fp], capture_output=True, text=True, check=True)
    return round(float(r.stdout) * 1000)
def tts(text, prev_ids, next_text):
    body = {"text": text, "model_id": MODEL, "voice_settings": SETTINGS, "previous_request_ids": prev_ids[-3:]}
    if next_text: body["next_text"] = next_text
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format={FMT}",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json", "Accept": "audio/mpeg"})
    for n in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: return r.read(), r.headers.get("request-id")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and n < 3: time.sleep(5 * (n + 1)); continue
            raise SystemExit(f"ElevenLabs error {e.code}: {e.read()[:300]!r}")
def file_of(reel, i): return f"{OUT}/{reel}-{i+1:02d}.mp3"
if __name__ == "__main__":
    if not os.environ.get("ELEVENLABS_API_KEY"): raise SystemExit("set ELEVENLABS_API_KEY")
    idx = json.load(open(IDX)) if os.path.exists(IDX) else {}
    rid = {}  # request ids of this run, for stitching (not stored)
    chars = 0
    for reel, (M, beats) in REELS.items():
        ids = []
        for i, b in enumerate(beats):
            fp, t = file_of(reel, i), M.speech(b)
            if idx.get(fp, {}).get("sha") == sha(t) and os.path.exists(fp): ids = []; continue
            nxt = M.speech(beats[i+1]) if i + 1 < len(beats) else None
            audio, r = tts(t, ids, nxt); chars += len(t)
            open(fp, "wb").write(audio); ids.append(r)
            idx[fp] = {"ms": ms(fp), "sha": sha(t)}
            print(fp, idx[fp]["ms"], "ms", flush=True)
            json.dump(idx, open(IDX, "w"), indent=0, sort_keys=True)
    print("characters sent", chars)
