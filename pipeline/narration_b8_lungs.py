"""Batch 08 BODY topic (owner's backlog): What If You Had a Bird's Lungs? (+ teaser Short and bar-headed goose Short).

Explainer only (no health or medical advice). Rough numbers are labelled "our rough math" / "our guess"; single-person
views are attributed (John West). Scene prefix lg8_ = scenes_b8_lungs.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label="BIRD LUNGS", scene="lg8_card"):
    return dict(key=key, scene=scene, lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="lg8_hook", lines=[
        "On November twenty-ninth, nineteen seventy-three, an airliner was cruising high above Ivory Coast, in West Africa, at about eleven thousand three hundred meters.",
        "Something hit one of its engines. It was a vulture.",
        "That's higher than Mount Everest, in air with less than a quarter of the pressure you're breathing right now. The plane landed safely. The bird did not.",
        "Its secret wasn't only its wings. It was its lungs. So what if you had a bird's lungs?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="lg8_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)], opts=dict(l1="WHAT IF YOU HAD", l2="A BIRD'S LUNGS?")),
    card("c0", "YOUR LUNGS"),
    dict(key="human", scene="lg8_human", lines=[
        "First, the lungs you've got. Take a breath.",
        "Air rushes down your windpipe, through branching tubes, into tiny dead-end bubbles called alveoli. One careful count found about four hundred and eighty million of them.",
        "Your diaphragm pulls down, your lungs inflate like balloons, and then the air goes back out the same way it came in. In, then out. Scientists call that tidal breathing.",
        "You may have heard that, spread flat, your alveoli would cover a tennis court. That's a myth. A twenty twenty-two review found that real estimates run from about seventy to one hundred and forty square meters. A singles court is nearly two hundred.",
        "Still huge. All of it folded up inside your chest."]),
    dict(key="dead", scene="lg8_dead", lines=[
        "But tidal breathing has a catch.",
        "Of a normal half-liter breath, about one hundred and fifty milliliters never reaches the alveoli at all. It just fills the tubes, and comes straight back out. That's called dead space. Almost a third of every breath.",
        "And your lungs never fully empty. Even when you blow out as hard as you can, some air stays behind. So every fresh breath gets mixed with stale air before it reaches your blood.",
        "It works. You're alive. But it's a bit like airing out a room through a single door."]),
    card("c1", "THE BIRD WAY"),
    dict(key="bird", scene="lg8_bird", lines=[
        "Birds do it completely differently.",
        "A bird's lungs are small and stiff. They're tucked up against its ribs, and they keep the same volume. They don't inflate and deflate at all.",
        "The pumping is done by air sacs. Many birds have nine of them, thin-walled bags in the chest and belly, and they work like bellows. Add them up, and a bird's breathing system holds roughly twice as much as a mammal's of the same size.",
        "And birds don't have a diaphragm like yours. To breathe in, the breastbone swings forward and down, and the sacs fill up. To breathe out, muscles squeeze them."]),
    dict(key="loop", scene="lg8_loop", lines=[
        "Now here's the clever part. Let's follow one breath of air.",
        "Breath one, in. The fresh air skips past the lungs, into the rear air sacs.",
        "Breath one, out. The rear sacs squeeze, and push that air forward, through the lungs.",
        "Breath two, in. The used air moves on, into the front air sacs.",
        "Breath two, out. And finally, it leaves the body.",
        "So it takes two full breaths to move one parcel of air through a bird. And because the sacs take turns, air flows through the lungs in the same direction, whether the bird is breathing in or out. One way. No dead end. Far less stale air."]),
    card("c2", "INSIDE THE TUBES"),
    dict(key="tubes", scene="lg8_tubes", lines=[
        "Inside the lung, the air runs through rows of narrow tubes called para-bronk-eye. Off their walls branch tiny air capillaries, tangled up with blood capillaries.",
        "The blood runs across the airflow, roughly at right angles to it. That's called cross-current exchange. Blood all along the tube gets a turn at the air, so the blood leaving the lung can carry more oxygen than in a lung like yours.",
        "And because the bird lung doesn't stretch, the wall between air and blood can be incredibly thin. One review puts the average at about zero point one nine micrometers in birds, and about zero point four seven in mammals. Yours is roughly two and a half times thicker.",
        "Some air sacs even reach inside the bones. Parts of a bird's skeleton are hollow, and filled with air from the breathing system."]),
    card("c3", "THE ALTITUDE TEST"),
    dict(key="alt", scene="lg8_alt", lines=[
        "So does all this actually make a difference? In nineteen sixty-eight, physiologist Vance Tucker put house sparrows and mice in thin air, matching an altitude of six thousand one hundred meters.",
        "The mice became comatose. The sparrows could still fly."]),
    card("c3b", "THE HIMALAYAS"),
    dict(key="geese", scene="lg8_geese", lines=[
        "Halfway up the mountain, a quick favour. If you're enjoying this, tap like and subscribe. It helps more than you'd think.",
        "Now, the bar-headed goose. Twice a year, many of these geese cross the Himalayas, between winter homes in India and summer homes on the Tibetan plateau.",
        "Satellite tracking showed them climbing to between four and six thousand meters in seven or eight hours, flapping the whole way. They can keep climbing even at night, in calm air, with no help from rising winds.",
        "In a wind tunnel, scientists trained geese to fly wearing masks. A few kept flying, briefly, on air as thin as nine thousand meters. Part of their trick was slowing their metabolism down.",
        "And the vulture, at eleven thousand three hundred meters, still holds the Guinness record for the highest-flying bird."],
         opts=dict(cta=0)),
    card("c4", "YOUR NEW BODY"),
    dict(key="you", scene="lg8_you", lines=[
        "Okay. Let's give you a bird's breathing system, scaled up to your size.",
        "First, your lungs stop moving. They get smaller and stiffer, and fix to the inside of your ribs.",
        "Your chest and belly fill with air sacs. Your stomach, liver and gut have to make room, packed in between bags of air. By our rough guess, your whole breathing system would hold about twice as much air as it does now.",
        "Your diaphragm has nothing left to do. Instead, your breastbone rocks forward and back with every breath.",
        "And some of your bones could become hollow, with air pockets connected to your airways.",
        "You'd look a little different. A deeper chest, maybe. But the real change shows up when the air gets thin."]),
    card("c5", "CLIMBING EVEREST"),
    dict(key="everest", scene="lg8_everest", lines=[
        "On the summit of Everest, the air pressure is only about a third of what it is at sea level. So every breath carries only about a third as much oxygen.",
        "Most climbers use bottled oxygen up there. The first people to reach the top without it were Reinhold Messner and Peter Hah-beh-ler, in nineteen seventy-eight. Scientists had doubted it was even possible.",
        "With bird lungs, you'd pull more oxygen out of every breath. Our guess: Everest would feel far less brutal.",
        "But lungs are only one link in the chain. Oxygen still has to be carried by your blood, pumped by your heart, and used by your muscles.",
        "Bar-headed geese have upgrades all along that chain. Unusually large lungs, a strong urge to breathe harder in thin air, and extra blood vessels in their hearts. Bird lungs alone wouldn't turn you into a goose."]),
    card("c6", "RACE DAY"),
    dict(key="race", scene="lg8_race", lines=[
        "So what about a race at sea level? Here's the surprise. It might not help much.",
        "A twenty twenty review found that, in almost all healthy people, the main limit on exercise isn't the lungs. It's the heart, and how much blood it can pump with each beat.",
        "Lungs start to become a bottleneck in some highly trained athletes, and especially at altitude. And that's exactly where bird lungs would shine.",
        "So at the beach, you'd barely notice. In a mountain marathon, by our guess, you might leave everyone behind."]),
    dict(key="twist", scene="lg8_twist", lines=[
        "And here's the twist. Maybe the bird design isn't the strange one. Maybe ours is.",
        "In twenty ten, biologists Colleen Farmer and Kent Sanders studied airflow in the lungs of alligators. They found the air flows one way, just like in birds. And alligators don't even have air sacs.",
        "Alligators and birds are cousins. Both belong to a group called archosaurs, which also includes the dinosaurs. So one-way breathing may go back to their shared ancestors, in the Triassic, more than two hundred million years ago.",
        "Fossils fit that idea. In twenty oh five, Patrick O'Connor and Leon Claessens described air-sac pockets in the bones of a meat-eating dinosaur from Madagascar, called Mah-joon-gah-saw-rus. They concluded that the basic bird breathing system was already there in early predatory dinosaurs.",
        "Our own ancestors took a different road. Tidal lungs, alveoli, and a diaphragm.",
        "Physiologist John West has argued that the bird lung is clearly superior, and that for mammals, evolution took the wrong path. That's one scientist's view. But many dinosaurs were probably breathing the bird way, long before we were."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="lg8_end", lines=[
        "So with a bird's lungs, air would flow one way, through stiff lungs, pushed by bags of air. You'd breathe easier on mountains, even if you weren't much faster at the beach.",
        "And that vulture over Ivory Coast was using a design the dinosaurs may have had first. Would you trade your lungs for a bird's? Tell me in the comments."],
         hold=1.6, opts=dict(q="TRADE LUNGS WITH A BIRD?")),
]
L1_CH = [("hook", "A vulture at 11,300 meters"), ("c0", "Your lungs: in and out"), ("dead", "Dead space"),
         ("c1", "The bird way: air sacs"), ("loop", "Two breaths, one way"), ("c2", "Inside the tubes"),
         ("c3", "The altitude test"), ("c3b", "The Himalayas: bar-headed geese"), ("c4", "Your new body"), ("c5", "Climbing Everest"), ("c6", "Race day"),
         ("twist", "Dinosaurs did it first?"), ("outro", "Would you trade?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="lg8_hook", lines=["In nineteen seventy-three, a vulture hit an airliner eleven thousand three hundred meters up. Higher than Everest."],
         opts=dict(mode="intro", hook="A BIRD AT 11,300 M")),
    dict(key="a2", scene="lg8_dead", lines=["Its secret? Lungs that work nothing like yours. You breathe in and out the same way, so almost a third of each breath never reaches your blood."],
         opts=dict(seq=["tidal", "dead"], badge="DEAD SPACE")),
    dict(key="a3", scene="lg8_loop", lines=["A bird's air flows one way, pushed by air sacs, straight through stiff lungs. Even while it breathes out.",
                                           "Like and subscribe for more what-ifs."],
         opts=dict(cta=1, badge="ONE-WAY AIR")),
    dict(key="a4", scene="lg8_tubes", lines=["Its blood crosses that airflow, through a wall about two and a half times thinner than yours."],
         opts=dict(seq=["cross", "wall"], badge="CROSS-CURRENT")),
    dict(key="a5", scene="lg8_alt", lines=["In one test, sparrows could still fly in air so thin it left mice comatose."],
         opts=dict(seq=["tucker"], badge="6,100 M")),
    dict(key="a6", scene="lg8_twist", lines=["And alligators breathe one way too. So maybe the dinosaurs did it first."],
         opts=dict(seq=["gator", "tree2"], badge="DINOSAURS TOO?")),
    dict(key="a7", scene="lg8_endshort", lines=["What if you had a bird's lungs? Full story on the channel."], hold=1.4, opts=dict(top="BIRD LUNGS?")),
]
S2 = [  # standalone: bar-headed geese and the Himalayas, told honestly
    dict(key="g1", scene="lg8_goose", lines=["Do geese really fly over Mount Everest?"], opts=dict(seq=["intro"], hook="GEESE OVER EVEREST?")),
    dict(key="g2", scene="lg8_goose", lines=["Mountaineers have reported bar-headed geese flying over peaks near Everest, higher than eight thousand meters. It's a famous story."],
         opts=dict(seq=["legend"], badge="THE LEGEND")),
    dict(key="g3", scene="lg8_goose", lines=["So scientists put satellite tags on them. In a twenty thirteen study of ninety-one geese, the highest flight logged was seven thousand two hundred and ninety meters. Most stayed far lower."],
         opts=dict(seq=["tags", "bars"], badge="91 GEESE TRACKED")),
    dict(key="g4", scene="lg8_goose", lines=["They mostly follow valleys and passes, flying only as high as the ground below makes them.",
                                            "Like and subscribe for more what-ifs."],
         opts=dict(seq=["valley"], cta=1, badge="VALLEYS, NOT PEAKS")),
    dict(key="g5", scene="lg8_goose", lines=["Still, it's astonishing. They can climb to four or six thousand meters in about seven hours of flapping, even at night."],
         opts=dict(seq=["climb"], badge="UP IN 7–8 HOURS")),
    dict(key="g6", scene="lg8_goose", lines=["And in a wind tunnel, a few geese briefly flew on air as thin as nine thousand meters. Everest-level thin."],
         opts=dict(seq=["tunnel"], badge="WIND TUNNEL TEST")),
    dict(key="g7", scene="lg8_endshort", lines=["Their secret starts with their lungs. So what if you had a bird's lungs? Full story on the channel."],
         hold=1.4, opts=dict(top="BIRD LUNGS?", look="goose")),
]

VIDEOS = {"b8_lungs": L1, "short_b8_lungs": S1, "short_b8_goose": S2}
CHAPTERS = {"b8_lungs": L1_CH}
MUSIC = {"b8_lungs": "airflow", "short_b8_lungs": "airflow_s", "short_b8_goose": "himalaya_s"}
TTS_MAP = {
    "para-bronk-eye": "parabronchi",
    "Mah-joon-gah-saw-rus": "Majungasaurus",
    "Hah-beh-ler": "Habeler",
    "November twenty-ninth": "November 29",
    "nineteen seventy-three": "1973",
    "nineteen sixty-eight": "1968",
    "nineteen seventy-eight": "1978",
    "twenty oh five": "2005",
    "twenty ten": "2010",
    "twenty thirteen": "2013",
    "twenty twenty-two": "2022",
    "twenty twenty": "2020",
    "zero point one nine": "0.19",
    "zero point four seven": "0.47",
}

META = {
    "b8_lungs": dict(
        title="What If You Had a Bird's Lungs?",
        hook=("In 1973 a Rüppell's vulture hit an airliner at about 11,300 meters, higher than Everest. Birds breathe in a completely different way: "
              "stiff lungs, air sacs that work like bellows, and air that flows one way through the lung. So what if you had a bird's lungs? "
              "What it would change in your body, on Everest and on race day, and why dinosaurs may have breathed this way first. "
              "An explainer, not health advice."),
        tags=["bird lungs", "what if you had a bird's lungs", "how birds breathe", "air sacs", "unidirectional airflow", "parabronchi",
              "alveoli", "dead space", "bar-headed goose", "Rüppell's vulture", "Everest", "altitude", "alligator lungs", "dinosaur breathing",
              "human body", "biology", "science", "what if"],
        hashtags="#whatif #science #humanbody", parent=None),
    "short_b8_lungs": dict(
        title="What If You Had a Bird's Lungs? #shorts",
        hook="A vulture once hit an airliner 11,300 meters up. Birds breathe one way through stiff lungs, pushed by air sacs, and their blood crosses the airflow. Even alligators breathe one way.",
        tags=["bird lungs", "air sacs", "one-way breathing", "dead space", "Rüppell's vulture", "alligator lungs", "human body", "what if", "shorts"],
        hashtags="#whatif #science #humanbody", parent="b8_lungs"),
    "short_b8_goose": dict(
        title="Do Geese Really Fly Over Everest? #shorts",
        hook="Bar-headed geese are famous for 'flying over Everest'. Satellite tracking of 91 geese (Hawkes et al. 2013) found a highest flight of 7,290 m, with most far lower: they follow valleys and passes. Still an incredible climb.",
        tags=["bar-headed goose", "Everest", "Himalayas", "bird migration", "high altitude", "geese", "satellite tracking", "bird lungs", "what if", "shorts"],
        hashtags="#whatif #science #nature", parent="b8_lungs"),
}
