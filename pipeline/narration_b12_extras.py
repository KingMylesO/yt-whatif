"""Batch 12 extra standalone Shorts. Scene prefix ex12_ = scenes_b12_extras.py.

  short_b12_titan  : methanimine on Titan (Thelen et al., ApJ Letters, Dec 2026). Planetary Society: air 4x denser, gravity ~1/7, strapped-on
                     wings would let you fly. Falling speed = our rough math (sqrt((g ratio)/(density ratio)) ~ 0.18 of a ~200 km/h skydiver).
  short_b12_rocket : SpaceX Starship Flight 16, 21-22 Dec 2026 (Spaceflight Now, New Atlas, Quartz): both stages caught on one flight.
  short_b12_heart  : CNIC, Nature Cardiovascular Research, 27 Nov 2026: contraction suppresses heart-cell division (lab work).
  short_b12_ants   : 20 quadrillion ants (PNAS 2022 via Mongabay); seeds (Lengyel et al. 2010); crops (Anjos et al. 2022).
TTS spellings map back to captions through TTS_MAP.
"""
T = [
    dict(key="t1", scene="ex12_titan", lines=["What if you could fly just by flapping your arms? On Titan, you could."],
         opts=dict(mode="hook", hook="FLAP YOUR ARMS AND FLY?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="t2", scene="ex12_titan", lines=["It's Saturn's biggest moon. Its air is about four times denser than ours, and its gravity is only a seventh as strong."],
         opts=dict(mode="why", badge="SATURN'S BIGGEST MOON"), sfx=[("pop", "L0+0.35"), ("pop", "L0+0.7")]),
    dict(key="t3", scene="ex12_titan", lines=["So strap on wings, and flap. Even falling is gentle. By our rough math, a skydiver would drop at about thirty-five kilometres an hour, not two hundred."],
         opts=dict(mode="fall", badge="FALLING, IN SLOW MOTION"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="t4", scene="ex12_titan", lines=["Below you: rivers, lakes and seas. But they're liquid methane, at minus one hundred and seventy-nine degrees.",
                                             "Like and subscribe for more strange moons."],
         opts=dict(mode="lakes", cta=1, badge="SEAS OF METHANE")),
    dict(key="t5", scene="ex12_titan", lines=["And this month, astronomers reported a new molecule in that orange haze. It's called methanimine, and it can lead to a building block of life. It isn't life itself."],
         opts=dict(mode="molecule", badge="NEW · DECEMBER 2026"), sfx=[("chirp", "L0+0.3")]),
    dict(key="t6", scene="ex12_titan", lines=["NASA wants to fly there too, with a drone called Dragonfly. Launch: twenty twenty-eight."],
         opts=dict(mode="drone", badge="NASA'S DRAGONFLY")),
    dict(key="t7", scene="ex12_end", lines=["Now, what if you lived in the clouds of Venus? Full story on the channel."], hold=1.2,
         opts=dict(top="LIVE IN THE CLOUDS OF VENUS?", look="titan")),
]
R = [
    dict(key="r1", scene="ex12_rocket", lines=["What if rockets worked like airplanes? Land, refuel, and go again."],
         opts=dict(mode="hook", hook="ROCKETS LIKE AIRPLANES?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="r2", scene="ex12_rocket", lines=["For most of space history, rockets flew once. Then they fell in the sea, or burned up."],
         opts=dict(mode="waste", badge="USED ONCE")),
    dict(key="r3", scene="ex12_rocket", lines=["But on December twenty-first, SpaceX launched its Starship. Six and a half minutes later, giant arms on a tower caught the booster."],
         opts=dict(mode="booster", badge="21 DECEMBER 2026"), sfx=[("rumble", "L0+0.1"), ("boom", "L0+0.92")]),
    dict(key="r4", scene="ex12_rocket", lines=["The upper stage did about fifteen laps of Earth. The next day, the same tower caught that, too.",
                                              "Like and subscribe for more space news."],
         opts=dict(mode="ship", cta=1, badge="22 DECEMBER 2026"), sfx=[("boom", "L0+0.9")]),
    dict(key="r5", scene="ex12_rocket", lines=["SpaceX calls it the first full recovery of an orbital rocket. But here's the catch. Neither half has flown again yet."],
         opts=dict(mode="check", badge="FIRST FULL RECOVERY"), sfx=[("pop", "L0+0.6")]),
    dict(key="r6", scene="ex12_rocket", lines=["If it works, reaching space could get much cheaper. And by our rough math, a ship in low orbit crosses half the planet in about forty-five minutes."],
         opts=dict(mode="half", badge="HALF THE PLANET: ≈45 MIN"), sfx=[("whoosh", "L0+0.4")]),
    dict(key="r7", scene="ex12_end", lines=["So where would you go? How about the clouds of Venus? Full story on the channel."], hold=1.2,
         opts=dict(top="NEXT STOP: VENUS?", look="rocket")),
]
H = [
    dict(key="h1", scene="ex12_heart", lines=["What if your heart could regrow itself, like a scraped knee?"],
         opts=dict(mode="hook", hook="A HEART THAT REGROWS?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="h2", scene="ex12_heart", lines=["A zebrafish can. It can lose about a fifth of its heart's main chamber, and grow it back in weeks."],
         opts=dict(mode="fish", badge="ZEBRAFISH: YES"), sfx=[("pop", "L0+0.75")]),
    dict(key="h3", scene="ex12_heart", lines=["You? Barely. One study found that in young adults, only about one percent of heart muscle cells are renewed each year."],
         opts=dict(mode="onepct", badge="YOU: ≈1% A YEAR"), sfx=[("pop", "L0+0.7")]),
    dict(key="h4", scene="ex12_heart", lines=["Last month, scientists in Spain shared a clue. The problem may be the beating itself.",
                                             "Like and subscribe for more body what-ifs."],
         opts=dict(mode="clue", cta=1, badge="NEW · NOVEMBER 2026"), sfx=[("chirp", "L0+0.6")]),
    dict(key="h5", scene="ex12_heart", lines=["When they paused heart cells in the lab, the tiny motors inside came apart, and the cells got ready to divide. Beat again? They stopped."],
         opts=dict(mode="pause", badge="PAUSE THE BEAT"), sfx=[("pop", "L0+0.55")]),
    dict(key="h6", scene="ex12_heart", lines=["So your heart may have made a trade. It never stops. But it barely heals. This is early lab work, not a treatment."],
         opts=dict(mode="trade", badge="THE TRADE")),
    dict(key="h7", scene="ex12_end", lines=["So could you pause a whole body? Say, for a hundred years? Full story on the channel."], hold=1.2,
         opts=dict(top="PAUSED FOR 100 YEARS?", look="heart")),
]
A = [
    dict(key="a1", scene="ex12_ants", lines=["What if every ant on Earth vanished tonight?"],
         opts=dict(mode="hook", hook="NO MORE ANTS?"), sfx=[("whoosh", "L0+0.5")]),
    dict(key="a2", scene="ex12_ants", lines=["There are about twenty quadrillion of them. That's roughly two and a half million ants for every person."],
         opts=dict(mode="count", badge="20,000,000,000,000,000"), sfx=[("pop", "L0+0.6")]),
    dict(key="a3", scene="ex12_ants", lines=["Weigh the carbon in their bodies, and they beat all the wild birds and wild mammals put together."],
         opts=dict(mode="scale", badge="HEAVYWEIGHTS"), sfx=[("boom", "L0+0.5")]),
    dict(key="a4", scene="ex12_ants", lines=["Plants would notice first. By one estimate, ants carry the seeds of at least eleven thousand species. Many seeds even come with a snack attached, just for ants.",
                                            "Like and subscribe for more what-ifs."],
         opts=dict(mode="seeds", cta=1, badge="SEED COURIERS")),
    dict(key="a5", scene="ex12_ants", lines=["Farms would notice too. A review of fifty-two studies found ants cut plant damage, and lifted harvests. But they also guard some pests, like aphids."],
         opts=dict(mode="farm", badge="52 STUDIES"), sfx=[("pop", "L0+0.5")]),
    dict(key="a6", scene="ex12_ants", lines=["Underground, their tunnels let the soil breathe. And lots of animals would go to bed hungry."],
         opts=dict(mode="soil", badge="AIR FOR THE SOIL")),
    dict(key="a7", scene="ex12_end", lines=["Would nature cope? Nobody really knows. More what-ifs about our planet on the channel."], hold=1.2,
         opts=dict(top="WOULD NATURE COPE?", look="ants", chip="MORE ON THE CHANNEL")),
]
VIDEOS = {"short_b12_titan": T, "short_b12_rocket": R, "short_b12_heart": H, "short_b12_ants": A}
CHAPTERS = {}
MUSIC = {"short_b12_titan": "ex12_haze_s", "short_b12_rocket": "ex12_launch_s", "short_b12_heart": "ex12_pulse_s", "short_b12_ants": "ex12_march_s"}
MUSIC_PRESETS = {
    "ex12_haze_s": dict(chords=[[45, 57, 64, 71], [52, 59, 64, 68], [50, 57, 66, 69], [47, 54, 62, 69]], bar=4.8, step=0.3, bright=0.8),
    "ex12_launch_s": dict(chords=[[43, 55, 62, 67], [48, 55, 64, 67], [40, 52, 59, 67], [50, 57, 62, 66]], bar=3.6, step=0.225, bright=1.0),
    "ex12_pulse_s": dict(chords=[[44, 56, 63, 67], [41, 53, 60, 68], [49, 56, 61, 65], [51, 58, 63, 67]], bar=4.0, step=0.25, bright=0.75),
    "ex12_march_s": dict(chords=[[48, 55, 60, 64], [45, 52, 60, 64], [41, 53, 57, 65], [43, 55, 59, 62]], bar=3.8, step=0.2375, bright=0.9),
}
TTS_MAP = {
    "about thirty-five kilometres an hour, not two hundred": "about 35 kilometres an hour, not 200",
    "minus one hundred and seventy-nine degrees": "−179 °C",
    "Launch: twenty twenty-eight": "Launch: 2028",
    "December twenty-first": "December 21st",
    "about forty-five minutes": "about 45 minutes",
    "about fifteen laps": "about 15 laps",
    "about one percent": "about 1 percent",
    "about twenty quadrillion": "about 20 quadrillion",
    "roughly two and a half million": "roughly 2.5 million",
    "at least eleven thousand species": "at least 11,000 species",
    "fifty-two studies": "52 studies",
    "for a hundred years": "for 100 years",
}
