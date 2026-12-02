import base64, os
from playwright.sync_api import sync_playwright
from PIL import Image

# Carrossel de MEMES do Sistema de Afiliados (formatos de meme originais,
# feitos só com texto e emoji - sem imagem de meme de terceiros).
OUT = 'posts/2026-12-03-memes'
os.makedirs(OUT, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png', 'rb').read()).decode()
WAVES = ''.join(
    f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" '
    f'stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
CSS = open('build.py').read().split('CSS = """')[1].split('""".replace')[0].replace('LOGO', LOGO)
CSS += """
.logo{width:300px;height:150px;flex:none}
.meme{width:100%;margin-top:26px;background:#fff;color:#111;border-radius:30px;text-transform:none;text-align:left;
      box-shadow:0 0 40px rgba(40,140,255,.35);overflow:hidden;font-family:'Poppins',sans-serif}
.mt{padding:44px 46px 14px;font-size:56px;font-weight:700;line-height:1.2}
.mt small{display:block;font-size:42px;font-weight:500;color:#555;margin-top:6px}
.emo{font-family:'Noto Color Emoji';font-size:200px;line-height:1;text-align:center;padding:10px 0 30px}
.row{display:flex;align-items:center;border-top:3px solid #eee}
.row .e{font-family:'Noto Color Emoji';font-size:150px;width:280px;text-align:center;padding:60px 0;background:#f3f6fb}
.row .t{flex:1;padding:30px 38px;font-size:54px;font-weight:700;line-height:1.2}
.row.nao .e{background:#ffe9ec}.row.sim .e{background:#e6f9ee}
.lbl{display:inline-block;font-size:34px;font-weight:700;color:#fff;background:#1f7bff;border-radius:12px;padding:6px 16px;margin-bottom:10px}
.lbl.red{background:#d23447}
.chat{background:#e9edf3;padding:34px 34px 40px}
.msg{max-width:84%;padding:26px 32px;border-radius:26px;font-size:50px;font-weight:600;line-height:1.25;margin-top:18px;background:#fff}
.msg.eu{margin-left:auto;background:#d8f5c8}
.msg .n{display:block;font-size:30px;color:#1f7bff;font-weight:700;margin-bottom:4px}
.leg{font-size:40px;font-weight:600;color:#c3d3ee;margin-top:26px;text-transform:none}
.em{font-family:'Noto Color Emoji'}
"""

def page(inner, n, total=7, last=False):
    foot = f'<div class="foot"><span>{n}/{total}</span>' + ('<span></span>' if last else '<span class="arrow">ARRASTE ➜</span>') + '</div>'
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div>'
            f'<svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo"></div>{inner}{foot}</div></body></html>')

slides = [
 # 1 - capa
 page('<div class="mid"><div class="kicker">SÓ QUEM É <b>AFILIADO</b> ENTENDE</div>'
      '<h1 style="margin-top:40px"><span class="w">MEMES DE</span><br><span class="b">AFILIADO</span></h1>'
      '<div class="emo em" style="font-size:170px;margin-top:30px">😂🔗📲</div>'
      '<div class="sub">Marca o amigo que é exatamente assim 👇</div></div>', 1),
 # 2 - ninguém / afiliado às 3h
 page('<div class="mid"><div class="meme"><div class="mt">Ninguém:<br>Absolutamente ninguém:<br><br>'
      'O afiliado às 3h da manhã:<small>“só mais uma oferta no grupo e eu durmo…”</small></div>'
      '<div class="emo">😵‍💫📱</div></div>'
      '<div class="leg">Spoiler: ele não dormiu.</div></div>', 2),
 # 3 - não / sim
 page('<div class="mid"><div class="meme">'
      '<div class="row nao"><div class="e">🙅‍♀️</div><div class="t"><span class="lbl red">NÃO</span><br>Copiar e colar oferta uma por uma no grupo</div></div>'
      '<div class="row sim"><div class="e">😌</div><div class="t"><span class="lbl">SIM</span><br>Deixar o sistema postar sozinho, 24h</div></div>'
      '</div><div class="leg">Escolha sabiamente.</div></div>', 3),
 # 4 - expectativa x realidade
 page('<div class="mid"><div class="meme">'
      '<div class="row"><div class="e">🤩</div><div class="t"><span class="lbl">EXPECTATIVA</span><br>“Hoje eu posto 50 ofertas no grupo”</div></div>'
      '<div class="row"><div class="e">😴</div><div class="t"><span class="lbl red">REALIDADE</span><br>Postei 2 e dormi no sofá</div></div>'
      '</div><div class="leg">Quem nunca? 🙋‍♀️</div></div>', 4),
 # 5 - chat do cliente
 page('<div class="mid"><div class="meme"><div class="chat">'
      '<div class="msg"><span class="n">Cliente</span>Ainda tem esse produto? Quero comprar!</div>'
      '<div class="msg eu"><span class="n">Afiliado</span>…tinha ontem <span class="em">😬</span></div>'
      '<div class="msg"><span class="n">Cliente</span><span class="em">🙄</span></div>'
      '</div></div><div class="leg">O sistema confere se o produto ainda está na loja antes de postar.</div></div>', 5),
 # 6 - mãe
 page('<div class="mid"><div class="meme"><div class="mt">Eu explicando pra minha mãe que os meus grupos postam sozinhos:</div>'
      '<div class="chat" style="padding-top:10px">'
      '<div class="msg"><span class="n">Mãe</span>Isso aí não é golpe não, filha?</div>'
      '<div class="msg eu"><span class="n">Eu</span>É o sistema, mãe. Ele posta enquanto eu durmo <span class="em">😎</span></div>'
      '</div></div><div class="leg">Configura uma vez e depois acompanha pelo celular.</div></div>', 6),
 # 7 - chamada
 page('<div class="mid"><div class="kicker">CHEGA DE <b>MADRUGADA NO GRUPO</b></div>'
      '<h2 style="margin-top:30px"><span class="w">TESTE 7 DIAS GRÁTIS</span><br><span class="b">LINK NA BIO</span></h2>'
      '<div class="cta">MANDE “QUERO” NO DIRECT</div>'
      '<div class="sub">ou acesse<br><b style="color:#fff">sistemaafiliado.com.br/assinar</b></div></div>', 7, last=True),
]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, html in enumerate(slides, 1):
        pg.set_content(html); pg.wait_for_timeout(400)
        tmp = f'{OUT}/slide{i}.png'
        pg.screenshot(path=tmp)
        Image.open(tmp).convert('RGB').save(f'{OUT}/{i:02d}.jpg', quality=88)
        os.remove(tmp)
    b.close()
print('ok')
