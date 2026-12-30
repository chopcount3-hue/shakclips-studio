import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
ff = '/home/claude/untrusted/ffmpeg/ffmpeg-master-latest-linux64-gpl/bin/ffmpeg'
m = WhisperModel('small.en', device='cpu', compute_type='int8')
TX = '/home/claude/gtaday/tx/'
for spec in sys.argv[1:]:
    name, a, b = spec.split(':'); a, b = float(a), float(b)
    src = f'/home/claude/gtaday/clips/{name}.mp4'
    raw = subprocess.run([ff,'-v','error','-ss',str(a),'-t',str(b-a),'-i',src,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    segs,_ = m.transcribe(x, word_timestamps=True, vad_filter=False)
    new = [dict(w=w.word.strip(), s=round(w.start+a,2), e=round(w.end+a,2)) for s in segs for w in s.words]
    p = TX + name + '.json'; d = json.load(open(p))
    ws = d['segments'][0]['words']
    ws = [w for w in ws if not (a <= w['s'] < b)] + new
    ws.sort(key=lambda w: w['s']); d['segments'][0]['words'] = ws
    json.dump(d, open(p, 'w'))
    print(name, len(new), 'words spliced')
