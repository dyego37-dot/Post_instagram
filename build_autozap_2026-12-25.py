# Carrossel AutoZap 25/12/2026 (fonoaudiólogo(a): paciente digita o WhatsApp errado e o lembrete não chega; corrigir no lápis — novidade 3)
# Foto: reaproveitada da fonoaudióloga de 16/12 (geração de imagem falhou nesta execução)
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-25-autozap-fonoaudiologia'
PRO = foto(f'{OUT}/fotos/profissional.png')
T = 6
slides = [
 capa(PRO, [('Fonoaudiólogo(a)', False), ('NOVIDADE', True)],
      [('O LEMBRETE', False), ('NÃO CHEGA?', True)],
      ['💬 "Não recebi nada..."', 'Número digitado errado'], tam=96),
 lista(2, T, [('O ERRO QUE', False), ('PASSA DESPERCEBIDO', True)],
      ['O paciente digita o WhatsApp com um número a menos', 'O lembrete vai para um número que não existe',
       'Você só percebe no dia, com o horário vazio', 'Nome digitado errado também atrapalha a agenda']),
 numero(3, T, [('CORRIJA NO', False), ('LÁPIS', True)],
      'Na agenda, o nome e o WhatsApp do paciente podem ser corrigidos com um toque no lápis.',
      'Edite em', 'um toque', 'no lápis da agenda'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['Abra o agendamento na agenda', 'Corrija o nome e o WhatsApp do paciente',
       'Troque dia e horário, só com horários livres', 'Os lembretes se ajustam sozinhos']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['Pede a correção do número por mensagem, e às vezes esquece', 'O paciente não recebe o lembrete e some'],
      ['Corrige no lápis, em poucos segundos', 'Pode avisar o novo horário pelo WhatsApp']),
 final(6, T, [('AGENDA CERTA,', False), ('PACIENTE AVISADO.', True)]),
]
renderizar(OUT, slides)
print('ok')
