"""Batch 09 extra standalone "happening now" Shorts (worker C). Scene prefix ex9_ = scenes_b9_extras.py.

  short_b9_europa : NASA's Europa Clipper flew past Earth on 3 Dec 2026 (3,228 km, Space.com 4 Dec update) on its way
                    to Jupiter (2030, 49 Europa flybys) -> parent b9_tardigrade
  short_b9_elnino : WMO, 3 Dec 2026: strongest El Niño since modern records began in 1950, near-certain to last through
                    March 2027; SWOT saw Kelvin-wave sea-level rise off Mexico; the Pliocene "permanent El Niño" debate
                    -> parent b9_blackhole (end_line: "More what-ifs about our planet on the channel.")
  short_b9_bennu  : Hirakawa, Takano, Koga et al., Nature, 2 Dec 2026: methyl and ethyl phosphoesters in OSIRIS-REx
                    samples of Bennu, made without life -> parent b9_blackhole
  short_b9_iceage : Breslin et al., Nature, 2 Dec 2026: six genomes from SW France, 23,000-13,000 years ago; a woman
                    from ~23,000 years ago with southern-European and Siberia-linked ancestry -> parent b9_tardigrade
TTS spellings map back to captions through TTS_MAP.
"""

# =====================================================================  EUROPA (space, happening now: 3 Dec 2026)
E = [
    dict(key="e1", scene="ex9_europa", lines=["What if the ocean under Europa's ice is alive?"],
         opts=dict(mode="hook", hook="IS EUROPA'S OCEAN ALIVE?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="e2", scene="ex9_europa", lines=["On December third, a spacecraft headed there skimmed past Earth: NASA's Europa Clipper, about three thousand two hundred kilometres up."],
         opts=dict(mode="flyby", badge="NASA · 3 DEC 2026"), sfx=[("whoosh", "L0+0.55")]),
    dict(key="e3", scene="ex9_europa", lines=["Earth's gravity flung it onward toward Jupiter, a free boost that saves fuel. It also tested its instruments on the way past."],
         opts=dict(mode="assist", badge="GRAVITY ASSIST")),
    dict(key="e4", scene="ex9_europa", lines=["It reaches Jupiter in twenty thirty, then swoops past Europa forty-nine times.",
                                            "Like and subscribe for more space news."],
         opts=dict(mode="jupiter", cta=1, badge="JUPITER · 2030"), sfx=[("pop", "L0+0.8")]),
    dict(key="e5", scene="ex9_europa", lines=["Under the ice, scientists think there's a salty ocean holding about twice the water of all Earth's oceans."],
         opts=dict(mode="ocean", badge="≈2× EARTH'S OCEAN WATER")),
    dict(key="e6", scene="ex9_europa", lines=["But Clipper isn't built to find life. It will check whether that ocean could support life: water, the right chemistry, and energy."],
         opts=dict(mode="habit", badge="HABITABLE? NOT 'ALIVE?'")),
    dict(key="e7", scene="ex9_europa", lines=["So is anything alive down there? Nobody knows yet."],
         opts=dict(mode="unknown", badge="STILL UNKNOWN")),
    dict(key="e8", scene="ex9_end", lines=["Now, what if you had a tardigrade's superpowers? Full story on the channel."], hold=1.4,
         opts=dict(top="WHAT IF YOU HAD TARDIGRADE POWERS?", look="europa")),
]

# =====================================================================  EL NINO (Earth, happening now: WMO 3 Dec 2026)
N = [
    dict(key="n1", scene="ex9_nino", lines=["What if El Neen-yo never ended?"],
         opts=dict(mode="hook", hook="WHAT IF EL NIÑO NEVER ENDED?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="n2", scene="ex9_nino", lines=["This week, the World Meteorological Organization called it the strongest since modern records began, in nineteen fifty."],
         opts=dict(mode="record", badge="WMO · 3 DEC 2026"), sfx=[("pop", "L0+0.7")]),
    dict(key="n3", scene="ex9_nino", lines=["It should last until at least March. Normally, trade winds pile warm water up in the western Pacific."],
         opts=dict(mode="normal", badge="A NORMAL YEAR")),
    dict(key="n4", scene="ex9_nino", lines=["When they weaken, that warm water sloshes east, carried by slow underwater bulges called Kelvin waves."],
         opts=dict(mode="kelvin", badge="EL NIÑO")),
    dict(key="n5", scene="ex9_nino", lines=["NASA's Swot satellite saw them lift the sea by about thirty centimetres along Mexico's Pacific coast.",
                                           "Like and subscribe for more planet science."],
         opts=dict(mode="swot", cta=1, badge="NASA SWOT · 2026")),
    dict(key="n6", scene="ex9_nino", lines=["A normal one lasts about a year. If it never ended, its usual pattern could stick: heavy rain in Peru and Ecuador, drought risk in Indonesia and Australia."],
         opts=dict(mode="forever", badge="WHAT IF IT STAYED?")),
    dict(key="n7", scene="ex9_nino", lines=["Some scientists argued Earth was stuck like this in the warm Ply-oh-seen, three million years ago. Newer studies mostly say no."],
         opts=dict(mode="pliocene", badge="A DEBATED IDEA")),
    dict(key="n8", scene="ex9_end", lines=["More what-ifs about our planet on the channel."], hold=1.6,
         opts=dict(top="MORE WHAT-IFS ABOUT OUR PLANET", look="nino")),
]

# =====================================================================  BENNU (space, happening now: Nature 2 Dec 2026)
Bn = [
    dict(key="b1", scene="ex9_bennu", lines=["What if the ingredients for life came from space?"],
         opts=dict(mode="hook", hook="LIFE'S INGREDIENTS FROM SPACE?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="b2", scene="ex9_bennu", lines=["In twenty twenty-three, NASA's Osiris Rex brought home about a hundred and twenty grams of dust from asteroid Bennu."],
         opts=dict(mode="sample", badge="OSIRIS-REX · SEPT 2023"), sfx=[("whoosh", "L0+0.45")]),
    dict(key="b3", scene="ex9_bennu", lines=["On December second, a team led by Japan's Jam-stek reported something new in it."],
         opts=dict(mode="lab", badge="NATURE · 2 DEC 2026")),
    dict(key="b4", scene="ex9_bennu", lines=["Phospho-esters: phosphate linked to carbon. The same kind of link holds your DNA's backbone together.",
                                            "Simple ones, methyl and ethyl phosphate, in tiny amounts.",
                                            "Like and subscribe for more space chemistry."],
         opts=dict(mode="bond", cta=2, badge="PHOSPHOESTERS"), sfx=[("pop", "L0+0.15")]),
    dict(key="b5", scene="ex9_bennu", lines=["The team thinks salty water drying out on Bennu's parent asteroid made them, no life needed."],
         opts=dict(mode="brine", badge="MADE BY GEOLOGY")),
    dict(key="b6", scene="ex9_bennu", lines=["Earlier, the same dust gave up amino acids, all five bases of DNA and RNA, and sugars."],
         opts=dict(mode="shelf", badge="EARLIER BENNU FINDS"), hold=0.5),
    dict(key="b7", scene="ex9_bennu", lines=["But no DNA, no cells. Just ingredients. Whether rocks like this helped start life on Earth is still unknown."],
         opts=dict(mode="unknown", badge="STILL UNKNOWN")),
    dict(key="b8", scene="ex9_end", lines=["Now, what if a black hole was next door? Full story on the channel."], hold=1.4,
         opts=dict(top="A BLACK HOLE NEXT DOOR?", look="bennu")),
]

# =====================================================================  ICE AGE (body/Earth, happening now: Nature 2 Dec 2026)
I = [
    dict(key="i1", scene="ex9_ice", lines=["What if you lived at the peak of the Ice Age?"],
         opts=dict(mode="hook", hook="LIVE AT THE ICE AGE PEAK?"), sfx=[("whoosh", "L0+0.1")]),
    dict(key="i2", scene="ex9_ice", lines=["This week, scientists published DNA from a woman who lived in southwestern France about twenty-three thousand years ago."],
         opts=dict(mode="dna", badge="NATURE · 2 DEC 2026")),
    dict(key="i3", scene="ex9_ice", lines=["That's near the coldest point of the last Ice Age, when ice sheets buried Scandinavia and most of Britain and Ireland."],
         opts=dict(mode="sheets", badge="LAST GLACIAL MAXIMUM")),
    dict(key="i4", scene="ex9_ice", lines=["So much water was locked in ice that the sea sat about a hundred and twenty metres lower.",
                                          "Like and subscribe for more deep time."],
         opts=dict(mode="sea", cta=1, badge="SEA ≈120 M LOWER")),
    dict(key="i5", scene="ex9_ice", lines=["You could walk from France to Britain, and the planet was about six degrees colder than today."],
         opts=dict(mode="walk", badge="≈6 °C COLDER")),
    dict(key="i6", scene="ex9_ice", lines=["Her DNA links her to groups in southern Europe and, more distantly, Siberia. That's ancestry over generations, not her own journey."],
         opts=dict(mode="links", badge="ANCESTRY, NOT A JOURNEY")),
    dict(key="i7", scene="ex9_ice", lines=["Still unknown: when that Siberian link arrived. And six genomes is a small sample."],
         opts=dict(mode="unknown", badge="SIX GENOMES")),
    dict(key="i8", scene="ex9_end", lines=["Now, what if you had a tardigrade's superpowers? Full story on the channel."], hold=1.4,
         opts=dict(top="WHAT IF YOU HAD TARDIGRADE POWERS?", look="ice")),
]

VIDEOS = {"short_b9_europa": E, "short_b9_elnino": N, "short_b9_bennu": Bn, "short_b9_iceage": I}
MUSIC = {"short_b9_europa": "ex9_icemoon_s", "short_b9_elnino": "ex9_swell_s", "short_b9_bennu": "ex9_phosphor_s",
         "short_b9_iceage": "ex9_glacial_s"}
TTS_MAP = {
    "three thousand two hundred kilometres": "3,200 kilometres",
    "Jupiter in twenty thirty": "Jupiter in 2030",
    "Europa forty-nine times": "Europa 49 times",
    "El Neen-yo": "El Niño",
    "Swot satellite": "SWOT satellite",
    "about thirty centimetres": "about 30 centimetres",
    "Ply-oh-seen": "Pliocene",
    "three million years ago": "3 million years ago",
    "In twenty twenty-three": "In 2023",
    "Osiris Rex": "OSIRIS-REx",
    "a hundred and twenty grams": "120 grams",
    "Jam-stek": "JAMSTEC",
    "Phospho-esters": "Phosphoesters",
    "twenty-three thousand years ago": "23,000 years ago",
    "a hundred and twenty metres": "120 metres",
    "about six degrees colder": "about 6 °C colder",
}

META = {
    "short_b9_europa": dict(
        title="What If Europa's Hidden Ocean Is Alive? #shorts",
        hook=("On 3 December 2026, NASA's Europa Clipper flew about 3,228 km above Earth for a gravity assist on its way to Jupiter "
              "(arrival 2030, then 49 flybys of Europa). Europa probably hides a salty ocean with about twice the water of Earth's oceans. "
              "Clipper looks for the conditions for life (water, chemistry, energy), not life itself: whether anything lives there is unknown."),
        tags=["Europa Clipper", "Europa", "Jupiter", "ocean moon", "gravity assist", "Earth flyby", "NASA", "habitability",
              "astrobiology", "space news", "what if", "shorts"],
        hashtags="#shorts #space #europa", parent="b9_tardigrade"),
    "short_b9_elnino": dict(
        title="What If El Niño Never Ended? #shorts",
        hook=("On 3 December 2026 the WMO called the 2026/27 El Niño the strongest since modern datasets began in 1950, near-certain to "
              "last through March 2027. How it works: weaker trade winds let warm Pacific water slosh east in Kelvin waves, which NASA's "
              "SWOT satellite saw raising sea level off Mexico. What if it never ended? Scientists once argued the Pliocene had a "
              "'permanent El Niño'; newer studies mostly disagree."),
        tags=["El Niño", "El Nino 2026", "WMO", "Pacific Ocean", "Kelvin waves", "SWOT", "trade winds", "Pliocene",
              "climate science", "ocean science", "Earth science", "shorts"],
        hashtags="#shorts #science #earth", parent="b9_blackhole", end_line="More what-ifs about our planet on the channel."),
    "short_b9_bennu": dict(
        title="Life's Ingredients, Found in an Asteroid #shorts",
        hook=("A Nature paper published on 2 December 2026 (Hirakawa, Takano, Koga et al.) reports methyl and ethyl phosphoesters in "
              "samples of asteroid Bennu returned by NASA's OSIRIS-REx: phosphate linked to carbon, the kind of bond in DNA's backbone, "
              "made by geology, not life. Amounts are tiny, and no DNA or cells were found. Did space rocks help start life on Earth? Unknown."),
        tags=["Bennu", "OSIRIS-REx", "asteroid", "phosphoesters", "origin of life", "DNA", "astrobiology", "JAMSTEC",
              "Nature", "space news", "shorts"],
        hashtags="#shorts #space #science", parent="b9_blackhole"),
    "short_b9_iceage": dict(
        title="What If You Lived at the Peak of the Ice Age? #shorts",
        hook=("A Nature paper published on 2 December 2026 (Breslin et al.) reports genomes of six people who lived in southwestern France "
              "23,000 to 13,000 years ago. The oldest, a woman from about 23,000 years ago, lived near the peak of the last Ice Age, "
              "with ancestry linked to southern Europe and, more distantly, Siberia. What was her world like?"),
        tags=["Ice Age", "Last Glacial Maximum", "ancient DNA", "genomes", "France", "hunter-gatherers", "sea level", "ice sheets",
              "human history", "Nature", "shorts"],
        hashtags="#shorts #science #history", parent="b9_tardigrade"),
}
