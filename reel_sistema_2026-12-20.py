# Reel com voz do Sistema de Afiliados, 20/12/2026 (tema: "Você abre o celular e não sabe o que postar hoje?").
# Modelo: reel_sistema_2026-12-19.py (que segue reel_sistema_celular_trava.py). Narração local (Piper, voz faber pt_BR),
# legendas por trecho. Passos: 1) PNG de cada trecho (1080x1920)  2) um clipe por trecho (zoompan)  3) concat sem recodificar.
import base64, os, subprocess
from playwright.sync_api import sync_playwright

DIA = '2026-12-20'
OUT = f'posts/{DIA}-reel-voz'
TMP = f'{OUT}/cenas'
os.makedirs(TMP, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png', 'rb').read()).decode()
P_CEL = 'data:image/png;base64,' + base64.b64encode(open('prints_sistema/painel-cel.png', 'rb').read()).decode()
WAVES = ''.join(f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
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
.phone{margin-top:50px;width:620px;height:800px;border-radius:56px;background:#0b0f19;border:3px solid rgba(90,170,255,.8);padding:16px;box-shadow:0 0 60px rgba(40,140,255,.45)}
.phone .scr{width:100%;height:100%;border-radius:42px;background-size:cover;background-position:top center;background-color:#eef3fb}
.tag{margin-top:22px;font-size:30px;font-weight:600;color:#9fb3d6;letter-spacing:1px;border:1px solid rgba(90,150,255,.4);padding:10px 20px;border-radius:14px;background:rgba(10,20,45,.7)}
.cta{margin-top:50px;padding:38px 56px;border-radius:30px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:58px;font-weight:800;box-shadow:0 0 50px rgba(40,140,255,.7)}
.note{margin-top:40px;font-size:38px;font-weight:600;color:#c3d3ee;text-transform:none;line-height:1.35}
.note b{color:#fff}
.cap{position:absolute;left:60px;right:60px;bottom:200px;padding:30px 36px;border-radius:24px;background:rgba(0,0,0,.72);border:2px solid rgba(47,140,255,.45);font-size:46px;font-weight:700;line-height:1.25;text-align:center;text-transform:none;color:#fff;z-index:5}
.top{position:absolute;top:70px;left:0;right:0;text-align:center;font-size:46px;font-weight:800;color:#fff}
.top span{padding:18px 30px;border-radius:40px;border:2px solid #3aa0ff;background:rgba(10,30,70,.8)}
.foot{position:absolute;left:60px;right:60px;bottom:150px;text-align:center;font-size:44px;font-weight:800;padding:30px;border-radius:30px;background:linear-gradient(180deg,#3aa0ff,#1560e8);box-shadow:0 0 50px rgba(40,140,255,.7)}
"""

def page(inner, cap=None, extra=''):
    capdiv = f'<div class="cap">{cap}</div>' if cap else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="glow"></div><div class="dots"></div><svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo" style="background-image:url({LOGO})"></div>{inner}</div>{capdiv}{extra}</body></html>')

def cards(items):
    return '<div class="stack">' + ''.join(f'<div class="card{" bad" if b else ""}"><div class="ic">{i}</div>{t}</div>' for b, i, t in items) + '</div>'

V1 = '<h2><span class="w">VOCÊ ABRE O</span><br><span class="w">CELULAR E NÃO</span><br><span class="r">SABE O QUE</span><br><span class="r">POSTAR HOJE?</span></h2>'
V2 = ('<h2><span class="w">PROCURA A OFERTA,</span><br><span class="r">VÊ SE COMBINA</span><br><span class="r">E PERDE A MANHÃ</span></h2>'
      + cards([(1, '1', 'Procura a oferta'), (1, '2', 'Vê se combina com o grupo'), (1, '3', 'Perde a manhã')]))
V3 = '<h2><span class="w">O SISTEMA</span><br><span class="w">ESCOLHE A OFERTA</span><br><span class="b">PELO NICHO</span><br><span class="b">DE CADA GRUPO</span></h2>'
V4 = ('<h2><span class="w">GERA O SEU LINK</span><br><span class="w">E MONTA</span><br><span class="b">A MENSAGEM</span></h2>'
      + cards([(0, '✓', 'Gera o seu link'), (0, '✓', 'Monta a mensagem')]))
V5 = ('<h2><span class="w">POSTA SOZINHO</span><br><span class="b">24 HORAS POR DIA</span></h2>'
      + cards([(0, '✓', 'Nos seus grupos')]))
V6 = (f'<h2><span class="w">VOCÊ SÓ CONFERE</span><br><span class="b">O PAINEL</span></h2>'
      f'<div class="phone"><div class="scr" style="background-image:url({P_CEL})"></div></div><div class="tag">IMAGEM ILUSTRATIVA</div>')
V7 = '<h1><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>'
V8 = ('<h1><span class="w">QUER TESTAR?</span></h1><div class="cta">LINK NA BIO</div>'
      '<div class="note">ou mande <b>“QUERO”</b> no Direct<br><b>sistemaafiliado.com.br/assinar</b></div>')

# Trechos da narração, na ordem: (texto da legenda, visual). Um por frase da narração.
TRECHOS = [
    ('Você abre o celular e não sabe o que postar hoje?', V1),
    ('Procura oferta, vê se combina com cada grupo e perde a manhã.', V2),
    ('O Sistema de Afiliados escolhe a oferta pelo nicho de cada grupo.', V3),
    ('Ele gera o seu link e monta a mensagem.', V4),
    ('Depois posta nos seus grupos vinte e quatro horas por dia.', V5),
    ('Você só confere o painel pra ver o que saiu.', V6),
    ('Teste grátis por 7 dias.', V7),
    ('Link na bio ou mande quero no direct.', V8),
]
# início de cada trecho (s), pelas pausas da narração (silencedetect, voz faber pt_BR)
START = [0.00, 3.04, 6.63, 10.27, 12.62, 15.95, 18.36, 20.56]
END_NARR = 22.78
TAIL = 1.2
TOTAL = round(END_NARR + TAIL, 2)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, (cap, vis) in enumerate(TRECHOS, 1):
        pg.set_content(page(vis, cap)); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{TMP}/c{i}.png')
    # story = 1ª cena com "POST NOVO NO PERFIL" e rodapé de teste (sem legenda)
    story_extra = ('<div class="top"><span>POST NOVO NO PERFIL 👆</span></div>'
                   '<div class="foot">TESTE 7 DIAS GRÁTIS — LINK NA BIO</div>')
    pg.set_content(page(V1, None, story_extra)); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{OUT}/story.jpg', type='jpeg', quality=92)
    b.close()

# capa = 1ª cena em 540x960
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{TMP}/c1.png', '-q:v', '2', f'{OUT}/capa.jpg'], check=True)

ends = START[1:] + [END_NARR + TAIL]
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
