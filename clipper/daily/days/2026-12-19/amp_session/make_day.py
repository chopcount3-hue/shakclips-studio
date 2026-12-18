import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 18/19 Dec. AMP 7 DAYS OF CHRISTMAS day 1 (Kai 2962301983 live, 'BUILDING A TREEHOUSE WITH AMP AGAIN DAY 1/7').
# kai_1840 (VOD @0:30:40): Kai: 'I'll gift you 50 subs if you jump in that water' -> Davis: 'I'll do it' -> runs and jumps in
# the pool with his stream mic on -> 'your mic!' -> 'we have to give Davis now ... look at the mic'. Span 0-40 re-transcribed.
P['kai_pool'] = short('kai_1840', "Kai Cenat Watched Davis Jump in the Pool on AMP Day 1 😳 #kaicenat #amp #shorts",
    '', [[4.3, 14.2], [16.6, 22.4], [24.0, 27.7], [44.9, 50.2]],
    notes=[note(5.6, '50 GIFTED SUBS 🎁', 'yellow', dur=1.5), note(45.6, 'THE MIC 🎤', 'red', dur=1.4)],
    stickers=[emo(20.4, '😳', BR)],
    fxs=[], teaser=[19.0, 22.4], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(20.0, 'what', 0.3)],
    rep={5.1: 'GIFT', 5.5: '50 SUBS', 22.1: 'MIC!', 27.4: 'MIC!'},
    context="Kai Cenat offered Davis *50 SUBS* to jump", zoom=1.2)
# agent00_m11 (Agent00 VOD 2962299820 @1:16:40, outside a China Dynasty strip mall): 'can I get a picture?' -> Agent00:
# 'can you say one positive thing about Davis?' -> 'Who is this?' -> Davis runs off across the lot; Agent00 laughs into his
# hands, 'he keeps escaping'. (Agent00 later: 'somebody said he didn't know who he was ... his feelings are hurt'.)
# Slur at 53.8 cut out (ranges stop 53.1 / restart 55.2). Chat panel blurred.
P['davis_ran'] = short('agent00_m11', "'Who Is This?' Davis Ran Off on AMP Day 1 💀 #agent00 #amp #shorts",
    '', [[41.0, 47.3], [47.3, 50.4], [55.2, 61.4]],
    notes=[note(44.0, 'SAY 1 NICE THING 🙏', 'yellow', dur=1.5)],
    stickers=[emo(48.5, '💀', BR)],
    fxs=[], teaser=[55.2, 57.9], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(46.6, 'what', 0.3)], rep={58.2: '', 58.9: '', 59.2: ''},
    context="Agent00 asked: say something nice about *DAVIS*", zoom=1.2)
# kai_2600 (Kai VOD @0:43:20, AMP day 1 patio table, Duke Dennis late): 'Duke, why you late, bro?' -> Agent00 breaks down how
# Duke answers (no on the first try -> 'damn, aight' -> 'you embarrassing me in front of my friends') -> a crew member does
# Duke: 'chill, chill, it was a situation with the airport, they pushed my flight back mad times' -> 'that's good'.
P['agent_duke'] = short('kai_2600', "Agent00 Broke Down Duke Dennis' 3-Step Excuse 😂 #agent00 #kaicenat #dukedennis #shorts",
    '', [[14.5, 29.3], [33.6, 34.4], [38.2, 48.2]],
    notes=[note(15.0, 'STEP 1 🙅', 'yellow', dur=1.3), note(22.5, 'STEP 2 😮‍💨', 'yellow', dur=1.3), note(25.4, 'STEP 3 😤', 'red', dur=1.3)],
    stickers=[emo(47.0, '😂', BR)],
    fxs=[], teaser=[44.0, 48.2], music=('chill/chillin_hard.mp3', 0.05, 0),
    sfx=[S(47.2, 'audience_laughing', 0.25)],
    context="Agent00 knows what Duke says when he's *LATE*", zoom=1.2)
# kai_4275 (Kai VOD @1:11:15, AMP day 1 at a lumber store): a young man asks the crew to huddle and prays over them ('bless
# this young group of fellows ... protect them from all evil') -> 'Amen' -> 'God bless you guys. Thank you. I love you.'
P['kai_pray'] = short('kai_4275', "Kai Cenat Let a Stranger Pray Over AMP on Day 1 🙏 #kaicenat #amp #shorts",
    '', [[6.0, 9.6], [11.0, 19.8], [29.9, 38.6], [48.2, 51.0]],
    notes=[note(6.4, 'HUDDLE UP 🎄', 'yellow', dur=1.4)],
    stickers=[emo(37.0, '🙏', BR)],
    fxs=[], teaser=[34.5, 38.6], music=('chill/wallpaper.mp3', 0.05, 0),
    sfx=[], context="Kai Cenat & AMP huddled with a *STRANGER*", zoom=1.2)
# ag_4695 (Agent00 VOD @1:18:15, after davis_ran): Agent00 + a crew member ride in a truck bed across the lot looking for
# Davis: 'we're looking for Davis ... Davis, we love you ... you're wanted' -> 'No Davis, no peace'. First 14 s skipped
# (strangers' truck cab with a young passenger).
P['davis_peace'] = short('ag_4695', "AMP Lost Davis and Went Looking on Day 1 👀 #agent00 #amp #shorts",
    '', [[45.4, 56.2], [64.0, 68.4], [70.8, 76.7]],
    notes=[note(46.0, 'MISSING: DAVIS 🔎', 'yellow', dur=1.5)],
    stickers=[emo(55.0, '👀', BR)],
    fxs=[], teaser=[73.4, 76.7], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[], rep={74.0: 'DAVIS,', 75.6: 'DAVIS,'},
    context="Agent00 & the crew went looking for *DAVIS*", zoom=1.2)
save(P)
