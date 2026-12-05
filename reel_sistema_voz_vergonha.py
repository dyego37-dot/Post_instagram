# Rascunho: Reel do Sistema de Afiliados com narração (voz Nassif) e legenda acompanhando a fala.
# Tema: "Você tem vergonha de vender pro seu grupo?"  Sem números inventados.
import base64, os, subprocess
from playwright.sync_api import sync_playwright
from PIL import Image

OUT='posts/rascunho-sistema-voz-vergonha'; TMP=f'{OUT}/cenas'; os.makedirs(TMP,exist_ok=True)
LOGO='data:image/png;base64,'+base64.b64encode(open('logo_t.png','rb').read()).decode()
WAVES=''.join(f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
CSS="""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 75% 40% at 50% 38%,rgba(20,90,220,.42),rgba(5,20,60,.25) 50%,transparent 80%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(90,150,255,.18) 1.5px,transparent 1.5px);background-size:44px 44px;opacity:.6}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:420px}
.wrap{position:relative;height:100%;padding:150px 70px 330px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:300px;height:200px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
h1{font-weight:800;font-size:120px;line-height:1.0;letter-spacing:-2px;margin-top:40px}
h2{font-weight:800;font-size:92px;line-height:1.03;letter-spacing:-1px;margin-top:40px}
.w{color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.b{color:#3aa0ff;text-shadow:0 0 28px rgba(40,140,255,.7)}
.r{color:#ff4d5e;text-shadow:0 0 26px rgba(255,60,80,.6)}
.stack{margin-top:56px;display:flex;flex-direction:column;gap:24px;width:100%}
.card{display:flex;align-items:center;gap:26px;padding:28px 38px;border-radius:26px;font-size:46px;font-weight:700;text-align:left;border:2px solid rgba(60,150,255,.6);background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.3));box-shadow:0 0 30px rgba(40,130,255,.2)}
.card.bad{border-color:rgba(255,77,94,.85);background:linear-gradient(90deg,rgba(120,20,30,.45),rgba(30,8,12,.4));box-shadow:0 0 30px rgba(255,60,80,.25)}
.ic{flex:none;width:72px;height:72px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;box-shadow:0 0 22px rgba(40,140,255,.7)}
.bad .ic{background:#ff4d5e;box-shadow:0 0 22px rgba(255,60,80,.7)}
.msgbox{margin-top:56px;width:100%;border-radius:30px;border:2px solid rgba(90,170,255,.7);background:#0b1426;padding:40px 44px;text-align:left;box-shadow:0 0 50px rgba(40,140,255,.35)}
.msgbox .lab{font-size:28px;color:#7f97c4;letter-spacing:2px}
.msgbox .l{font-size:40px;font-weight:600;text-transform:none;margin-top:18px;color:#e6eefc;line-height:1.35}
.msgbox .ok{margin-top:22px;font-size:36px;color:#3aa0ff;font-weight:700}
.pill{margin-top:50px;display:flex;gap:20px;flex-wrap:wrap;justify-content:center}
.pill span{padding:20px 32px;border-radius:40px;font-size:42px;font-weight:700;border:2px solid #2f8cff;background:rgba(47,140,255,.18);box-shadow:0 0 22px rgba(40,140,255,.35)}
.panel{margin-top:56px;width:100%;border-radius:30px;border:2px solid rgba(90,170,255,.7);background:#0b1426;padding:44px;box-shadow:0 0 50px rgba(40,140,255,.35)}
.bars{display:flex;gap:40px;align-items:flex-end;height:420px;margin-top:20px}
.bar{flex:1;border-radius:16px 16px 6px 6px;background:linear-gradient(180deg,#5ec2ff,#1560e8);box-shadow:0 0 26px rgba(40,140,255,.6);position:relative}
.bar span{position:absolute;bottom:-58px;left:-20px;right:-20px;font-size:28px;font-weight:700;color:#9fb3d6}
.tag{margin-top:40px;font-size:30px;font-weight:600;color:#9fb3d6;letter-spacing:1px;border:1px solid rgba(90,150,255,.4);padding:10px 20px;border-radius:14px;background:rgba(10,20,45,.7)}
.cta{margin-top:50px;padding:38px 56px;border-radius:30px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:58px;font-weight:800;box-shadow:0 0 50px rgba(40,140,255,.7)}
.note{margin-top:40px;font-size:38px;font-weight:600;color:#c3d3ee;text-transform:none;line-height:1.35}
.note b{color:#fff}
.cap{position:absolute;left:60px;right:60px;bottom:200px;padding:30px 36px;border-radius:24px;background:rgba(0,0,0,.72);border:2px solid rgba(47,140,255,.45);font-size:46px;font-weight:700;line-height:1.25;text-align:center;text-transform:none;color:#fff;z-index:5}
"""
def page(inner, cap):
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("LOGO",LOGO)}</style></head><body>'
            f'<div class="glow"></div><div class="dots"></div><svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div class="logo"></div>{inner}</div><div class="cap">{cap}</div></body></html>')
