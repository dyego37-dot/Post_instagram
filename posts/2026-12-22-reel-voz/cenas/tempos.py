import wave, numpy as np, json, sys
from faster_whisper import WhisperModel
path = sys.argv[1]
w = wave.open(path, 'rb'); sr = w.getframerate(); n = w.getnframes()
audio = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(audio, language='pt', word_timestamps=True)
words = []
for s in segs:
    for x in s.words:
        words.append((x.word.strip(), round(x.start, 2), round(x.end, 2)))
print(json.dumps(words, ensure_ascii=False))
