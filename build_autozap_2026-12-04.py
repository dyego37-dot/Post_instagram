import base64
from playwright.sync_api import sync_playwright

LOGO = 'data:image/png;base64,' + base64.b64encode(open('logo_t.png','rb').read()).decode()

WAVES = ''.join(
    f'<path d="M0 {120+i*6} C 270 {40+i*9}, 540 {200-i*7}, 810 {110+i*4} S 1080 {60+i*8}, 1080 {90+i*5}" '
    f'stroke="rgba(47,140,255,{0.10+i*0.012})" stroke-width="1.6" fill="none"/>' for i in range(16))

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:'Poppins',sans-serif;color:#fff;background:#020409;position:relative;overflow:hidden;text-transform:uppercase}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 42%,rgba(20,90,220,.35) 0%,rgba(5,20,60,.25) 45%,transparent 75%),radial-gradient(circle at 100% 0%,rgba(30,120,255,.35),transparent 30%),radial-gradient(circle at 0% 100%,rgba(30,120,255,.25),transparent 30%)}
.waves{position:absolute;left:0;right:0;bottom:-20px;height:300px}
.wrap{position:relative;height:100%;padding:60px 70px 70px;display:flex;flex-direction:column;align-items:center;text-align:center}
.logo{width:380px;height:250px;background:url(LOGO) center/contain no-repeat;filter:drop-shadow(0 0 30px rgba(40,130,255,.5))}
.kicker{font-weight:700;font-size:34px;letter-spacing:1px;margin-top:20px}
.kicker b{color:#2f9bff}
.w{background:linear-gradient(180deg,#ffffff 0%,#dfe6f0 55%,#9aa6b8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 6px rgba(0,0,0,.6))}
.b{background:linear-gradient(180deg,#5ec2ff 0%,#2b8cff 50%,#1560e8 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(40,140,255,.55))}
h1{font-weight:700;font-size:104px;line-height:1.02;letter-spacing:-1px;-webkit-text-stroke:1.5px transparent}
h2{font-weight:700;font-size:78px;line-height:1.06;letter-spacing:-1px}
.mid{margin:auto 0;padding-top:40px;width:100%}
.list{margin-top:46px;display:flex;flex-direction:column;gap:22px;width:100%}
.item{display:flex;align-items:center;gap:26px;padding:22px 34px;border-radius:22px;background:linear-gradient(90deg,rgba(25,80,190,.35),rgba(10,25,60,.25));border:2px solid rgba(60,150,255,.55);font-weight:700;font-size:40px;text-align:left;box-shadow:0 0 25px rgba(40,130,255,.15)}
.item i{font-style:normal;flex:none;width:62px;height:62px;border-radius:50%;background:#1f7bff;display:flex;align-items:center;justify-content:center;font-size:32px;box-shadow:0 0 18px rgba(40,140,255,.7)}
.item.x i{background:#c62f3f;box-shadow:0 0 18px rgba(230,60,80,.6)}
.sub{font-size:36px;font-weight:500;color:#c3d3ee;margin-top:36px;text-transform:none}
.stores{display:flex;flex-wrap:wrap;justify-content:center;gap:20px;margin-top:50px}
.store{padding:24px 38px;border-radius:20px;font-size:40px;font-weight:700;background:rgba(20,70,180,.3);border:2px solid #2f8cff;box-shadow:0 0 22px rgba(40,140,255,.3)}
.cta{margin-top:50px;padding:38px 60px;border-radius:26px;background:linear-gradient(180deg,#3aa0ff,#1560e8);font-size:56px;font-weight:700;box-shadow:0 0 40px rgba(40,140,255,.6)}
.foot{width:100%;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600;color:#7f97c4;margin-top:20px}
.arrow{color:#fff;background:rgba(47,140,255,.25);border:2px solid #2f8cff;padding:14px 30px;border-radius:40px}
""".replace('LOGO', LOGO)

def page(inner, n, total=6, last=False):
    foot = f'<div class="foot"><span>{n}/{total}</span>' + ('<span></span>' if last else '<span class="arrow">ARRASTE ➜</span>') + '</div>'
    return (f'<html><head><style>{CSS}</style></head><body><div class="glow"></div>'
            f'<svg class="waves" viewBox="0 0 1080 300" preserveAspectRatio="none">{WAVES}</svg>'
            f'<div class="wrap"><div style="margin-top:70px;font-size:76px;font-weight:700;letter-spacing:2px"><span class="w">AUTO</span><span class="b">ZAP</span></div><div style="font-size:28px;font-weight:600;color:#7f97c4;letter-spacing:6px;margin-top:6px">ATENDIMENTO</div>{inner}{foot}</div></body></html>')

slides = [
 page('<div class="mid"><div class="kicker">AGENDA, <b>PRESTA ATENÇÃO</b></div>'
      '<h1 style="margin-top:40px"><span class="w">VOCÊ PASSA O DIA</span><br><span class="w">RESPONDENDO</span><br><span class="b">“TEM HORÁRIO?”</span></h1>'
      '<div class="sub">E enquanto você responde, a cliente já foi para outro lugar…</div></div>', 1),
 page('<div class="mid"><h2><span class="w">A ROTINA NO</span><br><span class="b">WHATSAPP</span></h2><div class="list">'
      '<div class="item"><i>1</i>Cliente pergunta o horário</div>'
      '<div class="item"><i>2</i>Você confere a agenda na mão</div>'
      '<div class="item"><i>3</i>Marca, anota e confirma</div>'
      '<div class="item"><i>4</i>Cliente esquece e não aparece</div>'
      '<div class="item"><i>5</i>Recomeça tudo de novo</div></div></div>', 2),
 page('<div class="mid"><h2><span class="w">E NO DIA QUE</span><br><span class="b">A AGENDA FALHA…</span></h2><div class="list">'
      '<div class="item x"><i>✕</i>Dois clientes pedem o mesmo horário</div>'
      '<div class="item x"><i>✕</i>Uma vaga abre e ninguém sabe</div>'
      '<div class="item x"><i>✕</i>A mensagem à noite fica sem resposta</div></div>'
      '<div class="sub">Horário vago é dinheiro que não volta.</div></div>', 3),
 page('<div class="mid"><h2><span class="w">O AUTOZAP QUE</span><br><span class="b">MARCA SOZINHO</span></h2><div class="list">'
      '<div class="item"><i>✓</i>Cliente marca pelo link, a qualquer hora</div>'
      '<div class="item"><i>✓</i>Lembrete no WhatsApp 1 dia antes</div>'
      '<div class="item"><i>✓</i>E mais um 2 horas antes</div>'
      '<div class="item"><i>✓</i>Fila de espera chama quem pode ocupar a vaga</div></div></div>', 4),
 page('<div class="mid"><div class="kicker">FEITO PARA QUEM <b>ATENDE</b></div><h2 style="margin-top:20px"><span class="w">CLÍNICAS, SALÕES</span><br><span class="b">E CONSULTÓRIOS</span></h2>'
      '<div class="stores"><div class="store">CLÍNICAS</div><div class="store">SALÕES</div><div class="store">MANICURE</div><div class="store">PSICÓLOGOS</div><div class="store">NUTRICIONISTAS</div></div>'
      '<div class="sub">Você atende. A agenda se cuida sozinha.</div></div>', 5),
 page('<div class="mid"><div class="kicker">MENOS <b>MENSAGEM NO CELULAR</b></div><h2 style="margin-top:30px"><span class="w">DEIXE O CLIENTE</span><br><span class="b">MARCAR SOZINHO</span></h2>'
      '<div class="cta">TESTE 7 DIAS GRÁTIS</div>'
      '<div class="sub">Link na bio, e configure uma vez só.</div></div>', 6, last=True),
]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width':1080,'height':1350})
    for i, html in enumerate(slides, 1):
        pg.set_content(html); pg.wait_for_timeout(300)
        pg.screenshot(path=f'posts/2026-12-04-autozap-horario/{i:02d}.jpg', type='jpeg', quality=88)
    b.close()
print('ok')
