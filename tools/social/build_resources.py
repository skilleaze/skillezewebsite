import json, html, os
import os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
items=json.load(open(f'{R}/resources/resources.json'))
FONTS='<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Cormorant+Garamond:wght@600;700&family=Lato:wght@400;700;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/kw.css?v=ui3">'
HEADER='<header><a href="/"><img src="/assets/wordmark-blue.webp" alt="Skilleaze" width="150" height="46" style="height:46px;width:auto"></a><nav><a href="/#services">Services</a><a href="/resources/">Free resources</a><a href="/blog/">Blog</a><a href="/about/">About</a></nav></header>'
FOOTER='<footer><span>© 2026 <strong style="color:#042D7C">Skilleaze Global LLP</strong> · Career Simplified</span><span><a href="/policies/#privacy">Privacy</a><a href="/policies/#terms">Terms</a><a href="/resources/">Free resources</a><a href="/blog/">Blog</a></span></footer>'
def wa(t): return 'https://wa.me/971567053289?text='+__import__('urllib.parse').parse.quote(t)
def page(title,desc,canon,body,noindex=False):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="robots" content="index, follow"><link rel="canonical" href="https://www.skilleaze.com{canon}"><meta name="theme-color" content="#042D7C"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><meta property="og:type" content="website"><meta property="og:site_name" content="Skilleaze"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="https://www.skilleaze.com{canon}">{FONTS}
<style>.dl{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.8fr);gap:clamp(28px,5vw,64px);align-items:center;padding:clamp(28px,5vw,64px) 0}}.prev{{border-radius:20px;overflow:hidden;border:1px solid var(--line);box-shadow:var(--shadow);background:#fff}}.prev img{{width:100%;height:auto}}.kwtag{{display:inline-block;background:#EEF3FF;color:#042D7C;border-radius:999px;padding:6px 14px;font-size:12px;font-weight:900;letter-spacing:.12em;margin-bottom:12px}}.rg{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px;padding-bottom:64px}}.rc{{display:flex;flex-direction:column;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:var(--shadow)}}.rc:hover{{transform:translateY(-2px)}}.rc img{{width:100%;aspect-ratio:4/3;object-fit:cover;object-position:top;border-bottom:1px solid var(--line)}}.rc div{{padding:20px 22px}}.rc h3{{margin:6px 0}}@media(max-width:760px){{.dl{{grid-template-columns:1fr}}}}</style></head><body>
{HEADER}<main class="w">{body}</main>{FOOTER}
<div class="sticky"><a href="{wa('Hi Skilleaze, I downloaded a free resource and I would like an ATS CV.')}" rel="nofollow"><img src="/assets/whatsapp.png" alt="">Chat on WhatsApp</a></div><script src="/sk-track.js?v=1" defer></script>
</body></html>'''
for it in items:
    f=f"/resources/files/{it['file']}"; img=f"/resources/img/{it['file'][:-4]}.webp"
    body=f'''<div class="bc"><a href="/">Home</a> › <a href="/resources/">Free resources</a> › {html.escape(it['title'])}</div>
<section class="dl" style="border:0"><div>
<span class="kwtag">FREE DOWNLOAD · PDF</span>
<h1>{html.escape(it['title'])}</h1>
<p style="font-size:19px;max-width:560px">{html.escape(it['subtitle'])}. {html.escape(it['description'])}</p>
<a class="btn" href="{f}" download style="padding:0 28px">Download the free PDF</a>
<a class="btn btn-cv" href="{wa('Hi Skilleaze, I got the '+it['title']+'. Can you write my ATS CV?')}" rel="nofollow">Get my CV done · AED 20 / ₹490 / $6</a>
<p class="small" style="margin-top:18px;color:var(--muted);font-size:14px">No sign-up needed. Free to use and share.</p>
</div><div class="prev"><img src="{img}" alt="Preview of the {html.escape(it['title'])}" width="900" height="1273"></div></section>
<section class="cta"><div class="k">Want it done for you?</div><h2>An ATS-friendly CV, written for your target role.</h2><p>AED 20 · ₹490 · $6 (50% off) · 99+ ATS-friendly templates · ready in 24 hours · lifetime free support.</p><a class="btn" href="{wa('Hi Skilleaze, I would like an ATS-friendly CV.')}" rel="nofollow"><img src="/assets/whatsapp.png" alt="">Chat on WhatsApp</a></section>'''
    os.makedirs(f"{R}/resources/{it['slug']}",exist_ok=True)
    open(f"{R}/resources/{it['slug']}/index.html",'w').write(page(f"Free {it['title']} | Skilleaze",it['description'],f"/resources/{it['slug']}/",body))
cards=''.join(f'''<a class="rc" href="/resources/{it['slug']}/"><img src="/resources/img/{it['file'][:-4]}.webp" alt="" loading="lazy"><div><span class="kwtag">{it['keyword']}</span><h3>{html.escape(it['title'])}</h3><p style="font-size:15px;color:var(--muted);margin:0">{html.escape(it['subtitle'])}</p></div></a>''' for it in sorted(items,key=lambda x:x['date'],reverse=True))
hub=f'''<div class="bc"><a href="/">Home</a> › Free resources</div><section style="border:0;padding-bottom:24px"><div class="k">Free downloads</div><h1>Free job-search resources</h1><p style="font-size:19px;max-width:640px">Checklists, guides and templates to help you job hunt in the UAE, GCC and beyond. Saw a keyword in our posts? Find the matching resource here.</p></section><div class="rg">{cards}</div>'''
open(f"{R}/resources/index.html",'w').write(page('Free Job-Search Resources | Skilleaze','Free CV checklists, ATS keyword guides and job-search resources from Skilleaze.','/resources/',hub))
print('built',len(items))
