#!/usr/bin/env python3
"""Builds the NexGen static pages into ../site. Shared header, footer and metadata live here once."""
import json, re, html, pathlib, sys
SRC=pathlib.Path(__file__).parent; OUT=SRC.parent; META=json.loads((SRC/'meta.json').read_text('utf8'))
BASE='https://www.nexgen-engineering.com.au/'; MAIL='admin@nexgen-engineering.com.au'; WA='https://wa.me/61428619259'; MAP='https://maps.app.goo.gl/oAN5bYqvKxr8TdjGA'
V='20270103'
from PIL import Image
def size(f):
    with Image.open(OUT/f) as i: return i.size
def img(name,alt,sizes='100vw',cls='',lazy=True,w=None,extra=''):
    """<img> with srcset from every generated width"""
    fs=sorted((OUT/'assets/img').glob(name+'-[0-9]*.webp'),key=lambda p:int(p.stem.rsplit('-',1)[1]))
    if not fs: fs=[OUT/f'assets/img/{name}.webp']
    big=fs[-1]; W,H=size(big.relative_to(OUT)); src=f'assets/img/{fs[0].name}'
    ss=', '.join(f'assets/img/{f.name} {size(f.relative_to(OUT))[0]}w' for f in fs) if len(fs)>1 else ''
    a=f'<img src="{src}"'+(f' srcset="{ss}" sizes="{sizes}"' if ss else '')+f' width="{W}" height="{H}" alt="{html.escape(alt,quote=True)}"'
    return a+(f' class="{cls}"' if cls else '')+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')+extra+'>'

