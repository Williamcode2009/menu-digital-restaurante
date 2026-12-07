import json, sys

CSS = r"""
@font-face{font-family:Cinzel;src:url(cinzel.ttf)}
@font-face{font-family:Kaushan;src:url(kaushan.ttf)}
@font-face{font-family:Oswald;src:url(oswald.ttf)}
@font-face{font-family:Alegreya;src:url(alegreya.ttf)}
@font-face{font-family:AlegreyaI;src:url(ai.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1200px;height:1500px;background:#211e1b}
#m{position:relative;width:1200px;height:1500px;overflow:hidden;background:url(board.jpg) 0 0/1200px 1500px}
.abs{position:absolute}
/* textile */
.corner{position:absolute;width:330px;height:260px;background:url(textile_corner.png) 0 0/480px 320px}
.corner.l{left:0;top:0;clip-path:polygon(0 0,100% 0,0 100%)}
.corner.r{right:0;top:0;clip-path:polygon(0 0,100% 0,100% 100%);background-position:-150px 0}
.cornerline{position:absolute;top:0;width:420px;height:6px;background:#e9d8b4;opacity:.55;transform-origin:0 0}
.band{position:absolute;left:0;bottom:0;width:1200px;height:50px;background:url(textile_band.png) 0 0/1280px 96px;
  box-shadow:0 -4px 0 #e9d8b4 inset}
.band:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:#e9d8b4;opacity:.7}
/* header */
.pyr{left:50%;top:6px;transform:translateX(-50%) scale(.9);transform-origin:50% 0}
.t1{left:0;right:0;top:124px;text-align:center;font:900 112px/1 Cinzel;letter-spacing:6px;color:#eee0c2;
  filter:url(#rough);text-shadow:0 4px 0 rgba(0,0,0,.35)}
.t2{left:0;right:0;top:212px;text-align:center;font:400 128px/1.1 Kaushan;transform:rotate(-3deg);
  background:linear-gradient(180deg,#ffdb4d 10%,#f5a623 55%,#e8781a 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 5px 0 rgba(0,0,0,.55))}
.tag{left:0;right:0;top:372px;text-align:center;font:italic 500 33px/1 AlegreyaI;color:#efe3c8;letter-spacing:.5px}
.tag span{display:inline-block;width:150px;height:2px;background:linear-gradient(90deg,transparent,#d9c39a);vertical-align:middle;margin:0 22px}
.tag span.r{background:linear-gradient(90deg,#d9c39a,transparent)}
.orn{top:190px}
/* sections */
.sec{position:absolute}
.lab{position:relative;display:inline-block;padding:10px 46px 8px 30px;margin:0 0 16px -14px;font:700 40px/1 Oswald;letter-spacing:.5px;color:#2a1c12;text-transform:uppercase}
.lab svg{position:absolute;left:0;top:0;width:100%;height:100%;z-index:-1}
.lab{isolation:isolate}
.it{display:flex;align-items:baseline;font:600 29px/1.32 Alegreya;color:#f1e8d6}
.it .n{white-space:nowrap}
.it .d{flex:1;margin:0 12px;border-bottom:4px dotted rgba(241,232,214,.55);transform:translateY(-7px)}
.it .p{font-weight:800;color:#ffd257}
.sub{font:italic 500 22px/1.15 AlegreyaI;color:#d9c39a;margin:-2px 0 8px 2px}
.sub b{font-weight:700;color:#e9d8b4}
.vline{position:absolute;width:3px;background:linear-gradient(180deg,transparent,#c9a46a 20%,#c9a46a 80%,transparent);opacity:.75}
.food{position:absolute;filter:drop-shadow(0 18px 18px rgba(0,0,0,.6))}
.foot{left:0;right:0;top:1368px;text-align:center;font:400 62px/1 Kaushan;color:#f1e3c4;filter:drop-shadow(0 4px 0 rgba(0,0,0,.5))}
.foot em{font-style:normal;background:linear-gradient(180deg,#ffdb4d,#f39a1e);-webkit-background-clip:text;color:transparent}
.swoosh{left:50%;top:1434px;transform:translateX(-50%)}
"""

PYR = """<svg class="abs pyr" width="640" height="125" viewBox="0 0 640 125" fill="none" stroke="#e7d6b2" stroke-width="2.2" stroke-linejoin="round" opacity=".8">
<path d="M0 118 L70 70 L105 88 L160 40 L205 75 L230 60" />
<path d="M640 118 L575 66 L540 86 L480 36 L435 72 L410 60"/>
<path d="M95 96 l18 -10 M150 62 l14 -12 M175 70 l12 -9 M500 58 l-14 -12 M470 66 l-12 -10 M555 82 l-12 -10" stroke-width="1.5" opacity=".7"/>
<path d="M200 118 H440 M214 104 H426 M228 90 H412 M242 76 H398 M256 62 H384 M270 48 H370"/>
<path d="M200 118 L214 104 L228 90 L242 76 L256 62 L270 48 M440 118 L426 104 L412 90 L398 76 L384 62 L370 48"/>
<path d="M296 48 V30 H344 V48 M290 30 H350 M306 30 V18 H334 V30 M313 26 v-5 M320 26 v-5 M327 26 v-5"/>
<path d="M300 118 L306 48 M340 118 L334 48"/>
<path d="M303 104 H337 M304 90 H336 M305 76 H335 M305.5 62 H334.5" stroke-width="1.4"/>
<path d="M150 118 q30 -8 50 0 M440 118 q30 -8 50 0" stroke-width="1.5" opacity=".7"/>
</svg>"""

