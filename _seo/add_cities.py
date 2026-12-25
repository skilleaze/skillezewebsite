#!/usr/bin/env python3
"""Adds the home towns that Skilleaze does not cover yet. Address: /town/keyword/ like every other city.
Copies the Mangalore pages and changes the town, state, areas and main fields of work.
Run from the repo root:  python3 _seo/add_cities.py            (all towns below)
                         python3 _seo/add_cities.py udupi goa  (only these)
Check the areas and fields of each town before publishing. Running it again gives the same result."""
import datetime, glob, os, re, sys
K, L, G = "Karnataka", "Kerala", "Goa"
# slug: (name, state, five areas or nearby places, four fields of work; the first two are used most)
T = {
 "udupi": ("Udupi", K, "Manipal, Kunjibettu, Malpe, Ambalpady and Brahmavar", ["education", "healthcare", "hospitality", "banking"]),
 "sullia": ("Sullia", K, "Bellare, Aranthodu, Subrahmanya, Jalsoor and Sampaje", ["education", "agri-business", "healthcare", "retail"]),
 "bantwal": ("Bantwal", K, "BC Road, Panemangalore, Vittal, Melkar and Farangipete", ["retail", "agri-business", "education", "construction"]),
 "moodbidri": ("Moodbidri", K, "Vidyagiri, Alangar, Belvai, Shirthady and Mijar", ["education", "healthcare", "tourism", "retail"]),
 "karkala": ("Karkala", K, "Nitte, Bajagoli, Hebri, Belman and Miyar", ["education", "construction", "agri-business", "retail"]),
 "kasaragod": ("Kasaragod", L, "Vidyanagar, Kumbla, Uppala, Cherkala and Uduma", ["retail", "education", "healthcare", "tourism"]),
 "kanhangad": ("Kanhangad", L, "Hosdurg, Padannakkad, Pallikkara, Nileshwar and Bekal", ["retail", "healthcare", "tourism", "education"]),
 "payyanur": ("Payyanur", L, "Ezhimala, Perumba, Annur, Karivellur and Pilathara", ["education", "healthcare", "retail", "textiles"]),
 "thalassery": ("Thalassery", L, "Dharmadam, Koduvally, Mahe, Kuthuparamba and Temple Gate", ["healthcare", "education", "retail", "hospitality"]),
 "malappuram": ("Malappuram", L, "Kottakkal, Manjeri, Tirur, Kondotty and Valanchery", ["healthcare", "education", "retail", "banking"]),
 "manjeri": ("Manjeri", L, "Pandikkad, Malappuram, Areekode, Wandoor and Nilambur", ["healthcare", "retail", "education", "agri-business"]),
 "perinthalmanna": ("Perinthalmanna", L, "Angadippuram, Mankada, Melattur, Cherpulassery and Pattikkad", ["healthcare", "education", "retail", "banking"]),
 "aluva": ("Aluva", L, "Kalamassery, Edappally, Angamaly, Perumbavoor and Nedumbassery", ["manufacturing", "logistics", "education", "healthcare"]),
 "kottayam": ("Kottayam", L, "Ettumanoor, Changanassery, Pala, Kumarakom and Nagampadam", ["healthcare", "education", "media", "agri-business"]),
 "madikeri": ("Madikeri", K, "Kushalnagar, Virajpet, Gonikoppal, Somwarpet and Napoklu", ["hospitality", "agri-business", "education", "retail"]),
 "chikmagalur": ("Chikmagalur", K, "Mudigere, Koppa, Kadur, Aldur and Tarikere", ["agri-business", "hospitality", "education", "retail"]),
 "goa": ("Goa", G, "Panaji, Margao, Mapusa, Vasco da Gama and Ponda", ["hospitality", "tourism", "manufacturing", "shipping"]),
}
KEEP = ["Puttur, Mangalore, Karnataka, India", "Puttur, Karnataka", '"addressRegion":"Karnataka"']
def convert(t, slug):
    name, state, areas, f = T[slug]
    for i, k in enumerate(KEEP): t = t.replace(k, f"@@{i}@@")
    t = t.replace("Hampankatta, Kankanady, Surathkal, Bejai and Kadri", areas)
    t = t.replace("banking, healthcare, education and petrochemicals", f"{f[0]}, {f[1]}, {f[2]} and {f[3]}")
    t = t.replace("banking and healthcare", f"{f[0]} and {f[1]}")
    cap = f[0][0].upper() + f[0][1:]
    for w in ("Jobs", "Roles", "Professionals"): t = t.replace("Banking " + w, f"{cap} {w}")
    t = t.replace("Mangalore, Karnataka", f"{name}, {state}")
    t = re.sub(r"\bin Mangal?o?r?\u2026", "in " + name[:7] + "\u2026", t)
    t = t.replace("/mangalore/", f"/{slug}/").replace("Mangalore", name).replace("mangalore", slug)
    for i, k in enumerate(KEEP): t = t.replace(f"@@{i}@@", k)
    return t
def main():
    want = sys.argv[1:] or list(T); src = sorted(glob.glob("mangalore/**/index.html", recursive=True)); assert src, "Run this from the repo root"
    urls = []
    for slug in want:
        for p in src:
            q = slug + p[len("mangalore"):]; os.makedirs(os.path.dirname(q), exist_ok=True)
            open(q, "w", encoding="utf-8").write(convert(open(p, encoding="utf-8").read(), slug)); urls.append("https://www.skilleaze.com/" + q[:-len("index.html")])
    done = [s for s in T if os.path.exists(s + "/index.html")]
    urls = ["https://www.skilleaze.com/" + p[:-len("index.html")] for s in done for p in sorted(glob.glob(s + "/**/index.html", recursive=True))]
    d = datetime.date.today().isoformat()
    open("sitemap-home-towns.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u in urls) + "\n</urlset>\n")
    s = open("sitemap-index.xml").read()
    if "sitemap-home-towns.xml" not in s: open("sitemap-index.xml", "w").write(s.replace("</sitemapindex>", "<sitemap><loc>https://www.skilleaze.com/sitemap-home-towns.xml</loc></sitemap>\n</sitemapindex>"))
    # list the towns on the locations page, after Mangalore
    loc = open("locations/index.html", encoding="utf-8").read(); m = re.search(r'<a [^>]*href="(?:\.\.)?/mangalore/"[^>]*>.*?</a>', loc, re.S)
    if m:
        extra = "".join("\n" + m[0].replace("/mangalore/", f"/{x}/").replace("Mangalore", T[x][0]).replace("Karnataka", T[x][1]) for x in done if f'/{x}/">' not in loc)
        open("locations/index.html", "w", encoding="utf-8").write(loc.replace(m[0], m[0] + extra, 1))
    print(f"Wrote {len(want) * len(src)} pages for {len(want)} towns.")
main()
