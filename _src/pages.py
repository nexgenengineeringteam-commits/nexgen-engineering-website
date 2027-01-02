"""Page content. Wording follows Capability Statement REV E and the previous live site; no new claims."""
import html
from build import page, img, closing, film, PAUSE, V, MAIL, WA, MAP
from art import art

PREV = "Director’s experience"

# --------------------------------------------------------------------------- drawing
SECTION = '''<svg viewBox="50 205 1400 372" role="img" aria-labelledby="cd-t">
<title id="cd-t">Coordinated section through a building on a falling site: retaining wall and subsoil drain on the left, slab and edge beams in the centre, roof drainage, junction pit and legal point of discharge on the right. Illustrative, not to scale.</title>
<defs>
<pattern id="h" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><path d="M0 0H16" stroke="#3a5878" stroke-width="1.4"/></pattern>
<pattern id="ag" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r="1.5" fill="#9db1c7"/></pattern>
<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M0 0 10 5 0 10z" fill="#4ba3d9"/></marker>
</defs>
<path d="M68 286 287 314V443H236V467H349V443H310V387H360V456H399V401H949V534H989V391L1146 425V487H1181V427L1431 444V577H68Z" fill="url(#h)" opacity=".75"/>
<g fill="none" stroke="#7f97b0" stroke-width="1.6"><path d="M310 316 765 372M989 401 1431 455" stroke-dasharray="8 6"/><path d="M1282 222V577" stroke-dasharray="14 5 3 5"/></g>
<path d="M68 286 287 314M310 387H360M989 391 1146 425 1181 427 1431 444" fill="none" stroke="#fff" stroke-width="3"/>
<g data-p="conn"><path d="M338 249 673 229 1008 249" fill="none" stroke="#9db4cd" stroke-width="5" stroke-linejoin="round"/><path d="M367 249h11v122h-11zM971 249h11v122h-11z" fill="#4d6b8c" stroke="#b9cbe0" stroke-width="1.5"/><path d="M361 366h23v5h-23zM965 366h23v5h-23z" fill="#e8c785"/></g>
<g data-p="foot"><path d="M287 310h23v133h39v24H236v-24h51z" fill="#a9bacb" stroke="#fff" stroke-width="1.5"/><path d="M266 334h20v88h-20z" fill="url(#ag)"/></g>
<g data-p="foot pipe"><circle cx="274" cy="430" r="7" fill="#0a1828" stroke="#4ba3d9" stroke-width="2.5" stroke-dasharray="3 2"/></g>
<g data-p="foot level"><path d="M360 383H585V391H697V383H989V534H949V401H399V456H360Z" fill="#a9bacb" stroke="#fff" stroke-width="1.5"/></g>
<path data-p="foot" d="M430 449 1010 521M1270 553 1428 573" fill="none" stroke="#7f97b0" stroke-width="1.6" stroke-dasharray="12 5 2 5"/>
<g data-p="level"><path d="M360 371H585V383H360ZM697 371H989V383H697Z" fill="#d4a456"/><path d="M585 375H697V391H585Z" fill="#e8c785"/><path d="M585 371H697" stroke="#d4a456" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M755 356h18l-9 15z" fill="#d4a456"/></g>
<g data-p="pipe" fill="none" stroke="#4ba3d9" stroke-width="4"><path d="M1008 248h15v11h-15z" stroke-width="2.5"/><path d="M1016 259V427L1143 448" marker-end="url(#ar)"/><path d="M1181 461 1301 468" marker-end="url(#ar)"/><path d="M1147 426h34v60h-34z" fill="#0e2238" stroke-width="2.5"/><path d="M1305 442h27v50h-27z" stroke-width="2.5" stroke-dasharray="8 5"/></g>
<g font-size="19" font-weight="500" fill="#fff">
<g data-p="foot"><path d="M200 262 296 328" stroke="#8fa6be"/><text x="82" y="256">Retaining wall</text><path d="M1 0" /><path d="M379 456V508" stroke="#8fa6be"/><text x="340" y="528">Edge beam</text></g>
<g data-p="foot pipe" fill="#8cc9ef"><path d="M199 408 267 428" stroke="#4ba3d9"/><text x="82" y="402">Subsoil drain</text></g>
<g data-p="level"><path d="M448 284 440 372M641 312V382M766 312V354" stroke="#d4a456"/><text x="402" y="276" fill="#e8c785">Floor finishes</text><text x="556" y="304" fill="#e8c785">Wet-area set-down</text><text x="752" y="304" fill="#e8c785">Floor level</text><path d="M880 346V388" stroke="#8fa6be"/><text x="770" y="338">Structural slab level</text></g>
<g data-p="foot" fill="#9db1c7"><text x="520" y="438">Founding material, per geotechnical report</text></g>
<g data-p="pipe" fill="#8cc9ef"><path d="M1024 253h20" stroke="#4ba3d9"/><text x="1050" y="259">Gutter and downpipe</text><path d="M1080 438V498M1164 487V530" stroke="#4ba3d9"/><text x="1024" y="518">Pipe at fall</text><text x="1112" y="550">Junction pit</text><path d="M1318 400V440" stroke="#4ba3d9"/><text x="1298" y="370">Legal point</text><text x="1298" y="393">of discharge</text></g>
<text x="1296" y="236" fill="#9db1c7">Boundary</text>
</g></svg>'''

CHECKS = [('level', .35, 'Floor levels', 'Architectural levels against structural slab levels and set-downs.'),
          ('pipe', 1, 'Pipe falls', 'Stormwater inverts and falls against the legal point of discharge.'),
          ('foot', 0, 'Footings and walls', 'Footing and retaining wall levels against site grading and drainage.'),
          ('conn', .5, 'Connections', 'Members and connections against fabrication and assembly.')]

COMM = [('nk-drainage', 'Civil drainage and on-site detention', 'Drainage design, detention computation and a drainage plan for council assessment.', 'Northern Melbourne, 2025', 'Drainage plan around a dwelling with pits, pipes and levels'),
        ('nk-house', 'House alteration, structure and documentation', 'Structural design and Revit documentation for new framing inside an existing house. Preliminary issue.', 'Eastern Melbourne, 2026', 'House structural model with the new framing picked out'),
        ('nk-modular', 'Five-module residence, fabrication detailing', 'Tekla model with assembly drawings, part drawings and material schedules for the factory.', 'Victoria, 2026', 'Tekla model of a long gabled modular residence on piers'),
        ('nk-set', 'Modular site building, engineering set', 'Engineering drawings for a building at a solar farm, drafted from the engineer’s mark-ups.', 'Modular manufacturer, 2026', 'Bolted connection detail at a module split')]


def commissions(h='h3'):
    return '<div class="commissions" tabindex="0" role="group" aria-label="NexGen commissions">' + ''.join(
        f'<article class="commission"><div class="im">{img(i, a, "24rem")}</div><{h}>{t}</{h}><p>{p}</p><p class="meta">{m}</p></article>' for i, t, p, m, a in COMM) + '</div>'


def details(items, cls='acc'):
    return f'<div class="{cls}">' + ''.join(f'<details><summary>{q}</summary><div class="in">{a if a.startswith("<") else "<p>"+a+"</p>"}</div></details>' for q, a in items) + '</div>'


