"""Export one <section id=...> of an HTML file to a one-page A4 PDF.
usage: python3 res_pdf.py resources.html <section-id> <out.pdf>"""
import asyncio, os, sys
from playwright.async_api import async_playwright
html, sec, out = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
async def m():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--allow-file-access-from-files'])
        pg = await b.new_page()
        await pg.goto('file://'+html); await pg.evaluate('document.fonts.ready')
        await pg.evaluate(f"document.querySelectorAll('section').forEach(s=>{{if(s.id!=='{sec}')s.remove()}})")
        await pg.wait_for_timeout(400)
        await pg.pdf(path=out, width='210mm', height='297mm', print_background=True)
        await b.close()
asyncio.run(m())
