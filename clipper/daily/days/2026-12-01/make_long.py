import json, os, sys
WORK = os.environ.get('WORK', '/home/claude/gtaday') + '/'; CL = '/home/claude/studio/clipper'
sys.path.insert(0, CL + '/daily'); from lib import words, own
REP = {}
def tx(f):
    p = WORK + 'tx/' + f + '.fixed_long.json'; r = REP.get(f, {})
    out = [dict(w, p=1.0, w=r.get(round(w['s'], 1), w['w'])) for w in words(f) if r.get(round(w['s'], 1), w['w']) != '']
    json.dump({'words': out}, open(p, 'w')); return p
k = lambda n: 'kaicenat_m%02d' % n
NAMES = [k(n) for n in (1, 9, 6, 8, 2, 15, 14)]
clips = {n: WORK + 'clips/' + n + '_bl.mp4' for n in NAMES}
K = [0.0, 0.06, 0.755, 0.755]      # hides the chat column, follower counter and the Twitch/YouTube viewer pill area
S = lambda f, a, b, crop=K: {'clip': f, 'a': a, 'b': b, 'crop': crop}
def M(f, a, b, label='KAI CENAT', crop=K, fx=(), **kw): return {'moment': [f, a, b], 'tx': tx(f), 'audio': 1.25, 'label': label, 'crop': crop, 'fx': [[n, round(t - a, 2)] for n, t in fx], **kw}
def st(t, c='yellow', s='ting'): return {'text': t, 'at': 0.1, 'dur': 1.7, 'color': c, 'sfx': s}
items = [
 {'line': 'h0', 'shots': [S(k(14), 49.0, 52.6), S(k(15), 70.0, 71.5)], 'stamp': {'text': 'KAI CENAT · $20,000 IRON MAN SUIT', 'at': 0.2, 'dur': 2.2, 'color': 'purple', 'sfx': 'camera_shutter'}},
 {'line': 'a0', 'shots': [S(k(1), 30.0, 32.0)], 'stamp': st('#7 · THE DELIVERY')},
 M(k(1), 0.0, 16.0, replay=[14.0, 16.0]),
 M(k(1), 64.5, 77.5, replay=[66.5, 69.6], fx=[['flash', 66.7]]),
 {'line': 'a1', 'shots': [S(k(9), 8.0, 10.0)], 'stamp': st('#6 · CHRISTMAS PLANS', s='whoosh_transition')},
 M(k(9), 6.0, 46.0, replay=[38.3, 42.0], fx=[['shake', 38.4]]),
 {'line': 'a2', 'shots': [S(k(6), 36.0, 38.0)], 'stamp': st('#5 · THE FIRST FITTING', s='whoosh_transition')},
 M(k(6), 0.0, 32.0, replay=[24.0, 27.5]),
 M(k(6), 56.0, 90.0, replay=[69.0, 73.0], fx=[['shake', 69.2]]),
 {'line': 'a3', 'shots': [S(k(8), 20.0, 22.0)], 'stamp': st('#4 · CAN HE LIFT IT?', s='whoosh_transition')},
 M(k(8), 24.5, 50.0, replay=[41.9, 45.0], fx=[['flash', 47.3]]),
 M(k(8), 67.5, 89.0, replay=[84.5, 88.6], fx=[['shake', 86.1]]),
 {'line': 'a4', 'shots': [S(k(2), 20.0, 22.0)], 'stamp': st('#3 · RAKAI CALLS', 'red', 'drum_roll')},
 M(k(2), 33.0, 63.9, replay=[58.4, 63.0], fx=[['shake', 58.6]]),
 {'line': 'a5', 'shots': [S(k(15), 10.0, 12.0)], 'stamp': st('#2 · LIGHTS OFF', 'red', 'drum_roll')},
 M(k(15), 40.0, 90.0, replay=[70.0, 73.5], fx=[['flash', 47.5]]),
 {'line': 'a6', 'shots': [S(k(14), 8.0, 10.0)], 'stamp': st('#1 · "OPEN MASK"', 'red', 'drum_roll')},
 M(k(14), 0.0, 90.0, replay=[49.0, 53.5], fx=[['flash', 50.8], ['shake', 63.8]]),
 {'line': 'z0', 'shots': [S(k(14), 63.0, 65.0), S(k(15), 70.0, 71.0)], 'hold': 1.0},
]
plan = {'lines': [WORK + 'long/narr/lines.json'], 'clips': clips, 'clipopts': {}, 'info_tint': 'vice',
        'sfx_dirs': [WORK + '/sfx_user_safe', CL + '/sfx/made', CL + '/sfx/drive', CL + '/sfx/cc0'],
        'music': {'file': CL + '/bgm/funny/fluffing_a_duck.mp3', 'full_lufs': -23, 'duck_db': 13}, 'sections': [{'items': items}]}
json.dump(plan, open(WORK + 'long/plan.json', 'w'), indent=1); print('plan ->', WORK + 'long/plan.json')