def opening(h1, lead, acts='', fig='', crumb='', reel=''):
    c = '<p class="crumb"><a href="services.html">Services</a></p>' if crumb else ''
    a = f'<div class="acts">{acts}</div>' if acts else ''
    f = f'<div class="open__fig">{fig}</div>' if fig else ''
    bg = film(reel) if reel else '<div class="ground" aria-hidden="true"></div>'
    return f'<section class="open navy{" open--fig" if fig else ""}{" open--film" if reel else ""}">{bg}<div class="wrap"><div class="open__txt">{c}<h1>{h1}</h1><p class="lead">{lead}</p>{a}</div>{f}</div></section>'


def model(v, alt):
    return img('open-' + v, alt, '(min-width:60rem) 50vw, 100vw', lazy=False)


def plate(i, alt, cap, title='', sizes='(min-width:60rem) 50vw, 100vw', cls='', wipe=True):
    t = f'<strong>{title}</strong>' if title else ''
    cls = cls if 'photo' in cls or i.startswith('wire') else cls + ' plate--sheet'
    return f'<figure class="plate {cls}">{img(i, alt, sizes, "wipe" if wipe else "")}<figcaption>{t}{cap}</figcaption></figure>'


# --------------------------------------------------------------------------- services: wording from the live site, each with a moving drawing
SVC = [  # key, width, anchor, title, definition
    ('structural', 'w7', 'structural', 'Structural engineering design', 'Reinforced concrete, steel, timber, masonry and composite systems: slabs, footings, retaining walls, portal frames and lateral load paths, analysed in SpaceGASS, ETABS, SAP2000 and SAFE.'),
    ('drainage', 'w5', 'civil-drainage', 'Civil drainage design', 'Stormwater, on-site detention (OSD), water-sensitive design (WSUD) and legal point of discharge, coordinated with slab levels and council requirements.'),
    ('bim', '', 'bim-setup', 'BIM and digital engineering', 'Revit documentation from LOD 200 to 350, clash detection in Navisworks and Revizto, IFC exchange and ISO 19650-aligned information management.'),
    ('inspection', '', 'inspection', 'Site inspection and reporting', 'Stage inspections, condition reviews and crack mapping, with photographic records, compliance checks and rectification advice.'),
    ('retrofit', '', 'retrofit', 'Retrofit and rectification', 'Strengthening of existing buildings: steel jacketing, FRP, underpinning, façade retrofit, slab modification and adaptive reuse.'),
    ('fabrication', 'w5', 'fabrication', 'Modular and steel fabrication', 'Tekla fabrication models, assembly and part drawings, and material schedules for offsite manufacturers and steel fabricators.'),
    ('construction', 'w7', 'construction', 'Construction-stage support', 'RFI responses, shop drawing review, hold-point inspections and builder coordination where site conditions differ from the approved documents.')]


def cards():
    return '<div class="svcs">' + ''.join(f'<a class="card rv {w}" style="--i:{n % 3}" href="services.html#{a}">{art(k)}<div class="card__t"><h3>{t}</h3><p>{p}</p></div></a>' for n, (k, w, a, t, p) in enumerate(SVC)) + '</div>'


STRIP = ['Integrated structural and civil engineering', 'BIM-led documentation', 'Digital delivery', 'From concept to construction', 'Engineered with precision']


def home():
    beats = [('structure', 'Structure first', 'Footings, slab, frames and bracing. The load path is set before anything is drawn in detail.'),
             ('drainage', 'Drainage runs with it', 'Gutters, pits, on-site detention and the legal point of discharge, set against the same slab levels.'),
             ('architecture', 'The architect’s model on top', 'Openings, set-downs and levels are read from the architectural model, not guessed.'),
             ('all', 'One coordinated model', 'Levels, set-downs and pipe falls are checked against each other here, before a drawing is issued or a trench is dug.')]
    stills = ''.join(f'<img data-src="assets/img/model-{v}-800.webp" data-srcset="assets/img/model-{v}-800.webp 800w, assets/img/model-{v}-1400.webp 1400w" sizes="(min-width:62rem) 62vw, 88vw" width="2000" height="1440" alt="">' for v, _, _ in beats)
    bl = ''.join(f'<li><h3>{t}</h3><p>{p}</p></li>' for _, t, p in beats)
    strip = ''.join(f'<span>{x}</span>' for x in STRIP * 2)
    wk = [('nk-drainage', 'fit', 'NexGen commission', '', 'Civil drainage and on-site detention', 'Detention computation and drainage plan for council. Northern Melbourne.', 'Drainage plan around a dwelling with pits, pipes and levels'),
          ('nk-modular', 'fit', 'NexGen commission', '', 'Five-module residence', 'Tekla fabrication model, assembly drawings and schedules. Victoria.', 'Tekla model of a long gabled modular residence on piers'),
          ('accommodation', 'fit', 'Director’s experience', 'chip--o', 'Nine-storey student accommodation', 'Concrete frame, lift cores and raft over a basement. Perth.', 'Structural model of a nine-storey concrete building'),
          ('school-model', 'fit', 'Director’s experience', 'chip--o', 'School science building', 'Post-tensioned slabs and sawtooth steel roof trusses. Perth.', 'Structural model of a school building with a steel roof')]
    works = ''.join(f'<a class="wk rv" style="--i:{n % 2}" href="projects.html"><div class="wk__i">{img(i, a, "(min-width:44rem) 46vw, 92vw")}</div><div class="wk__t"><span class="chip {o}">{l}</span><h3>{t}</h3><p>{p}</p></div></a>' for n, (i, c, l, o, t, p, a) in enumerate(wk))
    page('index.html', f'''<section class="hero" aria-labelledby="h1"><div class="ground" aria-hidden="true"></div><div class="wrap hero__in">
{film('emblem-burst', True, True)}
<div class="hero__copy"><h1 id="h1"><span class="rise"><span>From Concept to Construction,</span></span> <em class="rise" style="--i:1"><span>We Deliver Precision at Every Step.</span></em></h1>
<p class="lead">Structural engineering, civil drainage and BIM for homes, commercial, childcare, industrial and modular projects. A registered engineer leads every commission.</p>
<div class="acts"><a class="btn" href="contact.html">Request a fee proposal</a><a class="btn btn--line" href="#services">See our services</a></div></div>
<div class="facts-w">{PAUSE}<dl class="facts"><div><dt data-n="18">18+</dt><dd>years’ experience, Australian and international</dd></div><div><dt>VIC, NSW, QLD, WA</dt><dd>project delivery</dd></div><div><dt>2D to full BIM</dt><dd>CAD, Revit and Tekla</dd></div><div><dt>ISO 19650</dt><dd>aligned digital workflows</dd></div></dl></div>
</div></section>
<div class="tick" aria-hidden="true"><div class="tick__t">{strip}</div></div>

<section class="sec" id="services"><div class="wrap" id="start">
<div class="head head--split"><h2 class="rv">What we <em>deliver.</em></h2><p class="lead rv" style="--i:1">Full-lifecycle engineering, from concept analysis to construction support. Engage one service, or have them coordinated by one engineer.</p></div>
{cards()}
</div></section>

<section class="scene" id="why" aria-labelledby="sc-h"><div class="wrap scene__in">
<div class="scene__txt"><h2 id="sc-h">Structure and drainage, <em>engineered together.</em></h2><ol class="beats">{bl}</ol><div class="bar" aria-hidden="true"><i></i></div></div>
<div class="scene__stage" data-model="./model.js?v={V}" role="img" aria-label="Illustrative building model: portal-frame hall and two-storey wing, with footings, stormwater pipes, pits and detention tank">{stills}<noscript><img class="on" src="assets/img/model-all-1400.webp" alt=""></noscript></div>
</div></section>

<section class="sec white" id="projects"><div class="wrap">
<div class="head head--split"><h2 class="rv">Capability across <em>sector and scale.</em></h2><p class="rv" style="--i:1"><a class="btn btn--line" href="projects.html">View all projects</a></p></div>
<div class="works" tabindex="0" role="group" aria-label="Selected projects">{works}</div>
<p class="note" style="margin-top:1.5rem">“Director’s experience” is work Hamed Jafaripour delivered in other roles, not NexGen commissions. Approval of the modular residence remained with the project’s engineer.</p>
</div></section>

<section class="sec" id="director"><div class="wrap grid" style="align-items:center">
<div class="c4 portrait frame rv">{img('hamed', 'Hamed Jafaripour', '(min-width:60rem) 30vw, 100vw')}</div>
<div class="c7 from6 stack"><h2 class="rv">Senior engineering judgement on <em>every project.</em></h2>
<p class="lead rv" style="--i:1">Hamed Jafaripour, Director and Principal Engineer, sets the design basis on every commission and authorises each issue.</p>
<ul class="creds rv" style="--i:2;margin-top:1.5rem"><li>RPEV PE0017930</li><li>NSW Professional Engineer</li><li>NSW Design Practitioner</li><li>NSW Principal Design Practitioner</li><li>NER</li><li>MIEAust</li></ul>
<p class="rv" style="--i:3;margin-top:1.75rem"><a class="btn btn--line" href="about.html">Meet Hamed and check registrations</a></p></div>
</div></section>

<section class="sec white"><div class="wrap">
<div class="head"><h2 class="rv">The NexGen <em>difference.</em></h2></div>
<ul class="diff"><li class="rv"><h3>Coordinated before issue</h3><p>Structural, civil and architectural interfaces are checked before drawings go out, not after site queries.</p></li><li class="rv" style="--i:1"><h3>Details that can be built</h3><p>Clear dimensions, practical connections and notes that make sense to the site team.</p></li><li class="rv" style="--i:2"><h3>One point of responsibility</h3><p>One engineer covers structure and drainage, which leaves fewer gaps between consultants.</p></li><li class="rv" style="--i:3"><h3>With you on site</h3><p>Stage inspections, clear reports and repair details when site conditions do not match the drawings.</p></li></ul>
</div></section>
''' + closing(), head='<link rel="preload" as="image" href="assets/img/emblem-burst.webp" media="(min-width:62rem)" fetchpriority="high"><link rel="preload" as="image" href="assets/img/emblem-burst-s.webp" media="(max-width:61.99rem)" fetchpriority="high">\n')


