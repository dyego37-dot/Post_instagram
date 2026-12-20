# Carrossel AutoZap 20/12/2026 (acupuntura: lembrete de confirmação com antecedência) — layout novo aprovado em 19/12 (autozap_layout.py)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-20-autozap-acupuntura'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Acupuntura e Terapia Integrativa', False), ('NOVIDADE', True)],
      [('O PACIENTE MARCOU', False), ('HÁ DUAS SEMANAS', False), ('E ESQUECE?', True)],
      ['💬 "Esqueci da sessão, desculpa!"', 'Sessão de quinta: vazia'], tam=96),
 lista(2, T, [('POR QUE A', False), ('SESSÃO SOME', True)],
      ['A marcação foi feita com semanas de antecedência', 'Na semana da sessão, ninguém lembra',
       'Sem lembrete, o horário fica vazio', 'O tratamento para no meio', 'A fila de espera nem sabe que abriu vaga']),
 numero(3, T, [('VOCÊ ESCOLHE', False), ('A ANTECEDÊNCIA', True)],
      'O lembrete de confirmação sai no tempo que você definir no painel.',
      'Lembrete de confirmação', '7, 10 OU 15', 'dias antes do horário, de 12 horas até 30 dias'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Você escolhe no painel quantos dias antes avisar', 'O paciente recebe a confirmação no WhatsApp',
       'Ele responde 1 e a sessão fica confirmada', 'Tudo acontece sem você digitar nada']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Você liga para confirmar cada sessão', 'O paciente falta e o tratamento para'],
      ['O lembrete chega no dia que você escolheu', 'Um toque em 1 e a vaga fica confirmada']),
 final(6, T, [('CONFIRME COM', False), ('ANTECEDÊNCIA.', False), ('SEM LIGAR.', True)]),
]
renderizar(OUT, slides, 'story_autozap_20261220.jpg')
print('ok')
