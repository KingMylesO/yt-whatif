"""Batch 12 BODY topic (owner's backlog: "frozen and woken in 100 years"): What If You Were Frozen for 100 Years?
(+ teaser Short and the standalone "What If You Could Hibernate All Winter?" Short).

Science spine (research 2026-12-27, claim tables in scripts/_b12_frozen_claims.md):
  * Wood frog: NPS (no heartbeat, no breathing, up to 8 months a year); Costanzo et al. 2015 PLoS ONE (survived -16 C; ice under
    the skin / around organs; glucose + urea; normal behaviour ~30 h after thawing began in the cyclic trial).
  * Roundworm: PLOS Genetics 2023; ~46,000 yr is the age of the PLANT MATTER found with the worms; critics want proof (Sci Am).
  * Ice damage / vitrification / storage below about -130 C "for centuries or millennia": BMC Biology 2021 review.
  * Rat kidneys: Han et al. 2023 Nat Commun (stored at -150 C, 1-100 days; 5/5 rats survived the 30-day study; ~72 C/min vs ~50 needed).
  * Pig kidneys: bioRxiv PREPRINT, MIT Tech Review 15 Oct 2026 (one stored just over a year; pigs watched for 2 h; signs of injury).
  * Mouse brain: German et al. 2026 PNAS (hippocampal slices, 10 min-7 days; signals + LTP back; whole brain 1 of 3 iterations).
  * Memory survey: 312 neuroscientists, 70.5% structural (PLOS One 2025).
  * 2127: 1 Jan 2127 = Wednesday; total lunar eclipses 28 Mar + 20 Sep 2127 computed with astronomy-engine; Swift-Tuttle July 2126.
  * Twist: baby born July 2025 from an embryo frozen in 1994 (Guinness / MIT Tech Review).
Nobody has ever been frozen and revived: said out loud, twice. No cryonics companies, no health advice.
Scene prefix b12f_ = scenes_b12_frozen.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label, look="ice", year=2027, temp=20):
    return dict(key=key, scene="b12f_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)],
                opts=dict(text=text, label=label, look=look, year=year, temp=temp))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", sfx=[("chirp", "L1+0.15"), ("whoosh", "L2+0.0")], scene="b12f_hook", lines=[
        "Every winter, in the forests of Alaska, a small brown frog freezes solid. No heartbeat. No breathing. Ice under its skin.",
        "Then, in spring, it thaws out, and hops away.",
        "So what if you could do that? What if you were frozen today, and woke up in a hundred years?"], hold=0.2),
    dict(key="title", scene="b12f_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)],
         opts=dict(l1="WHAT IF YOU WERE", l2="FROZEN FOR 100 YEARS?")),
    card("c0", "THE RULES", "BEFORE YOU STEP IN"),
    dict(key="rules", sfx=[("whoosh", "L1+0.0"), ("boom", "L2+0.22"), ("pop", "L4+0.32"), ("pop", "L4+0.6"), ("pop", "L4+0.8")], scene="b12f_rules", lines=[
        "Here's the setup. On New Year's Day, twenty twenty-seven, you step into a pod. The lid closes.",
        "And the next thing you know, it's New Year's Day, twenty-one twenty-seven.",
        "One honest warning first. Nobody has ever been frozen and brought back. Not once. So this is a thought experiment.",
        "But the science behind it is real, and some of the biggest steps happened this year.",
        "To pull it off, you'd need three miracles. Stop your body without breaking it. Keep it still for a century. And wake it up as you.",
        "Let's start with the enemy. There's some in your freezer right now."]),
    card("c1", "THE TROUBLE WITH ICE", "MIRACLE ONE: STOP", temp=0),
    dict(key="ice", sfx=[("pop", "L1+0.71"), ("whoosh", "L3+0.0")], scene="b12f_ice", lines=[
        "Most of your body is water. And water does something odd when it freezes. It gets bigger, by about nine percent.",
        "Its molecules lock into a six-sided pattern, with extra empty space in the gaps. That's why a full glass bottle can crack in the freezer.",
        "In living tissue, ice tends to start outside the cells. As the crystals grow, they can crush the cells, or puncture their thin skins.",
        "But there's a sneakier problem. Ice is picky. It lets the water in, and pushes the salt out.",
        "So the liquid that's left gets saltier and saltier, and drags water out of your cells, until they shrivel.",
        "You've seen a harmless version. Freeze a strawberry, then thaw it. It goes in firm, and comes out mush."]),
    card("c2", "THE FROG'S TRICK", "HOW NATURE DOES IT", temp=-16),
    dict(key="frog", sfx=[("pop", "L1+0.34"), ("whoosh", "L3+0.6"), ("chirp", "L6+0.0")], scene="b12f_frog", lines=[
        "So how does the wood frog get away with it? It doesn't stop the ice. It decides where the ice goes.",
        "As it starts to freeze, its liver floods its body with sugar. Glucose, plus another small molecule called urea, helps its cells hang on to their water.",
        "Meanwhile, the ice fills safer places: under the skin, and around the organs. And the heart stops.",
        "In lab tests, Alaskan wood frogs survived being frozen to minus sixteen degrees Celsius. Some were behaving normally again about thirty hours into their thaw.",
        "Roundworms might do even better. In twenty twenty-three, scientists reported waking worms from Siberian permafrost. Plants buried beside them were about forty-six thousand years old.",
        "Some experts still want proof that the worms are that old, too.",
        "But you're not a frog, or a worm. For a century, you'd want something stranger than ice. You'd want to be glass."]),
    card("c3", "TURN TO GLASS", "NO CRYSTALS ALLOWED", temp=-130),
    dict(key="glass", sfx=[("click", "L1+0.38"), ("pop", "L4+0.5"), ("scratch", "L6+0.02")], scene="b12f_glass", lines=[
        "Cool water slowly, and its molecules have time to line up into crystals. But add the right chemicals, cool it fast enough, and they run out of time.",
        "They get slower, and thicker, and then they just stop, wherever they happen to be. That's called vitrification. It means turning to glass.",
        "Fertility clinics do it every day, with eggs and embryos smaller than the full stop at the end of a sentence. Remember those embryos. They're coming back.",
        "Bigger things are much harder. In twenty twenty-three, a team at the University of Minnesota turned rat kidneys to glass, and stored them for up to a hundred days.",
        "Then they warmed them up, and transplanted them. All five rats that got one survived the whole thirty-day study.",
        "And this October, the same lab described pig kidneys, which are close to the size of yours. One had been stored for just over a year. After warming, it made urine again.",
        "Handle that one with care. It's a preprint, so other scientists haven't formally checked it. The pigs were watched for only two hours, and the kidneys showed signs of injury.",
        "And that's one organ. To wake up, you'd need all of yours working, at the same time."]),
    card("c4", "A CENTURY OF NOTHING", "MIRACLE TWO: STAY STILL", look="deep", temp=-196),
    dict(key="still", sfx=[("whoosh", "L3+0.0"), ("click", "L4+0.0")], scene="b12f_still", lines=[
        "But let's say it works. You're glass, resting in liquid nitrogen, at minus one hundred and ninety-six degrees Celsius.",
        "Down here, time almost loses its grip on you. Ageing, decay, hunger: they all need molecules that can move. Yours can't.",
        "One scientific review says that below about minus one hundred and thirty degrees, samples could be stored for centuries, or even millennia.",
        "So outside, the seasons flicker by. Twenty fifty. Twenty seventy-five. Twenty-one hundred. You don't dream. You don't get older. For you, the whole century takes no time at all.",
        "Only one clock keeps ticking. Natural background radiation, the same faint trickle that passes through everyone.",
        "Normally, your cells patch up the damage as they go. Frozen cells can't. So you'd wake up with a lifetime's worth of tiny repairs, all due on the same morning."]),
    card("c5", "THE WAKE-UP PROBLEM", "MIRACLE THREE: WAKE UP", look="deep", year=2126, temp=-196),
    dict(key="warm", sfx=[("whoosh", "L1+0.0"), ("pop", "L3+0.8"), ("click", "L4+0.8"), ("rumble", "L5+0.6")], scene="b12f_warm", lines=[
        "While you're on ice, one small favour. If you'd like more trips like this one, leave a like, and subscribe.",
        "Now, the part most stories skip. Freezing you is hard. Warming you up may be even harder.",
        "As the glass softens, the molecules get a second chance to turn into ice. The only escape is speed.",
        "For those rat kidneys, the team needed to warm them by roughly fifty degrees Celsius every minute. They managed about seventy-two.",
        "But it has to be even, too. If the outside warms faster than the middle, the glass strains, and it can crack. Like an ice cube dropped into a warm drink.",
        "Their fix is brilliant. They filled the kidney's blood vessels with tiny particles of iron oxide. In a magnetic field, the particles heat up, everywhere at once.",
        "Now scale that up to you. Your chest is over a thousand times thicker than an embryo. And heat soaks in with the square of the distance. So by our rough math, that's more than a million times slower.",
        "Right now, nobody knows how to warm a whole person that quickly, and that evenly."],
         opts=dict(cta=0)),
    card("c6", "WOULD IT STILL BE YOU?", "THE HARDEST PART", look="deep", year=2126, temp=-130),
    dict(key="brain", sfx=[("click", "L1+0.1"), ("pop", "L3+0.12")], scene="b12f_brain", lines=[
        "Suppose they solve that. Your heart beats. Your lungs fill. But is it still you in there?",
        "While you were glass, every signal in your brain had stopped. So where were your memories? In the signals, or in the wiring?",
        "In March, researchers in Erlangen, Germany, shared a clue. They turned slices of mouse brain to glass, from a region that's key to memory, and kept them that way for up to a week.",
        "After warming, the cells began signalling again, all by themselves. The connections could even still grow stronger, which is thought to be how learning works.",
        "It wasn't perfect. Some cells were harder to trigger. With whole mouse brains, only one attempt in three gave usable tissue. And no mouse woke up.",
        "But in a survey of three hundred and twelve neuroscientists, about seventy percent agreed that long-term memories are mainly kept in the brain's structure. In its wiring.",
        "If they're right, a perfectly preserved brain might still hold your first bike ride, your best friend's laugh, and every song you know. If. Nobody has tested that on a person."]),
    card("c7", "HELLO, 2127", "PART FACT, PART GUESSWORK", look="warm", year=2127, temp=37),
    dict(key="wake", sfx=[("whoosh", 0.1), ("pop", "L0+0.3"), ("whoosh", "L4+0.0")], scene="b12f_wake", lines=[
        "The lid opens. It's New Year's Day, twenty-one twenty-seven. A Wednesday. That much, we can calculate.",
        "To feel how far you've come, look back a hundred years instead. In nineteen twenty-seven, there were about two billion people. No antibiotics on the shelf. No satellites. No internet.",
        "Today, there are over eight billion of us. The United Nations projects a peak of around ten billion in the twenty-eighties. But its forecast stops in the year twenty-one hundred.",
        "After that, it's pure guesswork. Your phone probably won't connect to anything. Your slang is ancient. And somebody will want to ask you what the twenty-twenties were like.",
        "The sky, though, keeps its appointments. You've just missed Comet Swift Tuttle. It's due back in the summer of twenty-one twenty-six, and then not for another century or so.",
        "But on the twenty-eighth of March, twenty-one twenty-seven, the full Moon will slide into Earth's shadow, and turn red. We can work that out today, a hundred years early."]),
    dict(key="twist", scene="b12f_twist", lines=[
        "And here's the twist. Someone has already done a small version of this.",
        "In nineteen ninety-four, a human embryo was frozen, and put into storage. The web was only a few years old.",
        "In July twenty twenty-five, after more than thirty years on ice, that embryo became a newborn baby boy, in the United States.",
        "So a human embryo can be paused for decades. It already has been. But it had no heartbeat yet, and no memories.",
        "That embryo was a tiny cluster of cells. You're made of about thirty trillion.",
        "So maybe the real question isn't, can we press pause? It's, how big can the pause get? First, embryos. Then a rat's kidney. This year, slices of a mouse's brain.",
        "The next step might take ten years. Or a hundred. Or it might never come. Nobody knows."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="b12f_end", lines=[
        "Meanwhile, somewhere under the snow in Alaska, a frozen frog is waiting for spring. No pod. No lab. Just sugar, and patience.",
        "If you could skip a hundred years, would you do it? And what would you look for first? Tell me in the comments."],
         hold=1.6, opts=dict(q="WOULD YOU SKIP 100 YEARS?")),
]
L1_CH = [("hook", "The frog that freezes solid"), ("c0", "The rules: three miracles"), ("c1", "The trouble with ice"),
         ("c2", "The wood frog's trick"), ("c3", "Turning to glass"), ("c4", "A century at −196 °C"),
         ("c5", "The wake-up problem"), ("c6", "Would it still be you?"), ("c7", "Hello, 2127"),
         ("twist", "The twist: it has been done, small"), ("outro", "Would you skip 100 years?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", sfx=[("whoosh", 0.8)], scene="b12f_short", lines=["What if you were frozen today, and woke up in a hundred years?"],
         opts=dict(seq=["s_pod"], hook="FROZEN FOR 100 YEARS")),
    dict(key="a2", sfx=[("pop", 2.3)], scene="b12f_short", lines=["Problem one is ice. Water swells by about nine percent as it freezes, and the crystals can crush your cells."],
         opts=dict(seq=["s_bottle", "s_crush"], badge="PROBLEM: ICE")),
    dict(key="a3", sfx=[("pop", 1.9), ("click", 4.7)], scene="b12f_short", lines=["So skip the ice, and turn to glass. Cool tissue fast enough, with the right chemicals, and crystals never form."],
         opts=dict(seq=["s_crystal", "s_glass"], badge="FIX: TURN TO GLASS")),
    dict(key="a4", scene="b12f_short", lines=["In twenty twenty-three, scientists turned rat kidneys to glass, stored them for up to a hundred days, and transplanted them. They worked.",
                                             "Like and subscribe for more what-ifs."],
         opts=dict(seq=["s_kidney", "s_rats"], cta=1, badge="REAL · 2023")),
    dict(key="a5", sfx=[("pop", 1.5)], scene="b12f_short", lines=["This year, slices of mouse brain came back too, with their cells signalling again."],
         opts=dict(seq=["s_brain"], badge="REAL · 2026")),
    dict(key="a6", sfx=[("boom", 0.3)], scene="b12f_short", lines=["But nobody has ever been frozen and revived. A whole body is too big to warm that fast, and that evenly. For now."],
         opts=dict(seq=["s_nobody", "s_big"], badge="THE CATCH")),
    dict(key="a7", sfx=[("whoosh", 0.0)], scene="b12f_short", lines=["So if you woke up in twenty-one twenty-seven, would it still be you? Full story on the channel."],
         hold=1.4, opts=dict(seq=["s_wake"], badge="FULL VIDEO ON THE CHANNEL")),
]
S2 = [  # standalone: hibernation
    dict(key="h1", scene="b12f_short", lines=["What if you could curl up now, and sleep until spring?"],
         opts=dict(seq=["w_you"], hook="SLEEP UNTIL SPRING")),
    dict(key="h2", sfx=[("pop", 2.4), ("pop", 3.2), ("pop", 4.0)], scene="b12f_short", lines=["Black bears do. For five to seven months, they don't eat, drink, or go to the toilet."],
         opts=dict(seq=["w_bear"], badge="5 TO 7 MONTHS")),
    dict(key="h3", sfx=[("whoosh", 4.0)], scene="b12f_short", lines=["Their heartbeat slows from about fifty-five beats a minute, to about fourteen. And they burn only a quarter of their usual energy."],
         opts=dict(seq=["w_heart", "w_energy"], badge="LOW-POWER MODE")),
    dict(key="h4", sfx=[("whoosh", "L0+0.82")], scene="b12f_short", lines=["If you lay still that long, your muscles would waste away. Bears stroll out in spring with much less damage.",
                                             "Like and subscribe for more wild science."],
         opts=dict(seq=["w_muscle", "w_spring"], cta=1, badge="STILL STRONG")),
    dict(key="h5", sfx=[("click", 6.2)], scene="b12f_short", lines=["The Arctic ground squirrel goes even further. Its body can cool to nearly three degrees below freezing, without turning to ice."],
         opts=dict(seq=["w_squirrel", "w_minus"], badge="SUPERCOOLED")),
    dict(key="h6", sfx=[("whoosh", 0.0)], scene="b12f_short", lines=["NASA has helped fund that research. One day, astronauts might sleep their way to Mars."],
         opts=dict(seq=["w_mars"], badge="WHY NASA CARES")),
    dict(key="h7", sfx=[("whoosh", 2.2)], scene="b12f_short", lines=["For now, no human can do it. But what if you were frozen for a hundred years? Full story on the channel."],
         hold=1.2, opts=dict(seq=["w_end"], badge="FULL VIDEO ON THE CHANNEL")),
]

VIDEOS = {"b12_frozen": L1, "short_b12_frozen": S1, "short_b12_hibernate": S2}
CHAPTERS = {"b12_frozen": L1_CH}
MUSIC = {"b12_frozen": "b12f_glass", "short_b12_frozen": "b12f_glass_s", "short_b12_hibernate": "b12f_den_s"}
MUSIC_PRESETS = {
    # glass: slow, crystalline F# minor add9 -> D maj7 -> A -> E sus, sparse high plucks
    "b12f_glass": dict(chords=[[54, 61, 68, 69], [50, 57, 66, 69], [57, 61, 64, 71], [52, 59, 66, 68]], bar=8.4, step=0.6, bright=0.7),
    "b12f_glass_s": dict(chords=[[54, 61, 68, 69], [50, 57, 66, 69], [57, 61, 64, 71], [52, 59, 66, 68]], bar=4.2, step=0.2625, bright=0.95),
    # den: a sleepy, warm Bb major lullaby
    "b12f_den_s": dict(chords=[[46, 53, 58, 62], [43, 50, 58, 62], [51, 55, 58, 65], [41, 53, 57, 60]], bar=4.8, step=0.3, bright=0.6),
}
TTS_MAP = {
    "twenty twenty-seven": "2027",
    "twenty-one twenty-seven": "2127",
    "twenty-one twenty-six": "2126",
    "in the year twenty-one hundred": "in the year 2100",
    "Twenty fifty. Twenty seventy-five. Twenty-one hundred.": "2050. 2075. 2100.",
    "the twenty-eighties": "the 2080s",
    "the twenty-twenties": "the 2020s",
    "nineteen twenty-seven": "1927",
    "nineteen ninety-four": "1994",
    "by about nine percent": "by about 9 percent",
    "minus sixteen degrees Celsius": "−16 °C",
    "about thirty hours": "about 30 hours",
    "forty-six thousand": "46,000",
    "up to a hundred days": "up to 100 days",
    "thirty-day study": "30-day study",
    "minus one hundred and ninety-six degrees Celsius": "−196 °C",
    "minus one hundred and thirty degrees": "−130 °C",
    "fifty degrees Celsius every minute": "50 °C every minute",
    "about seventy-two": "about 72",
    "three hundred and twelve neuroscientists": "312 neuroscientists",
    "about seventy percent": "about 70 percent",
    "Swift Tuttle": "Swift–Tuttle",
    "the twenty-eighth of March": "28 March",
    "more than thirty years on ice": "more than 30 years on ice",
    "about thirty trillion": "about 30 trillion",
    "fifty-five beats": "55 beats",
    "to about fourteen": "to about 14",
}
