# BANCO DE FOTOS DO AUTOZAP (pedido do Dyego em 28/12/2026): nunca repetir sempre a mesma pessoa
# na capa, e a foto tem que ser SEMPRE da profissão do post.
# Uso no build:  from fotos_autozap.escolher import foto_da_vez
#                PRO = foto(foto_da_vez('dentista', '2026-12-29'))   # a data é a do post
# Escolhe a foto daquela profissão usada há mais tempo e anota o uso em usadas.json (vai no commit).
import datetime, json, os, re
AQUI = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(AQUI, 'usadas.json')
PROFISSOES = ['dentista', 'clinico-geral', 'veterinario', 'fisioterapeuta', 'quiroprata', 'terapeuta-ocupacional',
 'fonoaudiologo', 'estetica-harmonizacao', 'podologo', 'acupunturista', 'psicologo', 'nutricionista-clinico',
 'nutricionista-esportivo', 'personal-trainer', 'manicure', 'sobrancelhas', 'cilios', 'cabeleireiro', 'maquiador',
 'barbeiro', 'depilacao', 'esteticista', 'salao-de-beleza', 'pet-shop']

def fotos(prof):
    return sorted(f for f in os.listdir(AQUI) if re.fullmatch(re.escape(prof) + r'(-\d+)?\.jpg', f))

def foto_da_vez(prof, data):
    if prof not in PROFISSOES:
        raise SystemExit(f'PROFISSÃO FORA DA LISTA: {prof}. Use uma destas: {", ".join(PROFISSOES)}')
    reg = json.load(open(REG)) if os.path.exists(REG) else {}
    for f, d in reg.items():                      # mesma data de novo: devolve a mesma foto
        if d == data and f in fotos(prof):
            return os.path.join(AQUI, f)
    f = min(fotos(prof), key=lambda x: reg.get(x, ''))
    perto = lambda d: abs((datetime.date.fromisoformat(d) - datetime.date.fromisoformat(data)).days) <= 10
    if f in reg and perto(reg[f]):                # vale para trás e para posts já agendados à frente
        raise SystemExit(f'FOTO REPETIDA: {f} sai em {reg[f]}, a menos de 10 dias deste post. Escolha OUTRA PROFISSÃO.')
    reg[f] = data
    json.dump(reg, open(REG, 'w'), ensure_ascii=False, indent=2)
    return os.path.join(AQUI, f)
