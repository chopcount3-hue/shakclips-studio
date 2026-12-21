import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 21 Dec 08:12 UTC run. Trending: AMP 7 DAYS OF CHRISTMAS DAY 3 = 'CHRISTMAS COOK OFF' (Kai 2964358650, Agent00
# 2964354154 'AMP HOLIDAY COOKING COMPETITION + ME, DAVIS & DUKE VS. KAI, CHRIS FANUM'), VODs ended ~01:20 UTC.
# Team KFC (Kai, Fanum, Chris) won although the judges saw their super-glued gingerbread house.
# Chat panels blurred in the source clips: Kai x1640-1920 y0-340, Agent00 x1450-1920 y0-400 (blurw.sh).

# YT 11:00 ET - kaicenat_m13 (Kai's VOD @4:01:45): judge: 'the super glue shit' ... 'all the shit was dirt ... it was
# bad' ... 'the food was bad' -> 'we all huddled ... tough decision ... the winner of this year's Christmas cook-off goes
# to...' -> KFC hug + cheering. Slur at 6.3 left out (gap 5.6-11.6).
R_GLUE = [[3.8, 5.6], [11.6, 15.2], [29.1, 31.0], [33.8, 46.7], [50.0, 56.0]]
REP_GLUE = {5.0: 'stuff.', 12.4: 'stuff'}
P['kai_glue_win'] = short('kaicenat_m13', "Kai Cenat's Super Glue Gingerbread House Won on AMP Day 3 😳 #kaicenat #amp #shorts",
    '', R_GLUE,
    notes=[note(4.2, 'SUPER GLUE 🧴', 'yellow', dur=1.3), note(44.0, 'THE WINNER IS...', 'red', dur=1.6)],
    stickers=[emo(53.5, '😳', BR)],
    fxs=[],
    teaser=[51.0, 54.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(51.5, 'tadaa')],
    rep=REP_GLUE,
    context="Kai Cenat's team got caught with *SUPER GLUE*", zoom=1.2)

# YT 15:00 ET - kaicenat_m07 (Kai's VOD @2:44:20, 'House down' clip): 'look at my roof again' -> takes the gingerbread
# house out of the freezer -> it breaks apart ('oh my...') -> 'why would you tell me to put it in the freezer?' 'I actually
# said not to, I said if you pick it up it's gonna break'.
R_FREEZE = [[1.9, 4.2], [32.7, 39.5], [49.5, 57.0], [61.5, 64.0], [67.3, 74.8]]
REP_FREEZE = {3.4: '', 51.9: '', 55.5: '', 68.7: ''}
P['kai_freezer'] = short('kaicenat_m07', "Kai Cenat's AMP Day 3 Gingerbread House Fell Apart 😬 #kaicenat #amp #shorts",
    '', R_FREEZE,
    notes=[note(33.5, 'FROM THE FREEZER 🧊', 'yellow', dur=1.4), note(50.2, 'UH OH', 'red', dur=1.2)],
    stickers=[emo(72.5, '😬', BR)],
    fxs=[zoomto(69.5, 0.5, 0.42, z=1.3, dur=2.4)],
    teaser=[67.3, 70.2], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(51.0, 'oh_no')],
    rep=REP_FREEZE,
    context="Kai Cenat's gingerbread house vs the *FREEZER*", zoom=1.2)

# YT 18:00 ET - agent00_m11 (Agent00's VOD @3:48:10, judging): 'who was in charge of the cookie?' 'Agent.' 'It's nice.
# I'm not gonna lie, you amaze me ... of how inconsistent this is ... I didn't think it was gonna be this good ...
# because if I did, I would've threw it away.' 'Oh!' ... 'Okay! I think it's good.' ('Agent.' re-transcribed, 29.2)
R_JUDGE = [[22.3, 28.0], [29.0, 33.0], [39.5, 42.6], [47.0, 50.4], [55.0, 58.2], [67.8, 69.5]]
P['agent_judge'] = short('agent00_m11', "Agent00's Cookie Judge Said He'd Have Thrown It Away 😂 #agent00 #amp #shorts",
    '', R_JUDGE,
    notes=[note(29.4, 'AGENT00 🍪', 'yellow', dur=1.3), note(40.0, 'INCONSISTENT 😭', 'red', dur=1.3)],
    stickers=[],
    fxs=[zoomto(56.0, 0.55, 0.4, z=1.3, dur=2.2)],
    teaser=[55.0, 57.4], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(57.2, 'ba_dum_tss')],
    context="The judge's *REVIEW* of Agent00's cookie", zoom=1.2)

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_glue_win'] = plain('kaicenat_m13', "Kai Cenat's Team Used Super Glue and Still Won the Cook-Off 😳",
    [[3.8, 5.6], [11.6, 15.2], [29.1, 31.0], [33.8, 46.7], [50.0, 58.0]], rep=REP_GLUE, zoom=1.2)
