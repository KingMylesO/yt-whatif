"""Batch 08 SPACE topic (happening now / coming up): What If a Meteor Storm Hit Tonight? (+ teaser and Phaethon Shorts).

News peg: the Geminids peak around 14 December 2026 (IMO 2026 calendar: broad, moon-free maximum centred 14 Dec 14h UT,
ZHR 150; EarthSky: best night 13-14 Dec, waxing crescent ~18% lit). The storm itself is hypothetical, set at the
1966 Leonid peak rate (~40 per second at Kitt Peak). Parent body of the Geminids: 3200 Phaethon (DESTINY+ flyby FY2030).
Scene prefix mt8_ = scenes_b8_meteor.py. TTS spellings map back to captions through TTS_MAP.
"""
CARD = 1.9

def card(key, text, label="METEOR STORM"):
    return dict(key=key, scene="mt8_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="mt8_hook", lines=[
        "Forty shooting stars every second. That's what observers in Arizona saw, one November night in nineteen sixty-six.",
        "Two weeks from now, the Geminids will give you maybe one a minute, if your sky is dark and clear.",
        "So what if a real meteor storm hit tonight? Not one a minute. Forty a second."],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="mt8_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF A METEOR STORM", l2="HIT TONIGHT?")),
    dict(key="news", scene="mt8_news", lines=[
        "First, what's actually coming. The Geminids are one of the strongest meteor showers of the year, and they return every December.",
        "The International Meteor Organization's calendar puts this year's peak on December fourteenth, at about one hundred and fifty meteors an hour, under perfect skies. EarthSky says the best night for most of us is the thirteenth into the fourteenth.",
        "And this year, the Moon is on your side. It's a thin crescent that sets in the evening, so the rest of the night stays dark.",
        "What's still unknown? The weather, and how many you'll really see. Perfect skies are rare, and light pollution cuts the count dramatically. From a dark site, EarthSky suggests fifty or more an hour. Beautiful. But nothing like a storm."]),
    dict(key="what", scene="mt8_what", lines=[
        "So what is a shooting star, really? It isn't a star at all. It's a speck of space dust, usually somewhere between a grain of sand and a pea.",
        "It arrives fast. Between about eleven and seventy-two kilometers a second. By our rough math, at the top speed, you could cross from New York to Los Angeles in under a minute.",
        "At that speed, the speck slams into the air, between about eighty and one hundred and twenty kilometers up. It excites a thin column of atoms along its path, and they glow. The grain itself is gone in moments.",
        "Scientists use three words for this. Out in space, it's a meteoroid. The streak of light is a meteor. And if a piece ever survives to the ground, that's a meteorite."]),
    card("c0", "THE RULES"),
    dict(key="rules", scene="mt8_rules", lines=[
        "A meteor shower happens when Earth plows through a stream of dust, left behind by a comet, or something like one.",
        "All the dust is moving in parallel. So every meteor seems to fly out from one spot in the sky, called the radiant. It's a perspective trick, like railway tracks that seem to meet in the distance.",
        "A storm is a shower turned all the way up. The American Meteor Society draws the line at a thousand meteors an hour, or more.",
        "So here are our rules. Tonight, Earth runs into an unusually dense ribbon of comet dust. You're somewhere dark, with clear skies. And the rate climbs to what Arizona saw in nineteen sixty-six. Forty a second. About one hundred and forty-four thousand an hour.",
        "That's roughly a thousand times the Geminids at their very best."]),
    card("c1", "9 PM: THE FIRST STREAKS"),
    dict(key="evening", scene="mt8_evening", lines=[
        "It starts quietly. The radiant climbs above the horizon, and a few meteors streak across the sky. Nothing special yet.",
        "Then you notice a pattern. Trace any streak backwards, and it leads to the same spot.",
        "People noticed that before. In November eighteen thirty-three, a Leonid storm lit up the skies over North America. Estimates run from fifty thousand to one hundred and fifty thousand meteors an hour.",
        "Many people were frightened. Some took it as an omen.",
        "But a Yale professor, Denison Olmsted, collected eyewitness reports from across the country. He worked out that the meteors came from a fixed point in the sky, in the constellation Leo. They weren't weather. They were coming from space."]),
    card("c2", "MIDNIGHT: IT BUILDS"),
    dict(key="midnight", scene="mt8_midnight", lines=[
        "By midnight, the radiant is high, and the count is climbing. One a minute. Then one every few seconds. Then several at once.",
        "They don't all look the same. Some are faint and quick. Others are bright enough to make you gasp. EarthSky notes that Geminid meteors, in particular, tend to be bright, and often colorful.",
        "Speed matters too. Leonid dust hits the air at about seventy-one kilometers a second. Geminids, at about thirty-five. Let's say our storm is the fast kind, so most streaks are short, sharp flashes.",
        "In nineteen sixty-six, eyewitnesses across the United States struggled to describe it. One said: It looked like every star in the sky was falling. Another: The sky was full. It took your breath away."]),
    card("c3", "3 AM: THE PEAK"),
    dict(key="peak", scene="mt8_peak", lines=[
        "Now it peaks. Forty meteors a second. More streaks than you can follow, in every part of the sky, all pointing back to one spot.",
        "If you tried to count them, one number per second, you'd fall thirty-nine behind every single second.",
        "So, is it dangerous? For you, on the ground, no. The American Meteor Society says a meteor storm presents no real danger to the viewer, who is protected by miles of atmosphere.",
        "Shower dust is fragile comet crumbs, and it burns up high above the clouds. Most visible meteors come from grains weighing less than a gram or two. A storm is a light show, not an attack."]),
    card("c4", "MEANWHILE, IN ORBIT"),
    dict(key="orbit", scene="mt8_orbit", lines=[
        "We're halfway through the night, so here's a quick favour. If you're enjoying this, hit like and subscribe. It really helps the channel.",
        "Up in orbit, it's a different story. Satellites don't have an atmosphere to hide behind.",
        "In August nineteen ninety-three, during a strong Perseid shower, the European communications satellite Olympus began to tumble. NASA's Meteoroid Environment Office says a Perseid meteoroid struck near its electronics, and the burst of plasma disabled a gyroscope.",
        "Controllers got it back under control days later. But by then, it had used up nearly all its fuel. The mission was over.",
        "That's why NASA now sends shower forecasts to spacecraft operators. Before a big shower, they can turn solar panels edge-on to the stream, point sensitive equipment away from the radiant, and close shutters over delicate optics.",
        "With a full storm on the way, operators would have a very busy night."],
         opts=dict(cta=0)),
    card("c5", "WHAT ABOUT BIG ROCKS?"),
    dict(key="fireball", scene="mt8_fireball", lines=[
        "What about something bigger? A meteor brighter than the planet Venus is called a fireball. Truly big ones are rare.",
        "In twenty thirteen, a house-sized space rock entered the air over Chelyabinsk, in Russia, at more than eighteen kilometers a second. It blew apart about twenty-three kilometers up, releasing energy equal to about four hundred and forty thousand tons of TNT.",
        "The shock wave broke windows across more than five hundred square kilometers. More than sixteen hundred people were hurt, mostly by broken glass.",
        "But that rock had nothing to do with a meteor shower. Shower dust is made of crumbs. So a storm, even a huge one, doesn't bring a Chelyabinsk with it."]),
    card("c6", "SEEING IT COMING"),
    dict(key="forecast", scene="mt8_forecast", lines=[
        "So could a storm take us completely by surprise? These days, probably not.",
        "In the eighteen sixties, astronomers realized that meteor showers follow the paths of comets. Giovanni Skya-pa-relli linked the August Perseids to comet Swift-Tuttle.",
        "Every time a comet swings past the Sun, it sheds a fresh trail of dust. Over the centuries, those trails drift apart, like separate ribbons. A storm happens when Earth passes right through a young, dense one.",
        "In nineteen ninety-nine, astronomers David Asher and Robert McNaught used this idea to forecast a Leonid storm, peaking around two oh eight in the morning, universal time. The Royal Astronomical Society said their prediction was spot on.",
        "Today, forecasters can often name the night, and even the hour. What they still struggle with is how strong it will be."]),
    card("c7", "THE MORNING AFTER"),
    dict(key="dust", scene="mt8_dust", lines=[
        "By sunrise, our storm is over. The sky turns blue. And the dust keeps settling, just as it does every single day.",
        "How much space material hits Earth every day? Nobody knows exactly. NASA gives a figure of about forty-eight tons. But in one major review, estimates ranged from about five tonnes to about three hundred tonnes a day, depending on how you measure.",
        "In Antarctica, a French-led team spent about twenty years sifting tiny space particles out of the snow. They estimate that about five thousand two hundred tonnes reach the ground every year, almost all as microscopic dust.",
        "So you already live under a gentle, invisible rain of space dust. A storm just makes it visible."]),
    card("c8", "THE ROCK COMET"),
    dict(key="phaethon", scene="mt8_phaethon", lines=[
        "And that brings us back to December. Most meteor showers come from comets. The Geminids don't seem to.",
        "Their source is thirty-two hundred Fay-uh-thon, a rock about five kilometers wide, first spotted in nineteen eighty-three in images from the IRAS satellite.",
        "It swings closer to the Sun than Mercury ever does, to within about twenty-one million kilometers. At that point, its surface can bake at more than seven hundred degrees Celsius.",
        "Near the Sun, it even grows a faint tail. But in twenty twenty-three, a Caltech-led team found that the tail is sodium gas, not dust.",
        "So where did the Geminid dust come from? The team suspects that a few thousand years ago, something violent threw off about a billion tons of material. Exactly what happened is still unknown.",
        "Meanwhile, the shower has grown. In the mid eighteen hundreds, it gave ten or twenty meteors an hour. Today, up to one hundred and twenty. Japan's DESTINY plus spacecraft is planned to launch in twenty twenty-eight, and fly past Fay-uh-thon around twenty thirty."]),
    dict(key="twist", scene="mt8_twist", lines=[
        "And here's the twist. A real meteor storm may already be on the calendar.",
        "The Leonids' parent comet, Tempel-Tuttle, comes back about every thirty-three years. Meteor scientist Jeremy Vo-bye-yon told Space.com that the next big Leonid outburst could come in twenty thirty-four, with rates of up to two thousand an hour.",
        "A new study, not yet peer-reviewed, also points to storm-level rates in twenty thirty-three and twenty thirty-four. But its error bars are huge.",
        "And a nineteen sixty-six-style storm, at forty a second? That's off the table. Jupiter is expected to nudge the comet's path in twenty twenty-nine. According to Space.com, that makes a repeat all but impossible until at least the early twenty-second century.",
        "Storms this strong really happened, in eighteen thirty-three and nineteen sixty-six. But if you want to see the biggest kind yourself, you may need to wait about a hundred years."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="mt8_end", lines=[
        "So a meteor storm tonight would be the best free show on Earth. Harmless on the ground, busy in orbit, and gone by sunrise.",
        "Until then, the Geminids peak on the night of December thirteenth. If a storm were forecast for tonight, where would you go to watch it? Tell me in the comments."],
         hold=1.6, opts=dict(q="WHERE WOULD YOU WATCH?")),
]
L1_CH = [("hook", "Forty meteors a second"), ("news", "The Geminids, December 2026"), ("what", "What a shooting star really is"),
         ("c0", "The rules: shower vs storm"), ("c1", "9 PM: the first streaks"), ("c2", "Midnight: it builds"),
         ("c3", "3 AM: the peak"), ("c4", "Meanwhile, in orbit"), ("c5", "What about big rocks?"),
         ("c6", "Seeing it coming"), ("c7", "The morning after"), ("c8", "The rock comet: 3200 Phaethon"),
         ("twist", "The next storm is on the calendar"), ("outro", "Where would you watch?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="mt8_hook", lines=["Forty shooting stars every second."], opts=dict(mode="short", hook="40 METEORS A SECOND")),
    dict(key="a2", scene="mt8_midnight", lines=["That's what observers in Arizona saw during the Leonid meteor storm of nineteen sixty-six. About one hundred and forty-four thousand an hour."],
         opts=dict(seq=["p1966", "quotes"], badge="1966 LEONIDS")),
    dict(key="a3", scene="mt8_what", lines=["Each one is a speck of comet dust, from sand-grain to pea size, hitting the air at up to seventy-two kilometers a second."],
         opts=dict(seq=["size", "speed"], badge="SAND-GRAIN SPECKS")),
    dict(key="a4", scene="mt8_rules", lines=["A storm is when Earth hits a dense ribbon of that dust. A thousand meteors an hour, or more.",
                                            "Like and subscribe for more what-ifs."],
         opts=dict(seq=["stream", "scale"], cta=1, badge="1,000+ AN HOUR")),
    dict(key="a5", scene="mt8_peak", lines=["On the ground, you're safe. It all burns up high above the clouds."],
         opts=dict(seq=["air"], badge="80–120 KM UP")),
    dict(key="a6", scene="mt8_orbit", lines=["In orbit, it's riskier. In nineteen ninety-three, a Perseid meteoroid sent a European satellite tumbling."],
         opts=dict(seq=["olympus", "fuel"], badge="SATELLITE HIT")),
    dict(key="a7", scene="mt8_news", lines=["And this month, the Geminids peak on the night of December thirteenth."],
         opts=dict(seq=["cal"], badge="13–14 DECEMBER")),
    dict(key="a8", scene="mt8_endshort", lines=["Full story on the channel."], hold=1.4, opts=dict(top="METEOR STORM?")),
]
S2 = [  # standalone: the Geminids come from a rock (3200 Phaethon)
    dict(key="p1", scene="mt8_phaethon", lines=["One of the year's best meteor showers comes from a rock, not a comet."],
         opts=dict(seq=["hookna"], look="na", hook="A SHOWER FROM A ROCK?")),
    dict(key="p2", scene="mt8_phaethon", lines=["Most showers are comet dust. But the Geminids, which peak on the night of December thirteenth, come from thirty-two hundred Fay-uh-thon, a rock about five kilometers wide."],
         opts=dict(seq=["rock", "geminids"], look="na", badge="3200 PHAETHON")),
    dict(key="p3", scene="mt8_phaethon", lines=["It swings closer to the Sun than Mercury does. Its surface can bake at over seven hundred degrees Celsius."],
         opts=dict(seq=["orbit", "hot"], look="na", badge="700 °C+")),
    dict(key="p4", scene="mt8_phaethon", lines=["Near the Sun, it grows a tail. But in twenty twenty-three, a Caltech-led team found the tail is sodium gas, not dust.",
                                               "Like and subscribe for more what-ifs."],
         opts=dict(seq=["tail", "filters"], look="na", cta=1, badge="SODIUM, NOT DUST")),
    dict(key="p5", scene="mt8_phaethon", lines=["So where did the dust come from? Scientists suspect a violent event, a few thousand years ago, threw off about a billion tons. Nobody knows what."],
         opts=dict(seq=["burst", "grow"], look="na", badge="≈1 BILLION TONS")),
    dict(key="p6", scene="mt8_phaethon", lines=["Japan's DESTINY plus spacecraft is planned to launch in twenty twenty-eight, and fly past it around twenty thirty."],
         opts=dict(seq=["destiny"], look="na", badge="DESTINY+")),
    dict(key="p7", scene="mt8_endshort", lines=["So what if a meteor storm hit tonight? Full story on the channel."], hold=1.4,
         opts=dict(top="METEOR STORM?", look="na")),
]

VIDEOS = {"b8_meteor": L1, "short_b8_meteor": S1, "short_b8_phaethon": S2}
CHAPTERS = {"b8_meteor": L1_CH}
MUSIC = {"b8_meteor": "meteor", "short_b8_meteor": "meteor_s", "short_b8_phaethon": "sodium_s"}
TTS_MAP = {
    "thirty-two hundred Fay-uh-thon": "3200 Phaethon",
    "Fay-uh-thon": "Phaethon",
    "Giovanni Skya-pa-relli": "Giovanni Schiaparelli",
    "Jeremy Vo-bye-yon": "Jérémie Vaubaillon",
    "DESTINY plus": "DESTINY+",
    "two oh eight in the morning, universal time": "2:08 a.m. Universal Time",
    "nineteen sixty-six-style": "1966-style",
    "nineteen sixty-six": "1966",
    "nineteen ninety-three": "1993",
    "nineteen ninety-nine": "1999",
    "nineteen eighty-three": "1983",
    "eighteen thirty-three": "1833",
    "eighteen sixties": "1860s",
    "eighteen hundreds": "1800s",
    "twenty thirteen": "2013",
    "twenty twenty-three": "2023",
    "twenty twenty-eight": "2028",
    "twenty twenty-nine": "2029",
    "twenty thirty-three": "2033",
    "twenty thirty-four": "2034",
    "twenty thirty": "2030",
    "December fourteenth": "December 14",
    "December thirteenth": "December 13",
    "the thirteenth into the fourteenth": "the 13th into the 14th",
    "twenty-second century": "22nd century",
    "one hundred and forty-four thousand": "144,000",
    "fifty thousand to one hundred and fifty thousand": "50,000 to 150,000",
    "one hundred and fifty meteors an hour": "150 meteors an hour",
    "eighty and one hundred and twenty kilometers": "80 and 120 kilometers",
    "eleven and seventy-two kilometers": "11 and 72 kilometers",
    "seventy-two kilometers": "72 kilometers",
    "seventy-one kilometers": "71 kilometers",
    "at about thirty-five.": "at about 35.",
    "four hundred and forty thousand tons": "440,000 tons",
    "five hundred square kilometers": "500 square kilometers",
    "sixteen hundred people": "1,600 people",
    "eighteen kilometers a second": "18 kilometers a second",
    "twenty-three kilometers up": "23 kilometers up",
    "forty-eight tons": "48 tons",
    "five thousand two hundred tonnes": "5,200 tonnes",
    "about five tonnes to about three hundred tonnes": "about 5 tonnes to about 300 tonnes",
    "twenty-one million kilometers": "21 million kilometers",
    "seven hundred degrees Celsius": "700 degrees Celsius",
    "ten or twenty meteors": "10 or 20 meteors",
    "up to one hundred and twenty": "up to 120",
    "thirty-three years": "33 years",
    "two thousand an hour": "2,000 an hour",
    "thirty-nine behind": "39 behind",
    "five kilometers wide": "5 kilometers wide",
}

_SRC = "Narration uses an AI voice. Animation and music are original."
META = {
    "b8_meteor": dict(
        title="What If a Meteor Storm Hit Tonight?",
        hook=("In two weeks the Geminids peak (night of 13-14 December 2026; IMO puts the maximum on 14 December at about 150 meteors "
              "an hour under perfect skies). But in 1966, observers in Arizona saw about 40 meteors every second. So what if a real "
              "meteor storm hit tonight? What you'd see, why it's harmless on the ground, what it means for satellites, how storms are "
              "forecast, and the strange rock behind the Geminids."),
        tags=["meteor storm", "meteor shower", "Geminids", "Geminids 2026", "Leonids", "1966 Leonids", "3200 Phaethon", "shooting stars",
              "meteor", "meteoroid", "Chelyabinsk", "space", "astronomy", "science", "what if"],
        hashtags="#whatif #science #space", parent=None),
    "short_b8_meteor": dict(
        title="What If 40 Meteors Fell Every Second? #shorts",
        hook="In 1966, observers in Arizona saw about 40 Leonid meteors every second. Here's what a meteor storm is, and why it's harmless on the ground but risky in orbit. The Geminids peak on the night of 13-14 December 2026.",
        tags=["meteor storm", "Leonids", "1966 Leonids", "Geminids", "meteor shower", "shooting stars", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b8_meteor"),
    "short_b8_phaethon": dict(
        title="This Meteor Shower Comes From a Rock #shorts",
        hook="The Geminids (peak night 13-14 December 2026) come from 3200 Phaethon, a 5-km rock that swings inside Mercury's orbit. Its tail turned out to be sodium gas, not dust, and JAXA's DESTINY+ plans to fly past it around 2030.",
        tags=["3200 Phaethon", "Geminids", "Geminids 2026", "rock comet", "DESTINY+", "JAXA", "meteor shower", "asteroid", "space", "what if", "shorts"],
        hashtags="#whatif #science #space", parent="b8_meteor"),
}
