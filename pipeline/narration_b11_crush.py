"""Batch 11 (Friday run, 2026-12-25): The Crush Files #4 and #5, both Shorts (1080x1920).

Scene prefix cf11_ = scenes_b11_crush.py. Kai and the Crush come from mc.py, the sets from kit3d.py
(new sets built in scenes_b11_crush.py):
  #4 short_b11_pupils   - do your pupils grow around your crush? (cosy low-poly cafe-library on a rainy
                          blue-hour evening; static per-beat cameras cached with kit3d.CACHE + slow dolly-in)
                          Bradley et al. 2008 (Psychophysiology): arousing pictures, pleasant or unpleasant, widen
                          pupils more than neutral ones; Kret et al. 2015 (Psychological Science): pupil mimicry;
                          Mathot 2018 review: two muscles (sphincter = parasympathetic, dilator = sympathetic), the
                          light response is large, psychological effects are small; Kahneman & Beatty 1966: effort.
  #5 short_b11_thinking - why you can't stop thinking about your crush (snowy town square on Christmas evening,
                          slow orbit, falling snow). Aron, Fisher et al. 2005 (J Neurophysiol, 17 people): photo
                          of the beloved -> right VTA / caudate (dopamine-rich reward areas), love as a
                          motivation/drive; Marazziti et al. 1999 (Psychological Medicine, 20 people): platelet
                          serotonin transporter like OCD patients, back to normal about a year later.
Neither has a long-form parent: both end on "More Crush Files on the channel." META["end_line"] carries
that pointer for the description; META["parent"] names the sibling Crush Short (as in narration_b7_crush.py).
"""

# =====================================================================  #4 PUPILS (cafe, rainy blue hour)
PUP = [
    dict(key="p1", scene="cf11_cafe", lines=["Your crush walks in, and your pupils get bigger. Is that actually real?"],
         opts=dict(mode="hook", hook="DO YOUR PUPILS GROW?"), sfx=[("pop", "L0+0.35")]),
    dict(key="p2", scene="cf11_cafe", lines=[
        "Your pupils are run by two tiny muscles. One squeezes them small, one pulls them wide. And you can't control either one."],
         opts=dict(mode="muscles", badge="TWO TINY MUSCLES"), sfx=[("whoosh", 0.0)]),
    dict(key="p3", scene="cf11_cafe", lines=[
        "In one study, Margaret Bradley's team tracked pupils as people viewed photos. Exciting ones, pleasant or scary, widened pupils more than dull ones."],
         opts=dict(mode="study", badge="ONE STUDY: EXCITING = WIDER"), sfx=[("whoosh", 0.0)]),
    dict(key="p4", scene="cf11_cafe", lines=[
        "So a big moment, like your crush walking in, can nudge them wider.",
        "Like and subscribe for more Crush Files."],
         opts=dict(mode="nudge", cta=1, badge="A SMALL NUDGE"), sfx=[("pop", "L0+0.6")]),
    dict(key="p5", scene="cf11_cafe", lines=[
        "And in a Dutch study led by Mariska Kret, people's pupils tended to copy the pupils on screen. You can force a smile, but not your pupils."],
         opts=dict(mode="mimic", badge="ONE STUDY: PUPIL MIMICRY"), sfx=[("whoosh", 0.0)]),
    dict(key="p6", scene="cf11_cafe", lines=[
        "But it's no mind-reading test. Light changes your pupils far more. So does hard thinking, like maths in your head."],
         opts=dict(mode="light", badge="NOT A MIND-READING TEST"), sfx=[("click", "L0+0.35")]),
    dict(key="p7", scene="cf11_cafe", lines=[
        "So big pupils might mean excitement. Or a dim room. Or a tricky sum. More Crush Files on the channel."], hold=1.3,
         opts=dict(mode="end"), sfx=[("pop", "L0+0.6")]),
]

