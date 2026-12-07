"""Batch 09 BODY topic (happening now + owner's backlog): What If You Had a Tardigrade's Superpowers?
(+ teaser Short and the "tardigrades on the Moon" Short).

News peg: Nature, published 2 Dec 2026, "Pre-adapted translation-inert cytoplasm underlies tardigrade anhydrobiosis"
(Alwin Köhler's team, Max Perutz Labs / MedUni Vienna + Uni Vienna). Isolated storage cells of Ramazzottius varieornatus:
about half survived complete drying + rehydration; human (HeLa) cells in the same test did not; tardigrade cells hold
almost 3x the dry matter per volume; 83% of ribosomes inactive even in fed animals. Confirmed = lab result on isolated
cells of one species; unknown = whether it explains the whole animal; no medical technology.
Explainer only (no health or medical advice). "Your new body" beats are labelled pure what-if / rough math.
Scene prefix td9_ = scenes_b9_tardigrade.py. TTS spellings map back to captions via TTS_MAP.
"""
CARD = 1.9

def card(key, text, label="WATER BEARS"):
    return dict(key=key, scene="td9_card", lines=[], hold=CARD, sfx=[("whoosh", 0.0)], opts=dict(text=text, label=label))

# =====================================================================  LONG-FORM
L1 = [
    dict(key="hook", scene="td9_hook", lines=[
        "On December second, twenty twenty-six, a team in Vienna published something strange in the journal Nature.",
        "They took cells out of a tiny animal, a tardigrade, and dried them out completely. Bone dry. Then they added water.",
        "About half of those cells came back to life. Human cells in the same test? Not one survived.",
        "So what if your whole body could do that? What if you had a tardigrade's superpowers?"],
         opts=dict(mode="intro"), hold=0.2),
    dict(key="title", scene="td9_title", lines=[], hold=3.2, sfx=[("rumble", 0.0)],
         opts=dict(l1="WHAT IF YOU HAD", l2="A TARDIGRADE'S SUPERPOWERS?")),
    card("c0", "MEET THE WATER BEAR"),
    dict(key="meet", scene="td9_meet", lines=[
        "First, meet the owner of those cells. A tardigrade, also called a water bear.",
        "It's an animal, not a germ. But a small one. Most are a millimeter long or less, so you'd need a microscope to get a good look.",
        "It has a plump, segmented body and eight stubby legs, each tipped with tiny claws. It walks slowly, like a bear in a sleeping bag.",
        "In seventeen seventy-three, the German zoologist Johann Gur-tseh described them, and called them little water bears. Three years later, Lazzaro Spah-lan-zah-nee named the group Tardigrada. It means slow steppers.",
        "Scientists have named about thirteen hundred species. They live wherever there's liquid water: oceans, lakes, and the thin film of water on moss and lichen. They've been found above six thousand meters in the Himalayas, and more than four thousand seven hundred meters deep in the ocean.",
        "And the ones living in moss have a problem. Moss dries out. All the time."]),
    card("c1", "THE TUN"),
    dict(key="tun", scene="td9_tun", lines=[
        "So when its little puddle disappears, a moss tardigrade does something remarkable.",
        "It pulls in its head and legs, curls into a tight little barrel, and lets its water go. More than ninety-five percent of it.",
        "Scientists call this dried-up barrel a tun. Its metabolism drops to a tiny fraction of normal. One team put it at about zero point one percent. It isn't dead. It's paused.",
        "Back in twenty fifteen, biologist Thomas Boothby reported special proteins that, as a tardigrade dries, set into a glass-like solid. They hold the cell's delicate machinery in place, a bit like an insect trapped in amber.",
        "Add water, and the glass melts away. The tun swells, the legs come back out, and the water bear walks off. The longer it stayed dry, the longer that wake-up tends to take."]),
    card("c2", "THE NEW STUDY", label="NATURE · 2 DEC 2026"),
    dict(key="study", scene="td9_study", lines=[
        "But one big question was still open. How do the cells themselves survive? That's what the new study set out to test.",
        "The team, led by Alwin Ker-ler at the Max Peh-rootz Labs in Vienna, worked with a hardy species called Rah-mah-tsot-ee-us.",
        "They punctured the animals and collected hundreds of free-floating storage cells. Then they dried those cells completely, on their own, outside the body, and added water back.",
        "Roughly half of them survived. They tried the same thing with a common line of human cells grown in the lab. None survived.",
        "Then they looked inside, in three dimensions, with a technique called cryo-electron tomography. The tardigrade cells were packed. Per unit of volume, they held almost three times as much dry matter as human cells: crowded with granules, fat droplets, and ribosomes, the cell's protein factories.",
        "The researchers suggest that this crowding could help hold everything steady as water leaves, and protect the cell as it turns glassy.",
        "And there was one more surprise. Even in well-fed tardigrades with plenty of water, eighty-three percent of the ribosomes they examined were switched off. Blocked. As if the cells were always half-ready for disaster.",
        "So here's what is confirmed: isolated cells, from one species, in a lab. What's still unknown is how much this explains about the whole animal. And to be clear, there's no medical technology here. Nobody can make human cells do this."]),
    card("c3", "THE REAL RECORDS"),
    dict(key="records", scene="td9_records", lines=[
        "So how tough is a tun, really? You'll find a lot of wild claims online. Let's stick to the experiments.",
        "Cold. In nineteen eighty-three, scientists collected moss in Antarctica and froze it at minus twenty degrees Celsius. In twenty fourteen, more than thirty years later, they thawed it.",
        "Two tardigrades and one egg came back to life. One of the revived animals went on to lay nineteen eggs, and fourteen of them hatched.",
        "Space. In September twenty oh seven, a Swedish-led experiment sent dried tardigrades into orbit on the Foton-M3 satellite, for ten days, open to the vacuum of space.",
        "Most of them survived the vacuum and the cosmic radiation. But the ones hit by full, unfiltered sunlight fared far worse. Only a few made it. Still, the survivors laid eggs that hatched normally."]),
    card("c3b", "RADIATION AND HEAT"),
    dict(key="records2", scene="td9_records2", lines=[
        "Halfway through the records, a quick favour. If this is blowing your mind, a like and a subscribe really help the channel.",
        "Radiation. In a two thousand six study, half of one species survived about five thousand gray of gamma rays, at least for the first two days. For a person, about five gray all at once is likely to be fatal without treatment. That's roughly a thousand times more.",
        "But surviving isn't the same as being fine. Above about a thousand gray, the tardigrades in that study couldn't produce young that hatched.",
        "One species even makes its own shield, a protein called Dee-sup, short for damage suppressor. In twenty sixteen, Japanese researchers put it into human cells in a dish, and X-ray damage to their DNA dropped by about forty percent.",
        "Heat is where the myths creep in. You'll read that tuns survive more than one hundred and fifty degrees. That comes from very short exposures. In a twenty twenty study, dried tuns held at about sixty-three degrees for a full day were half dead.",
        "And time. You might read that they can wait a century. The longest well-documented case is about twenty years, in dried moss. Still amazing. Just not forever."],
         opts=dict(cta=0)),
    card("c4", "YOUR NEW BODY"),
    dict(key="you", scene="td9_you", lines=[
        "Okay. Let's give you the full tardigrade kit. This part is pure what-if. No experiment has done anything like it.",
        "Your body is roughly sixty percent water. As a tun, you'd let almost all of it go.",
        "By our rough math, a seventy-kilogram person who lost ninety-five percent of their water would end up around thirty kilograms. A curled-up, crinkly husk.",
        "Every one of your cells would need the new tricks: packed insides, glassy proteins, protein factories ready to switch off, and maybe some Dee-sup guarding your DNA.",
        "And you're not one cell. One careful estimate puts an adult human at around thirty trillion cells, organized into organs that would all have to stop, and restart, together. Nobody knows if anything that big could do it."]),
    card("c5", "THREE DAYS"),
    dict(key="dry", scene="td9_dry", lines=[
        "So, day one of your new life. A heat wave hits, and your water runs out.",
        "A normal human body can't stop needing water. Yours can. You lie down, pull in your arms and legs, and start to dry.",
        "In the lab, tardigrades are dried slowly. In one study, the drying took three days. So, by our guess, would yours.",
        "By day three, you're a tun. No breathing you'd notice, no heartbeat you'd feel. Just waiting."]),
    card("c6", "THIRTY YEARS"),
    dict(key="decades", scene="td9_decades", lines=[
        "Now jump ahead. Like that Antarctic moss, you're frozen solid for thirty years.",
        "Then someone adds water. For the tardigrade from the moss, it took about two weeks to crawl and eat again. By our guess, your wake-up would be just as groggy.",
        "Your friends have aged three decades. Your phone is a museum piece. And you have no memory of the wait at all."]),
    card("c7", "IN ORBIT"),
    dict(key="orbit", scene="td9_orbit", lines=[
        "So could you ride on the outside of a spacecraft? The vacuum, maybe. The tardigrades handled that.",
        "But the sunlight up there is brutal. The tuns that got full sun mostly died. So you'd want shade, and a ride home, and a drink of water on arrival."]),
    dict(key="twist", scene="td9_twist", lines=[
        "And here's the twist. A water bear isn't tough the way a superhero is tough.",
        "Awake, it's fragile. In that twenty twenty heat study, active tardigrades in water at about thirty-seven degrees, roughly your body temperature, were half dead after a single day.",
        "Most of the records you just heard, the cold, the vacuum, the heat, were set by dried or frozen animals, not by walking water bears. Their superpower isn't fighting danger. It's switching off, and waiting it out.",
        "The new study suggests that waiting is built in. Even on a good day, their cells keep most of their protein factories switched off, ready to stop at short notice.",
        "And awake, they don't live long. A few months to a couple of years. The tun is how they stretch that out.",
        "So with a tardigrade's superpowers, you wouldn't be the hero who walks through fire. You'd be the one who curls up, goes quiet, and is still there when it's over."],
         sfx=[("scratch", 0.0)]),
    dict(key="outro", scene="td9_end", lines=[
        "Back in Vienna, about half of those dried tardigrade cells woke up when the water came back. The human cells didn't. For now, that trick belongs to the water bears.",
        "So if you could switch off and wake up later, when would you choose to wake up? Tell me in the comments."],
         hold=1.6, opts=dict(q="WHEN WOULD YOU WAKE UP?")),
]
L1_CH = [("hook", "Dried cells that came back"), ("c0", "Meet the water bear"), ("c1", "The tun"),
         ("c2", "The new study (Nature, 2 Dec 2026)"), ("c3", "The real records: cold and space"), ("c3b", "Radiation, heat and time"), ("c4", "Your new body"),
         ("c5", "Three days: drying out"), ("c6", "Thirty years: frozen"), ("c7", "In orbit"),
         ("twist", "The twist: fragile when awake"), ("outro", "When would you wake up?")]