# --------------------------------------------------------------------------- services
def svc(id_, h, intro, bullets, fig, more='', flip=False, ground='', extra=''):
    b = ''.join(f'<li>{x}</li>' for x in bullets)
    a, c = ('c5', 'c6 from7') if not flip else ('c5 from8 r1', 'c6 r1')
    return f'''<section class="sec svc {ground}" id="{id_}"><div class="wrap grid" style="align-items:start">
<div class="{a} txt rv"><h2>{h}</h2><p>{intro}</p><ul class="ticks">{b}</ul>{more}</div>
<div class="{c} rv" style="--i:1">{fig}</div>{extra}
</div></section>'''


def panel(k):
    return f'<div class="panel">{art(k)}</div>'


def services():
    jump = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in [('structural', 'Structural'), ('civil-drainage', 'Drainage'), ('bim-setup', 'BIM'), ('inspection', 'Inspections'), ('retrofit', 'Retrofit'), ('fabrication', 'Fabrication'), ('construction', 'Construction'), ('levels', 'Service levels'), ('faq', 'Questions')])
    lgs = details([('Light gauge steel framing', 'We integrate and review a supplier-designed light gauge steel system and certify the primary structure: slab, footings and load path. The manufacturer designs and certifies the steel members, connections and shop drawings. In-house member design to AS/NZS 4600 can be quoted separately.'),
                   ('Analysis software', 'SpaceGASS, ETABS, SAP2000 and SAFE.')])
    scope = f'''<div style="grid-column:1/-1">{details([('What a standard drainage package includes', """<div class="scope"><div><h3>Included</h3><ul class="ticks"><li>Pit and pipe network</li><li>On-site detention sizing and outlet control</li><li>Connection to the legal point of discharge</li><li>Driveway and paved-area drainage</li><li>Drainage computations</li><li>Regulation 126 certificate of compliance</li></ul></div><div><h3>Council items we can manage</h3><ul class="ticks"><li>Legal point of discharge advice</li><li>Sewer depth and offset</li><li>Drainage application lodgement</li><li>Dial Before You Dig search</li><li>Vehicle crossing support</li></ul><p class="note" style="margin-top:.75rem">Council fees at cost, plus a small management fee.</p></div><div><h3>Quoted only if needed</h3><ul class="ticks"><li>WSUD report, MUSIC or STORM modelling</li><li>Treatment device or raingarden design</li><li>Flood or overland-flow assessment</li><li>Swept-path design to AS 2890.1</li><li>Civil 3D earthworks modelling</li><li>Construction-stage inspections</li></ul></div></div>""")])}</div>'''
    tiers = [('1. Preliminary inspection', 'Document and visual review that flags risk early.', 'You want to know whether it is serious.', '1 to 2 days'),
             ('2. Detailed assessment', 'Site visit, photographic record and written report.', 'There is cracking, movement or a dispute.', '3 to 7 days'),
             ('3. Assessment with level survey', 'Tier 2 plus coordinated level or measurement records.', 'Settlement or slab movement must be measured.', '7 to 14 days'),
             ('4. Rectification concept', 'Repair options, outline scope and feasibility.', 'You need a direction before paying for full design.', '5 to 10 days'),
             ('5. Rectification documents', 'Repair drawings, specification and compliance documents.', 'A builder needs drawings to carry out the repair.', '2 to 6 weeks'),
             ('6. Construction support', 'Hold-point inspections, site queries and records.', 'Repair work is under way.', 'Project duration')]
    trs = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td data-l="Choose it when">{c}</td><td data-l="Typical time">{d}</td></tr>' for a, b, c, d in tiers)
    lv = [('1. Budget 2D design', 'NEXGENSTART', 'CAD drawings with standard details', 'Simple homes, volume housing and tight budgets', 'Permit-ready package, basic coordination'),
          ('2. Standard documentation', 'NEXGENCOLLAB', '2D or basic Revit, LOD 200', 'Standard homes and small commercial', 'Full structural and civil package, calculations, architectural coordination'),
          ('3. Coordinated Revit design', 'NEXGENCOLLAB', 'Revit model, LOD 250 to 300', 'Architectural homes, commercial and industrial', 'Model-based checking and interface review'),
          ('4. Full BIM delivery', 'PREMIUMBIM', 'Revit model, LOD 300 to 350', 'Multi-storey and high-coordination projects', 'BIM execution plan, shared data environment, clash-aware coordination')]
    lrs = ''.join(f'<tr><th scope="row">{a}<span class="code">{b}</span></th><td data-l="Documents">{c}</td><td data-l="Suits">{d}</td><td data-l="Includes">{e}</td></tr>' for a, b, c, d, e in lv)
    faq = [('Can I engage you for one part only?', 'Yes. Structural design, drainage and inspections can each be engaged separately, or coordinated together.'),
           ('Do you work outside Victoria?', 'Yes. NexGen holds NSW Design Practitioner and NSW Principal Design Practitioner registrations, and the Director has delivered projects in Victoria, New South Wales, Queensland and Western Australia. Interstate projects are assessed case by case.'),
           ('What if I only have limited information?', 'That is normal. Send drawings, photos or a short description, and we will tell you what else is needed to confirm the scope.'),
           ('How are fees set?', 'By written proposal, before work begins. The fee depends on the service level, project complexity and documentation needed. The first enquiry and discussion are free.'),
           ('How long does it take?', 'Standard residential packages typically take 2 to 4 weeks from complete information. We confirm the timeframe in the proposal.'),
           ('Do you help after drawings are issued?', 'Yes. We answer site queries, review shop drawings, observe agreed hold points and advise on changes.'),
           ('Can you take over from another engineer?', 'Yes. We can review the existing documents and scope a way forward where drawings have gaps or the previous engineer is unavailable.')]
    checks = ''.join(f'<button type="button" data-k="{k}" data-x="{x}" aria-pressed="false"><b>{t}</b>{p}</button>' for k, x, t, p in CHECKS)
    page('services.html', f'''{opening('Engineering, BIM and <em>digital delivery services</em>', 'Structural design, civil drainage, BIM coordination, inspection, rectification and fabrication detailing, matched to your project’s scale, risk and budget.', '<a class="btn" href="contact.html">Request a fee proposal</a><a class="btn btn--line" href="#inspection">Inspection tiers</a>', reel='emblem-charge')}
<nav class="jump navy" aria-label="On this page"><div class="wrap"><ul>{jump}</ul></div></nav>
<div id="services"></div>
''' + svc('structural', 'Structural engineering <em>design</em>', 'Structural design, documentation and coordination for residential, commercial, childcare, warehouse and industrial buildings, in reinforced concrete, steel, timber, masonry and composite systems.',
          ['Slabs, footings, raft and retaining wall systems', 'Portal frames, mezzanines and industrial slabs', 'Framing, bracing, tie-down and lateral load paths', 'Alterations, wall removal and load transfer', 'Calculations, drawings, specifications and responses to permit queries'],
          panel('structural'), lgs)
         + svc('civil-drainage', 'Civil drainage <em>and stormwater</em>', 'Stormwater and on-site detention that connect your site to the legal point of discharge, coordinated with structural slab levels, footing systems, architectural layouts and council requirements.',
               ['Pit and pipe networks with hydraulic computations', 'On-site detention sizing and outlet control, OSD and OSD4W', 'Water-sensitive urban design, WSUD and STORM', 'Legal point of discharge, LPOD', 'Site grading, catchment analysis and council submission documents'],
               panel('drainage'), '<p><a class="tlink" href="stormwater-drainage-osd-melbourne.html">Stormwater, OSD and LPOD in Melbourne</a></p>', True, 'white', scope)
         + svc('bim-setup', 'BIM and <em>digital engineering</em>', 'Revit-based structural and multidisciplinary documentation for projects that need higher precision and less conflict on site, with information management aligned with ISO 19650.',
               ['Revit and Tekla models, LOD 200 to 350, with IFC exchange', 'Clash-aware coordination in Navisworks and Revizto', 'BIM execution plans and common data environments', 'Revit templates, families and naming standards', 'Dynamo and Python automation, and team training'],
               panel('bim'), '<p class="note">NexGen Training Centre, our training division for BIM and engineering workflows, is in development.</p>')
         + f'''<section class="sec navy" id="coordination"><div class="wrap coord">
<div class="head head--split" style="margin:0"><h2 class="rv">What we check <em>before issue</em></h2><p class="lead rv" style="--i:1">Delays often begin where disciplines meet. Select a check to find it in the section.</p></div>
<div class="coord__draw" tabindex="0" role="group" aria-label="Section drawing, scrolls sideways on small screens">{SECTION}</div>
<div class="checks" role="group" aria-label="What we check">{checks}</div>
</div></section>
<section class="sec svc" id="inspection"><div class="wrap">
<div class="grid" style="align-items:center;margin-bottom:3rem"><div class="c5 stack rv"><h2>Site inspection <em>and reporting</em></h2><p>Stage-based inspections, structural condition reviews, photographic records, compliance checks and defect observations, with practical reports for builders, owners and certifiers.</p><p>Six tiers, from a quick look to full repair documents. Stop at the one that answers your question.</p><p><a class="tlink" href="footing-movement-crack-inspection-melbourne.html">Cracked walls and footing movement in Melbourne</a></p></div>
<div class="c6 from7 rv" style="--i:1">{panel('inspection')}</div></div>
<table class="tbl"><caption class="vh">Inspection and rectification tiers</caption><thead><tr><th scope="col" style="width:24%">Tier</th><th scope="col" style="width:32%">What you get</th><th scope="col">Choose it when</th><th scope="col" style="width:13%">Typical time</th></tr></thead><tbody>{trs}</tbody></table>
<p class="note" style="margin-top:1.5rem">Inspections are visual and non-intrusive and based on conditions at the time, unless the agreed scope says otherwise. Geotechnical testing, drainage CCTV, destructive investigation, material testing, legal advice, expert witness reporting and authority certification are scoped separately.</p>
</div></section>'''
         + svc('retrofit', 'Retrofit <em>and rectification</em>', 'Assessment and strengthening of existing buildings, from a cracked lintel to a change of use, with repair details a builder can price and carry out.',
               ['Strengthening with steel jacketing and fibre-reinforced polymer, FRP', 'Underpinning and footing rectification', 'Façade retrofit and heritage structures', 'Slab modification, new openings and load transfer', 'Adaptive reuse'],
               panel('retrofit'), '', True, 'white')
         + svc('fabrication', 'Modular and <em>steel fabrication</em>', 'Fabrication-ready documents for offsite manufacturers and steel fabricators, coordinated with the approved structural and architectural models.',
               ['Tekla fabrication models for steel and modular framing', 'Module assembly, part and connection drawings', 'Member lists, part lists and material schedules', 'Engineering drawing sets from engineering mark-ups'],
               panel('fabrication'), '<p class="note">NexGen details. The project’s engineer designs and approves, the manufacturer makes, and the manufacturer or builder installs.</p>')
         + svc('construction', 'Construction-stage <em>support</em>', 'Answers that stay consistent with the issued design, for builders and owners, where site conditions differ from the approved documents.',
               ['Responses to requests for information, RFIs', 'Shop drawing review for structural intent', 'Hold-point inspections with written records', 'Rectification strategies and repair details', 'Peer review, scope advice and overflow support for consulting firms'],
               panel('construction'), '<p class="note">Observations are made at agreed stages only. NexGen does not provide continuous supervision. The builder remains responsible for the works and site safety.</p>', True, 'white')
         + f'''<section class="sec" id="levels"><div class="wrap">
<div class="head"><h2 class="rv">Service levels matched to <em>project scope</em></h2><p class="lead">Every level gets the same engineering standard. What changes is drawing depth, modelling and coordination time.</p></div>
<table class="tbl"><caption class="vh">Service levels</caption><thead><tr><th scope="col" style="width:24%">Level and code</th><th scope="col" style="width:22%">Documents</th><th scope="col" style="width:25%">Suits</th><th scope="col">Includes</th></tr></thead><tbody>{lrs}</tbody></table>
<div class="grid" id="packages" style="margin-top:3rem;row-gap:2rem"><div class="c6 stack"><h3>Larger projects run in stages</h3><p>Schematic design, design development, tender, certification and construction are each scoped, quoted and approved separately. Code: NEXGENSTAGED.</p></div><div class="c6 stack"><h3>Existing buildings use the inspection tiers</h3><p>Inspection, report and repair documents, stopping wherever you need to. Code: NEXGENRETURN.</p></div></div>
<p class="note" id="sectors" style="margin-top:2.5rem">The same codes appear on your fee proposal. Scope, deliverables and certification responsibilities are confirmed there before engagement. We work on housing, multi-unit, commercial, childcare and education, industrial, service station, healthcare and retrofit projects.</p>
</div></section>
<section class="sec white"><div class="wrap"><div class="head"><h2 class="rv">From first drawing to <em>finished building</em></h2></div>
<ol class="steps"><li class="rv"><h3>Send what you have</h3><p>Architectural drawings, survey and soil report. If you only have photos, start with those.</p></li><li class="rv" style="--i:1"><h3>Agree the scope</h3><p>A written fee proposal with deliverables, exclusions, program and responsibilities.</p></li><li class="rv" style="--i:2"><h3>Design and documentation</h3><p>Calculations and drawings are checked, and comments closed, before anything is issued.</p></li><li class="rv" style="--i:3"><h3>Construction support</h3><p>Answers to site queries, shop drawing review and observations at agreed stages.</p></li></ol>
</div></section>
<section class="sec" id="faq"><div class="wrap grid"><h2 class="c4 rv">Common <em>questions</em></h2><div class="c7 from6">{details(faq)}</div></div></section>
<div id="what-to-provide"></div><div id="contact-cta"></div>''' + closing())


