"""Batch 14 EARTH topic (owner's backlog: "it never stopped raining"): What If It Never Stopped Raining?
(+ teaser Short and the standalone "What If It Rained Diamonds?" Short).

Science spine (research 2027-01-01, claim tables in scripts/_b14_rain_claims.md):
  * Rule: 1 mm/h everywhere, for good = 8.8 m a year. Needs ~680 W/m2 of latent heat, twice the 340 W/m2 of incoming sunlight (our math).
  * The whole atmosphere holds only ~2.5 cm of water (USGS), so the rain must be recycled from the sea and there is no endless flood.
  * Records: 331 rain days in a row, Maunawili Ranch, Hawaii, 1939-40; Mawsynram ~11.9 m a year.
  * Twist: Zahnle et al. 2007: the steam of the early Earth rained out at ~1 m a year "until the oceans returned".
Scene prefix rn14_ = scenes_b14_rain.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label, k):
    return dict(key=key, scene="rn14_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label, k=k))
def sc(key, seq, lines, sfx=(), hold=0, **o):
    return dict(key=key, scene="rn14_seq", lines=lines, sfx=list(sfx), hold=hold, opts=dict(seq=seq, **o))

L1 = [
    sc("hook", ["k_hawaii", "k_noend"], [
        "In nineteen thirty-nine, on a ranch in Hawaii, it rained. It rained the next day, too. In the end, they had rain on three hundred and thirty-one days in a row.",
        "So let's not stop at three hundred and thirty-one. What if it never stopped raining? Anywhere. Ever."],
        [("pop", "L0+0.45"), ("whoosh", "L1+0.35")], 0.2),
    dict(key="title", scene="rn14_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF IT NEVER", l2="STOPPED RAINING?")),
    sc("rules", ["r_gentle", "r_every", "r_maws", "r_magic"], [
        "Rule one. It's a gentle rain. One millimetre an hour, which weather forecasters call light. You'd be fine with an umbrella.",
        "Rule two. It falls everywhere, day and night, for good. That adds up to about eight point eight metres a year. Enough to cover a two-storey house.",
        "Sounds absurd? Meet Maw-sin-ram, a village in north-east India. It averages almost twelve metres a year. To them, our endless rain is a bit of a dry spell.",
        "And rule three, we need some magic. Lifting that much water out of the sea takes, by our rough math, twice the energy of all the sunlight that reaches Earth. Nature can't pay that bill. We'll pretend somebody did."],
        [("click", "L0+0.1"), ("pop", "L1+0.55"), ("pop", "L2+0.45"), ("click", "L3+0.75")]),
    card("c1", "THE SKY RUNS OUT", "DAY ONE", 0),
    sc("day", ["d_smell", "d_bun", "d_empty", "d_layer", "d_loop", "d_flood"], [
        "The first hour is lovely. Rain on dry ground makes that famous smell, petrichor. Each drop traps tiny bubbles of air. They rise, burst, and throw the scent at your nose.",
        "Look closely at those drops, by the way. They're not shaped like tears. Small ones are little balls. Big ones get squashed from below, into something like a burger bun.",
        "After twenty-four hours, the gauge says twenty-four millimetres. And here's the first surprise. By now, the sky should be almost empty.",
        "All the water in the whole atmosphere, rained out at once, would make a layer just two and a half centimetres deep. At our pace, it's gone in about a day.",
        "So endless rain needs an endless refill. Water has to climb out of the sea, drift over your house, and fall. Then run back to the sea, and do it again.",
        "And that cancels the giant flood. This isn't new water. It's the same water, on a loop. Empty the whole sky into the sea, and it rises by about three and a half centimetres. Your boots can handle that."],
        [("pop", "L0+0.5"), ("pop", "L1+0.85"), ("click", "L2+0.3"), ("whoosh", "L4+0.3"), ("boom", "L5+0.1")]),
    card("c2", "THE GROUND GIVES UP", "WEEK ONE", 1),
    sc("week", ["w_soil", "w_corn", "w_river", "w_hill", "w_desert"], [
        "The real trouble starts under your feet. Healthy soil is full of tiny gaps, and the gaps are full of air. Within days, they're full of water instead.",
        "Roots need that air. In a soaked field, the oxygen runs out within about two days. Young corn, under water, lasts about four. So that's most of our farms.",
        "Once the soil is full, every new drop runs off. By our rough math, the world's rivers would have to carry more than thirty times the water they carry today.",
        "So the riverbanks go, and then the roads beside them. Steep hillsides start to slide. The best place to live is on solid rock, with a gentle slope, well away from the valley.",
        "The deserts get the strangest deal. In twenty fifteen and twenty seventeen, rare rain fell on the driest part of Chile's Atacama. Scientists had counted up to sixteen kinds of microbes in that soil. In the new pools, they found two to four. They were so used to thirst that the water killed them."],
        [("whoosh", "L0+0.6"), ("pop", "L1+0.6"), ("rumble", "L2+0.3"), ("click", "L3+0.5"), ("pop", "L4+0.75")]),
    card("c3", "NO SUN, NO STARS", "YEAR ONE", 2),
    sc("year", ["y_gone", "y_dim", "y_food", "y_bat", "y_mosq", "y_knup", "y_bridge"], [
        "One year in, eight point eight metres have fallen. Nobody has seen the Sun, or a star, or their own shadow. There are no rainbows, either. Those need sunshine.",
        "And it's dim. Noon under a thick, grey sky can be fifty to a hundred times darker than full sun. Your eyes adjust so well that you hardly notice. Your tomatoes notice.",
        "So dinner has to move indoors, off the ground and under lamps. Anything that likes a dry field and a blue sky is now a houseplant.",
        "It's also a bad time to be furry. When researchers flew bats with wet fur, they burned about twice as much energy as dry ones.",
        "Mosquitoes, annoyingly, are fine. A raindrop can weigh fifty times more than a mosquito. That's like you being hit by a loaded van. But the mosquito is so light that it just gets pushed along, and flies away.",
        "And us? We'd cope. In Maw-sin-ram, people work under a knoop, a woven shell, worn like a turtle's back, so both hands stay free. They put grass on their roofs, to hush the noise of the rain.",
        "And some bridges there aren't built. They're grown. People guide the roots of living fig trees across a river. A wooden bridge rots. A living one gets stronger. On our planet, that would be the building code.",
        "Quick favour, while your socks dry. If you're enjoying this, hit like and subscribe. It really helps the channel."],
        [("pop", "L0+0.5"), ("pop", "L1+0.3"), ("click", "L2+0.4"), ("whoosh", "L3+0.3"), ("pop", "L4+0.55"), ("whoosh", "L6+0.3")], cta=7),
    card("c4", "THE GREEN CENTURY", "YEAR 100", 3),
    sc("century", ["c_tall", "c_hammer", "c_brown", "c_moss", "c_street", "c_lake"], [
        "A hundred years. Almost nine hundred metres of rain have gone past your window. Stack it up, and it's taller than the Burj Khalifa.",
        "And the soil is leaving. Raindrops hit bare ground like tiny hammers, and the rivers carry off the crumbs. Today, they bring roughly fifteen billion tonnes of mud and sand to the sea every year. Ours would bring far more.",
        "So the coasts turn brown. Cloudy water blocks the light, and the plants on the seabed die in the shade.",
        "On land, the winners are the ones who never needed soil. Mosses have no roots. They soak up what they need straight through their surface. They grow on bark, on bare rock, even on a concrete bridge.",
        "So picture your old street. Green walls. Green roofs. Statues in green coats. It's soft, and quiet, and honestly, quite beautiful.",
        "And the low places are lakes. Death Valley, in California, already grows a shallow lake after a really wet autumn, like the one in twenty twenty-five. Here, it just keeps rising."],
        [("boom", "L0+0.5"), ("pop", "L1+0.3"), ("whoosh", "L2+0.1"), ("pop", "L3+0.7"), ("whoosh", "L5+0.3")]),
    card("c5", "RAIN VERSUS ROCK", "TEN MILLION YEARS", 4),
    sc("mount", ["m_wear", "m_float", "m_acid", "m_catch"], [
        "Now skip ahead ten million years. Rain is a slow sculptor. Even at today's pace, one textbook estimate says that's enough to wear North America down to the sea.",
        "So with our rain, are the mountains gone? It's harder than it looks. Mountains float. Like icebergs, most of their bulk is hidden below. Shave the top, and the root bobs up. To get rid of a mountain range, you have to erode it about seven times over.",
        "Rain eats the sky, too. It picks up carbon dioxide, and becomes a very weak acid. It dissolves rock, and the carbon ends up buried under the sea. Over millions of years, that cools the planet.",
        "So, an ice age? Maybe. But when scientists compared real mountain ranges, the carbon capture peaked where the land wears away slowly, by about a tenth of a millimetre a year. Wash faster, and other rocks start giving carbon back. So how cold would it get? Nobody knows."],
        [("rumble", "L0+0.4"), ("whoosh", "L1+0.6"), ("pop", "L2+0.3"), ("click", "L3+0.9")]),
    card("c6", "THE FIRST RAIN", "THE TWIST", 5),
    sc("twist", ["t_drink", "t_hit", "t_fall", "t_hot", "t_metre", "t_fill", "t_zircon"], [
        "And now, the twist. Something like this already happened. You're drinking it.",
        "Around four and a half billion years ago, a world about the size of Mars hit the young Earth. That's the leading idea for where the Moon came from. It left our planet covered in molten rock, with a sky full of steam.",
        "A team led by Kevin Zahn-lee worked out what came next. Over a few million years, give or take, the rock cooled and set. And then, the steam started to fall.",
        "It was not a rain to dance in. Under that heavy air, they think, the first ocean was more than two hundred degrees, and still liquid. Like water in a pressure cooker.",
        "So how hard did it rain? You'd expect the storm of all storms. Their answer is about one metre a year. That's roughly what an average spot on Earth gets today. It didn't have to be a monster. It just didn't stop.",
        "By our rough math, at that pace, filling the oceans takes about two and a half thousand years. America's ocean agency, NOAA, tells it the same way. The first rain lasted for thousands of years.",
        "There may even be a souvenir. Australian crystals, four billion years old, carry hints of fresh water, so of rain on dry land. Other scientists say that case isn't closed."],
        [("pop", "L0+0.5"), ("boom", "L1+0.2"), ("whoosh", "L2+0.75"), ("rumble", "L3+0.1"), ("click", "L4+0.5"), ("whoosh", "L5+0.1"), ("pop", "L6+0.3")]),
    sc("outro", ["o_window", "o_stop", "o_ask"], [
        "So next time you're stuck at the window, be polite to the rain. It filled every ocean, every river, and, one glass at a time, you.",
        "And the best thing about today's version is that it ends. Usually right after you've bought an umbrella.",
        "But if it never did, what would you miss first? The Sun, the stars, or dry socks? Tell me in the comments."],
        [("whoosh", "L1+0.3"), ("pop", "L2+0.4")], 2.0),
]
L1_CH = [("hook", "331 days of rain"), ("rules", "Three rules for endless rain"), ("c1", "Day one: the sky runs out"), ("c2", "Week one: the ground gives up"),
         ("c3", "Year one: no Sun, no stars"), ("c4", "Year 100: the green century"), ("c5", "Ten million years: rain versus rock"),
         ("c6", "The twist: the rain that made the oceans"), ("outro", "What would you miss first?")]

S1 = [  # teaser cut from the long-form
    sc("a1", ["s_start"], ["It starts raining tonight. Everywhere on Earth. And it never stops."], [("whoosh", 0.4)], hook="IT NEVER STOPS"),
    sc("a2", ["s_layer"], ["First surprise, there's no giant flood. All the water in the sky would only make a layer two and a half centimetres deep."], [("pop", 3.6)], badge="NO GIANT FLOOD"),
    sc("a3", ["s_loop"], ["So it has to be the same rain, on a loop, from the sea to the sky and back."], [("whoosh", 1.0)], badge="RAIN ON REPEAT"),
    sc("a4", ["s_soil"], ["The ground gives up first. Soaked soil runs out of oxygen in about two days.", "Like and subscribe, then find an umbrella."], [("pop", 2.6)], cta=1, badge="WEEK ONE"),
    sc("a5", ["s_year"], ["After a year, nobody has seen a star, a shadow, or a rainbow."], [("click", 1.4), ("click", 2.2), ("click", 3.0)], badge="YEAR ONE"),
    sc("a6", ["s_moss"], ["After a century, moss covers almost everything that stands still."], [("whoosh", 1.2)], badge="YEAR 100"),
    sc("a7", ["s_ocean"], ["And the strangest part? Scientists think it already happened. Rain that lasted thousands of years filled Earth's first ocean. Full story on the channel."], [("rumble", 1.5)], 1.2, badge="IT HAPPENED BEFORE"),
]
S2 = [  # standalone: diamonds
    sc("g1", ["g_hook"], ["On Neptune, it may be raining diamonds."], [("pop", 1.4)], hook="DIAMOND RAIN"),
    sc("g2", ["g_depth"], ["Not from the clouds. This happens about ten thousand kilometres down, under more than a million times the pressure you feel now."], [("whoosh", 1.2)], badge="NEPTUNE · URANUS"),
    sc("g3", ["g_squeeze"], ["Methane breaks apart, and its carbon gets squeezed into diamond. Then the diamonds sink, like very expensive hail."], [("click", 2.2)], badge="HOW IT WORKS"),
    sc("g4", ["g_lab"], ["Nobody has seen it. But in the lab, scientists blasted plastic with a laser, and tiny diamonds appeared.", "Like and subscribe. It's cheaper than diamonds."], [("boom", 2.4)], cta=1, badge="LAB-TESTED, NEVER SEEN"),
    sc("g5", ["g_big"], ["On Neptune, they could grow to millions of carats, one team says."], [("whoosh", 0.6)], badge="A PREDICTION"),
    sc("g6", ["g_earth"], ["What if it rained here? By our rough math, a one-carat diamond would land at about seventy kilometres an hour. Bring a helmet."], [("pop", 2.8)], badge="DIAMONDS ON EARTH"),
    sc("g7", ["g_worth"], ["You wouldn't get rich. All the world's mines dig up about twenty-two tonnes a year. One good shower, and diamonds are gravel."], [("rumble", 2.6)], badge="THE CATCH"),
    sc("g8", ["g_end"], ["And what if normal rain never stopped? Full story on the channel."], [("whoosh", 0.3)], 1.2, badge="FULL VIDEO ON THE CHANNEL"),
]

VIDEOS = {"b14_rain": L1, "short_b14_rain": S1, "short_b14_diamonds": S2}
CHAPTERS = {"b14_rain": L1_CH}
MUSIC = {"b14_rain": "rn14_rain", "short_b14_rain": "rn14_rain_s", "short_b14_diamonds": "rn14_gem_s"}
MUSIC_PRESETS = {
    # drizzle: a patient E-flat major / C minor figure, soft, with a dripping arp; the gem one is glassier, in B
    "rn14_rain": dict(chords=[[51, 58, 62, 67], [48, 55, 60, 63], [44, 51, 60, 63], [46, 53, 58, 65]], bar=7.6, step=0.475, bright=0.5),
    "rn14_rain_s": dict(chords=[[51, 58, 62, 67], [48, 55, 60, 63], [44, 51, 60, 63], [46, 53, 58, 65]], bar=3.8, step=0.2375, bright=0.85),
    "rn14_gem_s": dict(chords=[[47, 54, 63, 66], [44, 51, 59, 66], [52, 59, 64, 71], [49, 56, 61, 68]], bar=4.0, step=0.2, bright=1.0),
}
TTS_MAP = {
    "nineteen thirty-nine": "1939",
    "three hundred and thirty-one": "331",
    "One millimetre an hour": "1 millimetre an hour",
    "eight point eight metres": "8.8 metres",
    "almost twelve metres": "almost 12 metres",
    "Maw-sin-ram": "Mawsynram",
    "knoop": "knup",
    "twenty-four": "24",
    "two and a half centimetres": "2.5 centimetres",
    "three and a half centimetres": "3.5 centimetres",
    "thirty times": "30 times",
    "twenty fifteen": "2015",
    "up to sixteen kinds": "up to 16 kinds",
    "fifty to a hundred times": "50 to 100 times",
    "fifty times": "50 times",
    "nine hundred metres": "900 metres",
    "fifteen billion tonnes": "15 billion tonnes",
    "ten million years": "10 million years",
    "four and a half billion years": "4.5 billion years",
    "Zahn-lee": "Zahnle",
    "two hundred degrees": "200 °C",
    "two and a half thousand years": "2,500 years",
    "four billion years": "4 billion years",
    "ten thousand kilometres": "10,000 kilometres",
    "seventy kilometres an hour": "70 km/h",
    "twenty-two tonnes": "22 tonnes",
}
HT_E, HT_S = "#whatif #earth #science", "#whatif #space #science"
META = {
 "b14_rain": dict(title="What If It Never Stopped Raining?", hashtags=HT_E,
   hook="A light, steady rain starts falling on the whole planet, and never stops. There's no giant flood, because the entire sky holds only about 2.5 cm of water. But the soil suffocates, the stars disappear, and a hundred years later your street is made of moss. Then the twist: scientists think a rain that lasted for thousands of years is how Earth got its oceans. It's a thought experiment, and our own estimates are labelled as rough math.",
   tags=["what if it never stopped raining", "endless rain", "rain", "water cycle", "Mawsynram", "wettest place on Earth", "petrichor", "living root bridges", "erosion", "early Earth", "how the oceans formed", "first rain", "Earth", "climate", "weather", "science", "what if"]),
 "short_b14_rain": dict(title="It Starts Raining Tonight and Never Stops #shorts", parent="b14_rain", hashtags=HT_E,
   hook="What if the rain never stopped, anywhere on Earth? There's no giant flood, but the soil, the stars and your street would all change. And scientists think a rain that lasted thousands of years is how we got our first ocean.",
   tags=["rain", "never stops raining", "endless rain", "water cycle", "moss", "early Earth", "first ocean", "weather", "Earth", "science facts", "what if", "shorts"]),
 "short_b14_diamonds": dict(title="What If It Rained Diamonds? #shorts", parent="b14_rain", hashtags=HT_S,
   hook="Deep inside Neptune and Uranus, it may be raining diamonds. Lab experiments have made tiny ones, but nobody has seen the real thing. So we imagined it on Earth. The landing speed is our rough math.",
   tags=["diamond rain", "raining diamonds", "Neptune", "Uranus", "ice giants", "nanodiamonds", "diamonds", "SLAC", "planets", "space facts", "space", "what if", "shorts"]),
}
