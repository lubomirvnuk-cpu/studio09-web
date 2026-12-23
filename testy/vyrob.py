#!/usr/bin/env python3
"""Vyrobí testy áut (testy/<adresa>/index.html), zoznam testov (testy/index.html), blok s testami na titulke
(medzi značkami TESTY:START a TESTY:END v index.html) a v Poradni (rovnaké značky v poradna/index.html).

Texty testov sú v testy/texty.py. Fotky testu: testy/<adresa>/01.jpg, 02.jpg… (kópie z auta/<slug>/foto,
aby test ostal celý, aj keď sa auto predá). Cena a stav auta sa berú zo zoznamu CARS v index.html.

Spustenie:  python3 testy/vyrob.py     (po zmene ceny auta alebo po predaji spustiť znova)
"""
import html, json, os, re, sys
KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(KOREN, 'auta'), os.path.join(KOREN, 'testy')]
sys.dont_write_bytecode = True
from vyrob import nacitaj_auta, eur          # noqa: E402
from texty import TESTY                      # noqa: E402

WEB = 'https://studio09.sk'
ARW = '<svg class="arw" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
FIRMA = {"@type": "Organization", "name": "Studio09 s.r.o.", "url": WEB + "/", "logo": WEB + "/favicon.svg", "email": "info@studio09.sk"}
LUBO = {"@type": "Person", "name": "Ľubomír Vnuk", "url": WEB + "/#o-projekte"}


def nz(t):
    """nezalomiteľné medzery: jednopísmenové predložky, čísla s jednotkou, názvy modelov"""
    t = re.sub(r'(?<![\w&;])([aikosuvzAIKOSUVZ]) (?=\S)', '\\1\u00a0', t)
    t = re.sub(r'(?<=\d) (?=(km|kg|hod|metr|litr|l\b|koňmi|koní|€|%|kilomet|tis|mili|sekund|tony|min|Nm|kWh|kW|\d{3}\b))', '\u00a0', t)
    t = re.sub(r'\b([CEV])[ \u00a0](220|300)[ \u00a0]([de])\b', '\\1\u00a0\\2\u00a0\\3', t)
    t = re.sub(r'\bGLE[ \u00a0]350[ \u00a0]de\b', 'GLE\u00a0350\u00a0de', t)
    t = re.sub(r'(?<![\w/-])([eEëM]-\w+|\d+-tisíc|Mercedes-Benz)', r'<nobr>\1</nobr>', t)      # e-Rifter, E-čko sa nezalomí
    t = t.replace('3.0 TDI', '3.0\u00a0TDI').replace('i4 M50', 'i4\u00a0M50').replace('Hans Zimmer', 'Hans\u00a0Zimmer')
    return t.replace('\u00a0', '&nbsp;')


def holy(t):
    return html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\u00a0', ' ')


def kostra():
    """hlavička, päta a spodná lišta zo živého článku Poradne – nech sú všade rovnaké"""
    s = open(os.path.join(KOREN, 'poradna', 'plug-in-hybrid', 'index.html'), encoding='utf-8').read()
    s = s.replace('"../../', '"/')
    hd = s[s.index('<header>'):s.index('</header>') + 9]
    ft = s[s.index('<!-- PATA:START -->'):s.index('<!-- LISTA:END -->') + 18]
    return (re.sub(r' class="on"', '', hd).replace('data-k="testy"', 'data-k="testy" class="on"'),
            ft.replace(' class="on"', ''))


def hlava(title, desc, url, img, w, h, ld, typ='article'):
    e = html.escape
    return f'''<!DOCTYPE html>
<html lang="sk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Studio09</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0D1220">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="Studio09">
<meta property="og:locale" content="sk_SK">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/archivo-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/spolocne.css">
<link rel="stylesheet" href="/poradna/poradna.css?v=3">
<link rel="stylesheet" href="/testy/testy.css?v=5">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}</script>
<script src="/meranie.js" defer></script>
</head><body class="ts">
'''


