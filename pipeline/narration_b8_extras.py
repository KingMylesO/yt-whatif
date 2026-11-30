"""Batch 08 extra standalone Shorts (worker C). Scene prefix ex8_ = scenes_b8_extras.py.

  short_b8_galaxy  : JWST's LAP1-B, the most chemically primitive star-forming galaxy yet (Nakajima et al., Nature, May 2026;
                     back in the news via ScienceDaily 26-27 Nov 2026) -> parent b8_meteor
  short_b8_water   : Earth may have made its own water ("dry pebble rain", Garai, Sharp & Olson, Nature Geoscience 2026;
                     UNM release 28-29 Oct, ScienceDaily 10 Nov, NSF 16 Nov 2026) -> parent b8_meteor
  short_b8_breath  : human metabolism ~2 billion t CO2 a year (Gonzalez et al., Lancet Planetary Health, online 26 Oct 2026;
                     University of Bath release 28 Oct 2026) -> parent b8_lungs
  short_b8_octopus : blue copper blood like an octopus (owner's backlog) -> parent b8_lungs
TTS spellings map back to captions through TTS_MAP.
"""

# =====================================================================  GALAXY (space, happening now-ish)
G = [
    dict(key="g1", scene="ex8_gal", lines=["What if you could see the very first stars in the universe?"],
         opts=dict(mode="hook", hook="SEE THE VERY FIRST STARS?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="g2", scene="ex8_gal", lines=["Nobody ever has. The first stars were almost pure hydrogen and helium. Heavier elements, like oxygen, came later, cooked inside stars."],
         opts=dict(mode="recipe", badge="THE FIRST STARS")),
    dict(key="g3", scene="ex8_gal", lines=["Now Webb has found the next best thing: a tiny galaxy called Lap one B, seen as it was about thirteen billion years ago."],
         opts=dict(mode="find", badge="JWST · NATURE, 2026"), sfx=[("pop", "L0+0.55")]),
    dict(key="g4", scene="ex8_gal", lines=["A galaxy cluster in front magnifies it about a hundred times. Webb still stared for over thirty hours.",
                                          "Like and subscribe for more space."],
         opts=dict(mode="lens", cta=1, badge="≈100× MAGNIFIED")),
    dict(key="g5", scene="ex8_gal", lines=["Its oxygen level is about two hundred and forty times lower than the Sun's. A record low for a star-forming galaxy."],
         opts=dict(mode="oxygen", badge="1/240 OF THE SUN'S OXYGEN")),
    dict(key="g6", scene="ex8_gal", lines=["It's also rich in carbon, matching predictions for what the first stars left behind."],
         opts=dict(mode="carbon", badge="EXTRA CARBON")),
    dict(key="g7", scene="ex8_gal", lines=["Still unknown: nobody has seen a first star directly. Not yet."],
         opts=dict(mode="unknown", badge="STILL UNKNOWN")),
    dict(key="g8", scene="ex8_end", lines=["Now, what if a meteor storm hit tonight? Full story on the channel."], hold=1.4,
         opts=dict(top="A METEOR STORM TONIGHT?", look="gal")),
]

# =====================================================================  WATER (Earth, happening now)
Wt = [
    dict(key="w1", scene="ex8_water", lines=["What if Earth never got its water? Maybe it made its own."],
         opts=dict(mode="hook", hook="EARTH NEVER GOT ITS WATER?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="w2", scene="ex8_water", lines=["The usual story says water arrived from space, on icy comets and water-rich asteroids."],
         opts=dict(mode="delivery", badge="THE USUAL STORY")),
    dict(key="w3", scene="ex8_water", lines=["A new study tested another idea. Scientists at the University of New Mexico heated rock to twelve to fourteen hundred degrees Celsius, in hydrogen gas."],
         opts=dict(mode="lab", badge="NATURE GEOSCIENCE, 2026"), sfx=[("fire", "L0+0.6")]),
    dict(key="w4", scene="ex8_water", lines=["Within minutes, iron oxide in the rock reacted with the hydrogen and made water. With helium instead, nothing happened.",
                                            "Like and subscribe for more Earth science."],
         opts=dict(mode="react", cta=1, badge="WATER IN MINUTES")),
    dict(key="w5", scene="ex8_water", lines=["In their picture, baby Earth had a hot, hydrogen-rich atmosphere, and rocky pebbles raining through it made water on the way down."],
         opts=dict(mode="rain", badge="'PEBBLE RAIN'")),
    dict(key="w6", scene="ex8_water", lines=["Scaled up, the team suggests hundreds of oceans' worth. But that's an extrapolation. How much stayed is unknown, and comets may still have helped."],
         opts=dict(mode="oceans", badge="AN ESTIMATE")),
    dict(key="w7", scene="ex8_end", lines=["Now, what if a meteor storm hit tonight? Full story on the channel."], hold=1.4,
         opts=dict(top="A METEOR STORM TONIGHT?", look="water")),
]

# =====================================================================  BREATH (body, happening now)
Br = [
    dict(key="b1", scene="ex8_breath", lines=["What if you could see every breath you exhale?"],
         opts=dict(mode="hook", hook="WHAT IF YOU COULD SEE EVERY BREATH?"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="b2", scene="ex8_breath", lines=["Each one carries carbon dioxide, made as your cells burn the food you eat."],
         opts=dict(mode="cells", badge="FOOD → ENERGY + CO₂")),
    dict(key="b3", scene="ex8_breath", lines=["Last month, a University of Bath study added up all of humanity's breath. In twenty fifteen, it came to about two billion tonnes of carbon dioxide."],
         opts=dict(mode="total", badge="UNIVERSITY OF BATH, OCT 2026"), sfx=[("pop", "L0+0.75")]),
    dict(key="b4", scene="ex8_breath", lines=["That's up seventy-four percent since nineteen eighty-five, mostly because there are more of us.",
                                             "Like and subscribe for more body science."],
         opts=dict(mode="rise", cta=1, badge="+74% SINCE 1985")),
    dict(key="b5", scene="ex8_breath", lines=["Averaged out, that's roughly three quarters of a kilo per person, every day. That's our rough math."],
         opts=dict(mode="person", badge="≈0.75 KG A DAY (OUR MATH)")),
    dict(key="b6", scene="ex8_breath", lines=["So is breathing heating the planet? The authors say no. That carbon came from food, and plants pulled it out of the air only recently."],
         opts=dict(mode="cycle", badge="THE FAST CARBON CYCLE")),
    dict(key="b7", scene="ex8_breath", lines=["Fossil fuels release carbon that was locked underground for millions of years. Your breath mostly puts back carbon that plants took out."],
         opts=dict(mode="fossil", badge="NOT LIKE FOSSIL FUELS")),
    dict(key="b8", scene="ex8_end", lines=["Now, what if you had a bird's lungs? Full story on the channel."], hold=1.4,
         opts=dict(top="WHAT IF YOU HAD A BIRD'S LUNGS?", look="breath")),
]

# =====================================================================  OCTOPUS (body, owner's backlog)
Oc = [
    dict(key="o1", scene="ex8_octo", lines=["What if you had blue blood, like an octopus?"],
         opts=dict(mode="hook", hook="WHAT IF YOU HAD BLUE BLOOD?"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="o2", scene="ex8_octo", lines=["Your blood is never blue, even in your veins. Hemoglobin, built around iron, keeps it red."],
         opts=dict(mode="red", badge="IRON = RED")),
    dict(key="o3", scene="ex8_octo", lines=["An octopus uses hee-mo-sigh-uh-nin instead. It's built around copper, and it turns blue when it grabs oxygen. Without oxygen, it's almost clear."],
         opts=dict(mode="copper", badge="COPPER = BLUE")),
    dict(key="o4", scene="ex8_octo", lines=["It floats free in the blood, not packed inside cells like yours. And octopuses pump it with three hearts.",
                                           "Like and subscribe for more body science."],
         opts=dict(mode="free", cta=1, badge="THREE HEARTS")),
    dict(key="o5", scene="ex8_octo", lines=["Two push blood through the gills. The third pumps it round the body, and it stops when the octopus swims."],
         opts=dict(mode="hearts", badge="2 GILL HEARTS + 1")),
    dict(key="o6", scene="ex8_octo", lines=["In freezing water, one Antarctic octopus carries about forty percent more of it than its warm-water cousins."],
         opts=dict(mode="antarctic", badge="ANTARCTIC OCTOPUS, 2015")),
    dict(key="o7", scene="ex8_octo", lines=["In your warm body, it would probably carry less oxygen, so you'd need more of it. That's our best guess."],
         opts=dict(mode="you", badge="OUR BEST GUESS")),
    dict(key="o8", scene="ex8_end", lines=["Now, what if you had a bird's lungs? Full story on the channel."], hold=1.4,
         opts=dict(top="WHAT IF YOU HAD A BIRD'S LUNGS?", look="octo")),
]

# =====================================================================  HOT DAY (Earth, happening now: 20 Nov 2026)
Hd = [
    dict(key="h1", scene="ex8_hot", lines=["Earth just had its strangest hot streak on record."],
         opts=dict(mode="hook", hook="EARTH'S STRANGEST HOT STREAK"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="h2", scene="ex8_hot", lines=["In late November, early Copernicus data showed the whole planet more than two degrees Celsius above pre-industrial levels, for days in a row."],
         opts=dict(mode="day", badge="COPERNICUS · LATE NOV 2026")),
    dict(key="h3", scene="ex8_hot", lines=["That's never happened before. One of those days set a new daily record."],
         opts=dict(mode="record", badge="DATA SINCE 1940"), sfx=[("pop", "L0+0.6")]),
    dict(key="h4", scene="ex8_hot", lines=["Part of the reason is El Neen-yo. A stretch of the Pacific turns unusually warm, and releases heat the ocean had stored.",
                                          "Like and subscribe for more Earth science."],
         opts=dict(mode="nino", cta=1, badge="EL NIÑO")),
    dict(key="h5", scene="ex8_hot", lines=["That adds to a climate already warmed by human activity."],
         opts=dict(mode="stack", badge="PLUS LONG-TERM WARMING")),
    dict(key="h6", scene="ex8_hot", lines=["But a few hot days don't break the Paris two-degree goal. That's about the long-term average, which is around one point four degrees."],
         opts=dict(mode="paris", badge="DAYS ≠ THE PARIS LIMIT")),
    dict(key="h7", scene="ex8_hot", lines=["So what if two degrees became the average? The I-P-C-C projects over ninety-nine percent of coral reefs lost, and ice-free Arctic summers at least once a decade."],
         opts=dict(mode="whatif", badge="IPCC: AT 2 °C")),
    dict(key="h8", scene="ex8_end", lines=["Full story on the channel."], hold=1.6,
         opts=dict(top="MORE WHAT-IFS ABOUT OUR PLANET", look="hot")),
]

VIDEOS = {"short_b8_galaxy": G, "short_b8_water": Wt, "short_b8_breath": Br, "short_b8_octopus": Oc, "short_b8_hotday": Hd}
MUSIC = {"short_b8_galaxy": "firstlight_s", "short_b8_water": "pebble_s", "short_b8_breath": "breath_s", "short_b8_octopus": "cephalo_s", "short_b8_hotday": "heatday_s"}
TTS_MAP = {
    "Lap one B": "LAP1-B",
    "hee-mo-sigh-uh-nin": "hemocyanin",
    "thirteen billion years": "13 billion years",
    "about a hundred times": "about 100 times",
    "over thirty hours": "over 30 hours",
    "two hundred and forty times": "240 times",
    "twelve to fourteen hundred degrees Celsius": "1,200 to 1,400 degrees Celsius",
    "In twenty fifteen": "In 2015",
    "two billion tonnes": "2 billion tonnes",
    "seventy-four percent since nineteen eighty-five": "74 percent since 1985",
    "about forty percent more": "about 40 percent more",
    "El Neen-yo": "El Niño",
    "I-P-C-C": "IPCC",
    "around one point four degrees": "around 1.4 degrees",
    "over ninety-nine percent": "over 99 percent",
}

META = {
    "short_b8_galaxy": dict(
        title="What If You Could See the Very First Stars? #shorts",
        hook=("Using the James Webb Space Telescope, astronomers found LAP1-B, a tiny galaxy seen about 13 billion years ago with about "
              "1/240 of the Sun's oxygen: the most chemically primitive star-forming galaxy identified so far (Nakajima et al., Nature, "
              "May 2026; back in the news this week). Its extra carbon matches predictions for the first stars' leftovers, but no "
              "first-generation star has been seen directly yet."),
        tags=["James Webb Space Telescope", "JWST", "first stars", "Population III", "LAP1-B", "early universe", "galaxy",
              "gravitational lensing", "astronomy", "space news", "shorts"],
        hashtags="#shorts #space #jwst", parent="b8_meteor"),
    "short_b8_water": dict(
        title="What If Earth Made Its Own Water? #shorts",
        hook=("Where did Earth's water come from? A 2026 study in Nature Geoscience (Garai, Sharp & Olson, University of New Mexico) "
              "heated rock to 1,200–1,400 °C in hydrogen and made water in minutes. The team suggests a 'pebble rain' through baby "
              "Earth's hydrogen atmosphere may have made much of our water itself. The 'hundreds of oceans' figure is an extrapolation."),
        tags=["Earth's water", "origin of water", "early Earth", "pebble rain", "hydrogen", "iron oxide", "Nature Geoscience",
              "comets", "asteroids", "planetary science", "Earth science", "shorts"],
        hashtags="#shorts #science #earth", parent="b8_meteor"),
    "short_b8_breath": dict(
        title="What If You Could See Every Breath You Exhale? #shorts",
        hook=("A University of Bath study in The Lancet Planetary Health (October 2026) estimates human metabolism released about "
              "2 billion tonnes of CO₂ in 2015, up 74% since 1985, mostly from population growth. The authors stress this is not "
              "like fossil-fuel emissions: the carbon comes from food, part of the fast carbon cycle."),
        tags=["carbon dioxide", "breathing", "human metabolism", "exhale", "carbon cycle", "University of Bath",
              "Lancet Planetary Health", "human body", "science news", "shorts"],
        hashtags="#shorts #science #humanbody", parent="b8_lungs"),
    "short_b8_octopus": dict(
        title="What If You Had Blue Blood Like an Octopus? #shorts",
        hook=("Octopus blood carries oxygen with hemocyanin, a copper protein that turns blue with oxygen, pumped by three hearts. "
              "One Antarctic octopus carries about 40% more of it than warm-water relatives. What would copper blood mean for you?"),
        tags=["octopus", "blue blood", "hemocyanin", "hemoglobin", "three hearts", "copper", "Antarctic octopus",
              "marine biology", "human body", "what if", "shorts"],
        hashtags="#shorts #science #ocean", parent="b8_lungs"),
    "short_b8_hotday": dict(
        title="Earth Just Had Its Strangest Hot Streak #shorts",
        hook=("In late November 2026, preliminary Copernicus (ERA5) data showed the global average temperature more than 2 °C above "
              "pre-industrial (1850–1900) for several days in a row, the first such run in records back to 1940, with a new daily record, "
              "as a very strong El Niño peaks. "
              "A few hot days are not the same as breaching the Paris 2 °C goal, which refers to long-term warming (about 1.4 °C now). "
              "So what if 2 °C became the average?"),
        tags=["hot streak", "global temperature", "record heat", "Copernicus", "ERA5", "El Niño", "2 degrees",
              "Paris Agreement", "climate science", "IPCC", "coral reefs", "Arctic sea ice", "Earth science", "shorts"],
        hashtags="#shorts #science #earth", parent="b8_meteor", end_line="More what-ifs about our planet on the channel."),
}
