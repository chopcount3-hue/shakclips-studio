import json, os, sys
WORK = os.environ.get('WORK', '/home/claude/gtaday') + '/'; CL = '/home/claude/studio/clipper'
sys.path.insert(0, CL + '/daily'); from lib import words, own
REP = {'fn_m13': {}}
def tx(f):
    p = WORK + 'tx/' + f + '.fixed_long.json'; r = REP.get(f, {})
    out = [dict(w, p=1.0, w=r.get(round(w['s'], 1), w['w'])) for w in words(f) if r.get(round(w['s'], 1), w['w']) != '']
    json.dump({'words': out}, open(p, 'w')); return p
NAMES = ['fn_m10', 'fn_m02', 'fn_m01', 'fn_m11', 'fn_m08', 'fn_m13', 'fn_m07']
clips = {n: WORK + 'clips/' + n + '_bl.mp4' for n in NAMES}
K = [0.0, 0.0, 1.0, 1.0]      # whole picture: Speed's cam sits bottom-left in the Fortnite layout
S = lambda f, a, b, crop=K: {'clip': f, 'a': a, 'b': b, 'crop': crop}
def M(f, a, b, label='ISHOWSPEED', crop=K, fx=(), **kw): return {'moment': [f, a, b], 'tx': tx(f), 'audio': 1.25, 'label': label, 'crop': crop, 'fx': [[n, round(t - a, 2)] for n, t in fx], **kw}
def st(t, c='yellow', s='ting'): return {'text': t, 'at': 0.1, 'dur': 1.7, 'color': c, 'sfx': s}
items = [
 {'line': 'h0', 'shots': [S('fn_m07', 76.0, 79.5), S('fn_m13', 47.0, 49.0)], 'stamp': {'text': 'ISHOWSPEED · HIS OWN FORTNITE SKIN', 'at': 0.2, 'dur': 2.2, 'color': 'purple', 'sfx': 'camera_shutter'}},
 {'line': 'a1', 'shots': [S('fn_m10', 24.0, 26.0)], 'stamp': st('#7 · THE TEAMMATE REBOOT')},
 M('fn_m10', 0.0, 34.0, replay=[23.6, 27.0], fx=[['shake', 24.0]]),
 {'line': 'a2', 'shots': [S('fn_m02', 53.0, 55.0)], 'stamp': st('#6 · "HE MIGHT GET BLOCKED"', s='whoosh_transition')},
 M('fn_m02', 46.4, 61.8, replay=[52.2, 55.2], fx=[['shake', 52.4]]),
 {'line': 'a3', 'shots': [S('fn_m01', 51.0, 53.0)], 'stamp': st('#5 · THE FAN ART RATINGS', s='whoosh_transition')},
 M('fn_m01', 50.2, 60.5, replay=[50.2, 53.2], fx=[['flash', 51.1]]),
 M('fn_m01', 60.5, 80.5, replay=[67.4, 71.0]),
 {'line': 'a4', 'shots': [S('fn_m11', 9.0, 11.0)], 'stamp': st('#4 · "YOU GOT THAT IN REAL LIFE?"', s='whoosh_transition')},
 M('fn_m11', 1.0, 16.8, replay=[11.3, 15.1], fx=[['flash', 14.2]]),
 M('fn_m11', 21.4, 30.6, replay=[23.4, 26.7]),
 {'line': 'a5', 'shots': [S('fn_m08', 13.0, 15.0)], 'stamp': st('#3 · 5, 4, 3... BUY IT, CHAT', 'red', 'drum_roll')},
 M('fn_m08', 10.6, 23.0, replay=[19.1, 22.9]),
 M('fn_m08', 29.0, 70.0, replay=[34.8, 38.0], fx=[['flash', 35.2], ['shake', 36.8]]),
 {'line': 'a6', 'shots': [S('fn_m13', 42.0, 44.0)], 'stamp': st('#2 · THE FIRST GAME IN HIS SKIN', 'red', 'drum_roll')},
 M('fn_m13', 15.0, 52.0, replay=[39.3, 43.4], fx=[['shake', 32.0], ['flash', 39.5]]),
 {'line': 'a7', 'shots': [S('fn_m07', 69.0, 71.0)], 'stamp': st('#1 · CHECKOUT TIME', 'red', 'drum_roll')},
 M('fn_m07', 9.1, 35.0, replay=[14.4, 17.1], fx=[['flash', 14.5]]),
 M('fn_m07', 60.2, 85.0, replay=[75.8, 80.4], fx=[['shake', 76.2], ['flash', 79.1]]),
 {'line': 'z0', 'shots': [S('fn_m13', 47.0, 49.0), S('fn_m08', 35.0, 37.0)], 'hold': 1.0},
]
plan = {'lines': [WORK + 'long/narr/lines.json'], 'clips': clips, 'clipopts': {}, 'info_tint': 'vice',
        'sfx_dirs': [WORK + '/sfx_user_safe', CL + '/sfx/made', CL + '/sfx/drive', CL + '/sfx/cc0'],
        'music': {'file': CL + '/bgm/funny/sneaky_snitch.mp3', 'full_lufs': -23, 'duck_db': 13}, 'sections': [{'items': items}]}
json.dump(plan, open(WORK + 'long/plan.json', 'w'), indent=1); print('plan ->', WORK + 'long/plan.json')