# =====================================================================  SHORTS
S1 = [  # teaser cut from the long-form
    dict(key="a1", scene="td9_hook", lines=["Dry a tardigrade into a husk. Add water. It walks away."],
         opts=dict(seq=["wake"], hook="DRY IT. ADD WATER.")),
    dict(key="a2", scene="td9_tun", lines=["It pulls in its legs, lets go of more than ninety-five percent of its water, and becomes a tiny barrel called a tun."],
         opts=dict(seq=["curl", "tun"], badge="THE TUN")),
    dict(key="a3", scene="td9_study", lines=["On December second, a team in Vienna reported in Nature that they'd dried out tardigrade cells on their own. About half survived."],
         opts=dict(seq=["vienna", "result"], badge="NATURE · 2 DEC 2026")),
    dict(key="a4", scene="td9_study", lines=["Human cells in the same test? None.",
                                            "Like and subscribe for more what-ifs."],
         opts=dict(seq=["humanzero"], cta=1, badge="HUMAN CELLS: 0")),
    dict(key="a5", scene="td9_study", lines=["The secret may be packing. Their cells hold almost three times the dry matter of ours, ready to turn glassy."],
         opts=dict(seq=["packed", "glassy"], badge="≈3× DRY MATTER")),
    dict(key="a6", scene="td9_study", lines=["And most of their protein factories stay switched off, even on a good day. No medical tech yet."],
         opts=dict(seq=["ribo", "known"], badge="83% SWITCHED OFF")),
    dict(key="a7", scene="td9_endshort", lines=["So what if you had a tardigrade's superpowers? Full story on the channel."],
         hold=1.4, opts=dict(top="TARDIGRADE SUPERPOWERS?")),
]
S2 = [  # standalone: tardigrades on the Moon (Beresheet 2019 + Traspas & Burchell 2021)
    dict(key="m1", scene="td9_moon", lines=["Are there tardigrades on the Moon? Maybe. And it would be our fault."],
         opts=dict(seq=["q"], hook="TARDIGRADES ON THE MOON?")),
    dict(key="m2", scene="td9_moon", lines=["On April eleventh, twenty nineteen, Israel's Beh-reh-sheet lander crashed on the Moon. On board: a DVD-sized archive of human knowledge, sealed in resin, and a few thousand dried tardigrades."],
         opts=dict(seq=["crash", "library"], badge="11 APRIL 2019")),
    dict(key="m3", scene="td9_moon", lines=["Dried tardigrades can survive vacuum, deep cold and huge doses of radiation. So could they survive the crash?"],
         opts=dict(seq=["tough"], badge="TOUGH ENOUGH?")),
    dict(key="m4", scene="td9_moon", lines=["Like and subscribe for more space mysteries.", "In twenty twenty-one, scientists at the University of Kent loaded hibernating tardigrades into nylon bullets, and fired them from a gas gun."],
         opts=dict(seq=["gun"], cta=0, badge="THE WATER BEAR GUN")),
    dict(key="m5", scene="td9_moon", lines=["Up to about nine hundred meters per second, some survived. Any faster, and none did."],
         opts=dict(seq=["speed"], badge="≈900 M/S LIMIT")),
    dict(key="m6", scene="td9_moon", lines=["The team said Beh-reh-sheet's crash would have hit harder than that. And with no liquid water on the Moon, they could never wake up anyway."],
         opts=dict(seq=["verdict", "nowater"], badge="PROBABLY NOT")),
    dict(key="m7", scene="td9_endshort", lines=["So what if you had a tardigrade's superpowers? Full story on the channel."],
         hold=1.4, opts=dict(top="TARDIGRADE SUPERPOWERS?", look="moon")),
]

