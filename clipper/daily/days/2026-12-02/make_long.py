import json, os, sys
WORK = os.environ.get('WORK', '/home/claude/gtaday') + '/'; CL = '/home/claude/studio/clipper'
sys.path.insert(0, CL + '/daily'); from lib import words, own
REP = {'spd_m11': {69.2: ''}, 'spd_m19': {65.6: 'thought'}}
def tx(f):
    p = WORK + 'tx/' + f + '.fixed_long.json'; r = REP.get(f, {})
    out = [dict(w, p=1.0, w=r.get(round(w['s'], 1), w['w'])) for w in words(f) if r.get(round(w['s'], 1), w['w']) != '']
    json.dump({'words': out}, open(p, 'w')); return p
NAMES = ['spd_m19', 'ishowspeed_m00', 'ishowspeed_m10', 'spd_m10', 'spd_m11', 'spd_m09']
clips = {n: WORK + 'clips/' + n + '_bl.mp4' for n in NAMES}
K = [0.0, 0.03, 0.87, 0.87]      # hides Speed's chat column (x > 0.88) and the day/time-played counter (bottom right)
S = lambda f, a, b, crop=K: {'clip': f, 'a': a, 'b': b, 'crop': crop}
def M(f, a, b, label='ISHOWSPEED', crop=K, fx=(), **kw): return {'moment': [f, a, b], 'tx': tx(f), 'audio': 1.25, 'label': label, 'crop': crop, 'fx': [[n, round(t - a, 2)] for n, t in fx], **kw}
def st(t, c='yellow', s='ting'): return {'text': t, 'at': 0.1, 'dur': 1.7, 'color': c, 'sfx': s}
items = [
 {'line': 'h0', 'shots': [S('spd_m09', 35.5, 39.5), S('spd_m11', 18.0, 19.5)], 'stamp': {'text': 'ISHOWSPEED · 48 HOURS STRAIGHT', 'at': 0.2, 'dur': 2.2, 'color': 'purple', 'sfx': 'camera_shutter'}},
 {'line': 'a0', 'shots': [S('spd_m19', 33.0, 35.0)], 'stamp': st('#6 · "PEACE OUT, CHAT"')},
 M('spd_m19', 18.5, 40.5, replay=[33.2, 36.0]),
 M('spd_m19', 50.8, 68.5, replay=[59.0, 61.2], fx=[['shake', 59.4]]),
 {'line': 'a1', 'shots': [S('ishowspeed_m00', 59.0, 61.0)], 'stamp': st('#5 · CAN COFFEE GET OLD?', s='whoosh_transition')},
 M('ishowspeed_m00', 8.5, 24.5, replay=[17.8, 20.2]),
 M('ishowspeed_m00', 56.0, 74.0, replay=[69.0, 72.0], fx=[['flash', 71.4]]),
 M('ishowspeed_m00', 78.0, 90.0, replay=[86.4, 89.4]),
 {'line': 'a2', 'shots': [S('ishowspeed_m10', 46.0, 48.0)], 'stamp': st('#4 · IT\'S KICKING IN', s='whoosh_transition')},
 M('ishowspeed_m10', 23.2, 28.0),
 M('ishowspeed_m10', 43.0, 58.5, replay=[54.7, 58.2], fx=[['shake', 57.2]]),
 M('ishowspeed_m10', 67.0, 71.6, fx=[['flash', 67.5]]),
 {'line': 'a3', 'shots': [S('spd_m10', 36.0, 38.0)], 'stamp': st('#3 · THE SECOND IT CAME OUT', 'red', 'drum_roll')},
 M('spd_m10', 29.5, 52.0, replay=[39.7, 42.0], fx=[['flash', 35.9]]),
 M('spd_m10', 55.0, 80.0, replay=[64.4, 67.6], fx=[['shake', 64.6]]),
 {'line': 'a4', 'shots': [S('spd_m11', 22.0, 24.0)], 'stamp': st('#2 · "CHAT, STOP LAUGHING"', 'red', 'drum_roll')},
 M('spd_m11', 15.5, 39.0, replay=[17.0, 21.0], fx=[['flash', 18.4], ['shake', 36.2]]),
 M('spd_m11', 69.4, 84.2, replay=[77.2, 80.2]),
 {'line': 'a5', 'shots': [S('spd_m09', 29.0, 31.0)], 'stamp': st('#1 · THE FIRST BACKFLIP', 'red', 'drum_roll')},
 M('spd_m09', 6.0, 46.0, replay=[35.0, 40.0], fx=[['flash', 37.6], ['shake', 38.3]]),
 M('spd_m09', 55.0, 86.0, replay=[59.0, 62.8], fx=[['shake', 59.2], ['flash', 83.0]]),
 {'line': 'z0', 'shots': [S('spd_m09', 37.0, 39.0), S('spd_m10', 64.4, 66.0)], 'hold': 1.0},
]
plan = {'lines': [WORK + 'long/narr/lines.json'], 'clips': clips, 'clipopts': {}, 'info_tint': 'vice',
        'sfx_dirs': [WORK + '/sfx_user_safe', CL + '/sfx/made', CL + '/sfx/drive', CL + '/sfx/cc0'],
        'music': {'file': CL + '/bgm/funny/sneaky_snitch.mp3', 'full_lufs': -23, 'duck_db': 13}, 'sections': [{'items': items}]}
json.dump(plan, open(WORK + 'long/plan.json', 'w'), indent=1); print('plan ->', WORK + 'long/plan.json')
