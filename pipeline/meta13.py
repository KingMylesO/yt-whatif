"""Batch 13: titles, tags, descriptions (meta.json), upload sheet and the scripts doc. Titles and tags live here."""
import json, sys, re, os
sys.path.insert(0, "/home/claude/proj")
import narration_b13_galaxy as NG, narration_b13_nospin as NN, narration_b13_extras as NX, meta2
MODS = [NG, NN, NX]
VIDEOS = {k: v for M in MODS for k, v in M.VIDEOS.items()}
HT_S, HT_E, HT_B = "#whatif #space #science", "#whatif #earth #science", "#whatif #humanbody #science"
META = {
 "b13_galaxy": dict(title="What If Another Galaxy Hit the Milky Way?", hashtags=HT_S,
   hook="Andromeda is heading our way at about 400,000 km/h, and a 2025 study puts the odds of a merger at about 50/50 in the next 10 billion years. Take a front-row seat for a crash where almost nothing touches. Then meet the twist: in December 2026, astronomers published a new look at the last time it happened, about 11 billion years ago, and some of those stars are still above you. The animation is a toy simulation. Our own estimates are labelled as rough math.",
   tags=["Milky Way", "Andromeda", "galaxy collision", "Andromeda collision", "Milkomeda", "Gaia Sausage Enceladus", "Omega Centauri", "Large Magellanic Cloud", "black hole merger", "Chandra", "Gaia", "galaxies", "astronomy", "space", "space documentary", "what if"]),
 "b13_nospin": dict(title="What If Earth Stopped Spinning?", hashtags=HT_E,
   hook="You're racing east right now, at up to 1,670 km/h. Stop the planet suddenly and it's a mess. Stop it gently and the oceans run to the poles, leaving one giant continent around the equator. And the twist: something really is stealing Earth's spin. It's a thought experiment. Our own estimates are labelled as rough math, and the ocean maps are illustrations after Esri's model.",
   tags=["what if earth stopped spinning", "Earth's rotation", "Earth stops", "Coriolis effect", "oceans", "supercontinent", "length of day", "leap second", "Moon tides", "tidal locking", "magnetic field", "Earth", "geography", "physics", "science", "what if"]),
 "short_b13_galaxy": dict(title="Two Galaxies Collide. Almost No Stars Touch. #shorts", parent="b13_galaxy", hashtags=HT_S,
   hook="When two galaxies collide, their stars slip past each other and the gas does the crashing. It could happen to us, and it has happened before. The marble distance is our rough math.",
   tags=["galaxy collision", "Andromeda", "Milky Way", "Milkomeda", "galaxies", "stars", "space facts", "astronomy", "NASA", "space", "what if", "shorts"]),
 "short_b13_nebula": dict(title="What If Earth Were Inside a Nebula? #shorts", parent="b13_galaxy", hashtags=HT_S,
   hook="You'd expect a sky full of colour, but you'd mostly get a pale haze. And the strange part: you're already inside a very thin cloud.",
   tags=["nebula", "inside a nebula", "Local Interstellar Cloud", "heliosphere", "dark nebula", "night sky", "Orion Nebula", "space facts", "astronomy", "space", "what if", "shorts"]),
 "short_b13_nospin": dict(title="If Earth Stopped Spinning, the Oceans Would Leave #shorts", parent="b13_nospin", hashtags=HT_E,
   hook="Earth's spin holds up a bulge of ocean about 8 km high. Take the spin away, and the map of the world changes completely. The maps are illustrations after Esri's model.",
   tags=["earth stopped spinning", "oceans", "Earth's rotation", "one continent", "supercontinent", "geography", "world map", "sea level", "Earth", "science facts", "what if", "shorts"]),
 "short_b13_backwards": dict(title="What If Earth Spun Backwards? #shorts", parent="b13_nospin", hashtags=HT_E,
   hook="In 2018, scientists ran Earth backwards in a climate model. The Sahara turned green, and the biggest deserts moved to South America. It's one model, not a forecast.",
   tags=["earth spun backwards", "retrograde Earth", "green Sahara", "climate model", "deserts", "Earth's rotation", "AMOC", "sunrise in the west", "geography", "Earth", "science", "what if", "shorts"]),
 "short_b13_solarwind": dict(title="What If You Could See the Solar Wind? #shorts", parent="b13_galaxy", hashtags=HT_S,
   hook="In December 2026, NASA's PUNCH mission shared the first 3D images of the solar wind, the stream of particles that never stops blowing off the Sun. The visuals here are our illustration, not PUNCH data, and the four-day trip is our rough math.",
   tags=["solar wind", "PUNCH mission", "NASA", "Sun", "solar storm", "coronal mass ejection", "aurora", "space weather", "space news", "astronomy", "space facts", "what if", "shorts"]),
 "short_b13_memory": dict(title="What If You Never Forgot Anything? #shorts", parent="b13_galaxy", hashtags=HT_B,
   hook="A few people can recall almost every day of their lives, and the first one studied called it exhausting. In December 2026, scientists reported on brain cells that seem to help choose which pictures we keep. An explainer, not health advice. The calendar date is an invented example.",
   tags=["memory", "never forget", "hyperthymesia", "HSAM", "superior autobiographical memory", "amygdala", "neuroscience", "brain", "false memories", "human body", "psychology", "science news", "what if", "shorts"]),
 "short_b13_wood": dict(title="What If Your Windows Grew on Trees? #shorts", parent="b13_nospin", hashtags="#whatif #technology #science",
   hook="A Swedish team has turned wood into a clear, bendy film that, weight for weight, is about as strong as aluminium when pulled. It's still a thin film in a lab, and the windows are our what-if.",
   tags=["transparent wood", "see-through wood", "materials science", "Sweden", "Linköping University", "KTH", "lignin", "cellulose", "plastic alternative", "invention", "technology", "science news", "what if", "shorts"]),
 "short_b13_ocean": dict(title="What If Earth Had Twice as Much Ocean? #shorts", parent="b13_nospin", hashtags=HT_E,
   hook="Double the water in the sea and, by our rough math, it rises about 2.8 km and drowns about 94% of today's land. The flooded maps use real NOAA elevation data (ice sheets counted as land). And early Earth may really have had up to twice today's ocean.",
   tags=["sea level rise", "ocean", "flooded earth", "water world", "Quito", "Tibet", "world map", "Mariana Trench", "early Earth", "geography", "Earth", "what if", "shorts"]),
}
REPO = "/home/claude/yt-whatif"
OUT = "/home/claude/out/b13"
DATE = "2026-12-28"
ORDER = ["b13_galaxy", "b13_nospin", "short_b13_galaxy", "short_b13_nebula", "short_b13_nospin", "short_b13_backwards",
         "short_b13_solarwind", "short_b13_memory", "short_b13_wood", "short_b13_ocean"]
