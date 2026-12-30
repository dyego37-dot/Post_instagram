# Carrossel AutoZap 30/12/2026 (Nutricionista Esportivo(a): atleta pede o retorno e a agenda demora pra mostrar horário livre)
# Novidade 2 (retorno em até 45 dias só com horários livres): a 3ª peça com ela (ver posts/historico.md).
# Categoria sem carrossel até hoje. Foto do banco fotos_autozap via foto_da_vez (pessoa diferente, sempre da profissão).
import os
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
from fotos_autozap.escolher import foto_da_vez
OUT = 'posts/2026-12-30-autozap-nutri-esportivo-retorno'
os.makedirs(OUT, exist_ok=True)
PRO = foto(foto_da_vez('nutricionista-esportivo', '2026-12-30'))
T = 6
slides = [
 capa(PRO, [('Nutricionista Esportivo(a)', False), ('NOVIDADE', True)],
      [('PEDIDO DE RETORNO', False), ('E A AGENDA DEMORA?', True)],
      ['💬 "Quero remarcar o retorno antes da prova."', 'Ninguém respondeu ainda'], tam=96),
 lista(2, T, [('POR QUE O', False), ('RETORNO ESFRIA', True)],
      ['Você está atendendo e o celular fica na bancada',
       'O atleta pede o retorno e você precisa conferir a agenda',
       'Enquanto você procura um horário livre, ele já se organiza com outro profissional',
       'Quando você responde, o horário que ele queria já foi para outra pessoa']),
 numero(3, T, [('O HORÁRIO LIVRE', False), ('APARECE NA HORA', True)],
      'Quem quer remarcar o retorno quer resolver agora. Se a agenda demora a mostrar as vagas, ele marca com outro profissional.',
      'Retorno marcado em', '45 DIAS', 'só horários livres aparecem'),
 lista(4, T, [('COMO', False), ('MARCAR O RETORNO', True)],
      ['Você abre o painel e marca o retorno do atleta',
       'Aparecem só os dias e horários livres dos próximos 45 dias',
       'É só tocar no horário livre e marcar',
       'Sem ficar procurando vaga na agenda']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['A agenda demora para mostrar as vagas e o atleta esfria', 'Ele marca o retorno com outro profissional'],
      ['Só aparecem os horários livres dos próximos 45 dias', 'É só tocar e marcar o retorno']),
 final(6, T, [('NÃO PERCA O RETORNO', False), ('DO ATLETA.', True)]),
]
renderizar(OUT, slides)
print('ok')
