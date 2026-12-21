# Reel com voz do Sistema de Afiliados, 22/12/2026 (tema: "Sua página do Facebook fica sem oferta nova?").
# Modelo: reel_sistema_2026-12-21.py (e reel_sistema_celular_trava.py). Narração local (Piper, voz faber pt_BR).
# Passos: 1) PNG de cada trecho (1080x1920)  2) um clipe por trecho (zoompan)  3) concat sem recodificar.
# O story deste dia publica o PRÓPRIO reel_final.mp4 (regra do Dyego, 20/12/2026): não há story.jpg.
import base64, os, subprocess
from playwright.sync_api import sync_playwright

DIA = '2026-12-22'
OUT = f'posts/{DIA}-reel-voz'
TMP = f'{OUT}/cenas'
os.makedirs(TMP, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png', 'rb').read()).decode()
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

V1 = ('<h2><span class="w">SUA PÁGINA DO</span><br><span class="w">FACEBOOK FICA</span><br>'
      '<span class="r">SEM OFERTA NOVA?</span></h2>')
V2 = ('<h2><span class="w">VOCÊ POSTA NO</span><br><span class="w">INSTAGRAM,</span><br><span class="r">MAS O FACEBOOK</span><br><span class="r">FICA PARADO</span></h2>'
      + cards([(1, '✕', 'Instagram em dia'), (1, '✕', 'Facebook esquecido')]))
V3 = ('<h2><span class="w">PUBLICAR A MESMA</span><br><span class="w">OFERTA EM CADA</span><br>'
      '<span class="w">CANAL</span><br><span class="r">TOMA O SEU DIA</span></h2>')
V4 = ('<h2><span class="w">O SISTEMA BUSCA</span><br><span class="w">A OFERTA,</span><br><span class="b">GERA O SEU LINK</span></h2>'
      + cards([(0, '✓', 'Busca a oferta'), (0, '✓', 'Gera o seu link'), (0, '✓', 'Monta a mensagem')]))
V5 = ('<h2><span class="w">PUBLICA NO INSTAGRAM</span><br><span class="w">E NO FACEBOOK</span><br>'
      '<span class="b">AO MESMO TEMPO</span></h2>'
      + cards([(0, '✓', 'Instagram'), (0, '✓', 'Facebook'), (0, '✓', 'Grupos, 24 horas')]))
V6 = ('<h2><span class="w">VOCÊ SÓ CONFERE</span><br><span class="b">O PAINEL</span></h2>'
      + cards([(0, '✓', 'Cada publicação'), (0, '✓', 'Cada clique'), (0, '✓', 'Cada canal')]))
V7 = '<h1><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>'
V8 = ('<h1><span class="w">QUER TESTAR?</span></h1><div class="cta">LINK NA BIO</div>'
      '<div class="note">ou mande <b>“QUERO”</b> no Direct<br><b>sistemaafiliado.com.br/assinar</b></div>')

# Trechos da narração, na ordem exata do roteiro.txt: (texto da legenda, visual).
TRECHOS = [
    ('Sua página do Facebook fica sem oferta nova?', V1),
    ('Você posta no Instagram, mas o Facebook fica parado.', V2),
    ('Publicar a mesma oferta em cada canal toma o seu dia.', V3),
    ('O Sistema de Afiliados busca a oferta, gera o seu link e monta a mensagem.', V4),
    ('Depois publica no Instagram e no Facebook ao mesmo tempo, e nos grupos, vinte e quatro horas por dia.', V5),
    ('Você só confere o painel de vez em quando.', V6),
    ('Teste grátis por sete dias.', V7),
    ('Link na bio ou mande quero no direct.', V8),
]
# início de cada trecho (s): pausas da narração (silencedetect), ver cenas/silencios.txt
START = [0.00, 2.65, 5.92, 8.90, 13.41, 19.11, 21.57, 23.78]
END_NARR = 26.42
TAIL = 1.2
TOTAL = round(END_NARR + TAIL, 2)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, (cap, vis) in enumerate(TRECHOS, 1):
        pg.set_content(page(vis, cap)); pg.wait_for_timeout(300)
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
