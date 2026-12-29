# Carrossel AutoZap 29/12/2026 (Barbeiro (barbearia): cliente pergunta corte + barba no mesmo horário e a resposta demora)
# Sem novidade nesta peça (tema de combo sem resposta; as 3 novidades já têm 2 ou mais carrosséis).
# Foto do banco fotos_autozap via foto_da_vez (pessoa diferente, sempre da profissão).
import os
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
from fotos_autozap.escolher import foto_da_vez
OUT = 'posts/2026-12-29-autozap-barbeiro-combo'
os.makedirs(OUT, exist_ok=True)
PRO = foto(foto_da_vez('barbeiro', '2026-12-29'))
T = 6
slides = [
 capa(PRO, [('Barbeiro (barbearia)', False)],
      [('CORTE E BARBA', False), ('NO MESMO HORÁRIO?', True)],
      ['💬 "Dá pra fazer corte e barba hoje?"', 'Ninguém respondeu ainda'], tam=96),
 lista(2, T, [('POR QUE O', False), ('CLIENTE DESISTE', True)],
      ['Você está com a máquina na mão e o celular na bancada',
       'A pergunta sobre o combo chega e fica sem resposta',
       'O cliente procura outra barbearia que responda na hora',
       'Quando você responde, o horário já foi para outro cliente']),
 numero(3, T, [('A RESPOSTA', False), ('TEM QUE SAIR NA HORA', True)],
      'Quem pergunta por corte e barba quer resolver agora. Se esperar o último cliente, ele fecha com outro.',
      'Resposta do horário', 'NA HORA', 'sem você parar o atendimento'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['O cliente manda a pergunta no WhatsApp', 'O AutoZap responde na hora, mesmo com você atendendo',
       'Mostra os horários livres para o cliente escolher', 'Você vê tudo organizado na agenda']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['A pergunta fica esperando você terminar o corte', 'O cliente desiste e marca em outra barbearia'],
      ['A resposta sai na hora, sem você parar o atendimento', 'O horário livre já fica marcado na agenda']),
 final(6, T, [('NÃO PERCA O CLIENTE', False), ('ESPERANDO A RESPOSTA.', True)]),
]
renderizar(OUT, slides)
print('ok')
