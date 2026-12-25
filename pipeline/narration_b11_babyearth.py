"""Batch 11 EARTH topic (owner's backlog: "a fast-spinning early Earth with few-hour days") + one HAPPENING NOW Short.

  b11_babyearth       : What If You Visited Earth 4 Billion Years Ago? A five-stop time-travel tour of the Hadean.
                        Jack Hills zircons ~4.4 Ga (Valley et al. 2014 atom probe); giant-impact hypothesis (NASA); early day length is
                        MODEL-DEPENDENT (≈2.5 h Lock/Caltech model ... ≈4-6 h others) and said so; faint young Sun ≈3/4 as bright (NASA GSFC);
                        Late Heavy Bombardment presented as a live debate (Chang'e-6 farside impact melts, Zhang et al., Science Advances,
                        July 2026); first continents + subduction-like processes >4 Ga AND stagnant lid elsewhere (Valley et al., Nature,
                        4 Feb 2026, "Contemporaneous mobile- and stagnant-lid tectonics on the Hadean Earth"); twist: habitable long before
                        the oldest accepted fossils (~3.5 Ga) + LUCA ≈4.2 Ga (Moody et al. 2024, one estimate).
  short_b11_babyearth : teaser, the few-hour day (Meyers & Malinverno 2018: 1.4 Ga day just over 18 h; NASA LLR 3.8 cm/yr).
  short_b11_closemoon : standalone, a Moon at half its distance (our rough math: 2x wider, ~4x brighter, ~8x tide-raising force
                        (NOAA inverse cube), month ~9.7 d (Kepler), no annular eclipses); Roche limit ~19,900 km (NASA via Sky at Night).
  short_b11_baja      : HAPPENING NOW. Gianni, He, Becker & Faccenna, Science (29 Oct 2026; news 5-18 Dec 2026): western Pacific double
                        subduction near Japan, >9,000 km away, may have sped up the Gulf of California rift that began ~12 Ma.
                        The press release's "accelerated by 30 to 80 million years" is muddled (that is the TYPICAL duration of such rifts),
                        so we only say: such rifts often take 30-80 Myr; this one took roughly 6-13 Myr. Baja now moves NW ~5 cm/yr
                        (USGS 46 mm/yr Pacific-NA; Antonelis et al. 1999 50 mm/yr at the Gulf mouth).
Scene prefix be11_ = scenes_b11_babyearth.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9
TH = "Thay-uh"
CE6 = "Chahng-uh Six"

def card(key, text, label, scene="be11_card", age=None):
    return dict(key=key, scene=scene, lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label, age=age))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="be11_hook", lines=[
        "The oldest known pieces of Earth are crystals smaller than a grain of sand. Some are about four point four billion years old.",
        "They're called zircons, and they come from a range of hills in Western Australia. Tiny time capsules, from a world almost nobody can picture.",
        "A world with a giant Moon, days just hours long, and not one breath of oxygen.",
        "So what if you could go there? What if you visited Earth four billion years ago?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="be11_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)],
         opts=dict(l1="WHAT IF YOU VISITED", l2="EARTH 4 BILLION YEARS AGO?")),
    card("c0", "A CRYSTAL TIME CAPSULE", "THE CLUE", age=4.4),
    dict(key="zircon", scene="be11_zircon", lines=[
        "First, the clue that makes this trip possible.",
        "Zircon is a tough little mineral. It survives erosion, heat and pressure that destroy almost everything else.",
        "When a zircon crystal grows, it traps a little uranium. Over time, that uranium decays into lead at a steady, known rate. So the mix of lead and uranium works like a clock.",
        "In the Jack Hills of Western Australia, some grains tick back about four point four billion years. That's only about a hundred and sixty million years after the Solar System began.",
        "In twenty fourteen, a team led by geologist John Valley, at the University of Wisconsin–Madison, confirmed that age by mapping single atoms inside one grain.",
        "And the crystals carry more than a date. Their chemistry suggests the planet had already cooled enough for liquid water. Valley calls them tiny time capsules."]),
    card("c1", "THE RULES", "BEFORE WE GO", age=4.54),
    dict(key="rules", scene="be11_rules", lines=[
        "Here are the rules. You get a time machine, a spacesuit, and five stops.",
        "Earth is about four and a half billion years old. Squeeze all of that history into a single day, and by our rough math, every human who ever lived shows up in the last six seconds before midnight.",
        "Our first stop is just after the stroke of midnight.",
        "Everything you'll see comes from rocks, crystals, Moon samples and computer models. And where scientists still argue, I'll tell you."]),
    card("c2", "THE CRASH", "STOP 1 · ≈4.5 BILLION YEARS AGO", age=4.5),
    dict(key="impact", scene="be11_impact", lines=[
        "Stop one. You park your time machine far out in space, and wait. Good call.",
        f"Baby Earth is already here, but it has company. A world about the size of Mars, which scientists call {TH}, is heading straight for it.",
        "This is the giant-impact hypothesis, the leading explanation for where our Moon came from. NASA puts it around four and a half billion years ago.",
        "The crash melts huge parts of both worlds, and blasts molten rock and vapour into orbit. One simulation, by NASA and Durham University, suggests a moon could have formed from that debris within just hours.",
        "Down below, Earth is likely covered in a glowing ocean of magma. There's no ground to stand on. So you stay up here, and fast-forward."],
         sfx=[("boom", "L3+0.05")]),
    card("c3", "A GIANT MOON", "STOP 2 · THE NEW SKY", age=4.45),
    dict(key="moon", scene="be11_moon", lines=[
        "Stop two. Earth has cooled enough to grow a thin, dark crust, and you can finally look up.",
        "The Moon is enormous. NASA says it formed much closer to Earth than it is now. Some models start it just a few Earth-radii away, more than ten times closer than today.",
        "Today, you can hide the full Moon behind your little fingertip at arm's length. By our rough math, ten times closer, you'd need about three fingers.",
        "And Earth is spinning fast. A day may have lasted just a few hours. Models disagree on exactly how few: estimates range from about two and a half hours to around six.",
        "So the Sun races across the sky. Sleep for eight hours, and you could miss more than one sunrise.",
        "With the Moon so close, the tides are huge. The force that raises tides grows with the cube of closeness. So by our rough math, ten times closer means about a thousand times stronger.",
        "Those tides act like a brake. Ever since, they've been slowing Earth's spin, and pushing the Moon farther away."]),
    card("c4", "TOUCHDOWN", "STOP 3 · ≈4.4 BILLION YEARS AGO", age=4.4),
    dict(key="land", scene="be11_land", lines=[
        "Stop three. You land on the world the zircons came from.",
        "Keep your helmet on. There's almost no free oxygen in the air. Scientists think it was mostly nitrogen and carbon dioxide, though the exact mix is still debated.",
        "Breathable air won't arrive for about two billion years.",
        "The Sun looks familiar, but it's weaker. NASA scientists say the young Sun shone with only about three-quarters of today's brightness.",
        "With a Sun that weak, Earth should have frozen solid. Yet the zircons hint at liquid water. Scientists call this the faint young Sun paradox. A thick blanket of greenhouse gases is one leading idea.",
        "What colour is the sky? Honestly, nobody knows. It depends on the air, and that air is long gone.",
        "Around you: dark volcanic rock, steaming shores, and an ocean that may cover most of the planet.",
        "And no life that anyone has found. Not yet.",
        "Before the next stop, a small request: if you're enjoying this trip, a like and a subscribe really help the channel."],
         opts=dict(cta=8)),
    card("c5", "INCOMING", "STOP 4 · ROCKS FROM THE SKY", age=4.1),
    dict(key="bomb", scene="be11_bomb", lines=[
        "Stop four. Watch the sky. Space rocks were far more common back then, leftovers from building the planets.",
        "For decades, the story was the Late Heavy Bombardment: a sudden storm of impacts about three point nine billion years ago. Much of the evidence came from Moon rocks collected by the Apollo missions.",
        "But that may be a sampling problem. Many of those rocks could have been splashed out by one giant impact, which would make one age look far more common than it really was.",
        f"In twenty twenty-four, China's {CE6} mission brought back the first rocks from the far side of the Moon. This July, a team reported the ages of twenty-eight bits of impact-melted rock.",
        "They're spread from about four point three to one point one billion years old, with no pile-up at three point nine.",
        "So maybe there was no single storm, just a long, slowly fading rain of impacts. Other scientists say one landing site isn't enough to decide. The debate is very much alive.",
        "Either way, you'd want a sturdy roof."],
         sfx=[("boom", "L0+0.6")]),
    card("c6", "THE FIRST CONTINENTS", "STOP 5 · OVER 4 BILLION YEARS AGO", age=4.2),
    dict(key="cont", scene="be11_cont", lines=[
        "Stop five: is there any land to stand on?",
        "This February, John Valley's team published new results in the journal Nature. They measured trace elements in Jack Hills zircons, one tiny grain at a time.",
        "Most of those grains don't look like they came straight from the mantle. Their chemistry looks like continental crust, made above a zone where surface rock was sinking back into the planet.",
        "Here's how that works. Wet rock gets dragged down and releases its water. That water helps melt rock into granite. And granite is light. It floats, and builds land that stands above the sea.",
        "Valley calls it evidence for the first continents and mountain ranges, more than four billion years ago. But he says it probably wasn't plate tectonics as we know it today.",
        "And zircons from South Africa tell a different story. They look like they formed under a still, unbroken shell of crust, what geologists call a stagnant lid.",
        "So baby Earth may have been a patchwork: busy in some places, quiet in others."]),
    card("c7", "FAST FORWARD", "4 BILLION YEARS → TODAY", age=0.0),
    dict(key="fast", scene="be11_fast", lines=[
        "Now hold on tight. Let's fast-forward to the present.",
        "About three and a half billion years ago: the oldest widely accepted fossils. Mats of microbes, preserved in rock.",
        "About two point four billion years ago: the Great Oxidation Event. Oxygen made by microbes finally builds up in the air.",
        "Around that time, one study suggests, iron in the water may even have tinted the oceans green.",
        "One point four billion years ago, a day lasted just over eighteen hours, according to one study of ancient rock layers.",
        "And today, lasers bounced off mirrors left on the Moon show it's still drifting away, about three point eight centimetres a year. Our days are still getting longer. Just very, very slowly."],
         sfx=[("whoosh", "L0+0.5")]),
    dict(key="twist", scene="be11_twist", lines=[
        "But here's the twist. Life might be far older than its oldest fossils.",
        "If the zircons are right, Earth had liquid water, and maybe land, more than four billion years ago. Valley suggests the surface could have been habitable for around eight hundred million years before the oldest fossils we accept.",
        "There's no fossil evidence from that gap. And he says plainly that his work doesn't tell us when life began.",
        "But another clue points the same way. In twenty twenty-four, a team led by Edmund Moody at the University of Bristol compared genes across living things. Their estimate: the last common ancestor of all life today lived about four point two billion years ago.",
        "If they're right, life wasn't a latecomer. It may have started almost as soon as the planet allowed it. Maybe even under that giant Moon."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="be11_end", lines=[
        "So visiting Earth four billion years ago means a helmet you can never take off, a Moon that fills the sky, days just hours long, and rocks falling from above.",
        "If you could stop at one moment in Earth's history, which would you choose? Tell me in the comments."],
         hold=1.6, opts=dict(q="WHICH STOP WOULD YOU PICK?")),
]
L1_CH = [("hook", "The oldest crystals on Earth"), ("c0", "A crystal time capsule"), ("c1", "The rules"),
         ("c2", "Stop 1: the giant impact"), ("c3", "Stop 2: a giant Moon and a few-hour day"), ("c4", "Stop 3: touchdown"),
         ("c5", "Stop 4: rocks from the sky"), ("c6", "Stop 5: the first continents"), ("c7", "Fast forward to today"),
         ("twist", "Was life there all along?"), ("outro", "Which stop would you pick?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form: the few-hour day
    dict(key="a1", scene="be11_hook", lines=["Your day hasn't always been twenty-four hours."],
         opts=dict(mode="short", hook="NOT ALWAYS 24 HOURS"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="a2", scene="be11_impact", lines=["About four and a half billion years ago, a Mars-sized world likely smashed into baby Earth. The debris became our Moon."],
         opts=dict(seq=["crash"], badge="≈4.5 BILLION YEARS AGO"), sfx=[("boom", "L0+0.55")]),
    dict(key="a3", scene="be11_moon", lines=["Afterwards, Earth spun much faster. Models disagree on how fast, but a day may have lasted just two and a half to six hours."],
         opts=dict(seq=["day"], badge="A DAY: ≈2.5–6 HOURS?")),
    dict(key="a4", scene="be11_moon", lines=["The Moon was much closer then, and looked enormous. Its tides have been braking Earth's spin ever since.",
                                           "Like and subscribe for more Earth science."],
         opts=dict(seq=["sky"], cta=1, badge="TIDES = A BRAKE")),
    dict(key="a5", scene="be11_fast", lines=["One study found that one point four billion years ago, a day lasted just over eighteen hours."],
         opts=dict(seq=["day18"], badge="1.4 BILLION YEARS AGO")),
    dict(key="a6", scene="be11_fast", lines=["And it's still happening. The Moon drifts away about three point eight centimetres a year, and our days keep stretching, very slowly."],
         opts=dict(seq=["today"], badge="+3.8 CM A YEAR")),
    dict(key="a7", scene="be11_endshort", lines=["So what was baby Earth really like? Full story on the channel."], hold=1.4,
         opts=dict(top="VISIT EARTH 4 BILLION YEARS AGO?")),
]
S2 = [  # standalone: a Moon at half its distance
    dict(key="m1", scene="be11_close", lines=["What if the Moon were twice as close?"],
         opts=dict(mode="hook", hook="WHAT IF THE MOON WERE TWICE AS CLOSE?"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="m2", scene="be11_close", lines=["Billions of years ago, it was far closer. Today it's about three hundred and eighty-four thousand kilometres away."],
         opts=dict(mode="dist", badge="≈384,000 KM TODAY")),
    dict(key="m3", scene="be11_close", lines=["Halve that, and by our rough math, it looks twice as wide, and a full Moon shines about four times brighter."],
         opts=dict(mode="size", badge="2× WIDER · ROUGH MATH"), sfx=[("pop", "L0+0.5")]),
    dict(key="m4", scene="be11_close", lines=["Tides get serious. The force that raises them grows with the cube of closeness. Twice as close means about eight times stronger.",
                                            "Like and subscribe for more Moon what-ifs."],
         opts=dict(mode="tide", cta=1, badge="≈8× TIDAL FORCE")),
    dict(key="m5", scene="be11_close", lines=["The Moon would orbit faster too. A full Moon roughly every ten days."],
         opts=dict(mode="month", badge="A ≈10-DAY MONTH")),
    dict(key="m6", scene="be11_close", lines=["And no more ring-of-fire eclipses. The Moon would always cover the whole Sun, with room to spare."],
         opts=dict(mode="eclipse", badge="ALWAYS TOTAL")),
    dict(key="m7", scene="be11_close", lines=["But don't pull it too close. Within about twenty thousand kilometres, Earth's tides would start tearing it apart."],
         opts=dict(mode="roche", badge="ROCHE LIMIT ≈20,000 KM")),
    dict(key="m8", scene="be11_endshort", lines=["Want to see Earth when the Moon really was huge? Full story on the channel."], hold=1.4,
         opts=dict(top="VISIT EARTH 4 BILLION YEARS AGO?", look="close")),
]
S3 = [  # HAPPENING NOW: Japan's double subduction and Baja California
    dict(key="b1", scene="be11_baja", lines=["Twelve million years ago, a strip of Mexico began tearing away. A new study says part of the pull came from near Japan."],
         opts=dict(mode="hook", hook="JAPAN HELPED TEAR MEXICO APART?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="b2", scene="be11_baja", lines=["That strip is Baja California. The crack behind it became the Gulf of California."],
         opts=dict(mode="gulf", badge="BAJA CALIFORNIA")),
    dict(key="b3", scene="be11_baja", lines=["Near Japan, two subduction zones sink side by side. Their slabs pull the Pacific plate together."],
         opts=dict(mode="japan", badge="DOUBLE SUBDUCTION")),
    dict(key="b4", scene="be11_baja", lines=["In models published in Science, the extra pull raised the stress most clearly in one far-off place: Baja, over nine thousand kilometres away.",
                                           "Like and subscribe for more planet what-ifs."],
         opts=dict(mode="model", cta=1, badge="SCIENCE · 2026"), sfx=[("pop", "L0+0.75")]),
    dict(key="b5", scene="be11_baja", lines=["Rifts like this often take thirty to eighty million years to become an ocean. This one took roughly six to thirteen."],
         opts=dict(mode="speed", badge="A FAST RIFT")),
    dict(key="b6", scene="be11_baja", lines=["It's a model: a strong candidate, not proof. And Baja still moves northwest, about five centimetres a year. As fast as your fingernails grow."],
         opts=dict(mode="drift", badge="≈5 CM A YEAR")),
    dict(key="b7", scene="be11_endshort", lines=["So where will Baja end up? More what-ifs about our planet on the channel."], hold=1.6,
         opts=dict(top="WHERE WILL BAJA END UP?", look="baja")),
]

VIDEOS = {"b11_babyearth": L1, "short_b11_babyearth": S1, "short_b11_closemoon": S2, "short_b11_baja": S3}
CHAPTERS = {"b11_babyearth": L1_CH}
MUSIC = {"b11_babyearth": "be11_deeptime", "short_b11_babyearth": "be11_deeptime_s", "short_b11_closemoon": "be11_tide_s",
         "short_b11_baja": "be11_rift_s"}
MUSIC_PRESETS = {
    # deep time: slow, warm-then-cool C# minor/E major sway (magma to primordial sea), long bars
    "be11_deeptime": dict(chords=[[49, 56, 61, 64], [45, 52, 57, 64], [52, 59, 64, 68], [47, 54, 59, 66]], bar=8.8, step=0.55, bright=0.55),
    "be11_deeptime_s": dict(chords=[[49, 56, 61, 64], [45, 52, 57, 64], [52, 59, 64, 68], [47, 54, 59, 66]], bar=4.4, step=0.275, bright=0.85),
    # tide: silvery, rolling Ab lydian for the big-Moon Short
    "be11_tide_s": dict(chords=[[44, 51, 55, 62], [46, 53, 58, 62], [41, 48, 55, 60], [43, 50, 55, 62]], bar=4.2, step=0.2625, bright=0.9),
    # rift: dry, driving A dorian for the Baja Short
    "be11_rift_s": dict(chords=[[45, 52, 57, 59], [43, 50, 55, 62], [41, 48, 53, 60], [43, 50, 54, 59]], bar=3.6, step=0.18, bright=0.9),
}
TTS_MAP = {
    "Thay-uh": "Theia",
    "Chahng-uh Six": "Chang'e-6",
    "four point four billion": "4.4 billion",
    "four point two billion": "4.2 billion",
    "four point three to one point one billion": "4.3 to 1.1 billion",
    "three point nine billion": "3.9 billion",
    "at three point nine.": "at 3.9.",
    "two point four billion": "2.4 billion",
    "One point four billion": "1.4 billion",
    "one point four billion": "1.4 billion",
    "three point eight centimetres": "3.8 centimetres",
    "four and a half billion": "4.5 billion",
    "three and a half billion": "3.5 billion",
    "four billion years": "4 billion years",
    "about two billion years": "about 2 billion years",
    "a hundred and sixty million years": "160 million years",
    "eight hundred million years": "800 million years",
    "last six seconds": "last 6 seconds",
    "Sleep for eight hours": "Sleep for 8 hours",
    "about two and a half hours to around six": "about 2.5 hours to around 6",
    "two and a half to six hours": "2.5 to 6 hours",
    "ten times closer": "10 times closer",
    "a thousand times stronger": "1,000 times stronger",
    "just over eighteen hours": "just over 18 hours",
    "twenty-eight bits": "28 bits",
    "twenty-four hours": "24 hours",
    "three hundred and eighty-four thousand kilometres": "384,000 kilometres",
    "four times brighter": "4 times brighter",
    "eight times stronger": "8 times stronger",
    "every ten days": "every 10 days",
    "twenty thousand kilometres": "20,000 kilometres",
    "Twelve million years ago": "12 million years ago",
    "nine thousand kilometres": "9,000 kilometres",
    "thirty to eighty million years": "30 to 80 million years",
    "six to thirteen.": "6 to 13.",
    "five centimetres a year": "5 centimetres a year",
}

_SRC = "Sources are listed below; our own estimates are labelled as rough math."
META = {
    "b11_babyearth": dict(
        title="What If You Visited Earth 4 Billion Years Ago?",
        hook=("The oldest known pieces of Earth are Jack Hills zircons, about 4.4 billion years old. So what if you could visit the planet "
              "they came from? A five-stop tour of the Hadean: the giant impact that likely made the Moon, a Moon far closer than today, "
              "days only a few hours long (models disagree: roughly 2.5 to 6 hours), air with almost no oxygen, a fainter young Sun, "
              "a bombardment that new Chang'e-6 Moon samples (July 2026) are putting up for debate, and a February 2026 Nature study "
              "(Valley et al.) hinting at continents and crust recycling more than 4 billion years ago. Our own estimates are labelled as rough math."),
        tags=["early Earth", "Hadean", "Hadean Earth", "Jack Hills zircon", "zircon", "oldest rocks", "giant impact", "Theia",
              "Moon formation", "day length", "early Moon", "faint young Sun", "Late Heavy Bombardment", "Chang'e-6", "first continents",
              "plate tectonics", "origin of life", "LUCA", "geology", "Earth science", "what if"],
        hashtags="#whatif #science #earth", parent=None),
    "short_b11_babyearth": dict(
        title="Earth Once Had a Day Just Hours Long #shorts",
        hook=("After the giant impact that likely formed the Moon about 4.5 billion years ago, Earth spun far faster: models put the day at "
              "roughly 2.5 to 6 hours. The Moon's tides have been braking our spin ever since. One study (Meyers & Malinverno, PNAS 2018) "
              "found a day lasted just over 18 hours 1.4 billion years ago, and the Moon still recedes about 3.8 cm a year (NASA)."),
        tags=["day length", "early Earth", "Moon formation", "giant impact", "tides", "Earth's rotation", "lunar recession",
              "Hadean", "geology", "Earth science", "what if", "shorts"],
        hashtags="#shorts #science #earth", parent="b11_babyearth"),
    "short_b11_closemoon": dict(
        title="What If the Moon Were Twice as Close? #shorts",
        hook=("Halve the Moon's distance and, by our rough math, it looks twice as wide, a full Moon is about 4 times brighter, the "
              "tide-raising force is about 8 times stronger (it scales with the inverse cube of distance, NOAA), a month shrinks to about "
              "10 days, and ring-of-fire eclipses disappear. Bring it within the Roche limit (about 20,000 km) and tides would tear it apart."),
        tags=["Moon", "closer Moon", "tides", "Roche limit", "solar eclipse", "annular eclipse", "full moon", "lunar orbit",
              "space", "astronomy", "what if", "shorts"],
        hashtags="#shorts #space #moon", parent="b11_babyearth"),
    "short_b11_baja": dict(
        title="Japan Helped Tear Baja California From Mexico #shorts",
        hook=("A study in Science (Gianni, He, Becker & Faccenna; University of Texas at Austin with the Czech Academy of Sciences, GFZ and "
              "Roma Tre University; published 29 October 2026, widely covered in December) used global computer models to suggest that "
              "double subduction near Japan, more than 9,000 km away, added the pull that helped the Gulf of California rift open fast. "
              "It's a model-based candidate explanation, not proof. Baja still moves northwest about 5 cm a year (USGS)."),
        tags=["Baja California", "Gulf of California", "Sea of Cortez", "plate tectonics", "subduction", "double subduction", "Japan",
              "rift", "Pacific plate", "San Andreas", "geology", "Earth science", "shorts"],
        hashtags="#shorts #science #earth", parent="b11_babyearth", end_line="More what-ifs about our planet on the channel."),
}
