# Carrossel AutoZap 24/12/2026 (médico(a) veterinário(a): reforço de vacina sem data marcada; retorno em até 45 dias só com horários livres — novidade 2) — layout autozap_layout.py
# Foto: reaproveitada da médica de 13/12 (geração de imagem falhou nesta execução)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-24-autozap-veterinario'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Médico(a) Veterinário(a)', False), ('NOVIDADE', True)],
      [('O REFORÇO DA', False), ('VACINA SOME?', True)],
      ['💬 "Quando é o reforço?"', 'Retorno: nunca marcado'], tam=96),
 lista(2, T, [('POR QUE O', False), ('REFORÇO SOME', True)],
      ['A vacina é aplicada e a data do reforço não fica marcada', 'Semanas depois, o tutor não lembra de voltar',
       'O pet fica sem a dose no prazo certo', 'O horário livre fica vazio na sua agenda']),
 numero(3, T, [('RETORNO COM', False), ('HORÁRIO LIVRE', True)],
      'Ao marcar o retorno pelo painel, aparecem só os dias e horários livres do profissional nos próximos 45 dias.',
      'Retorno em até', '45 DIAS', 'só com horários livres'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Ao marcar o retorno, você abre o painel', 'Aparecem só os dias e horários livres',
       'É só tocar no horário e marcar', 'Só sai horário que está livre de verdade']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Você pede para o tutor voltar e ele não volta', 'O reforço passa do prazo e ninguém lembra'],
      ['O retorno sai marcado na hora, pelo painel', 'Só aparecem os horários livres dos próximos 45 dias']),
 final(6, T, [('RETORNO MARCADO', False), ('NA HORA CERTA.', True)]),
]
renderizar(OUT, slides)
print('ok')