def omrvinky(*p):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": WEB + u} for i, (n, u) in enumerate(p)]}


def p(t):
    if isinstance(t, list):        # tabuľka: prvý riadok je hlavička
        hl, *riadky = t
        return ('<table class="tb"><thead><tr>' + ''.join(f'<th>{nz(x)}</th>' for x in hl) + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<t{"h" if i == 0 else "d"}>{nz(x)}</t{"h" if i == 0 else "d"}>' for i, x in enumerate(r)) + '</tr>' for r in riadky)
                + '</tbody></table>')
    return f'<p class="p">{nz(t)}</p>'


def img(t, n, alt, lazy=True):
    return f'<img src="/testy/{t["adresa"]}/{n}.jpg" alt="{html.escape(alt)}" width="1440" height="1080"{" loading=\"lazy\"" if lazy else ""}>'


def zoznam(polozky):
    return f'<ul class="zl{" tri" if len(polozky) == 3 else ""}">' + ''.join(f'<li><b>{nz(a)}</b>{nz(b)}</li>' for a, b in polozky) + '</ul>'


def blok(t, b):
    k = b[0]
    if k == 'text':      # ('text', nadpis, [odseky], (fotka, alt), 'fl'|'')
        _, h, ods, f, strana = b
        nad = f'<h2>{nz(h)}</h2>' if h else ''
        return (f'<div class="rw {strana}"><div class="im">{img(t, *f)}</div><div>{nad}{"".join(p(x) for x in ods)}</div></div>')
    if k == 'veta':      # ('veta', text, (fotka, alt), nepovinný dovetok menším písmom)
        dov = f'<p>{nz(b[3])}</p>' if len(b) > 3 else ''
        return f'</div><section class="vt">{img(t, *b[2])}<blockquote><span>{nz(b[1])}</span>{dov}</blockquote></section><div class="tw">'
    if k == 'body':      # ('body', nadpis, úvod, [(tučné, text)], dovetok)
        _, h, uvod, pol, dov = b
        return (f'<div class="zz"><h2>{nz(h)}</h2>{p(uvod) if uvod else ""}{zoznam(pol)}'
                + (f'<p class="p rada">{nz(dov)}</p>' if dov else '') + '</div>')
    if k == 'bodyfoto':  # ('bodyfoto', nadpis, [(tučné, text)], (fotka, alt), strana)
        h, pol, f, strana = b[1:5]
        uvod = ''.join(p(x) for x in b[5]) if len(b) > 5 else ''
        return f'<div class="rw top {strana}"><div class="im{" vys" if len(pol) > 3 else ""}">{img(t, *f)}</div><div><h2>{nz(h)}</h2>{uvod}{zoznam(pol)}</div></div>'
    raise ValueError(k)


def karta(t):
    return (f'<a class="tk{" r" if t["smer"] == "vpravo" else ""}" href="/testy/{t["adresa"]}/"><span class="ph"><img src="/testy/{t["adresa"]}/{t["karta"]}.jpg" alt="" loading="lazy" width="1440" height="1080"></span>'
            f'<span class="tx"><span class="m">{nz(t["auto"])}</span><span class="n">{nz(t["podtitul"])}</span><span class="d">Test: {t["mesiac"]}{", auto je už predané" if t.get("predane") else ""}</span><i>Čítať test {ARW}</i></span></a>')


