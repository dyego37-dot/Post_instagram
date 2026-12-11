# Reel com voz do @sistemaafiliados para 12/12/2026 (20h). Tema: postou oferta sem o seu link.
# Base: reel_sistema_celular_trava.py. Tempos das palavras: words.json (faster-whisper, sobre narr_n.wav).
import base64, os, subprocess, shutil, json
from playwright.sync_api import sync_playwright

DAY = '2026-12-12'
OUT = f'posts/{DAY}-reel-voz'; TMP = f'{OUT}/cenas'; os.makedirs(TMP, exist_ok=True)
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
.r{color:#ff4d5e;text-shadow:0 0 26px rgba(255,60,80,.6)}
.stack{margin-top:56px;display:flex;flex-direction:column;gap:24px;width:100%}
.card{display:flex;align-items:center;gap:26px;padding:28px 38px;border-radius:26px;font-size:50px;font-weight:700;text-align:left;border:2px solid rgba(60,150,255,.6);background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.3));box-shadow:0 0 30px rgba(40,130,255,.2)}
.card.bad{border-color:rgba(255,77,94,.85);background:linear-gradient(90deg,rgba(120,20,30,.45),rgba(30,8,12,.4));box-shadow:0 0 30px rgba(255,60,80,.25)}
.ic{flex:none;width:72px;height:72px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;box-shadow:0 0 22px rgba(40,140,255,.7)}
.bad .ic{background:#ff4d5e;box-shadow:0 0 22px rgba(255,60,80,.7)}
.phone{margin-top:50px;width:620px;height:900px;border-radius:56px;background:#0b0f19;border:3px solid rgba(90,170,255,.8);padding:16px;box-shadow:0 0 60px rgba(40,140,255,.45)}
.phone .scr{width:100%;height:100%;border-radius:42px;background-size:cover;background-position:top center;background-color:#eef3fb}
.tag{margin-top:40px;font-size:30px;font-weight:600;color:#9fb3d6;letter-spacing:1px;border:1px solid rgba(90,150,255,.4);padding:10px 20px;border-radius:14px;background:rgba(10,20,45,.7)}
.cta{margin-top:50px;padding:38px 56px;border-radius:30px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:58px;font-weight:800;box-shadow:0 0 50px rgba(40,140,255,.7)}
.note{margin-top:40px;font-size:38px;font-weight:600;color:#c3d3ee;text-transform:none;line-height:1.35}
.note b{color:#fff}
.cap{position:absolute;left:60px;right:60px;bottom:200px;padding:30px 36px;border-radius:24px;background:rgba(0,0,0,.72);border:2px solid rgba(47,140,255,.45);font-size:46px;font-weight:700;line-height:1.25;text-align:center;text-transform:none;color:#fff;z-index:5}
"""
def page(inner, cap):
    cap_html = f'<div class="cap">{cap}</div>' if cap else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("LOGO", LOGO)}</style></head><body>'
            f'<div class="glow"></div><div class="dots"></div><svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo"></div>{inner}</div>{cap_html}</body></html>')
def cards(items):
    return '<div class="stack">' + ''.join(f'<div class="card{" bad" if b else ""}"><div class="ic">{i}</div>{t}</div>' for b, i, t in items) + '</div>'

TELAS = {
 'Q': '<h2><span class="w">VOCÊ JÁ POSTOU</span><br><span class="w">UMA OFERTA</span><br><span class="r">SEM O SEU LINK?</span></h2>',
 'ACONT': '<h1 style="font-size:150px"><span class="r">ACONTECE.</span></h1>',
 'STEPS1': '<h2><span class="w">O JEITO ANTIGO</span></h2>' + cards([(0,'1','Copia a oferta')]),
 'STEPS2': '<h2><span class="w">O JEITO ANTIGO</span></h2>' + cards([(0,'1','Copia a oferta'),(0,'2','Cola no grupo')]),
 'STEPS3': '<h2><span class="w">O JEITO ANTIGO</span></h2>' + cards([(0,'1','Copia a oferta'),(0,'2','Cola no grupo'),(1,'!','Seu link fica de fora')]),
 'LOST': '<h2><span class="w">SEM A SUA</span><br><span class="r">COMISSÃO</span></h2>',
 'SIS1': '<h2><span class="w">O SISTEMA</span><br><span class="b">FAZ ISSO PRA VOCÊ</span></h2>' + cards([(0,'✓','Busca a oferta')]),
 'SIS2': '<h2><span class="w">O SISTEMA</span><br><span class="b">FAZ ISSO PRA VOCÊ</span></h2>' + cards([(0,'✓','Busca a oferta'),(0,'✓','Gera o seu link')]),
 'SIS3': '<h2><span class="w">O SISTEMA</span><br><span class="b">FAZ ISSO PRA VOCÊ</span></h2>' + cards([(0,'✓','Busca a oferta'),(0,'✓','Gera o seu link'),(0,'✓','Monta a mensagem pronta')]),
 'H24': '<h1 style="font-size:140px"><span class="w">24 HORAS</span><br><span class="b">POR DIA</span></h1>',
 'PAINEL': '<h2><span class="w">VOCÊ SÓ USA</span><br><span class="b">O CELULAR PRA CONFERIR</span></h2>'
           f'<div class="phone"><div class="scr" style="background-image:url({P_CEL})"></div></div><div class="tag">IMAGEM ILUSTRATIVA</div>',
 'TESTE': '<h1 style="font-size:110px"><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>',
 'CTA': '<h1 style="font-size:110px"><span class="w">QUER TESTAR?</span></h1><div class="cta">LINK NA BIO</div>'
        '<div class="note">ou mande <b>QUERO</b> no Direct</div>',
}

# (início em s, legenda 2-8 palavras, tela). Início = primeira palavra do trecho em words.json.
CH = [
 (0.00,  'Você já postou uma oferta', 'Q'),
 (2.06,  'no grupo e esqueceu o seu link?', 'Q'),
 (3.64,  'Acontece.', 'ACONT'),
 (4.66,  'Você copia a oferta,', 'STEPS1'),
 (6.02,  'cola no grupo, e o link', 'STEPS2'),
 (7.02,  'de afiliado fica de fora.', 'STEPS3'),
 (8.96,  'Aí essa venda fica sem a sua comissão.', 'LOST'),
 (11.32, 'O sistema de afiliados busca a', 'SIS1'),
 (12.84, 'oferta, gera o seu link e', 'SIS2'),
 (14.32, 'monta a mensagem pronta.', 'SIS3'),
 (16.00, 'Depois posta nos seus grupos', 'H24'),
 (17.26, 'no horário certo, vinte e quatro', 'H24'),
 (18.68, 'horas por dia.', 'H24'),
 (20.26, 'E você confere tudo no painel,', 'PAINEL'),
 (21.80, 'sem copiar nada na mão.', 'PAINEL'),
 (23.66, 'Teste grátis por 7 dias.', 'TESTE'),
 (25.78, 'Link na bio ou mande quero no direct.', 'CTA'),
]
TOTAL = 29.10   # narração (fim da fala ~27,7 s) + cauda de 1,4 s

# 1) desenhar as telas (PNG em tamanho final) para conferir antes do vídeo
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, (s, cap, key) in enumerate(CH, 1):
        pg.set_content(page(TELAS[key], cap)); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{TMP}/c{i:02d}.png')
    # story: tela 1 sem legenda, com faixas de topo e rodapé
    pg.set_content(page(TELAS['Q'], '').replace('<body>',
        '<body><div style="position:absolute;top:760px;left:0;right:0;text-align:center;font-size:58px;font-weight:800;color:#fff;z-index:9;text-shadow:0 4px 18px rgba(0,0,0,.7)">POST NOVO NO PERFIL 👆</div>'
        '<div style="position:absolute;bottom:250px;left:0;right:0;text-align:center;font-size:44px;font-weight:700;color:#3aa0ff;z-index:9;text-shadow:0 0 20px rgba(40,140,255,.6)">TESTE 7 DIAS GRÁTIS — LINK NA BIO</div>'))
    pg.wait_for_timeout(300); pg.screenshot(path=f'{OUT}/story.jpg', type='jpeg', quality=92)
    b.close()
print('telas desenhadas')
