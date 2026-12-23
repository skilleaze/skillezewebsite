import asyncio, json, re, sys, os
from playwright.async_api import async_playwright
html, srt, out, dur, fps = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
segs=json.loads(sys.argv[6])
def ts(x):
    h,m,r=x.split(':'); s,ms=r.split(','); return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
caps=[]
for blk in open(srt).read().strip().split('\n\n'):
    l=blk.split('\n'); a,b=l[1].split(' --> '); caps.append({'from':ts(a),'to':ts(b),'text':' '.join(l[2:])})
os.makedirs(out,exist_ok=True)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        await pg.evaluate(f'window.SEG={json.dumps(segs)};window.CAPS={json.dumps(caps)};window.DUR={dur}')
        n=int(dur*fps)
        for i in range(n):
            await pg.evaluate(f'render({i/fps})')
            await pg.screenshot(path=f'{out}/f{i:05d}.jpg',type='jpeg',quality=90)
        await b.close()
asyncio.run(m())
