"""Batch 12: titles, tags, descriptions (meta.json), upload sheet and the scripts doc, titles and tags live here."""
import json, sys, re, os
sys.path.insert(0, "/home/claude/proj")
import narration_b12_venus as NV, narration_b12_frozen as NF, narration_b12_extras as NX, meta2
MODS = [NV, NF, NX]
VIDEOS = {k: v for M in MODS for k, v in M.VIDEOS.items()}
HT_S, HT_E, HT_B = "#whatif #space #science", "#whatif #earth #science", "#whatif #humanbody #science"
META = {
 "b12_venus": dict(title="What If You Lived in the Clouds of Venus?", hashtags=HT_S,
   hook="The ground on Venus is hot enough to melt lead, but about 55 km up it's roughly room temperature, and the air you breathe would float. With Venus at greatest elongation on 3 January 2027, and a NASA-funded concept study (page dated 18 December 2026) looking at bringing its clouds to Earth, what would it take to live up there? The study is a concept, not an approved mission. Our own estimates are labelled as rough math.",
   tags=["Venus", "clouds of Venus", "living on Venus", "Venus cloud city", "floating city", "HAVOC", "NASA", "NIAC", "Venera 13", "Vega balloons", "phosphine", "life on Venus", "sulfuric acid", "DAVINCI", "Venus 2027", "planets", "space", "what if"]),
 "b12_frozen": dict(title="What If You Were Frozen for 100 Years?", hashtags=HT_B,
   hook="A small frog in Alaska freezes solid every winter, then thaws and hops away. Could you do it for a century? Real science on ice, vitrification (turning to glass), rat and pig kidneys brought back from deep cold, mouse-brain slices that signalled again in 2026, and what we can and can't predict about waking up in 2127. Nobody has ever been frozen and revived: this is a thought experiment, not health advice.",
   tags=["what if you were frozen", "frozen for 100 years", "suspended animation", "cryopreservation", "vitrification", "wood frog", "frozen frog", "nanowarming", "frozen kidney", "mouse brain", "memory", "liquid nitrogen", "waking up in the future", "2127", "human body", "biology", "science", "what if"]),
 "short_b12_venus": dict(title="On Venus, Your Air Could Float a House #shorts", parent="b12_venus", hashtags=HT_S,
   hook="Venus's air is mostly heavy carbon dioxide, so a bubble of ordinary breathable air floats in it like helium does here. At 56 km up it's about 20 °C. The catch is the sulfuric acid.",
   tags=["Venus", "clouds of Venus", "floating city", "carbon dioxide", "lifting gas", "Vega balloons", "sulfuric acid", "NASA", "planets", "space facts", "astronomy", "what if", "shorts"]),
 "short_b12_longday": dict(title="What If a Day Lasted Longer Than a Year? #shorts", parent="b12_venus", hashtags=HT_S,
   hook="Venus spins once in 243 Earth days but circles the Sun in 225. Because it spins backwards, the next sunrise comes after about 117. Give Earth that rhythm and, by our rough math, you'd get about 58 days of light, then 58 of dark.",
   tags=["Venus", "day longer than a year", "length of day", "solar day", "retrograde rotation", "Earth's rotation", "sunrise", "sunset", "climate model", "astronomy", "space facts", "what if", "shorts"]),
 "short_b12_frozen": dict(title="Frozen Today, Awake in 2127? #shorts", parent="b12_frozen", hashtags=HT_B,
   hook="Ice would crush your cells, so you'd have to turn to glass instead. It has worked for rat kidneys (2023) and mouse-brain slices (2026), but never for a person.",
   tags=["frozen for 100 years", "vitrification", "cryopreservation", "suspended animation", "frozen kidney", "mouse brain", "ice crystals", "human body", "future", "2127", "science", "what if", "shorts"]),
 "short_b12_hibernate": dict(title="What If You Could Hibernate All Winter? #shorts", parent="b12_frozen", hashtags=HT_B,
   hook="Black bears go 5 to 7 months without food, water or toilet breaks, at about 14 heartbeats a minute. Arctic ground squirrels cool below freezing without turning to ice. NASA has helped fund that research. No human can hibernate yet.",
   tags=["hibernation", "bear hibernation", "black bear", "arctic ground squirrel", "torpor", "human hibernation", "supercooling", "NASA", "Mars", "winter", "human body", "science", "what if", "shorts"]),
 "short_b12_titan": dict(title="What If You Could Fly on Titan? #shorts", parent="b12_venus", hashtags=HT_S,
   hook="Saturn's biggest moon has air about four times denser than ours and a seventh of our gravity, so a person with strapped-on wings could flap and fly. In December 2026, astronomers also reported methanimine in its haze: a molecule that can lead to an amino acid, but not evidence of life. The falling speeds are our rough math.",
   tags=["Titan", "Saturn", "Saturn moon", "fly on Titan", "Dragonfly NASA", "methanimine", "methane lakes", "ALMA", "human flight", "moons", "space facts", "astronomy", "what if", "shorts"]),
 "short_b12_rocket": dict(title="What If Rockets Flew Like Airplanes? #shorts", parent="b12_venus", hashtags=HT_S,
   hook="On 21 and 22 December 2026, a launch tower in Texas caught both halves of SpaceX's Starship on the same flight, which the company calls the first full recovery of an orbital rocket. Neither half has flown again yet. So what if that became normal? Independent video, not affiliated with SpaceX. The 45-minute figure is our rough math.",
   tags=["Starship", "SpaceX", "reusable rocket", "booster catch", "Starship catch", "Flight 16", "rocket", "spaceflight", "space news", "orbit", "space travel", "what if", "shorts"]),
 "short_b12_heart": dict(title="What If Your Heart Could Regrow Itself? #shorts", parent="b12_frozen", hashtags=HT_B,
   hook="A zebrafish can regrow about a fifth of its heart's main chamber in weeks. Your heart muscle renews only about 1% a year. A study from Spain (CNIC, 27 November 2026) suggests the beating itself holds the cells back. It's early lab work, not a treatment, and this isn't health advice.",
   tags=["heart", "heart regeneration", "zebrafish", "heart muscle cells", "cardiomyocytes", "CNIC", "sarcomere", "human body", "biology", "science news", "anatomy", "what if", "shorts"]),
 "short_b12_ants": dict(title="What If Every Ant Disappeared? #shorts", parent="b12_frozen", hashtags=HT_E, end_line="More what-ifs about our planet on the channel.",
   hook="There are about 20 quadrillion ants on Earth, roughly 2.5 million for every person. They carry seeds, help crops, air out the soil and feed other animals. So what happens if they all vanish? Nobody really knows, but here's what would change first.",
   tags=["ants", "what if ants disappeared", "20 quadrillion ants", "insects", "ecosystem", "seed dispersal", "soil", "aphids", "farming", "nature", "Earth", "biology", "what if", "shorts"]),
}
REPO = "/home/claude/yt-whatif"
OUT = "/home/claude/out/b12"
DATE = "2026-12-27"
ORDER = ["b12_venus", "b12_frozen", "short_b12_venus", "short_b12_longday", "short_b12_frozen", "short_b12_hibernate",
         "short_b12_titan", "short_b12_rocket", "short_b12_heart", "short_b12_ants"]
