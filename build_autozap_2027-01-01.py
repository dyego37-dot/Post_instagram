# Carrossel AutoZap 01/01/2027 (Maquiador(a): prova de make remarcada no WhatsApp se perde no chat)
# Categoria sem carrossel até hoje (último post dela: reel de 17/12). Sem novidade nesta peça (tema de remarcação).
# Foto do banco fotos_autozap via foto_da_vez (pessoa diferente, sempre da profissão).
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
from fotos_autozap.escolher import foto_da_vez
OUT = 'posts/2027-01-01-autozap-maquiador-prova'
PRO = foto(foto_da_vez('maquiador', '2027-01-01'))
T = 6
slides = [
 capa(PRO, [('Maquiador(a)', True)],
      [('PROVA DE MAKE', False), ('SE PERDE NO CHAT?', True)],
      ['💬 "Dá pra mudar a prova para quinta?"', 'Ninguém respondeu ainda'], tam=96),
 lista(2, T, [('POR QUE A PROVA', False), ('SE PERDE', True)],
      ['A cliente pede para mudar o horário em cima da hora',
       'A mensagem fica no meio de dezenas de conversas',
       'Vocês combinam um horário e cada uma lembra de um diferente',
       'No dia certo, ninguém tem certeza de qual era o horário']),
 numero(3, T, [('O HORÁRIO CERTO', False), ('FICA NA AGENDA', True)],
      'Quando o horário da prova está só no chat, alguém esquece. O ideal é o horário ficar marcado e visível para as duas.',
      'Horários livres no link', 'SÓ VAGAS', 'a cliente escolhe e marca sozinha'),
 lista(4, T, [('COMO REMARCAR', False), ('SEM CONFUSÃO', True)],
      ['A cliente pede a remarcação pelo WhatsApp',
       'O link mostra só os horários livres do profissional',
       'Ela escolhe o dia e a hora e confirma o novo horário',
       'Se precisar ajustar, você troca no lápis e a cliente pode ser avisada']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['O horário da prova fica só no chat', 'Uma das duas esquece e chega no dia errado'],
      ['O horário fica marcado na agenda', 'A remarcação sai pelo link, só com horários livres']),
 final(6, T, [('NÃO DEIXE A PROVA', False), ('SE PERDER NO CHAT.', True)]),
]
renderizar(OUT, slides)
print('ok')