VIDEOS = {"b9_tardigrade": L1, "short_b9_tardigrade": S1, "short_b9_moonbears": S2}
CHAPTERS = {"b9_tardigrade": L1_CH}
MUSIC = {"b9_tardigrade": "td9_micro", "short_b9_tardigrade": "td9_micro_s", "short_b9_moonbears": "td9_moon_s"}
TTS_MAP = {
    "Gur-tseh": "Goeze",
    "Spah-lan-zah-nee": "Spallanzani",
    "Ker-ler": "Köhler",
    "Max Peh-rootz": "Max Perutz",
    "Rah-mah-tsot-ee-us": "Ramazzottius",
    "Dee-sup": "Dsup",
    "Beh-reh-sheet": "Beresheet",
    "December second": "December 2",
    "April eleventh": "April 11",
    "seventeen seventy-three": "1773",
    "nineteen eighty-three": "1983",
    "two thousand six": "2006",
    "twenty oh seven": "2007",
    "twenty fifteen": "2015",
    "twenty nineteen": "2019",
    "thirteen hundred species": "1,300 species",
    "six thousand meters": "6,000 meters",
    "four thousand seven hundred meters": "4,700 meters",
    "ninety-five percent": "95%",
    "eighty-three percent": "83%",
    "zero point one percent": "0.1%",
    "five thousand gray": "5,000 gray",
    "a thousand gray": "1,000 gray",
    "seventy-kilogram": "70-kilogram",
    "thirty kilograms": "30 kilograms",
    "thirty trillion": "30 trillion",
    "minus twenty degrees": "minus 20 degrees",
    "sixty-three degrees": "63 degrees",
    "thirty-seven degrees": "37 degrees",
    "one hundred and fifty degrees": "150 degrees",
    "nine hundred meters per second": "900 meters per second",
}

