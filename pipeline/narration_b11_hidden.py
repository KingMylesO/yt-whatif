"""Batch 11 SPACE topic (happening now): What If There's a Hidden Planet Beyond Neptune?
  + teaser Short (6,200 new Rubin objects + the hidden-planet hunt), "What if a rogue planet entered the Solar System?" Short,
  and "What if Earth's orbit were stretched?" Short (perihelion 3 Jan 2027).

News hooks (dated, primary sources in scripts/_b11_hidden_claims.md):
  * 10 Dec 2026: Asteroid Institute (B612 Foundation) THOR search of one month (July 2025) of Rubin Observatory images found ~6,200
    potentially new objects; >5,200 submitted to the MPC, 4,825 confirmed new (Universe Today, 10-11 Dec 2026).
  * 23 Nov 2026: Lykawka, Bernardinelli & Horner, MNRAS (doi 10.1093/mnras/stag2033): simulations favour a ~1-2 Earth-mass planet
    ("Planet X2"), a = 350-500 au, q ~ 200 au, i ~ 1-15 deg. NOT detected; simulations only.
Our own arithmetic is always said/labelled "rough math" (Sun brightness at 200/600 au, light time, orbital period from Kepler's
third law, 1/d^4 fading, faintness vs the naked eye, nightly shift, the stretched-Earth sunlight swing).
Scene prefix hp11_ = scenes_b11_hidden.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9
LY = "Lih-kahv-kah"
LV = "Luh Vair-ee-ay"

def card(key, text, label, scene="hp11_card"):
    return dict(key=key, scene=scene, lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="hp11_hook", lines=[
        "This month, a computer searching one month of telescope pictures found about six thousand two hundred objects in our Solar System that nobody had ever seen.",
        "And a few weeks earlier, a new study suggested something much bigger could be hiding far beyond Neptune. A planet, about twice the mass of Earth.",
        "Nobody has seen it. But some of the most distant objects we know move as if something out there is pulling on them.",
        "So what if it's real? What if there's a hidden planet beyond Neptune?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="hp11_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF THERE'S A HIDDEN", l2="PLANET BEYOND NEPTUNE?")),
    card("c0", "6,200 NEW OBJECTS", "THE NEWS · 10 DEC 2026"),
    dict(key="news", scene="hp11_news", lines=[
        "First, the news.",
        "On December tenth, the Asteroid Institute, part of the nonprofit B612 Foundation, announced that its software had found about six thousand two hundred potential new asteroids and comets.",
        "The pictures came from the new Vera Rubin Observatory in Chile. Just one month of its early images, taken in July twenty twenty-five.",
        "The trick is an algorithm called Thor. Normally, a new asteroid has to be caught at least twice in the same night before computers can link it up. Thor can connect single sightings from different nights.",
        "More than five thousand two hundred were sent to the Minor Planet Center, which keeps the official list. Four thousand eight hundred and twenty-five are already confirmed as new.",
        "Most are ordinary asteroids in the main belt, between Mars and Jupiter. A handful pass near Earth. One, about two hundred and fifty metres wide, is labelled potentially hazardous, but the team says it can't hit us for at least a century.",
        "And one seems to come from the Oort Cloud, the vast shell of icy bodies at the edge of the Solar System. One trip around the Sun takes it about eight thousand years.",
        "Rubin's ten-year survey began in June. It photographs the whole southern sky every few nights, with the largest digital camera in the world. And astronomers hope it will finally settle one of the biggest questions about our own neighbourhood."]),
    card("c1", "FOUND WITH MATHS", "1846"),
    dict(key="neptune", scene="hp11_neptune", lines=[
        "To see why, go back to the eighteen-forties.",
        "Uranus, then the most distant planet known, wasn't moving quite the way Newton's laws said it should. Something seemed to be tugging on it.",
        f"In Paris, the mathematician {LV} worked out where an unseen planet would have to be to explain that tug. In England, John Couch Adams made the same kind of calculation on his own.",
        f"{LV} sent his prediction to the Berlin Observatory. On the night of September twenty-third, eighteen forty-six, Johann Gah-luh pointed a telescope at that patch of sky, and found Neptune. It was only about one degree from where the maths said it would be. That's about two full Moons wide.",
        "A planet found with a pen, before anyone had seen it.",
        "But it doesn't always work. In the early nineteen hundreds, Percival Lowell hunted for a Planet X beyond Neptune. In nineteen thirty, Clyde Tombaugh found Pluto while continuing that search, by flicking between photos of the same stars, taken days apart, looking for the one dot that moved.",
        "But Pluto turned out far too small to tug on anything. The Planet X it was meant to be simply wasn't there.",
        "Keep that in mind. It matters later."]),
    card("c2", "ORBITS THAT LINE UP", "THE CLUE"),
    dict(key="clue", scene="hp11_clue", lines=[
        "Fast forward to two thousand three. Astronomers found Sedna, a small icy world on a very strange orbit.",
        "Earth is one astronomical unit from the Sun, or one ay-you. Neptune orbits at about thirty ay-you. But Sedna never comes closer than about seventy-six ay-you, so Neptune can't have flung it out there. And one trip around the Sun takes it about eleven thousand years.",
        "More of these distant objects turned up. And astronomers Chad Trujillo and Scott Sheppard noticed something odd. Their orbits seemed to point in roughly the same direction.",
        "In twenty sixteen, Konstantin Bah-tee-gin and Mike Brown at Caltech offered an explanation. Their computer models suggested a giant, unseen planet, about ten times Earth's mass, so far away that one orbit would take ten to twenty thousand years. They called it Planet Nine.",
        "They put the chance that the lined-up orbits were just luck at about one in fourteen thousand.",
        "But in the ten years since, nobody has spotted it."]),
    card("c3", "PLANET X2", "NEW STUDY · 23 NOV 2026"),
    dict(key="x2", scene="hp11_x2", lines=[
        f"Which brings us to the new study. On November twenty-third, a team led by Patryk Sofia {LY} at Kin-dye University in Japan, with Pedro Bernardinelli and Jonathan Horner, published it in the Monthly Notices of the Royal Astronomical Society.",
        "They simulated the outer Solar System for four and a half billion years, starting when the planets formed, and including Neptune's slow drift outward.",
        "Then they asked: what kind of hidden planet would leave behind the distant objects we actually see today?",
        "Their best fits pointed to a planet of one to two Earth masses, with two doing better. Its orbit would be stretched. Closest to the Sun at around two hundred ay-you. An average distance of three hundred and fifty to five hundred ay-you. And tilted only a little from the other planets.",
        "They call it Planet X2. It's smaller and closer than Planet Nine, and in the one Planet Nine version they tested, Planet Nine fit some groups of objects worse.",
        "But be clear about what this is. It's a set of simulations, not a sighting. Their models still don't match everything, especially the most distant orbits. And the authors say the real test is to find it.",
        "Quick pause before we head out there: if you're enjoying the hunt, a like and a subscribe really help the channel."],
         opts=dict(cta=6)),
    card("c4", "A WORLD IN THE DARK", "OUT THERE"),
    dict(key="life", scene="hp11_life", lines=[
        "Now the what-if. Say Planet X2 is real, and you could stand on it, at its closest point to the Sun. Two hundred ay-you away.",
        "The Sun is still the brightest thing in your sky. But by our rough math, it's no longer a disc. It's a point, like a blindingly bright star.",
        "It's still roughly ten times brighter than a full Moon on Earth. But it gives you about forty thousand times less light and heat than Earth gets.",
        "Sunlight takes more than a day to reach you. Over twenty-seven hours.",
        "Ride the orbit out to the far end, maybe six hundred ay-you or more, and the Sun fades to about the brightness of a full Moon.",
        f"How cold? In earlier work, {LY} and a colleague estimated a planet like this might never be warmer than about minus two hundred and forty degrees Celsius.",
        "And by our rough math, if it's rocky like Earth, its own inner heat could matter more than the sunlight that reaches it.",
        "Its year is long. With an average distance of three hundred and fifty to five hundred ay-you, our rough math gives one orbit of about six and a half to eleven thousand years. The last time it was where it is now, nobody on Earth had invented writing yet."]),
    card("c5", "WHY HAVEN'T WE SEEN IT?", "THE HARD PART"),
    dict(key="hard", scene="hp11_hard", lines=[
        "So why hasn't anyone spotted a planet twice the mass of Earth?",
        "Because planets don't shine on their own. You only see them by reflected sunlight. And that light has to travel all the way out, and all the way back.",
        "So it fades twice. Move a planet ten times farther away, and it doesn't look a hundred times dimmer. It looks about ten thousand times dimmer.",
        "By our rough math, Planet X2 would be at least a hundred thousand times too faint for your eyes, even at its closest. You'd need a big telescope just to catch it.",
        "And it barely moves. Asteroids near Earth can cross the sky in hours. A planet hundreds of ay-you away creeps. By our rough math, from one night to the next, it shifts about as much as a coin seen from half a kilometre away.",
        "In twenty fourteen, NASA's WISE infrared survey ruled out anything the size of Saturn or bigger, out to ten thousand ay-you. But a small, cold world like this would be far too faint for that search.",
        "And nobody knows exactly where to look. So you'd have to search a huge patch of sky, over and over again."]),
    card("c6", "HOW RUBIN COULD FIND IT", "THE SEARCH"),
    dict(key="search", scene="hp11_search", lines=[
        "That's exactly what Rubin does.",
        "Every few nights, it photographs the entire southern sky. Over ten years, it will return to each spot about eight hundred times.",
        "In its first weeks of test images alone, it found about three hundred and eighty new objects beyond Neptune.",
        "It's the same idea as the photos that found Pluto, on a giant scale. Compare the sky with itself, and look for the dot that moved.",
        "Rubin might catch the planet directly. Or, by finding many more distant icy worlds, it could show whether their orbits really line up. The Planet X2 team names Rubin's survey as the way to test their idea.",
        "Before Rubin started, astronomer Scott Sheppard put the chance that it finds Planet Nine, if it's real, at seventy to eighty percent."]),
    dict(key="twist", scene="hp11_twist", lines=[
        "But here's the twist. Maybe there's no planet at all.",
        "Remember Lowell's Planet X? The tug he was chasing wasn't real. Some astronomers suspect the lined-up orbits could be a trick of how we look.",
        "Telescopes can only search certain parts of the sky, at certain times of year. So we may find more distant objects in some directions, just because that's where we looked.",
        "In twenty twenty-one, a team led by Kevin Napier combined three surveys that kept track of their own blind spots. For the fourteen objects they studied, they found no evidence of clustering. The Planet Nine team still thinks the pattern is real.",
        "In twenty twenty-five, astronomers found a distant icy world nicknamed Ammonite, on an orbit pointing the opposite way from Sedna and its cousins. Its discoverers said it may make Planet Nine less likely.",
        "Then there are the wilder ideas. In twenty twenty, physicists Jakub Sholts and James Unwin asked: what if the thing pulling on these orbits isn't a planet at all, but a tiny black hole left over from the early universe, about the size of a grapefruit? It's a fringe idea, and there's no evidence for it yet.",
        "So there could be a hidden planet out there, or none at all. Rubin is now watching. Within a few years, we may finally know."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="hp11_end", lines=[
        "Neptune was found with maths. Lowell's Planet X turned out to be a mirage. Planet X2 could be either.",
        "So what's your bet: a hidden planet, or no planet at all? Tell me in the comments."],
         hold=1.6, opts=dict(q="PLANET, OR NO PLANET?")),
]
L1_CH = [("hook", "Something beyond Neptune?"), ("c0", "6,200 new objects from Rubin"), ("c1", "Neptune: found with maths"),
         ("c2", "Orbits that line up (Planet Nine)"), ("c3", "The new study: Planet X2"), ("c4", "A world in the dark"),
         ("c5", "Why haven't we seen it?"), ("c6", "How Rubin could find it"), ("twist", "Maybe there's no planet"),
         ("outro", "Planet, or no planet?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="hp11_hook", lines=["One month of telescope pictures. One clever algorithm. About six thousand two hundred objects nobody had ever seen."],
         opts=dict(mode="short", hook="6,200 NEW OBJECTS"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="a2", scene="hp11_news", lines=["The pictures came from the Vera Rubin Observatory in Chile. The algorithm, called Thor, links single faint dots from different nights."],
         opts=dict(seq=["rubin", "thor"], badge="RUBIN DATA · 10 DEC 2026")),
    dict(key="a3", scene="hp11_news", lines=["Most are main-belt asteroids. A handful pass near Earth, and one seems to come from the distant Oort Cloud.",
                                             "Like and subscribe for more space news."],
         opts=dict(seq=["map", "oort"], cta=1, badge="MOSTLY MAIN-BELT ASTEROIDS"), sfx=[("pop", "L0+0.35")]),
    dict(key="a4", scene="hp11_clue", lines=["Now, Rubin may help solve a bigger mystery. Some distant icy worlds have strangely lined-up orbits."],
         opts=dict(seq=["cluster"], badge="ORBITS THAT LINE UP")),
    dict(key="a5", scene="hp11_x2", lines=["A new study suggests a hidden planet, about twice Earth's mass, could be tugging on them."],
         opts=dict(seq=["orbit"], badge="PLANET X2? · MNRAS, NOV 2026")),
    dict(key="a6", scene="hp11_x2", lines=["But nobody has seen it. It may not even exist."],
         opts=dict(seq=["caveat"], badge="NOT DETECTED")),
    dict(key="a7", scene="hp11_endshort", lines=["So what if it's really out there? Full story on the channel."], hold=1.4,
         opts=dict(top="A HIDDEN PLANET?")),
]
S2 = [  # standalone: rogue planet
    dict(key="r1", scene="hp11_rogue", lines=["Some planets have no sun. They drift alone through the galaxy, and one estimate says they outnumber the stars."],
         opts=dict(mode="hook", hook="PLANETS WITH NO SUN"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="r2", scene="hp11_rogue", lines=["We find them by microlensing. A lone planet passes in front of a distant star, and its gravity briefly brightens it."],
         opts=dict(mode="lens", badge="MICROLENSING")),
    dict(key="r3", scene="hp11_rogue", lines=["This year, a team led by Subo Dong weighed one for the first time. About the mass of Saturn."],
         opts=dict(mode="weigh", badge="SCIENCE · JAN 2026"), sfx=[("pop", "L0+0.4")]),
    dict(key="r4", scene="hp11_rogue", lines=["So what if one wandered in? Out past Neptune, its pull could nudge icy objects onto new orbits.",
                                             "Like and subscribe for more space what-ifs."],
         opts=dict(mode="outer", cta=1, badge="A ROGUE IN THE OUTSKIRTS")),
    dict(key="r5", scene="hp11_rogue", lines=["Closer in is riskier. But simulations of whole stars passing within a hundred times Earth's distance from the Sun found no planet lost in over ninety-five percent of runs. A planet is far lighter than a star."],
         opts=dict(mode="inner", badge="SIMULATIONS · MNRAS 2023")),
    dict(key="r6", scene="hp11_rogue", lines=["NASA estimates its Roman telescope could find hundreds of Earth-mass rogues."],
         opts=dict(mode="roman", badge="NASA ESTIMATE · ROMAN")),
    dict(key="r7", scene="hp11_endshort", lines=["Now, what if a hidden planet is already out there? Full story on the channel."], hold=1.4,
         opts=dict(top="A HIDDEN PLANET?", look="rogue")),
]
S3 = [  # extra (happening now): perihelion 3 Jan 2027 -> stretched orbit
    dict(key="o1", scene="hp11_orbit", lines=["Around January third, Earth makes its closest pass of the Sun all year. You won't feel a thing."],
         opts=dict(mode="hook", hook="CLOSEST TO THE SUN"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="o2", scene="hp11_orbit", lines=["We'll be about five million kilometres closer than in July. Our rough math: about seven percent more sunlight."],
         opts=dict(mode="peri", badge="PERIHELION · 3 JAN 2027")),
    dict(key="o3", scene="hp11_orbit", lines=["But our orbit is almost a circle, and the seasons come from Earth's tilt instead."],
         opts=dict(mode="circle", badge="ECCENTRICITY ≈ 0.017")),
    dict(key="o4", scene="hp11_orbit", lines=["Mars's orbit is more stretched. At its closest, it gets about forty-five percent more sunlight than at its farthest.",
                                             "Like and subscribe for more orbit what-ifs."],
         opts=dict(mode="mars", cta=1, badge="MARS · ECCENTRICITY ≈ 0.09")),
    dict(key="o5", scene="hp11_orbit", lines=["So stretch Earth's orbit. Closest at eighty percent of today's distance, farthest at a hundred and twenty. Our rough math: sunlight would swing more than double each year."],
         opts=dict(mode="stretch", badge="WHAT IF? · ROUGH MATH")),
    dict(key="o7", scene="hp11_orbit", lines=["One real planet, HD eighty six oh six b, has it worse. Swinging past its star, it heats by about seven hundred degrees in six hours."],
         opts=dict(mode="hd", badge="HD 80606 b · NASA SPITZER")),
    dict(key="o8", scene="hp11_endshort", lines=["A hidden planet on a stretched orbit may lurk beyond Neptune. Full story on the channel."], hold=1.4,
         opts=dict(top="A HIDDEN PLANET?", look="orb")),
]

VIDEOS = {"b11_hiddenplanet": L1, "short_b11_hiddenplanet": S1, "short_b11_rogue": S2, "short_b11_orbit": S3}
CHAPTERS = {"b11_hiddenplanet": L1_CH}
MUSIC = {"b11_hiddenplanet": "hp11_deep", "short_b11_hiddenplanet": "hp11_deep_s", "short_b11_rogue": "hp11_drift_s", "short_b11_orbit": "hp11_orbit_s"}
MUSIC_PRESETS = {
    # dark, icy minor-ish voicings (C# minor colour with a suspended top), slow pulse
    "hp11_deep": dict(chords=[[49, 56, 61, 66], [45, 52, 57, 64], [47, 54, 59, 66], [44, 51, 56, 63]], bar=8.8, step=0.55, bright=0.5),
    "hp11_deep_s": dict(chords=[[49, 56, 61, 66], [45, 52, 57, 64], [47, 54, 59, 66], [44, 51, 56, 63]], bar=4.4, step=0.275, bright=0.85),
    # lonely drifting: wide open fifths, low, a little brighter arp
    "hp11_drift_s": dict(chords=[[46, 53, 58, 65], [42, 49, 54, 61], [44, 51, 56, 63], [41, 48, 53, 60]], bar=4.6, step=0.23, bright=0.9),
    # warm sunny major lift for the orbit Short
    "hp11_orbit_s": dict(chords=[[52, 59, 64, 68], [49, 56, 61, 66], [45, 52, 57, 64], [47, 54, 59, 63]], bar=3.6, step=0.18, bright=1.0),
}
TTS_MAP = {
    "Lih-kahv-kah": "Lykawka",
    "Luh Vair-ee-ay": "Le Verrier",
    "Johann Gah-luh": "Johann Galle",
    "Kin-dye University": "Kindai University",
    "Bah-tee-gin": "Batygin",
    "Jakub Sholts": "Jakub Scholtz",
    "called Thor": "called THOR",
    "like Thor": "like THOR",
    "Thor can connect": "THOR can connect",
    "one ay-you": "one AU",
    " ay-you": " AU",
    "HD eighty six oh six b": "HD 80606 b",
    "six thousand two hundred objects": "6,200 objects",
    "six thousand two hundred potential": "6,200 potential",
    "July twenty twenty-five": "July 2025",
    "On December tenth": "On December 10",
    "in the ten years since": "in the 10 years since",
    "five thousand two hundred were sent": "5,200 were sent",
    "Four thousand eight hundred and twenty-five": "4,825",
    "two hundred and fifty metres wide": "250 metres wide",
    "about eight thousand years": "about 8,000 years",
    "ten-year survey": "10-year survey",
    "the eighteen-forties": "the 1840s",
    "September twenty-third, eighteen forty-six": "September 23rd, 1846",
    "early nineteen hundreds": "early 1900s",
    "In nineteen thirty,": "In 1930,",
    "two thousand three": "2003",
    "about thirty ay-you": "about 30 AU",
    "about seventy-six ay-you": "about 76 AU",
    "about eleven thousand years": "about 11,000 years",
    "about ten times Earth's mass": "about 10 times Earth's mass",
    "ten to twenty thousand years": "10,000 to 20,000 years",
    "one in fourteen thousand": "1 in 14,000",
    "November twenty-third": "November 23rd",
    "four and a half billion years": "4.5 billion years",
    "one to two Earth masses": "1 to 2 Earth masses",
    "around two hundred ay-you": "around 200 AU",
    "three hundred and fifty to five hundred ay-you": "350 to 500 AU",
    "Two hundred ay-you away": "200 AU away",
    "roughly ten times brighter": "roughly 10 times brighter",
    "forty thousand times less": "40,000 times less",
    "twenty-seven hours": "27 hours",
    "six hundred ay-you or more": "600 AU or more",
    "minus two hundred and forty degrees Celsius": "minus 240 degrees Celsius",
    "six and a half to eleven thousand years": "6,500 to 11,000 years",
    "ten times farther": "10 times farther",
    "a hundred times dimmer": "100 times dimmer",
    "ten thousand times dimmer": "10,000 times dimmer",
    "a hundred thousand times too faint": "100,000 times too faint",
    "out to ten thousand ay-you": "out to 10,000 AU",
    "Over ten years": "Over 10 years",
    "about eight hundred times": "about 800 times",
    "three hundred and eighty new objects": "380 new objects",
    "seventy to eighty percent": "70 to 80 percent",
    "fourteen objects": "14 objects",
    "a hundred times Earth's distance from the Sun": "100 times Earth's distance from the Sun",
    "over ninety-five percent": "over 95 percent",
    "January third": "January 3rd",
    "five million kilometres": "5 million kilometres",
    "about seven percent": "about 7 percent",
    "forty-five percent more": "45 percent more",
    "eighty percent of today's": "80 percent of today's",
    "at a hundred and twenty": "at 120",
    "seven hundred degrees in six hours": "700 degrees in 6 hours",
}

_SRC = "Nothing has been detected: Planet X2 and Planet Nine are predictions from simulations. Our own estimates are labelled as rough math."
META = {
    "b11_hiddenplanet": dict(
        title="What If There's a Hidden Planet Beyond Neptune?",
        hook=("On 10 December 2026, the Asteroid Institute (B612 Foundation) said its THOR algorithm found about 6,200 potential new asteroids "
              "and comets in one month (July 2025) of Vera C. Rubin Observatory images; 4,825 are already confirmed as new by the Minor Planet Center. "
              "And on 23 November 2026, a study by Lykawka, Bernardinelli and Horner in MNRAS suggested a hidden planet of about 1-2 Earth masses, "
              "'Planet X2', about 350-500 AU out on average. So what if it's real? From Neptune's discovery by maths in 1846 to Planet Nine, "
              "what it would be like out there, why it's so hard to see, and how Rubin could find it. " + _SRC +
              " And the twist: maybe there's no planet at all."),
        tags=["Planet X2", "hidden planet", "Planet Nine", "Planet 9", "planet beyond Neptune", "Rubin Observatory", "LSST", "THOR algorithm",
              "Asteroid Institute", "B612 Foundation", "Sedna", "trans-Neptunian objects", "Kuiper Belt", "Oort Cloud", "Neptune discovery",
              "Le Verrier", "Pluto discovery", "Ammonite 2023 KQ14", "space", "astronomy", "science", "what if"],
        hashtags="#whatif #science #space", parent=None),
    "short_b11_hiddenplanet": dict(
        title="6,200 New Objects Just Turned Up in Our Solar System #shorts",
        hook=("On 10 December 2026, the Asteroid Institute (B612 Foundation) said its THOR algorithm found about 6,200 potential new objects "
              "in one month of Vera C. Rubin Observatory images (July 2025): mostly main-belt asteroids, a handful of near-Earth objects and "
              "one apparent Oort Cloud object. A separate study (MNRAS, 23 Nov 2026) suggests a hidden planet about twice Earth's mass beyond "
              "Neptune; it has not been detected."),
        tags=["Rubin Observatory", "6200 asteroids", "THOR algorithm", "Asteroid Institute", "B612", "Planet X2", "Planet Nine", "hidden planet",
              "asteroids", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b11_hiddenplanet"),
    "short_b11_rogue": dict(
        title="What If a Rogue Planet Entered the Solar System? #shorts",
        hook=("Rogue planets drift through the galaxy with no star; one microlensing estimate (Sumi et al., via NASA) suggests they may outnumber "
              "stars. In January 2026, a team led by Subo Dong (Science) measured a rogue planet's mass for the first time: about Saturn's. "
              "What if one passed through here? Simulations of close stellar flybys (Raymond et al., MNRAS 2023) found no planet lost in over "
              "95% of runs, and a planet is far lighter than a star."),
        tags=["rogue planet", "free-floating planet", "microlensing", "Roman Space Telescope", "Saturn-mass rogue planet", "Subo Dong",
              "solar system flyby", "space", "astronomy", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b11_hiddenplanet"),
    "short_b11_orbit": dict(
        title="What If Earth's Orbit Were Stretched? #shorts",
        hook=("Earth reaches perihelion, its closest point to the Sun, on 3 January 2027 at about 02:38 UTC, roughly 147.1 million km away, "
              "about 5 million km closer than at aphelion in July (timeanddate, EarthSky). Our orbit is nearly circular (eccentricity ~0.017); "
              "Mars' is more stretched (NASA). What if Earth's orbit were stretched too? Our own estimates are labelled as rough math."),
        tags=["perihelion 2027", "perihelion", "Earth's orbit", "eccentricity", "aphelion", "Mars orbit", "HD 80606 b", "Kepler's laws",
              "seasons", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b11_hiddenplanet"),
}
