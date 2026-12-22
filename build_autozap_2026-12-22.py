# Carrossel AutoZap 22/12/2026 (personal trainer: editar agendamento no lápis — novidade 3) — layout autozap_layout.py
# Foto: reaproveitada (geração de imagem falhou nesta execução)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-22-autozap-personal-lapis'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Personal Trainer', False), ('NOVIDADE', True)],
      [('SEU ALUNO PEDE', False), ('PARA TROCAR', False), ('O TREINO?', True)],
      ['💬 "Dá pra mudar pra quinta?"', 'Resposta: só amanhã'], tam=92),
 lista(2, T, [('POR QUE A', False), ('TROCA SE PERDE', True)],
      ['O aluno pede troca de dia pelo WhatsApp', 'Você demora e ele desiste do horário',
       'Número digitado errado: o lembrete nunca chega', 'O horário vago fica parado na agenda']),
 numero(3, T, [('EDITE NO', False), ('LÁPIS', True)],
      'Na agenda, você corrige o nome e o WhatsApp do aluno e troca o dia e o horário, escolhendo só horários livres.',
      'Editar agendamento', 'DIA E HORA', 'os lembretes se ajustam sozinhos'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Toque no lápis no agendamento do aluno', 'Corrija nome e WhatsApp se foram digitados errado',
       'Escolha outro dia e horário livre', 'O aluno é avisado do novo horário pelo WhatsApp']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Apaga tudo e remarca na mão', 'Lembrete vai para o número errado'],
      ['Troca o dia em segundos', 'Aluno avisado e lembretes ajustados']),
 final(6, T, [('TROCOU O TREINO?', False), ('AJUSTE NO LÁPIS.', True), ('SEM APAGAR NADA.', False)]),
]
renderizar(OUT, slides)
print('ok')
