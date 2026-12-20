# Vozes dos Reels — aprovadas pelo Dyego em 19/12/2026
Clonador grátis Chatterbox (licença MIT, uso comercial liberado). As referências são vozes sintéticas, sem dono.

| Voz | Arquivo de referência | Exemplo |
|---|---|---|
| Voz 1 — masculina (Alex) | voz1_alex_referencia.wav | voz1_alex_exemplo.mp3 |
| Voz 2 — feminina (Dora)  | voz2_feminina_referencia.wav | voz2_feminina_exemplo.mp3 |
| Voz 3 — masculina (Jeff) | voz3_masculina_referencia.wav | voz3_masculina_exemplo.mp3 |

REGRA: alternar entre as 3 vozes, um Reel cada (1 → 2 → 3 → 1...), nos Reels com voz do AutoZap e do Sistema.
`voz_clone.py` tem `proxima_voz()` que escolhe a voz pelo dia (rodízio automático). Anote no posts/historico.md qual voz foi usada.

Gerar: HF_HUB_DISABLE_XET=1 python3 voz_clone.py "texto" vozes/voz1_alex_referencia.wav saida.wav
(~50 s de processamento para cada 5 s de fala, na nuvem, sem placa de vídeo)
Regra: só clonar voz sintética, a do próprio Dyego ou de quem autorizar. Nunca voz de famoso ou tirada da internet.