NAV=[('services.html','Services'),('projects.html','Projects'),('about.html','About'),('capabilities.html','Capability statement')]
def header(page):
    li=''.join(f'<li><a href="{u}"{" aria-current=page" if u==page else ""}>{t}</a></li>' for u,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd navy"><div class="wrap hd__in">
<a class="brand" href="index.html"><img src="assets/img/crest.webp" width="127" height="112" alt=""><span>NexGen Engineering<b class="cx"> Consultants</b><span>Structural, civil<b class="cx"> drainage</b>, BIM</span></span></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav"><i></i><span>Menu</span></button>
<nav class="nav" id="nav" aria-label="Main"><ul>{li}<li><a class="btn btn--sm" href="contact.html"{" aria-current=page" if page=="contact.html" else ""}>Request a fee proposal</a></li></ul></nav>
</div></header>'''
PAUSE='<button class="pause" type="button" aria-pressed="false"><i></i><span>Pause motion</span></button>'
def film(name='emblem-charge',eager=False,small=False):
    """the brand emblem clip: poster first, the clip is fetched only when it is about to be seen"""
    s=f'<source media="(max-width:61.99rem)" srcset="assets/img/{name}-s.webp" width="640" height="496">' if small else ''
    return f'<div class="film" aria-hidden="true" data-film="{name}"{" data-small" if small else ""}><picture>{s}<img src="assets/img/{name}.webp" width="1280" height="496" alt=""{" fetchpriority=high" if eager else " loading=lazy decoding=async"}></picture></div>'
def closing(h='Start your <em>project.</em>',p='Send the drawings you have, or a few photos and a short description. We aim to reply within one business day.',q=''):
    return f'''<section class="sec close navy" id="contact">{film()}<div class="wrap">
<h2 class="rv">{h}</h2>
<div class="stack rv" style="margin-top:1.5rem;--i:1"><p class="lead">{p}</p><div class="acts"><a class="btn" href="contact.html{q}">Request a fee proposal</a><a class="tlink" href="mailto:{MAIL}">{MAIL}</a></div></div>
</div></section>'''
FOOT=f'''<footer class="ft navy"><div class="wrap">
<div class="ft__g">
<div><img src="assets/img/logo.webp" width="400" height="141" alt="NexGen Engineering" loading="lazy"><p>Structural and civil engineering, drainage, BIM and fabrication detailing. Melbourne, Victoria.</p><ul class="soc"><li><a href="https://www.linkedin.com/company/nexgen-engineering-nge/" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="https://www.instagram.com/nexgen_engineering/" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/nexgenengineeringconsultants" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.youtube.com/@NexGenEngineeringConsultants" target="_blank" rel="noopener">YouTube</a></li></ul></div>
<div><h2>Pages</h2><ul><li><a href="services.html">Services</a></li><li><a href="projects.html">Projects</a></li><li><a href="about.html">About</a></li><li><a href="capabilities.html">Capability statement</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h2>Local services</h2><ul><li><a href="structural-engineer-doncaster-manningham.html">Structural engineer, Doncaster and Manningham</a></li><li><a href="stormwater-drainage-osd-melbourne.html">Stormwater, OSD and LPOD, Melbourne</a></li><li><a href="footing-movement-crack-inspection-melbourne.html">Cracked wall and footing inspections</a></li></ul></div>
<div><h2>Contact</h2><address><a href="mailto:{MAIL}">{MAIL}</a><br><a href="{WA}" target="_blank" rel="noopener">WhatsApp +61 428 619 259</a><br><a href="{MAP}" target="_blank" rel="noopener">1096 Doncaster Road, Doncaster East VIC 3109</a><br>Office and correspondence, by appointment</address>
</div>
</div>
<div class="ft__legal">{PAUSE}<p>© 2016–2027 NexGen Engineering Consultants Pty Ltd. ABN 48 615 538 059. All rights reserved.</p>
<p>Engineering services are subject to agreed scope, available information, site conditions, applicable Australian Standards, authority requirements and written proposal acceptance. Information on this website is general in nature and does not constitute project-specific engineering advice.</p></div>
</div></footer>'''

def graph(page):
    g=json.loads(json.dumps(META[page]['graph']))
    for n in g['@graph']:
        if n['@type']=='ProfessionalService':
            n['sameAs']=['https://www.linkedin.com/company/nexgen-engineering-nge/','https://www.instagram.com/nexgen_engineering/','https://www.facebook.com/nexgenengineeringconsultants','https://www.youtube.com/@NexGenEngineeringConsultants']
            n['image']=BASE+'assets/og-nexgen.jpg'; n['email']=MAIL; n.pop('openingHoursSpecification',None)
            n['description']='Melbourne structural and civil engineering consultancy, led by a Registered Professional Engineer of Victoria. Structural design, civil drainage, BIM, fabrication detailing, inspections and construction support.'
            n['hasCredential']=[{'@type':'EducationalOccupationalCredential','credentialCategory':'Professional Registration','name':'Registered Professional Engineer of Victoria PE0017930'}]
        if n['@type']=='Person': n['jobTitle']='Director and Principal Engineer'; n['image']=BASE+'assets/img/hamed-869.webp'
    return g
def page(name,body,title=None,desc=None,head='',foot=True):
    h=META.get(name); title=title or h['title']; desc=desc or h['desc']
    url=BASE+('' if name=='index.html' else name); e=lambda s:html.escape(s,quote=True)
    g=graph(name) if h else None
    if g:
        for n in g['@graph']:
            if n['@type']=='WebPage': n['name']=title; n['description']=desc
    doc=f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#081423">
<meta property="og:type" content="website"><meta property="og:site_name" content="NexGen Engineering Consultants"><meta property="og:locale" content="en_AU">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/og-nexgen.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Illustrative structural and stormwater model by NexGen Engineering">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.png" type="image/png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/plex-sans.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/plex-sans-italic.woff2" as="font" type="font/woff2" crossorigin>
{head}<link rel="stylesheet" href="css/site.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
<script src="js/site.js?v={V}" defer></script>
{f'<script type="application/ld+json">{json.dumps(g,ensure_ascii=False,separators=(",",":"))}</script>' if g else '<meta name="robots" content="noindex">'}
</head>
<body>
{header(name)}
<main id="main">
{body}
</main>
{FOOT}
</body>
</html>
'''
    (OUT/name).write_text(doc,'utf8'); print('built',name,len(doc))
if __name__=='__main__':
    sys.modules['build']=sys.modules['__main__']
    sys.path.insert(0,str(SRC)); import pages; pages.build()
