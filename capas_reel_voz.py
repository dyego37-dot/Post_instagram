# Capas dos Reels com voz do @sistemaafiliados no MODELO PADRÃO (igual capa_0812):
# logo grande no topo, título grande no meio (branco + azul), frase menor embaixo, brilho azul e ondas.
# Uso: acrescente o dia em CAPAS e rode: python3 capas_reel_voz.py AAAA-MM-DD  (só refaz esse dia)
import base64, sys
from playwright.sync_api import sync_playwright
LOGO='data:image/png;base64,'+base64.b64encode(open('logo_t.png','rb').read()).decode()
WAVES=''.join(f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
CSS="""*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 42%,rgba(20,90,220,.35) 0%,rgba(5,20,60,.25) 45%,transparent 75%),radial-gradient(circle at 100% 0%,rgba(30,120,255,.35),transparent 30%),radial-gradient(circle at 0% 100%,rgba(30,120,255,.25),transparent 30%)}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:300px}
.wrap{position:relative;height:100%;padding:160px 70px 220px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:520px;height:340px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
.w{background:linear-gradient(180deg,#ffffff 0%,#dfe6f0 55%,#9aa6b8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 6px rgba(0,0,0,.6))}
.b{background:linear-gradient(180deg,#5ec2ff 0%,#2b8cff 50%,#1560e8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(40,140,255,.55))}
h1{font-weight:700;font-size:96px;line-height:1.02;letter-spacing:-1px}
.mid{margin:auto 0;padding-top:40px;width:100%}
.sub{font-size:36px;font-weight:500;color:#c3d3ee;margin-top:36px;text-transform:none}""".replace('LOGO',LOGO)
CAPAS={
 '2026-12-07':('<span class="w">QUEM PEDE LINK</span><br><span class="w">NO DIRECT</span><br><span class="b">E SOME?</span>','antes de você responder?'),
 '2026-12-08':('<span class="w">VOCÊ ABRE</span><br><span class="w">3 LOJAS SÓ PRA</span><br><span class="b">ACHAR UMA OFERTA?</span>','Shopee, Mercado Livre, Magalu…'),
 '2026-12-09':('<span class="w">SEU GRUPO RECEBE</span><br><span class="w">OFERTA COM PREÇO</span><br><span class="b">QUE JÁ MUDOU?</span>','quando clicam, o preço é outro?'),
}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for dia,(t,s) in CAPAS.items():
        if len(sys.argv)>1 and dia not in sys.argv[1:]: continue
        pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div><svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg><div class="wrap"><div class="logo"></div><div class="mid"><h1>{t}</h1><div class="sub">{s}</div></div></div></body></html>')
        pg.wait_for_timeout(400); pg.screenshot(path=f'posts/{dia}-reel-voz/capa.jpg',type='jpeg',quality=92); print('ok',dia)
    b.close()
