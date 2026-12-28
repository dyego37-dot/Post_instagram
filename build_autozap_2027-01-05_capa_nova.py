# Carrossel AutoZap 05/01/2027 (fisioterapia: atender sem abrir o celular) — layout novo aprovado em 19/12 (autozap_layout.py)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2027-01-05-autozap-atendendo-capa-nova'
COVER = foto('fotos_autozap/fisioterapeuta.jpg')
T = 6
slides = [
 capa(COVER, [('Fisioterapia e clínicas', False)],
      [('NA MACA,', False), ('O WHATSAPP', False), ('NÃO PARA.', True)],
      ['💬 "Tem horário amanhã?"', '3 mensagens sem resposta'], tam=110),
 lista(2, T, [('POR QUE VOCÊ', False), ('NÃO CONSEGUE', True), ('RESPONDER', False)],
      ['Mãos no paciente e celular na bandeja', 'Mensagem de horário fica sem resposta',
       'O cliente desiste e marca em outro lugar', 'Você responde só quando o paciente vai embora',
       'A conversa esfria e a vaga some'], tam=96),
 numero(3, T, [('QUANTO ISSO', False), ('CUSTA POR DIA?', True)],
      'Conta de exemplo, só para visualizar:',
      '6 atendimentos por dia × 3 mensagens sem resposta', '18 CLIENTES', 'esperando resposta no fim do dia'),
 lista(4, T, [('O QUE O AUTOZAP', False), ('FAZ POR VOCÊ', True)],
      ['Paciente marca e remarca sozinho pelo link', 'Lembrete no WhatsApp 1 dia antes', 'Outro lembrete 2 horas antes',
       'Responde o horário livre sem você abrir o celular', 'Fila de espera chama quem pode ocupar a vaga']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Você responde mensagem com a mão no paciente', 'A conversa esfria e o horário fica vazio'],
      ['O cliente marca sem você abrir o celular', 'Você atende com as mãos livres']),
 final(6, T, [('ATENDA SEM', False), ('ABRIR O CELULAR.', False), ('AGENDE NO AUTOMÁTICO.', True)], tam=92),
]
renderizar(OUT, slides, 'story_autozap_20270105.jpg')
print('ok')
