#!/usr/bin/env python3
"""Picture/sound sync test for the Shorts pipeline (avsync.align_av + edit.py), about 2 minutes. Run it after any change
to pull.py, avsync.py, edit.py or render.py.
Builds a Twitch-like clip (picture starts 1 s after the sound) with a white flash and a 1 kHz beep together every second,
aligns it like pull.py does, renders a 5-cut fit-style Short with a teaser, zooms, a shake and a cut inside the old gap,
then finds every flash and beep in the result. PASS = every flash/beep pair within 50 ms (a frame is 33 ms).
History: 1 Dec 2026 the owner heard 'voice lag'; this test measured 117 ms late after 5 cuts (stream-copy joins) and
350 ms late after a cut in the first second (unaligned clip). Both fixed the same day.
usage: python3 clipper/daily/av_sync_test.py"""
import json, os, shutil, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W = tempfile.mkdtemp(prefix='avsync_')
os.environ['WORK'] = W; sys.path.insert(0, HERE)
for d in ('clips', 'tx', 'plans'): os.makedirs(f'{W}/{d}')
sh = lambda *a: subprocess.run(list(a), check=True, capture_output=True)
sh('ffmpeg', '-y', '-f', 'lavfi', '-i', "color=c=0x303840:s=1920x1080:r=60:d=40,drawbox=x=0:y=0:w=1920:h=1080:color=white:t=fill:enable='lt(mod(t,1),0.034)'",
   '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '30', '-pix_fmt', 'yuv420p', f'{W}/v.mp4')
sh('ffmpeg', '-y', '-f', 'lavfi', '-i', "aevalsrc=exprs='0.6*sin(2*PI*1000*t)*lt(mod(t,1),0.03)|0.6*sin(2*PI*1000*t)*lt(mod(t,1),0.03)':s=48000:d=41", f'{W}/a.wav')
clip = f'{W}/clips/sync_m01.mp4'
sh('ffmpeg', '-y', '-itsoffset', '1', '-i', f'{W}/v.mp4', '-i', f'{W}/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', clip)
from avsync import align_av
align_av(clip)
json.dump({'segments': [{'words': []}]}, open(f'{W}/tx/sync_m01.json', 'w'))
from lib import short, save, zoomto, fx
p = short('sync_m01', 'Sync test #shorts', 'SYNC', [[0.3, 3.5], [9.5, 13.5], [16.5, 20.5], [23.5, 27.5], [30.5, 34.5]], notes=[], stickers=[],
          fxs=[zoomto(3.0, 0.5, 0.5, z=2.0, dur=1.6), zoomto(17.0, 0.4, 0.4, z=2.4, dur=2.0), fx(25.0, 'shake')], context='SYNC *TEST*', teaser=[19.5, 20.5])
p.pop('cut_sfx', None); save({'sync': p})
subprocess.run([sys.executable, os.path.join(os.path.dirname(HERE), 'edit.py'), f'{W}/plans/plan_sync.json', f'{W}/out'], check=True, capture_output=True)
out = [f for f in os.listdir(f'{W}/out') if f.endswith('.mp4')][0]; f = f'{W}/out/{out}'
lum = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'fps=30,crop=iw*0.5:ih*0.2:iw*0.25:ih*0.5,scale=16:16,format=gray', '-f', 'rawvideo', '-'],
                                   capture_output=True).stdout, np.uint8).reshape(-1, 256).mean(1)
thr = (lum.max() + np.median(lum)) / 2
flashes = [i / 30 for i in range(1, len(lum)) if lum[i] > thr and lum[i - 1] <= thr]
aud = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
win = 240; n = len(aud) // win; t = np.arange(win) / 48000; blk = aud[:n * win].reshape(n, win)
e = np.hypot(blk @ np.sin(2 * np.pi * 1000 * t), blk @ np.cos(2 * np.pi * 1000 * t)); ath = e.max() / 3
beeps = [i * win / 48000 for i in range(1, n) if e[i] > ath and e[i - 1] <= ath]
offs = [min(beeps, key=lambda b: abs(b - x)) - x for x in flashes[2:]]   # skip the teaser's white transition
worst = max(abs(o) for o in offs) * 1000
print(f'{len(offs)} flash/beep pairs, worst {worst:.0f} ms (voice {"late" if max(offs, key=abs) > 0 else "early"}) -> {"PASS" if worst <= 50 else "FAIL"}')
shutil.rmtree(W)
sys.exit(0 if worst <= 50 else 1)
