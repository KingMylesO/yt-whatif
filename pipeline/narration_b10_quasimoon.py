"""Batch 10 SPACE topic (happening now: Tianwen-2 samples Earth's quasi-moon Kamo'oalewa, CNSA, 5 Dec 2026):
What If You Stood on Earth's Quasi-Moon? (+ teaser Short and "What if you jumped on a tiny asteroid?" Short).

Our own arithmetic is always labelled "by our rough math" (assumed: a 20 m sphere, or 10 m for the tiny-rock Short, of solid
rock at 2,500 kg/m3; spin 28 min). The lunar origin is presented as a live debate: 2021 spectrum + 2024 Giordano Bruno idea
vs the 2026 Webb/ApJL result and a 2026 LL-chondrite preprint; the returning sample should settle it.
Scene prefix qm10_ = scenes_b10_quasimoon.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9
K = "Kah-moh-oh-ah-leh-vah"
TW = "Tyen-wen Two"

def card(key, text, label, scene="qm10_card"):
    return dict(key=key, scene=scene, lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="qm10_hook", lines=[
        "On December fifth, a spacecraft touched a rock that has been following Earth around the Sun for about a century.",
        f"It's called {K}. It's Earth's quasi-moon, and China's {TW} probe just grabbed a piece of it.",
        "It's only about twenty metres across. It spins once every twenty-eight minutes. And some scientists think it's a broken-off chip of our own Moon.",
        "So what if you went there? What if you stood on Earth's quasi-moon?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="qm10_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF YOU STOOD ON", l2="EARTH'S QUASI-MOON?")),
    card("c0", "A ROCK THAT FOLLOWS US", "THE NEWS · 5 DEC 2026"),
    dict(key="news", scene="qm10_news", lines=[
        "First, what actually happened.",
        f"{TW} launched in May twenty twenty-five, and reached {K} this summer, after a trip of about four hundred days.",
        "On December fifth, Beijing time, it came down to the surface. China's space agency says it collected samples, using brushes and bursts of gas to kick loose material into a collector. Then it climbed away again. A camera on board filmed the whole thing.",
        "Japan and the United States have brought home asteroid samples before. But China's space agency says this is the smallest world anyone has ever sampled. And no spacecraft had ever touched one of Earth's quasi-moons.",
        "What we don't know yet is how much it collected. Officials haven't said.",
        f"The probe stays until April. Then it heads home, and drops its sample capsule to Earth late in twenty twenty-seven. After that, the main spacecraft flies on to a comet-like object in the asteroid belt, called three-eleven P."]),
    card("c1", "WHAT IS A QUASI-MOON?", "THE ORBIT"),
    dict(key="orbit", scene="qm10_orbit", lines=[
        f"So what is a quasi-moon? Here's the strange part. {K} doesn't orbit Earth at all.",
        "It orbits the Sun, and its year is almost exactly as long as ours.",
        "For about half of each year, it's a little closer to the Sun than we are, so it pulls ahead. For the other half, it's a little farther out, so it falls behind.",
        "Seen from Earth, that makes it trace a lazy loop around us, once a year. Like a dancer circling a partner, without ever touching.",
        "NASA says it never comes closer than about thirty-eight times the Moon's distance, or wanders farther than about a hundred. When the sample was taken, it was roughly twenty million kilometres from us.",
        "Calculations suggest it has been dancing with us for about a century, and it should keep it up for centuries more.",
        "It was discovered in April twenty sixteen, by the Pan-Stars telescope in Hawaii.",
        "Even its name fits. It comes from a Hawaiian chant, and it refers to a celestial object that oscillates, like its path in our sky."]),
    card("c2", "SMALLER THAN WE THOUGHT", "THE RULES"),
    dict(key="rules", scene="qm10_rules", lines=[
        f"Now the what-if. You arrive in a spacesuit, right next to {TW}. The rules: real physics, the newest measurements, and our own rough math.",
        "And the newest measurements shrank it. From Earth, telescopes had suggested it was somewhere between forty and a hundred metres across.",
        "The spacecraft's first close-up picture suggested about twenty. The Webb Space Telescope measured about eighteen, and its light suggests a stretched shape, maybe one and a half times longer than it is wide.",
        "So picture a rock roughly as long as a tennis court, floating in the dark.",
        "For our math, we'll call it twenty metres wide, made of solid rock, two and a half times as dense as water. That gives it a mass of about ten thousand tonnes. About the same as the Eiffel Tower."]),
    card("c3", "TOUCHDOWN", "STEP 1"),
    dict(key="land", scene="qm10_land", lines=[
        "Step one: touchdown. Mission control sends you to one of the poles. You'll see why soon.",
        "By our rough math, the pull of gravity here is less than a millionth of Earth's.",
        "On the Moon, you'd still weigh about a sixth of what you weigh at home. Here, if you weigh seventy kilograms on Earth, you'd weigh about as much as two grains of rice do on Earth.",
        "Let go of a glove at shoulder height, and it drifts down so slowly that it takes about eleven minutes to land."]),
    card("c4", "DON'T JUMP", "STEP 2"),
    dict(key="jump", scene="qm10_jump", lines=[
        "Step two: you want to look around. Carefully.",
        "Escape speed is how fast you need to go to leave a world for good. On Earth, it's about eleven kilometres per second.",
        "Here, by our rough math, it's just over one centimetre per second. About a fingernail's width, each second.",
        "A normal jump on Earth leaves the ground at around two and a half metres per second. Here, that's about two hundred times escape speed.",
        "You wouldn't come back down. You'd drift away into your own orbit around the Sun, close to the rock, but never touching it again.",
        "This has happened to a robot. In twenty oh-five, Japan's Hayabusa spacecraft released a tiny hopping lander called Minerva near the asteroid Ee-toh-kah-wa. It was let go too high, and it's believed it simply floated off into space.",
        "And Ee-toh-kah-wa is more than five hundred metres long, far bigger than your rock. So you move like a climber on a cliff: always one hand on the rock.",
        "Before the next step, a quick favour: if you're enjoying this trip, tap like and subscribe. It really helps the channel."],
         opts=dict(cta=7)),
    card("c5", "THE SPIN", "STEP 3"),
    dict(key="spin", scene="qm10_spin", lines=[
        f"Step three: the spin. {K} turns once about every twenty-eight minutes.",
        "Bigger asteroids that are loose piles of rubble can't spin faster than about once every two point two hours, or they'd fly apart. So this one is probably a single solid chunk, or held together by something stronger than its gravity.",
        "Now do the math at its equator. Just from the spin, you'd be moving at almost four centimetres per second. That's about three times escape speed.",
        "And the outward fling from the spin would be about twenty times stronger than the rock's gravity.",
        "So at the equator, nothing loose stays put. Dust, pebbles, gloves, you. Let go, and you're flung off into space.",
        "Only near the poles does gravity win. That's why we landed you there.",
        "The real rock isn't a perfect ball, so the numbers change from place to place. And it makes the probe's job harder: it had to match that spin before it could touch the surface."]),
    card("c6", "A 28-MINUTE DAY", "STEP 4"),
    dict(key="day", scene="qm10_day", lines=[
        "Step four: you stay for a whole day. It won't take long.",
        "Anywhere the Sun rises and sets here, sunrise to sunrise takes about twenty-eight minutes. Sleep for eight hours, and you'd miss about seventeen sunrises.",
        "The horizon is right there. On a ball twenty metres wide, by our rough math, you'd see only about six metres before the ground curves away.",
        "There's no air, so the sky stays black, even in full sunlight. And the stars wheel overhead fast enough to watch them move. About thirteen degrees every minute.",
        "With no air, nothing shields the ground. The solar wind and tiny impacts slowly change the colour of the rock. Scientists call it space weathering, and it's one reason this rock is so hard to identify."]),
    card("c7", "WHERE'S HOME?", "STEP 5"),
    dict(key="home", scene="qm10_home", lines=[
        "Step five: look for home.",
        "Earth is out there, about twenty million kilometres away. That's around fifty times farther than the Moon is from us.",
        "By our rough math, Earth would look about fourteen times narrower than the full Moon does from home. Just a bright blue-white point.",
        "And beside it, about two Moon-widths away, a fainter grey dot: the Moon.",
        "The Sun, though, would look just about the same size as it does at home. You're circling it at almost exactly Earth's distance. That's the whole point of a quasi-moon.",
        "Back on Earth, nobody can see you. Your rock is so small and faint that big telescopes can only study it for a few weeks each April."]),
    dict(key="twist", scene="qm10_twist", lines=[
        "But here's the twist. The rock under your boots might be a piece of the Moon.",
        "In twenty twenty-one, a team at the University of Arizona measured the colours of its reflected sunlight. It didn't match any near-Earth asteroid they had. It matched weathered Moon rock brought back by the Apollo missions.",
        "In twenty twenty-four, a team led by Yee-fay Jyow suggested a launch site: Jor-dah-no Bruno, a crater on the Moon's far side, about twenty-two kilometres wide and roughly four million years old.",
        "The idea: an impact blasted a chunk off the Moon, and it ended up in an orbit just like ours.",
        "But this year, the story wobbled. The Webb telescope found it reflects far more light than Moon rock usually does, and that its colours look more like a common stony asteroid. Another team argued it matches a well-known kind of stony meteorite.",
        "So which is it? Nobody knows yet. The answer is sealed in that capsule, due home late in twenty twenty-seven.",
        "And if it is Moon rock, then standing on Earth's quasi-moon means standing on a piece of our own Moon, knocked loose and still following us around the Sun."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="qm10_end", lines=[
        "So standing on Earth's quasi-moon means weighing as much as two grains of rice, holding on so the spin can't throw you off, and sleeping through seventeen sunrises.",
        "Moon chip, or ordinary asteroid? What's your bet? Tell me in the comments."],
         hold=1.6, opts=dict(q="MOON CHIP OR ASTEROID?")),
]
L1_CH = [("hook", "A rock that follows Earth"), ("c0", "Tianwen-2 grabs a sample"), ("c1", "What is a quasi-moon?"),
         ("c2", "The rules: smaller than we thought"), ("c3", "Step 1: touchdown"), ("c4", "Step 2: don't jump"),
         ("c5", "Step 3: the spin"), ("c6", "Step 4: a 28-minute day"), ("c7", "Step 5: where's home?"),
         ("twist", "Is it a piece of the Moon?"), ("outro", "Moon chip or asteroid?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="qm10_hook", lines=["Earth has a hidden companion that loops around us every year. And on December fifth, a spacecraft grabbed a piece of it."],
         opts=dict(mode="short", hook="EARTH'S HIDDEN COMPANION"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="a2", scene="qm10_orbit", lines=[f"It's called {K}. It orbits the Sun, but in step with us, so from Earth it seems to circle around us."],
         opts=dict(seq=["dance"], badge="EARTH'S QUASI-MOON")),
    dict(key="a3", scene="qm10_news", lines=[f"China's {TW} touched down and collected samples. The smallest world anyone has ever sampled.",
                                             "Like and subscribe for more space."],
         opts=dict(seq=["touch"], cta=1, badge="TIANWEN-2 · 5 DEC 2026"), sfx=[("pop", "L0+0.35")]),
    dict(key="a4", scene="qm10_rules", lines=["It's only about twenty metres across, and it spins once every twenty-eight minutes."],
         opts=dict(seq=["size"], badge="≈20 M · 28-MIN SPIN")),
    dict(key="a5", scene="qm10_twist", lines=["Some scientists think it's a chip of our own Moon. Newer data says maybe not."],
         opts=dict(seq=["debate"], badge="A PIECE OF THE MOON?")),
    dict(key="a6", scene="qm10_news", lines=["The sample lands on Earth late in twenty twenty-seven, and should settle it."],
         opts=dict(seq=["home"], badge="SAMPLE HOME: LATE 2027")),
    dict(key="a7", scene="qm10_endshort", lines=["So what if you stood on it? Full story on the channel."], hold=1.4,
         opts=dict(top="STAND ON EARTH'S QUASI-MOON?")),
]
S2 = [  # standalone: jumping on a house-sized asteroid
    dict(key="s1", scene="qm10_tiny", lines=["On a rock the size of a house, one jump could send you into space forever."],
         opts=dict(mode="hook", hook="ONE JUMP INTO SPACE?"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="s2", scene="qm10_tiny", lines=["Picture a solid rock ten metres wide. By our rough math, it weighs about thirteen hundred tonnes."],
         opts=dict(mode="rock", badge="10 M ROCK · ROUGH MATH")),
    dict(key="s3", scene="qm10_tiny", lines=["Its gravity would be nearly three million times weaker than Earth's. Drop a pebble, and it takes over a minute to fall one centimetre."],
         opts=dict(mode="gravity", badge="≈3 MILLION × WEAKER"), sfx=[("pop", "L0+0.4")]),
    dict(key="s4", scene="qm10_tiny", lines=["To escape forever, you need just six millimetres per second. A pencil's width each second.",
                                            "Like and subscribe for more what-ifs."],
         opts=dict(mode="escape", cta=1, badge="ESCAPE SPEED ≈6 MM/S")),
    dict(key="s5", scene="qm10_tiny", lines=["A normal jump leaves the ground at about two and a half metres per second. Four hundred times too fast. You'd drift off into orbit around the Sun."],
         opts=dict(mode="jump", badge="400 × TOO FAST")),
    dict(key="s6", scene="qm10_tiny", lines=["To come back, push off at one millimetre per second. You'd rise fourteen centimetres, and take nearly ten minutes to land."],
         opts=dict(mode="hop", badge="A 10-MINUTE HOP")),
    dict(key="s7", scene="qm10_endshort", lines=["Earth's quasi-moon is just twice this size. What if you stood on it? Full story on the channel."], hold=1.4,
         opts=dict(top="STAND ON EARTH'S QUASI-MOON?", look="tiny")),
]

VIDEOS = {"b10_quasimoon": L1, "short_b10_quasimoon": S1, "short_b10_tinyrock": S2}
CHAPTERS = {"b10_quasimoon": L1_CH}
MUSIC = {"b10_quasimoon": "qm10_loop", "short_b10_quasimoon": "qm10_loop_s", "short_b10_tinyrock": "qm10_hop_s"}
TTS_MAP = {
    "Kah-moh-oh-ah-leh-vah": "Kamoʻoalewa",
    "Tyen-wen Two": "Tianwen-2",
    "three-eleven P": "311P",
    "Jor-dah-no Bruno": "Giordano Bruno",
    "Yee-fay Jyow": "Yifei Jiao",
    "Ee-toh-kah-wa": "Itokawa",
    "Pan-Stars telescope": "Pan-STARRS telescope",
    "April twenty sixteen": "April 2016",
    "called Minerva": "called MINERVA",
    "twenty oh-five": "2005",
    "twenty twenty-seven": "2027",
    "December fifth": "December 5",
    "twenty-eight minutes": "28 minutes",
    "about twenty metres across": "about 20 metres across",
    "twenty metres wide": "20 metres wide",
    "suggested about twenty.": "suggested about 20.",
    "measured about eighteen,": "measured about 18,",
    "one and a half times longer": "1.5 times longer",
    "between forty and a hundred metres": "between 40 and 100 metres",
    "about four hundred days": "about 400 days",
    "thirty-eight times the Moon's distance": "38 times the Moon's distance",
    "about a hundred.": "about 100.",
    "twenty million kilometres": "20 million kilometres",
    "ten thousand tonnes": "10,000 tonnes",
    "seventy kilograms": "70 kilograms",
    "about eleven minutes": "about 11 minutes",
    "eleven kilometres per second": "11 kilometres per second",
    "two hundred times escape speed": "200 times escape speed",
    "more than five hundred metres long": "more than 500 metres long",
    "two point two hours": "2.2 hours",
    "seventeen sunrises": "17 sunrises",
    "about six metres": "about 6 metres",
    "thirteen degrees": "13 degrees",
    "twenty-two kilometres": "22 kilometres",
    "roughly four million years": "roughly 4 million years",
    "ten metres wide": "10 metres wide",
    "thirteen hundred tonnes": "1,300 tonnes",
    "three million times weaker": "3 million times weaker",
    "six millimetres per second": "6 millimetres per second",
    "four hundred times too fast": "400 times too fast",
    "Four hundred times too fast": "400 times too fast",
    "fourteen centimetres": "14 centimetres",
    "fall one centimetre": "fall 1 centimetre",
    "nearly ten minutes": "nearly 10 minutes",
    "twenty times stronger": "20 times stronger",
    "fourteen times narrower": "14 times narrower",
    "fifty times farther": "50 times farther",
    "about three times escape speed": "about 3 times escape speed",
}

_SRC = "Sources are listed below; our own estimates are labelled as rough math."
META = {
    "b10_quasimoon": dict(
        title="What If You Stood on Earth's Quasi-Moon?",
        hook=("On 5 December 2026 (Beijing time), China's Tianwen-2 probe touched down on Kamoʻoalewa, Earth's quasi-moon, and collected samples "
              "(CNSA; the amount hasn't been announced, and the capsule is due back on Earth in late 2027). So what if you stood there? "
              "A rock about 20 m across that spins every 28 minutes: you'd weigh about as much as two grains of rice, a jump would launch you into space, "
              "and at the equator the spin would throw you off. Our own estimates are labelled as rough math. And is it a piece of the Moon? "
              "The 2021 and 2024 studies said maybe; 2026 Webb data leans towards an ordinary stony asteroid. The sample should settle it."),
        tags=["Kamo'oalewa", "Kamooalewa", "2016 HO3", "Tianwen-2", "quasi-moon", "quasi-satellite", "Earth's quasi-moon", "asteroid sample",
              "China asteroid mission", "CNSA", "Earth's second moon", "Giordano Bruno crater", "moon fragment", "escape velocity",
              "asteroid spin", "Hayabusa MINERVA", "space", "astronomy", "science", "what if"],
        hashtags="#whatif #science #space", parent=None),
    "short_b10_quasimoon": dict(
        title="China Just Grabbed a Piece of Earth's Quasi-Moon #shorts",
        hook=("On 5 December 2026 (Beijing time), China's Tianwen-2 touched down on Kamoʻoalewa, a rock about 20 m across that orbits the Sun "
              "in step with Earth, and collected samples (CNSA). Whether it's a chip of our Moon is still debated; the sample, due home in late 2027, should settle it."),
        tags=["Kamo'oalewa", "Tianwen-2", "quasi-moon", "quasi-satellite", "2016 HO3", "asteroid sample", "CNSA", "moon fragment", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b10_quasimoon"),
    "short_b10_tinyrock": dict(
        title="What If You Jumped on a Tiny Asteroid? #shorts",
        hook=("On a solid rock 10 metres wide, escape speed is only about 6 millimetres per second (our rough math), so a normal jump would launch you "
              "into your own orbit around the Sun. It nearly happened to a robot: Japan's MINERVA lander drifted away from asteroid Itokawa in 2005."),
        tags=["tiny asteroid", "jump on an asteroid", "escape velocity", "asteroid gravity", "low gravity", "MINERVA", "Hayabusa", "Itokawa",
              "Kamo'oalewa", "space", "physics", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b10_quasimoon"),
}
