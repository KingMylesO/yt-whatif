"""Batch 13 GALAXY topic (HAPPENING NOW: Orkney & Laporte, MNRAS 16 Dec 2026, on the last big galaxy to hit the Milky Way;
Chandra's 570-light-year pair of supermassive black holes, Dec 2026).

  b13_galaxy        : What If Another Galaxy Hit the Milky Way? Front-row-seat structure: the news -> will it happen (Sawala et al. 2025,
                      a coin flip) -> warm-up crash (LMC) -> wall of stars -> the crash that misses -> the Sun's new address -> two
                      black holes -> twist (it already happened, and the immigrants are visible).
                      Time stamps for the sky come from NASA's 2012 Hubble illustration sequence and assume the crash goes ahead.
  short_b13_galaxy  : teaser, two galaxies collide and almost no stars touch.
  short_b13_nebula  : standalone, Earth inside a nebula.
"""
CARD = 1.9

def card(key, text, label, gyr):
    return dict(key=key, scene="gx13_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label, gyr=gyr))

L1 = [
    dict(key="hook", scene="gx13_hook", lines=[
        "Right now, another galaxy is moving toward ours at about four hundred thousand kilometres an hour.",
        "It carries hundreds of billions of stars. And if it arrives, almost none of them will hit each other.",
        "So what would you actually see? What if another galaxy hit the Milky Way?"], hold=0.2),
    dict(key="title", scene="gx13_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)],
         opts=dict(l1="WHAT IF ANOTHER GALAXY", l2="HIT THE MILKY WAY?")),
    card("c0", "IT'S HAPPENED BEFORE", "HAPPENING NOW · DECEMBER 2026", -11),
    dict(key="now", scene="gx13_now", lines=[
        "First, the news. On the sixteenth of December, twenty twenty-six, two astronomers published a new look at the last time a big galaxy crashed into ours.",
        "Matthew Orkney and Shervin Laporte compared how old stars move, measured by the Gaia spacecraft, with their ages and their chemistry.",
        "Their story goes like this. About eleven billion years ago, a smaller galaxy fell into the young Milky Way. It set off a burst of new stars near the middle, which lasted a few hundred million years.",
        "Also this December, the team behind NASA's Chandra X-ray telescope reported two giant black holes, just five hundred and seventy light-years apart. They suspect that two galaxies merged, and brought them together.",
        "So galaxies really do collide. Let's get you a front-row seat. The rules: you live forever, your chair is comfortable, and when scientists disagree, I'll say so."]),
    card("c1", "WILL IT EVEN HAPPEN?", "TODAY", 0),
    dict(key="odds", scene="gx13_odds", lines=[
        "Our nearest big neighbour is Andromeda. It's two and a half million light-years away. On a dark night, you can find it without a telescope. It looks like a small, faint smudge.",
        "In twenty twelve, NASA said our galaxy was destined for a head-on collision, about four billion years from now. For years, that was the story.",
        "Then in twenty twenty-five, a team led by Till Sawala tried again, with newer measurements, and with the pull of two smaller galaxies included.",
        "The answer? Roughly a coin flip. About a fifty percent chance that we merge in the next ten billion years. Half of the futures end in a crash. The other half end in a polite wave.",
        "The problem is sideways motion. We know how fast Andromeda is coming closer. We're less sure how fast it's drifting to the side. And a small difference turns a crash into a near miss.",
        "So let's flip that coin. And let's say it lands on crash."],
         sfx=[("pop", "L3+0.2"), ("whoosh", "L5+0.05")]),
    card("c2", "THE WARM-UP CRASH", "+2 BILLION YEARS", 2),
    dict(key="lmc", scene="gx13_lmc", lines=[
        "Except Andromeda isn't first in line. A smaller galaxy is already much closer. The Large Magellanic Cloud, about a hundred and sixty-three thousand light-years away.",
        "From the southern half of the world, you can see it with your own eyes. It looks like a torn-off piece of the Milky Way.",
        "A Durham University team estimated that it could hit us in about two billion years. That's well before Andromeda could arrive.",
        "That could wake up the black hole in the middle of our galaxy. With fresh gas to eat, it might grow up to ten times bigger, and fire out powerful jets.",
        "The team doesn't expect those jets to hurt Earth. But they do give a small chance that the whole Solar System gets kicked out of the galaxy. Pack a jumper.",
        "And a third galaxy, the Sagittarius dwarf, is being pulled apart right now. Its stars are already strung around us in long ribbons."],
         sfx=[("boom", "L2+0.7")]),
    card("c3", "A WALL OF STARS", "+3.75 BILLION YEARS", 3.75),
    dict(key="sky", scene="gx13_sky", lines=[
        "Now, the main event. These dates come from NASA's twenty twelve simulation, and they only count if the crash goes ahead.",
        "Two billion years from now, Andromeda is clearly bigger. A soft, glowing oval, hanging over the rooftops.",
        "At three point seven five billion years, it fills your view. A second Milky Way, standing up on its edge, crossing the first one.",
        "One small problem. Earth won't look like home by then. The Sun gets slowly brighter as it ages, and in roughly a billion years, it may be too hot here for oceans. So you're watching from a very good spaceship.",
        "It's a slow show, too. The Sun needs roughly two hundred and thirty million years to go around our galaxy once. Call that one galactic year. By our rough math, the wall of stars is about sixteen galactic years away."]),
    card("c4", "THE CRASH THAT MISSES", "+3.9 BILLION YEARS", 3.9),
    dict(key="crash", scene="gx13_crash", lines=[
        "Then the two discs meet. Hundreds of billions of stars, flying straight through each other. And almost none of them touch.",
        "Here's why. Shrink the Sun down to a marble. By our rough math, the next star is another marble, about two hundred and ninety kilometres away. That's a three-hour drive between two marbles.",
        "So a galaxy is mostly gaps. Two of them can slide through each other like two swarms of bees.",
        "The gas is different. The clouds between the stars are enormous, and those really do crash. They squeeze together, collapse, and light up with new stars.",
        "Like and subscribe if you'd pull up a chair for this. It helps the channel a lot.",
        "In NASA's pictures, the sky around three point nine billion years from now is ablaze. Pink clouds, and young blue stars, everywhere you look.",
        "And the biggest young stars die quickly. So you'd expect more supernovas as well. It's a fireworks show, and it goes on for millions of years. From your chair, though, it would look perfectly still. A human lifetime is far too short to see it move."],
         opts=dict(cta=4), sfx=[("whoosh", "L0+0.1"), ("boom", "L3+0.5")]),
    card("c5", "WHERE DOES THE SUN GO?", "+4 TO 6 BILLION YEARS", 5),
    dict(key="sun", scene="gx13_sun", lines=[
        "So what happens to the Sun? It survives. But it has to change its address. Today, you live about twenty-six thousand light-years from the centre, in a quiet suburb of stars.",
        "Gravity scrambles all the orbits. NASA's simulations suggest the Sun gets thrown into a new part of the galaxy, probably much farther from the centre than today.",
        "Both discs get pulled out into long, curved tails of stars. We already see tails like that on real galaxies. One famous pair is nicknamed the Mice.",
        "And your planets? NASA says that Earth and the Solar System are in no danger of being destroyed. The planets just come along for the ride. The same huge gaps that save the stars save you, too.",
        "There is a catch. In about five billion years, the Sun starts to run out of fuel in its core, and swells into a red giant. So we'd survive the galaxy crash. It's our own star that has other plans."],
         sfx=[("rumble", "L4+0.4")]),
    card("c6", "TWO HEARTS, ONE GALAXY", "+6 TO 7 BILLION YEARS", 7),
    dict(key="bh", scene="gx13_bh", lines=[
        "In the middle of the Milky Way sits a black hole as heavy as about four million Suns. Andromeda's is far bigger, at more than a hundred million.",
        "When two galaxies merge, their black holes sink toward the centre. They circle each other, and passing stars steal a little of their energy, so the two creep closer. In the end, they can become one.",
        "That's why the Chandra pair matters. We see it as it was about two billion years after the Big Bang, and it's the closest confirmed pair from that early time.",
        "Yet even there, the two aren't locked together by gravity. The researchers say the whole merger could take about two billion years. Nothing in this story is in a hurry.",
        "When a pair like that finally joins, it sends ripples through space itself. Gravitational waves. You wouldn't feel a thing.",
        "And seven billion years from now, in NASA's simulation, the spiral arms are gone. No silver river across the sky. Just one huge, smooth ball of stars, with a bright heart. Some astronomers call it Milk-ommeda."],
         sfx=[("boom", "L4+0.25")]),
    dict(key="twist", scene="gx13_twist", lines=[
        "But here's the twist. What if another galaxy hit the Milky Way? You're already living in the answer.",
        "That small galaxy from eleven billion years ago has a name. Gaia Sausage Enceladus. Yes, sausage. Its stars were spotted in twenty eighteen, because they still move in a strange, stretched-out way.",
        "They never left. One study lists twenty-five bright stars that possibly came from it, all within reach of binoculars.",
        "How can anyone tell? Stars keep a kind of memory. Where a star was born is written in its chemistry, and in the way it moves. That's how astronomers can tell an immigrant from a local.",
        "And you may not even need binoculars. From the tropics or the south, under a dark sky, look for a fuzzy star called Omega Centauri. It's really a ball of millions of stars. The new study suggests it's the heart of that lost galaxy.",
        "That isn't proven yet. But if they're right, you can look up, with nothing but your own eyes, and see the core of another galaxy. It's been here the whole time.",
        "So the Milky Way wasn't just hit by other galaxies. It's partly made of them. On any clear night, some of the stars above you were born somewhere else."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="gx13_end", lines=[
        "So if another galaxy hits us, the sky lights up, the Sun moves house, and almost no stars touch. It's less like a car crash, and more like two crowds becoming one city.",
        "Which would you rather watch, the wall of stars, or the fireworks? Tell me in the comments."],
         hold=1.6, opts=dict(q="WALL OF STARS OR FIREWORKS?")),
]
L1_CH = [("hook", "A galaxy is coming"), ("c0", "Happening now: the last big crash"), ("c1", "Will Andromeda hit us? A coin flip"),
         ("c2", "The warm-up crash"), ("c3", "A wall of stars"), ("c4", "The crash that misses"), ("c5", "Where does the Sun go?"),
         ("c6", "Two black holes, one galaxy"), ("twist", "It already happened"), ("outro", "Wall of stars or fireworks?")]

# =====================================================================  SHORTS
S1 = [
    dict(key="g1", scene="gx13_s_hook", lines=["Two galaxies can crash into each other, and almost no stars touch."],
         opts=dict(hook="ALMOST NO STARS TOUCH"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="g2", scene="gx13_s_marble", lines=["Shrink the Sun to a marble. By our rough math, the next star is another marble, two hundred and ninety kilometres away."],
         opts=dict(badge="GALAXIES ARE MOSTLY GAPS")),
    dict(key="g3", scene="gx13_s_swarm", lines=["So the stars just slip past each other, like two swarms of bees."],
         opts=dict(badge="STARS: SAFE")),
    dict(key="g4", scene="gx13_s_gas", lines=["It's the gas that crashes. Giant clouds slam together, and light up with new stars.",
                                             "Like and subscribe for more cosmic crashes."],
         opts=dict(cta=1, badge="GAS: NOT SAFE"), sfx=[("boom", "L0+0.5")]),
    dict(key="g5", scene="gx13_s_coin", lines=["Could it happen to us? Andromeda is heading our way. A twenty twenty-five study gives it about a fifty percent chance in the next ten billion years."],
         opts=dict(badge="ANDROMEDA: ≈50/50"), sfx=[("pop", "L0+0.6")]),
    dict(key="g6", scene="gx13_s_before", lines=["And it's happened before. About eleven billion years ago, a smaller galaxy fell in. Its stars are still up there, mixed with ours."],
         opts=dict(badge="IT ALREADY HAPPENED")),
    dict(key="g7", scene="gx13_s_end", lines=["So what would you see from the ground? Full story on the channel."], hold=1.4,
         opts=dict(top="A GALAXY HITS THE MILKY WAY", look="wall")),
]
S2 = [
    dict(key="n1", scene="gx13_n_expect", lines=["What if Earth were inside a nebula? You'd expect a sky full of colour. You'd be disappointed."],
         opts=dict(hook="EARTH INSIDE A NEBULA?"), sfx=[("whoosh", "L0+0.1"), ("scratch", "L0+0.8")]),
    dict(key="n2", scene="gx13_n_camera", lines=["Those famous photos soak up light for a long time. Your eyes can't. And getting closer doesn't make the glow brighter. It just spreads out wider."],
         opts=dict(badge="CAMERA VS. YOUR EYES")),
    dict(key="n3", scene="gx13_n_empty", lines=["Nebulas are also nearly empty. Even a bright one is thinner than a typical laboratory vacuum."],
         opts=dict(badge="ALMOST NOTHING THERE"), sfx=[("pop", "L0+0.5")]),
    dict(key="n4", scene="gx13_n_grey", lines=["So on most nights, you might see a pale, greyish haze.", "Like and subscribe for more strange skies."],
         opts=dict(cta=1, badge="WHAT YOU'D REALLY SEE")),
    dict(key="n5", scene="gx13_n_dust", lines=["The dusty kind is worse. Thick dust could blot out the stars, until the night looked empty."],
         opts=dict(badge="INSIDE A DARK NEBULA")),
    dict(key="n6", scene="gx13_n_helio", lines=["And a cold, dense cloud could squash the Sun's protective bubble. One study suggests it happened two million years ago."],
         opts=dict(badge="THE SUN'S BUBBLE SHRINKS"), sfx=[("rumble", "L0+0.3")]),
    dict(key="n7", scene="gx13_n_local", lines=["The strange part? You're inside a cloud right now. It just has about one atom in every three cubic centimetres."],
         opts=dict(badge="YOU'RE IN ONE NOW"), sfx=[("pop", "L0+0.45")]),
    dict(key="n8", scene="gx13_s_end", lines=["So what if a whole galaxy came through? Full story on the channel."], hold=1.4,
         opts=dict(top="A GALAXY HITS THE MILKY WAY", look="crash")),
]

VIDEOS = {"b13_galaxy": L1, "short_b13_galaxy": S1, "short_b13_nebula": S2}
CHAPTERS = {"b13_galaxy": L1_CH}
MUSIC = {"b13_galaxy": "b13_twogalaxies", "short_b13_galaxy": "b13_twogalaxies_s", "short_b13_nebula": "b13_nebula_s"}
MUSIC_PRESETS = {
    # two galaxies: slow C# minor / A major waltz of two chords orbiting each other
    "b13_twogalaxies": dict(chords=[[49, 56, 63, 68], [45, 52, 61, 68], [52, 59, 63, 71], [47, 54, 61, 66]], bar=9.0, step=0.5625, bright=0.55),
    "b13_twogalaxies_s": dict(chords=[[49, 56, 63, 68], [45, 52, 61, 68], [52, 59, 63, 71], [47, 54, 61, 66]], bar=4.4, step=0.275, bright=0.9),
    # nebula: hazy E flat lydian, sparse
    "b13_nebula_s": dict(chords=[[51, 58, 62, 69], [48, 55, 63, 70], [44, 51, 60, 67], [46, 53, 60, 65]], bar=4.6, step=0.575, bright=0.75),
}
TTS_MAP = {
    "sixteenth of December": "16th of December",
    "twenty twenty-six": "2026",
    "twenty twenty-five": "2025",
    "twenty twelve": "2012",
    "twenty eighteen": "2018",
    "four hundred thousand kilometres an hour": "400,000 kilometres an hour",
    "eleven billion years ago": "11 billion years ago",
    "five hundred and seventy light-years": "570 light-years",
    "two and a half million light-years": "2.5 million light-years",
    "about four billion years from now": "about 4 billion years from now",
    "a fifty percent chance": "a 50 percent chance",
    "next ten billion years": "next 10 billion years",
    "a hundred and sixty-three thousand light-years": "163,000 light-years",
    "up to ten times bigger": "up to 10 times bigger",
    "three point seven five billion": "3.75 billion",
    "three point nine billion": "3.9 billion",
    "two hundred and thirty million years": "230 million years",
    "about sixteen galactic years": "about 16 galactic years",
    "two hundred and ninety kilometres": "290 kilometres",
    "about five billion years": "about 5 billion years",
    "seven billion years from now": "7 billion years from now",
    "about four million Suns": "about 4 million Suns",
    "more than a hundred million": "more than 100 million",
    "twenty-six thousand light-years": "26,000 light-years",
    "twenty-five bright stars": "25 bright stars",
    "Milk-ommeda": "Milkomeda",
    "Shervin Laporte": "Chervin Laporte",
    "Gaia Sausage Enceladus": "Gaia-Sausage-Enceladus",
}
