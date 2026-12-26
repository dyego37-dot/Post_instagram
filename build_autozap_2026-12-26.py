# Carrossel AutoZap 26/12/2026 (Extensão de Cílios: cliente pergunta cuidados depois do procedimento e a resposta demora)
# Foto: reaproveitada da cabeleireira de 04/12 (geração de imagem falhou nesta execução)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-26-autozap-cilios'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Extensão de Cílios', False)],
      [('A PERGUNTA', False), ('SEM RESPOSTA', True)],
      ['💬 "Posso molhar agora?"', 'Quanto tempo espero?'], tam=96),
 lista(2, T, [('A CLIENTE', False), ('PERGUNTA NO WHATS', True)],
      ['Pode molhar os cílios? Quando posso lavar o rosto?', 'Dúvida sobre cuidados depois do procedimento',
       'Você está atendendo e a mensagem fica parada', 'Sem resposta, a dúvida vira insegurança e desistência']),
 numero(3, T, [('O LINK SAI', False), ('NA HORA', True)],
      'Enquanto você atende, a cliente recebe o link e escolhe o dia e o horário sozinha, sem esperar.',
      'Link enviado', 'AGORA', 'na conversa do WhatsApp'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['A cliente manda mensagem no WhatsApp', 'Recebe o link para escolher dia e horário',
       'Confirma o horário e recebe o lembrete', 'Você vê tudo organizado na agenda']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Você responde no meio do atendimento, e às vezes esquece', 'A cliente espera, desiste e marca em outro lugar'],
      ['O link sai na hora, sem você digitar', 'A cliente escolhe o horário e a agenda fica organizada']),
 final(6, T, [('AGENDA CHEIA,', False), ('CLIENTE ATENDIDA.', True)]),
]
renderizar(OUT, slides, story_nome='story_autozap_20261226.jpg')
print('ok')
