# Carrossel AutoZap 02/01/2027 (Pet Shop: tosa de 30 em 30 dias e o tutor esquece de voltar)
# Novidade: retorno em até 45 dias só com horários livres (novidade 2).
# Foto: banco fotos_autozap/pet-shop.jpg (foto_da_vez, data 2027-01-02).
from autozap_layout import foto, capa, lista, antes_depois, final, renderizar
from fotos_autozap.escolher import foto_da_vez

OUT = 'posts/2027-01-02-autozap-petshop-retorno'
PRO = foto(foto_da_vez('pet-shop', '2027-01-02'))
T = 6
slides = [
 capa(PRO, [('Pet Shop', False), ('NOVIDADE', True)],
      [('TOSA DE 30 DIAS:', False), ('O TUTOR ESQUECE?', True)],
      ['💬 "Quando é a próxima tosa?"', 'Ninguém marcou a volta'], tam=96),
 lista(2, T, [('POR QUE O PET', False), ('NÃO VOLTA', True)],
      ['O banho e a tosa acabam e ninguém lembra da próxima',
       'O tutor pensa em marcar, mas a semana passa',
       'O pelo cresce e ele procura outro lugar',
       'Você só percebe a falta quando o cliente não aparece'], tam=100),
 antes_depois(3, T, [('ANTES E', False), ('DEPOIS', True)],
      ['A volta fica para "depois" e o pelo já está embolado',
       'Você procura horário na agenda quando o tutor liga'],
      ['O retorno sai marcado na hora da tosa, pelo painel',
       'Só aparecem os horários livres dos próximos 45 dias']),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Ao terminar a tosa, você abre o cliente no painel',
       'Marca o retorno: só aparecem dias e horários livres',
       'É até 45 dias à frente, só tocar e marcar',
       'O lembrete de confirmação chega antes, na antecedência que você escolher']),
 lista(5, T, [('O QUE MUDA', False), ('NA SUA AGENDA', True)],
      ['Menos cliente que some entre uma tosa e outra',
       'Sem procurar horário na hora de ligar',
       'A agenda de retorno já fica organizada'], numerada=False, tam=100),
 final(6, T, [('O PET VOLTA,', False), ('E A AGENDA', False), ('FICA CHEIA.', True)], tam=96),
]
renderizar(OUT, slides)
print('ok')
