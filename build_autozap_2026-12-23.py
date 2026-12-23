# Carrossel AutoZap 23/12/2026 (esteticista: lembrete de confirmação com a antecedência escolhida — novidade 1) — layout autozap_layout.py
# Foto: reaproveitada da foto de estética de 18/12 (geração de imagem falhou nesta execução)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-23-autozap-esteticista'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Esteticista', False), ('NOVIDADE', True)],
      [('CLIENTE AGENDOU', False), ('LIMPEZA DE PELE', False), ('E SUMIU NO DIA?', True)],
      ['💬 "Limpeza de pele dia 15?"', 'Lembrete: não chegou'], tam=92),
 lista(2, T, [('POR QUE A', False), ('AGENDA SOME', True)],
      ['O agendamento é feito com semanas de antecedência', 'Sem lembrete, a cliente esquece o dia',
       'Falta sem aviso e o horário fica vazio', 'O encaixe se perde e não volta']),
 numero(3, T, [('LEMBRETE NA', False), ('ANTECEDÊNCIA CERTA', True)],
      'Você escolhe quando o lembrete de confirmação sai, de 12 horas até 30 dias antes do horário.',
      'Lembrete de confirmação', 'ATÉ 30 DIAS', 'o profissional escolhe a antecedência'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Você escolhe a antecedência do lembrete no painel', 'O lembrete chega no WhatsApp da cliente',
       'A cliente responde 1 para confirmar o horário', 'Você não precisa mandar mensagem uma por uma']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Você liga para confirmar cada cliente', 'A cliente esquece e o horário vaga'],
      ['O lembrete sai na antecedência que você escolhe', 'A cliente responde 1 e confirma']),
 final(6, T, [('LEMBRETE NA', False), ('ANTECEDÊNCIA CERTA.', True)]),
]
renderizar(OUT, slides)
print('ok')
