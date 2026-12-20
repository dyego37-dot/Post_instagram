import json, subprocess, os, sys
from playwright.sync_api import sync_playwright
env=json.load(open('env.json'))['env']
fps=30; T=31.36; n=int(T*fps)
only=[int(x) for x in sys.argv[1:]]
os.makedirs('fr',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file:///home/claude/reel_boneca/reel.html'); pg.wait_for_timeout(500)
    sm=0
    for i in range(n):
        o=env[i] if i<len(env) else 0
        sm=sm*0.35+o*0.65
        if only and i not in only: continue
        pg.evaluate(f'render({i/fps},{sm})')
        pg.screenshot(path=f'fr/{i:04d}.jpg',type='jpeg',quality=88)
    b.close()
