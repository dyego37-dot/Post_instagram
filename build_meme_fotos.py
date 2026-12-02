import base64, os
from playwright.sync_api import sync_playwright
from PIL import Image

# Meme com fotos (pessoas conversando), estilo tirinha. Fotos geradas por IA
# (pessoas fictícias), texto colocado aqui.
BASE = 'posts/2026-12-memes-fotos'
OUT = BASE
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png', 'rb').read()).decode()
def foto(n):
    return 'data:image/png;base64,' + base64.b64encode(open(f'{BASE}/raw/p{n}.png', 'rb').read()).decode()

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#020409;font-family:'Poppins',sans-serif;color:#fff;overflow:hidden;position:relative}
.glow{position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,rgba(30,120,255,.35),transparent 35%),radial-gradient(circle at 0% 100%,rgba(30,120,255,.25),transparent 35%)}
.wrap{position:relative;height:100%;padding:34px 50px 40px;display:flex;flex-direction:column}
.top{display:flex;align-items:center;justify-content:space-between;height:90px}
.logo{width:190px;height:90px;background:url(LOGO) left center/contain no-repeat}
.tag{font-weight:700;font-size:28px;letter-spacing:1px;color:#9fd0ff;border:2px solid #2f8cff;border-radius:40px;padding:10px 24px}
.fala{margin-top:24px;background:#fff;color:#111;border-radius:28px;padding:30px 36px;position:relative;box-shadow:0 0 30px rgba(40,140,255,.3)}
.fala .n{font-size:30px;font-weight:700;color:#1f7bff;margin-bottom:6px}
.fala .t{font-size:52px;font-weight:700;line-height:1.18}
.fala:after{content:'';position:absolute;bottom:-22px;left:var(--x,120px);border:22px solid transparent;border-top-color:#fff;border-bottom:0}
.img{margin-top:34px;flex:1;border-radius:28px;background-size:cover;background-position:center;border:3px solid rgba(60,150,255,.6)}
.foot{display:flex;justify-content:space-between;align-items:center;margin-top:20px;font-size:28px;font-weight:600;color:#7f97c4}
.arrow{color:#fff;background:rgba(47,140,255,.25);border:2px solid #2f8cff;padding:12px 28px;border-radius:40px}
.em{font-family:'Noto Color Emoji'}
""".replace('LOGO', LOGO)

def quadro(n, total, nome, fala, img, x='140px', pos='center'):
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div><div class="wrap">'
            f'<div class="top"><div class="logo"></div><div class="tag">MEME DE AFILIADO <span class="em">😂</span></div></div>'
            f'<div class="fala" style="--x:{x}"><div class="n">{nome}</div><div class="t">{fala}</div></div>'
            f'<div class="img" style="background-image:url({img});background-position:{pos}"></div>'
            f'<div class="foot"><span>{n}/{total}</span><span class="arrow">ARRASTE ➜</span></div></div></body></html>')

TOTAL = 5
slides = [
    quadro(1, TOTAL, 'Carla', 'Amiga, são 2h da manhã e eu ainda tô postando oferta no grupo <span class="em">😩</span>', foto(1), '260px', 'center 35%'),
    quadro(2, TOTAL, 'Bia', 'Eu? Dormi às 10 da noite. <span class="em">😌</span>', foto(2), '520px', 'center 30%'),
    quadro(3, TOTAL, 'Carla', 'COMO ASSIM?! E as ofertas do seu grupo??', foto(3), '560px', 'center 35%'),
    quadro(4, TOTAL, 'Bia', 'O sistema posta por mim, 24h. Eu só acompanho pelo celular <span class="em">📲</span>', foto(4), '640px', 'center 45%'),
]

# Último quadro: chamada no visual do perfil
WAVES = ''.join(
    f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" '
    f'stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
BCSS = open('build.py').read().split('CSS = """')[1].split('""".replace')[0].replace('LOGO', LOGO)
slides.append(
    f'<html><head><meta charset="utf-8"><style>{BCSS}</style></head><body><div class="glow"></div>'
    f'<svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
    '<div class="wrap"><div class="logo"></div><div class="mid">'
    '<div class="kicker">SEJA A <b>BIA</b>, NÃO A CARLA <span style="font-family:Noto Color Emoji">😂</span></div>'
    '<h2 style="margin-top:30px"><span class="w">TESTE 7 DIAS GRÁTIS</span><br><span class="b">LINK NA BIO</span></h2>'
    '<div class="cta">MANDE “QUERO” NO DIRECT</div>'
    '<div class="sub">ou acesse<br><b style="color:#fff">sistemaafiliado.com.br/assinar</b></div></div>'
    f'<div class="foot"><span>{TOTAL}/{TOTAL}</span><span></span></div></div></body></html>')

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, html in enumerate(slides, 1):
        pg.set_content(html); pg.wait_for_timeout(500)
        tmp = f'{OUT}/s{i}.png'
        pg.screenshot(path=tmp)
        Image.open(tmp).convert('RGB').save(f'{OUT}/{i:02d}.jpg', quality=88)
        os.remove(tmp)
    b.close()
print('ok')