CLAIMS = ["_b12_venus_claims.md", "_b12_frozen_claims.md", "_b12_extras_claims.md"]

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
    C = claims(); L = [f"# Scripts — Batch 12 ({DATE})", "",
         "Two long-forms (living in the clouds of Venus, hooked to its greatest elongation on 3 Jan 2027 and a NASA-funded cloud-sample study, page dated 18 Dec 2026; being frozen for 100 years, from the owner's backlog), each with a teaser and a standalone Short (a day longer than a year; hibernation), plus four extra Shorts: flying on Titan (methanimine, Dec 2026), rockets like airplanes (Starship Flight 16, 21-22 Dec 2026), a heart that regrows (CNIC, 27 Nov 2026) and every ant disappearing (owner's backlog). 10 scripts.",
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
    L = [f"UPLOAD SHEET — Batch 12, {DATE}", "Privacy: Unlisted (switch to Public after processing). Category: Science & Technology. Not made for kids.",
         "Altered/synthetic content: No (animated, AI narrator disclosed in description).", ""]
    for i, n in enumerate(ORDER, 1):
        L += ["=" * 70, f"{i}. {META[n]['title']}", f"File: {n}.mp4   Type: {'Short' if n.startswith('short') else 'Long-form'}",
              f"Thumbnail: {'thumbnail_' + n.split('_')[1] + '.png' if not n.startswith('short') else '-'}   Captions: {n}.srt",
              "Tags: " + ", ".join(META[n]["tags"]), "", "Description:", description(n), ""]
    return "\n".join(L)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k in ORDER: assert len(META[k]["title"]) <= (60 if not k.startswith("short") else 100), k
    open(f"{REPO}/scripts/{DATE}-batch-12.md", "w").write(script_doc())
    json.dump({k: dict(title=META[k]["title"], description=description(k), tags=META[k]["tags"],
                       **({"related": [META[k]["parent"]]} if META[k].get("parent") else {})) for k in ORDER},
              open(f"{OUT}/meta.json", "w"), indent=1, ensure_ascii=False)
    open(f"{OUT}/upload_sheet_batch12.txt", "w").write(upload_sheet())
    for k in ORDER: print(k, len(description(k).encode()), len(sources(k)), sum(len(t) for t in META[k]["tags"]))
