# PADRÃO VISUAL DO @autozapatendimento (desde 19/12/2026) — usar em TODO post novo do AutoZap.
#
# Cores: só as da logo (verde-menta -> verde-água -> verde-petróleo). NADA de vermelho/salmão.
#   - palavra de SOLUÇÃO/destaque  -> MENTA  (#3ddc97)
#   - palavra de PROBLEMA/dor      -> AGUA   (#5fe3d0, verde-água claro da logo)
#   - ícone ✕ / "antes"            -> fundo PETROLEO com ✕ branco (nunca vermelho)
#   - fundo                        -> FUNDO  (#071512) com brilho verde-petróleo
#
# Imagens:
#   - Foto só em resolução cheia: largura >= 1080 px (foto_ok() barra foto pequena esticada).
#   - Foto nítida na capa (sem desfoque). Slides de dentro: fundo limpo da marca, sem foto
#     desfocada/escurecida por trás (era o que deixava os posts com cara "suja").
#   - Reels: foto real nítida no topo da cena (até 1080 de largura, sem esticar), escurecendo
#     para o fundo da marca embaixo, onde ficam os textos.
import base64, hashlib
from PIL import Image

MENTA = '#3ddc97'
AGUA = '#5fe3d0'
PETROLEO = '#0d7f7e'
PETROLEO_ESC = '#0a4f4c'
FUNDO = '#071512'
TEXTO_SUAVE = '#cfe7df'

# Fotos PROIBIDAS pelo Dyego em 28/12/2026 (a moça da fisioterapia, ao telefone e com o celular na mão)
PROIBIDAS = {'326b2511aeb430a2895f9dbdd20068ac', '3ac13487d84d86a745a60a1df7c97830'}

def foto_ok(caminho, largura_min=1080):
    if hashlib.md5(open(caminho, 'rb').read()).hexdigest() in PROIBIDAS:
        raise SystemExit(f'FOTO PROIBIDA PELO DYEGO: {caminho}. Use fotos_autozap/escolher.py -> foto_da_vez().')
    w, h = Image.open(caminho).size
    if w < largura_min:
        raise SystemExit(f'FOTO PEQUENA DEMAIS ({w}x{h}): {caminho} — precisa de pelo menos {largura_min}px de largura. '
                         'Gere/peça a foto em resolução cheia; nunca esticar.')
    return caminho

def foto_b64(caminho):
    foto_ok(caminho)
    ext = 'jpeg' if caminho.lower().endswith(('.jpg', '.jpeg')) else 'png'
    return f'data:image/{ext};base64,' + base64.b64encode(open(caminho, 'rb').read()).decode()

# fundo limpo da marca (slides de dentro e cenas sem foto)
FUNDO_MARCA = (f'<div style="position:absolute;inset:0;background:{FUNDO}"></div>'
               '<div style="position:absolute;inset:0;background:'
               'radial-gradient(ellipse 90% 55% at 85% 0%,rgba(13,127,126,.55),transparent 70%),'
               'radial-gradient(ellipse 70% 45% at 0% 100%,rgba(61,220,151,.22),transparent 70%)"></div>')

LOGO_SVG = (f'<svg width="{{s}}" height="{{s}}" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{MENTA}"/><stop offset="1" stop-color="{PETROLEO}"/></linearGradient></defs>'
            '<rect width="70" height="70" rx="18" fill="url(#g)"/>'
            '<path d="M35 14c-11 0-20 7.5-20 17 0 4.5 2 8.6 5.4 11.6L17 53l9.6-4.6c2.7.9 5.6 1.4 8.4 1.4 11 0 20-7.5 20-17S46 14 35 14z" fill="#fff"/>'
            f'<rect x="26" y="26" width="18" height="15" rx="3" fill="{PETROLEO}"/>'
            '<path d="M30 34l3.5 3.5L41 30" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>')

def logo(tamanho=70):
    return f'<div class="brand">{LOGO_SVG.format(s=tamanho)}<div class="t">AutoZap<small>ATENDIMENTO</small></div></div>'

# FOTOS (regra do Dyego de 28/12/2026): nunca repetir a mesma pessoa em todas as capas e a foto tem
# que ser da profissão do post. Use SEMPRE fotos_autozap/escolher.py -> foto_da_vez('dentista', 'AAAA-MM-DD').
# PROIBIDO reaproveitar a foto da fisioterapeuta ao telefone (saiu em quase todos os posts de 13 a 28/12).