# --------------------------------------------------------------------------- projects
IDX = [  # title, filter key, sector, place, scope, image, photo?
    ('Coastal house, structure and drainage', 'res', 'Residential', 'Victoria', 'Slab and footing coordination, deep edge beams, hybrid framing and the drainage interface for a sloping coastal site.', 'ix-coastal', 0),
    ('Multi-dwelling townhouses', 'res', 'Residential', 'Victoria', 'Slabs on ground, suspended slab interface, retaining walls and a civil drainage package for permit and construction issue.', '', 0),
    ('Three-storey house on a sloping site', 'res', 'Residential', 'Victoria', 'Deflection-controlled timber framing, slab design, retaining walls and on-site detention.', 'ix-slope', 0),
    ('Volume housing packages', 'res', 'Residential', 'Victoria', 'Permit-ready framing, footing, slab and drainage sets, with wind classification, detention and WSUD.', 'house-floor-plan', 0),
    ('One and two-storey houses', 'res', 'Residential', 'Queensland', 'Framing, masonry walls, roof tie-downs, slabs and footings, with accessible housing coordination.', 'ix-qld', 0),
    ('Mixed-use apartments with basement', 'res', 'Residential', 'Victoria', 'Basement slab, bored piers, retaining walls, structural walls, civil drainage and Revit documentation.', 'ix-basement', 0),
    ('Warehouse with precast panels', 'ind', 'Industrial', 'Victoria', 'Portal framing, precast panel interfaces, slabs and footings, retaining walls and stormwater.', 'ix-precast', 0),
    ('Heavy industrial and mining foundations', 'ind', 'Industrial', 'Western Australia', 'Heavy reinforced concrete pads for LNG, LPG and mining plant and workshops, with site-specific loads for Pilbara conditions.', 'ix-footings', 0),
    ('Warehouse development over 30,000 m²', 'ind', 'Industrial', 'Victoria', 'Schematic portal frames, steel sizing, footings, mezzanine offices and loading docks across several buildings.', '', 0),
    ('Industrial site inspections', 'ind', 'Industrial', 'Victoria', 'Reinforcement, footing and slab checks against the drawings and AS 3600 before each concrete pour.', 'ix-siteqa', 1),
    ('Childcare centre', 'edu', 'Education and community', 'Victoria', 'Slab and footing design, columns, drainage, detention and WSUD, with council submission support.', 'ix-childcare', 0),
    ('School upgrades in stages', 'edu', 'Education and community', 'Queensland and Victoria', 'Masonry and framing, slab reinstatement, demolition details and capital works across several sites.', 'ix-school', 0),
    ('Community pavilions', 'edu', 'Education and community', 'Victoria', 'Assessment and upgrade documents for sports pavilions, community houses and council facilities.', '', 0),
    ('Service stations', 'com', 'Commercial', 'Western Australia and Victoria', 'Canopy supports, slabs and footings, stormwater and authority submissions across several sites.', 'drainage-plan', 0),
    ('Carwash facility', 'com', 'Commercial', 'Queensland', 'Structural framing, slabs and footings, stormwater and permit documents.', 'ix-carwash', 0),
    ('Medical centre', 'com', 'Commercial', 'Victoria', 'Design-and-construct structural package, documented in Revit with the architect.', '', 0),
    ('Multi-storey concrete buildings', 'int', 'International', 'Overseas', 'More than 15 reinforced concrete buildings of 6 to 13 storeys: ETABS and SAFE analysis, shear walls and deep excavations.', 'ix-rc', 0),
    ('Heritage façade and roof retrofit', 'ret', 'Retrofit and repair', 'Victoria', 'Façade bracing, roof structure review, strengthening concepts and adaptive reuse.', 'ix-facade', 0),
    ('Defect assessment and rectification', 'ret', 'Retrofit and repair', 'Victoria', 'Slab adequacy, footing rectification, reinforcement verification and underpinning at school and commercial sites.', 'ix-parapet', 1)]


