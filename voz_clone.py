# Gera fala em português com voz clonada (Chatterbox). Uso: HF_HUB_DISABLE_XET=1 python3 voz_clone.py "texto" referencia.wav saida.wav
import sys, os
os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
_m = None
def falar(texto, referencia, saida):
    global _m
    if _m is None:
        _m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    w = _m.generate(texto, language_id='pt', audio_prompt_path=referencia)
    ta.save(saida, w, _m.sr)
if __name__ == '__main__':
    falar(sys.argv[1], sys.argv[2], sys.argv[3])