def ornament(x, flip):
    leaves = []
    cols = ['#c0392b', '#1f7a3d', '#a8231a', '#2e9b4f', '#c0392b']
    angs = [-62, -32, 0, 30, 60]
    for c, a in zip(cols, angs):
        leaves.append(f'<path d="M0 0 C -14 -30 -10 -70 0 -92 C 10 -70 14 -30 0 0Z" fill="{c}" transform="rotate({a})"/>')
    # small inner leaves
    for a in (-46, -15, 15, 46):
        leaves.append(f'<path d="M0 -6 C -6 -22 -5 -42 0 -54 C 5 -42 6 -22 0 -6Z" fill="#f2b632" opacity=".9" transform="rotate({a})"/>')
    tr = f"translate(90 105) scale({-1 if flip else 1} 1) rotate(-12)"
    return f'<svg class="abs orn" style="left:{x}px" width="180" height="120"><g transform="{tr}">{"".join(leaves)}</g></svg>'

def label(text, w):
    # rough brush-stroke tan label
    return f'''<div class="lab">{text}<svg viewBox="0 0 400 60" preserveAspectRatio="none">
<path d="M6 10 C 60 3 140 6 230 4 C 300 3 360 6 394 9 L 386 18 L 397 26 L 389 34 L 396 44 L 388 52 C 300 57 200 54 120 56 C 70 57 30 55 4 52 L 10 44 L 2 34 L 9 25 L 1 17 Z" fill="#e6cc9c"/>
<path d="M30 14 C 120 10 250 12 370 14" stroke="#f3e3c2" stroke-width="3" opacity=".6" fill="none"/>
<path d="M20 48 C 120 50 260 47 375 46" stroke="#c9a670" stroke-width="3" opacity=".55" fill="none"/>
</svg></div>'''

def section(x, y, w, title, items):
    h = [f'<div class="sec" style="left:{x}px;top:{y}px;width:{w}px">', label(title, w)]
    for it in items:
        h.append(f'<div class="it"><span class="n">{it[0]}</span><span class="d"></span><span class="p">{it[1]}</span></div>')
        if len(it) > 2:
            h.append(f'<div class="sub">{it[2]}</div>')
    h.append('</div>')
    return ''.join(h)

def food(src, x, y, w, rot=0):
    return f'<img class="food" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'

def page(cfg):
    body = []
    body.append('<svg width="0" height="0" style="position:absolute"><filter id="rough" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -2.4 0 0 0 2.25" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter></svg><div class="corner l"></div><div class="corner r"></div>')
    body.append(PYR)
    body.append(ornament(70, False) + ornament(950, True))
    body.append('<div class="abs t1">EL RINCÓN</div><div class="abs t2">Chiapaneco</div>')
    body.append('<div class="abs tag"><span></span>Sabor tradicional en cada bocado<span class="r"></span></div>')
    body += cfg['parts']
    body.append('<div class="abs foot">¡Ven a probar <em>nuestros antojitos!</em></div>')
    body.append('<svg class="abs swoosh" width="620" height="20"><path d="M10 14 C 200 2 420 2 610 10" stroke="#f39a1e" stroke-width="5" fill="none" stroke-linecap="round"/></svg>')
    body.append(ornament(40, False).replace('top:190px', '').replace('class="abs orn"', 'class="abs orn" style="top:1330px;left:60px"', 1) if False else '')
    body.append('<div class="band"></div>')
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="m">{"".join(body)}</div></body></html>'

R = '<b>Rellenos:</b> pastor · asada · champiñón · chorizo'

A = dict(parts=[
    section(64, 440, 560, 'Antojitos', [('Quekas', '$40', R), ('Sopes', '$30', R), ('Gringas', '$30'), ('Mestizas', '$30')]),
    food('cut_a_queka.png', 700, 430, 410, -3),
    food('cut_a_sope.png', 770, 590, 450, 2),
    food('cut_a_tacos.png', -30, 770, 520, 0),
    '<div class="vline" style="left:560px;top:800px;height:230px"></div>',
    section(610, 840, 520, 'Tacos', [('Tacos de maíz', '$20'), ('Tacos de harina', '$25')]),
    section(64, 1080, 560, 'Tortas y más', [('Tortas', '$40'), ('Tortas especiales', '$50'), ('Burritos', '$130'), ('Nachos', '$150'), ('Huaraches', '$150')]),
    food('cut_a_torta.png', 650, 1030, 380, -2),
    food('cut_a_nachos.png', 780, 1160, 440, 0),
])

B = dict(parts=[
    section(64, 440, 580, 'Birria', [('Nachos supremo', '$150', 'Base de papas, queso amarillo y carne'), ('Quekabirria', '$70'), ('Quesabirria', '$120'), ('Consomé de birria', '$100')]),
    food('cut_b_nachos.png', 720, 410, 420, 0),
    food('cut_b_consome.png', 680, 640, 300, 0),
    food('cut_b_huarache.png', 20, 770, 440, -2),
    '<div class="vline" style="left:560px;top:800px;height:230px"></div>',
    section(610, 860, 520, 'Huarache', [('Huarache norteño', '$150')]),
    section(64, 1080, 580, 'Tacos y más', [('Taco de maíz', '$30'), ('Taco de harina', '$35'), ('Torta', '$60'), ('Burrito gigante', '$160')]),
    food('cut_b_tacos.png', 700, 1010, 360, 3),
    food('cut_b_torta.png', 880, 1150, 330, -2),
])

for name, cfg in (('antojitos', A), ('birria', B)):
    open(f'/tmp/claude-0/s/480477129007/scratchpad/build/{name}.html', 'w').write(page(cfg))