def projects():
    keys = [('all', 'All'), ('res', 'Residential'), ('ind', 'Industrial'), ('edu', 'Education and community'), ('com', 'Commercial'), ('ret', 'Retrofit and repair'), ('int', 'International')]
    fl = ''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in keys)
    rows = ''.join(f'<details data-k="{k}"><summary><span>{t}</span><span class="k">{s}</span><span class="k">{p}</span></summary><div class="in"><p>{d}</p>{img(i, t + ", project drawing" if not ph else t + ", site photograph", "(min-width:60rem) 50vw, 100vw", "ph" if ph else "") if i else ""}</div></details>' for t, k, s, p, d, i, ph in IDX)
    page('projects.html', f'''{opening('Capability across <em>sector and scale</em>', 'Residential, industrial, education, commercial and modular projects. Names, addresses and clients are withheld.', fig=img('wire-distribution', 'Wireframe of an industrial distribution facility, a structural model from the Director’s previous roles', lazy=False))}
<section class="sec white"><div class="wrap"><div class="head"><h2 class="rv">NexGen <em>commissions</em></h2></div>{commissions()}
<p class="note" style="margin-top:2rem">Design approval and certification for the two modular commissions remained with the project’s engineer.</p></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2 class="rv">Director’s <em>experience</em></h2><p class="lead">Buildings Hamed Jafaripour worked on in other roles, not NexGen commissions.</p></div>
<div class="work">
<div class="c5">{plate('accommodation', 'Structural model of a nine-storey concrete building over a basement', 'Nine storeys of reinforced concrete over a basement, Perth. Raft foundation, transfer beams, concrete lift cores and steel roof framing, optimised within a performance-based framework.', 'Student accommodation', '(min-width:60rem) 38vw, 100vw')}</div>
<div class="c7">{plate('warehouse-frame', 'Steel portal frame model of workshops with an office wing', 'Steel portal frames with precast wall panels and an office wing, western Melbourne. Panel layouts, dowels, cast-in plates and connections to the frame.', 'Workshops and precast panels', '(min-width:60rem) 56vw, 100vw')}</div>
<div class="c7">{plate('school-model', 'Structural model of a school building with concrete frame and steel roof', 'Raft and strip footings, post-tensioned slabs, concrete cores and sawtooth steel roof trusses, with earthworks, stormwater and retaining walls. Perth.', 'School science and technology building', '(min-width:60rem) 56vw, 100vw')}</div>
<div class="c5">{plate('house-model', 'Structural model of a split-level house', 'Houses modelled in 3D before documentation, so framing, footings and load paths are checked early. Victoria.', 'Residential models', '(min-width:60rem) 38vw, 100vw')}</div>
</div></div></section>
<section class="sec white" id="projGrid"><div class="wrap"><div class="head"><h2 class="rv">More <em>project experience</em></h2></div>
<div class="filter" role="group" aria-label="Filter by sector" hidden>{fl}</div><p class="count" aria-live="polite">{len(IDX)} projects</p>
<div class="acc index">{rows}</div>
<p class="note" style="margin-top:2rem">These examples reflect work by the Director through previous employment, consulting and project delivery roles, together with current NexGen capability where applicable. Details are generalised for confidentiality. Images show cropped drawings and models only, without title blocks, approvals or signatures.</p>
</div></section>''' + closing('Planning something <em>similar?</em>'))


