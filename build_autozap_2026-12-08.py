import base64
from playwright.sync_api import sync_playwright

OUT = 'posts/2026-12-08-autozap-oficina-perguntas'
FISIO = 'data:image/jpeg;base64,' + base64.b64encode(open(f'{OUT}/fotos/mecanico_45.jpg','rb').read()).decode()

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:'Poppins',sans-serif;background:#0d1714}
.bg{position:absolute;inset:0;background-size:cover;background-position:center;filter:blur(14px) brightness(.42) saturate(.9);transform:scale(1.08)}
.bg.sharp{filter:brightness(.55) saturate(1.05)}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,14,12,.25),rgba(6,14,12,.55) 55%,rgba(6,14,12,.85))}
.green{position:absolute;inset:0;background:linear-gradient(170deg,#4fd4a4 0%,#17a58e 55%,#0d7f7e 100%)}
.wrap{position:absolute;inset:0;padding:70px 80px 60px;display:flex;flex-direction:column}
.num{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:700;font-size:34px;letter-spacing:4px;color:#3ddc97}
.h{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;text-transform:uppercase;line-height:.98;font-size:112px;letter-spacing:-1px;margin-top:22px}
.h2{font-size:104px}
.g{color:#3ddc97}
.w{color:#fff}
.dark{color:#0d1714}
.pill{display:inline-block;align-self:flex-start;background:#3ddc97;color:#0d1714;font-weight:700;font-size:34px;padding:14px 30px;border-radius:40px}
.sub{font-size:38px;font-weight:500;color:#d6e6df;margin-top:30px;line-height:1.3}
.checks{margin-top:50px;display:flex;flex-direction:column;gap:24px}
.ck{display:flex;align-items:center;gap:26px;font-size:40px;font-weight:500;line-height:1.25;color:#f2f7f5}
.ck i{flex:none;width:52px;height:52px;border-radius:50%;background:#3ddc97;color:#0d1714;font-style:normal;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center}
.lst{margin-top:48px;display:flex;flex-direction:column;gap:22px}
.ln{display:flex;align-items:center;gap:24px;font-size:38px;font-weight:500;line-height:1.25;color:#f2f7f5}
.ln b{flex:none;width:58px;height:58px;border-radius:50%;background:#3ddc97;color:#0d1714;font-size:30px;font-weight:800;display:flex;align-items:center;justify-content:center}
.card{margin-top:50px;border:2px solid rgba(61,220,151,.45);background:rgba(10,30,26,.55);border-radius:26px;padding:40px 44px}
.card .lab{font-size:32px;color:#c3d8d0}
.card .big{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;font-size:124px;color:#3ddc97;line-height:1;margin-top:14px}
.card .small{font-size:34px;color:#d6e6df;margin-top:12px}
.two{margin-top:46px;display:flex;flex-direction:column;gap:26px}
.box{border-radius:24px;padding:34px 40px;background:rgba(10,30,26,.6);border:2px solid rgba(255,255,255,.12)}
.box.ok{border-color:rgba(61,220,151,.7)}
.box h3{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:800;font-size:36px;letter-spacing:2px}
.box .bad{color:#ff6b6b}.box .good{color:#3ddc97}
.box p{display:flex;gap:20px;align-items:center;font-size:36px;margin-top:16px;line-height:1.25;color:#f2f7f5}
.box p i{flex:none;font-style:normal;font-weight:800;font-size:34px;width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.bx{background:#ff6b6b;color:#0d1714}.gk{background:#3ddc97;color:#0d1714}
.cta{margin-top:auto;align-self:flex-start;background:#0d1714;color:#fff;font-weight:700;font-size:44px;padding:28px 52px;border-radius:50px}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600;color:#c9d9d2}
.foot.dk{color:#0d1714}
.brand{display:flex;align-items:center;gap:16px}
.brand .t{font-weight:700;font-size:40px;color:#fff;line-height:1}
.brand .t small{display:block;font-size:20px;font-weight:600;letter-spacing:4px;color:#c9d9d2;margin-top:6px}
.dk .t{color:#0d1714}.dk small{color:#0d1714 !important}
.arrow{font-weight:700;color:#3ddc97;font-size:30px}
.circ{width:300px;height:300px;border-radius:50%;object-fit:cover;border:6px solid #3ddc97;align-self:flex-start;margin-top:30px}
"""

LOGO = """<div class="brand"><svg width="70" height="70" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3ddc97"/><stop offset="1" stop-color="#0d7f7e"/></linearGradient></defs><rect width="70" height="70" rx="18" fill="url(#g)"/><path d="M35 14c-11 0-20 7.5-20 17 0 4.5 2 8.6 5.4 11.6L17 53l9.6-4.6c2.7.9 5.6 1.4 8.4 1.4 11 0 20-7.5 20-17S46 14 35 14z" fill="#fff"/><rect x="26" y="26" width="18" height="15" rx="3" fill="#0d7f7e"/><path d="M30 34l3.5 3.5L41 30" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg><div class="t">AutoZap<small>ATENDIMENTO</small></div></div>"""

def foot(n, dark=False, arrow=True):
    right = '<span class="arrow">Arraste para o lado →</span>' if arrow else ''
    return f'<div class="foot {"dk" if dark else ""}"><span>@autozapatendimento</span>{LOGO}</div>'

def page(bg_html, inner, n, total=6, dark=False, arrow=False):
    return (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{bg_html}'
            f'<div class="wrap">{inner}</div>{foot(n, dark)}</body></html>')

def num(n): return f'<div class="num">{n:02d}/06</div>'

slides = []
BG = f'<div class="bg" style="background-image:url({FISIO})"></div><div class="shade"></div>'
# 1 capa
slides.append(page(BG,
  '<div class="pill">Oficina mecânica</div>'
  '<img class="circ" src="' + FISIO + '">'
  '<div class="sub" style="margin-top:36px;font-size:40px">Pergunta igual, dia inteiro, e o serviço parado</div>'
  '<div class="h" style="margin-top:20px"><span class="w">VOCÊ RESPONDE</span><br><span class="w">A MESMA</span><br><span class="g">COISA O DIA TODO</span></div>'
  '<div style="margin-top:auto;margin-bottom:120px" class="arrow">Arraste para o lado →</div>', 1))
# 2
slides.append(page(BG,
  num(2) + '<div class="h h2"><span class="w">AS MESMAS</span><br><span class="g">PERGUNTAS</span><br><span class="w">DE SEMPRE</span></div>'
  '<div class="checks">'
  '<div class="ck"><i>✓</i>Quanto custa a troca de óleo?</div>'
  '<div class="ck"><i>✓</i>Tem vaga para amanhã cedo?</div>'
  '<div class="ck"><i>✓</i>Qual o endereço e o horário?</div>'
  '<div class="ck"><i>✓</i>Cada resposta tira você do serviço</div></div>', 2))
# 3
slides.append(page(BG,
  num(3) + '<div class="h h2"><span class="w">QUANTO ISSO</span><br><span class="g">CUSTA?</span></div>'
  '<div class="sub" style="font-size:40px">Conta de exemplo, só para visualizar:</div>'
  '<div class="card"><div class="lab">20 perguntas iguais por dia, respondidas na mão</div>'
  '<div class="big">2 HORAS</div><div class="small">por dia só no WhatsApp, sem trabalhar no carro</div></div>', 3))
# 4
slides.append(page(BG,
  num(4) + '<div class="h h2"><span class="w">O QUE O AUTOZAP</span><br><span class="g">FAZ POR VOCÊ</span></div>'
  '<div class="lst">'
  '<div class="ln"><b>1</b>Cliente vê preços e horários pelo link</div>'
  '<div class="ln"><b>2</b>Respostas prontas para as perguntas de sempre</div>'
  '<div class="ln"><b>3</b>Agenda a revisão sozinho</div>'
  '<div class="ln"><b>4</b>Confirmação e lembrete no WhatsApp</div>'
  '<div class="ln"><b>5</b>Fila de espera para a vaga que sobrar</div></div>', 4))
# 5
slides.append(page(BG,
  num(5) + '<div class="h h2"><span class="w">ANTES E</span><br><span class="g">DEPOIS</span></div>'
  '<div class="two">'
  '<div class="box"><h3 class="bad">ANTES</h3>'
  '<p><i class="bx">✕</i>Você para o serviço para responder</p>'
  '<p><i class="bx">✕</i>O cliente desiste sem resposta rápida</p></div>'
  '<div class="box ok"><h3 class="good">COM O AUTOZAP</h3>'
  '<p><i class="gk">✓</i>Respostas prontas, a qualquer hora</p>'
  '<p><i class="gk">✓</i>Você fica no carro, não no celular</p></div></div>', 5))
# 6 verde
slides.append(page('<div class="green"></div>',
  '<div class="num" style="color:#0d1714">06/06</div>' + '<div class="h h2 dark" style="font-size:100px"><span class="w" style="color:#0d1714">CHEGA DE</span><br><span style="color:#0d1714">RESPONDER</span><br><span style="color:#fff">A MESMA COISA.</span></div>'
  '<div class="sub" style="color:#0d1714;font-size:38px">Teste o <b>AutoZap Atendimento</b> por <b>7 dias grátis</b>. O link está na bio.</div>'
  '<div class="cta" style="margin-top:200px">Link na bio ↗</div>', 6, dark=True))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width':1080,'height':1350})
    for i, html in enumerate(slides, 1):
        pg.set_content(html); pg.wait_for_timeout(400)
        pg.screenshot(path=f'{OUT}/{i:02d}.jpg', type='jpeg', quality=90)
    b.close()
print('ok')
