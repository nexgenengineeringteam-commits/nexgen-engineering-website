"""Engineering motion drawings, one per service. Plain SVG; movement is CSS in site.css and runs only while in view."""
def _svg(name, body, h=280):
    return f'<svg class="art art-{name}" viewBox="0 0 480 {h}" aria-hidden="true" focusable="false">{body}</svg>'
def P(d, c='l', dl=None, x=''):
    """a path that draws itself once (dl = delay in ms) or is simply there"""
    return f'<path class="{c}{" dr" if dl is not None else ""}" d="{d}"' + (f' pathLength="1" style="--d:{dl}ms"' if dl is not None else '') + f'{x}/>'
def T(x, y, s, c='', a='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}>{s}</text>'
ARW = '<defs><marker id="{0}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 10 5 0 10z" fill="{1}"/></marker></defs>'

def structural():
    fr = 'M90 226V118L210 74 330 118V226'
    b = ARW.format('mk-aw', '#8cc9ef') + ARW.format('mk-ag', '#e8c785')
    b += '<path d="M90 226H330L406 186H166Z" fill="#14304a" opacity=".75"/>'
    for k, o in ((2, .55), (1, .75)):
        b += f'<g transform="translate({38*k} {-20*k})" opacity="{o}">{P(fr, "l", 500 + 200*k)}<path d="M74 226H106V236H74ZM314 226H346V236H314Z" fill="#33506f"/></g>'
    b += P('M90 118 166 78M150 96 226 56M210 74 286 34M270 96 346 56M330 118 406 78', 'l', 900)
    b += P('M330 222 368 102M368 202 330 122', 'l thin', 1200)
    b += '<path d="M70 226H110V241H70ZM310 226H350V241H310Z" fill="#7d92ab"/>'
    b += P(fr, 'w', 0)
    b += f'<g class="an sway">{P(fr, "g dash")}</g>'
    b += '<g class="an load" stroke="#e8c785" stroke-width="2" fill="none">' + ''.join(f'<path d="M{x} {y-40}V{y-9}" marker-end="url(#mk-ag)"/>' for x, y in ((106, 112), (150, 96), (210, 74), (270, 96), (314, 112))) + '</g>'
    b += '<g class="an wind" stroke="#8cc9ef" stroke-width="2" fill="none">' + ''.join(f'<path d="M26 {y}H74" marker-end="url(#mk-aw)"/>' for y in (142, 168, 194)) + '</g>'
    b += T(26, 126, 'Wind', 'tb') + T(14, 34, 'Permanent + imposed', 'tg') + T(362, 236, 'Drift check', 'tg')
    return _svg('str', b)

def drainage():
    b = ARW.format('mk-ab', '#8cc9ef')
    b += '<path d="M20 184 470 204V280H20Z" fill="#0e2238"/>' + P('M20 184 470 204', 'w thin', 0)
    b += P('M36 104 105 56 174 104M52 94V182M158 94V186', 'w', 100) + '<path d="M46 180H164V190H46Z" fill="#7d92ab"/>'
    b += '<g class="an rain" stroke="#8cc9ef" stroke-width="2" stroke-linecap="round">' + ''.join(f'<path d="M{x} {y}l-4 13"/>' for x, y in ((52, 20), (82, 4), (112, 24), (142, 8), (176, 30), (210, 10), (246, 28), (284, 6), (318, 26))) + '</g>'
    b += P('M168 104H182V112H168Z', 'b', 300) + P('M176 112V212H196', 'b', 400) + P('M196 186H220V230H196Z', 'b', 700) + P('M220 218 262 222', 'b', 900)
    b += '<path d="M262 210H376V256H262Z" fill="#081423"/><g class="an level"><path d="M264 218H374V254H264Z" fill="#4ba3d9" opacity=".75"/></g>' + P('M262 210H376V256H262Z', 'b', 1000) + P('M376 248 426 252', 'b', 1300) + P('M426 200H450V262H426Z', 'b', 1450)
    b += '<path class="an flow" d="M176 112V212H196M220 218 262 222M376 248 426 252"/>'
    b += P('M404 132V274', 'l dash')
    b += T(258, 186, 'On-site detention', 'tb') + T(470, 112, 'Legal point of', 'tb', 'end') + T(470, 129, 'discharge', 'tb', 'end') + P('M440 136V196', 'l thin') + T(196, 174, 'Pit', 'tb')
    return _svg('drn', b)

def bim():
    R = 'M240 {0} 372 {1} 240 {2} 108 {1}Z'
    def rh(y): return R.format(y-46, y, y+46)
    b = P('M108 74V216M372 74V216M240 120V262', 'l dash')
    b += f'<g class="an l3"><path d="{rh(212)}" fill="#0e2c44"/>{P(rh(212), "b thin", 600)}{P("M168 212 240 237 312 212 348 224", "b", 900)}<g fill="#8cc9ef"><path d="M162 206h12v10h-12zM234 231h12v10h-12zM306 206h12v10h-12z"/></g></g>'
    s = ''.join(f'<path d="M{x} {y}V{y-26}"/>' for x, y in ((108, 143), (174, 166), (240, 189), (306, 166), (372, 143), (240, 97), (174, 120), (306, 120), (240, 143)))
    b += f'<g class="an l2"><path d="{rh(143)}" fill="#2b2a22"/>{P(rh(143), "g", 300)}{P("M174 120 306 166M306 120 174 166", "g thin", 500)}<g stroke="#e8c785" stroke-width="3">{s}</g></g>'
    b += f'<g class="an l1"><path d="{rh(74)}" fill="#1b3550"/>{P(rh(74), "w", 0)}{P(rh(50), "w thin", 200)}<path d="M108 74V50M240 120V96M372 74V50" stroke="#e9f1fa" stroke-width="1.5"/><path d="M130 76l30 11v-14l-30-11zM178 93l30 11v-14l-30-11zM272 104l30-11v-14l-30 11zM320 87l30-11v-14l-30 11z" fill="#8cc9ef" opacity=".55"/></g>'
    b += '<g class="an apart">' + T(384, 72, 'Architecture') + T(384, 141, 'Structure', 'tg') + T(384, 210, 'Stormwater', 'tb') + '</g><g class="an joined">' + T(384, 147, 'One model', 'tg') + '</g>'
    return _svg('bim', b)

def inspection():
    br = ''
    for r in range(10):
        y = 30 + r*21; br += f'M40 {y}H440'
        for c in range(10):
            x = 40 + c*44 + (22 if r % 2 else 0)
            if 40 < x < 440: br += f'M{x} {y}V{y+21}'
    b = '<path d="M40 30H440V240H40Z" fill="#132b43"/>' + f'<path d="{br}M40 240H440" stroke="#35577a" stroke-width="1.5" fill="none"/>' + '<path d="M20 240H460" stroke="#7fa0c4" stroke-width="2"/>'
    cr = 'M128 30V51H150V72H172V93H194V114H216V135H238V156H260V177H282V198H304V219H326V240'
    b += f'<path class="crack an" pathLength="1" d="{cr}"/>'
    b += '<g class="an bars" fill="#e8c785">' + ''.join(f'<path d="M{x} {y}h88v4h-88z"/>' for x, y in ((106, 70), (150, 112), (194, 154), (238, 196))) + '</g>'
    b += '<path class="an laser" d="M40 219H440" stroke="#4ba3d9" stroke-width="2" stroke-dasharray="6 6"/>'
    b += '<g class="an lens"><circle r="36" fill="#081423" fill-opacity=".35" stroke="#fff" stroke-width="3"/><path d="M-12 0H12M0-12V12" stroke="#fff" stroke-width="1.5"/><path d="M26 26 52 52" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>'
    b += '<g class="tag"><path d="M304 40H430V68H304Z" fill="#081423"/>' + T(313, 60, 'Crack mapping') + '</g>'
    b += '<g class="tag"><path d="M52 180H156V206H52Z" fill="#081423"/>' + T(60, 198, 'Level survey', 'tb') + '</g>'
    return _svg('ins', b)

def retrofit():
    b = ARW.format('mk-ar', '#e8c785') + '<path d="M40 210H176V230H304V210H440V280H40Z" fill="#132335"/><path d="M40 210H176M304 210H440" stroke="#7fa0c4" stroke-width="2"/>'
    b += '<path d="M90 50H390V80H90Z" fill="#5f7690"/><path d="M216 80H264V200H216Z" fill="#6c839d"/><path d="M176 200H304V230H176Z" fill="#5f7690"/>' + P('M90 50H390V80H264V200H304V230H176V200H216V80H90Z', 'w', 0)
    b += P('M232 92l10 22-8 18 12 20-6 24', 'cr', 700)
    b += '<g class="an under" fill="#d4a456"><path d="M182 230H226V264H182ZM254 230H298V264H254Z"/></g>'
    b += '<g class="an pl" fill="#4ba3d9"><path d="M204 86H216V196H204Z"/></g><g class="an pr" fill="#4ba3d9"><path d="M264 86H276V196H264Z"/></g>'
    b += '<g class="an batt" fill="#8cc9ef">' + ''.join(f'<path d="M204 {y}H276V{y+7}H204Z"/>' for y in (96, 122, 148, 174)) + '</g>'
    b += '<g class="an load" stroke="#e8c785" stroke-width="2" fill="none">' + ''.join(f'<path d="M{x} 14V43" marker-end="url(#mk-ar)"/>' for x in (120, 180, 240, 300, 360)) + '</g>'
    b += T(292, 138, 'New steel jacket', 'tb') + T(312, 254, 'Underpinning', 'tg') + T(84, 104, 'Existing frame')
    return _svg('ret', b)

def fabrication():
    def mod(x, n, c):
        y = 104; w, h, dx, dy = 100, 92, 30, -22
        return (f'<g class="an {c}"><path d="M{x} {y}l{dx} {dy}h{w}v{h}l{-dx} {-dy}h{-w}z" fill="#10283f"/><path d="M{x} {y}h{w}v{h}h{-w}z" fill="#14304a"/>'
                f'<path class="l thin" d="M{x+20} {y}v{h}M{x+40} {y}v{h}M{x+60} {y}v{h}M{x+80} {y}v{h}M{x} {y+h} {x+50} {y} {x+w} {y+h}"/>'
                f'<path class="g" d="M{x} {y}h{w}v{h}h{-w}zM{x} {y}l{dx} {dy}h{w}l{-dx} {-dy}M{x+w+dx} {y+dy}v{h}l{-dx} {-dy}"/>{T(x+w/2, y+h/2+5, "M"+str(n), "tm", "middle")}</g>')
    b = '<path d="M20 232H460" stroke="#7fa0c4" stroke-width="2"/><g fill="#5f7690">' + ''.join(f'<path d="M{x} 198h12v34h-12z"/>' for x in (84, 178, 190, 278, 290, 376)) + '</g>'
    b += mod(280, 3, 'm3') + mod(180, 2, 'm2') + mod(80, 1, 'm1')
    b += '<g class="an bolts" fill="#fff"><circle cx="180" cy="122" r="4"/><circle cx="180" cy="178" r="4"/><circle cx="280" cy="122" r="4"/><circle cx="280" cy="178" r="4"/></g>'
    b += '<g class="an rig" stroke="#9db1c7" stroke-width="1.5" fill="none"><path d="M330 6V34M330 34 284 76M330 34 408 62"/></g>'
    b += P('M80 254H380M80 248V260M180 248V260M280 248V260M380 248V260', 'b thin', 300) + T(230, 273, 'Assembly set-out', 'tb', 'middle')
    return _svg('fab', b)

def construction():
    b = '<path d="M20 244H460" stroke="#7fa0c4" stroke-width="2"/>'
    L = [(244, 190), (190, 136), (136, 82)]
    for k, (y0, y1) in enumerate(L):
        b += f'<g class="an lv lv{k}"><path class="w" d="M210 {y0}V{y1}M270 {y0}V{y1}M330 {y0}V{y1}M390 {y0}V{y1}"/><path d="M200 {y1-8}H400V{y1}H200Z" fill="#7d92ab"/></g>'
        b += f'<g class="an ok ok{k}"><circle cx="432" cy="{y1+24}" r="13" fill="#d4a456"/><path d="M426 {y1+24}l4.5 5 8-9.5" fill="none" stroke="#081423" stroke-width="2.6"/></g><circle cx="432" cy="{y1+24}" r="13" fill="none" stroke="#7fa0c4" stroke-width="1.5"/>'
    b += P('M84 244V26M104 244V26M84 226 104 206 84 186 104 166 84 146 104 126 84 106 104 86 84 66 104 46M40 34H400M94 10 40 34M94 10 300 34M84 26H104L94 10Z', 'g', 0) + '<path d="M40 34H64V56H40Z" fill="#7d92ab"/>'
    b += '<g class="an trolley"><path d="M290 34V54M250 66 290 54 330 66" stroke="#e9f1fa" stroke-width="1.5" fill="none"/><path d="M246 66H334V73H246Z" fill="#e8c785"/></g>'
    b += T(474, 78, 'Hold points', 'tg', 'end')
    return _svg('con', b)

ART = dict(structural=structural, drainage=drainage, bim=bim, inspection=inspection, retrofit=retrofit, fabrication=fabrication, construction=construction)
def art(k):
    return ART[k]()
