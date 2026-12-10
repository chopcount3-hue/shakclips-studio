import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 10 Dec sources: Speed 2921253522 (One Piece Fortnite + Dele Alli, 6 Nov) unused windows and
# Agent00 2953966437 (car shopping with Rakai, 9 Dec, AMP, IRL).

# ishowspeed_m11 (@1:08:55, Fortnite): Speed cam bottom-left, frame.py @30 -> face (410, 790). Speed spots a player
# camping at Western Landing: "this dude gotta be a stream sniper", the fight, "I'm about to get pissed" -> ELIMINATED BY.
# Slur @70.6: the last range ends @69.8 (0.8 s margin) and the word is in extra_bleep too. f-word @66.6 bleeped + blanked.
SP = (0.214, 0.73)
P['speed_sniper'] = short('ishowspeed_m11', "Speed Found 1 Player Waiting for Him 😭 #ishowspeed #shorts",
    '', [[7.2, 9.1], [15.1, 17.0], [25.0, 28.3], [31.9, 38.7], [56.3, 59.0], [62.0, 69.8]],
    notes=[note(7.3, 'ONE PIECE FORTNITE 🏴‍☠️', 'yellow', dur=1.6), note(32.0, '"STREAM SNIPER" 👀', 'red', dur=1.6),
           note(62.1, 'THE FIGHT ⚔️', 'yellow', dur=1.3)],
    stickers=[emo(69.0, '💀', BR)],
    fxs=[hold(8.0, *SP, z=2.0), hold(16.0, *SP, z=2.0), hold(26.0, *SP, z=2.0), hold(34.0, *SP, z=2.0),
         zoomto(66.0, *SP, z=1.7, dur=2.6)],
    teaser=[67.8, 69.8], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(57.4, 'what', 0.3), S(69.4, 'bruh', 0.35)],
    extra_bleep=[[70.4, 71.0]], rep={66.6: ''},
    context="Speed found 1 player *WAITING* for him")

# agent00_m06 (@2:12:15, IRL driveway, 9 Dec): Agent00 shows Ray his new 1994 Mitsubishi Delica, tells him to stand
# behind it, revs: smoke over the driveway -> "that gotta be illegal" x2, right-hand drive, "two for one" deal.
# Burned-in Twitch chat (slurs) boxblurred in the SOURCE (crop 480x310 at 1440,0). Slurs @15.7/@19.8 (not used) and
# @74.5 (last range ends @73.0). f-words @26.5/@61.3/@64.0/@65.8 bleeped + blanked. Camera moves: zoom=1.2, no hold.
P['agent_van'] = short('agent00_m06', "Agent00 Showed Ray His New Japanese Van 😭 #agent00 #shorts",
    '', [[29.7, 37.7], [45.3, 48.7], [52.2, 57.4], [58.7, 60.5], [60.8, 66.4], [67.2, 73.0]],
    notes=[note(29.8, 'HIS NEW VAN 🚐', 'yellow', dur=1.6), note(45.4, 'STAND RIGHT THERE 😭', 'red', dur=1.5),
           note(67.3, 'HOW HE GOT IT 👀', 'yellow', dur=1.4)],
    stickers=[emo(53.0, '💀', BR)],
    fxs=[],
    teaser=[47.2, 48.7], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(52.3, 'what', 0.3), S(72.6, 'audience_laughing', 0.3)],
    rep={59.3: 'wheel', 61.3: '', 64.0: '', 65.8: ''},
    context="Agent00 showed Ray his new *JAPANESE VAN*", zoom=1.2)
# kaicenat_m00 (VOD 2954217358 "WATCHING EVERY MARVEL MOVIE ON STREAM" @0:17:40, before any film plays): Kai's mom calls
# on speaker after the Kai x Avengers announcement: crying, "congratulations son", then she wants to show the world the
# shed full of his old Avengers toys. Pull's transcript drifted ~30 s after 31 s (mom's speakerphone): re-transcribed
# (small.en, word timestamps, 36-64 s separately). Chat panel boxblurred in the SOURCE (crop 400x290 at 1520,0).
# frame.py @56 -> Kai's face (960, 840) of 1920x1080; full-cam stream -> still hold framing per cut, 1 push.
KF = (0.50, 0.68)
P['kai_mom'] = short('kaicenat_m00', "Kai Cenat's Mom Called Him Live on Stream 😭 #kaicenat #shorts",
    '', [[17.3, 18.9], [20.4, 21.3], [22.2, 29.2], [36.0, 40.6], [51.6, 59.8], [71.4, 76.5]],
    notes=[note(17.4, 'MOM IS CALLING 📞', 'yellow', dur=1.4), note(36.1, 'SHE WAS CRYING 🥹', 'yellow', dur=1.6),
           note(51.7, 'THEN SHE SAID THIS... 👀', 'red', dur=1.6)],
    stickers=[emo(58.6, '😭', BR)],
    fxs=[hold(18.0, *KF, z=1.5), hold(24.0, *KF, z=1.5), hold(38.0, *KF, z=1.5), hold(73.0, *KF, z=1.5),
         zoomto(56.0, *KF, z=1.7, dur=2.6)],
    teaser=[55.3, 59.8], music=('chill/slow_jam.mp3', 0.05, 0),
    sfx=[S(58.9, 'audience_laughing', 0.3)],
    context="Kai Cenat's mom had *1 THING* to tell the world")
save(P)