META = {
    "b9_tardigrade": dict(
        title="What If You Had a Tardigrade's Superpowers?",
        hook=("On 2 December 2026, a team at the Max Perutz Labs in Vienna reported in Nature that about half of the tardigrade cells they dried out "
              "completely came back to life when rehydrated, while human cells in the same test did not. So what if you had a water bear's superpowers? "
              "The tun state, the real survival records (with the myths trimmed), a speculative 'new body', and the twist: their toughness is about waiting, not fighting. "
              "An explainer, not health or medical advice; the study shows no medical technology."),
        tags=["tardigrade", "water bear", "tardigrades", "what if you had a tardigrade's superpowers", "tun state", "anhydrobiosis", "cryptobiosis",
              "Ramazzottius varieornatus", "Max Perutz Labs", "Nature 2026", "Dsup", "tardigrades in space", "extremophile", "human body",
              "biology", "science news", "science", "what if"],
        hashtags="#whatif #science #tardigrade", parent=None),
    "short_b9_tardigrade": dict(
        title="What If You Could Survive Being Dried Out? #shorts",
        hook=("Tardigrades can dry into a 'tun' and walk away when you add water. On 2 Dec 2026 a Vienna team reported in Nature that about half of "
              "tardigrade cells survived complete drying on their own; human cells did not. Lab result only, no medical technology."),
        tags=["tardigrade", "water bear", "tun", "dehydration", "anhydrobiosis", "Nature", "cells", "human body", "what if", "shorts"],
        hashtags="#whatif #science #tardigrade", parent="b9_tardigrade"),
    "short_b9_moonbears": dict(
        title="Are There Tardigrades on the Moon? #shorts",
        hook=("Israel's Beresheet lander crashed on the Moon on 11 April 2019 carrying a few thousand dried tardigrades. In 2021, University of Kent "
              "scientists (Traspas & Burchell, Astrobiology) fired tardigrades from a gas gun: none survived above about 900 m/s, and the team said "
              "the crash would have exceeded that. With no liquid water, they couldn't revive anyway."),
        tags=["tardigrades on the moon", "tardigrade", "water bear", "Beresheet", "moon", "Arch Mission", "panspermia", "astrobiology",
              "space", "what if", "shorts"],
        hashtags="#whatif #space #tardigrade", parent="b9_tardigrade"),
}
