import base64, os, subprocess
from playwright.sync_api import sync_playwright
D = 'posts/2026-12-04'
TMP = '/tmp/claude-0/-home-claude-post-instagram/19d5dac5-e58d-5254-9358-c523256f9eaf/scratchpad/r1204'
os.makedirs(D, exist_ok=True); os.makedirs(TMP, exist_ok=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png','rb').read()).decode()
WAVES = ''.join(
    f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" '
    f'stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 42%,rgba(20,90,220,.35) 0%,rgba(5,20,60,.25) 45%,transparent 75%),radial-gradient(circle at 100% 0%,rgba(30,120,255,.35),transparent 30%),radial-gradient(circle at 0% 100%,rgba(30,120,255,.25),transparent 30%)}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:300px}
.wrap{position:relative;height:100%;padding:160px 70px 220px;display:flex;flex-direction:column;align-items:center;text-align:center}
.wrap.story{padding:300px 70px 300px}
.logo{width:520px;height:340px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
.kicker{font-weight:700;font-size:34px;letter-spacing:1px;margin-top:20px}
.kicker b{color:#2f9bff}
.w{background:linear-gradient(180deg,#ffffff 0%,#dfe6f0 55%,#9aa6b8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 6px rgba(0,0,0,.6))}
.b{background:linear-gradient(180deg,#5ec2ff 0%,#2b8cff 50%,#1560e8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(40,140,255,.55))}
h1{font-weight:700;font-size:112px;line-height:1.02;letter-spacing:-1px}
h2{font-weight:700;font-size:92px;line-height:1.06;letter-spacing:-1px}
.mid{margin:auto 0;padding-top:40px;width:100%}
.list{margin-top:46px;display:flex;flex-direction:column;gap:22px;width:100%}
.item{display:flex;align-items:center;gap:26px;padding:22px 34px;border-radius:22px;background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.25));border:2px solid rgba(60,150,255,.55);font-weight:700;font-size:40px;text-align:left;box-shadow:0 0 25px rgba(40,130,255,.15)}
.item i{font-style:normal;flex:none;width:62px;height:62px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:32px;box-shadow:0 0 18px rgba(40,140,255,.7)}
.item.x i{background:#c62f3f;box-shadow:0 0 18px rgba(230,60,80,.6)}
.sub{font-size:36px;font-weight:500;color:#c3d3ee;margin-top:36px;text-transform:none}
.cta{margin-top:50px;padding:38px 60px;border-radius:26px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:56px;font-weight:700;box-shadow:0 0 40px rgba(40,140,255,.6)}
.pill{margin-top:40px;padding:26px 50px;border-radius:40px;font-size:50px;font-weight:700;background:rgba(47,140,255,.25);border:2px solid #2f8cff}
.foot{font-size:32px;font-weight:700;color:#9fc0ef;margin-top:40px}
""".replace('LOGO', LOGO)
def doc(inner, story=False):
    cls = 'wrap story' if story else 'wrap'
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div>'
            f'<svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="{cls}"><div class="logo"></div>{inner}</div></body></html>')
slides = [
 doc('<div class="mid"><h1><span class="w">SEU GRUPO</span><br><span class="w">FICA MUDO</span><br><span class="b">NO FIM DE SEMANA?</span></h1></div>'),
 doc('<div class="mid"><div class="kicker">O <b>PROBLEMA</b></div><h2 style="margin-top:30px"><span class="w">SÁBADO E DOMINGO</span><br><span class="b">SEM POSTAR</span></h2><div class="list"><div class="item x"><i>✕</i>Oferta boa passa sem post</div><div class="item x"><i>✕</i>O grupo esfria de sexta a segunda</div></div></div>'),
 doc('<div class="mid"><div class="kicker">A <b>SOLUÇÃO</b></div><h2 style="margin-top:30px"><span class="w">O SISTEMA POSTA</span><br><span class="b">24 HORAS</span></h2><div class="list"><div class="item"><i>✓</i>Sábado, domingo e feriado</div><div class="item"><i>✓</i>Confere se o produto ainda está na loja</div></div></div>'),
 doc('<div class="mid"><div class="kicker">PAINEL <b>NO CELULAR</b></div><h2 style="margin-top:30px"><span class="w">VOCÊ VÊ CADA</span><br><span class="b">PUBLICAÇÃO</span></h2><div class="list"><div class="item"><i>✓</i>O que já saiu, em cada grupo</div><div class="item"><i>✓</i>Mexe em tudo pelo celular</div></div></div>'),
 doc('<div class="mid"><h2><span class="w">TESTE 7 DIAS</span><br><span class="b">GRÁTIS</span></h2><div class="cta">LINK NA BIO</div><div class="sub">ou mande “QUERO” no Direct<br><b style="color:#fff">sistemaafiliado.com.br/assinar</b></div></div>'),
]
DUR = [2, 3, 3, 3, 3]
story = doc(
 '<div class="mid"><div class="kicker">FIM DE <b>SEMANA</b></div>'
 '<h1 style="margin-top:40px;font-size:100px"><span class="w">GRUPO MUDO?</span><br><span class="b">O SISTEMA POSTA</span></h1>'
 '<div class="pill">POST NOVO NO PERFIL 👆</div></div>'
 '<div class="foot">TESTE 7 DIAS GRÁTIS — LINK NA BIO</div>', story=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1920})
    for i, h in enumerate(slides, 1):
        pg.set_content(h); pg.wait_for_timeout(300); pg.screenshot(path=f'{TMP}/t{i}.png')
    pg.set_content(story); pg.wait_for_timeout(300); pg.screenshot(path=f'{TMP}/story_raw.png')
    b.close()
from PIL import Image
Image.open(f'{TMP}/t1.png').convert('RGB').save(f'{D}/capa_1204.jpg', quality=88)
Image.open(f'{TMP}/story_raw.png').convert('RGB').save(f'{D}/story_1204.jpg', quality=88)
segs = []
for i, d in enumerate(DUR, 1):
    out = f'{TMP}/s{i}.mp4'
    subprocess.run(['ffmpeg','-y','-loop','1','-i',f'{TMP}/t{i}.png','-t',str(d),
        '-vf',"scale=2160:3840,zoompan=z='min(zoom+0.0006,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p",
        '-c:v','libx264','-preset','veryfast','-profile:v','main','-level','4.0','-pix_fmt','yuv420p','-r','30',out], check=True, capture_output=True)
    segs.append(out)
T = 0.5; inputs = []
for s in segs: inputs += ['-i', s]
fc = []; prev = '[0:v]'; acc = DUR[0]
for i in range(1, len(segs)):
    off = round(acc - T, 3)
    tag = f'[v{i}]' if i < len(segs)-1 else '[vout]'
    fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={T}:offset={off}{tag}')
    prev = tag; acc += DUR[i] - T
total = round(acc, 3)
subprocess.run(['ffmpeg','-y']+inputs+['-filter_complex',';'.join(fc),'-map','[vout]','-c:v','libx264','-preset','veryfast','-profile:v','main','-level','4.0','-pix_fmt','yuv420p','-r','30','-an','-movflags','+faststart','-t',str(total),f'{TMP}/reel_sem_som.mp4'], check=True, capture_output=True)
subprocess.run(['ffmpeg','-y','-i','musicas/atlasaudio-upbeat-electronic-617615.mp3','-t',str(total),'-af',f'afade=t=out:st={total-1.5}:d=1.5,volume=0.9','-ac','2','-ar','44100',f'{TMP}/musica.wav'], check=True, capture_output=True)
subprocess.run(['ffmpeg','-y','-i',f'{TMP}/reel_sem_som.mp4','-i',f'{TMP}/musica.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'{D}/reel_sistema_1204.mp4'], check=True, capture_output=True)
print('total', total)
