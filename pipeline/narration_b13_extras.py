"""Batch 13 extra standalone Shorts. Scene prefix ex13_ = scenes_b13_extras.py.

  short_b13_solarwind : NASA PUNCH, first 3D polarized-light images of the solar wind (SwRI, 9 Dec 2026).
  short_b13_memory    : Cedars-Sinai single-cell study, Nature Neuroscience, Dec 2026; HSAM false memories (Patihis et al., PNAS 2013).
  short_b13_wood      : transparent self-densified wood, Linkoping/KTH/Lund, Advanced Functional Materials, Nov-Dec 2026.
  short_b13_ocean     : twice the ocean water. Sea-level rise from a 20-arcmin NOAA ETOPO grid (our rough math); Harvard early-ocean study, AGU Advances 2021.
"""
S_ = [
    dict(key="s1", scene="ex13_solar", lines=["What if you could see the wind that blows off the Sun?"],
         opts=dict(mode="hook", hook="SEE THE SUN'S WIND?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="s2", scene="ex13_solar", lines=["It's blowing past Earth right now. Not air. Electric particles, moving at more than one and a half million kilometres an hour."],
         opts=dict(mode="earth", badge="THE SOLAR WIND"), sfx=[("whoosh", "L0+0.35")]),
    dict(key="s3", scene="ex13_solar", lines=["You can't see it, because it's about a thousand times fainter than the Milky Way."],
         opts=dict(mode="faint", badge="WHY YOU CAN'T SEE IT"), sfx=[("pop", "L0+0.55")]),
    dict(key="s4", scene="ex13_solar", lines=["But in December, a NASA mission called PUNCH shared the first three-D views. Four small satellites, working as one giant camera.",
                                              "Like and subscribe for more invisible things."],
         opts=dict(mode="punch", cta=1, badge="NEW · DECEMBER 2026"), sfx=[("chirp", "L0+0.3")]),
    dict(key="s5", scene="ex13_solar", lines=["The mission's lead scientist says it's like a sea urchin. Spikes of wind, shooting out in every direction."],
         opts=dict(mode="urchin", badge="LIKE A SEA URCHIN"), sfx=[("whoosh", "L0+0.5")]),
    dict(key="s6", scene="ex13_solar", lines=["Then come the curls. Those are solar storms, giant clouds thrown off the Sun. When one reaches Earth, it can light up the sky."],
         opts=dict(mode="storm", badge="THE CURLY BITS"), sfx=[("boom", "L0+0.2")]),
    dict(key="s7", scene="ex13_solar", lines=["By our rough math, the wind needs about four days to get here. And it never stops blowing."],
         opts=dict(mode="days", badge="SUN TO EARTH"), sfx=[("pop", "L0+0.4")]),
    dict(key="s8", scene="ex13_end", lines=["Now imagine a whole galaxy arriving instead. Full story on the channel."], hold=1.2,
         opts=dict(top="A WHOLE GALAXY?", look="solar")),
]
M_ = [
    dict(key="m1", scene="ex13_memory", lines=["What if you never forgot anything? Not one day of your life."],
         opts=dict(mode="hook", hook="NEVER FORGET ANYTHING?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="m2", scene="ex13_memory", lines=["A few people come close. Give them a date from twenty years ago, and they can often tell you exactly what they did."],
         opts=dict(mode="date", badge="SUPER MEMORY IS REAL"), sfx=[("pop", "L0+0.55")]),
    dict(key="m3", scene="ex13_memory", lines=["It sounds like a superpower. But the first person studied called it non-stop, uncontrollable, and totally exhausting."],
         opts=dict(mode="tired", badge="THE CATCH"), sfx=[("pop", "L0+0.55"), ("pop", "L0+0.72"), ("pop", "L0+0.88")]),
    dict(key="m4", scene="ex13_memory", lines=["And it isn't a perfect recording. In one study of twenty of these people, false memories fooled them as easily as anyone else.",
                                               "Like and subscribe, before you forget."],
         opts=dict(mode="false", cta=1, badge="NOT A RECORDING"), sfx=[("pop", "L0+0.5")]),
    dict(key="m5", scene="ex13_memory", lines=["Most brains are pickier. In December, scientists reported on brain cells that seem to help choose what stays."],
         opts=dict(mode="gate", badge="NEW · DECEMBER 2026"), sfx=[("chirp", "L0+0.35")]),
    dict(key="m6", scene="ex13_memory", lines=["They listened to single cells in a hundred and twelve patients. When a cell that likes faces fired hard, that face was more likely to stick."],
         opts=dict(mode="cells", badge="LISTENING TO ONE CELL"), sfx=[("pop", "L0+0.6")]),
    dict(key="m7", scene="ex13_memory", lines=["So maybe forgetting isn't a fault. Maybe it's just your brain, being picky."],
         opts=dict(mode="picky", badge="KEEP OR LET GO?")),
    dict(key="m8", scene="ex13_end", lines=["Here's one worth keeping. Another galaxy might hit ours one day. Full story on the channel."], hold=1.2,
         opts=dict(top="REMEMBER THIS ONE", look="memory")),
]
W_ = [
    dict(key="w1", scene="ex13_wood", lines=["What if your windows grew on trees?"],
         opts=dict(mode="hook", hook="WINDOWS FROM TREES?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="w2", scene="ex13_wood", lines=["Zoom in on wood, and it's a bundle of tiny tubes, held together by a natural glue called lignin. Light can't get through."],
         opts=dict(mode="tubes", badge="WOOD, UP CLOSE"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="w3", scene="ex13_wood", lines=["Scientists in Sweden washed that glue out. The wood turned white."],
         opts=dict(mode="wash", badge="STEP 1: LOSE THE GLUE"), sfx=[("pop", "L0+0.7")]),
    dict(key="w4", scene="ex13_wood", lines=["Then they changed the chemistry of what was left, and just let it dry. It pulled itself tight, and turned see-through. No press needed.",
                                             "Like and subscribe for more real magic."],
         opts=dict(mode="dry", cta=1, badge="STEP 2: LET IT DRY"), sfx=[("chirp", "L0+0.68")]),
    dict(key="w5", scene="ex13_wood", lines=["The result bends. And weight for weight, it's about as hard to pull apart as aluminium."],
         opts=dict(mode="strong", badge="NEW · LATE 2026"), sfx=[("pop", "L0+0.6")]),
    dict(key="w6", scene="ex13_wood", lines=["So picture it. Clear packaging that isn't made from oil. Maybe, one day, a window that used to be a tree."],
         opts=dict(mode="picture", badge="WHAT IF IT WORKS?"), sfx=[("pop", "L0+0.35"), ("pop", "L0+0.75")]),
    dict(key="w7", scene="ex13_wood", lines=["Not yet, though. It's a thin film in a lab, and making it still has to get simpler and greener."],
         opts=dict(mode="lab", badge="THE CATCH")),
    dict(key="w8", scene="ex13_end", lines=["Change one rule, and things get strange. Like, what if Earth stopped spinning? Full story on the channel."], hold=1.2,
         opts=dict(top="WHAT IF EARTH STOPPED?", look="wood")),
]
O_ = [
    dict(key="o1", scene="ex13_ocean", lines=["What if Earth had twice as much ocean?"],
         opts=dict(mode="hook", hook="TWICE THE OCEAN?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="o2", scene="ex13_ocean", lines=["Today, the sea is about three point seven kilometres deep, on average. Double the water, and by our rough math, it rises almost three more."],
         opts=dict(mode="column", badge="ADD ONE MORE OCEAN"), sfx=[("whoosh", "L0+0.6")]),
    dict(key="o3", scene="ex13_ocean", lines=["New York, Lagos, London, Tokyo? All under. More than nine tenths of today's land is gone."],
         opts=dict(mode="flood", badge="SEA LEVEL: UP ≈2.8 KM"), sfx=[("boom", "L0+0.45")]),
    dict(key="o4", scene="ex13_ocean", lines=["Quito, in Ecuador, sits about two thousand, eight hundred and fifty metres up. It becomes a beach town.",
                                              "Like and subscribe, while you're still dry."],
         opts=dict(mode="quito", cta=1, badge="QUITO, NEW BEACH TOWN"), sfx=[("pop", "L0+0.75")]),
    dict(key="o5", scene="ex13_ocean", lines=["The rest is islands. Tibet. The high Andes. And the tops of the tallest mountains."],
         opts=dict(mode="islands", badge="WHAT'S LEFT"), sfx=[("pop", "L0+0.35"), ("pop", "L0+0.5")]),
    dict(key="o6", scene="ex13_ocean", lines=["In the deepest trench, the pressure is already over a thousand times what you feel now. Add about another quarter."],
         opts=dict(mode="trench", badge="THE DEEPEST TRENCH"), sfx=[("pop", "L0+0.75")]),
    dict(key="o7", scene="ex13_ocean", lines=["And it may have happened before. Harvard scientists worked out that, over three billion years ago, the ocean could have been up to twice as big."],
         opts=dict(mode="past", badge="A REAL WATER WORLD?")),
    dict(key="o8", scene="ex13_end", lines=["So what if today's oceans just moved? Stop Earth's spin, and they would. Full story on the channel."], hold=1.2,
         opts=dict(top="THE OCEANS CAN MOVE", look="ocean")),
]
VIDEOS = {"short_b13_solarwind": S_, "short_b13_memory": M_, "short_b13_wood": W_, "short_b13_ocean": O_}
CHAPTERS = {}
MUSIC = {"short_b13_solarwind": "ex13_wind_s", "short_b13_memory": "ex13_album_s", "short_b13_wood": "ex13_birch_s", "short_b13_ocean": "ex13_deep_s"}
MUSIC_PRESETS = {
    "ex13_wind_s": dict(chords=[[42, 54, 61, 69], [50, 57, 62, 66], [45, 57, 64, 68], [40, 52, 59, 68]], bar=4.2, step=0.2625, bright=0.9),
    "ex13_album_s": dict(chords=[[46, 58, 62, 69], [43, 55, 62, 65], [51, 58, 62, 67], [41, 53, 60, 63]], bar=4.4, step=0.275, bright=0.8),
    "ex13_birch_s": dict(chords=[[50, 57, 62, 66], [47, 54, 62, 66], [43, 55, 62, 67], [45, 57, 61, 64]], bar=4.0, step=0.25, bright=1.0),
    "ex13_deep_s": dict(chords=[[40, 52, 59, 64], [48, 55, 59, 64], [45, 52, 60, 64], [47, 54, 59, 66]], bar=4.6, step=0.2875, bright=0.75),
}
TTS_MAP = {
    "one and a half million kilometres": "1.5 million kilometres", "about a thousand times": "about 1,000 times", "three-D": "3D",
    "from twenty years ago": "from 20 years ago", "a hundred and twelve patients": "112 patients", "study of twenty of": "study of 20 of",
    "three point seven kilometres": "3.7 kilometres", "two thousand, eight hundred and fifty metres": "2,850 metres",
    "over a thousand times": "over 1,000 times", "over three billion": "over 3 billion",
}
