"""Batch 10 extra standalone Shorts (extras worker). Scene prefix ex10_ = scenes_b10_extras.py.

  short_b10_notilt   : December solstice, 21 Dec 2026 at 20:50 UTC (EarthSky). Earth's ~23.4 deg tilt makes seasons; with zero
                       tilt every day is like an equinox. NASA: smaller tilt -> cooler summers -> ice builds up at high latitudes.
                       Moon steadies the tilt (Barnes et al. via Space.com); Mars' tilt changes far more (JPL). -> parent b10_quasimoon
                       (end_line "More what-ifs about our planet on the channel.")
  short_b10_roman    : NASA's Nancy Grace Roman Space Telescope (launched 30 Aug 2026) first images, AGU26, 7 Dec 2026: ~300 million
                       stars in a Milky Way centre mosaic, Carina image > a billion pixels, coronagraph blocked > 99.9999% of Beta
                       Carinae's light; full science by 1 Jan 2027. -> parent b10_quasimoon
  short_b10_trench   : Stern et al., Frontiers in Earth Science (release 23 Nov 2026): pyroclastic deposits at 6,148 m on the Challenger
                       Deep forearc, found by ROV Jason/Medea in late 2024; vent unknown, not dated. -> parent b10_quasimoon
                       (end_line "More what-ifs about our planet on the channel.")
  short_b10_seawater : NOAA: seawater ~3.5% salt; kidneys can only make urine less salty than seawater, so you pee out more water than
                       you drank. Seabirds' salt glands (Audubon). -> parent b10_tail
TTS spellings map back to captions through TTS_MAP.
"""

