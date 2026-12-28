"""Batch 13 EARTH topic (owner's backlog: "Earth stopped spinning"): What If Earth Stopped Spinning?
(+ teaser Short and the standalone "What If Earth Spun Backwards?" Short).

Science spine (research 2026-12-28, claim tables in scripts/_b13_nospin_claims.md):
  * Oceans: Witold Fraczek, Esri ArcUser 2010 (8 km water bulge, equatorial megacontinent, two polar oceans, north 1,400 m higher).
  * Sudden stop: Space.com / Astronomy (winds "scour the surface clean"; poles least affected). Speeds = 1,670 km/h x cos(latitude).
  * Magnetic field: W. Bruce Banerdt (JPL) in Astronomy: spin organises the dynamo, heat drives it. Said as probable, not certain.
  * Twist: the Moon's tides steal the spin (~2 ms a century, Sci Am); lock at ~47 days (EarthSky); the Sun ends it first (Sci Am).
  * 2026: leap second retired by the CGPM vote of 15 Oct 2026 (Smithsonian); ~70-year inner-core wobble (Zhang & Dumberry, Nature 2026).
  * Backwards: Mikolajewicz et al. 2018, Earth System Dynamics (MPI-ESM, 6,990 simulated years). One model.
Scene prefix ns13_ = scenes_b13_nospin.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label, spin=1.0, sea=None):
    return dict(key=key, scene="ns13_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label, spin=spin, sea=spin if sea is None else sea))

L1 = [
    dict(key="hook", scene="ns13_hook", sfx=[("whoosh", "L1+0.0"), ("click", "L2+0.7")], lines=[
        "You feel like you're sitting still. You're not. The ground under you is racing east, and it's taking you along.",
        "At the equator, it does about one thousand, six hundred and seventy kilometres an hour. That's faster than sound.",
        "So what if, one day, it simply stopped?"], hold=0.2),
    dict(key="title", scene="ns13_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF EARTH", l2="STOPPED SPINNING?")),
    dict(key="rules", scene="ns13_rules", sfx=[("boom", "L0+0.7"), ("whoosh", "L1+0.3"), ("click", "L5+0.6")], lines=[
        "We're going to do this twice. First, the impossible way. The whole planet stops in a single second.",
        "Then the gentle way, with the spin fading out, like a wheel running down.",
        "The first one makes a mess. The second one redraws the map of the world.",
        "Neither is about to happen. Spinning things keep spinning, unless something pushes on them. And Earth holds a ridiculous amount of spin.",
        "By our rough math, the energy in it matches all the sunlight that hits this planet in almost thirty-nine thousand years.",
        "So, seatbelts on. Let's pull the brake."]),
    card("c1", "THE SUDDEN STOP", "WAY ONE", 0.0, 1.0),
    dict(key="speed", scene="ns13_speed", sfx=[("whoosh", "L1+0.05"), ("pop", "L2+0.4"), ("pop", "L3+0.1"), ("pop", "L3+0.45"), ("pop", "L3+0.62"), ("whoosh", "L5+0.5")], lines=[
        "Here's the trouble with stopping the ground. Nobody told you to stop.",
        "When a bus brakes hard, you lurch forward. Same thing here. Except the bus is a planet, and forward is east.",
        "How fast you leave depends on where you're standing. In Singapore, you get the full one thousand, six hundred and seventy.",
        "In New York, it's about one thousand, two hundred and seventy. In London, one thousand and forty. In Reykjavik, seven hundred and thirty, a little slower than an airliner.",
        "The reason is simple. Everyone does one lap a day, but the closer you are to a pole, the shorter your lap.",
        "And no, you wouldn't fly off into space. Orbit takes about twenty-eight thousand kilometres an hour. Your trip is short, and mostly sideways."]),
    dict(key="air", scene="ns13_air", sfx=[("whoosh", "L0+0.0"), ("whoosh", "L2+0.1"), ("pop", "L3+0.6"), ("click", "L5+0.5")], lines=[
        "The air was moving with the ground, too, and it doesn't stop either. Astronomy magazine says the wind would scour the surface clean.",
        "The strongest gust ever measured, outside a tornado, was four hundred and eight kilometres an hour. At the equator, this would be about four times that.",
        "Then comes the sea. It keeps sliding east, so it piles up against the west coasts of the Americas, Europe, and Africa.",
        "So who has the best day? Probably the crew at the South Pole.",
        "Right at the Pole, the ground isn't racing anywhere. It just turns on the spot, once a day. When it stops, a cup of tea stays in its cup.",
        "They'd still have some strange weather on the way. But at first, they might only notice that the Sun has stopped circling the sky."]),
    card("c2", "THE GENTLE STOP", "WAY TWO", 0.6),
    dict(key="slow", scene="ns13_slow", sfx=[("whoosh", "L0+0.0"), ("click", "L2+0.2"), ("pop", "L3+0.1"), ("whoosh", "L4+0.5")], lines=[
        "Right. Let's rewind, and do it nicely. This time, the spin fades away over thirty years.",
        "You'd never feel the brakes. By our rough math, it's millions of times gentler than a car stopping at the lights.",
        "But you'd notice the days. First, they last thirty hours. Then a week. Then the calendar gives up.",
        "When the spin hits zero, one day lasts exactly one year. About six months of light, then about six months of dark.",
        "And here's the strange part. The Sun now rises in the west. The only motion left is Earth's own trip around the Sun.",
        "The stars freeze as well. Whatever is over your house at that moment stays there for good.",
        "One place would barely notice. The South Pole already gets just one sunrise a year. Nobody there would even need a new clock."]),
    card("c3", "THE OCEANS LEAVE", "SPIN: ZERO", 0.12),
    dict(key="ocean", scene="ns13_ocean", sfx=[("pop", "L1+0.75"), ("whoosh", "L3+0.4"), ("rumble", "L4+0.3"), ("whoosh", "L6+0.0")], lines=[
        "But the sky isn't the big story. Watch the water.",
        "Spinning throws things outwards. It even lifts you a little. At the equator, a seventy-kilo person would weigh about two hundred and forty grams more without it.",
        "It lifted the whole planet, too. The equator sits about twenty-one kilometres farther from Earth's centre than the poles do.",
        "And it heaps up the sea. Witold Frah-chek, at the mapping company Esri, puts that bulge of water at about eight kilometres high. Take the spin away, and it slides toward the poles.",
        "He modelled where it would go. First, it creeps over northern Canada and Siberia. Then it takes nearly all of Canada, Europe, and Russia. In the south, Antarctica goes under.",
        "Meanwhile, the tropics drain. The seafloor rises out of the waves, and land joins up with land.",
        "In the end, there's one giant continent, wrapped around the middle of the planet, with an ocean at each end. The two never meet. The northern one sits about one thousand, four hundred metres higher.",
        "Quick favour, while the planet's standing still. If you're enjoying this, hit like and subscribe. It really helps the channel."],
        opts=dict(cta=7)),
    dict(key="mega", scene="ns13_mega", sfx=[("pop", "L1+0.4"), ("whoosh", "L2+0.4")], lines=[
        "You could walk around the world. You'd only have to dodge the deepest trenches, which would still hold inland seas.",
        "But don't pack for the beach. Mount Chimborazo, in Ecuador, would stand more than thirteen thousand, six hundred metres above the new sea level.",
        "By the same sums, an old beach town on the equator ends up about seven kilometres in the sky. That's higher than Everest base camp.",
        "And the air would follow the water. By our rough math, the tropics would keep less than half the air they have today.",
        "So the comfortable places are two thin coastlines. One runs near today's Mediterranean, and one near southern Australia. In between is mountain air. Beyond them is open sea."]),
    card("c4", "LIFE ON A STOPPED EARTH", "HALF DAY, HALF NIGHT", 0.0),
    dict(key="life", scene="ns13_life", sfx=[("whoosh", "L0+0.3"), ("pop", "L1+0.5"), ("whoosh", "L4+0.4")], lines=[
        "Now, the weather. Today, Earth's spin bends moving air sideways. That's the Coriolis effect, and it's what makes hurricanes turn.",
        "No spin, no bend. So, no hurricanes. You can cancel the whole season. That's the good news.",
        "The bad news is the temperature. Six months of sunshine bakes the ground. Six months of darkness freezes it.",
        "The wind would try to even things out, carrying heat from the day side to the night side. How well it would work, nobody knows.",
        "So could you live there? Maybe, if you kept moving. At the equator, sunset would creep along at about four and a half kilometres an hour.",
        "That's walking pace. You could live in one long, golden evening. You'd just never be allowed to sit down."]),
    dict(key="field", scene="ns13_field", sfx=[("pop", "L1+0.5"), ("whoosh", "L2+0.6")], lines=[
        "Then there's a question that scientists still argue about. Would Earth lose its magnetic shield?",
        "The field comes from molten metal, churning in the outer core. And it's mostly heat that does the churning, not the spin.",
        "But the spin keeps it tidy. It lines up the swirls, so their fields add together. Without it, one NASA scientist explains, they'd mostly cancel out.",
        "So the big, tidy shield would probably go. Put that one down as likely, not certain."]),
    card("c5", "THE SPIN THIEF", "THE TWIST", 1.0),
    dict(key="thief", scene="ns13_thief", sfx=[("whoosh", "L1+0.0"), ("pop", "L2+0.6"), ("click", "L3+0.75"), ("rumble", "L5+0.1")], lines=[
        "And now, the twist. Earth's spin really is being stolen. You've even seen the thief.",
        "It's the Moon. Its gravity raises the tides, and the tides drag on the turning planet. Every century, the day gets about two thousandths of a second longer.",
        "The stolen spin isn't lost. It goes to the Moon, which uses it to drift away from us, by nearly four centimetres a year.",
        "So will the Moon stop us completely? No. The drag fades once Earth turns only as fast as the Moon goes around. Then the two lock together, with a day about forty-seven of our days long.",
        "From one half of Earth, the Moon would hang in the sky forever. From the other half, you'd never see it at all.",
        "Except we'd never get that far. In about a billion years, the brightening Sun should boil the oceans away. Without them, most of the drag goes too. The Sun runs out of patience first."]),
    dict(key="clock", scene="ns13_clock", sfx=[("click", "L0+0.5"), ("pop", "L1+0.5"), ("click", "L3+0.5")], lines=[
        "Lately, though, Earth has been teasing us. Since about twenty twenty, it has actually sped up a little. In July twenty twenty-five, some days ended more than a millisecond early.",
        "The Moon hasn't let go. A study in Nature, in twenty twenty-six, says slow wobbles in the day, over about seventy years, come from the inner core tugging on the rock above.",
        "That was a real headache for the people who run the world's clocks. For decades, they'd added leap seconds, to wait for a slowing Earth. Now they faced taking one away.",
        "Nobody had ever tried that. So in October twenty twenty-six, they voted to drop the leap second, and let clocks drift by up to an hour instead. The next fix may not be needed for hundreds of years."]),
    dict(key="outro", scene="ns13_outro", sfx=[("whoosh", "L1+0.0"), ("pop", "L2+0.4")], lines=[
        "So the next time you feel like you're sitting still, remember what you're riding. A wheel that has been turning for four and a half billion years.",
        "It's the reason you get mornings. It's even the reason the sea stays where it is.",
        "But if it did stop, where would you live? The northern shore, the southern shore, or walking after the sunset? Tell me in the comments."], hold=2.0),
]
L1_CH = [("hook", "You're moving right now"), ("rules", "Two ways to stop a planet"), ("c1", "The sudden stop"), ("air", "Wind, sea and the safest place"),
         ("c2", "The gentle stop: one day = one year"), ("c3", "The oceans run to the poles"), ("mega", "One continent around the equator"),
         ("c4", "Living on a stopped Earth"), ("field", "Would the magnetic field survive?"), ("c5", "The twist: the Moon is stealing our spin"),
         ("clock", "The end of the leap second"), ("outro", "Where would you live?")]

S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="ns13_short", lines=["If Earth stopped spinning, the oceans would leave."], sfx=[("whoosh", 0.6)], opts=dict(seq=["s_leave"], hook="THE OCEANS WOULD LEAVE")),
    dict(key="a2", scene="ns13_short", lines=["Earth's spin throws water outwards. It holds up a bulge of sea, about eight kilometres high, around the equator."], sfx=[("pop", 2.6)], opts=dict(seq=["s_bulge"], badge="THE BULGE")),
    dict(key="a3", scene="ns13_short", lines=["Let the spin fade away, and all that water slides toward the poles."], sfx=[("whoosh", 1.6)], opts=dict(seq=["s_slide"], badge="SPIN: FADING")),
    dict(key="a4", scene="ns13_short", lines=["In one mapping model, it covers nearly all of Canada, Europe, and Russia.", "Like and subscribe for more what-ifs."], sfx=[("rumble", 1.0)], opts=dict(seq=["s_north"], cta=1, badge="THE NORTH GOES UNDER")),
    dict(key="a5", scene="ns13_short", lines=["But the tropics drain dry. One giant continent wraps right around the middle of the planet."], sfx=[("whoosh", 0.6)], opts=dict(seq=["s_mega"], badge="ONE MEGACONTINENT")),
    dict(key="a6", scene="ns13_short", lines=["Just bring oxygen. An old beach town on the equator could end up about seven kilometres above the new sea."], sfx=[("pop", 2.6)], opts=dict(seq=["s_high"], badge="THE CATCH")),
    dict(key="a7", scene="ns13_short", lines=["And one day would last a whole year, with the Sun rising in the west. Full story on the channel."], sfx=[("whoosh", 0.0)], hold=1.2, opts=dict(seq=["s_year"], badge="FULL VIDEO ON THE CHANNEL")),
]
S2 = [  # standalone: backwards
    dict(key="h1", scene="ns13_short", lines=["If Earth spun backwards, the Sun would rise in the west. And that's the boring part."], sfx=[("whoosh", 0.4)], opts=dict(seq=["b_west"], hook="SUNRISE IN THE WEST")),
    dict(key="h2", scene="ns13_short", lines=["In twenty eighteen, scientists tried it in a climate model. Same planet, same Sun, opposite spin, for almost seven thousand simulated years."], sfx=[("click", 2.2)], opts=dict(seq=["b_model"], badge="REAL STUDY · 2018")),
    dict(key="h3", scene="ns13_short", lines=["The trade winds flipped, and the rain moved with them. The Sahara turned green."], sfx=[("whoosh", 0.4), ("pop", 3.4)], opts=dict(seq=["b_sahara"], badge="GREEN SAHARA")),
    dict(key="h4", scene="ns13_short", lines=["But the biggest deserts on Earth were now in southern Brazil and Argentina.", "Like and subscribe before the wind changes."], sfx=[("whoosh", 1.0)], opts=dict(seq=["b_brazil"], cta=1, badge="NEW DESERTS")),
    dict(key="h5", scene="ns13_short", lines=["Western Europe froze harder, with winter sea ice stretching down toward the Bay of Biscay."], sfx=[("pop", 2.4)], opts=dict(seq=["b_ice"], badge="COLDER EUROPE")),
    dict(key="h6", scene="ns13_short", lines=["The Atlantic's great overturning current collapsed. A strong one started up in the Pacific instead."], sfx=[("whoosh", 2.8)], opts=dict(seq=["b_moc"], badge="OCEANS SWAP JOBS")),
    dict(key="h7", scene="ns13_short", lines=["Overall, the backwards world had about a quarter less desert. It's only one model, though."], sfx=[("pop", 2.0)], opts=dict(seq=["b_less"], badge="ONE MODEL'S ANSWER")),
    dict(key="h8", scene="ns13_short", lines=["But what if Earth stopped turning completely? Full story on the channel."], sfx=[("click", 1.6)], hold=1.2, opts=dict(seq=["b_stop"], badge="FULL VIDEO ON THE CHANNEL")),
]

VIDEOS = {"b13_nospin": L1, "short_b13_nospin": S1, "short_b13_backwards": S2}
CHAPTERS = {"b13_nospin": L1_CH}
MUSIC = {"b13_nospin": "ns13_wheel", "short_b13_nospin": "ns13_wheel_s", "short_b13_backwards": "ns13_back_s"}
MUSIC_PRESETS = {
    # wheel: a turning D dorian figure, warm and woody; the backwards one walks the other way, brighter, in G
    "ns13_wheel": dict(chords=[[50, 57, 60, 65], [48, 55, 60, 64], [43, 50, 59, 62], [45, 52, 60, 64]], bar=7.2, step=0.45, bright=0.6),
    "ns13_wheel_s": dict(chords=[[50, 57, 60, 65], [48, 55, 60, 64], [43, 50, 59, 62], [45, 52, 60, 64]], bar=3.6, step=0.225, bright=0.9),
    "ns13_back_s": dict(chords=[[43, 50, 59, 62], [52, 59, 64, 67], [48, 55, 60, 67], [50, 57, 62, 66]], bar=4.0, step=0.25, bright=0.95),
}
TTS_MAP = {
    "one thousand, six hundred and seventy kilometres an hour": "1,670 km/h",
    "one thousand, six hundred and seventy": "1,670",
    "almost thirty-nine thousand years": "almost 39,000 years",
    "one thousand, two hundred and seventy": "1,270",
    "one thousand and forty": "1,040",
    "seven hundred and thirty": "730",
    "twenty-eight thousand kilometres an hour": "28,000 km/h",
    "four hundred and eight kilometres an hour": "408 km/h",
    "over thirty years": "over 30 years",
    "thirty hours": "30 hours",
    "seventy-kilo": "70-kilo",
    "two hundred and forty grams": "240 grams",
    "twenty-one kilometres": "21 kilometres",
    "Frah-chek": "Fraczek",
    "one thousand, four hundred metres": "1,400 metres",
    "thirteen thousand, six hundred metres": "13,600 metres",
    "forty-seven of our days": "47 of our days",
    "October twenty twenty-six": "October 2026",
    "in twenty twenty-six": "in 2026",
    "July twenty twenty-five": "July 2025",
    "Since about twenty twenty": "Since about 2020",
    "over about seventy years": "over about 70 years",
    "In twenty eighteen": "In 2018",
    "almost seven thousand simulated": "almost 7,000 simulated",
}
