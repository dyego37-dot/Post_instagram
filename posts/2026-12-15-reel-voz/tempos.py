import sys, wave, json, numpy as np
from faster_whisper import WhisperModel
path = sys.argv[1]
w = wave.open(path); sr = w.getframerate(); n = w.getnframes()
audio = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel("base", device="cpu", compute_type="int8")
segs, _ = m.transcribe(audio, language="pt", word_timestamps=True)
words = []
for s in segs:
    for wd in s.words:
        words.append({"w": wd.word.strip(), "s": round(wd.start, 2), "e": round(wd.end, 2)})
print(json.dumps(words, ensure_ascii=False))
