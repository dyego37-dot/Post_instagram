# LAYOUT PADRÃO DOS CARROSSÉIS DO @autozapatendimento — aprovado pelo Dyego em 19/12/2026
# ("mistura da opção 1 com a 2"): fundo em degradê verde-claro da logo (nunca branco),
# foto em arco com borda branca, balões e cartões brancos, números em degradê menta->petróleo,
# títulos escuros com destaque em degradê; último slide no degradê forte da logo.
# Uso: veja build_autozap_2026-12-20.py. Cores e regras de foto em autozap_padrao.py.
import base64
from playwright.sync_api import sync_playwright
from autozap_padrao import LOGO_SVG, foto_ok

def foto(caminho):
    foto_ok(caminho)
    ext = 'jpeg' if caminho.lower().endswith(('.jpg', '.jpeg')) else 'png'
    return f'data:image/{ext};base64,' + base64.b64encode(open(caminho, 'rb').read()).decode()

def _logo(s, cor='#0b3b36', sub='#0d7f7e'):
    return (f'<div style="display:flex;align-items:center;gap:14px">{LOGO_SVG.format(s=s)}'
            f'<div style="font-weight:700;font-size:{int(s*.56)}px;color:{cor};line-height:1">AutoZap'
            f'<div style="font-size:{int(s*.24)}px;letter-spacing:4px;color:{sub};margin-top:6px;font-weight:600">ATENDIMENTO</div></div></div>')

CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Poppins',sans-serif;color:#0b3b36;
background:linear-gradient(160deg,#d9f7ea 0%,#a9ecd3 45%,#5fd3b6 100%)}
body.forte{background:linear-gradient(150deg,#46e0a2 0%,#17b39a 45%,#0d7f7e 100%);color:#fff}
.H{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:.95}
.ring{position:absolute;border-radius:50%;border:2px solid rgba(255,255,255,.55)}
.forte .ring{border-color:rgba(255,255,255,.2)}
.hl{background:linear-gradient(90deg,#0fa07a,#0d7f7e);-webkit-background-clip:text;color:transparent}
.forte .hl{background:none;color:#0a3f3a}
.chip{display:inline-block;padding:12px 26px;border-radius:40px;background:#0d7f7e;color:#fff;font-weight:700;font-size:28px;margin-right:10px}
.chip.am{background:#ffd84d;color:#0b3b36}
.bal{position:absolute;background:#fff;border-radius:28px;box-shadow:0 20px 50px rgba(13,90,80,.20);padding:22px 30px;font-size:30px;font-weight:600;color:#0b3b36}
.dot{display:inline-block;width:20px;height:20px;border-radius:50%;background:#3ddc97;margin-right:14px;vertical-align:middle}
.num{font-weight:700;color:#0d7f7e;font-size:30px;letter-spacing:3px}
.forte .num{color:#0a3f3a}
.it{display:flex;gap:24px;align-items:center;background:#fff;border-radius:28px;padding:28px 34px;font-size:35px;font-weight:600;line-height:1.25;box-shadow:0 14px 40px rgba(13,90,80,.14)}
.n{flex:none;width:62px;height:62px;border-radius:20px;background:linear-gradient(135deg,#3ddc97,#0d7f7e);color:#fff;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center}
.n.x{background:#e3f1ec;color:#0d7f7e}
.sub{font-size:38px;font-weight:500;line-height:1.3;margin-top:28px;color:#13514a}
.big{background:#fff;border-radius:36px;padding:44px;margin-top:46px;box-shadow:0 20px 50px rgba(13,90,80,.16)}
.big .lab{font-size:32px;color:#3b6e66}
.big .v{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:900;font-size:130px;line-height:1;margin-top:14px}
.big .s{font-size:34px;color:#3b6e66;margin-top:12px}
.box{background:rgba(255,255,255,.55);border-radius:32px;padding:34px;margin-top:26px}
.box.ok{background:#fff;box-shadow:0 20px 50px rgba(13,90,80,.16)}
.box h3{font-family:'Roboto',sans-serif;font-stretch:75%;font-weight:800;font-size:36px;letter-spacing:2px;color:#3b6e66}
.box.ok h3{color:#0d7f7e}
.box .it{box-shadow:none;background:none;padding:14px 0 0}
.cta{display:inline-block;margin-top:50px;background:#0b3b36;color:#fff;font-weight:700;font-size:44px;padding:28px 52px;border-radius:50px}
"""

def _pag(corpo, forte=False):
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{"forte" if forte else ""}">{corpo}</body></html>'

def _titulo(linhas, tam=104):
    # linhas: lista de (texto, destaque)
    return f'<div class="H" style="font-size:{tam}px;margin-top:20px">' + '<br>'.join(
        f'<span class="hl">{t}</span>' if d else t for t, d in linhas) + '</div>'

def _rodape(forte=False):
    return f'<div style="position:absolute;left:70px;bottom:60px">{_logo(54, "#fff" if forte else "#0b3b36", "rgba(255,255,255,.8)" if forte else "#0d7f7e")}</div>'

def capa(foto_b64, chips, linhas, baloes=(), tam=100):
    """chips: [('Acupuntura', False), ('NOVIDADE', True=amarelo)] ; baloes: até 2 textos curtos."""
    bal = ''
    for i, b in enumerate(baloes[:2]):
        pos = 'left:70px;top:560px;max-width:460px' if i == 0 else 'left:150px;top:690px'
        conteudo = b if i == 0 else f'<span class="dot"></span>{b}'
        bal += f'<div class="bal" style="{pos}">{conteudo}</div>'
    ch = ''.join(f'<span class="chip{" am" if a else ""}">{t}</span>' for t, a in chips)
    return _pag(f"""<div class=ring style="width:900px;height:900px;right:-420px;top:-300px"></div><div class=ring style="width:600px;height:600px;right:-270px;top:-150px"></div>
<div style="position:absolute;left:70px;top:70px">{_logo(64)}</div>
<div style="position:absolute;right:60px;top:160px;width:560px;height:660px;border-radius:280px 280px 40px 40px;background:url({foto_b64}) center 25%/cover;border:10px solid #fff;box-shadow:0 30px 70px rgba(13,90,80,.25)"></div>
{bal}
<div style="position:absolute;left:70px;right:70px;bottom:100px">{ch}{_titulo(linhas, tam)}
<div style="margin-top:22px;font-size:30px;font-weight:700;color:#0d7f7e">Arraste para o lado →</div></div>""")

def _interno(n, total, linhas, miolo, tam=104):
    return _pag(f"""<div class=ring style="width:800px;height:800px;left:-400px;bottom:-400px"></div><div class=ring style="width:700px;height:700px;right:-380px;top:-350px"></div>
<div style="position:absolute;left:70px;right:70px;top:80px"><div class="num">{n:02d} / {total:02d}</div>{_titulo(linhas, tam)}{miolo}</div>{_rodape()}""")

def lista(n, total, linhas, itens, numerada=True, tam=104):
    its = ''.join(f'<div class="it"><div class="n">{i+1 if numerada else "✓"}</div>{t}</div>' for i, t in enumerate(itens))
    return _interno(n, total, linhas, f'<div style="display:flex;flex-direction:column;gap:20px;margin-top:50px">{its}</div>', tam)

def numero(n, total, linhas, sub, rotulo, valor, pequeno, tam=104):
    return _interno(n, total, linhas, f'<div class="sub">{sub}</div><div class="big"><div class="lab">{rotulo}</div>'
                    f'<div class="v hl">{valor}</div><div class="s">{pequeno}</div></div>', tam)

def antes_depois(n, total, linhas, antes, depois, tam=104):
    a = ''.join(f'<div class="it"><div class="n x">✕</div>{t}</div>' for t in antes)
    d = ''.join(f'<div class="it"><div class="n">✓</div>{t}</div>' for t in depois)
    return _interno(n, total, linhas, f'<div style="margin-top:30px"><div class="box"><h3>ANTES</h3>{a}</div>'
                    f'<div class="box ok"><h3>COM O AUTOZAP</h3>{d}</div></div>', tam)

def final(n, total, linhas, sub='Teste o <b>AutoZap Atendimento</b> por <b>7 dias grátis</b>. O link está na bio.', tam=100):
    return _pag(f"""<div class=ring style="width:900px;height:900px;right:-420px;top:-300px"></div><div class=ring style="width:700px;height:700px;left:-380px;bottom:-380px"></div>
<div style="position:absolute;left:70px;right:70px;top:90px"><div class="num">{n:02d} / {total:02d}</div>{_titulo(linhas, tam)}
<div class="sub" style="color:#fff;font-size:40px;margin-top:40px">{sub}</div><div class="cta">Link na bio ↗</div></div>{_rodape(True)}""", forte=True)

def story(capa_jpg):
    """Story 1080x1920 do carrossel: capa em destaque no fundo da marca."""
    img = foto(capa_jpg) if False else 'data:image/jpeg;base64,' + base64.b64encode(open(capa_jpg, 'rb').read()).decode()
    return f"""<html><head><meta charset="utf-8"><style>{CSS}body{{width:1080px;height:1920px}}</style></head><body>
<div class=ring style="width:1100px;height:1100px;right:-520px;top:-380px"></div><div class=ring style="width:900px;height:900px;left:-450px;bottom:-420px"></div>
<div style="position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center">{_logo(80)}</div>
<div class="H" style="position:absolute;left:0;right:0;top:250px;text-align:center;font-size:96px">POST NOVO <span class="hl">NO PERFIL</span></div>
<div style="position:absolute;left:115px;top:400px;width:850px;height:1062px;border-radius:44px;background:url({img}) center/cover;border:10px solid #fff;box-shadow:0 40px 90px rgba(13,90,80,.3)"></div>
<div style="position:absolute;left:0;right:0;top:1560px;text-align:center"><div class="cta" style="margin:0">Toque e arraste para o lado →</div></div>
</body></html>"""

def renderizar(saida, slides, story_nome=None):
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, html in enumerate(slides, 1):
            pg.set_content(html); pg.wait_for_timeout(400)
            pg.screenshot(path=f'{saida}/{i:02d}.jpg', type='jpeg', quality=93)
        if story_nome:
            pg.set_viewport_size({'width': 1080, 'height': 1920})
            pg.set_content(story(f'{saida}/01.jpg')); pg.wait_for_timeout(400)
            pg.screenshot(path=f'{saida}/{story_nome}', type='jpeg', quality=93)
        b.close()