# --------------------------------------------------------------------------- about
def about():
    NER = 'https://portal.engineersaustralia.org.au/ner/portfolio/VWRSMnFocEdVNXNBbmJXQ3oxNm81QT09'
    quals = '<ul class="ticks"><li>Master of Engineering, Civil Structural. Engineering Institute of Technology, High Distinction</li><li>Master of Science, Building Information Modelling. University of Western Australia</li><li>Graduate Certificate, Structural Analysis and Design. Engineering Institute of Technology, Distinction</li><li>Bachelor of Civil Engineering (Honours). Islamic Azad University, Tehran</li><li>Advanced Diploma of Building Design (Architectural). BDAV accredited</li><li>Diploma of Building and Construction (Building). CPC50220</li></ul>'
    page('about.html', f'''<section class="open navy"><div class="ground" aria-hidden="true"></div><div class="wrap grid" style="align-items:center">
<div class="c7 stack"><h1>Hamed <em>Jafaripour</em></h1><p class="lead" style="margin-top:1rem;color:#fff">Director and Principal Engineer</p>
<p class="measure">Hamed is a structural and civil engineer with more than 18 years’ experience in Australia and internationally: multi-storey concrete buildings, large-span industrial structures, homes, schools, civil drainage and modular construction. He leads every NexGen commission, sets the design basis and authorises each issue.</p>
<div class="acts" style="margin-top:2rem"><a class="btn" href="contact.html">Request a fee proposal</a><a class="tlink" href="https://www.linkedin.com/in/hamedjafaripour/" target="_blank" rel="noopener">LinkedIn</a><a class="tlink" href="https://hamedjafaripourghazvini-cpu.github.io/" target="_blank" rel="noopener">Technical portfolio</a></div></div>
<div class="c4 from9 portrait frame rv">{img('hamed', 'Hamed Jafaripour', '(min-width:60rem) 30vw, 100vw', lazy=False)}</div>
</div></section>
<section class="sec white" id="registrations"><div class="wrap grid"><div class="c4 stack"><h2 class="rv">Registrations <em>you can check</em></h2><p><a class="tlink" href="{NER}" target="_blank" rel="noopener">View the National Engineering Register listing</a></p></div>
<dl class="defs c7 from6">
<div><dt>Victoria, RPEV</dt><dd>Registered Professional Engineer of Victoria, civil and structural. <span class="no">PE0017930</span></dd></div>
<div><dt>NSW Professional Engineer</dt><dd>Civil and structural. <span class="no">PRE0002844</span></dd></div>
<div><dt>NSW Design Practitioner</dt><dd>Structural engineering, civil engineering and drainage. <span class="no">DEP7561269</span></dd></div>
<div><dt>NSW Principal Design Practitioner</dt><dd>General. <span class="no">PDP0001532</span></dd></div>
<div><dt>Engineers Australia</dt><dd>MIEAust. National Engineering Register, civil and structural.</dd></div>
<div><dt>Company</dt><dd>NexGen Engineering Consultants Pty Ltd. ABN 48 615 538 059. Registered since 2016.</dd></div>
</dl></div></section>
<section class="sec" id="team"><div class="wrap"><div class="head"><h2 class="rv">Engineering team and <em>collaborators</em></h2><p class="lead">Principal and senior engineers are engaged to suit each project, under the Director’s leadership. We introduce them when the scope is confirmed.</p></div>
<div class="people">
<article class="person">{img('bardia', 'Bardia Rostaminia', '136px', 'ph')}<h3>Bardia Rostaminia</h3><p class="role">Principal Engineer, senior structural engineer</p><p>Structural design leadership, independent review and verification, and assessment of existing structures.</p><p class="role">CPEng, RPEV, RPEQ, NSW Professional Engineer</p></article>
<article class="person"><div class="mono" aria-hidden="true">AJ</div><h3>Adrian Jeffrey</h3><p class="role">Principal Engineer, senior civil and structural engineer</p><p>Civil and structural design, stormwater and site works, and coordination with architects, builders and authorities.</p></article>
<article class="person">{img('yuan', 'Yuan Wu', '136px', 'ph')}<h3>Yuan Wu</h3><p class="role">Principal Engineer, senior civil and structural engineer</p><p>Structural project leadership, client relationships, technical due diligence and structural assessment.</p><p class="role">CPEng, RPEV, RPEQ</p></article>
</div>
<div class="grid" style="margin-top:4rem;row-gap:1.5rem"><h3 class="c4">BIM, drafting and fabrication support</h3><div class="c7 from6 stack"><p>Our offshore documentation team is led by <strong>Houman Chegeni</strong>, structural BIM lead for Tekla and Revit, with <strong>Meysam Nematolahi</strong>, Revit and BIM modeller, and <strong>Sanaz</strong>, structural drafter.</p><p><a class="tlink" href="team/Houman_Chegeni_CV.html" target="_blank" rel="noopener">Houman’s CV</a></p></div></div>
</div></section>
<section class="sec white" id="experience"><div class="wrap grid"><h2 class="c4 rv">Career and <em>qualifications</em></h2><div class="c7 from6">
<dl class="defs"><div><dt>2007 to 2015</dt><dd>Multi-storey concrete and composite buildings of 6 to 13 storeys, deep excavations and retrofit, across more than 60 projects in Iran.</dd></div><div><dt>2016 to 2020</dt><dd>Engineering and BIM coordination roles with Australian consultancies. Residential, commercial, childcare, education and industrial work in Victoria and Queensland.</dd></div><div><dt>2020 to 2024</dt><dd>Industrial, mining and warehouse structures and multi-storey student accommodation across Western Australia, Victoria and Queensland.</dd></div><div><dt>2024 to now</dt><dd>NexGen Engineering in active practice. NSW Design Practitioner and Principal Design Practitioner registrations obtained.</dd></div></dl>
<div style="margin-top:2rem">{details([('Qualifications', quals)])}</div></div></div></section>''' + closing('Talk to the <em>engineer.</em>'), title='Hamed Jafaripour RPEV, Director | NexGen Engineering Melbourne', desc='Hamed Jafaripour, Director of NexGen Engineering. RPEV PE0017930, NSW Design Practitioner, NER and MIEAust, with more than 18 years in practice.')


