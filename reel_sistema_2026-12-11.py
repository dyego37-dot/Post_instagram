# Reel do Sistema de Afiliados (11/12/2026): tema "seu grupo para quando a bateria acaba".
# Narração Piper (voz pt_BR faber), legenda acompanhando a fala. Estilo do modelo reel_sistema_celular_trava.py.
import base64, os, subprocess
from playwright.sync_api import sync_playwright

OUT='posts/2026-12-11-reel-voz'; TMP=f'{OUT}/cenas'; os.makedirs(TMP,exist_ok=True)
VO=f'/home/claude/post_instagram/{OUT}/narracao.wav'
LOGO='data:image/png;base64,'+base64.b64encode(open('logo_t.png','rb').read()).decode()
P_CEL='data:image/png;base64,'+base64.b64encode(open('prints_sistema/painel-cel.png','rb').read()).decode()
WAVES=''.join(f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
CSS="""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 75% 40% at 50% 38%,rgba(20,90,220,.42),rgba(5,20,60,.25) 50%,transparent 80%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(90,150,255,.18) 1.5px,transparent 1.5px);background-size:44px 44px;opacity:.6}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:420px}
.wrap{position:relative;height:100%;padding:150px 70px 330px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:300px;height:200px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
h1{font-weight:800;font-size:124px;line-height:1.0;letter-spacing:-2px;margin-top:40px}
h2{font-weight:800;font-size:96px;line-height:1.03;letter-spacing:-1px;margin-top:40px}
.w{color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.b{color:#3aa0ff;text-shadow:0 0 28px rgba(40,140,255,.7)}
.r{color:#ff4d5e;text-shadow:0 0 26px rgba(255,60,80,.6)}
.stack{margin-top:56px;display:flex;flex-direction:column;gap:24px;width:100%}
.card{display:flex;align-items:center;gap:26px;padding:28px 38px;border-radius:26px;font-size:50px;font-weight:700;text-align:left;border:2px solid rgba(60,150,255,.6);background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.3));box-shadow:0 0 30px rgba(40,130,255,.2)}
.card.bad{border-color:rgba(255,77,94,.85);background:linear-gradient(90deg,rgba(120,20,30,.45),rgba(30,8,12,.4));box-shadow:0 0 30px rgba(255,60,80,.25)}
.ic{flex:none;width:72px;height:72px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;box-shadow:0 0 22px rgba(40,140,255,.7)}
.bad .ic{background:#ff4d5e;box-shadow:0 0 22px rgba(255,60,80,.7)}
.phone{margin-top:36px;width:500px;height:700px;border-radius:56px;background:#0b0f19;border:3px solid rgba(90,170,255,.8);padding:16px;box-shadow:0 0 60px rgba(40,140,255,.45)}
.phone .scr{width:100%;height:100%;border-radius:42px;background-size:cover;background-position:top center;background-color:#eef3fb}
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

# (texto da legenda, html) — um por trecho da narração, na ordem
S=[
 ('Seu grupo para quando a bateria do celular acaba?',
  page('<h1><span class="w">SEU GRUPO PARA</span><br><span class="w">QUANDO A BATERIA</span><br><span class="r">DO CELULAR ACABA?</span></h1>',
       'Seu grupo para quando a bateria do celular acaba?')),
 ('Você sai de casa e o celular descarrega.',
  page('<h2><span class="w">VOCÊ SAI DE CASA</span><br><span class="r">E O CELULAR DESCARREGA</span></h2>',
       'Você sai de casa e o celular descarrega.')),
 ('Sem bateria, ninguém posta, e o grupo esfria.',
  page('<h2><span class="w">SEM BATERIA,</span><br><span class="r">NINGUÉM POSTA</span></h2>'
       + cards([(1,'✕','A oferta do dia passa batida'),(1,'✕','O grupo esfria')]),
       'Sem bateria, ninguém posta, e o grupo esfria.')),
 ('O sistema de afiliados busca a oferta, gera o seu link e monta a mensagem.',
  page('<h2 style="font-size:84px"><span class="w">O SISTEMA</span><br><span class="b">FAZ ISSO PRA VOCÊ</span></h2>'
       + cards([(0,'✓','Busca a oferta'),(0,'✓','Gera o seu link'),(0,'✓','Monta a mensagem')]),
       'O sistema de afiliados busca a oferta, gera o seu link e monta a mensagem.')),
 ('Ele posta nos grupos 24 horas por dia, sem você segurar o celular.',
  page('<h2 style="font-size:84px"><span class="w">ELE POSTA NOS GRUPOS</span><br><span class="b">24 HORAS POR DIA</span></h2>'
       + cards([(0,'✓','Sem você segurar o celular')]),
       'Ele posta nos grupos 24 horas por dia, sem você segurar o celular.')),
 ('Você só entra no painel quando quiser conferir.',
  page('<h2 style="font-size:84px"><span class="w">VOCÊ SÓ ENTRA</span><br><span class="b">NO PAINEL QUANDO QUISER</span></h2>'
       f'<div class="phone"><div class="scr" style="background-image:url({P_CEL})"></div></div><div class="tag">IMAGEM ILUSTRATIVA</div>',
       'Você só entra no painel quando quiser conferir.')),
 ('Teste grátis por 7 dias.',
  page('<h1><span class="w">TESTE GRÁTIS</span><br><span class="b">7 DIAS</span></h1>','Teste grátis por 7 dias.')),
 ('Link na bio ou mande quero no direct.',
  page('<h1><span class="w">QUER TESTAR?</span></h1><div class="cta">LINK NA BIO</div>'
       '<div class="note">ou mande <b>“QUERO”</b> no Direct<br><b>sistemaafiliado.com.br/assinar</b></div>',
       'Link na bio ou mande quero no direct.')),
]
# início de cada trecho (s), segundo a transcrição word-level da narração (faster-whisper, 16 kHz)
START=[0.0,2.90,7.30,10.30,14.80,18.98,21.62,23.64]
END_NARR=26.16
TAIL=1.2

with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    for i,(_,html) in enumerate(S,1):
        pg.set_content(html); pg.wait_for_timeout(300); pg.screenshot(path=f'{TMP}/c{i}.png')
    b.close()

clips=[]
ends=START[1:]+[END_NARR+TAIL]
TOTAL=END_NARR+TAIL
for i,(s0,s1) in enumerate(zip(START,ends),1):
    d=round(s1-s0,2); n=int(round(d*30))
    tmp=f'{TMP}/k{i}_tmp.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',str(d),'-i',f'{TMP}/c{i}.png',
      '-filter_complex',f"[0:v]zoompan=z='1+0.0006*on':d={n}:s=1080x1920:fps=30,format=yuv420p,fade=t=in:st=0:d=0.2[v]",
      '-map','[v]','-t',str(d),'-c:v','libx264','-preset','veryfast','-profile:v','main','-level','4.0','-pix_fmt','yuv420p','-r','30',tmp],check=True)
    os.rename(tmp,f'{TMP}/k{i}.mp4')
    clips.append(f'{TMP}/k{i}.mp4')
open(f'{TMP}/list.txt','w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in clips))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{TMP}/list.txt','-c','copy',f'{OUT}/video_sem_audio.mp4'],check=True)
# narração inteira alinhada no tempo 0, com cauda de silêncio
subprocess.run(['ffmpeg','-v','error','-y','-i',VO,'-af',f'apad,atrim=0:{TOTAL},afade=t=out:st={TOTAL-0.4:.2f}:d=0.4','-c:a','pcm_s16le',f'{OUT}/voz.wav'],check=True)
print('total',TOTAL)
