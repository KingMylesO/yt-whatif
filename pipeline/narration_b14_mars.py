"""Batch 14 MARS topic (HAPPENING NOW): What If Mars Is Alive Right Now? (+ teaser and the "No Spacesuit on Mars" Short).

News hooks: Schulze-Makuch & Finster, "What type of life can we expect in the present day Martian near-surface environment?",
PNAS Nexus 6(1) pgag420 (ScienceDaily 30 Dec 2026); Spacek, arXiv:2612.13446 (8 Dec 2026, preprint) on H2/CO-eating microbes.
Coming up: Mars opposition 19 Feb 2027. No life has been found on Mars: said in the first ten seconds.
Structure: a LIFT RIDE down through a cutaway of Martian ground (surface -> 2 mm -> 10 m -> 11.5 km), back up, then "what if we found it".
Claims: scripts/_b14_mars_claims.md. Scene prefix mr14_ = scenes_b14_mars.py.
"""
CARD = 1.9

def card(key, text, label, d):
    return dict(key=key, scene="mr14_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0), ("click", 0.5)], opts=dict(text=text, label=label, d=d))

L1 = [
    dict(key="hook", scene="mr14_hook", sfx=[("rumble", 0.0), ("whoosh", "L2+0.3")], lines=[
        "Right now, something could be asleep on Mars. Under a crust of salt, just one or two millimetres down.",
        "Nobody has found it. Nobody has found life on Mars, ever. But in December, twenty twenty-six, two scientists worked out where it could still be hiding.",
        "So let's go and look. What if Mars is alive, right now?"], hold=0.2),
    dict(key="title", scene="mr14_title", lines=[], hold=3.2, sfx=[("boom", 0.1)], opts=dict(l1="WHAT IF MARS", l2="IS ALIVE RIGHT NOW?")),
    dict(key="rules", scene="mr14_rules", sfx=[("pop", "L0+0.1"), ("pop", "L1+0.25"), ("click", "L2+0.6"), ("whoosh", "L3+0.5")], lines=[
        "First, what's real. Dirk Shool-tseh Mah-kook and Kai Finster asked a simple question. If anything lived near the surface of Mars today, what would it have to be like?",
        "The same month, Yan Spah-check looked at the air instead. His idea is that Martian microbes could eat it. Other scientists haven't checked that paper yet.",
        "Neither of them found a Martian. They drew a map, and wrote, look here.",
        "So here's our what-if. We say the map is right. Then we take a lift, straight down, to meet the neighbours."]),
    card("c1", "THE SURFACE", "DEPTH: 0", 0),
    dict(key="surface", scene="mr14_surface", sfx=[("click", "L0+0.0"), ("whoosh", "L1+0.3"), ("pop", "L2+0.5"), ("pop", "L4+0.5")], lines=[
        "The doors open on a lovely afternoon. Near the equator, at noon, your feet could be at twenty-four degrees. Your head would be at zero.",
        "Don't get used to it. In the polar winter, the ground can drop to about minus one hundred and fifty.",
        "The air is less than one percent as thick as ours. That's too thin for liquid water to last. It freezes, or it boils away.",
        "And there's almost nothing overhead to stop the Sun's ultraviolet light. That's the real killer.",
        "One lab study tested a bacterium so tough that its nickname is Conan. Out in the open on Mars, even Conan would last a few hours.",
        "So the surface really does look dead. But the surface is only the roof."]),
    card("c2", "THE SALT CRUST", "DEPTH: 2 MILLIMETRES", 1),
    dict(key="salt", scene="mr14_salt", sfx=[("whoosh", "L0+0.0"), ("pop", "L1+0.4"), ("pop", "L2+0.6"), ("click", "L5+0.1"), ("click", "L5+0.28"), ("click", "L5+0.45")], lines=[
        "Now, go down. Not far. About the thickness of a coin.",
        "Above you, there's a crust of salt. It's cloudy, like old glass. It lets in a little daylight, but almost none of the killer ultraviolet.",
        "And this salt has a talent. It's so thirsty, it pulls water straight out of the air.",
        "On some Martian nights, the air gets damp enough for a thin film of brine to form inside. You'd never notice it. To a microbe, it's a swimming pool.",
        "It sounds invented, but it happens on Earth. In Chile's Atacama Desert, microbes live inside lumps of salt. They can go for decades without rain. They drink from the air.",
        "So our Martian has a roof, a window, and a water supply. Estate agents have sold worse."]),
    dict(key="cell", scene="mr14_cell", sfx=[("pop", "L0+0.0"), ("click", "L2+0.7"), ("whoosh", "L3+0.5"), ("pop", "L5+0.4")], lines=[
        "And here's the neighbour. It's one single cell, and it could be tiny. By our rough math, five thousand of them, side by side, would stretch across one millimetre.",
        "Mostly, it sleeps. Near the Phoenix landing site, in the far north, that film of water would exist for less than a hundred hours a year. And a Martian year lasts six hundred and eighty-seven days.",
        "So it wakes up for about four days in total. It eats, it repairs itself, and it goes back to bed until next year. Honestly, we've all had that January.",
        "Now, the menu. There's hardly any food in the soil. So it takes in hydrogen and carbon monoxide from the air, and burns them for energy.",
        "Real microbes do this, too. In the soil of Antarctica, whole communities live mostly on thin air.",
        "And there's a clue. One recent model of Mars ends up with too much hydrogen, as if something up there is using it. That could be life. It could also be a gap in the model."]),
    card("c3", "THE DEEP SLEEPERS", "DEPTH: 10 METRES", 2),
    dict(key="deep", scene="mr14_deep", sfx=[("rumble", "L0+0.0"), ("pop", "L2+0.6"), ("boom", "L4+0.75")], lines=[
        "Press the button for ten metres. It's dark, it's frozen, and it's wonderfully boring. Down here, boring is good.",
        "Up top, radiation slowly breaks living things apart. But ten metres of ground is a very thick blanket.",
        "In that same study, scientists dried and froze Conan, and then blasted it with radiation. They worked out that, ten metres down, it could survive for up to two hundred and eighty million years.",
        "So a germ could have nodded off before the first dinosaur, and still be waiting for its alarm.",
        "There's a catch. Mars lost its surface water at least two billion years ago. That's too long for any nap. So a deep sleeper would need to be woken now and then, perhaps when a meteorite hit, and melted the ice.",
        "Quick one, while the lift doors close. If you're enjoying the ride, like and subscribe. It helps more people find us."],
        opts=dict(cta=5)),
    card("c4", "THE HIDDEN SEA", "DEPTH: 11.5 KILOMETRES", 3),
    dict(key="sea", scene="mr14_sea", sfx=[("rumble", "L0+0.0"), ("pop", "L1+0.3"), ("pop", "L1+0.6"), ("whoosh", "L3+0.3"), ("click", "L5+0.5")], lines=[
        "Hold on to something. This is the long one. Eleven and a half kilometres, straight down.",
        "For four years, a NASA lander called InSight listened to marsquakes. It heard more than thirteen hundred of them. And the way they travelled told scientists about the rock.",
        "The best match was cracked rock, soaked with liquid water, between about eleven and a half and twenty kilometres deep.",
        "If it's like that everywhere, there's enough water down here to cover the whole planet, one to two kilometres deep. Nobody has seen it, though. It's the best fit to the quakes.",
        "On Earth, life has been found about five kilometres down, in solid rock, with no sunlight at all. So if Mars has a city, and not just a few sleepers, it might be somewhere like this.",
        "It's also hopelessly out of reach. The deepest hole ever drilled on Earth is about twelve kilometres. It took roughly twenty years, and they had a canteen."]),
    card("c5", "HOW WOULD WE KNOW?", "BACK ON TOP", 0),
    dict(key="find", scene="mr14_find", sfx=[("pop", "L1+0.1"), ("click", "L2+0.6"), ("whoosh", "L3+0.25"), ("pop", "L3+0.7")], lines=[
        "So how would we ever find out? We may already have a hint. In twenty twenty-four, the Perseverance rover met a rock called Chay-ah-va Falls.",
        "It's covered in leopard spots. On Earth, minerals like the ones in those spots can be made by microbes. They can also form without any life. So NASA calls it a potential biosignature. In plain words, we need a closer look.",
        "But the rock is there, and the big labs are here. In January, twenty twenty-six, the US Congress stopped backing the plan to bring the samples home. So it waits.",
        "Two other missions are coming. Europe's Rosalind Franklin rover should launch in twenty twenty-eight, with a drill that reaches two metres down. China's Tee-en-wen Three should launch around the same time, and bring samples back around twenty thirty-one.",
        "That's a real chance to look under the roof. Although the December paper has one complaint. Europe's rover isn't aimed at the salt."]),
    card("c6", "SOMEBODY'S HOME", "WHAT IF WE FIND IT", 4),
    dict(key="found", scene="mr14_found", sfx=[("pop", "L0+0.6"), ("click", "L1+0.2"), ("whoosh", "L2+0.5"), ("pop", "L3+0.7"), ("pop", "L4+0.3")], lines=[
        "So let's say it works. It's twenty thirty-one. Somebody in a lab leans over a microscope, and goes very quiet.",
        "Nobody opens the champagne. First, they check that it isn't ours. Under the rules, an ordinary Mars lander can carry up to three hundred thousand bacterial spores on its surfaces. And that counts as clean.",
        "Then comes the question that changes everything. Is it a cousin, or a stranger?",
        "If it has the same chemistry as us, it's probably a cousin. Rocks travel between planets. We've found almost four hundred pieces of Mars, here on Earth.",
        "But if it's built from different parts, then life started twice, around one ordinary star. And if it happened twice here, it has probably happened all over the sky."]),
    dict(key="people", scene="mr14_people", sfx=[("pop", "L1+0.3"), ("whoosh", "L2+0.3")], lines=[
        "And then there's us. Would we still send people?",
        "You're a walking zoo. Your body carries about thirty-eight trillion bacteria. Wherever you go, they go.",
        "Before the Viking landers left in nineteen seventy-five, NASA baked them, at about a hundred and twelve degrees, for thirty hours. You can't really do that with an astronaut.",
        "So on a living Mars, the first rule might be, don't touch the Martians. Not because they're dangerous. Because we are."]),
    card("c7", "HAVE WE ALREADY MET?", "THE TWIST", 5),
    dict(key="twist", scene="mr14_twist", sfx=[("click", "L1+0.1"), ("pop", "L1+0.75"), ("boom", "L4+0.4"), ("whoosh", "L6+0.1")], lines=[
        "Because here's the twist. We may have run this test already. Fifty years ago.",
        "In nineteen seventy-six, the two Viking landers scooped up some Martian soil, and gave it a drink, with food mixed in. If anything was alive, it should give off gas. And gas came out.",
        "But another instrument looked for the ingredients of life, and came up empty. Most scientists decided that it was just strange chemistry. That's still the textbook answer.",
        "Shool-tseh Mah-kook isn't so sure. And what worries him is the drink.",
        "When heavy rain fell on the driest part of the Atacama, most of the microbe species in the soil died. They were built to sip. The water burst them.",
        "So if Mars has sleepers that sip from the air, then maybe we met one in nineteen seventy-six, and drowned it. It's only an idea, and nobody can prove it.",
        "And there's an even stranger version. One Martian rock, found in Antarctica, never got hotter inside than forty degrees on its way here. A germ could survive that.",
        "By one estimate, about a billion tons of Mars have landed on Earth. So if Mars came alive first, life here might have arrived by post. We'd be looking for Martians, and we'd be the Martians."]),
    dict(key="outro", scene="mr14_outro", sfx=[("whoosh", "L0+0.2")], lines=[
        "On the nineteenth of February, twenty twenty-seven, Mars will be up all night. That week, it comes within about one hundred and one million kilometres.",
        "You won't need a telescope. Look for a steady, orange dot that doesn't twinkle much.",
        "It looks dead from here. But so does a crust of salt, until you lift the lid.",
        "So if you found a Martian, would you bring it home, or let it sleep? Tell me in the comments."], hold=1.6),
]
L1_CH = [("hook", "Something asleep on Mars"), ("rules", "What scientists just published"), ("c1", "The surface"), ("c2", "Two millimetres down: the salt crust"),
         ("c3", "Ten metres down: the deep sleepers"), ("c4", "Eleven kilometres down: the hidden sea"), ("c5", "How would we know?"),
         ("c6", "What if we find it"), ("c7", "The twist: have we already met?"), ("outro", "See Mars for yourself")]

S1 = [
    dict(key="s1", scene="mr14_s_hook", sfx=[("whoosh", 0.0), ("click", "L1+0.5")], lines=[
        "If anything is alive on Mars, it isn't green. It's asleep.",
        "Nobody has found life there. But in December, twenty twenty-six, two scientists worked out where it could hide. One or two millimetres down, under a crust of salt."],
        opts=dict(hook="MARS: SHHH...", badge="LIFE ON MARS?")),
    dict(key="s2", scene="mr14_s_salt", sfx=[("pop", "L0+0.3"), ("pop", "L0+0.75")], lines=[
        "The salt blocks the deadly sunlight. And at night, it can pull water right out of the air.",
        "Like and subscribe, quietly. It's sleeping."], opts=dict(cta=1)),
    dict(key="s3", scene="mr14_s_cell", sfx=[("pop", "L0+0.1"), ("click", "L1+0.5")], lines=[
        "One tiny cell, awake for less than a hundred hours in a whole Martian year, living on gas from the thin air.",
        "On Earth, microbes in Chile's salt and Antarctica's soil already do both tricks."]),
    dict(key="s4", scene="mr14_s_viking", sfx=[("click", "L0+0.2"), ("boom", "L1+0.5")], lines=[
        "And we may have met one. In nineteen seventy-six, a NASA lander gave Martian soil a drink.",
        "One scientist thinks we may have drowned it. Full story on the channel."], hold=0.5),
]
S2 = [
    dict(key="n1", scene="mr14_n_step", sfx=[("whoosh", 0.0), ("pop", "L1+0.3")], lines=[
        "Step onto Mars without a spacesuit, and the cold isn't your first problem.",
        "Near the equator, at noon, your feet could be at twenty-four degrees. Your head would be at zero."],
        opts=dict(hook="NO SPACESUIT?", badge="WHAT IF")),
    dict(key="n2", scene="mr14_n_air", sfx=[("whoosh", "L0+0.0"), ("pop", "L1+0.2")], lines=[
        "Your problem is the air. It's less than one percent as thick as ours. So thin that the water on your tongue and your eyes starts to boil, at body temperature.",
        "Your blood doesn't. Your blood vessels keep it under pressure.",
        "Like and subscribe. Then grab a helmet."], opts=dict(cta=2)),
    dict(key="n3", scene="mr14_n_clock", sfx=[("click", "L0+0.1"), ("whoosh", "L1+0.1")], lines=[
        "You'd have about ten to fifteen seconds before you passed out.",
        "We know, because it's nearly happened. In nineteen sixty-six, a NASA engineer's suit leaked in a vacuum chamber. The last thing he felt was his spit starting to bubble."]),
    dict(key="n4", scene="mr14_n_end", sfx=[("pop", "L0+0.2")], lines=[
        "They let the air back in, and he recovered. On Mars, nobody can open that door.",
        "But something tiny might not need a suit. Full story on the channel."], hold=0.5),
]
VIDEOS = {"b14_mars": L1, "short_b14_mars": S1, "short_b14_nosuit": S2}
CHAPTERS = {"b14_mars": L1_CH}
MUSIC = {"b14_mars": "mr14_lift", "short_b14_mars": "mr14_lift_s", "short_b14_nosuit": "mr14_suit_s"}
MUSIC_PRESETS = {
    # lift: a slow F# minor descent, one step lower each bar, curious and a bit sleepy; suit: brisker, E minor
    "mr14_lift": dict(chords=[[54, 61, 64, 69], [52, 59, 64, 68], [50, 57, 61, 66], [49, 56, 61, 64]], bar=7.6, step=0.475, bright=0.55),
    "mr14_lift_s": dict(chords=[[54, 61, 64, 69], [52, 59, 64, 68], [50, 57, 61, 66], [49, 56, 61, 64]], bar=3.8, step=0.2375, bright=0.85),
    "mr14_suit_s": dict(chords=[[52, 59, 62, 67], [48, 55, 62, 64], [45, 52, 60, 64], [47, 54, 57, 62]], bar=3.6, step=0.225, bright=0.9),
}
TTS_MAP = {
    "Shool-tseh Mah-kook": "Schulze-Makuch", "Yan Spah-check": "Jan Spacek", "Chay-ah-va": "Cheyava", "Tee-en-wen Three": "Tianwen-3",
    "December, twenty twenty-six": "December 2026", "January, twenty twenty-six": "January 2026", "twenty twenty-four": "2024", "twenty twenty-eight": "2028",
    "the nineteenth of February, twenty twenty-seven": "the 19th of February, 2027", "twenty thirty-one": "2031",
    "nineteen seventy-five": "1975", "nineteen seventy-six": "1976", "nineteen sixty-six": "1966",
    "twenty-four degrees": "24 degrees", "minus one hundred and fifty": "−150", "one percent": "1%", "five thousand of them": "5,000 of them",
    "a hundred hours": "100 hours", "six hundred and eighty-seven": "687", "two hundred and eighty million": "280 million", "ten metres": "10 metres",
    "Eleven and a half kilometres": "11.5 kilometres", "between about eleven and a half and twenty kilometres": "between about 11.5 and 20 kilometres",
    "thirteen hundred": "1,300", "about twelve kilometres": "about 12 kilometres", "roughly twenty years": "roughly 20 years",
    "three hundred thousand": "300,000", "almost four hundred": "almost 400", "thirty-eight trillion": "38 trillion",
    "a hundred and twelve degrees": "112 degrees", "thirty hours": "30 hours", "forty degrees": "40 degrees", "Fifty years ago": "50 years ago",
    "one hundred and one million": "101 million", "ten to fifteen seconds": "10 to 15 seconds",
}
HT_S = "#whatif #space #mars"
META = {
 "b14_mars": dict(title="What If Mars Is Alive Right Now?", hashtags=HT_S,
   hook="No life has ever been found on Mars. But in December 2026, two scientists described what a living Martian would have to be like today, and where it could hide: a millimetre or two under a crust of salt. Take the lift down through the Martian ground, from the deadly surface to a possible hidden sea, then meet the twist: we may have run this test already, in 1976. The cutaways are illustrations, not to scale. Our own estimates are labelled as rough math.",
   tags=["life on Mars", "Mars", "Martian microbes", "is there life on Mars", "Viking lander", "Perseverance rover", "Cheyava Falls", "Mars opposition 2027", "astrobiology", "extremophiles", "InSight", "Mars water", "Rosalind Franklin rover", "Tianwen-3", "space", "what if"]),
 "short_b14_mars": dict(title="If Mars Is Alive, It's Asleep #shorts", parent="b14_mars", hashtags=HT_S,
   hook="No life has been found on Mars. But in December 2026, two scientists worked out where it could still hide: one or two millimetres down, under a crust of salt. An illustration of an idea, not a discovery.",
   tags=["life on Mars", "Mars", "Martian microbes", "Viking lander", "astrobiology", "extremophiles", "Atacama", "space news", "space facts", "NASA", "what if", "shorts"]),
 "short_b14_nosuit": dict(title="What If You Stepped Onto Mars Without a Spacesuit? #shorts", parent="b14_mars", hashtags=HT_S,
   hook="The cold isn't the first problem. The air is so thin that the water on your tongue would start to boil at body temperature. And an engineer on Earth once felt it happen.",
   tags=["Mars without a spacesuit", "Mars", "spacesuit", "Armstrong limit", "vacuum chamber", "NASA", "air pressure", "Mars atmosphere", "astronaut", "space facts", "human body", "what if", "shorts"]),
}