CLAIMS = ["_b13_galaxy_claims.md", "_b13_nospin_claims.md", "_b13_extras_claims.md"]

def claims():
    out, cur = {}, None
    for fn in CLAIMS:
        for ln in open(f"{REPO}/scripts/{fn}"):
            if ln.startswith("@@"): cur = ln[2:].strip(); out[cur] = []; continue
            if cur: out[cur].append(ln.rstrip("\n"))
    return {k: "\n".join(v).strip() for k, v in out.items()}

def sources(name):
    C = claims(); urls = re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", C.get(name, ""))
    seen, res = set(), []
    for t, u in urls:
        if u not in seen: seen.add(u); res.append(f"- {t}: {u}")
    return res

def description(name):
    m = META[name]; parts = [m["hook"], ""]
    if not name.startswith("short"):
        ch, _ = meta2.chapters(name); parts += ["⏱️ Chapters", ch, ""]
    else:
        parts += [m.get("end_line") or f"Full story: \"{META[m['parent']]['title']}\" on the channel.", ""]
    src = sources(name)
    tail = ["", "Narration uses an AI voice. Animation and music are original.", "",
            m["hashtags"] + (" #shorts" if name.startswith("short") and "#shorts" not in m["hashtags"] else "")]
    while True:
        d = "\n".join(parts + ["📚 Sources"] + src + tail)
        if (len(d) <= 4800 and len(d.encode()) <= 4900) or len(src) <= 3: return d.replace("<", "‹").replace(">", "›")
        src = src[:-1]

