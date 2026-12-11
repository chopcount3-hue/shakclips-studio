import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 11 Dec sources: Agent00 2953966437 (car shopping + new van, 9 Dec, AMP, IRL) unused
# windows (hand-added agw_<a> from days/2026-12-10/moments_2953966437.md) and Kai 2954217358 (Marvel marathon,
# 9 Dec, Kai x Avengers) mom call just after the window used for kai_mom (kaiw_1178 = 1178-1268, before any film).

# agw_m13 (@3:55:00, in the back of Agent's new van with Ray, 9 Dec): Valkyrae calls Agent on speaker about her
# Valorant tournament: "we were looking for lower rank people ... anyone that's garbage, brand new, never played a true
# game and is lying" -> "Hold on! No, I really did it!" -> "If I beat you in Counter Strike, what makes you think you
# could beat me in Valorant?" "I don't remember. Short-term memory." "That's very convenient."
# Burned-in chat panel boxblurred in the SOURCE (crop 480x310 at 1440,0). IRL camera moves: zoom=1.2, 1 push.
AF = (0.42, 0.42)
P['agent_tourney'] = short('agw_m13', "Agent00 Got 1 Call From Valkyrae 😭 #agent00 #shorts",
    '', [[54.3, 67.0], [67.1, 70.4], [70.8, 82.6]],
    notes=[note(54.5, 'VALKYRAE ON SPEAKER 📞', 'yellow', dur=1.6), note(61.5, 'WHO IT\'S FOR... 👀', 'red', dur=1.4),
           note(71.0, 'THEN THIS 😭', 'yellow', dur=1.3)],
    stickers=[emo(80.2, '💀', BR)],
    fxs=[zoomto(66.0, *AF, z=1.5, dur=2.4)],
    teaser=[61.4, 64.7], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(66.9, 'what', 0.3), S(80.1, 'audience_laughing', 0.3)],
    context="Agent00 joined Valkyrae's tournament for *1 REASON*", zoom=1.2)

# kaiw_1178 (VOD 2954217358 @0:19:38): Kai's mom still on speaker: "until you are parents you'd understand why I yap so
# much ... he's just greater than great" -> Kai: "when we're watching this movie we have to keep it to a silence" ->
# "I put on do not disturb" "I bet, me too" -> mom: "let's just bring up the superheroes in the family. So DC Nation"
# -> Kai: "Ma, Ma, Ma." (DC on a Marvel stream). Words 0-30 re-transcribed separately (speakerphone gap again).
# Chat panel boxblurred in the SOURCE (crop 400x300 at 1520,0). frame.py @75 -> Kai's face (900, 850) of 1920x1080.
KF = (0.47, 0.76)
P['kai_rules'] = short('kaiw_1178', "Kai Cenat Gave His Mom 1 Rule for Movie Night 😭 #kaicenat #shorts",
    '', [[3.0, 9.8], [14.4, 18.9], [40.6, 46.4], [54.8, 60.9], [66.9, 73.4]],
    notes=[note(3.1, 'MOM ON SPEAKER 📞', 'yellow', dur=1.5), note(40.7, 'KAI\'S RULE 🤫', 'yellow', dur=1.4),
           note(67.0, 'THEN MOM SAID... 👀', 'red', dur=1.5)],
    stickers=[emo(72.2, '😭', BR)],
    fxs=[hold(6.0, *KF, z=1.5), hold(16.0, *KF, z=1.5), hold(43.0, *KF, z=1.5), hold(57.0, *KF, z=1.5),
         zoomto(70.5, *KF, z=1.7, dur=2.4)],
    teaser=[69.8, 73.4], music=('chill/slow_jam.mp3', 0.05, 0),
    sfx=[S(71.9, 'audience_laughing', 0.3)],
    rep={70.0: 'DC', 70.4: 'Nation.'},
    context="Kai Cenat's mom joined his Marvel stream with *1 IDEA*")

# agw_m15 (@4:48:35, Agent plays Marvel Rivals and watches Ray's stream: Ray is driving Agent's brand-new van live):
# "Ray got my van, you have to be lying bro" -> on Ray's stream: Ray at the wheel -> "Ray, this is my only car right now
# bro, there's no second car. Tell (him to give) me my car back, man." -> "Tell him about Ray, give his car back."
# Right side (Agent's chat + Ray's chat) boxblurred in the SOURCE (crop 580x650 at 1340,0). Agent's cam bottom-right:
# face (1640, 853) of 1920x1080 -> still hold framing on the game cuts, whole picture while Ray's stream shows.
GF = (0.854, 0.79)
P['agent_vanback'] = short('agw_m15', "Ray Took Agent00's New Van on Stream 😭 #agent00 #ray #shorts",
    '', [[27.4, 31.0], [44.0, 50.0], [65.3, 70.1]],
    notes=[note(27.5, 'AGENT\'S NEW VAN 🚐', 'yellow', dur=1.5), note(44.1, 'RAY IS LIVE IN IT 😭', 'red', dur=1.6),
           note(65.4, 'NO SECOND CAR 💀', 'yellow', dur=1.4)],
    stickers=[],
    fxs=[hold(29.0, *GF, z=2.4), hold(67.0, *GF, z=2.4)],
    teaser=[44.0, 46.8], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(48.6, 'bruh', 0.3)],
    rep={29.0: 'van,', 52.2: ''},
    context="Agent00 has *1 CAR* and Ray took it")
save(P)
