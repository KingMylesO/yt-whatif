"""Batch 12 VENUS topic (HAPPENING NOW: greatest elongation 3 Jan 2027 + NASA NIAC Phase II cloud sample return, 18 Dec 2026).

  b12_venus           : What If You Lived in the Clouds of Venus? Lift-ride structure: ground floor (Venera 13) -> going up -> air that
                        floats (breathable air = lifting gas; HAVOC study; Vega balloons 1985) -> acid and wind -> one day -> what goes
                        wrong -> neighbours? (phosphine debate) -> twist (was Venus ever wet? Cambridge 2024 vs. Harvard/MIT 2026).
                        Altitude anchors used on screen: 0 km 467 C / 93 atm (NASA), 48 km 30-70 C (NASA), 50 km ~75 C / 1 atm (HAVOC),
                        56 km ~20 C / 0.56 bar (Venus cities paper, NTRS). Everything else is our rough math and labelled.
  short_b12_venus     : teaser, breathable air floats.
  short_b12_longday   : standalone, a Venus-style day on Earth. 243 d spin (sidereal, retrograde), 225 d year, ~117 d sunrise to sunrise.
"""
CARD = 1.9

def card(key, text, label, alt, scene="b12v_card"):
    return dict(key=key, scene=scene, lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label, alt=alt))