def stranka(t, auto, ine, hd, ft):
    url = f'{WEB}/testy/{t["adresa"]}/'
    ld = [{"@type": "Article", "headline": holy(f'{t["auto"]}: {t["podtitul"]}'), "description": t["popis"], "datePublished": t["zverejnene"],
           "dateModified": t["upravene"], "inLanguage": "sk", "mainEntityOfPage": url, "image": [url + 'foto.jpg'],
           "author": LUBO, "publisher": FIRMA, "about": {"@type": "Car", "name": t["celynazov"]}},
          omrvinky(('Studio09', '/'), ('Testy áut', '/testy/'), (holy(t['auto']), f'/testy/{t["adresa"]}/')),
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": holy(q), "acceptedAnswer": {"@type": "Answer", "text": holy(a)}} for q, a in t['otazky']]}]
    dostupne = auto and auto['avail'] in ('skladom', 'pripravujeme', 'rezervovane')
    if dostupne:
        kr = (f'<a class="kr" href="/auta/{auto["slug"]}/">{img(t, *t["zaver"]["foto"])}<span class="kr-t"><span><b>{nz(auto["make"] + " " + auto["model"])}</b>'
              f'<strong>{eur(auto["price"]).replace(" ", "&nbsp;")}</strong></span><span class="btn">Pozrieť auto {ARW}</span></span></a>')
    else:
        kr = (f'<a class="kr" href="/">{img(t, *t["zaver"]["foto"])}<span class="kr-t"><span><b>Toto auto je už predané</b></span>'
              f'<span class="btn">Aktuálna ponuka {ARW}</span></span></a>')
    znak = f' <small>({t["kod"]})</small>' if t.get('kod') else ''
    faq = ''.join(f'<details><summary>{nz(q)}</summary><p>{nz(a)}</p></details>' for q, a in t['otazky'])
    dalsie = '<div class="grp-t">Ďalší test</div>' + ''.join(karta(x) for x in ine[:1]) if ine else ''
    clanky = ('<div class="grp-t cl-t">Z Poradne</div><ul class="cl">' + ''.join(f'<li><a href="/poradna/{a}/">{nz(n)} {ARW}</a></li>' for a, n in t['clanky']) + '</ul>') if t.get('clanky') else ''
    return hlava(t['titulok'], t['popis'], url, url + 'foto.jpg', 1200, 630, ld) + hd + f'''
<main>
<section class="th">
 <div class="th-ph">{img(t, *t["hlavna"], lazy=False)}</div>
 <div class="th-t"><a class="back" href="/testy/">{ARW.replace('class="arw"', 'class="arw l"')} Testy áut</a>
  <h1>{nz(t["auto"])}{znak}<em>{nz(t["podtitul"])}</em></h1>
  <p class="th-m">Test: {t["mesiac"]}<br>Ľubomír Vnuk</p></div>
</section>
<article><div class="tw">
<div class="t-uv{" s-fotkou" if t.get("uvodfoto") else ""}"><div><p class="big">{nz(t["uvod"][0])}</p>{"".join(p(x) for x in t["uvod"][1:])}</div>{img(t, *t["uvodfoto"]) if t.get("uvodfoto") else ""}</div>
{chr(10).join(blok(t, b) for b in t["telo"])}
</div>
<section class="vk"><div class="vk-in"><div><h2>{nz(t["zaver"]["nadpis"])}</h2>{"".join(p(x) for x in t["zaver"]["text"])}<p class="rz">{nz(t["zaver"]["verdikt"])}</p></div>{kr}</div></section>
<div class="tw"><div class="fq"><h2>Časté otázky</h2><div class="faq">{faq}</div></div></div>
</article>
<div class="tw dl">{dalsie}{clanky}</div>
</main>
{ft}
</body></html>
'''.replace('<div class="tw">\n</div>', '')


def zoznam_testov(testy, hd, ft):
    desc = 'Testy a skúsenosti s autami, ktoré predávame: ako jazdia, koľko naozaj spotrebujú, čo im vyčítame a na čo sa pozrieť pri kúpe jazdeného.'
    ld = [{"@type": "CollectionPage", "name": "Testy áut", "description": desc, "url": WEB + '/testy/', "inLanguage": "sk", "publisher": FIRMA,
           "hasPart": [{"@type": "Article", "headline": holy(f'{t["auto"]}: {t["podtitul"]}'), "url": f'{WEB}/testy/{t["adresa"]}/', "datePublished": t["zverejnene"]} for t in testy]},
          omrvinky(('Studio09', '/'), ('Testy áut', '/testy/'))]
    f = testy[0]
    return hlava('Testy áut: skúsenosti z bežnej jazdy', desc, WEB + '/testy/', f'{WEB}/testy/{f["adresa"]}/foto.jpg', 1200, 630, ld, 'website') + hd + f'''
<main class="ix-t"><div class="tw">
<a class="back" href="/">{ARW.replace('class="arw"', 'class="arw l"')} Ponuka</a>
<h1>Testy áut</h1>
<p class="p">{nz('Skôr než auto predáme, pár dní s ním jazdíme. Prečítajte si, čo sa nám páčilo, čo mu vyčítame a na čo sa pozrieť, ak si taký model kupujete.')}</p>
<div class="tks">{''.join(karta(t) for t in testy)}</div>
</div></main>
{ft}
</body></html>
'''


def titulka(testy):
    """nízky pásik testov áut z ponuky (predané sa neukazujú); m.jpg = zmenšená fotka „pas“, autá na nej majú ísť doľava (skosená hrana potom nereže predok)"""
    pol = ''.join(f'<li><a href="/testy/{t["adresa"]}/"><span class="ph"><img src="/testy/{t["adresa"]}/m.jpg" alt="" loading="lazy" width="560" height="420"{t.get("pas_styl", "")}></span>'
                  f'<b>{nz(t["auto"])}</b><span class="n">{nz(t["podtitul"])}</span></a></li>' for t in testy)
    return (f'<!-- TESTY:START -->\n<section data-hdr="dark" id="testy" class="t-ink2"><div class="inner reveal">\n'
            f' <div class="shd"><h3>Testujeme autá z{"&nbsp;"}ponuky</h3><span class="rule"></span><a class="pz-all" href="/testy/">Prečítať testy {ARW}</a></div>\n'
            f' <ul class="tz">{pol}</ul>\n</div></section>\n<!-- TESTY:END -->')


def poradna(testy):
    kar = ''.join(f'<li><a href="/testy/{t["adresa"]}/"><span class="k-ph"><img src="/testy/{t["adresa"]}/{t["karta"]}.jpg" alt="" loading="lazy" width="1440" height="1080"></span>'
                  f'<b>{nz(t["auto"])}</b><span class="k-d">{nz(t["podtitul"][0].upper() + t["podtitul"][1:])}.</span><i>Čítať test {ARW}</i></a></li>' for t in testy[:2])
    return (f'<!-- TESTY:START -->\n<div class="grp" id="testy"><h2 class="grp-t">Testy áut z{"&nbsp;"}ponuky</h2><ul class="karty">{kar}</ul>'
            f'<p class="tst-v"><a href="/testy/">Všetky testy {ARW}</a></p></div>\n<!-- TESTY:END -->')


def vloz(subor, novy):
    s = open(subor, encoding='utf-8').read()
    s2 = re.sub(r'<!-- TESTY:START -->.*?<!-- TESTY:END -->', lambda m: novy, s, flags=re.S)
    assert novy in s2, subor
    open(subor, 'w', encoding='utf-8').write(s2)


def main():
    auta = {a.get('slug'): a for a in nacitaj_auta() if a.get('slug')}
    hd, ft = kostra()
    for t in TESTY:
        a = auta.get(t['slug'])
        t['predane'] = not (a and a['avail'] in ('skladom', 'pripravujeme', 'rezervovane'))
    ponuka = [t for t in TESTY if not t['predane']]
    for t in TESTY:
        ine = [x for x in TESTY if x['adresa'] == t['dalsi']]
        d = os.path.join(KOREN, 'testy', t['adresa']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(stranka(t, auta.get(t['slug']), ine, hd, ft))
    open(os.path.join(KOREN, 'testy', 'index.html'), 'w', encoding='utf-8').write(zoznam_testov(TESTY, hd, ft))
    vloz(os.path.join(KOREN, 'index.html'), titulka(ponuka))
    vloz(os.path.join(KOREN, 'poradna', 'index.html'), poradna(ponuka))
    print('Hotové:', ', '.join(t['adresa'] for t in TESTY))


if __name__ == '__main__':
    main()