def cards(items):
    return '<div class="stack">'+''.join(f'<div class="card{" bad" if b else ""}"><div class="ic">{i}</div>{t}</div>' for b,i,t in items)+'</div>'

S=[]  # (audio, html, caption)
S.append(('s1', page('<h1><span class="w">VOCÊ TEM VERGONHA</span><br><span class="r">DE VENDER PRO</span><br><span class="w">SEU GRUPO?</span></h1>',
  'Você tem vergonha de vender para o seu grupo?')))
S.append(('s2', page('<h2><span class="w">MUITA GENTE</span><br><span class="r">POSTA DE QUALQUER JEITO</span></h2>'
  + cards([(1,'✕','Mensagem jogada no grupo'),(1,'✕','Oferta sem organização')]),
  'Muita gente posta a oferta de qualquer jeito e nem se sente à vontade.')))
S.append(('s3', page('<h2><span class="w">O SISTEMA</span><br><span class="b">MONTA A MENSAGEM</span></h2>'
  '<div class="msgbox"><div class="lab">MENSAGEM PRONTA</div><div class="l">Nome do produto + o seu link de afiliado</div><div class="ok">✓ Organizada e no seu padrão</div></div>'
  '<div class="tag">IMAGEM ILUSTRATIVA</div>',
  'O sistema monta uma mensagem clara, com o nome do produto e o seu link de afiliado.')))
S.append(('s4', page('<h2><span class="w">POSTA NOS GRUPOS</span><br><span class="b">24 HORAS</span></h2>'
  '<div class="pill"><span>WhatsApp</span><span>Telegram</span><span>Instagram</span></div>',
  'E posta sozinho nos grupos, vinte e quatro horas por dia.')))
S.append(('s5', page('<h2><span class="w">VOCÊ SÓ CONFERE</span><br><span class="b">NO PAINEL</span></h2>'
  '<div class="panel"><div class="bars"><div class="bar" style="height:150px"><span>WhatsApp</span></div>'
  '<div class="bar" style="height:260px"><span>Telegram</span></div><div class="bar" style="height:200px"><span>Instagram</span></div></div></div>'
  '<div class="tag">IMAGEM ILUSTRATIVA</div>',
  'Você só confere o resultado no painel, quando quiser.')))
S.append(('s6', page('<h1><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>'
  '<div class="cta">LINK NA BIO</div>'
  '<div class="note">ou mande <b>“QUERO”</b> no Direct<br><b>sistemaafiliado.com.br/assinar</b></div>',
  'Teste grátis por sete dias. Link na bio, ou mande QUERO no Direct.')))

from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    for i,(a,html) in enumerate(S,1):
        pg.set_content(html); pg.wait_for_timeout(300); pg.screenshot(path=f'{TMP}/c{i}.png')
    b.close()

durs=[]; clips=[]
for i,(a,_) in enumerate(S,1):
    ad=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{OUT}/vo/{a}.mp3'],capture_output=True,text=True).stdout)
    d=round(ad+0.7,2); durs.append(d); n=int(round(d*30))
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',str(d),'-i',f'{TMP}/c{i}.png','-i',f'{OUT}/vo/{a}.mp3',
      '-filter_complex',f"[0:v]zoompan=z='1+0.0006*on':d={n}:s=1080x1920:fps=30,format=yuv420p,fade=t=in:st=0:d=0.25[v];[1:a]apad,atrim=0:{d},afade=t=out:st={d-0.3:.2f}:d=0.3[a]",
      '-map','[v]','-map','[a]','-t',str(d),'-c:v','libx264','-preset','veryfast','-profile:v','main','-level','4.0','-pix_fmt','yuv420p','-r','30',
      '-c:a','aac','-b:a','160k',f'{TMP}/k{i}.mp4'],check=True)
    clips.append(f'{TMP}/k{i}.mp4')
open(f'{TMP}/list.txt','w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in clips))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{TMP}/list.txt','-c','copy',f'{OUT}/voz_sem_musica.mp4'],check=True)
total=sum(durs); print('duracao',round(total,2),durs)
Image.open(f'{TMP}/c1.png').convert('RGB').resize((540,960)).save(f'{OUT}/capa.jpg',quality=88)
