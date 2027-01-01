"""Batch 14 (Friday run, 2027-01-01) extra Shorts: two news-tied Shorts and The Crush Files #6 and #7.

  short_b14_eclipse : total solar eclipse of 2 Aug 2027 (NASA 2027 sky guide, 31 Dec 2026); the shadow stops over Luxor. ex14_ = scenes_b14_extras.py
  short_b14_mito    : NASA NIAC Phase II "MitoMars", 18 Dec 2026 (Hinshaw, NASA Ames): own mitochondria as spares against radiation.
  short_b14_words   : Crush Files #6, forgetting words (James et al. 2018; Nauts et al. 2012). cf14_ = scenes_b14_crush.py, theatre stage.
  short_b14_sight   : Crush Files #7, love at first sight (Zsok et al. 2017; Willis & Todorov 2006; YouGov 2015). Railway platform.
"""
ECL = [
    dict(key="e1", scene="ex14_eclipse", lines=["On the second of August, twenty twenty-seven, the Sun goes out over Egypt. What if it never came back?"],
         opts=dict(mode="hook", hook="A NEVER-ENDING ECLIPSE?"), sfx=[("whoosh", "L0+0.35"), ("rumble", "L0+0.5")]),
    dict(key="e2", scene="ex14_eclipse", lines=["Near Luxor, it'll be dark for up to six minutes and twenty-three seconds."],
         opts=dict(mode="map", badge="2 AUGUST 2027"), sfx=[("whoosh", 0.0), ("pop", "L0+0.35")]),
    dict(key="e3", scene="ex14_eclipse", lines=["Now freeze it. The Moon's shadow stops, and parks. It's only about two hundred and sixty kilometres wide."],
         opts=dict(mode="park", badge="THE SHADOW PARKS"), sfx=[("click", "L0+0.5")]),
    dict(key="e4", scene="ex14_eclipse", lines=["Inside it, the bees go silent. During the twenty seventeen eclipse, microphones at sixteen sites caught just one buzz.",
                                                "Like and subscribe, while it's dark."],
         opts=dict(mode="bees", cta=1, badge="ONE. SINGLE. BUZZ."), sfx=[("pop", "L0+0.85")]),
    dict(key="e5", scene="ex14_eclipse", lines=["Then the clouds go. The ground cools, warm air stops rising, and small, fluffy clouds fade away."],
         opts=dict(mode="clouds", badge="THE CLOUDS VANISH"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="e6", scene="ex14_eclipse", lines=["But it isn't the end of the world. Drive about a hundred and thirty kilometres, and a sliver of Sun comes back."],
         opts=dict(mode="drive", badge="OUR ROUGH MATH"), sfx=[("pop", "L0+0.75")]),
    dict(key="e7", scene="ex14_eclipse", lines=["In nineteen seventy-three, seven scientists chased the shadow in a supersonic jet, and got seventy-four minutes."],
         opts=dict(mode="jet", badge="THE RECORD · 1973"), sfx=[("whoosh", "L0+0.2"), ("pop", "L0+0.8")]),
    dict(key="e8", scene="ex14_end", lines=["Now, what if the rain never ended, either? Full story on the channel."], hold=1.2,
         opts=dict(look="rain", top="AND ENDLESS RAIN?")),
]
MITO = [
    dict(key="m1", scene="ex14_mito", lines=["What if you could swap your body's batteries for fresh ones?"],
         opts=dict(mode="hook", hook="SWAP YOUR BATTERIES?"), sfx=[("click", "L0+0.5"), ("pop", "L0+0.85")]),
    dict(key="m2", scene="ex14_mito", lines=["Your cells are full of tiny power stations called mitochondria. They make more than ninety percent of your energy."],
         opts=dict(mode="power", badge="MEET YOUR MITOCHONDRIA"), sfx=[("whoosh", 0.0)]),
    dict(key="m3", scene="ex14_mito", lines=["Most scientists think they were once bacteria. A bigger cell swallowed one, and never let it leave."],
         opts=dict(mode="swallow", badge="~1.5 BILLION YEARS AGO"), sfx=[("pop", "L0+0.65")]),
    dict(key="m4", scene="ex14_mito", lines=["On a long trip to Mars, space radiation can damage them. So in December, NASA funded the next step of a rescue plan.",
                                            "Like and subscribe to stay charged."],
         opts=dict(mode="mars", cta=1, badge="NEW · DECEMBER 2026"), sfx=[("whoosh", "L0+0.25")]),
    dict(key="m5", scene="ex14_mito", lines=["Before launch, you'd save some healthy ones. If your cells got hurt, you'd inject your own spares."],
         opts=dict(mode="pack", badge="PACK YOUR SPARES"), sfx=[("click", "L0+0.4")]),
    dict(key="m6", scene="ex14_mito", lines=["Antibodies would guide them to the damaged cells. So far, it's been tried on cells in a lab. Next, mice."],
         opts=dict(mode="guide", badge="STILL VERY EARLY"), sfx=[("pop", "L0+0.55"), ("pop", "L0+0.9")]),
    dict(key="m7", scene="ex14_mito", lines=["Doctors in Boston have tried something similar, to help a few newborns' hearts. That's still an experiment, too."],
         opts=dict(mode="heart", badge="ALREADY TRIED ON EARTH"), sfx=[("pop", "L0+0.5")]),
    dict(key="m8", scene="ex14_end", lines=["So you reach Mars, fully charged. Is anybody home? Full story on the channel."], hold=1.2,
         opts=dict(look="mars", top="IS ANYBODY HOME?")),
]
WORDS = [
    dict(key="w1", scene="cf14_stage", lines=["Your crush says hi. And you forget every word you've ever learned."],
         opts=dict(mode="hook", hook="FORGOT HOW TO TALK?"), sfx=[("pop", "L0+0.15"), ("boom", "L0+0.5")]),
    dict(key="w2", scene="cf14_stage", lines=["Relax. The words are still in there. Scientists call it a tip-of-the-tongue moment. You know it, but you can't reach it."],
         opts=dict(mode="tongue", badge="TIP OF THE TONGUE"), sfx=[("whoosh", 0.0)]),
    dict(key="w3", scene="cf14_stage", lines=["In one study, people had to come up with words. The ones who thought they were being judged got stuck more often."],
         opts=dict(mode="judged", badge="ONE STUDY: BEING JUDGED"), sfx=[("click", "L0+0.5")]),
    dict(key="w4", scene="cf14_stage", lines=["And nobody feels like a judge quite like your crush.", "Like and subscribe. No talking needed."],
         opts=dict(mode="crush", cta=1, badge="THE TOUGHEST JUDGE"), sfx=[("pop", "L0+0.5")]),
    dict(key="w5", scene="cf14_stage", lines=["One idea is that making a good impression is hard work. Your brain is busy checking how you look, so there's less left for talking."],
         opts=dict(mode="busy", badge="ONE IDEA: TOO BUSY"), sfx=[("whoosh", 0.0)]),
    dict(key="w6", scene="cf14_stage", lines=["Dutch students did a simple colour test. The men got slower just from thinking a woman would watch them. The women didn't."],
         opts=dict(mode="stroop", badge="ONE SMALL STUDY"), sfx=[("pop", "L0+0.3")]),
    dict(key="w7", scene="cf14_stage", lines=["So if they said hi, and you said, thanks, you're fine. Your brain was just busy. More Crush Files on the channel."], hold=1.3,
         opts=dict(mode="end"), sfx=[("pop", "L0+0.35")]),
]
SIGHT = [
    dict(key="l1", scene="cf14_rail", lines=["One look, and you just know. But is love at first sight real?"],
         opts=dict(mode="hook", hook="LOVE AT FIRST SIGHT?"), sfx=[("pop", "L0+0.2")]),
    dict(key="l2", scene="cf14_rail", lines=["Your brain is certainly fast. In one study, people formed a first impression of a face in a tenth of a second."],
         opts=dict(mode="fast", badge="ONE TENTH OF A SECOND"), sfx=[("click", "L0+0.85")]),
    dict(key="l3", scene="cf14_rail", lines=["And in a twenty fifteen poll, about half of Americans said they believe in it."],
         opts=dict(mode="poll", badge="2015 POLL: 51% SAID YES"), sfx=[("pop", "L0+0.5")]),
    dict(key="l4", scene="cf14_rail", lines=["So a team led by Florian Zhohk went looking, with almost four hundred people. Thirty-two said it had happened to them.",
                                            "Like and subscribe, at first sight."],
         opts=dict(mode="team", cta=1, badge="THE LOVE HUNT"), sfx=[("pop", "L0+0.75")]),
    dict(key="l5", scene="cf14_rail", lines=["But it didn't look like deep love. They didn't report any extra closeness. It was mostly a strong pull."],
         opts=dict(mode="pull", badge="A STRONG PULL"), sfx=[("whoosh", "L0+0.7")]),
    dict(key="l6", scene="cf14_rail", lines=["And when it struck at the speed dates, it was never mutual. Not once."],
         opts=dict(mode="mutual", badge="IN ONE STUDY"), sfx=[("click", "L0+0.75")]),
    dict(key="l7", scene="cf14_rail", lines=["Couples do remember it, though. The team thinks some of them paint today's feelings over that first day."],
         opts=dict(mode="paint", badge="MEMORY ADDS COLOUR"), sfx=[("whoosh", "L0+0.5")]),
    dict(key="l8", scene="cf14_rail", lines=["So maybe it isn't love at first sight. It's a spark, and the love comes later. More Crush Files on the channel."], hold=1.3,
         opts=dict(mode="end"), sfx=[("pop", "L0+0.5")]),
]
VIDEOS = {"short_b14_eclipse": ECL, "short_b14_mito": MITO, "short_b14_words": WORDS, "short_b14_sight": SIGHT}
CHAPTERS = {}
MUSIC = {"short_b14_eclipse": "ex14_ecl_s", "short_b14_mito": "ex14_mito_s", "short_b14_words": "cf14_stage_s", "short_b14_sight": "cf14_rail_s"}
MUSIC_PRESETS = {
    "ex14_ecl_s": dict(chords=[[50, 57, 62, 63], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61]], bar=4.2, step=0.2625, bright=0.7),
    "ex14_mito_s": dict(chords=[[52, 59, 64, 66], [48, 55, 60, 67], [55, 62, 66, 69], [50, 57, 64, 66]], bar=3.2, step=0.2, bright=1.0),
    "cf14_stage_s": dict(chords=[[58, 62, 65, 69], [55, 62, 65, 70], [51, 58, 62, 67], [53, 60, 63, 69]], bar=3.0, step=0.1875, bright=0.95),
    "cf14_rail_s": dict(chords=[[52, 59, 64, 68], [49, 56, 59, 64], [45, 52, 59, 61], [47, 54, 59, 64]], bar=3.4, step=0.2125, bright=0.95),
}
TTS_MAP = {
    "Florian Zhohk": "Florian Zsok", "Zhohk": "Zsok",
    "second of August, twenty twenty-seven": "2nd of August, 2027", "until twenty one fourteen": "until 2114",
    "six minutes and twenty-three seconds": "6 minutes and 23 seconds", "two hundred and sixty kilometres": "260 kilometres",
    "twenty seventeen eclipse": "2017 eclipse", "sixteen sites": "16 sites", "a hundred and thirty kilometres": "130 kilometres",
    "nineteen seventy-three": "1973", "seventy-four minutes": "74 minutes", "more than ninety percent": "more than 90 percent",
    "twenty fifteen poll": "2015 poll", "almost four hundred people": "almost 400 people", "Thirty-two said": "32 said",
}
E_ = "The Crush Files: real science of crushes, every Friday. More Crush Files on the channel."
META = {
    "short_b14_eclipse": dict(title="What If the Eclipse Never Ended? #shorts", parent="b14_rain", hashtags="#whatif #space #eclipse",
        hook="On 2 August 2027, a total solar eclipse will darken the sky near Luxor, Egypt, for up to 6 minutes 23 seconds. What if the Moon's shadow simply stopped there? It's a thought experiment: a real shadow never parks. The 130 km drive is our rough math (half the width of the shadow's path). Never look at the Sun without proper eclipse glasses.",
        tags=["eclipse 2027", "total solar eclipse", "August 2 2027 eclipse", "Luxor", "Egypt", "eclipse of the century", "Moon shadow", "bees", "Concorde eclipse", "Sun", "astronomy", "space", "what if", "shorts"]),
    "short_b14_mito": dict(title="What If You Could Swap Your Cells' Batteries? #shorts", parent="b14_mars", hashtags="#whatif #humanbody #space",
        hook="In December 2026, NASA funded Phase II of MitoMars, a study of using an astronaut's own healthy mitochondria as spares after radiation damage. It has been tested on cells in a lab, with mice next, so nobody is swapping batteries yet. An explainer, not health advice.",
        tags=["mitochondria", "MitoMars", "NASA", "NIAC", "astronauts", "space radiation", "Mars mission", "powerhouse of the cell", "human body", "biology", "science news", "what if", "shorts"]),
    "short_b14_words": dict(title="Why You Forget Words Around Your Crush #shorts", parent="short_b14_sight", hashtags="#shorts #crush #science", end_line=E_,
        hook="Your crush says hi and your vocabulary leaves the building. In one 2018 study (Lori James and colleagues), people who believed they were being evaluated had more tip-of-the-tongue moments. In a small 2012 study of Dutch, heterosexual students (Sanne Nauts and colleagues), men slowed down on a colour test just from expecting a woman to observe them; women didn't. The 'too busy' explanation is one idea, not settled.",
        tags=["shorts", "crush", "the crush files", "forget words", "nervous around crush", "tip of the tongue", "why am I awkward around my crush", "brain", "memory", "psychology", "science"]),
    "short_b14_sight": dict(title="Is Love at First Sight Real? #shorts", parent="short_b14_words", hashtags="#shorts #crush #science", end_line=E_,
        hook="In a 2017 study led by Florian Zsok, 396 people (mostly Dutch and German students) took part and 32 reported love at first sight. It looked more like a strong pull than deep love, and at the speed dates it was never mutual. Couples who remember it may be painting today's feelings over their first day. One study, so not the last word.",
        tags=["shorts", "crush", "the crush files", "love at first sight", "is love at first sight real", "first impressions", "speed dating", "attraction", "love science", "psychology", "science"]),
}
