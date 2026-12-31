# Carrossel AutoZap 31/12/2026 (Podólogo(a): cliente cancela em cima da hora e a vaga fica parada)
# Categoria sem carrossel até hoje (último post dela: reel de 16/12). Sem novidade nesta peça (tema de vaga parada).
# Foto do banco fotos_autozap via foto_da_vez (pessoa diferente, sempre da profissão).
import os
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
from fotos_autozap.escolher import foto_da_vez
OUT = 'posts/2026-12-31-autozap-podologo-vaga-parada'
os.makedirs(OUT, exist_ok=True)
PRO = foto(foto_da_vez('podologo', '2026-12-31'))
T = 6
slides = [
 capa(PRO, [('Podólogo(a)', False)],
      [('CLIENTE CANCELA', False), ('EM CIMA DA HORA?', True)],
      ['💬 "Não consigo ir hoje, posso remarcar?"', 'Ninguém respondeu ainda'], tam=96),
 lista(2, T, [('POR QUE A VAGA', False), ('FICA PARADA', True)],
      ['Você está com o pé do paciente na mão e não vê o WhatsApp',
       'O cliente cancela e a resposta demora para sair',
       'O horário vago passa o dia sem ninguém na cadeira',
       'Quando você responde, ele já marcou em outro lugar']),
 numero(3, T, [('QUEM REMARCA QUER', False), ('RESOLVER AGORA', True)],
      'Se o cliente precisa esperar você abrir a agenda para ver as vagas, ele desiste e procura outro podólogo.',
      'Horários livres no link', 'SÓ VAGAS', 'o cliente escolhe e marca sozinho'),
 lista(4, T, [('COMO', False), ('REMARCAR SOZINHO', True)],
      ['O cliente pede para remarcar pelo WhatsApp',
       'O link mostra só os horários livres do profissional',
       'Ele escolhe o dia e a hora e confirma o novo horário',
       'O lembrete chega no WhatsApp e a agenda se ajusta sozinha']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['A vaga fica vazia até você responder', 'O cliente desiste e marca com outro podólogo'],
      ['O cliente remarca sozinho pelo link', 'O horário livre volta a ser ocupado']),
 final(6, T, [('NÃO DEIXE A VAGA', False), ('VAZIA NO SEU DIA.', True)]),
]
renderizar(OUT, slides)
print('ok')