P['fb_freezer'] = plain('kaicenat_m07', "Kai Cenat Put His Gingerbread House in the Freezer 😬",
    [[1.9, 4.2], [32.7, 39.5], [49.5, 57.0], [61.5, 64.0], [67.3, 74.8]], rep=REP_FREEZE, zoom=1.2)
P['fb_judge'] = plain('agent00_m11', "The Judge Said Agent00's Cookie 'Amazed' Him... Kind Of 🤯",
    [[22.3, 33.0], [39.5, 42.6], [47.0, 58.2], [67.8, 70.5]], zoom=1.2)
# kaicenat_m08 (Kai's VOD @2:56:10): house broken -> 'do we have actual glue here? ... we got super glue here ... can we
# get that, please?' 'They won't know. They won't know.' Slurs at 67-71 left out.
P['fb_super_glue'] = plain('kaicenat_m08', "Kai Cenat Asked for Super Glue: 'They Won't Know' 👀",
    [[43.3, 47.0], [76.5, 89.6]], rep={82.3: ''}, zoom=1.2)
# kaicenat_m14 (Kai's VOD @4:05:00, after the win): a loser: 'I know y'all put something in the game ... Chris had
# some...' -> 'I put brown sugar in the hot chocolate' -> 'KFC!' x6 -> fireworks.
P['fb_kfc'] = plain('kaicenat_m14', "Kai Cenat's Team Chanted 'KFC' After Winning the Cook-Off 🔥",
    [[0.0, 8.3], [11.4, 24.0], [58.0, 72.0]], rep={3.5: 'stuff', 5.7: '', 7.6: ''}, zoom=1.2)
# kaicenat_m06 (Kai's VOD @2:11:15, driving to the AMP house): Kai meets a neighbor at his car window: 'I don't think
# I've ever met you ... we having a cook-off right now' 'What time should I be up there?' ... 'Bring my daughter.'
# Slur at 13.4 left out.
P['fb_neighbor'] = plain('kaicenat_m06', "Kai Cenat Invited His Neighbor to AMP's Cook-Off 🎄",
    [[19.1, 48.0], [53.5, 58.5]], zoom=1.0)
# agent00_m14 (Agent00's VOD @4:06:45, after the loss): 'it don't matter how bad the other team is, it's like every time
# ... I would never do another cooking thing again ... this was glued, inedible, they smashed our stuff, it tasted bad,
# they had no hot chocolate in there, it was just foam, they still won.'
P['fb_rant'] = plain('agent00_m14', "AMP Lost the Cook-Off to a Super Glued Gingerbread House 😤",
    [[52.1, 66.2], [71.2, 84.2]], rep={74.7: 'stuff', 75.7: 'thing', 78.8: 'stuff,'}, zoom=1.2)
# agent00_m08 (Agent00's VOD @2:51:50, baking): chat says add milk -> 'I need a chef I could rely on' -> he asks his AI
# assistant on speaker: 'my chat is telling me to add milk ... is that a good idea?' -> 'stick to the recipe'.
P['fb_ask_ai'] = plain('agent00_m08', "Agent00 Asked an AI if His Chat Was Trolling His Cookies 😂",
    [[11.4, 19.0], [27.6, 38.5], [46.5, 71.5]], rep={35.0: ''}, zoom=1.2)
# agent00_m02 (Agent00's VOD @0:22:00): Kai Cenat trims Agent00's mustache with clippers: 'Kai, my chop!' ... 'I know
# where my mustache starts and stops' ... 'don't make eye contact with your barber'. (Duplicated ASR words 40.6-43.3 cut.)
P['fb_mustache'] = plain('agent00_m02', "Kai Cenat Trimmed Agent00's Mustache Live 😬",
    [[0.2, 10.0], [20.4, 28.5], [30.1, 40.4], [44.0, 49.0], [51.2, 61.0]], zoom=1.2)
# agent00_m07 (Agent00's VOD @2:46:25, baking): 'Please, somebody help ... I'm a grown man' -> 'how do I poke a hole in
# this?' 'Usually with scissors.' 'do we have a thumbtack?' 'I don't know if there's a knife in this house' 'It's right here.'
P['fb_help'] = plain('agent00_m07', "Agent00 Begged Chat for Help in the Kitchen 😭",
    [[0.5, 4.6], [8.1, 11.0], [19.1, 37.0], [41.9, 50.5]], zoom=1.2)
save(P)
