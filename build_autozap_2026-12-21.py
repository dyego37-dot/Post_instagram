# Carrossel AutoZap 21/12/2026 (nutricionista clínico: retorno em até 45 dias só com horários livres — novidade 2) — layout autozap_layout.py
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-21-autozap-nutri'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Nutricionista Clínico(a)', False), ('NOVIDADE', True)],
      [('O PACIENTE SAI', False), ('SEM DATA DO', False), ('RETORNO?', True)],
      ['💬 "Quando eu volto?"', 'Retorno: nunca marcado'], tam=96),
 lista(2, T, [('POR QUE O', False), ('RETORNO SOME', True)],
      ['A primeira consulta termina sem data marcada', 'Semanas depois, o paciente já não lembra',
       'O plano alimentar para no meio do caminho', 'O horário livre fica vazio na sua agenda']),
 numero(3, T, [('RETORNO EM', False), ('ATÉ 45 DIAS', True)],
      'Ao marcar o retorno pelo painel, aparecem só os dias e horários livres do profissional nos próximos 45 dias.',
      'Retorno pelo painel', '45 DIAS', 'só horários livres, é só tocar e marcar'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Você abre o painel e escolhe o retorno do paciente', 'Aparecem só os dias e horários livres dos próximos 45 dias',
       'Você toca no horário e o retorno fica marcado', 'Sem procurar vaga na agenda uma por uma']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['O retorno fica para depois e nunca é marcado', 'O paciente desiste e o horário vaga'],
      ['Só aparecem os horários livres', 'Um toque e o retorno está marcado']),
 final(6, T, [('MARQUE O RETORNO', False), ('EM ATÉ 45 DIAS.', False), ('SÓ COM HORÁRIO LIVRE.', True)]),
]
renderizar(OUT, slides, 'story_autozap_20261221.jpg')
print('ok')
