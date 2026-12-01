#!/usr/bin/env python3
"""Picture/sound alignment for downloaded clips (used by pull.py; tested by av_sync_test.py)."""
import os, subprocess

def align_av(path):
    """Twitch window downloads start the picture ~1 s after the sound (video start_time 1.0, audio 0.0). ffmpeg's cut
    seeking then lines a cut up with the picture, so a cut inside that gap shifted the sound and threw every later cut
    out of sync (owner, 1 Dec: 'voice lag'; measured 350 ms). Drop the sound-only lead so both start at 0: stream copy,
    the relative timing of picture and sound is kept exactly."""
    st = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,start_time', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout
    t = {k: float(v) for k, v in (l.split(',')[:2] for l in st.split() if l.count(',') >= 1 and l.split(',')[1] not in ('', 'N/A')) if k in ('video', 'audio')}
    if len(t) < 2 or abs(t['video'] - t['audio']) < 0.02: return
    tmp = path + '.align.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{max(t.values()):.3f}", '-i', path, '-map', '0:v:0', '-map', '0:a:0', '-c', 'copy',
                    '-avoid_negative_ts', 'make_zero', tmp], check=True)
    os.replace(tmp, path)
