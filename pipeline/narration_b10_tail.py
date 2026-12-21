"""Batch 10 BODY topic (owner's backlog): What If Humans Kept Their Tails?
(+ teaser Short "You Had a Tail Before You Were Born" and the standalone ear-muscle Short).

Science spine:
  * Santos et al. 2024, eLife (UCL Great Ormond Street Institute of Child Health): human embryos grow a tail in weeks
    4-7 post-conception (secondary neural tube, notochord, somites, tailgut); somites peak at ~36-37 pairs (CS16),
    one new somite about every 7 h; cell death at the tip; regression tip-first; by CS18 (~44-45 days) only a short
    curved stump. Tailbone = 3-5 fused vertebrae, usually 4 (Cleveland Clinic); anchors gluteus maximus/pelvic floor;
    tripod leg when sitting.
  * Xia et al. 2024, Nature 626:1042 (NYU; Bo Xia with Itai Yanai and Jef Boeke): hominoid-specific AluY in intron 6 of
    TBXT pairs with an older inverted AluSx1 in intron 5 -> stem-loop -> exon-6-skipped isoform. Mice: 21/63 heterozygotes
    with no/short/kinked tails, 0/35 wild type; no viable homozygotes; two pups with a neural-tube closure defect like
    spina bifida. Authors speculate an evolutionary trade-off (hypothesis, not established); NTDs ~1 in 1,000 newborns.
    ~25 Myr ago (split from Old World monkeys). Other genetic changes probably also involved.
  * Animal tails: cheetah (Patel et al. 2016 Biol Open), red kangaroo (O'Connor et al. 2014 Biol Lett), spider monkey
    (NatGeo; Wisconsin PIN), dogs (Quaranta et al. 2007 Curr Biol), horses (Matherne et al. 2018 J Exp Biol), leopard
    geckos (HHMI), lizard autotomy (NatGeo / Ed Yong 2012).
The "your tail" chapters are labelled pure what-if. Explainer only: no health or medical advice.
Scene prefix tl10_ = scenes_b10_tail.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label="WHAT IF WE KEPT OUR TAILS?"):
    return dict(key=key, scene="tl10_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="tl10_hook", lines=[
        "Right now, at the very bottom of your spine, there's a little curl of bone. A few tiny vertebrae, fused together.",
        "It's what's left of a tail. And not just your ancestors' tail. You grew a real one yourself, about five weeks after you were conceived.",
        "Then, over the next couple of weeks, your body took it back.",
        "So what if it hadn't? What if humans kept their tails?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="tl10_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)],
         opts=dict(l1="WHAT IF HUMANS", l2="KEPT THEIR TAILS?")),
    card("c0", "THE TAIL YOU HAD", label="WEEKS 4 TO 7"),
    dict(key="embryo", scene="tl10_embryo", lines=[
        "Let's start with the tail you actually had.",
        "Very early on, a human embryo builds its back in blocks. Pairs of little segments called somites line up along the body, a new one roughly every seven hours. They're the building blocks of your spine.",
        "In twenty twenty-four, a team at University College London studied human embryos donated for research, and tracked this stage in fine detail.",
        "Between about four and seven weeks after conception, the end of the body grows out into a real tail. It has its own segments, and its own short stretch of developing spinal cord.",
        "The number of somite pairs peaks at around thirty-six or thirty-seven. Then the tail stops growing.",
        "Cells at its tip die off on schedule, segments are lost, and the tail shrinks from the tip backwards.",
        "By about day forty-five, only a short, curved stump is left. And soon, even that is gone.",
        "What stays is your tailbone, the kok-sicks. Three to five small vertebrae, fused together. Usually four.",
        "And it isn't useless. Your biggest buttock muscle and part of your pelvic floor anchor to it. When you sit and lean back, it's one leg of a tripod that helps carry your weight.",
        "So you didn't just lose a tail. You built one, and then you took it apart."]),
    card("c1", "WHAT TAILS ARE FOR"),
    dict(key="jobs", scene="tl10_jobs", lines=[
        "Most mammals never take theirs apart. And they put them to work.",
        "A cheetah chasing prey swings its tail hard as it turns and brakes. Engineers at the University of Cape Town tested cheetah tails in a wind tunnel.",
        "They found the fluffy fur nearly doubles the tail's effective area, without adding much weight. So the tail works on the air, too, a bit like a rudder.",
        "A red kangaroo, grazing on all fours, plants its tail on the ground like a fifth leg.",
        "In twenty fourteen, researchers walked five kangaroos across a force plate. The tail pushed as much as the front and back legs combined.",
        "Then there's the spider monkey. Its tail is usually longer than its body. The underside of the tip is bare skin with ridges, like a fingerprint.",
        "It can hold the monkey's entire weight, so both hands are free to pick fruit."]),
    card("c2", "TAILS THAT TALK"),
    dict(key="talk", scene="tl10_talk", lines=[
        "Tails also talk. In twenty oh seven, scientists in Italy filmed thirty pet dogs as different visitors appeared.",
        "When the dogs saw people, their wags leaned to the right. Facing a big, unfamiliar dog, the wags leaned left.",
        "Tails are fly swatters, too. In twenty eighteen, a team at Georgia Tech filmed horses, zebras, giraffes and elephants.",
        "A swishing tail doesn't just hit insects. It pushes a little breeze. In their tests with a robotic tail, about half the mosquitoes turned away before they landed.",
        "Leopard geckos store fat in their thick tails, a bit like a camel's hump.",
        "And many small lizards can drop their tail on purpose. It snaps along built-in weak lines, and keeps wriggling for up to half an hour, while the lizard gets away.",
        "Balance pole. Fifth leg. Third hand. Mood flag. Fly swatter. Lunch box.",
        "And our ancestors gave all of that up. Why?"]),
    card("c3", "THE JUMPING GENE", label="NATURE · 2024"),
    dict(key="gene", scene="tl10_gene", lines=[
        "In twenty twenty-four, a team at N-Y-U published a clue in the journal Nature. The work was led by Bo Shah, then a graduate student, with Ee-tie Yah-nye and colleagues.",
        "They compared humans and apes, which have no tails, with monkeys that do, across one hundred and forty genes linked to building a tail.",
        "In a gene called T-B-X-T, which helps build the tail, they found a short piece of DNA that apes and humans share, and monkeys don't. A so-called jumping gene.",
        "Jumping genes are stretches of DNA that copy and paste themselves around the genome. This one is called an Al-oo element. It landed in a part of the gene that doesn't hold protein instructions.",
        "But nearby sat another, older Al-oo element, facing the opposite way. When the gene is read, the two can pair up and fold the message into a hairpin. One chunk of the instructions gets skipped.",
        "The result is a second, shorter version of the gene's message, made alongside the normal one."]),
    card("c3b", "THE MOUSE TEST", label="NATURE · 2024"),
    dict(key="mice", scene="tl10_mice", lines=[
        "Before the mice, a quick favour. If you're enjoying this, a like and a subscribe really help the channel.",
        "Then the team tested the idea in mice. They engineered mice to make the shorter version too.",
        "Of sixty-three mice with one copy of the change, twenty-one had no tail, a short tail, or a kinked one. Their thirty-five ordinary littermates all had normal tails.",
        "The jumping gene is thought to have landed about twenty-five million years ago, around the time the ancestors of apes split from Old World monkeys.",
        "So here's what's confirmed: the insertion is in our DNA, and the same change can shorten tails in mice. What's not settled is whether it's the whole story. The researchers say other genetic changes probably helped lock it in.",
        "And why losing the tail helped is still debated. One idea is that it suited life on the ground better than life in the trees."],
         opts=dict(cta=0)),
    card("c4", "YOUR TAIL", label="PURE WHAT-IF"),
    dict(key="you", scene="tl10_you", lines=[
        "Okay. Let's undo it. From here on, this is pure what-if.",
        "Say that jumping gene never landed, and the ape line kept its tail. Then you'd have one too. Let's make it about as long as your leg, and strong enough to move on its own.",
        "First, standing up. A tail is a counterweight. Lean forward to grab something, and it swings back to keep you steady.",
        "Sport would change overnight. A sprinter on a bend could whip a tail like a cheetah. Gymnasts would carry their own balance pole.",
        "Climbers could hang by the tail and use both hands. And referees would need a new rule. Is a tail touch a handball?"]),
    card("c5", "EVERYDAY LIFE", label="PURE WHAT-IF"),
    dict(key="life", scene="tl10_life", lines=[
        "Now, sitting down. Your tailbone already takes a little weight when you lean back. A full tail would just get squashed.",
        "So chairs would come with a slot in the back. So would car seats, cinema seats and airplane seats.",
        "Every pair of trousers would need a tail hole, and tailors would have one more measurement to take.",
        "Then there's the awkward part. A dog can't hide its wag. Maybe you couldn't either.",
        "A tail that perks up when your favourite person walks in. A tail that droops halfway through a job interview.",
        "Poker players would sit on theirs. And maybe kids would learn to keep a still tail, the way we learn to keep a straight face."]),
    card("c6", "25 MILLION YEARS", label="EDUCATED GUESSWORK"),
    dict(key="evo", scene="tl10_evo", lines=[
        "Now zoom out. What would twenty-five million years of evolution have done with an ape's tail? This is guesswork, but it's guesswork with clues.",
        "Spider monkeys show that a tail can become a third hand. An ape that could grip with its tail could hang from a branch and still have both hands free to work.",
        "Kangaroos show that a tail can be a prop. An upright walker might lean back on it to rest, like carrying its own stool.",
        "Geckos show that a tail can be a pantry, storing energy for lean seasons.",
        "Or maybe, as some scientists suspect, a tail just gets in the way for big apes living on the ground. And evolution would have shrunk it anyway."]),
    dict(key="twist", scene="tl10_twist", lines=[
        "And here's the twist. Losing the tail may not have been free.",
        "In those engineered mice, the change that shortened tails also came with problems in the developing spinal cord.",
        "Mice with two copies of the change didn't survive. And two of the mice showed a defect in how the spinal cord closes, similar to a human condition called spina bifida.",
        "In people, these neural tube defects affect about one in a thousand newborns. The researchers suggest that losing our tails may have come with a trade-off that still echoes today.",
        "That's their hypothesis, not a settled fact, and they say more experiments are needed to test it.",
        "So if the ape line had kept its tail, we might have a balance pole and a fifth limb. And maybe, just maybe, one less trade-off written into our DNA.",
        "And the strangest part? You really did have a tail. For a few weeks, you were a tiny curled embryo with a tail, like a mouse or a monkey at the same stage. You built it, and then you took it back."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="tl10_end", lines=[
        "So next time you sit down, spare a thought for that little curl of bone. It's the last few vertebrae of a tail you grew yourself.",
        "If you had a tail, what's the first thing you'd use it for? Tell me in the comments."],
         hold=1.6, opts=dict(q="WHAT WOULD YOUR TAIL DO?")),
]
L1_CH = [("hook", "You grew a tail once"), ("c0", "The tail you had (weeks 4-7)"), ("c1", "What tails are for"),
         ("c2", "Tails that talk"), ("c3", "The jumping gene (Nature, 2024)"), ("c3b", "The mouse test"),
         ("c4", "Your tail: balance and sport"),
         ("c5", "Everyday life with a tail"), ("c6", "25 million years of tail evolution"),
         ("twist", "The twist: a trade-off?"), ("outro", "What would your tail do?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="tl10_embryo", lines=["You had a tail. A real one. About five weeks after you were conceived."],
         opts=dict(seq=["hooktail"], hook="YOU HAD A TAIL")),
    dict(key="a2", scene="tl10_embryo", lines=["Every human embryo grows one, with its own segments and its own little stretch of spinal cord."],
         opts=dict(seq=["blocks", "weeks"], badge="WEEKS 4 TO 7")),
    dict(key="a3", scene="tl10_embryo", lines=["Then it stops growing. The tip dies back, and by about day forty-five, only a stump is left."],
         opts=dict(seq=["regress", "stump"], badge="TAKEN BACK")),
    dict(key="a4", scene="tl10_embryo", lines=["What's left is your tailbone. Usually four tiny vertebrae, fused together.",
                                              "Like and subscribe for more body what-ifs."],
         opts=dict(seq=["coccyx"], cta=1, badge="YOUR TAILBONE")),
    dict(key="a5", scene="tl10_gene", lines=["Monkeys keep their tails. Apes don't. In twenty twenty-four, scientists traced that to a jumping gene that landed in ape DNA about twenty-five million years ago."],
         opts=dict(seq=["tree", "tbxt"], badge="NATURE · 2024")),
    dict(key="a6", scene="tl10_endshort", lines=["So what if humans kept their tails? Full story on the channel."],
         hold=1.4, opts=dict(top="WHAT IF WE KEPT THEM?")),
]
S2 = [  # standalone: vestigial ear muscles (Saarland University: eLife 2020; Frontiers in Neuroscience 2024/25)
    dict(key="e1", scene="tl10_ears", lines=["A cat can swivel its ears toward a sound. You can't. But your ears still try."],
         opts=dict(seq=["cat", "you"], hook="YOUR EARS STILL TRY")),
    dict(key="e2", scene="tl10_ears", lines=["You have small muscles around each ear, left over from ancestors who could aim their ears. That ability faded about twenty-five million years ago."],
         opts=dict(seq=["muscles", "fade"], badge="LEFTOVER MUSCLES")),
    dict(key="e3", scene="tl10_ears", lines=["In twenty twenty, researchers at Saarland University in Germany put sensors by people's ears, and played surprise sounds from the side."],
         opts=dict(seq=["sensors", "sound"], badge="eLIFE · 2020")),
    dict(key="e4", scene="tl10_ears", lines=["Like and subscribe for more what-ifs.",
                                            "The muscles on that side switched on, and the ears twitched, ever so slightly."],
         opts=dict(seq=["twitch"], cta=0, badge="A TINY TWITCH")),
    dict(key="e5", scene="tl10_ears", lines=["In a later study, the muscle above the ear worked hardest when listening got really tough."],
         opts=dict(seq=["effort"], badge="HARD LISTENING")),
    dict(key="e6", scene="tl10_ears", lines=["The movement is probably too small to help. One researcher calls it a neural fossil."],
         opts=dict(seq=["fossil"], badge="A NEURAL FOSSIL")),
    dict(key="e7", scene="tl10_endshort", lines=["So what if we'd kept our tails, too? Full story on the channel."],
         hold=1.4, opts=dict(top="WHAT IF WE KEPT OUR TAILS?", look="ears")),
]

VIDEOS = {"b10_tail": L1, "short_b10_tail": S1, "short_b10_earmuscles": S2}
CHAPTERS = {"b10_tail": L1_CH}
MUSIC = {"b10_tail": "tl10_wild", "short_b10_tail": "tl10_wild_s", "short_b10_earmuscles": "tl10_ears_s"}
TTS_MAP = {
    "kok-sicks": "coccyx",
    "Bo Shah": "Bo Xia",
    "Ee-tie Yah-nye": "Itai Yanai",
    "T-B-X-T": "TBXT",
    "Al-oo": "Alu",
    "N-Y-U": "NYU",
    "twenty oh seven": "2007",
    "twenty fourteen": "2014",
    "twenty eighteen": "2018",
    "twenty twenty-four": "2024",
    "twenty twenty": "2020",
    "thirty-six or thirty-seven": "36 or 37",
    "day forty-five": "day 45",
    "one hundred and forty genes": "140 genes",
    "sixty-three mice": "63 mice",
    "twenty-one had": "21 had",
    "thirty-five ordinary": "35 ordinary",
    "twenty-five million": "25 million",
    "one in a thousand": "1 in 1,000",
    "thirty pet dogs": "30 pet dogs",
}

META = {
    "b10_tail": dict(
        title="What If Humans Kept Their Tails?",
        hook=("Every human embryo grows a tail for a few weeks (roughly weeks 4 to 7 after conception) and then takes it back, leaving the "
              "tailbone. In February 2024 an NYU team (Xia, Yanai et al., Nature) traced the loss of the ape tail about 25 million years ago "
              "to a 'jumping gene' in TBXT that shortened tails when engineered into mice; they say other genetic changes probably helped, and "
              "their idea of a link to neural tube defects is a hypothesis, not a settled fact. Then a clearly labelled what-if: balance, sport, "
              "chairs, trousers, and a tail that gives away your mood. An explainer, not health or medical advice."),
        tags=["what if humans had tails", "human tail", "tailbone", "coccyx", "embryo tail", "TBXT", "jumping gene", "Alu element",
              "why don't humans have tails", "ape evolution", "human evolution", "vestigial", "kangaroo tail", "spider monkey",
              "cheetah tail", "human body", "biology", "science", "what if"],
        hashtags="#whatif #science #evolution", parent=None),
    "short_b10_tail": dict(
        title="You Had a Tail Before You Were Born #shorts",
        hook=("Human embryos grow a real tail around weeks 4 to 7 after conception; by about day 45 only a stump is left, and the tailbone remains "
              "(Santos et al., eLife 2024). Apes lost their tails about 25 million years ago, and a 2024 Nature study (Xia et al.) traced it to a "
              "jumping gene in TBXT."),
        tags=["human tail", "embryo", "tailbone", "coccyx", "TBXT", "evolution", "human body", "what if", "shorts"],
        hashtags="#whatif #science #evolution", parent="b10_tail"),
    "short_b10_earmuscles": dict(
        title="What If You Could Swivel Your Ears Like a Cat? #shorts",
        hook=("Your vestigial ear muscles still fire toward surprising sounds: Saarland University researchers recorded them with sensors and "
              "motion-magnified video (Strauss et al., eLife, July 2020). A follow-up (Schroeer et al., Frontiers in Neuroscience) found "
              "the muscle above the ear works hardest during very effortful listening. The movement is probably too small to help hearing."),
        tags=["ear muscles", "vestigial", "wiggle ears", "auricular muscles", "hearing", "neural fossil", "evolution", "human body",
              "Saarland University", "what if", "shorts"],
        hashtags="#whatif #science #humanbody", parent="b10_tail"),
}
