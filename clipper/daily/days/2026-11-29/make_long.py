import json, os, sys
WORK = os.environ.get('WORK', '/home/claude/gtaday') + '/'; CL = '/home/claude/studio/clipper'
sys.path.insert(0, CL + '/daily'); from lib import words, own
REP = {'ishowspeed_m04': {28.3: 'insured.', 29.3: 'insured', 30.3: 'insured'}}
def tx(f):
    p = WORK + 'tx/' + f + '.fixed_long.json'; r = REP.get(f, {})
    out = [dict(w, p=1.0, w=r.get(round(w['s'], 1), w['w'])) for w in words(f)]
    json.dump({'words': out}, open(p, 'w')); return p
k = lambda n: 'ishowspeed_m%02d' % n
NAMES = [k(n) for n in (0, 1, 6, 2, 4, 15, 10)]
clips = {n: WORK + 'clips/' + n + '_bl.mp4' for n in NAMES}
G = [0.0, 0.0, 0.885, 0.885]; C = [0.0, 0.0, 1.0, 1.0]       # G hides the chat column + bottom-right timer
S = lambda f, a, b, crop=G: {'clip': f, 'a': a, 'b': b, 'crop': crop}
def M(f, a, b, label='ISHOWSPEED', crop=G, fx=(), **kw): return {'moment': [f, a, b], 'tx': tx(f), 'audio': 1.25, 'label': label, 'crop': crop, 'fx': [[n, round(t - a, 2)] for n, t in fx], **kw}
def st(t, c='yellow', s='ting'): return {'text': t, 'at': 0.1, 'dur': 1.7, 'color': c, 'sfx': s}
items = [
 {'line': 'h0', 'shots': [S(k(10), 58.6, 61.2), S(k(4), 4.6, 5.6)], 'stamp': {'text': 'SPEED · 52 HOURS · THE LAST DAY', 'at': 0.2, 'dur': 2.2, 'color': 'purple', 'sfx': 'camera_shutter'}},
 {'line': 'a0', 'shots': [S(k(0), 40.0, 42.0)], 'stamp': st('#7 · THE STRATEGY')},
 M(k(0), 0.0, 16.0, replay=[11.0, 14.0]),
 M(k(0), 39.8, 49.0, replay=[44.0, 47.0]),
 {'line': 'a1', 'shots': [S(k(1), 36.0, 38.0)], 'stamp': st('#6 · LIFE OR DEATH')},
 M(k(1), 0.0, 11.8, replay=[7.2, 10.0], fx=[['shake', 7.3]]),
 M(k(1), 39.8, 46.5, replay=[45.0, 46.5]),
 {'line': 'a2', 'shots': [S(k(6), 0.0, 2.0)], 'stamp': st('#5 · ONE SHOT ONLY', s='whoosh_transition')},
 M(k(6), 2.4, 40.0, replay=[33.3, 36.6], fx=[['flash', 34.0]]),
 {'line': 'a4', 'shots': [S(k(2), 38.0, 40.0)], 'stamp': st('#4 · 50 HOURS AWAKE', s='whoosh_transition')},
 M(k(2), 44.0, 66.5, replay=[62.5, 66.0], fx=[['flash', 64.5]]),
 M(k(2), 66.5, 90.5, replay=[86.5, 90.0]),
 {'line': 'a5', 'shots': [S(k(4), 1.0, 3.0)], 'stamp': st('#3 · THE BATHROOM BREAK', 'red', 'drum_roll')},
 M(k(4), 3.6, 7.2, replay=[4.6, 6.2], fx=[['shake', 5.0], ['flash', 4.9]]),
 M(k(4), 22.0, 50.3, replay=[47.0, 50.2], fx=[['shake', 48.4]]),
 M(k(4), 72.0, 82.0, replay=[76.0, 77.6]),
 {'line': 'a6', 'shots': [S(k(15), 4.0, 6.0, C)], 'stamp': st('#2 · AFTER 52 HOURS...', 'red', 'drum_roll')},
 M(k(15), 0.0, 49.5, crop=C, replay=[11.0, 14.5], fx=[['flash', 12.0]]),
 {'line': 'a7', 'shots': [S(k(10), 2.0, 4.0)], 'stamp': st('#1 · THE BAD ENDING', 'red', 'drum_roll')},
 M(k(10), 0.0, 46.6, replay=[21.6, 23.3], fx=[['shake', 22.0]]),
 M(k(10), 54.3, 67.9, replay=[58.7, 61.4], fx=[['flash', 60.8], ['shake', 61.0]]),
 {'line': 'z0', 'shots': [S(k(4), 47.0, 48.5), S(k(10), 58.7, 60.5)], 'hold': 1.0},
]
plan = {'lines': [WORK + 'long/narr/lines.json'], 'clips': clips, 'clipopts': {}, 'info_tint': 'vice',
        'sfx_dirs': [WORK + '/sfx_user_safe', CL + '/sfx/made', CL + '/sfx/drive', CL + '/sfx/cc0'],
        'music': {'file': CL + '/bgm/funny/quirky_dog.mp3', 'full_lufs': -23, 'duck_db': 13}, 'sections': [{'items': items}]}
json.dump(plan, open(WORK + 'long/plan.json', 'w'), indent=1); print('plan ->', WORK + 'long/plan.json')
