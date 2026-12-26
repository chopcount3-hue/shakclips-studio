import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
ff = '/home/claude/untrusted/ffmpeg/ffmpeg-master-latest-linux64-gpl/bin/ffmpeg'
raw = subprocess.run([ff,'-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
x = np.frombuffer(raw, np.float32)
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs,_ = m.transcribe(x, word_timestamps=True, vad_filter=False)
print(' '.join(f"{w.start+a:.1f}:{w.word.strip()}" for s in segs for w in s.words))
