# Reel com voz do AutoZap — 21/12/2026 (fisioterapeuta: paciente some no meio do pacote de sessões).
# Primeiro Reel no LAYOUT NOVO aprovado em 19/12 (fundo verde-claro da logo, cartões brancos, foto em arco)
# e com a voz Cadu (pt_BR-cadu-medium), aprovada pelo Dyego em 19/12.
# Passos: narração frase por frase -> uma cena PNG por frase -> clipes com zoom leve -> música VARIAÇÃO 11.
import os, subprocess, wave, sys
from playwright.sync_api import sync_playwright
from autozap_padrao import LOGO_SVG
from autozap_layout import foto

OUT = 'posts/2026-12-21-autozap-reel-voz'
TMP = f'{OUT}/cenas'; os.makedirs(TMP, exist_ok=True); os.makedirs(f'{OUT}/frases', exist_ok=True); os.makedirs(f'{OUT}/fotos', exist_ok=True)
if not os.path.exists(f'{OUT}/fotos/fisioterapeuta.png'):
    subprocess.run(['cp', 'posts/2026-12-15-autozap-convenio/fotos/fisioterapeuta.png', f'{OUT}/fotos/'], check=True)
FOTO = foto(f'{OUT}/fotos/fisioterapeuta.png')
MODEL = '/home/claude/voz/pt/pt_BR/cadu/medium/pt_BR-cadu-medium.onnx'
VAR_MUSICA = 11

def logo(s=76):
    return (f'<div style="display:flex;align-items:center;gap:16px;justify-content:center">{LOGO_SVG.format(s=s)}'
            f'<div style="font-weight:700;font-size:{int(s*.56)}px;color:#0b3b36;line-height:1">AutoZap'
            f'<div style="font-size:{int(s*.24)}px;letter-spacing:4px;color:#0d7f7e;margin-top:6px;font-weight:600">ATENDIMENTO</div></div></div>')

CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Poppins',sans-serif;color:#0b3b36;
background:linear-gradient(165deg,#d9f7ea 0%,#a9ecd3 50%,#5fd3b6 100%)}
.ring{position:absolute;border-radius:50%;border:2px solid rgba(255,255,255,.55)}
.wrap{position:absolute;left:70px;right:70px;top:250px;bottom:400px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.topo{position:absolute;left:0;right:0;top:120px}
.H{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:.97;font-size:128px;margin-top:0}
.hl{background:linear-gradient(90deg,#0fa07a,#0d7f7e);-webkit-background-clip:text;color:transparent}
.card{background:#fff;border-radius:34px;box-shadow:0 24px 60px rgba(13,90,80,.18);padding:48px 50px;width:100%;margin-top:70px;text-align:left}
.lab{font-size:38px;color:#3b6e66;font-weight:600}
.dots{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:30px}
.d{width:auto;height:110px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:44px;background:#e3f1ec;color:#7aa39b}
.d.ok{background:linear-gradient(135deg,#3ddc97,#0d7f7e);color:#fff}
.d.falta{background:#0b3b36;color:#fff}
.tag{display:inline-block;margin-top:30px;padding:16px 30px;border-radius:30px;background:#0b3b36;color:#fff;font-size:40px;font-weight:700}
.row{display:flex;justify-content:space-between;align-items:center;font-size:54px;font-weight:700}
.vz{font-size:36px;font-weight:700;color:#0d7f7e;background:#dff7ee;padding:10px 22px;border-radius:20px}
.chat{width:100%;margin-top:70px;display:flex;flex-direction:column;gap:24px}
.b{max-width:830px;background:#fff;border-radius:32px 32px 32px 10px;padding:36px 44px;font-size:50px;font-weight:500;line-height:1.3;text-align:left;box-shadow:0 18px 44px rgba(13,90,80,.16)}
.b .who{display:block;font-size:26px;font-weight:700;letter-spacing:2px;color:#0d7f7e;margin-bottom:8px}
.b.me{align-self:flex-end;background:linear-gradient(135deg,#3ddc97,#17b39a);color:#fff;font-weight:700;border-radius:32px 32px 10px 32px}
.b.me .who{color:#e9fff6}
.chips{display:flex;gap:18px;flex-wrap:wrap;margin-top:22px}
.chip{padding:26px 40px;border-radius:26px;background:#e3f1ec;font-size:48px;font-weight:700;color:#0b3b36}
.chip.on{background:linear-gradient(135deg,#3ddc97,#0d7f7e);color:#fff}
.it{display:flex;gap:26px;align-items:center;font-size:48px;font-weight:600;padding:14px 0}
.n{flex:none;width:76px;height:76px;border-radius:20px;background:linear-gradient(135deg,#3ddc97,#0d7f7e);color:#fff;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center}
.arco{margin-top:56px;width:720px;height:860px;border-radius:360px 360px 44px 44px;background-size:cover;background-position:center 25%;border:12px solid #fff;box-shadow:0 30px 70px rgba(13,90,80,.25)}
.cta{margin-top:70px;padding:46px 80px;border-radius:56px;background:#0b3b36;color:#fff;font-size:80px;font-weight:800;font-family:'Roboto',sans-serif;font-stretch:75%}
.cap{position:absolute;left:60px;right:60px;bottom:190px;padding:30px 36px;border-radius:28px;background:#0b3b36;font-size:44px;font-weight:700;line-height:1.25;text-align:center;color:#fff}
"""

def page(inner, cap=None):
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class=ring style="width:1100px;height:1100px;right:-560px;top:-420px"></div>'
            '<div class=ring style="width:900px;height:900px;left:-470px;bottom:-380px"></div>'
            f'<div class="topo">{logo()}</div><div class="wrap">{inner}</div>{c}</body></html>')

def dots():
    s = ''
    for i in range(1, 11):
        cls = 'ok' if i <= 3 else ('falta' if i == 4 else '')
        s += f'<div class="d {cls}">{"✕" if i == 4 else i}</div>'
    return s

FRASES = [
 'Seu paciente fez três sessões de fisioterapia e sumiu na quarta.',
 'Ninguém lembrou ele do horário, e o tratamento parou no meio.',
 'Com o AutoZap, ele recebe o lembrete no WhatsApp antes de cada sessão.',
 'Precisa trocar? Ele remarca sozinho pelo link, sem você parar o atendimento.',
 'E a vaga que sobrar vai direto para a fila de espera.',
 'Você cuida da recuperação. O AutoZap cuida da agenda.',
 'Teste grátis por sete dias. Link na bio.',
]
CENAS = [
 page('<div class="H">ELE SUMIU NA<br><span class="hl">4ª SESSÃO</span></div>'
      f'<div class="card"><div class="lab">Pacote de 10 sessões · Joelho</div><div class="dots">{dots()}</div>'
      '<div class="tag">Sessão 4: faltou</div></div>', FRASES[0]),
 page('<div class="H">O TRATAMENTO<br><span class="hl">PARA NO MEIO</span></div>'
      '<div class="card"><div class="row">Quinta, 18h <span class="vz">HORÁRIO VAZIO</span></div></div>'
      '<div class="card" style="margin-top:24px"><div class="row">Sexta, 18h <span class="vz">HORÁRIO VAZIO</span></div></div>', FRASES[1]),
 page('<div class="H">LEMBRETE<br><span class="hl">ANTES DE CADA SESSÃO</span></div>'
      '<div class="chat"><div class="b"><span class="who">AUTOZAP · WHATSAPP</span>Oi, Carla! Sua sessão de fisioterapia é amanhã às 18h. Responda 1 para confirmar.</div>'
      '<div class="b me"><span class="who">PACIENTE</span>1 ✓</div></div>', FRASES[2]),
 page('<div class="H">ELE REMARCA<br><span class="hl">SOZINHO</span></div>'
      '<div class="card"><div class="lab">Escolha um novo horário</div><div class="chips">'
      '<span class="chip">Seg 17h</span><span class="chip on">Ter 18h</span><span class="chip">Qua 19h</span><span class="chip">Qui 8h</span></div></div>', FRASES[3]),
 page('<div class="H">A VAGA VAI PARA<br><span class="hl">A FILA DE ESPERA</span></div>'
      '<div class="card"><div class="lab">Fila de espera · Quinta, 18h</div>'
      '<div class="it"><div class="n">1</div>Mariana recebe o aviso</div>'
      '<div class="it"><div class="n">2</div>Responde "quero"</div>'
      '<div class="it"><div class="n">✓</div>Horário preenchido</div></div>', FRASES[4]),
 page('<div class="H" style="font-size:104px">VOCÊ CUIDA DA<br><span class="hl">RECUPERAÇÃO</span></div>'
      f'<div class="arco" style="background-image:url({FOTO})"></div>', FRASES[5]),
 page('<div class="H">TESTE GRÁTIS<br><span class="hl">7 DIAS</span></div><div class="cta">LINK NA BIO ↗</div>'
      '<div style="font-size:42px;font-weight:600;margin-top:40px;color:#13514a">Agenda e lembretes no automático, no seu WhatsApp</div>', FRASES[6]),
]

# ---------- narração (voz Cadu), uma frase por vez ----------
GAP = 0.3
partes = []
for i, f in enumerate(FRASES, 1):
    w = f'{OUT}/frases/f{i}.wav'
    if not os.path.exists(w):
        subprocess.run([sys.executable, '-m', 'piper', '-m', MODEL, '-f', w], input=f.encode('utf-8'), check=True, capture_output=True)
    partes.append(w)
START, t = [], 0.0
for w in partes:
    with wave.open(w) as wf:
        rate = wf.getframerate(); dur = wf.getnframes() / rate
    START.append(round(t, 2)); t += dur + GAP
END_NARR = t - GAP
sil = f'{OUT}/frases/gap.wav'
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r={rate}:cl=mono','-t',str(GAP),'-c:a','pcm_s16le',sil],check=True)
open(f'{OUT}/frases/list.txt','w').write(''.join(f"file '{os.path.abspath(w)}'\nfile '{os.path.abspath(sil)}'\n" for w in partes))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{OUT}/frases/list.txt','-c:a','pcm_s16le',f'{OUT}/narracao.wav'],check=True)
TOTAL = round(END_NARR + 1.4, 2)

# ---------- cenas, capa e story ----------
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for i, html in enumerate(CENAS, 1):
        pg.set_content(html); pg.wait_for_timeout(400); pg.screenshot(path=f'{TMP}/c{i}.png')
    pg.set_content(page('<div class="H">REEL NOVO<br><span class="hl">NO PERFIL 👆</span></div>'
        '<div class="cta" style="font-size:54px;margin-top:120px">TESTE 7 DIAS GRÁTIS<br>LINK NA BIO</div>'
        '<div style="font-size:42px;font-weight:600;margin-top:40px;color:#13514a">Agenda da fisioterapia no automático</div>'))
    pg.wait_for_timeout(400); pg.screenshot(path=f'{OUT}/story.jpg', type='jpeg', quality=93)
    b.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{TMP}/c1.png','-q:v','2',f'{OUT}/capa.jpg'],check=True)

# ---------- vídeo ----------
clips = []
for i, (s0, s1) in enumerate(zip(START, START[1:] + [TOTAL]), 1):
    d = round(s1 - s0, 2); n = int(round(d * 30))
    fade = ',fade=t=in:st=0:d=0.2' if i == 1 else ''
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{TMP}/c{i}.png','-filter_complex',
        f"[0:v]zoompan=z='1+0.0006*on':d={n}:s=1080x1920:fps=30,format=yuv420p{fade}[v]",'-map','[v]','-t',str(d),
        '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',f'{TMP}/k{i}.mp4'],check=True)
    clips.append(f'{TMP}/k{i}.mp4')
open(f'{TMP}/list.txt','w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in clips))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{TMP}/list.txt','-c','copy',f'{OUT}/video_sem_audio.mp4'],check=True)
subprocess.run([sys.executable,'musica_reels.py',str(TOTAL),'0','0',str(VAR_MUSICA),f'{OUT}/musica.wav'],check=True)
# voz Cadu sai mais baixa: volume 1.0 (a Faber usava 0.67); música a 0.2; limitador para não estourar
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{OUT}/video_sem_audio.mp4','-i',f'{OUT}/narracao.wav','-i',f'{OUT}/musica.wav',
    '-filter_complex',f"[1:a]apad,atrim=0:{TOTAL},afade=t=out:st={TOTAL-0.4}:d=0.4[v];[2:a]volume=0.2[m];[v][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]",
    '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(TOTAL),f'{OUT}/reel_final.mp4'],check=True)
print('total', TOTAL, 'inícios', START)
