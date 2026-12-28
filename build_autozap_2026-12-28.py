# Carrossel AutoZap 28/12/2026 (Cirurgião-Dentista: paciente pede orçamento do clareamento e some)
# Sem novidade nesta peça (tema de orçamento sem resposta).
# Foto: foto genérica de profissional reaproveitada (a ferramenta de geração de imagem falhou nas 3 tentativas). ATENÇÃO: a foto é de fisioterapeuta, não de dentista.
from autozap_layout import foto, capa, lista, numero, antes_depois, final, renderizar
OUT = 'posts/2026-12-28-autozap-dentista'
PRO = foto(f'{OUT}/fotos/medica.png')
T = 6
slides = [
 capa(PRO, [('Cirurgião-Dentista', True)],
      [('PACIENTE PEDE', False), ('ORÇAMENTO E SOME?', True)],
      ['💬 "Quanto fica o clareamento?"', 'Ninguém respondeu ainda'], tam=96),
 lista(2, T, [('POR QUE O', False), ('ORÇAMENTO SOME', True)],
      ['Você está na cadeira, com a mão no paciente', 'A pergunta do valor chega e fica sem resposta',
       'O paciente procura outro consultório para saber o preço', 'Quando você responde, ele já fechou em outro lugar']),
 numero(3, T, [('O VALOR', False), ('TEM QUE SAIR NA HORA', True)],
      'Quem pede orçamento já está decidindo. Esperar até o fim do atendimento pode custar o paciente.',
      'Resposta do orçamento', 'NA HORA', 'sem você parar o atendimento'),
 lista(4, T, [('COMO', False), ('FUNCIONA', True)],
      ['O paciente manda a pergunta no WhatsApp', 'O AutoZap responde na hora, mesmo com você atendendo',
       'Mostra os horários livres para a avaliação', 'Você vê tudo organizado na agenda']),
 antes_depois(5, T, [('ANTES E', False), ('DEPOIS', True)],
      ['O orçamento fica esperando você sair da cadeira', 'O paciente vai para outro consultório'],
      ['A resposta sai na hora, sem você parar o atendimento', 'O horário da avaliação já fica marcado']),
 final(6, T, [('NÃO PERCA O PACIENTE', False), ('ESPERANDO A RESPOSTA.', True)]),
]
renderizar(OUT, slides)
print('ok')