# =====================================================================  NO TILT (Earth, happening now: solstice 21 Dec 2026)
T = [
    dict(key="t1", scene="ex10_tilt", lines=["What if Earth stood perfectly straight?"],
         opts=dict(mode="hook", hook="WHAT IF EARTH HAD NO TILT?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="t2", scene="ex10_tilt", lines=["December twenty-first is the solstice: the shortest day of the year in the north, and the longest in the south."],
         opts=dict(mode="solstice", badge="SOLSTICE · 21 DEC 2026"), sfx=[("pop", "L0+0.6")]),
    dict(key="t3", scene="ex10_tilt", lines=["That's because Earth leans about twenty-three degrees. As we orbit, each half takes turns tipping toward the Sun."],
         opts=dict(mode="orbit", badge="TILT ≈ 23.4°")),
    dict(key="t4", scene="ex10_tilt", lines=["Stand it up straight, and the seasons vanish."],
         opts=dict(mode="upright", badge="ZERO TILT"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="t5", scene="ex10_tilt", lines=["Every day becomes an equinox: about twelve hours of daylight, almost everywhere on Earth, all year.",
                                           "Like and subscribe for more planet what-ifs."],
         opts=dict(mode="twelve", cta=1, badge="12 H DAY · 12 H NIGHT")),
    dict(key="t6", scene="ex10_tilt", lines=["At the poles, the Sun just circles the horizon forever. With no warm summers, scientists think more ice could build up."],
         opts=dict(mode="poles", badge="NO POLAR SUMMER")),
    dict(key="t7", scene="ex10_tilt", lines=["Our tilt does drift, between about twenty-two and twenty-four and a half degrees. The Moon helps keep it steady. Mars has no big moon, and its tilt swings far more."],
         opts=dict(mode="drift", badge="22.1°–24.5°")),
    dict(key="t8", scene="ex10_end", lines=["More what-ifs about our planet on the channel."], hold=1.6,
         opts=dict(top="MORE WHAT-IFS ABOUT OUR PLANET", look="tilt")),
]

# =====================================================================  ROMAN (space, happening now: NASA, 7-18 Dec 2026)
R = [
    dict(key="r1", scene="ex10_roman", lines=["What if one picture held three hundred million stars?"],
         opts=dict(mode="hook", hook="300 MILLION STARS IN ONE PICTURE?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="r2", scene="ex10_roman", lines=["On December seventh, NASA showed the first images from its new Roman Space Telescope, launched in late August."],
         opts=dict(mode="reveal", badge="NASA · 7 DEC 2026"), sfx=[("pop", "L0+0.5")]),
    dict(key="r3", scene="ex10_roman", lines=["Its mirror is Hubble's size, but each shot covers more sky than the full Moon: about a hundred times more than Hubble's widest camera."],
         opts=dict(mode="fov", badge="≈100× HUBBLE'S WIDEST VIEW")),
    dict(key="r4", scene="ex10_roman", lines=["One mosaic of our galaxy's crowded centre holds about three hundred million stars.",
                                            "Like and subscribe for more space news."],
         opts=dict(mode="bulge", cta=1, badge="MILKY WAY CENTRE"), sfx=[("pop", "L0+0.8")]),
    dict(key="r5", scene="ex10_roman", lines=["Another, of the Kuh-ree-nuh Nebula, packs more than a billion pixels."],
         opts=dict(mode="carina", badge="1,000,000,000+ PIXELS")),
    dict(key="r6", scene="ex10_roman", lines=["Then it switched off a star. Its coronagraph blocked more than ninety-nine point nine nine nine nine percent of the starlight."],
         opts=dict(mode="corona", badge="CORONAGRAPH TEST")),
    dict(key="r7", scene="ex10_roman", lines=["That's practice for photographing planets around other stars. Full science should start by New Year's Day. Estimates say it could find a hundred thousand planets."],
         opts=dict(mode="planets", badge="SCIENCE FROM 1 JAN 2027")),
    dict(key="r8", scene="ex10_end", lines=["Now, what if you stood on Earth's quasi-moon? Full story on the channel."], hold=1.4,
         opts=dict(top="STAND ON EARTH'S QUASI-MOON?", look="roman")),
]

# =====================================================================  TRENCH (Earth, recent: Frontiers in Earth Science, Nov 2026)
D = [
    dict(key="d1", scene="ex10_trench", lines=["What if a volcano exploded six kilometres under the sea?"],
         opts=dict(mode="hook", hook="A VOLCANO EXPLODED 6 KM DOWN?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="d2", scene="ex10_trench", lines=["Down there, the water presses about six hundred times harder than the air at the surface."],
         opts=dict(mode="pressure", badge="≈600× SURFACE PRESSURE")),
    dict(key="d3", scene="ex10_trench", lines=["That squeezes the gas in magma, the gas that makes volcanoes explode. So scientists thought explosive eruptions couldn't happen that deep."],
         opts=dict(mode="squeeze", badge="THOUGHT IMPOSSIBLE")),
    dict(key="d4", scene="ex10_trench", lines=["Then last month, a team led by geologist Robert Stern reported what a robot sub found near the Challenger Deep.",
                                            "Like and subscribe for more deep-sea science."],
         opts=dict(mode="rov", cta=1, badge="MARIANA TRENCH"), sfx=[("pop", "L0+0.9")]),
    dict(key="d5", scene="ex10_trench", lines=["Thin layers of shattered rock and volcanic glass, six thousand one hundred and forty-eight metres down: the signature of an explosive eruption."],
         opts=dict(mode="layers", badge="6,148 M DOWN")),
    dict(key="d6", scene="ex10_trench", lines=["The deepest found before was about four kilometres."],
         opts=dict(mode="record", badge="NEW DEPTH RECORD")),
    dict(key="d7", scene="ex10_trench", lines=["But nobody saw it erupt. The vent hasn't been found, and the rocks haven't been dated, though they look young for geology."],
         opts=dict(mode="unknown", badge="STILL UNKNOWN")),
    dict(key="d8", scene="ex10_end", lines=["More what-ifs about our planet on the channel."], hold=1.6,
         opts=dict(top="MORE WHAT-IFS ABOUT OUR PLANET", look="trench")),
]

# =====================================================================  SEAWATER (body, owner's backlog)
Wt = [
    dict(key="w1", scene="ex10_sea", lines=["What if seawater was the only thing you could drink?"],
         opts=dict(mode="hook", hook="WHAT IF YOU ONLY DRANK SEAWATER?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="w2", scene="ex10_sea", lines=["Seawater is about three and a half percent salt. That's more than three times saltier than your blood."],
         opts=dict(mode="salt", badge="≈3.5% SALT")),
    dict(key="w3", scene="ex10_sea", lines=["Your kidneys get rid of extra salt in urine. But they can only make urine that's less salty than seawater."],
         opts=dict(mode="kidney", badge="YOUR KIDNEYS")),
    dict(key="w4", scene="ex10_sea", lines=["So to flush out the salt from a glass of seawater, you'd have to pee out more water than you drank.",
                                           "Like and subscribe for more body science."],
         opts=dict(mode="balance", cta=1, badge="OUT > IN"), sfx=[("pop", "L0+1.2")]),
    dict(key="w5", scene="ex10_sea", lines=["Every sip would leave you a little drier, and thirstier, than before."],
         opts=dict(mode="drier", badge="A WATER DEBT")),
    dict(key="w6", scene="ex10_sea", lines=["Seabirds cheat. Salt glands above their eyes pull out the extra salt, and it drips from their nostrils as brine."],
         opts=dict(mode="bird", badge="THE SEABIRD TRICK")),
    dict(key="w7", scene="ex10_sea", lines=["You don't have those. So the ocean is water you can see, but your body can't use."],
         opts=dict(mode="cant", badge="NO SALT GLANDS")),
    dict(key="w8", scene="ex10_end", lines=["Now, what if humans kept their tails? Full story on the channel."], hold=1.4,
         opts=dict(top="WHAT IF HUMANS KEPT THEIR TAILS?", look="sea")),
]

VIDEOS = {"short_b10_notilt": T, "short_b10_roman": R, "short_b10_trench": D, "short_b10_seawater": Wt}
MUSIC = {"short_b10_notilt": "ex10_solstice_s", "short_b10_roman": "ex10_firstlight_s", "short_b10_trench": "ex10_abyss_s",
         "short_b10_seawater": "ex10_tide_s"}
TTS_MAP = {
    "December twenty-first": "December 21st",
    "about twenty-three degrees": "about 23 degrees",
    "about twelve hours": "about 12 hours",
    "about twenty-two and twenty-four and a half degrees": "about 22 and 24.5 degrees",
    "three hundred million stars": "300 million stars",
    "On December seventh": "On December 7th",
        "about a hundred times more": "about 100 times more",
    "Kuh-ree-nuh": "Carina",
    "ninety-nine point nine nine nine nine percent": "99.9999 percent",
    "find a hundred thousand planets": "find 100,000 planets",
    "six kilometres under": "6 kilometres under",
    "about six hundred times harder": "about 600 times harder",
    "six thousand one hundred and forty-eight metres": "6,148 metres",
    "about four kilometres": "about 4 kilometres",
    "about three and a half percent": "about 3.5 percent",
}

META = {
    "short_b10_notilt": dict(
        title="What If Earth Had No Tilt? #shorts",
        hook=("The December solstice falls on 21 December 2026 (20:50 UTC): the shortest day in the Northern Hemisphere and the longest "
              "in the Southern, because Earth's axis leans about 23.4°. With zero tilt, every day would be like an equinox, with about "
              "12 hours of daylight everywhere. NASA explains that a smaller tilt means cooler summers that let polar ice build up; "
              "a planet with no tilt at all is our own thought experiment."),
        tags=["December solstice", "solstice 2026", "axial tilt", "obliquity", "seasons", "equinox", "Milankovitch cycles",
              "Earth science", "Moon", "Mars", "what if", "shorts"],
        hashtags="#shorts #science #earth", parent="b10_quasimoon", end_line="More what-ifs about our planet on the channel."),
    "short_b10_roman": dict(
        title="NASA's New Telescope Just Showed 300 Million Stars #shorts",
        hook=("On 7 December 2026, at the AGU meeting in San Francisco, NASA unveiled the first images from the Nancy Grace Roman Space "
              "Telescope (launched 30 August 2026): a Milky Way centre mosaic with about 300 million stars, a Carina Nebula image of more "
              "than a billion pixels, and a coronagraph test that blocked more than 99.9999% of a star's light. Full science operations "
              "are expected by 1 January 2027; the planets it may find are still to come. All art in this Short is original, not NASA imagery."),
        tags=["Roman Space Telescope", "Nancy Grace Roman", "NASA", "first images", "Milky Way", "Carina Nebula", "coronagraph",
              "exoplanets", "Hubble", "AGU26", "space news", "shorts"],
        hashtags="#shorts #space #nasa", parent="b10_quasimoon"),
    "short_b10_trench": dict(
        title="What If a Volcano Exploded 6 km Under the Sea? #shorts",
        hook=("In late November 2026, a team led by Robert Stern (University of Texas at Dallas) reported in Frontiers in Earth Science "
              "the deepest explosive volcanic deposits ever documented: pyroclastic rocks at 6,148 m on the wall of the Mariana Trench "
              "near the Challenger Deep, photographed by the robot sub Jason/Medea in 2024. Water pressure was thought to stop such "
              "eruptions that deep. Still unknown: where the vent is and how old the rocks are."),
        tags=["Mariana Trench", "Challenger Deep", "deep sea", "volcano", "explosive eruption", "pyroclastic", "Jason ROV",
              "ocean science", "geology", "Earth science", "shorts"],
        hashtags="#shorts #science #ocean", parent="b10_quasimoon", end_line="More what-ifs about our planet on the channel."),
    "short_b10_seawater": dict(
        title="What If You Only Drank Seawater? #shorts",
        hook=("Seawater is about 3.5% salt, and NOAA explains that human kidneys can only make urine that is less salty than seawater, "
              "so getting rid of the salt costs more water than you drank. Seabirds get around it with salt glands above their eyes. "
              "A science explainer, not medical advice."),
        tags=["seawater", "salt water", "kidneys", "dehydration", "human body", "biology", "salt glands", "seabirds",
              "ocean", "body science", "what if", "shorts"],
        hashtags="#shorts #science #body", parent="b10_tail"),
}
