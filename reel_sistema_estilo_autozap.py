# Rascunho: Reel do Sistema de Afiliados no estilo dos Reels AutoZap (cenas de texto grande,
# cartões de problema, passo a passo, teste grátis no fim). Sem números inventados.
import base64, os, subprocess
from playwright.sync_api import sync_playwright

OUT = 'posts/rascunho-sistema-estilo-autozap'
TMP = os.path.join(OUT, 'cenas'); os.makedirs(TMP, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png','rb').read()).decode()
WAVES = ''.join(f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 75% 40% at 50% 40%,rgba(20,90,220,.40),rgba(5,20,60,.25) 50%,transparent 80%)}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:420px}
.wrap{position:relative;height:100%;padding:170px 70px 300px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:300px;height:200px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
h1{font-weight:800;font-size:124px;line-height:1.0;letter-spacing:-2px;margin-top:40px}
h2{font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-1px;margin-top:40px}
.w{color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.b{color:#3aa0ff;text-shadow:0 0 28px rgba(40,140,255,.7)}
.r{color:#ff4d5e;text-shadow:0 0 26px rgba(255,60,80,.6)}
.stack{margin-top:60px;display:flex;flex-direction:column;gap:26px;width:100%}
.card{display:flex;align-items:center;gap:28px;padding:30px 40px;border-radius:26px;font-size:50px;font-weight:700;text-align:left;border:2px solid rgba(60,150,255,.6);background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.3));box-shadow:0 0 30px rgba(40,130,255,.2)}
.card.bad{border-color:rgba(255,77,94,.85);background:linear-gradient(90deg,rgba(120,20,30,.45),rgba(30,8,12,.4));box-shadow:0 0 30px rgba(255,60,80,.25)}
.ic{flex:none;width:76px;height:76px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800;box-shadow:0 0 22px rgba(40,140,255,.7)}
.bad .ic{background:#ff4d5e;box-shadow:0 0 22px rgba(255,60,80,.7)}
.tag{margin-top:50px;font-size:34px;font-weight:600;color:#9fb3d6;letter-spacing:1px;border:1px solid rgba(90,150,255,.4);padding:10px 22px;border-radius:14px;background:rgba(10,20,45,.7)}
.pill{margin-top:44px;display:flex;gap:22px;flex-wrap:wrap;justify-content:center}
.pill span{padding:22px 34px;border-radius:40px;font-size:44px;font-weight:700;border:2px solid #2f8cff;background:rgba(47,140,255,.18);box-shadow:0 0 22px rgba(40,140,255,.35)}
.phone{margin-top:50px;width:620px;border-radius:60px;border:3px solid rgba(90,170,255,.85);background:#0b0f19;padding:24px;box-shadow:0 0 70px rgba(40,140,255,.45)}
.msg{background:#16202f;border-radius:24px;padding:24px 28px;font-size:40px;font-weight:600;text-align:left;text-transform:none;margin-top:18px;border:1px solid rgba(90,150,255,.3)}
.msg small{display:block;font-size:24px;color:#7f97c4;margin-bottom:8px;text-transform:uppercase;letter-spacing:1px}
.bars{margin-top:60px;display:flex;gap:50px;align-items:flex-end;height:520px}
.bar{width:170px;border-radius:18px 18px 6px 6px;background:linear-gradient(180deg,#5ec2ff,#1560e8);box-shadow:0 0 30px rgba(40,140,255,.6);position:relative}
.bar span{position:absolute;bottom:-64px;left:-30px;right:-30px;font-size:30px;font-weight:700;color:#9fb3d6}
.cta{margin-top:60px;padding:40px 60px;border-radius:30px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:60px;font-weight:800;box-shadow:0 0 50px rgba(40,140,255,.7)}
.note{margin-top:46px;font-size:40px;font-weight:600;color:#c3d3ee;text-transform:none;line-height:1.35}
.note b{color:#fff}
"""

def page(inner):
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("LOGO", LOGO)}</style></head><body>'
            f'<div class="glow"></div><svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo"></div>{inner}</div></body></html>')

def stack(items):
    out = '<div class="stack">'
    for bad, icon, text in items:
        out += f'<div class="card{" bad" if bad else ""}"><div class="ic">{icon}</div>{text}</div>'
    return out + '</div>'

S = []  # (duration_seconds, html)
S.append((2.5, page('<h1><span class="w">VOCÊ AINDA</span><br><span class="r">POSTA NA MÃO?</span></h1>'
  + stack([(1,'✕','Copia o link'),(1,'✕','Cola no grupo'),(1,'✕','Escreve a mensagem')]))))
S.append((3, page('<h2><span class="w">CADA OFERTA</span><br><span class="r">VIRA UMA TAREFA</span></h2>'
  + stack([(1,'✕','Abrir a loja'),(1,'✕','Gerar o seu link'),(1,'✕','Escrever e postar')]))))
S.append((3, page('<h2><span class="w">O SISTEMA</span><br><span class="b">BUSCA A OFERTA</span></h2>'
  + stack([(0,'🔍','Ofertas que ele achou'),(0,'✓','Só as que combinam com você')]) + '<div class="tag">IMAGEM ILUSTRATIVA</div>')))
S.append((3, page('<h2><span class="w">CONFERE SE O PRODUTO</span><br><span class="b">AINDA ESTÁ NA LOJA</span></h2>'
  + stack([(0,'✓','Produto disponível: posta'),(1,'✕','Esgotado: não manda oferta morta')]))))
S.append((3, page('<h2><span class="w">GERA O SEU</span><br><span class="b">LINK DE AFILIADO</span></h2>'
  + stack([(0,'🔗','Link com a sua conta, em cada oferta')]) + '<div class="note">Você não copia e cola link na mão.</div>')))
S.append((3, page('<h2><span class="w">POSTA NOS GRUPOS</span><br><span class="b">24 HORAS</span></h2>'
  + '<div class="pill"><span>WhatsApp</span><span>Telegram</span><span>Instagram</span></div>'
  + '<div class="phone"><div class="msg"><small>Grupo 1</small>Oferta da hora, com o seu link</div>'
  + '<div class="msg"><small>Grupo 2</small>Oferta da hora, com o seu link</div></div>')))
S.append((3, page('<h2><span class="w">VOCÊ VÊ CADA</span><br><span class="b">CLIQUE E VENDA</span></h2>'
  + '<div class="bars"><div class="bar" style="height:300px"><span>WhatsApp</span></div>'
  + '<div class="bar" style="height:420px"><span>Telegram</span></div>'
  + '<div class="bar" style="height:360px"><span>Instagram</span></div></div>'
  + '<div class="tag">IMAGEM ILUSTRATIVA</div>')))
S.append((3, page('<h2><span class="w">CONFIGURA UMA VEZ</span><br><span class="b">E SEGUE NO CELULAR</span></h2>'
  + stack([(0,'1','Liga o sistema no computador'),(0,'2','Depois acompanha pelo celular')]))))
S.append((4, page('<h1><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>'
  + '<div class="cta">LINK NA BIO</div>'
  + '<div class="note">ou mande <b>“QUERO”</b> no Direct<br><b>sistemaafiliado.com.br/assinar</b></div>')))

from PIL import Image
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width':1080,'height':1920})
    for i,(d,html) in enumerate(S,1):
        pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{TMP}/c{i:02d}.png')
    b.close()

# clips with slow zoom, then xfade chain
ins=[]; fl=[]
for i,(d,_) in enumerate(S,1):
    n=int(round(d*30))
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',f'{TMP}/c{i:02d}.png','-t',str(d),
      '-vf',f"zoompan=z='1+0.0008*on':d={n}:s=1080x1920:fps=30,format=yuv420p",
      '-c:v','libx264','-preset','veryfast','-profile:v','main','-level','4.0','-pix_fmt','yuv420p','-r','30',f'{TMP}/v{i:02d}.mp4'],check=True)
    ins+=['-i',f'{TMP}/v{i:02d}.mp4']
X=0.4; parts=[]; prev='[0:v]'; off=0.0; acc=S[0][0]
for k in range(1,len(S)):
    off=acc-X
    parts.append(f"{prev}[{k}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[x{k}]")
    prev=f'[x{k}]'; acc+=S[k][0]-X
total=acc
fc=';'.join(parts)
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map',prev,'-an',
  '-c:v','libx264','-preset','veryfast','-profile:v','main','-level','4.0','-pix_fmt','yuv420p','-r','30','-movflags','+faststart',f'{OUT}/video_sem_som.mp4'],check=True)
print('duracao', round(total,2))
Image.open(f'{TMP}/c01.png').convert('RGB').resize((540,960)).save(f'{OUT}/capa.jpg',quality=88)
