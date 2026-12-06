# Voz padrão dos Reels — "Voz 5: Alex vendedor animado"

Escolhida pelo Dyego em 06/12/2026. Usar em TODO Reel/vídeo narrado (AutoZap e demais), salvo pedido diferente.

## Licença (pode usar em propaganda)
- Voz de referência `voz_alex_referencia.wav`: gerada com o Kokoro (voz pm_alex), licença Apache 2.0 — uso comercial liberado, voz sintética (não é de pessoa real).
- Geração: Chatterbox Multilingual (Resemble AI), licença MIT — uso comercial liberado.
- NÃO usar clonagem de vozes do ElevenLabs (ex.: Davi Menegon) nem o modelo F5-TTS-pt-br (licença não comercial).

## Ajustes da voz 5
`exaggeration=0.95`, `cfg_weight=0.3`, `temperature=0.8`, `language_id="pt"`, referência `voz_alex_referencia.wav`.
Gerar 2 tomadas por frase (sementes 2 e 3) e ficar com a que o Whisper transcreve certo.
Escrever números por extenso ("sete dias", "vinte e quatro horas") e site como "autozapatendimento ponto com ponto bê erre".

## Como montar na nuvem (sessão nova)
```
uv venv -p /usr/bin/python3.11 ~/cbenv
VIRTUAL_ENV=~/cbenv uv pip install chatterbox-tts "setuptools<81"
mkdir -p ~/cbm && cd ~/cbm
for f in ve.pt t3_mtl23ls_v2.safetensors s3gen.pt grapheme_mtl_merged_expanded_v1.json conds.pt Cangjie5_TC.json; do
  curl -sL -o $f https://huggingface.co/ResembleAI/chatterbox/resolve/main/$f; done
```
(o download pelo huggingface_hub falha no proxy; usar curl como acima.)

Uso: `~/cbenv/bin/python gerar_voz.py tarefas.json` — tarefas = lista de
`{"out": "...wav", "text": "...", "ref": ".../voz_alex_referencia.wav", "exag": 0.95, "cfg": 0.3, "seed": 2}`.
Leva ~1 min por frase em 2 núcleos.
