# Carrossel AutoZap 27/12/2026 (Quiroprata: paciente melhora da dor e some do retorno de manutenção)
# Novidade: 2 (retorno em até 45 dias só com horários livres)
# Foto: reaproveitada da fisioterapeuta de 05/12 (geração de imagem falhou nesta execução)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-27-autozap-quiro'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Quiroprata', False), ('NOVIDADE', True)],
      [('O PACIENTE MELHORA', False), ('E NUNCA VOLTA', True)],
      ['💬 "Quando eu volto?"', 'Ninguém marcou a próxima'], tam=96),
 lista(2, T, [('DEPOIS DA', False), ('MELHORA, ELE SOME', True)],
      ['Sente a coluna melhor e acha que não precisa mais voltar', 'A manutenção que evitaria a dor nunca é marcada',
       'Você só lembra do retorno quando a dor volta', 'Sem horário marcado, o paciente fica sem cuidado']),
 numero(3, T, [('O RETORNO', False), ('MARCADO NA HORA', True)],
      'Ao marcar a manutenção pelo painel, aparecem só os dias e horários livres dos próximos 45 dias.',
      'Retorno em até', '45 dias', 'só com horários livres'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Você marca o retorno pelo painel', 'Aparecem só os dias e horários livres dos próximos 45 dias',
       'É só tocar no horário e marcar', 'Você vê tudo organizado na agenda']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['O retorno depende da sua memória', 'O paciente só volta quando a dor volta'],
      ['O retorno já sai marcado, sem você procurar horário', 'Só horários livres aparecem, e é só tocar para marcar']),
 final(6, T, [('AGENDA CHEIA,', False), ('PACIENTE CUIDADO.', True)]),
]
renderizar(OUT, slides)
print('ok')
