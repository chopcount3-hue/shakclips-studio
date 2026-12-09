import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). IRL haunted-house VOD 2911712860 (26 Oct): zoom=1.2, no hold framing (camera moves).

# m01 (@0:22:35): the house's guide tells Speed the shadow walks around the bed and the house; Speed: "let's get out of
# here" x3, "hell no"; downstairs the guide says "this place is violent" -> "what do you mean violent?" -> scratches.
# Ends before "it bled". "fucked" @8.3 not in a range.
P['speed_tour'] = short('ishowspeed_m01', "Speed Heard 1 Story and Wanted OUT 😭 #ishowspeed #shorts",
    '', [[3.7, 6.1], [13.9, 21.2], [23.3, 25.5], [27.5, 28.2], [77.7, 87.6]],
    notes=[note(3.8, 'THE HOUSE TOUR 🏚️', 'yellow', dur=1.6), note(23.4, 'HE WANTS OUT 🏃', 'red', dur=1.4),
           note(81.8, '"VIOLENT"?? 😳', 'yellow', dur=1.4)],
    stickers=[emo(27.6, '😭', BR)],
    fxs=[],
    teaser=[23.3, 25.5], music=('mystery/investigations.mp3', 0.06, 0),
    sfx=[S(78.8, 'dun_dun_dunnn', 0.3), S(27.7, 'bruh', 0.35)],
    context="Speed's haunted house guide told him *1 THING*", zoom=1.2)

# m13 (@1:33:00): basement, red light. Speed suddenly grabs his leg: "I just got the biggest cr-", "bro I'm not even
# trolling" -> "not everything is a damn spiritual reaction, I got a cramp on my leg" -> crew: "you think the ghosts stop
# the blood in your legs?" Whisper heard cramp as cre/crepe/crew: fixed. f-words @67.9/@82.6 bleeped + blanked.
P['speed_cramp'] = short('ishowspeed_m13', "Speed Blamed 1 Cramp, Not the Ghost 😭 #ishowspeed #shorts",
    '', [[43.9, 48.3], [54.0, 56.4], [59.6, 71.0], [81.8, 86.5]],
    notes=[note(44.0, 'SOMETHING HIT HIM 😳', 'yellow', dur=1.6), note(59.7, 'THE TRUTH 🦵', 'red', dur=1.4),
           note(66.8, 'THE CREW 👀', 'yellow', dur=1.3)],
    stickers=[emo(70.0, '💀', BR)],
    fxs=[],
    teaser=[59.6, 64.4], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(44.1, 'oh_no', 0.3), S(70.3, 'audience_laughing', 0.3)],
    rep={44.9: 'cramp-', 46.7: 'cramp-', 55.3: '', 66.0: 'cramp', 82.3: 'cramp', 67.9: '', 82.6: ''},
    context="Speed felt something in his leg in the *HAUNTED HOUSE*", zoom=1.2)

# m11 (@1:18:45): night-vision porch cam. A figure in a white mask stands in the dark yard; Speed: "who was that?",
# "stop trolling bro", "who are you? are you a fan?" and laughs. Slur @42.8 kept out (range starts 44.9, 2 s margin);
# 'knife' line @74.5 cut (ends 70.6). f-words @52.9/@56.1/@59.8 bleeped + blanked.
P['speed_mask'] = short('ishowspeed_m11', "Speed Went Outside and Saw 1 Mask 😭 #ishowspeed #shorts",
    '', [[44.9, 49.6], [52.8, 60.5], [62.4, 70.6]],
    notes=[note(45.0, 'OUTSIDE THE HOUSE 🌲', 'yellow', dur=1.5), note(62.5, 'HE ASKED IT 🎙️', 'yellow', dur=1.3)],
    stickers=[emo(68.2, '💀', BR)],
    fxs=[],
    teaser=[46.8, 49.6], music=('mystery/spy_glass.mp3', 0.06, 0),
    sfx=[S(47.4, 'dun_dun_dunnn', 0.3), S(58.6, 'audience_laughing', 0.3)],
    rep={52.9: '', 56.1: '', 59.8: ''},
    context="Speed saw someone in a mask outside the *HAUNTED HOUSE*", zoom=1.2)
save(P)
