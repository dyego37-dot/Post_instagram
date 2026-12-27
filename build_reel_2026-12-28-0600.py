import base64, os, subprocess
from playwright.sync_api import sync_playwright

# Reel das 06:00 de 28/12/2026 (segunda-feira, dia par = Reel) + story 06:05 (cópia do próprio vídeo do Reel, arquivo story_1228.mp4).
# Tema fora da fila (a fila acabou; os 8 temas saíram nos últimos 30 dias): "Seu grupo perde gente e você não percebe?"
# Dor: membro que vai embora em silêncio quando o grupo fica sem oferta nova; ninguém avisa.
# Sem narração (Reel das 06h = música de fundo + texto na tela). Só a paleta da marca.
D = 'posts/2026-12-28'
TMP = '/tmp/claude-0/-home-claude-post-instagram/4bf3e41e-5503-5c60-b555-2ed4b921f5b9/scratchpad/r1228'
os.makedirs(D, exist_ok=True); os.makedirs(TMP, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png', 'rb').read()).decode()
WAVES = ''.join(
    f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" '
    f'stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 42%,rgba(20,90,220,.35) 0%,rgba(5,20,60,.25) 45%,transparent 75%),radial-gradient(circle at 100% 0%,rgba(30,120,255,.35),transparent 30%),radial-gradient(circle at 0% 100%,rgba(30,120,255,.25),transparent 30%)}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:300px}
.wrap{position:relative;height:100%;padding:160px 70px 220px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:520px;height:340px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
.kicker{font-weight:700;font-size:34px;letter-spacing:1px;margin-top:20px}
.kicker b{color:#2f9bff}
.w{background:linear-gradient(180deg,#ffffff 0%,#dfe6f0 55%,#9aa6b8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 6px rgba(0,0,0,.6))}
.b{background:linear-gradient(180deg,#5ec2ff 0%,#2b8cff 50%,#1560e8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(40,140,255,.55))}
h1{font-weight:700;font-size:104px;line-height:1.04;letter-spacing:-1px}
h2{font-weight:700;font-size:88px;line-height:1.06;letter-spacing:-1px}
.mid{margin:auto 0;padding-top:40px;width:100%}
.list{margin-top:46px;display:flex;flex-direction:column;gap:22px;width:100%}
.item{display:flex;align-items:center;gap:26px;padding:22px 34px;border-radius:22px;background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.25));border:2px solid rgba(60,150,255,.55);font-weight:700;font-size:40px;text-align:left;box-shadow:0 0 25px rgba(40,130,255,.15)}
.item i{font-style:normal;flex:none;width:62px;height:62px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:32px;box-shadow:0 0 18px rgba(40,140,255,.7)}
.item.x{border-color:rgba(143,216,255,.75);background:linear-gradient(90deg,rgba(20,60,120,.55),rgba(8,18,40,.45))}
.item.x i{background:#0e3a73;border:2px solid #8fd8ff;box-shadow:0 0 18px rgba(120,200,255,.5)}
.sub{font-size:36px;font-weight:500;color:#c3d3ee;margin-top:36px;text-transform:none}
.cta{margin-top:50px;padding:38px 60px;border-radius:26px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:56px;font-weight:700;box-shadow:0 0 40px rgba(40,140,255,.6)}
"""

def doc(inner):
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("LOGO", LOGO)}</style></head><body><div class="glow"></div>'
            f'<svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo"></div>{inner}</div></body></html>')

slides = [
 # 1 (2 s): dor em letra grande, desde o quadro 0
 doc('<div class="mid"><h1><span class="w">SEU GRUPO</span><br><span class="w">PERDE GENTE</span><br><span class="w">E VOCÊ NÃO</span><br><span class="b">PERCEBE?</span></h1><div class="sub">o membro sai calado, sem avisar</div></div>'),
 # 2: o problema
 doc('<div class="mid"><div class="kicker">O <b>PROBLEMA</b></div><h2 style="margin-top:30px"><span class="w">NINGUÉM AVISA</span><br><span class="b">QUANDO SAI</span></h2><div class="list"><div class="item x"><i>✕</i>Sem oferta nova, ele esfria</div><div class="item x"><i>✕</i>Quando você percebe, já caiu</div></div></div>'),
 # 3: a solução
 doc('<div class="mid"><div class="kicker">A <b>SOLUÇÃO</b></div><h2 style="margin-top:30px"><span class="w">O SISTEMA</span><br><span class="b">POSTA 24H</span></h2><div class="list"><div class="item"><i>✓</i>Escolhe a oferta do nicho</div><div class="item"><i>✓</i>Gera o seu link sozinho</div></div></div>'),
 # 4: o grupo continua vivo
 doc('<div class="mid"><div class="kicker">O <b>GRUPO</b></div><h2 style="margin-top:30px"><span class="w">FICA ATIVO</span><br><span class="b">MESMO SEM VOCÊ</span></h2><div class="list"><div class="item"><i>✓</i>Oferta nova no horário marcado</div><div class="item"><i>✓</i>Você acompanha pelo celular</div></div></div>'),
 # 5: pergunta para os comentários
 doc('<div class="mid"><h2><span class="w">VOCÊ JÁ VIU</span><br><span class="w">SEU GRUPO</span><br><span class="b">ENCOLHER?</span></h2><div class="sub">Conta aqui 👇</div></div>'),
 # 6: fechamento
 doc('<div class="mid"><div class="kicker">COMECE <b>HOJE</b></div><h2 style="margin-top:30px"><span class="w">TESTE 7 DIAS</span><br><span class="b">GRÁTIS</span></h2><div class="cta">LINK NA BIO</div><div class="sub">ou mande “QUERO” no Direct<br><b style="color:#fff">sistemaafiliado.com.br/assinar</b></div></div>'),
]
DUR = [2, 3, 3, 3, 3, 3]

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, h in enumerate(slides, 1):
        pg.set_content(h); pg.wait_for_timeout(300); pg.screenshot(path=f'{TMP}/t{i}.png')
    b.close()

from PIL import Image
Image.open(f'{TMP}/t1.png').convert('RGB').save(f'{D}/capa_1228.jpg', quality=88)

segs = []
for i, d in enumerate(DUR, 1):
    out = f'{TMP}/s{i}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loop', '1', '-i', f'{TMP}/t{i}.png', '-t', str(d),
        '-vf', "scale=2160:3840,zoompan=z='min(zoom+0.0006,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p",
        '-c:v', 'libx264', '-preset', 'veryfast', '-profile:v', 'main', '-level', '4.0', '-pix_fmt', 'yuv420p', '-r', '30', out],
        check=True, capture_output=True)
    segs.append(out)

T = 0.5
inputs = []
for s in segs: inputs += ['-i', s]
fc = []; prev = '[0:v]'; acc = DUR[0]
for i in range(1, len(segs)):
    off = round(acc - T, 3)
    tag = f'[v{i}]' if i < len(segs) - 1 else '[vout]'
    fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={T}:offset={off}{tag}')
    prev = tag; acc += DUR[i] - T
total = acc
subprocess.run(['ffmpeg', '-y'] + inputs +
    ['-filter_complex', ';'.join(fc), '-map', '[vout]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-profile:v', 'main', '-level', '4.0', '-pix_fmt', 'yuv420p', '-r', '30',
     '-an', '-movflags', '+faststart', '-t', str(round(total, 3)), f'{TMP}/reel_sem_som.mp4'],
    check=True, capture_output=True)
print('duracao', round(total, 2))
