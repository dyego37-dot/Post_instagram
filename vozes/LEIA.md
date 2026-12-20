# Vozes dos Reels (clonador grátis Chatterbox, uso comercial liberado — licença MIT)

- **voz1_alex_referencia.wav** — VOZ 1, aprovada pelo Dyego em 19/12/2026 ("muito boa, pode guardar").
  Base: voz pm_alex do Kokoro (sintética, sem dono). O Chatterbox lê o texto com essa voz.

Como gerar (na nuvem, sem placa de vídeo; ~50 s para cada 5 s de fala):
    pip install --break-system-packages chatterbox-tts
    HF_HUB_DISABLE_XET=1 python3 voz_clone.py "texto" vozes/voz1_alex_referencia.wav saida.wav
Regra: só clonar voz sintética, a do próprio Dyego ou de quem autorizar. Nunca voz de famoso ou tirada da internet.
