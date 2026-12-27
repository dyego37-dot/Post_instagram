# Reel com voz do Sistema de Afiliados, 28/12/2026 (tema: "Fim de ano: você some do celular e o grupo para").
# Modelo: reel_sistema_2026-12-27.py. Narração local (Piper, voz faber pt_BR), legendas por trecho de 2 a 8 palavras.
# Passos: 1) PNG de cada trecho (1080x1920)  2) um clipe por trecho (zoompan)  3) concat  (a mixagem com a voz e a música é feita depois, no terminal)
# O story deste dia publica o PRÓPRIO reel_final.mp4 (regra do Dyego, 20/12/2026): não há story.jpg.
import base64, os, subprocess
from playwright.sync_api import sync_playwright

DIA = '2026-12-28'
OUT = f'posts/{DIA}-reel-voz'
TMP = f'{OUT}/cenas'
os.makedirs(TMP, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png', 'rb').read()).decode()
P_CEL = 'data:image/png;base64,' + base64.b64encode(open('prints_sistema/painel-cel.png', 'rb').read()).decode()
WAVES = ''.join(f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
# Cores só da marca (ver sistema_padrao.py): azul, azul-claro e branco. Nada de vermelho.
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 75% 40% at 50% 38%,rgba(20,90,220,.42),rgba(5,20,60,.25) 50%,transparent 80%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(90,150,255,.18) 1.5px,transparent 1.5px);background-size:44px 44px;opacity:.6}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:420px}
.wrap{position:relative;height:100%;padding:150px 70px 330px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:300px;height:200px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
h1{font-weight:800;font-size:124px;line-height:1.0;letter-spacing:-2px;margin-top:40px}
h2{font-weight:800;font-size:84px;line-height:1.05;letter-spacing:-1px;margin-top:40px}
.w{color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.b{color:#3aa0ff;text-shadow:0 0 28px rgba(40,140,255,.7)}
.r{color:#8fd8ff;text-shadow:0 0 26px rgba(120,200,255,.55)}
.stack{margin-top:56px;display:flex;flex-direction:column;gap:24px;width:100%}
.card{display:flex;align-items:center;gap:26px;padding:28px 38px;border-radius:26px;font-size:50px;font-weight:700;text-align:left;border:2px solid rgba(60,150,255,.6);background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.3));box-shadow:0 0 30px rgba(40,130,255,.2)}
.card.bad{border-color:rgba(143,216,255,.75);background:linear-gradient(90deg,rgba(20,60,120,.55),rgba(8,18,40,.45));box-shadow:0 0 30px rgba(120,200,255,.2)}
.ic{flex:none;width:72px;height:72px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;box-shadow:0 0 22px rgba(40,140,255,.7)}
.bad .ic{background:#0e3a73;border:2px solid #8fd8ff;box-shadow:0 0 22px rgba(120,200,255,.5)}
.phone{margin-top:50px;width:620px;height:900px;border-radius:56px;background:#0b0f19;border:3px solid rgba(90,170,255,.8);padding:16px;box-shadow:0 0 60px rgba(40,140,255,.45)}
.phone .scr{width:100%;height:100%;border-radius:42px;background-size:cover;background-position:top center;background-color:#eef3fb}
.tag{margin-top:40px;font-size:30px;font-weight:600;color:#9fb3d6;letter-spacing:1px;border:1px solid rgba(90,150,255,.4);padding:10px 20px;border-radius:14px;background:rgba(10,20,45,.7)}
.cta{margin-top:50px;padding:38px 56px;border-radius:30px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:58px;font-weight:800;box-shadow:0 0 50px rgba(40,140,255,.7)}
.note{margin-top:40px;font-size:38px;font-weight:600;color:#c3d3ee;text-transform:none;line-height:1.35}
.note b{color:#fff}
.cap{position:absolute;left:60px;right:60px;bottom:200px;padding:30px 36px;border-radius:24px;background:rgba(0,0,0,.72);border:2px solid rgba(47,140,255,.45);font-size:46px;font-weight:700;line-height:1.25;text-align:center;text-transform:none;color:#fff;z-index:5}
"""

def page(inner, cap=None):
    capdiv = f'<div class="cap">{cap}</div>' if cap else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="glow"></div><div class="dots"></div><svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo" style="background-image:url({LOGO})"></div>{inner}</div>{capdiv}</body></html>')

def cards(items):
    return '<div class="stack">' + ''.join(f'<div class="card{" bad" if b else ""}"><div class="ic">{i}</div>{t}</div>' for b, i, t in items) + '</div>'

V1 = ('<h2><span class="w">FIM DE ANO</span><br>'
      '<span class="r">O GRUPO SEGUE</span></h2>')
V2 = ('<h2><span class="w">O GRUPO CONTINUA</span><br>'
      '<span class="r">QUERENDO OFERTA</span></h2>')
V3 = ('<h2><span class="w">VOCÊ SOME</span><br><span class="w">DO CELULAR</span></h2>'
      + cards([(1, '✕', 'Na festa')]))
V4 = ('<h1><span class="w">E O GRUPO</span><br><span class="r">PARA</span></h1>')
V5 = ('<h2><span class="w">ALGUÉM</span><br><span class="w">PEGA A VENDA</span></h2>')
V6 = ('<h2><span class="w">CONTINUOU</span><br><span class="b">POSTANDO</span></h2>')
V7 = ('<h2><span class="w">O SISTEMA DE</span><br><span class="b">AFILIADOS</span></h2>')
V8 = ('<h2><span class="w">POSTA POR VOCÊ</span></h2>'
      + cards([(0, '✓', 'Nas ofertas do dia')]))
V9 = ('<h1><span class="w">24 HORAS</span><br><span class="b">POR DIA</span></h1>')
V10 = ('<h2><span class="w">ELE BUSCA</span><br><span class="b">A OFERTA</span></h2>')
V11 = ('<h2><span class="w">GERA O SEU</span><br><span class="b">LINK</span></h2>'
       + cards([(0, '✓', 'Link de afiliado')]))
V12 = ('<h2><span class="w">PUBLICA NOS</span><br><span class="b">GRUPOS</span></h2>'
       + cards([(0, '✓', 'Instagram'), (0, '✓', 'Facebook'), (0, '✓', 'Grupos')]))
V13 = ('<h2><span class="w">VOCÊ APROVEITA</span><br><span class="b">A FESTA</span></h2>')
V14 = ('<h2><span class="w">E SÓ CONFERE</span><br><span class="b">O PAINEL</span></h2>'
       f'<div class="phone"><div class="scr" style="background-image:url({P_CEL})"></div></div><div class="tag">IMAGEM ILUSTRATIVA</div>')
V15 = ('<h1><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>')
V16 = ('<h1><span class="w">QUER TESTAR?</span></h1><div class="cta">LINK NA BIO</div>'
       '<div class="note">ou mande <b>“QUERO”</b> no Direct<br><b>sistemaafiliado.com.br/assinar</b></div>')

# Trechos da narração: (início em s, legenda de 2 a 8 palavras, visual).
# Inícios das palavras do reconhecimento (palavras.json, áudio de 24,6 s).
TRECHOS = [
    (0.00,  'Fim de ano é época de festa,', V1),
    (1.60,  'e o grupo continua querendo oferta.', V2),
    (3.92,  'Você some do celular pra aproveitar,', V3),
    (5.54,  'e o grupo para.', V4),
    (6.98,  'Aí a venda vai pra quem', V5),
    (8.06,  'continuou postando.', V6),
    (9.64,  'O Sistema de Afiliados', V7),
    (10.60, 'posta por você,', V8),
    (11.54, 'vinte e quatro horas.', V9),
    (13.34, 'Ele busca a oferta,', V10),
    (14.62, 'gera o seu link', V11),
    (15.20, 'e publica nos grupos.', V12),
    (17.06, 'Você aproveita a festa', V13),
    (18.18, 'e confere o painel depois.', V14),
    (20.08, 'Teste grátis por 7 dias.', V15),
    (22.22, 'Link na bio ou mande', V16),
    (23.40, 'quero no direct.', V16),
]
END_NARR = 24.00
TAIL = 1.2
TOTAL = round(END_NARR + TAIL, 2)
START = [t[0] for t in TRECHOS]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, (_, cap, vis) in enumerate(TRECHOS, 1):
        html = page(vis, cap)
        pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{TMP}/c{i}.png')
    b.close()

ends = START[1:] + [TOTAL]
clips = []
for i, (s0, s1) in enumerate(zip(START, ends), 1):
    d = round(s1 - s0, 2); n = int(round(d * 30))
    fade = ',fade=t=in:st=0:d=0.2' if i == 1 else ''
    dst = f'{TMP}/k{i}.mp4'; tmp = f'{TMP}/k{i}_tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{TMP}/c{i}.png',
                    '-filter_complex', f"[0:v]zoompan=z='1+0.0006*on':d={n}:s=1080x1920:fps=30,format=yuv420p{fade}[v]",
                    '-map', '[v]', '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                    '-profile:v', 'main', '-level', '4.0', '-pix_fmt', 'yuv420p', '-r', '30', tmp], check=True)
    os.replace(tmp, dst)
    clips.append(dst)
open(f'{TMP}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in clips))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt', '-c', 'copy', f'{OUT}/video_sem_audio_tmp.mp4'], check=True)
os.replace(f'{OUT}/video_sem_audio_tmp.mp4', f'{OUT}/video_sem_audio.mp4')
print('total', TOTAL, 'clips', len(clips))