L1 = [
    dict(key="hook", scene="b12v_hook", lines=[
        "The ground on Venus is hot enough to melt lead, under air so heavy it could crush a submarine.",
        "But go straight up. About fifty-five kilometres above that ground, it's roughly room temperature.",
        "NASA scientist Geoffrey Landis has called this layer of sky the most Earth-like place in the Solar System, outside of Earth itself.",
        "There's just no floor. So what if you moved in anyway? What if you lived in the clouds of Venus?"], hold=0.2),
    dict(key="title", scene="b12v_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)],
         opts=dict(l1="WHAT IF YOU LIVED IN", l2="THE CLOUDS OF VENUS?")),
    card("c0", "LOOK EAST AT DAWN", "HAPPENING NOW", 62),
    dict(key="now", scene="b12v_now", lines=[
        "This is a great week to ask. On the third of January, twenty twenty-seven, Venus reaches greatest elongation. That's when it appears farthest from the Sun in our sky.",
        "Look east before sunrise. After the Moon, Venus is the brightest thing up there. Through a small telescope, it looks like a tiny half-moon.",
        "And on the eighteenth of December, NASA posted details of a bold idea it's helping to study. Scoop up bits of Venus's clouds, and fly them home to Earth.",
        "It's a concept, not an approved mission. But people are seriously working on those clouds.",
        "So here are the rules. You bring your own air. Real measurements are your guide. And when scientists disagree, I'll say so."]),
    card("c1", "THE GROUND FLOOR", "ALTITUDE 0 KM", 0),
    dict(key="ground", scene="b12v_ground", lines=[
        "First, let's rule out the ground floor.",
        "NASA puts the surface at about four hundred and sixty-seven degrees Celsius. The air presses on you ninety-three times harder than at sea level on Earth.",
        "By our rough math, that's like being more than nine hundred metres down in the ocean.",
        "In nineteen eighty-two, the Soviet lander Venera Thirteen touched down here. It was built to last about half an hour. It managed a hundred and twenty-seven minutes, and sent back colour pictures before the heat won.",
        "Just over two hours. That's still the record for any machine on this surface. So, no house down here."],
         sfx=[("boom", "L3+0.18")]),
    card("c2", "GOING UP", "0 → 56 KM", 28),
    dict(key="up", scene="b12v_up", lines=[
        "So step into the lift. It doesn't exist, but imagine it does.",
        "Forty-eight kilometres up, NASA gives a range of thirty to seventy degrees Celsius. Uncomfortable, but it's no longer an oven.",
        "At fifty kilometres, the pressure is about the same as at sea level on Earth. The catch? It's still around seventy-five degrees.",
        "Keep going. At fifty-six kilometres, it's about twenty degrees. A nice spring afternoon. The pressure is now a little over half of Earth's, like standing on a very high mountain.",
        "So there's a trade-off. Go lower, and the air is thicker but hotter. Go higher, and it's cooler but thinner. Your sweet spot is a band only a few kilometres tall.",
        "Gravity is about ninety percent of Earth's. If your scales say seventy kilos at home, by our rough math they'd say about sixty-three here.",
        "And the air above you blocks a lot of space radiation. Dale Arney, who worked on a NASA study of these clouds, compared it to being in Canada."],
         sfx=[("pop", "L2+0.1"), ("pop", "L3+0.15")]),
    card("c3", "AIR THAT FLOATS", "ALTITUDE 56 KM", 56),
    dict(key="float", scene="b12v_float", lines=[
        "But how do you stay up? Here's the best trick in this whole story.",
        "Venus's air is almost all carbon dioxide, and carbon dioxide is heavy. The air you breathe is lighter. So on Venus, a bubble of breathable air floats, the way helium does on Earth.",
        "Which means you don't have to hang under your balloon. You can live inside it.",
        "One study gives the lift at fifty-six kilometres as about two hundred and eighty grams for every cubic metre of air. By our rough math, a bubble ten metres wide could hold up nearly a hundred and fifty kilos. That's two people, and not much luggage. A real home would need to be far bigger.",
        "NASA engineers once sketched something like it. Their concept, called Havoc, was a solar-powered airship nearly a hundred and thirty metres long. That's about twice the length of a jumbo jet. Two astronauts would stay for thirty days. It was only a study, never an approved mission.",
        "But balloons really have flown here. In June, nineteen eighty-five, the Soviet Vega probes dropped two of them into these clouds. Each was about three and a half metres wide.",
        "They floated at around fifty-four kilometres, and kept talking to Earth for more than forty-six hours. No balloon has flown on another planet since."],
         sfx=[("pop", "L1+0.75")]),
    card("c4", "ACID CLOUDS AND WIND", "THE NEIGHBOURHOOD", 54),
    dict(key="acid", scene="b12v_acid", lines=[
        "Now, the neighbourhood. Those pretty, creamy clouds are made of concentrated sulfuric acid.",
        "So to step outside, you may not need a pressure suit. But you do need an oxygen mask, and every bit of skin covered.",
        "Luckily, some plastics shrug off acid. NASA researchers soaked a clear Teflon film in strong sulfuric acid for up to thirty days. It still let through about ninety percent of the light.",
        "Then there's the wind. Near the equator, it blows at around a hundred metres a second. That's as fast as a racing car.",
        "And you'd barely feel it, because you're drifting along with it. Like a leaf on a river.",
        "And lightning? Nobody's sure. This December, a University of Colorado team reported that signals once linked to Venus lightning may come from somewhere else. They say there's still no conclusive evidence of it from orbit.",
        "If you'd spend a night up here, give this video a like, and subscribe for the next trip."],
         opts=dict(cta=6)),
    card("c5", "ONE DAY UP HERE", "SUNRISE IN THE WEST", 56),
    dict(key="day", scene="b12v_day", lines=[
        "So what does a day in your cloud home feel like?",
        "Down on the ground, one sunrise to the next takes about a hundred and seventeen Earth days.",
        "But you're riding the wind. It carries you all the way around the planet in about a hundred and ten hours. So by our rough math, you get a bit over two days of light, then a bit over two days of dark.",
        "And your Sun comes up in the west. Venus spins backwards compared with Earth.",
        "You wake up. Out of the window there's no ground, and no street. Just layer after layer of pale yellow haze, above you and below you.",
        "Breakfast comes from the greenhouse. Plants need carbon dioxide and sunlight, and up here you'll never run short of either.",
        "Then you go out and wipe the acid off the solar panels. Venus gets much more sunlight than Earth, so in the daytime, power is the easy part.",
        "Water is the hard part. One study suggests stripping hydrogen out of the sulfuric acid. Combine that with oxygen, and you get water. So your morning tea is made of cloud. After a lot of chemistry."]),
    card("c6", "WHAT GOES WRONG", "DON'T LOOK DOWN", 50),
    dict(key="wrong", scene="b12v_wrong", lines=[
        "What could go wrong? Start with a hole.",
        "On a spaceship, a hole means your air rushes out. Here, the pressure is almost the same inside and outside. So the same study says even a large tear in a city-sized home would take thousands of hours to leak badly. You'd have time to find a patch.",
        "Sinking is much worse. By our rough math, around here it gets about nine degrees hotter with every kilometre you fall.",
        "And nothing will catch you. Not until you reach the same rocks that beat Venera Thirteen.",
        "The Vega balloons found surprising currents too, pushing them up and down. So always, always carry spare lift.",
        "And you can't pop out for milk. In NASA's concept, the trip out takes a hundred and ten days. The trip home takes three hundred.",
        "Leaving is the hardest part. You'd have to launch a rocket from a balloon. In that design, the rocket home took up nearly sixty of the airship's seventy tonnes of cargo."],
         sfx=[("whoosh", "L2+0.05")]),
    card("c7", "IS ANYONE UP HERE?", "THE BIG DEBATE", 52),
    dict(key="life", scene="b12v_life", lines=[
        "One more question. What if something already lives here?",
        "In twenty twenty, a team led by Jane Greaves reported a gas called phosphine in these clouds. On Earth, it's linked to microbes and to industry.",
        "Other scientists rechecked the data. One group argued the signal could be ordinary sulfur dioxide. Several other telescopes struggled to find it at all.",
        "In twenty twenty-four, the team came back with much more data, plus hints of ammonia. Those results were still preliminary. And nobody has shown that anything alive is making these gases.",
        "There's another mystery. Something in the clouds soaks up roughly half of the solar energy that arrives. Scientists still don't know what it is.",
        "That's why researchers want a sample. The concept NASA is helping to fund, led by Christopher Carr at Georgia Tech, would collect droplets from a balloon, launch them by rocket, and bring them to a lab on Earth."]),
    dict(key="twist", scene="b12v_twist", lines=[
        "But here's the twist. We often call Venus Earth's twin. A blue world that went wrong.",
        "Maybe it was. This year, a team in the United States estimated that if Venus ever was habitable, that lasted about three hundred million years, and probably ended more than three billion years ago.",
        "But in twenty twenty-four, a Cambridge team worked out what Venus's volcanoes must be breathing out. At most six percent water. On Earth, it's mostly steam. So they think Venus was probably never wet enough for oceans at all.",
        "If they're right, the most Earth-like Venus isn't lost in the past. It's up here, in the clouds, right now.",
        "A planned NASA probe called Da Vinci would fall through this same air, and help test whether Venus was always dry."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="b12v_end", lines=[
        "So, living in the clouds of Venus means air that holds you up, a Sun that rises in the west, nights that last two days, and acid on the windows. Just don't drop anything.",
        "Would you take the sky of Venus, or the ground of Mars? Tell me in the comments."],
         hold=1.6, opts=dict(q="SKY OF VENUS OR GROUND OF MARS?")),
]
L1_CH = [("hook", "Room temperature, no floor"), ("c0", "Happening now: Venus at dawn"), ("c1", "The ground floor: 467 °C"),
         ("c2", "Going up: 0 to 56 km"), ("c3", "Air that floats"), ("c4", "Acid clouds and wind"), ("c5", "One day up here"),
         ("c6", "What goes wrong"), ("c7", "Is anyone home? The phosphine debate"), ("twist", "Was Venus ever like Earth?"),
         ("outro", "Venus or Mars?")]

# =====================================================================  SHORTS
S1 = [
    dict(key="v1", scene="b12v_sbubble", lines=["On Venus, the air you breathe could make your house float."],
         opts=dict(mode="hook", hook="YOUR AIR CAN FLOAT A HOUSE"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="v2", scene="b12v_sground", lines=["The ground is no good. It's about four hundred and sixty-seven degrees Celsius. Hot enough to melt lead."],
         opts=dict(badge="GROUND: 467 °C")),
    dict(key="v3", scene="b12v_sup", lines=["But fifty-six kilometres up, it's about twenty degrees, with a little over half of Earth's air pressure."],
         opts=dict(badge="56 KM UP: ≈20 °C"), sfx=[("whoosh", "L0+0.05")]),
    dict(key="v4", scene="b12v_sbubble", lines=["Venus's air is mostly carbon dioxide, which is heavy. So a bubble of breathable air floats in it, like helium does here.",
                                              "Like and subscribe for more strange worlds."],
         opts=dict(mode="why", cta=1, badge="AIR = LIFTING GAS"), sfx=[("pop", "L0+0.6")]),
    dict(key="v5", scene="b12v_svega", lines=["Balloons have really flown there. In nineteen eighty-five, two Soviet ones, filled with helium, rode these clouds for more than forty-six hours."],
         opts=dict(badge="VEGA BALLOONS · 1985")),
    dict(key="v6", scene="b12v_sacid", lines=["The catch? The clouds are sulfuric acid. So cover your skin. And never, ever sink."],
         opts=dict(badge="ACID CLOUDS")),
    dict(key="v7", scene="b12v_endshort", lines=["So could you really live up there? Full story on the channel."], hold=1.4,
         opts=dict(top="LIVE IN THE CLOUDS OF VENUS?", look="venus")),
]
S2 = [
    dict(key="d1", scene="b12v_long", lines=["On Venus, a day is longer than a year. What if Earth had a day like that?"],
         opts=dict(mode="hook", hook="A DAY LONGER THAN A YEAR?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="d2", scene="b12v_long", lines=["Venus takes two hundred and forty-three Earth days to spin once, but only two hundred and twenty-five to circle the Sun."],
         opts=dict(mode="spin", badge="SPIN 243 · YEAR 225")),
    dict(key="d3", scene="b12v_long", lines=["But here's the trick. It spins backwards. So the next sunrise comes after about a hundred and seventeen days."],
         opts=dict(mode="sunrise", badge="NEXT SUNRISE: ≈117 DAYS"), sfx=[("pop", "L0+0.6")]),
    dict(key="d4", scene="b12v_long", lines=["Give Earth that rhythm. By our rough math: about fifty-eight days of light, then fifty-eight days of dark.",
                                           "Like and subscribe, before it gets dark."],
         opts=dict(mode="earth", cta=1, badge="≈58 DAYS LIGHT · 58 DARK")),
    dict(key="d5", scene="b12v_long", lines=["That's only about three sunrises a year. At the equator, sunset would crawl along at fourteen kilometres an hour. You could outrun it on a bike."],
         opts=dict(mode="bike", badge="LONG, SLOW SUNSETS")),
    dict(key="d6", scene="b12v_long", lines=["In NASA climate models, slow-spinning Earths grow a huge bank of cloud under the midday Sun. It's a parasol that keeps the planet cooler."],
         opts=dict(mode="cloud", badge="CLIMATE MODEL RESULT")),
    dict(key="d7", scene="b12v_endshort", lines=["So could you live on the real slow planet? Full story on the channel."], hold=1.4,
         opts=dict(top="LIVE IN THE CLOUDS OF VENUS?", look="long")),
]

VIDEOS = {"b12_venus": L1, "short_b12_venus": S1, "short_b12_longday": S2}
CHAPTERS = {"b12_venus": L1_CH}
MUSIC = {"b12_venus": "b12_cloudhome", "short_b12_venus": "b12_cloudhome_s", "short_b12_longday": "b12_longday_s"}
MUSIC_PRESETS = {
    # cloud home: weightless F lydian / D sway, warm and floating, long bars
    "b12_cloudhome": dict(chords=[[53, 60, 64, 71], [50, 57, 62, 69], [55, 62, 64, 71], [48, 55, 64, 67]], bar=8.4, step=0.525, bright=0.6),
    "b12_cloudhome_s": dict(chords=[[53, 60, 64, 71], [50, 57, 62, 69], [55, 62, 64, 71], [48, 55, 64, 67]], bar=4.2, step=0.2625, bright=0.9),
    # long day: slow-clock B minor/G major, ticking pulse
    "b12_longday_s": dict(chords=[[47, 54, 61, 66], [43, 50, 59, 62], [50, 57, 61, 66], [45, 52, 59, 64]], bar=4.0, step=0.5, bright=0.95),
}
TTS_MAP = {
    "twenty twenty-seven": "2027",
    "third of January": "3rd of January",
    "eighteenth of December": "18th of December",
    "nineteen eighty-two": "1982",
    "nineteen eighty-five": "1985",
    "Venera Thirteen": "Venera 13",
    "called Havoc": "called HAVOC",
    "Da Vinci": "DAVINCI",
    "fifty-five kilometres above": "55 kilometres above",
    "four hundred and sixty-seven degrees": "467 degrees",
    "ninety-three times harder": "93 times harder",
    "nine hundred metres down": "900 metres down",
    "a hundred and twenty-seven minutes": "127 minutes",
    "Forty-eight kilometres up": "48 kilometres up",
    "thirty to seventy degrees Celsius": "30 to 70 degrees Celsius",
    "At fifty kilometres": "At 50 kilometres",
    "around seventy-five degrees": "around 75 degrees",
    "fifty-six kilometres": "56 kilometres",
    "it's about twenty degrees": "it's about 20 degrees",
    "ninety percent": "90 percent",
    "seventy kilos": "70 kilos",
    "about sixty-three here": "about 63 here",
    "two hundred and eighty grams": "280 grams",
    "a bubble ten metres wide": "a bubble 10 metres wide",
    "nearly a hundred and fifty kilos": "nearly 150 kilos",
    "nearly a hundred and thirty metres": "nearly 130 metres",
    "stay for thirty days": "stay for 30 days",
    "up to thirty days": "up to 30 days",
    "three and a half metres wide": "3.5 metres wide",
    "fifty-four kilometres": "54 kilometres",
    "forty-six hours": "46 hours",
    "a hundred metres a second": "100 metres a second",
    "about a hundred and seventeen": "about 117",
    "about a hundred and ten hours": "about 110 hours",
    "about nine degrees hotter": "about 9 degrees hotter",
    "takes a hundred and ten days": "takes 110 days",
    "takes three hundred.": "takes 300.",
    "nearly sixty of the airship's seventy tonnes": "nearly 60 of the airship's 70 tonnes",
    "about three hundred million years": "about 300 million years",
    "three billion years ago": "3 billion years ago",
    "At most six percent": "At most 6 percent",
    "two hundred and forty-three Earth days": "243 Earth days",
    "two hundred and twenty-five to circle": "225 to circle",
    "about fifty-eight days of light, then fifty-eight days of dark": "about 58 days of light, then 58 days of dark",
    "at fourteen kilometres an hour": "at 14 kilometres an hour",
}
