# Bonequinha do AutoZap (aprovada pelo Dyego em 20/12/2026)
- Atendente desenhada em código (SVG), fone com microfone, cabelo castanho comprido, blazer verde da marca, crachá AutoZap no lado esquerdo do peito (fora do alcance do braço que gesticula).
- Voz: clone feminino (Chatterbox) com referência /vozes/voz2_feminina_referencia.wav (pf_dora), exaggeration 0.6, cfg_weight 0.5
  (frase que precisa sair mais pausada: cfg_weight 0.3). NUNCA mudar o tom por programa (fica robótico). Gerar frase por frase,
  2 tentativas cada, conferir com transcrição (faster-whisper, HF_HUB_DISABLE_XET=1) e escolher a mais feminina.
  "AutoZap" escrito "Auto Zap" na fala. Música bem baixa (volume 0.06).
- Telas atrás dela: WhatsApp, link, agenda (dia, hora, nome, telefone, observação), confirmação, lembrete, CTA "teste grátis 7 dias".
- Legenda palavra por palavra, agrupada por frase (3 palavras), destaques em amarelo.
- FREQUÊNCIA (regra do Dyego de 20/12/2026): 1 Reel da bonequinha DIA SIM, DIA NÃO no @autozapatendimento (mudou de todo dia para dia sim, dia não em 20/12/2026, para gastar menos) (18h30 + story 18h35),
  mesmo estilo e mesma boneca. Tema de cada dia: o que o AutoZap faz pelo profissional no WhatsApp — alternar entre
  uma profissão (só categorias que existem no AutoZap; nunca repetir a mesma em dias seguidos) e um recurso do WhatsApp
  (link de agendamento, lembretes, confirmação, remarcar, fila de espera, resposta fora do horário etc.).
  Mostrar o vídeo ao Dyego antes de agendar quando ele estiver presente; anotar no posts/historico.md.
- Já feitos: 22/12 link de agendamento; 29/12 faltas/lembretes/fila; 05/01 psicóloga.
- Base: reel_2026-12-22.html + render.py (frames por Playwright, 30 fps) e ffmpeg para juntar voz + música.
