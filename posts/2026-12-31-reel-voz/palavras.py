import wave, numpy as np, json, sys
from faster_whisper import WhisperModel
p = sys.argv[1]
w = wave.open(p); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels()
raw = w.readframes(n); w.close()
a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
if ch > 1: a = a.reshape(-1, ch).mean(axis=1)
if sr != 16000:
    idx = np.linspace(0, len(a)-1, int(len(a)*16000/sr)); a = np.interp(idx, np.arange(len(a)), a).astype(np.float32)
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(a, language='pt', word_timestamps=True)
words = []
for s in segs:
    for x in s.words:
        words.append({'w': x.word.strip(), 's': round(x.start, 2), 'e': round(x.end, 2)})
json.dump(words, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(words)); print(' '.join(f"{x['w']}@{x['s']}" for x in words))