# --------------------------------------------------------------------------- capability statement
def capabilities():
    T = ['Cover', 'Company profile', 'Selected project experience', 'Structural design and documentation', 'Civil drainage and stormwater', 'Integrated coordination', 'Modular and Tekla detailing', 'BIM and digital engineering', 'Delivery, quality and document control', 'Construction-stage support', 'Experience across Australia', 'Houses, extensions and basements', 'Residential 3D models', 'Multi-storey student accommodation', 'Warehouses and precast panels', 'School science building', 'Leadership and credentials', 'Engineering team']
    s = ''.join(f'<li><button type="button" data-full="assets/img/statement/p{n:02d}.webp" data-t="{t}" data-alt="Capability statement page {n}: {t}"><img src="assets/img/statement/t{n:02d}.webp" width="640" height="360" alt="Open page {n}, {t}" loading="lazy" decoding="async"></button><p>{n}. {t}</p></li>' for n, t in enumerate(T, 1))
    page('capabilities.html', f'''{opening('Capability <em>statement</em>', 'Services, delivery model, project experience, registrations and team in one document, for tenders and client onboarding. Revision E, December 2026.', '<a class="btn" href="assets/NexGen_Capability_Statement_REV_E.pdf" download>Download the PDF (8 MB)</a><a class="tlink" href="contact.html">Request a fee proposal</a>', '<div class="fan" aria-hidden="true">' + ''.join(f'<img src="assets/img/statement/p{n}.webp" width="1500" height="843" alt="">' for n in ('06', '07', '01')) + '</div>')}
<section class="sec"><div class="wrap"><h2 class="vh">Pages</h2><ul class="sheets">{s}</ul></div></section>
<dialog class="view" aria-label="Capability statement page viewer"><div class="view__bar"><p aria-live="polite"></p><button type="button" data-prev>Previous</button><button type="button" data-next>Next</button><button type="button" data-close>Close</button></div><img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="" width="1500" height="843"></dialog>''' + closing())


# --------------------------------------------------------------------------- contact
def contact():
    opts = [('structural', 'New building, extension or alteration'), ('drainage', 'Stormwater, OSD or drainage approval'), ('inspection', 'Cracks, movement or defects'), ('fabrication', 'Modular or steel fabrication detailing'), ('bim', 'BIM, Revit or documentation support'), ('construction', 'Help during construction'), ('other', 'Something else, or not sure')]
    o = ''.join(f'<option data-k="{k}">{t}</option>' for k, t in opts)
    page('contact.html', f'''<section class="open navy open--film">{film()}<div class="wrap"><div class="open__txt"><h1>Start your <em>project.</em></h1><p class="lead">A few lines are enough to start. We aim to reply within one business day with questions or a path to a written fee proposal.</p></div></div></section>
<section class="sec"><div class="wrap grid">
<form class="form c7" id="enquiry" action="mailto:{MAIL}" method="post" enctype="text/plain" data-endpoint="" aria-label="Project enquiry">
<div class="f"><label for="name">Your name</label><input id="name" name="name" data-l="Name" autocomplete="name" required aria-describedby="e-name"><p class="err" id="e-name">Enter your name.</p></div>
<div class="f"><label for="email">Email</label><input id="email" name="email" data-l="Email" type="email" autocomplete="email" required aria-describedby="e-email"><p class="err" id="e-email">Enter an email address, such as name@example.com.</p></div>
<div class="f"><label for="phone">Phone <span class="opt">(optional)</span></label><input id="phone" name="phone" data-l="Phone" type="tel" autocomplete="tel"></div>
<div class="f"><label for="location">Project suburb and state</label><input id="location" name="location" data-l="Location" required aria-describedby="e-loc"><p class="err" id="e-loc">Enter the project suburb and state.</p></div>
<div class="f full"><label for="help">What do you need?</label><select id="help" name="help" data-l="Need" required aria-describedby="e-help"><option value="" disabled selected>Choose one</option>{o}</select><p class="err" id="e-help">Choose the closest option.</p></div>
<div class="f full"><label for="message">About the project</label><textarea id="message" name="message" data-l="Project" required aria-describedby="h-msg e-msg"></textarea><p class="hint" id="h-msg">What you are planning, what stage it is at, and when you need it.</p><p class="err" id="e-msg">Add a short description.</p></div>
<input type="text" name="_gotcha" tabindex="-1" autocomplete="off" hidden>
<div class="full"><button class="btn" type="submit">Send enquiry</button></div>
<div class="status full" role="status" aria-live="polite"></div>
<p class="note full">Your enquiry is confidential. Services, fees, deliverables and certification responsibilities are confirmed only by written proposal.</p>
</form>
<aside class="c4 from9 stack"><h2 style="font-size:var(--t-h3)">Prefer to write directly?</h2>
<dl class="defs"><div style="grid-template-columns:1fr"><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div style="grid-template-columns:1fr"><dt>WhatsApp</dt><dd><a href="{WA}" target="_blank" rel="noopener">+61 428 619 259</a></dd></div><div style="grid-template-columns:1fr"><dt>Office and correspondence</dt><dd>1096 Doncaster Road, Doncaster East VIC 3109. Visits by appointment. <a href="{MAP}" target="_blank" rel="noopener">Open the map</a></dd></div></dl>
<h3 style="margin-top:2.5rem">Useful to attach</h3><ul class="ticks"><li>Architectural drawings or model</li><li>Site survey and levels</li><li>Geotechnical report</li><li>Permit or council letters</li><li>Site photos</li></ul><p class="note">Missing some of these? Send what you have.</p></aside>
</div></section>''')