# =====================================================================  #5 THINKING (snowy square, Christmas evening)
THINK = [
    dict(key="t1", scene="cf11_snow", lines=["You said you'd stop thinking about your crush. You've thought about them eleven times since."],
         opts=dict(mode="hook", hook="CAN'T STOP THINKING?"), sfx=[("pop", "L0+0.5")]),
    dict(key="t2", scene="cf11_snow", lines=[
        "Blame your brain. Arthur Aron, Helen Fisher and their team scanned the brains of seventeen people newly, intensely in love."],
         opts=dict(mode="scan", badge="ONE STUDY: 17 BRAIN SCANS"), sfx=[("whoosh", 0.0)]),
    dict(key="t3", scene="cf11_snow", lines=[
        "Seeing a photo of their person lit up reward areas, rich in dopamine, that help you want and chase things."],
         opts=dict(mode="reward", badge="REWARD SYSTEM: ON"), sfx=[("pop", "L0+0.3")]),
    dict(key="t4", scene="cf11_snow", lines=[
        "The team argued early love is less a feeling, more a drive: a goal your brain keeps returning to.",
        "Hit like and subscribe for more crush science."],
         opts=dict(mode="drive", cta=1, badge="LESS A FEELING, MORE A DRIVE"), sfx=[("whoosh", 0.0)]),
    dict(key="t5", scene="cf11_snow", lines=[
        "One tiny study, led by Donatella Marra-tsee-tee, tested twenty people newly in love. A serotonin marker in their blood looked like that of people with obsessive-compulsive disorder."],
         opts=dict(mode="sero", badge="ONE TINY STUDY: 20 PEOPLE"), sfx=[("whoosh", 0.0)]),
    dict(key="t6", scene="cf11_snow", lines=[
        "That doesn't make a crush a disorder. About a year later, retested, it was back to normal."],
         opts=dict(mode="later", badge="ABOUT A YEAR LATER"), sfx=[("pop", "L0+0.7")]),
    dict(key="t7", scene="cf11_snow", lines=[
        "So that replay loop is common, and it usually fades with time. More Crush Files on the channel."], hold=1.3,
         opts=dict(mode="end"), sfx=[("pop", "L0+0.6")]),
]

VIDEOS = {"short_b11_pupils": PUP, "short_b11_thinking": THINK}
CHAPTERS = {}
MUSIC = {"short_b11_pupils": "cf11_cafe_s", "short_b11_thinking": "cf11_snow_s"}
MUSIC_PRESETS = {
    # warm jazzy cafe loop: maj7 / min9 colours, unhurried
    "cf11_cafe_s": dict(chords=[[53, 57, 60, 64], [50, 57, 60, 65], [55, 59, 62, 65], [48, 55, 59, 64]],
                        bar=3.3, step=0.20625, bright=0.9),
    # wintry music-box feel: bright, open fifths and sus chords
    "cf11_snow_s": dict(chords=[[57, 64, 67, 71], [53, 60, 65, 69], [48, 55, 62, 67], [55, 62, 67, 74]],
                        bar=3.1, step=0.19375, bright=1.05),
}
TTS_MAP = {
    "Donatella Marra-tsee-tee": "Donatella Marazziti",
    "Marra-tsee-tee": "Marazziti",
    "seventeen people": "17 people",
    "twenty people": "20 people",
    "eleven times": "11 times",
}
END = "The Crush Files: real science of crushes, every Friday. More Crush Files on the channel."
META = {
    "short_b11_pupils": dict(
        title="Do Your Pupils Grow When You See Your Crush? #shorts",
        hook=("Do your pupils really get bigger when your crush walks in? A little, maybe. Two tiny muscles you can't control set "
              "your pupil size; in one 2008 study (Margaret Bradley and colleagues) exciting pictures, pleasant or unpleasant, widened "
              "pupils more than dull ones, and a 2015 Dutch study led by Mariska Kret found people's pupils tend to copy the pupils "
              "they watch. But it's no mind-reading test: light changes your pupils far more, and so does mental effort."),
        tags=["shorts", "crush", "the crush files", "pupils", "pupil dilation", "do your pupils dilate when you like someone",
              "pupil mimicry", "autonomic nervous system", "eyes", "body science", "psychology", "science"],
        hashtags="#shorts #crush #science", parent="short_b11_thinking", end_line=END),
    "short_b11_thinking": dict(
        title="Why You Can't Stop Thinking About Your Crush #shorts",
        hook=("Why does your crush live in your head? In a 2005 brain-scan study of 17 people in early, intense love, Arthur Aron, "
              "Helen Fisher and colleagues found that a photo of the loved one lit up dopamine-rich reward areas, and argued early "
              "love works more like a drive than an emotion. One tiny 1999 study (Donatella Marazziti, 20 people) found a serotonin "
              "marker that looked like the pattern in obsessive-compulsive disorder, back to normal about a year later. It's common, "
              "and it usually fades with time."),
        tags=["shorts", "crush", "the crush files", "can't stop thinking about my crush", "brain in love", "dopamine",
              "reward system", "serotonin", "Helen Fisher", "romantic love", "psychology", "science"],
        hashtags="#shorts #crush #science", parent="short_b11_pupils", end_line=END),
}
