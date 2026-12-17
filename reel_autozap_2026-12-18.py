# Reel com voz do AutoZap — 18/12/2026 (manicure: cliente manda foto da unha e pede horário sem resposta).
# Narração Piper (pt_BR-faber-medium). Paleta verde/AutoZap. Sem foto: só cartões, WhatsApp e texto.
import os, subprocess
from playwright.sync_api import sync_playwright

OUT = 'posts/2026-12-18-autozap-reel-voz'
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

def chat(who, msg):
    return f'<div class="chat"><div class="bub"><span class="who">{who}</span>{msg}</div></div>'

def chat_me(who_c, msg_c, who_a, msg_a):
    return (f'<div class="chat"><div class="bub"><span class="who">{who_c}</span>{msg_c}</div>'
            f'<div class="bub me"><span class="who">{who_a}</span>{msg_a}</div></div>')

def card(t):
    return f'<div class="card"><div class="ic">✓</div>{t}</div>'


# (legenda, html) — um por trecho da narração, na ordem
S = [
 ('A cliente manda foto da unha e pede horário pelo WhatsApp.',
  page('<h2><span class="w">A CLIENTE</span><br><span class="w">MANDA FOTO DA UNHA</span><br><span class="r">E PEDE HORÁRIO</span></h2>'
       '<div class="sub">tem horário pra sexta?</div>',
       'A cliente manda foto da unha e pede horário pelo WhatsApp.')),
 ('Você está com a mão na massa, e a resposta só sai depois.',
  page('<h2><span class="w">VOCÊ ESTÁ</span><br><span class="w">COM A MÃO</span><br><span class="r">NA MASSA</span></h2>'
       '<div class="slots"><div class="slot">Cliente da unha <em>SEM RESPOSTA</em></div></div>',
       'Você está com a mão na massa, e a resposta só sai depois.')),
 ('Quando você responde, ela já marcou com outra manicure.',
  page('<h2><span class="w">QUANDO VOCÊ</span><br><span class="w">RESPONDE,</span><br><span class="r">ELA JÁ MARCOU</span></h2>'
       '<div class="sub">com outra manicure</div>',
       'Quando você responde, ela já marcou com outra manicure.')),
 ('Com o AutoZap, a resposta sai na hora, no seu WhatsApp.',
  page('<h2><span class="w">COM O AUTOZAP,</span><br><span class="g">A RESPOSTA SAI</span><br><span class="w">NA HORA</span></h2>'
       + chat_me('CLIENTE · WHATSAPP', 'Oi! Quero fazer a unha no fim de semana, tem horário?', 'AUTOZAP', 'Oi! Tenho horários livres. Qual você prefere?'),
       'Com o AutoZap, a resposta sai na hora, no seu WhatsApp.')),
 ('Ele mostra os horários livres e confirma o que a cliente escolheu.',
  page('<h2><span class="w">ELE MOSTRA</span><br><span class="w">OS HORÁRIOS</span><br><span class="g">LIVRES</span></h2>'
       + card('Sáb · 09h · LIVRE') + card('Sáb · 14h · LIVRE') + card('Sáb · 16h · LIVRE'),
       'Ele mostra os horários livres e confirma o que a cliente escolheu.')),
 ('Quando ela confirma, o horário já fica reservado na sua agenda.',
  page('<h2><span class="w">QUANDO ELA CONFIRMA,</span><br><span class="w">O HORÁRIO JÁ FICA</span><br><span class="g">RESERVADO</span></h2>'
       + '<div class="card"><div class="ic">✓</div>Horário reservado na agenda</div>',
       'Quando ela confirma, o horário já fica reservado na sua agenda.')),
 ('Teste grátis por 7 dias.',
  page('<h1><span class="w">TESTE GRÁTIS</span><br><span class="g">7 DIAS</span></h1>',
       'Teste grátis por 7 dias.')),
 ('Link na bio.',
  page('<h1><span class="w">QUER TESTAR?</span></h1>'
       '<div class="cta">LINK NA BIO ↗</div>'
       '<div class="sub">Atendimento automático no seu WhatsApp</div>',
       'Link na bio.')),
]

# início de cada trecho (s): pausas entre frases da narração (silencedetect)
START = [0.0, 3.76, 7.35, 10.64, 14.10, 17.51, 21.03, 23.24]
END_NARR = 24.20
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
