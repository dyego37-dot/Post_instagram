# Bonequinha do AutoZap (aprovada pelo Dyego em 20/12/2026)
- Atendente desenhada em código (SVG), fone com microfone, cabelo castanho comprido, blazer verde da marca, crachá AutoZap no lado esquerdo do peito (fora do alcance do braço que gesticula).
- Voz: clone feminino (Chatterbox) com referência /vozes/voz2_feminina_referencia.wav (pf_dora), exaggeration 0.6, cfg_weight 0.5
  (frase que precisa sair mais pausada: cfg_weight 0.3). NUNCA mudar o tom por programa (fica robótico). Gerar frase por frase,
  2 tentativas cada, conferir com transcrição (faster-whisper, HF_HUB_DISABLE_XET=1) e escolher a mais feminina.
  "AutoZap" escrito "Auto Zap" na fala. Música bem baixa (volume 0.06).
- Telas atrás dela: WhatsApp, link, agenda (dia, hora, nome, telefone, observação), confirmação, lembrete, CTA "teste grátis 7 dias".
- Legenda palavra por palavra, agrupada por frase (3 palavras), destaques em amarelo.
- FREQUÊNCIA: 1 Reel da bonequinha por semana, mesmo estilo e mesma boneca.
- Base: reel_2026-12-22.html + render.py (frames por Playwright, 30 fps) e ffmpeg para juntar voz + música.
