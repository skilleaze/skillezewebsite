import asyncio,sys
from playwright.async_api import async_playwright
# slides.py html outdir prefix n
async def m():
    html,out,pre,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file://'+html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        for i in range(1,n+1):
            await pg.locator(f'#s{i}').screenshot(path=f'{out}/{pre}{i}.png')
        await b.close()
asyncio.run(m())