# --------------------------------------------------------------------------- local pages
def local(name, h1, lead, acts, rows, h2, text, fig, faq, close, q, top=''):
    r = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    page(name, f'''{opening(h1, lead, f'<a class="btn" href="contact.html{q}">{acts}</a><a class="tlink" href="services.html">All services</a>', top, 1)}
<section class="sec white"><div class="wrap grid"><h2 class="c4 rv">What <em>we do</em></h2><dl class="defs c7 from6">{r}</dl></div></section>
<section class="sec"><div class="wrap grid" style="align-items:center"><div class="c5 stack rv"><h2>{h2}</h2>{text}</div><div class="c6 from7 rv" style="--i:1">{fig}</div></div></section>
<section class="sec white"><div class="wrap grid"><h2 class="c4 rv">Common <em>questions</em></h2><div class="c7 from6">{details(faq)}</div></div></section>''' + closing(close, q=q))


def locals_():
    local('structural-engineer-doncaster-manningham.html', 'Structural engineer, <em>Doncaster and Manningham</em>',
          'Structural engineering for homeowners, builders and developers in Doncaster, Doncaster East, Templestowe, Templestowe Lower, Bulleen, Donvale, Warrandyte and Park Orchards. Led by a Registered Professional Engineer of Victoria, PE0017930.', 'Request a fee proposal',
          [('New homes and extensions', 'Beam, column and footing design, with computations for your building permit.'), ('Retaining walls and basements', 'Design for sloping and cut-and-fill sites, sized to the soil report and surcharge.'), ('Footings on reactive clay', 'Footing and re-stumping design to the site classification, AS 2870.'), ('Renovations', 'Wall removal, new openings, underpinning and strengthening.'), ('Inspections', 'Assessment of cracking, movement and existing structures.')],
          'Local ground matters', '<p>Much of Manningham sits on reactive clay and sloping land along the Yarra corridor. Seasonal moisture moves the ground, and that drives how footings and retaining walls perform.</p><p>We design to the site classification in your geotechnical report rather than a generic detail, and coordinate with your builder and building surveyor.</p>',
          plate('basement-plan', 'Basement slab and footing plan', f'Basement slab and footing plan, residential. {PREV}.'),
          [('Do you provide computations for a building permit?', 'Yes. We prepare structural drawings and calculations for your building surveyor, within the agreed scope.'), ('Can you design retaining walls?', 'Yes. Retaining walls, basements and batter support, designed to the soil and surcharge on your site.'), ('My walls are cracking. Can you help?', '<p>Yes. See <a href="footing-movement-crack-inspection-melbourne.html">cracked wall and footing inspections</a>.</p>')],
          'Building in Manningham?', '?help=structural', panel('structural'))
    local('stormwater-drainage-osd-melbourne.html', 'Stormwater, OSD and LPOD design <em>in Melbourne</em>',
          'Drainage design for building permits and council approval: stormwater layouts, on-site detention and legal point of discharge connections.', 'Request a fee proposal',
          [('Stormwater layouts', 'Pits and pipes, with hydraulic computations for permit and construction.'), ('On-site detention, OSD', 'Tank and detention sizing to the council’s permissible site discharge.'), ('Legal point of discharge, LPOD', 'Applications, and design of the connection to the nominated point.'), ('Stormwater management plans', 'WSUD and stormwater quality documents where your council requires them.'), ('Rainwater reuse', 'Combined retention, detention and reuse tanks for tight sites.')],
          'Why councils ask for it', '<p>Most Melbourne councils require on-site detention and a nominated legal point of discharge before they issue a permit, so that stormwater leaving the site does not exceed the pre-development flow.</p><p>We size the detention, design the connection, and prepare the drawings and computations in the format your council expects.</p>',
          plate('ix-slope', 'Basement drainage plan with pits, falls and a legal point of discharge', f'Basement drainage on a sloping site, residential. {PREV}.'),
          [('What is OSD?', 'On-site detention holds stormwater on your property and releases it at a controlled rate, so the street drainage is not overloaded.'), ('What is an LPOD?', 'The legal point of discharge is the location your council nominates for your stormwater connection. The design has to suit that point and its level.'), ('Do you lodge with the council?', 'You or your builder usually lodge the application. We prepare the drawings and computations, and can manage lodgement where it is in the agreed scope.'), ('Which councils do you cover?', 'Metropolitan Melbourne councils. Requirements vary, so we design to your council’s own rules.')],
          'Need drainage approval?', '?help=drainage', panel('drainage'))
    local('footing-movement-crack-inspection-melbourne.html', 'Cracked wall and footing inspections <em>in Melbourne</em>',
          'Independent structural inspections for homeowners, buyers and owners corporations. A photo-documented report explains the likely cause and the practical fix.', 'Book an inspection',
          [('Wall and cornice cracking', 'Severity classified against the AS 2870 damage categories, with photos.'), ('Footing movement', 'Assessment of subsidence, heave and differential movement.'), ('Floor levels', 'Level survey and identification of deflection or settlement.'), ('Retaining walls', 'Assessment of leaning, cracked or failing walls.'), ('Before you buy', 'A focused structural opinion before you commit.')],
          'What usually causes cracking', '<p>In Melbourne the common causes are reactive clay, seasonal moisture, poor site drainage, tree roots and plumbing leaks.</p><p>The remedy is often drainage correction, moisture management or root control, and only sometimes underpinning. We recommend the least intervention that works.</p>',
          plate('ix-stitch', 'Brick parapet with crack lines and stainless steel repair bars marked up on the photo', 'Crack locations and repair bars marked up on site photographs.', cls='plate--photo'),
          [('Is my crack serious?', 'We classify it against the AS 2870 damage categories, from hairline to severe, so you know whether it is cosmetic or structural and what to do next.'), ('Do I need underpinning?', 'Not always. Drainage and moisture correction often resolve movement.'), ('How fast is the report?', 'The turnaround is confirmed in your proposal.'), ('Can I use the report in a dispute?', 'Reports are prepared for your own decisions and your builder. They are not prepared for litigation unless you separately engage us as an expert witness.')],
          'Worried about a crack?', '?help=inspection', panel('inspection'))


def notfound():
    page('404.html', '''<section class="open navy" style="min-height:60svh"><div class="ground" aria-hidden="true"></div><div class="wrap"><h1>That page is not here</h1><p class="lead">The address may have changed. Start from the home page, or go straight to what you need.</p><div class="acts"><a class="btn" href="/">Go to the home page</a><a class="tlink" href="/services.html">Services</a><a class="tlink" href="/contact.html">Contact</a></div></div></section>''', title='Page not found | NexGen Engineering', desc='This page could not be found.', head='<base href="/">\n')


def build():
    home(); services(); projects(); about(); capabilities(); contact(); locals_(); notfound()
