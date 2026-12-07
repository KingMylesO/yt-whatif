"""Batch 09 SPACE topic (happening now: ESA Gaia DR4, 2 Dec 2026): What If a Black Hole Was Next Door?
(+ teaser Short and "What if the Sun became a black hole?" Short).

Rough numbers are labelled "by our rough math"; the 420-ly Gaia BH27 claim is labelled as an unreviewed preprint;
Planet Nine and the primordial-black-hole idea (Scholtz & Unwin, PRL 2020) are labelled as a long shot.
Scene prefix bh9_ = scenes_b9_blackhole.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label, scene="bh9_card"):
    return dict(key=key, scene=scene, lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="bh9_hook", lines=[
        "On December second, the European Space Agency named the closest black hole we know of.",
        "It's called Guy-uh B H twenty-one. It's about six hundred and fifty light-years away, it has about ten times the mass of the Sun, and until last week, nobody knew it was there.",
        "It doesn't glow. It isn't feeding. It just sits in the dark, with a small dead star circling it.",
        "So what if a black hole was much closer than that? What if it was next door?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="bh9_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF A BLACK HOLE", l2="WAS NEXT DOOR?")),
    card("c0", "HIDING IN PLAIN SIGHT", "THE NEWS"),
    dict(key="news", scene="bh9_news", lines=[
        "First, how do you find something that gives off no light?",
        "ESA's Guy-uh spacecraft spent years measuring the positions of stars with extraordinary precision. Its new catalogue, released on December second, covers about two point eight billion stars and other objects.",
        "Most stars drift across the sky in smooth paths. But some trace little loops, as if they're orbiting something. And when astronomers look at the middle of the loop, there's nothing there.",
        "Nothing visible, anyway. From the size of the loop, and how long the star takes to go around, you can work out how heavy its invisible partner is. If it's several times the mass of the Sun, and it gives off no light, the best explanation is a black hole.",
        "That's how Guy-uh has now found twenty-six dormant black holes. Twenty-three of them are new. One has about thirty-seven times the mass of the Sun, the heaviest sleeping black hole of its kind known.",
        "And the closest one, Guy-uh B H twenty-one, has a white dwarf for a partner. That's the burned-out core of a star. ESA says it's the first black hole confirmed to be paired with one.",
        "One more thing. The next day, a separate study claimed an even closer black hole, about four hundred and twenty light-years away. It hasn't been peer-reviewed yet. So for now, B H twenty-one holds the record."]),
    card("c1", "THE RULES", "OUR BLACK HOLE"),
    dict(key="rules", scene="bh9_rules", lines=[
        "So let's borrow it. Our black hole is a copy of B H twenty-one: about ten times the mass of the Sun. But no partner. Just the black hole, alone.",
        "Its event horizon, the point of no return, would be about sixty kilometres across. Ten Suns of mass, squeezed into something you could drive across in under an hour.",
        "Rule number one: black holes don't suck. From far away, a black hole pulls just like a star of the same mass. NASA says that if you swapped the Sun for a black hole of the same mass, the planets would stay in their orbits.",
        "The danger only starts when you get close.",
        "Rule number two: you can't see it. No glow, no light. Scientists estimate there could be around a hundred million black holes in our galaxy, and almost all of them are invisible.",
        "After astronomers spotted a lone black hole drifting through space in twenty twenty-two, they estimated that the nearest lone one might be as close as eighty light-years. If it's there, nobody has found it yet."]),
    card("c2", "ONE LIGHT-YEAR", "STEP 1"),
    dict(key="ly", scene="bh9_ly", lines=[
        "Let's bring it in. Step one: from six hundred and fifty light-years away, to just one.",
        "That's still enormously far. About sixty-three thousand times the distance from Earth to the Sun. Light takes a whole year to cross it.",
        "And Earth would feel almost nothing. By our rough math, the black hole's pull on Earth would be about two and a half billionths of the Sun's.",
        "Something like this has happened before. About seventy thousand years ago, a small, dim star, called Sholtz's star, passed about zero point eight light-years from the Sun. Early humans were already walking the Earth.",
        "Astronomers at the University of Rochester worked out that it probably passed through the outer edge of the Ort cloud, the vast shell of icy bodies around our Solar System. It likely had little effect. Nobody on Earth would have noticed.",
        "Our black hole, at one light-year, would be just as quiet. You couldn't see it either.",
        "But astronomers could find it. When a black hole passes in front of a distant star, its gravity bends the star's light like a lens, and the star seems to brighten. In twenty twenty-two, the Hubble team used this trick to find a lone dark object, very likely a black hole, about five thousand light-years away. The star behind it brightened for two hundred and seventy days."]),
    card("c3", "THE OORT CLOUD", "STEP 2"),
    dict(key="oort", scene="bh9_oort", lines=[
        "Before we go deeper, a quick ask: if you're enjoying this, tap like and subscribe. It genuinely helps the channel.",
        "Step two. The black hole drifts into the Ort cloud itself, thousands of times farther out than Earth.",
        "Stars near us move at tens of kilometres per second. At thirty kilometres per second, by our rough math, crossing one light-year takes about ten thousand years. So this is slow.",
        "As it moves, it tugs on icy bodies out there. NASA says there may be billions, or even trillions, of them. Some get flung out into interstellar space. Others get nudged onto long falls toward the Sun.",
        "This kind of thing is coming. In about one point three million years, a star called Gleezuh seven-ten will pass through the Ort cloud. ESA's Guy-uh data suggests it will come within about sixteen thousand times the Earth-Sun distance, and could send a shower of comets our way.",
        "Our black hole would do the same, with ten times the mass of the Sun. And you still wouldn't see it."],
         opts=dict(cta=0)),
    card("c4", "PAST NEPTUNE", "STEP 3"),
    dict(key="nep", scene="bh9_nep", lines=[
        "Step three. The black hole keeps coming, to about a hundred times the Earth-Sun distance. That's a little over three times as far out as Neptune.",
        "Now the planets notice. By our rough math, at that range, it pulls on Neptune roughly as hard as the Sun does.",
        "Neptune's neat, nearly circular orbit would get stretched and tilted. Uranus's too. The outer Solar System would never be quite the same.",
        "Even far gentler encounters matter. In twenty twenty-four, astronomers Nathan Kaib and Sean Raymond showed that stars passing far outside the planets, including a Sun-like star about two point eight million years ago, make it harder to reconstruct Earth's orbit, and its climate, more than fifty million years back.",
        "Those stars stayed thousands of times farther out than Earth. Ours is at a hundred, with ten Suns of mass."]),
    card("c5", "INSIDE THE ORBITS", "STEP 4"),
    dict(key="inner", scene="bh9_inner", lines=[
        "Step four. The black hole sails into the inner Solar System, as close as the asteroid belt.",
        "At about three times the Earth-Sun distance, by our rough math, it pulls on Earth as hard as the Sun does. Now there are two masters, and the black hole is ten times heavier.",
        "What happens next depends on its exact path. Earth's orbit could be stretched into a long ellipse. Earth could be flung out of the Solar System altogether. Or it could be captured, and end up circling the black hole instead of the Sun.",
        "And what would you see? Not a black ball. A small patch of sky where the stars look wrong. Stars behind it get smeared into arcs, and sometimes into a ring of light, as their light bends around it.",
        "Here's a surprise. The tides it raised on Earth would be fairly small. By our rough math, about a third of the Sun's tide. It's the orbits that would get you, not the oceans."]),
    card("c6", "TOO CLOSE", "STEP 5"),
    dict(key="fall", scene="bh9_fall", lines=[
        "Step five. What if you went right up to it?",
        "Gravity gets stronger the closer you are. So if you fall feet first, your feet are pulled harder than your head. Scientists really do call what happens next spaghettification.",
        "By our rough math, about a thousand kilometres out, the difference between the pull on your feet and on your head would already be hundreds of times Earth's gravity. You'd be stretched apart long before you reached the sixty-kilometre horizon.",
        "Strangely, bigger black holes are gentler at the edge. At the giant one in the middle of our galaxy, about four million times the mass of the Sun, you could cross the horizon before the stretching got bad. You just could never come back out."]),
    dict(key="twist", scene="bh9_twist", lines=[
        "But here's the twist. The black hole next door might not be hypothetical at all.",
        "Far beyond Neptune, a handful of small icy worlds have strangely lined-up orbits. In twenty sixteen, astronomers Konstantin Ba-tee-ghin and Mike Brown suggested that a hidden planet, several times the mass of Earth, might be herding them. They called it Planet Nine.",
        "Nobody has found it. So in twenty twenty, physicists Yah-koob Sholtz and James Unwin asked a wild question. What if Planet Nine isn't a planet? What if it's a tiny black hole, left over from the very early universe?",
        "With the mass of several Earths, its event horizon would be about the size of a grapefruit. That's why telescopes could miss it.",
        "To be clear, this is a long shot. The authors say so themselves. Black holes like that have never been confirmed, and Planet Nine may not exist at all. New telescopes, like the Rubin Observatory, are searching the outer Solar System right now.",
        "But if it is out there, the closest black hole wouldn't be six hundred and fifty light-years away. It would be orbiting our own Sun."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="bh9_end", lines=[
        "So a black hole next door would be dark, quiet, and patient. From far away, it's no worse than a star. Up close, it rewrites orbits, and then everything else.",
        "And Guy-uh B H twenty-one, six hundred and fifty light-years away, is only close by galaxy standards. Would you want to know if there's a black hole past Neptune? Tell me in the comments."],
         hold=1.6, opts=dict(q="A BLACK HOLE PAST NEPTUNE?")),
]
L1_CH = [("hook", "The closest black hole we know"), ("c0", "How Gaia found it"), ("c1", "The rules"),
         ("c2", "Step 1: one light-year"), ("c3", "Step 2: the Oort cloud"), ("c4", "Step 3: past Neptune"),
         ("c5", "Step 4: inside the orbits"), ("c6", "Step 5: too close"), ("twist", "Is Planet Nine a black hole?"),
         ("outro", "Would you want to know?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="bh9_hook", lines=["The closest black hole we know of is about six hundred and fifty light-years away. And it was hiding in plain sight."],
         opts=dict(mode="short", hook="THE CLOSEST BLACK HOLE"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="a2", scene="bh9_news", lines=["On December second, ESA's Guy-uh mission released its biggest map of the stars yet."],
         opts=dict(seq=["gaia"], badge="ESA GAIA · 2 DEC 2026")),
    dict(key="a3", scene="bh9_news", lines=["Some stars were looping around nothing. Something dark and heavy was pulling on them."],
         opts=dict(seq=["wobble"], badge="A STAR ORBITING NOTHING")),
    dict(key="a4", scene="bh9_news", lines=["That's how Guy-uh found twenty-six sleeping black holes. Twenty-three are new.",
                                           "Like and subscribe for more space."],
         opts=dict(seq=["count"], cta=1, badge="26 DORMANT BLACK HOLES")),
    dict(key="a5", scene="bh9_news", lines=["The closest, Guy-uh B H twenty-one, has about ten times the Sun's mass, and a white dwarf partner. The first pair like that ever confirmed."],
         opts=dict(seq=["bh21"], badge="GAIA BH21 · ≈650 LY"), sfx=[("pop", "L0+0.3")]),
    dict(key="a6", scene="bh9_news", lines=["And one study, not yet peer-reviewed, already claims a closer one."],
         opts=dict(seq=["unknown"], badge="NOT YET REVIEWED")),
    dict(key="a7", scene="bh9_endshort", lines=["So what if a black hole was next door? Full story on the channel."], hold=1.4,
         opts=dict(top="A BLACK HOLE NEXT DOOR?")),
]
S2 = [  # standalone: swap the Sun for a black hole
    dict(key="s1", scene="bh9_sun", lines=["What if the Sun suddenly turned into a black hole?"],
         opts=dict(mode="hook", hook="THE SUN BECOMES A BLACK HOLE?"), sfx=[("whoosh", "L0+0.2")]),
    dict(key="s2", scene="bh9_sun", lines=["Same mass, squeezed into a ball about six kilometres wide."],
         opts=dict(mode="size", badge="≈6 KM WIDE"), sfx=[("pop", "L0+0.5")]),
    dict(key="s3", scene="bh9_sun", lines=["For about eight minutes, nothing changes. Sunlight already on its way keeps arriving, and gravity's news travels at light speed too."],
         opts=dict(mode="delay", badge="8 MINUTES")),
    dict(key="s4", scene="bh9_sun", lines=["Then the sky goes dark. But Earth doesn't fall in. It keeps orbiting, on the same path."],
         opts=dict(mode="orbit", badge="SAME ORBIT")),
    dict(key="s5", scene="bh9_sun", lines=["Black holes don't suck. From far away, they pull like anything else of the same mass.",
                                          "Like and subscribe for more what-ifs."],
         opts=dict(mode="nosuck", cta=1, badge="BLACK HOLES DON'T SUCK")),
    dict(key="s6", scene="bh9_sun", lines=["The real problem is the cold. With no sunlight, Earth slowly freezes."],
         opts=dict(mode="cold", badge="NO SUNLIGHT")),
    dict(key="s7", scene="bh9_sun", lines=["Good news: it can't happen. NASA says a star needs about twenty times the Sun's mass to become a black hole. Ours will end as a white dwarf."],
         opts=dict(mode="cant", badge="IT CAN'T HAPPEN")),
    dict(key="s8", scene="bh9_endshort", lines=["But what if a black hole was next door? Full story on the channel."], hold=1.4,
         opts=dict(top="A BLACK HOLE NEXT DOOR?", look="fr")),
]

VIDEOS = {"b9_blackhole": L1, "short_b9_blackhole": S1, "short_b9_sunbh": S2}
CHAPTERS = {"b9_blackhole": L1_CH}
MUSIC = {"b9_blackhole": "bh9_gravity", "short_b9_blackhole": "bh9_gravity_s", "short_b9_sunbh": "bh9_frost_s"}
TTS_MAP = {
    "Guy-uh B H twenty-one": "Gaia BH21",
    "Guy-uh": "Gaia",
    "B H twenty-one": "BH21",
    "Sholtz's star": "Scholz's star",
    "Yah-koob Sholtz": "Jakub Scholtz",
    "Ort cloud": "Oort cloud",
    "Gleezuh seven-ten": "Gliese 710",
    "Ba-tee-ghin": "Batygin",
    "December second": "December 2",
    "twenty twenty-two": "2022",
    "twenty twenty-four": "2024",
    "twenty twenty": "2020",
    "twenty sixteen": "2016",
    "six hundred and fifty light-years": "650 light-years",
    "four hundred and twenty light-years": "420 light-years",
    "two point eight billion": "2.8 billion",
    "two point eight million": "2.8 million",
    "one point three million": "1.3 million",
    "zero point eight light-years": "0.8 light-years",
    "two hundred and seventy days": "270 days",
    "sixty-kilometre": "60-kilometre",
    "sixty kilometres": "60 kilometres",
    "sixty-three thousand": "63,000",
    "sixteen thousand times": "16,000 times",
    "seventy thousand years": "70,000 years",
    "five thousand light-years": "5,000 light-years",
    "ten thousand years": "10,000 years",
    "thirty kilometres per second": "30 kilometres per second",
    "a thousand kilometres": "1,000 kilometres",
    "eighty light-years": "80 light-years",
    "thirty-seven times": "37 times",
    "twenty-six dormant": "26 dormant",
    "twenty-six sleeping": "26 sleeping",
    "Twenty-three of them": "23 of them",
    "Twenty-three are new": "23 are new",
    "six kilometres wide": "6 kilometres wide",
}

META = {
    "b9_blackhole": dict(
        title="What If a Black Hole Was Next Door?",
        hook=("On 2 December 2026, ESA's Gaia mission named the closest black hole we know of: Gaia BH21, about 650 light-years away, "
              "with about ten times the Sun's mass and a white-dwarf partner. So what if a black hole came much closer? "
              "Step by step, from one light-year to the Oort cloud, past Neptune and into the planets' orbits, with the real physics of "
              "gravity, lensing and spaghettification, and the long-shot idea that Planet Nine could be a black hole."),
        tags=["black hole", "closest black hole", "Gaia BH21", "Gaia DR4", "Gaia data release 4", "ESA Gaia", "dormant black holes",
              "black hole next door", "what if a black hole", "Oort cloud", "Scholz's star", "Gliese 710", "gravitational lensing",
              "spaghettification", "Planet Nine", "primordial black hole", "space", "astronomy", "science", "what if"],
        hashtags="#whatif #science #space", parent=None),
    "short_b9_blackhole": dict(
        title="We Just Found the Closest Black Hole #shorts",
        hook=("ESA's Gaia Data Release 4 (2 Dec 2026) found 26 dormant black holes by the loops they make their partner stars trace, 23 of them new. "
              "The closest, Gaia BH21, is about 650 light-years away with a white-dwarf partner. A closer claim (about 420 light-years) is not yet peer-reviewed."),
        tags=["closest black hole", "Gaia BH21", "Gaia DR4", "ESA Gaia", "dormant black holes", "white dwarf", "black hole", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b9_blackhole"),
    "short_b9_sunbh": dict(
        title="What If the Sun Became a Black Hole? #shorts",
        hook=("Swap the Sun for a black hole of the same mass and Earth keeps orbiting on the same path: black holes don't suck. "
              "It would be only about 6 km wide, nothing would change for about 8 minutes, and then the cold sets in. Luckily, the Sun is far too light to ever become one."),
        tags=["sun black hole", "what if the sun became a black hole", "black hole", "event horizon", "Schwarzschild radius", "speed of gravity",
              "white dwarf", "the sun", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b9_blackhole"),
}