def script_doc():
    C = claims(); L = [f"# Scripts — Batch 13 ({DATE})", "",
         "Two long-forms (another galaxy hitting the Milky Way, hooked to a galaxy-merger study of 16 Dec 2026 and Chandra's record-close black hole pair; Earth stopping its spin, from the owner's backlog), each with a teaser and a standalone Short (Earth inside a nebula; Earth spinning backwards), plus four extra Shorts: seeing the solar wind (NASA PUNCH, 9 Dec 2026), never forgetting anything (Nature Neuroscience, Dec 2026), see-through wood (Nov-Dec 2026) and twice as much ocean (owner's backlog). 10 scripts.",
         "Narration text below is what the voice reads (TTS spellings mapped back for readability). Fact-checked; claim → source table under each script. The like-and-subscribe line is marked ★.", ""]
    for name in ORDER:
        words = sum(len(l.split()) for sc in VIDEOS[name] for l in sc["lines"])
        try: dur = json.load(open(f"/home/claude/proj/build/{name}/timeline.json"))["total"]
        except Exception: dur = 0
        L += [f"## {META[name]['title']}", f"`{name}` · {words} words (incl. like/subscribe line) · {int(dur // 60)}:{int(dur % 60):02d}", ""]
        for sc in VIDEOS[name]:
            o = sc.get("opts", {})
            if not sc["lines"]:
                txt = " ".join(str(o[k]) for k in ("text", "l1", "l2") if k in o)
                if txt: L += [f"**[CARD: {txt}]**", ""]
                continue
            lines = [meta2.tts_to_text(x) for x in sc["lines"]]
            if "cta" in o: lines[o["cta"]] = "★ " + lines[o["cta"]]
            L += [f"*[{sc['key']} · scene {sc['scene']}]*"] + lines + [""]
        L += ["**Claim → source**", "", C.get(name, ""), "", "---", ""]
    return "\n".join(L)

def upload_sheet():
    L = [f"UPLOAD SHEET — Batch 13, {DATE}", "Privacy: Unlisted (switch to Public after processing). Category: Science & Technology. Not made for kids.",
         "Altered/synthetic content: No (animated, AI narrator disclosed in description).", ""]
    for i, n in enumerate(ORDER, 1):
        L += ["=" * 70, f"{i}. {META[n]['title']}", f"File: {n}.mp4   Type: {'Short' if n.startswith('short') else 'Long-form'}",
              f"Thumbnail: {'thumbnail_' + n.split('_')[1] + '.png' if not n.startswith('short') else '-'}   Captions: {n}.srt",
              "Tags: " + ", ".join(META[n]["tags"]), "", "Description:", description(n), ""]
    return "\n".join(L)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k in ORDER: assert len(META[k]["title"]) <= (60 if not k.startswith("short") else 100), k
    open(f"{REPO}/scripts/{DATE}-batch-13.md", "w").write(script_doc())
    json.dump({k: dict(title=META[k]["title"], description=description(k), tags=META[k]["tags"],
                       **({"related": [META[k]["parent"]]} if META[k].get("parent") else {})) for k in ORDER},
              open(f"{OUT}/meta.json", "w"), indent=1, ensure_ascii=False)
    open(f"{OUT}/upload_sheet_batch13.txt", "w").write(upload_sheet())
    for k in ORDER: print(k, len(description(k).encode()), len(sources(k)), sum(len(t) for t in META[k]["tags"]))
