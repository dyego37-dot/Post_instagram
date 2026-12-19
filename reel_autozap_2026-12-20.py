# Reel com voz do AutoZap — 20/12/2026 (quiropraxia: vaga aberta na agenda e a fila de espera não é avisada a tempo).
# Narração Piper (pt_BR-faber-medium). Paleta verde/AutoZap. Sem foto: só cartões, WhatsApp e texto.
import os, subprocess
from playwright.sync_api import sync_playwright

OUT = 'posts/2026-12-20-autozap-reel-voz'
TMP = f'{OUT}/cenas'; os.makedirs(TMP, exist_ok=True)
VO = f'{OUT}/narracao.wav'

LOGO = """<div class="brand"><svg width="90" height="90" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3ddc97"/><stop offset="1" stop-color="#0d7f7e"/></linearGradient></defs><rect width="70" height="70" rx="18" fill="url(#g)"/><path d="M35 14c-11 0-20 7.5-20 17 0 4.5 2 8.6 5.4 11.6L17 53l9.6-4.6c2.7.9 5.6 1.4 8.4 1.4 11 0 20-7.5 20-17S46 14 35 14z" fill="#fff"/><rect x="26" y="26" width="18" height="15" rx="3" fill="#0d7f7e"/><path d="M30 34l3.5 3.5L41 30" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg><div class="t">AutoZap<small>ATENDIMENTO</small></div></div>"""

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;color:#fff;background:#0d1714;position:relative;overflow:hidden}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 80% 42% at 50% 36%,rgba(61,220,151,.30),rgba(13,127,126,.16) 50%,transparent 80%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(61,220,151,.16) 1.5px,transparent 1.5px);background-size:44px 44px}
.wrap{position:relative;height:100%;padding:170px 80px 330px;display:flex;flex-direction:column;align-items:center;text-align:center}
.brand{display:flex;align-items:center;gap:20px}
.brand .t{font-weight:700;font-size:58px;color:#fff;line-height:1}
.brand .t small{display:block;font-size:24px;font-weight:600;letter-spacing:5px;color:#c9d9d2;margin-top:8px}
h1{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;text-transform:uppercase;font-size:150px;line-height:.98;letter-spacing:-2px;margin-top:60px}
h2{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;text-transform:uppercase;font-size:112px;line-height:1.0;letter-spacing:-1px;margin-top:60px}
.g{color:#3ddc97;text-shadow:0 0 30px rgba(61,220,151,.45)}
.w{color:#fff}
.r{color:#ff6b6b}
.chat{margin-top:60px;width:100%;display:flex;flex-direction:column;gap:26px;text-align:left}
.bub{max-width:820px;padding:32px 40px;border-radius:30px;font-size:46px;font-weight:500;line-height:1.3;background:#1f3a33;border:2px solid rgba(61,220,151,.35)}
.bub.me{align-self:flex-end;background:#3ddc97;color:#0d1714;font-weight:700;border:none}
.bub .who{display:block;font-size:26px;letter-spacing:3px;color:#3ddc97;margin-bottom:10px;font-weight:700}
.bub.me .who{color:#0d1714}
.slots{margin-top:60px;width:100%;display:flex;flex-direction:column;gap:24px}
.slot{display:flex;justify-content:space-between;align-items:center;padding:30px 44px;border-radius:26px;font-size:50px;font-weight:700;border:2px solid rgba(255,107,107,.7);background:rgba(120,30,30,.28)}
.slot em{font-style:normal;color:#ff6b6b;font-size:40px;letter-spacing:2px}
.card{display:flex;align-items:center;gap:26px;padding:30px 40px;border-radius:26px;font-size:50px;font-weight:700;text-align:left;border:2px solid rgba(61,220,151,.6);background:linear-gradient(90deg,rgba(61,220,151,.20),rgba(13,40,34,.5));width:100%;margin-top:24px}
.card .ic{flex:none;width:76px;height:76px;border-radius:50%;background:#3ddc97;color:#0d1714;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900}
.cta{margin-top:70px;padding:40px 60px;border-radius:34px;background:#3ddc97;color:#0d1714;font-size:70px;font-weight:900;font-family:'Roboto',sans-serif;font-stretch:75%;text-transform:uppercase;box-shadow:0 0 50px rgba(61,220,151,.5)}
.sub{font-size:44px;font-weight:500;color:#d6e6df;margin-top:40px;line-height:1.3}
.cap{position:absolute;left:60px;right:60px;bottom:200px;padding:30px 36px;border-radius:24px;background:rgba(0,0,0,.72);border:2px solid rgba(61,220,151,.45);font-size:46px;font-weight:700;line-height:1.25;text-align:center;color:#fff;z-index:5}
"""

def page(inner, cap):
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="glow"></div><div class="dots"></div>'
            f'<div class="wrap">{LOGO}{inner}</div><div class="cap">{cap}</div></body></html>')

def chat_me(who_c, msg_c, who_a, msg_a):
    return (f'<div class="chat"><div class="bub"><span class="who">{who_c}</span>{msg_c}</div>'
            f'<div class="bub me"><span class="who">{who_a}</span>{msg_a}</div></div>')

def card(t):
    return f'<div class="card"><div class="ic">✓</div>{t}</div>'



# ---------- narração: uma frase por vez, duração medida ----------
import wave
MODEL = '/home/claude/voz/pt/pt_BR/faber/medium/pt_BR-faber-medium.onnx'
FRASES = [
 'Abriu uma vaga na sua agenda de quiropraxia, mas ninguém avisou a fila de espera.',
 'Você só vê a mensagem depois do atendimento, e o paciente já marcou em outro lugar.',
 'Com o AutoZap, a vaga é avisada na hora, no WhatsApp.',
 'Quem responde primeiro fica com o horário.',
 'Você cuida da coluna dos seus pacientes, sem ficar preso no celular.',
 'Teste grátis por 7 dias.',
 'Link na bio.',
]
GAP = 0.28
os.makedirs(f'{OUT}/frases', exist_ok=True)
partes = []
for i, f in enumerate(FRASES, 1):
    w = f'{OUT}/frases/f{i}.wav'
    subprocess.run(['python3', '-m', 'piper', '-m', MODEL, '-f', w], input=f.encode('utf-8'), check=True, capture_output=True)
    partes.append(w)
# junta com pausa fixa e mede o início de cada frase
segs = []
t = 0.0
rate = None
for i, w in enumerate(partes):
    with wave.open(w) as wf:
        rate = wf.getframerate(); ch = wf.getnchannels(); sw = wf.getsampwidth()
        dur = wf.getnframes() / rate
    segs.append((t, dur))
    t += dur + GAP
END_NARR = t - GAP
# arquivo único: frases + silêncio entre elas
lista = ''
sil = f'{OUT}/frases/gap.wav'
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r={rate}:cl=mono','-t',str(GAP),'-c:a','pcm_s16le',sil],check=True)
for i, w in enumerate(partes):
    lista += f"file '{os.path.abspath(w)}'\nfile '{os.path.abspath(sil)}'\n"
open(f'{OUT}/frases/list.txt','w').write(lista)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{OUT}/frases/list.txt','-c:a','pcm_s16le',f'{OUT}/narracao.wav'],check=True)
START = [round(s, 2) for s, _ in segs]
print('narração', round(END_NARR, 2), 's; inícios', START)

# (legenda, html) — um por trecho da narração, na ordem
S = [
 (FRASES[0],
  page('<h2><span class="w">ABRIU UMA VAGA</span><br><span class="w">NA AGENDA, MAS</span><br><span class="r">NINGUÉM AVISOU?</span></h2>'
       '<div class="sub">a fila de espera</div>',
       FRASES[0])),
 (FRASES[1],
  page('<h2><span class="w">VOCÊ SÓ VÊ</span><br><span class="w">A MENSAGEM</span><br><span class="r">DEPOIS</span></h2>'
       '<div class="slots"><div class="slot">Horário de quiropraxia <em>JÁ FOI</em></div></div>',
       FRASES[1])),
 (FRASES[2],
  page('<h2><span class="w">COM O AUTOZAP,</span><br><span class="g">A VAGA É AVISADA</span><br><span class="w">NA HORA</span></h2>'
       + chat_me('AUTOZAP · WHATSAPP', 'Abriu um horário hoje. Quer ficar com ele?', 'PACIENTE', 'Quero! Pode reservar.'),
       FRASES[2])),
 (FRASES[3],
  page('<h2><span class="w">QUEM RESPONDE</span><br><span class="w">PRIMEIRO</span><br><span class="g">FICA COM O HORÁRIO</span></h2>'
       + card('Horário reservado para quem respondeu primeiro'),
       FRASES[3])),
 (FRASES[4],
  page('<h2><span class="w">VOCÊ CUIDA DA COLUNA</span><br><span class="w">DOS SEUS PACIENTES</span></h2>'
       '<div class="sub">sem ficar preso no celular</div>',
       FRASES[4])),
 (FRASES[5],
  page('<h1><span class="w">TESTE GRÁTIS</span><br><span class="g">7 DIAS</span></h1>',
       FRASES[5])),
 (FRASES[6],
  page('<h1><span class="w">QUER TESTAR?</span></h1>'
       '<div class="cta">LINK NA BIO ↗</div>'
       '<div class="sub">Atendimento automático no seu WhatsApp</div>',
       FRASES[6])),
]
TAIL = 1.4
TOTAL = END_NARR + TAIL

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, (_, html) in enumerate(S, 1):
        pg.set_content(html); pg.wait_for_timeout(300); pg.screenshot(path=f'{TMP}/c{i}.png')
    pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
        f'<div class="glow"></div><div class="dots"></div><div class="wrap">{LOGO}'
        '<h1 style="margin-top:300px"><span class="w">REEL NOVO</span><br><span class="g">NO PERFIL 👆</span></h1>'
        '<div class="cta" style="font-size:52px;margin-top:120px">TESTE 7 DIAS GRÁTIS<br>LINK NA BIO</div>'
        '<div class="sub">Atendimento no WhatsApp, no automático</div></div></body></html>')
    pg.wait_for_timeout(300); pg.screenshot(path=f'{OUT}/story.jpg', type='jpeg', quality=92)
    b.close()

clips = []
ends = START[1:] + [TOTAL]
for i, (s0, s1) in enumerate(zip(START, ends), 1):
    d = round(s1 - s0, 2); n = int(round(d * 30))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(d), '-i', f'{TMP}/c{i}.png',
        '-filter_complex', f"[0:v]zoompan=z='1+0.0006*on':d={n}:s=1080x1920:fps=30,format=yuv420p,fade=t=in:st=0:d=0.2[v]",
        '-map', '[v]', '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-profile:v', 'main', '-level', '4.0', '-pix_fmt', 'yuv420p', '-r', '30', f'{TMP}/k{i}.tmp.mp4'], check=True)
    os.replace(f'{TMP}/k{i}.tmp.mp4', f'{TMP}/k{i}.mp4')
    clips.append(f'{TMP}/k{i}.mp4')
open(f'{TMP}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in clips))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt', '-c', 'copy', f'{OUT}/video_sem_audio.mp4'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VO, '-af', f'volume=0.67,apad,atrim=0:{TOTAL},afade=t=out:st={TOTAL-0.4:.2f}:d=0.4', '-c:a', 'pcm_s16le', f'{OUT}/voz.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{TMP}/c1.png', '-vf', 'scale=540:960', '-q:v', '3', f'{OUT}/capa.jpg'], check=True)
print('total', TOTAL, 'starts', START)
