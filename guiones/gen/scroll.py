# Reel "Nunca llegás al final" (scroll infinito, Aza Raskin). Todo el video es un feed que se desliza; el último cuadro
# engancha con el primero (loop). A Raskin no se lo dibuja: se lo nombra con texto. Uso: python3 scroll.py <voz.mp3> [salida.json]
import json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantilla"))
from ilu import R, C, E, P, L, G, guardar
from fig import *

BG, CARD, LINE, TX, SOFT = "#0B0B12", "#171722", "#2B2B3D", "#F5F5FA", "#8C8CA6"
ACC, VIO, CYAN, YEL, MONO = "#FF2E93", "#7C5CFF", "#2DE2E6", "#FFD60A", "JetBrains Mono"
HUES = (ACC, VIO, CYAN, YEL)
DEFS = (rgrad("g1", ACC, .26) + rgrad("g2", VIO, .30)
        + '<linearGradient id="{id}-veil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B0B12" stop-opacity="1"/>'
          '<stop offset=".7" stop-color="#0B0B12" stop-opacity="1"/><stop offset="1" stop-color="#0B0B12" stop-opacity="0"/></linearGradient>')
VEIL = '<rect x="0" y="0" width="1080" height="560" fill="url(#{id}-veil)"/>'
DUR = "c.t1-c.t0"
LOGOS = os.path.join(HERE, "..", "..", "plantilla", "logos")
MARCAS = json.load(open(os.path.join(LOGOS, "marcas.json")))


def logo(name, x, y, size, color=None):
    raw = open(os.path.join(LOGOS, name + ".svg")).read()
    inner = re.sub(r"^.*?<svg[^>]*>", "", raw, flags=re.S).rsplit("</svg>", 1)[0]
    m = MARCAS[name]
    fill = "" if m.get("multi") else f' fill="{color or m["color"]}"'
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{m["viewBox"]}"{fill}>{inner}</svg>'


def post(x, y, w, h, hue):
    """Tarjeta de feed genérica (sin marca)."""
    mh = h - 176
    return (R(x, y, w, h, 34, CARD, stroke=LINE, stroke_width=4) + C(x + 56, y + 56, 30, hue) + R(x + 104, y + 36, w * .34, 16, 8, "#3A3A52") + R(x + 104, y + 62, w * .2, 12, 6, LINE)
            + R(x + 24, y + 104, w - 48, mh, 22, hue, opacity=.86) + C(x + w * .3, y + 104 + mh * .5, mh * .24, "#fff", opacity=.16)
            + P(f"M{x + w * .56} {y + 104 + mh * .8} L{x + w * .72} {y + 104 + mh * .34} L{x + w * .9} {y + 104 + mh * .8} Z", "#fff", opacity=.16)
            + C(x + 50, y + h - 38, 14, "none", stroke=SOFT, stroke_width=5) + R(x + 84, y + h - 50, 56, 24, 12, "none", stroke=SOFT, stroke_width=5) + R(x + w - 150, y + h - 46, 110, 14, 7, LINE))


def shell(sc, k, body, last=False):
    """Fondo + riel de scroll que nunca llega abajo + gesto de deslizar antes de cada cambio de post."""
    ky = 560 + 840 * (1 - .84 ** k)
    rail = L(986, 560, 986, 1460, LINE, 8) + R(980, ky, 12, 96, 6, SOFT, id="{id}-knob")
    sw = G("sw", C(790, 1400, 52, "#fff", opacity=.26) + C(790, 1400, 52, "none", stroke="#fff", stroke_width=5, opacity=.85), op=0)
    sc.a(F("-knob", "y:0", f'y:{840 * (1 - .84 ** (k + 1)) - (ky - 560):.0f}, duration:{DUR}, ease:"none"', T0))
    if not last:
        sc.a(F("-sw", "opacity:0, y:0", "opacity:1, y:0, duration:.08", T1 - .46), F("-sw", "y:0", 'y:-460, duration:.3, ease:"power2.in"', T1 - .38),
             F("-sw", "opacity:1", "opacity:0, duration:.1", T1 - .14)).s("deslizar", T1 - .38, .8)
    bgx = R(-200, -200, 1480, 2320, 0, BG) + C(120, 700, 620, "url(#{id}-g2)") + C(980, 1500, 680, "url(#{id}-g1)")
    return scene(cam(bgx + body) + VEIL + rail + sw, DEFS, bg=BG)


B = []
# ---------------------------------------------------------------- 1. gancho: el feed que no termina
sc = Sc(); kd, kp = sc.cue("diseñó"), sc.cue("perdón")
stream = G("fs", "".join(post(170, 300 + k * 340, 740, 310, HUES[k % 4]) for k in range(9)))
inf = "M" + " L".join(f"{540 + 330 * math.cos(t) / (1 + math.sin(t) ** 2):.1f} {990 + 330 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2) * 1.5:.1f}" for t in [k * 2 * math.pi / 80 for k in range(81)])
loop8 = (P(inf, id="{id}-inf2", stroke=ACC, stroke_width=44, stroke_linecap="round", stroke_dasharray=2200, stroke_dashoffset=2200, filter="url(#{id}-blur)", opacity=.7)
         + P(inf, id="{id}-inf", stroke="#fff", stroke_width=20, stroke_linecap="round", stroke_dasharray=2200, stroke_dashoffset=2200))
fin = G("fin", R(390, 1340, 300, 100, 50, YEL, filter="url(#{id}-sh)") + txt(506, 1410, "FIN", 62, BG) + P("M604 1366 L604 1410 M584 1392 L604 1414 L624 1392", stroke=BG, stroke_width=10, stroke_linecap="round", stroke_linejoin="round"))
cnt = G("cnt", R(100, 590, 400, 70, 35, BG, stroke=LINE, stroke_width=4) + txt(128, 637, "POSTS VISTOS:", 26, SOFT, MONO, "start", weight=700) + txt(470, 639, "128", 34, TX, MONO, "end", tid="n", weight=700))
sorry = bubble_tail(230, 1130, 620, 250, "sry", "#fff", "left", txt(540, 1262, "perdón.", 120, BG, "Lora", weight=600, extra=' font-style="italic"')
                    + txt(540, 1338, "— EL QUE LO INVENTÓ", 27, "#6B7280", MONO, weight=700), 0)
sc.a(F("-fs", "y:0", 'y:-1360, duration:1.9, repeat:7, ease:"none"', T0), F("-fin", "y:0", 'y:16, duration:.4, yoyo:true, repeat:21, ease:"sine.inOut"', T0),
     f'const o1={{v:128}}, e1=document.querySelector(id+"-n"); F(o1, {{v:128}}, {{v:197, duration:7, ease:"none", onUpdate:()=>{{ e1.textContent=Math.round(o1.v); }}}}, c.t0);',
     F("-fs", "opacity:1", "opacity:.3, duration:.3", kd - .3), F("-fin", "opacity:1", "opacity:0, duration:.2", kd - .3), F("-cnt", "opacity:1", "opacity:0, duration:.2", kd - .3),
     'IL.draw(id+"-inf", ' + (kd - .25).js + ', 2200, .9); IL.draw(id+"-inf2", ' + (kd - .25).js + ', 2200, .9);',
     F("-inf2", "opacity:.7", "opacity:.25, duration:.5, yoyo:true, repeat:7", kd + .7),
     F("-sry", 'opacity:0, scale:.5, transformOrigin:"20% 100%"', 'opacity:1, scale:1, duration:.35, ease:"back.out(2)"', kp - .3))
sc.s("whoosh_bajo", T0, .5).s("riser", kd - 1.2, .4).s("whoosh", kd - .25, .7).s("burbuja", kp - .3, .9)
for k in range(5):
    sc.s("tic", T0 + .3 + k * .42, .3, 1300)
B.append(sc.beat("Nunca llegás al final. Alguien lo diseñó así, y hoy *pide perdón*.", shell(sc, 1, stream + fin + cnt + loop8 + sorry), deriva=False, golpes=False))

# ---------------------------------------------------------------- 2. 2006: había que tocar "siguiente"
sc = Sc(); kt, ks = sc.cue("terminaban"), sc.cue("siguiente")
rows = "".join(R(158, 744 + k * 126, 150, 100, 8, ("#D9A441", "#5B8DEF", "#6BBF8A", "#C96B6B")[k]) + R(330, 756 + k * 126, 520, 20, 10, "#3A3A3A") + R(330, 790 + k * 126, 420, 14, 7, "#A8A8A8")
               + R(330, 814 + k * 126, 470, 14, 7, "#C8C8C8") for k in range(4))
win = (R(110, 560, 860, 880, 22, "#ECE9D8", filter="url(#{id}-sh)") + R(110, 560, 860, 74, 22, "#1E5BD8") + R(110, 604, 860, 30, 0, "#1E5BD8")
       + txt(420, 610, "Navegador - Noticias", 30, "#fff", "FreeSans", "start", weight=700) + R(900, 578, 40, 38, 6, "#D9534F") + txt(920, 607, "x", 30, "#fff", "FreeSans", weight=700)
       + R(852, 578, 40, 38, 6, "#3A7BF0") + R(804, 578, 40, 38, 6, "#3A7BF0")
       + R(134, 650, 812, 54, 8, "#fff", stroke="#9AA3B2", stroke_width=3) + txt(152, 687, "http://www.noticias-ejemplo.com/?pagina=1", 26, "#333", MONO, "start", weight=500, ls="0")
       + R(134, 720, 812, 560, 6, "#fff") + rows
       + G("end", L(158, 1262, 922, 1262, "#D9534F", 5, stroke_dasharray="16 12") + pill(540, 1262, 360, 50, "FIN DE LA PÁGINA", "#D9534F", "#fff", 24, font=MONO), op=0)
       + txt(158, 1380, "« 1  2  3  4 … 9", 36, "#1E5BD8", "FreeSans", "start", weight=700)
       + G("btn", R(640, 1326, 290, 78, 10, "#E1E1E1", stroke="#7A7A7A", stroke_width=4) + txt(785, 1378, "Siguiente »", 38, "#111", "FreeSans", weight=700)))
yr = G("yr", '<g transform="rotate(-7 250 560)">' + R(120, 510, 270, 110, 26, ACC, filter="url(#{id}-sh2)") + txt(255, 592, "2006", 84, "#fff") + '</g>')
cur = G("cur", P("M0 0 L0 66 L19 49 L32 78 L45 72 L32 44 L58 44 Z", "#fff", stroke="#111", stroke_width=5, stroke_linejoin="round"))
ring = C(785, 1365, 60, "none", stroke=ACC, stroke_width=12, id="{id}-rg", opacity=0)
sc.a(F("-yr", 'scale:2, opacity:0, transformOrigin:"50% 50%"', 'scale:1, opacity:1, duration:.25, ease:"power4.in"', T0 + .1), setv("-cur", "x:380, y:930", T0),
     pop("-end", kt - .15, .3), F("-cur", "x:380, y:930", 'x:772, y:1352, duration:.7, ease:"power2.inOut"', ks - .85),
     F("-btn", 'scale:1, transformOrigin:"50% 50%"', "scale:.9, duration:.08, yoyo:true, repeat:1", ks - .1),
     F("-rg", 'opacity:1, scale:.4, transformOrigin:"50% 50%"', 'opacity:0, scale:1.6, duration:.45, ease:"power2.out"', ks - .1))
sc.s("sello", T0 + .3, .7).s("pop", kt - .15, .7, 300).s("clic", ks - .1, 1.0).s("ding", ks, .5, 1760)
B.append(sc.beat("Año {2006|dos mil seis}. Las páginas se terminaban, y había que tocar *siguiente*.", shell(sc, 2, win + yr + ring + cur), deriva=False, golpes=False))

# ---------------------------------------------------------------- 3. borró ese botón
sc = Sc(); kb, kc = sc.cue("borró"), sc.cue("cargue")
card = (R(120, 556, 840, 156, 32, CARD, stroke=ACC, stroke_width=5, filter="url(#{id}-sh2)") + C(206, 634, 50, LINE) + C(206, 620, 19, SOFT) + P("M172 668 Q206 628 240 668 Z", SOFT)
        + txt(284, 636, "AZA RASKIN", 60, TX, anchor="start") + txt(286, 682, "DISEÑADOR · 22 AÑOS · 2006", 27, SOFT, MONO, "start", weight=700))
row = lambda y, k: R(186, y, 130, 90, 8, ("#D9A441", "#5B8DEF", "#6BBF8A", "#C96B6B", "#9B7BE0")[k % 5]) + R(340, y + 12, 480, 20, 10, "#3A3A3A") + R(340, y + 46, 380, 14, 7, "#A8A8A8") + R(340, y + 70, 430, 14, 7, "#C8C8C8")
page = (f'<clipPath id="{{id}}-pc"><rect x="150" y="770" width="780" height="700" rx="24"/></clipPath>' + R(150, 770, 780, 700, 24, "#ECE9D8", filter="url(#{id}-sh)")
        + '<g clip-path="url(#{id}-pc)">' + R(170, 790, 740, 760, 8, "#fff") + row(812, 0) + row(930, 1) + row(1048, 2)
        + f'<clipPath id="{{id}}-bc"><rect id="{{id}}-bcr" x="300" y="1150" width="480" height="150"/></clipPath><g clip-path="url(#{{id}}-bc)">'
        + R(310, 1176, 460, 104, 14, "#E1E1E1", stroke="#7A7A7A", stroke_width=5) + txt(540, 1248, "Siguiente »", 56, "#111", "FreeSans", weight=700) + '</g>'
        + "".join(G(f"nr{k}", row(1166 + k * 118, k + 3), op=0) for k in range(3)) + '</g>')
eraser = G("er", '<g transform="rotate(-28 250 1230)">' + R(150, 1180, 210, 100, 20, "#FF8FB8", stroke="#C2557F", stroke_width=5) + R(150, 1180, 76, 100, 20, "#3B82F6") + R(196, 1180, 30, 100, 0, "#3B82F6") + '</g>', op=0)
spin = G("spin", C(540, 1420, 26, "none", stroke=ACC, stroke_width=9, stroke_dasharray="90 80", stroke_linecap="round"), op=0)
sc.a(F("-er", "opacity:0, x:-260", "opacity:1, x:-120, duration:.2", kb - .45), F("-er", "x:-120, y:0", 'x:520, y:10, duration:.55, ease:"power1.inOut"', kb - .25),
     F("-bcr", "attr:{x:300, width:480}", 'attr:{x:790, width:0}, duration:.5, ease:"power1.inOut"', kb - .2), F("-er", "opacity:1", "opacity:0, duration:.2", kb + .35),
     F("-spin", "opacity:0", "opacity:1, duration:.15", kb + .45), F("-spin", 'rotation:0, svgOrigin:"540 1420"', 'rotation:1080, svgOrigin:"540 1420", duration:2.4, ease:"none"', kb + .45),
     "".join(F(f"-nr{k}", "opacity:0, y:140", 'opacity:1, y:0, duration:.4, ease:"power3.out"', kc - .2 + k * .28) for k in range(3)), F("-spin", "opacity:1", "opacity:0, duration:.15", kc + .5))
sc.s("pop", T0 + .1, .5).s("deslizar", kb - .25, 1.0).s("swish", kb + .1, .5).s("pop", kc - .2, .6, 500).s("pop", kc + .08, .6, 560).s("pop", kc + .36, .6, 620)
B.append(sc.beat("{Aza Raskin|Asa Raskin}, un diseñador de {22|veintidós} años, borró ese botón: que lo que sigue *cargue solo*.", shell(sc, 3, card + page + spin + eraser), deriva=False, golpes=False))

# ---------------------------------------------------------------- 4. sin final no hay un momento para irte
sc = Sc(); vos = Fig("vos", "clara", "#5A3A1A", "#F97316", ropa="remera", manga="corta", s=.9)
kpe, kf, ki = sc.cue("Pero"), sc.cue("final"), sc.cue("irte")
clk = G("clk", R(150, 600, 150, 220, 75, CARD, stroke=TX, stroke_width=7) + L(225, 600, 225, 690, TX, 7) + R(150, 600, 75, 90, 0, ACC, opacity=.9) + pill(480, 710, 300, 90, "−1 CLIC", "#22C55E", BG, 46))
belt = (R(-200, 1380, 1480, 30, 15, LINE) + G("belt", "".join(post(-340 + k * 330, 1420, 300, 250, HUES[k % 4]) for k in range(7))))
ex = G("ex", R(650, 640, 300, 150, 24, "#0C2A18", stroke="#22C55E", stroke_width=8, filter="url(#{id}-sh2)") + txt(846, 734, "SALIDA", 42, "#22C55E") + R(676, 664, 62, 102, 8, "#22C55E") + C(726, 716, 6, "#0C2A18"), op=0)
dash = L(520, 1010, 760, 800, "#22C55E", 7, stroke_dasharray="6 20", id="{id}-ds", opacity=0)
sc.a(vos.walk(T0, 6.4, 0, arms=False), vos.arm(T0, 18, 30, d=.01), vos.arm(T0, -14, 20, "L", d=.01), vos.blink(T0 + 1.2, T0 + 3.4), F("-belt", "x:0", 'x:-330, duration:.9, repeat:9, ease:"none"', T0),
     pop("-clk", T0 + .1, .3), F("-clk", "opacity:1, y:0", "opacity:0, y:-60, duration:.25", kpe - .2),
     pop("-ex", kf - .25, .3), F("-ds", "opacity:0", "opacity:.9, duration:.2", kf), F("-ds", "strokeDashoffset:0", 'strokeDashoffset:-104, duration:1, repeat:5, ease:"none"', kf),
     F("-ex", 'scale:1, x:0, y:0, transformOrigin:"50% 50%"', f'scale:.42, x:150, y:-66, duration:{(T1 - .5).js}-{(kf + .2).js}, ease:"power1.in"', kf + .2),
     F("-ex", "opacity:1", "opacity:.25, duration:.09, yoyo:true, repeat:5", ki - .05), vos.arm(ki - .3, 120, 20, d=.3), vos.surprise(ki - .2))
sc.s("pop", T0 + .1, .6).s("clic", T0 + .3, .7).s("whoosh_baja", kpe - .2, .5).s("ding", kf - .25, .6, 660).s("error", ki - .05, .6)
B.append(sc.beat("Quería ahorrarte un clic. Pero sin final, no hay *un momento para irte*.", shell(sc, 4, clk + dash + ex + belt + vos.svg(400, 1384)), deriva=False, golpes=False))

# ---------------------------------------------------------------- 5. las redes lo adoptaron; él hizo la cuenta
sc = Sc(); kr, kcu = sc.cue("redes"), sc.cue("cuenta")
NETS = ("instagram", "tiktok", "youtube", "x", "linkedin")
tiles = "".join(G(f"tl{k}", R(107 + k * 179, 600, 150, 150, 38, "#fff", filter="url(#{id}-sh2)") + logo(n, 138 + k * 179, 631, 88)
                  + f'<clipPath id="{{id}}-tc{k}"><rect x="{107 + k * 179}" y="772" width="150" height="230" rx="16"/></clipPath><g clip-path="url(#{{id}}-tc{k})"><g id="{{id}}-mf{k}">'
                  + "".join(R(117 + k * 179, 780 + j * 78, 130, 64, 14, CARD, stroke=LINE, stroke_width=3) + R(129 + k * 179, 796 + j * 78, 30, 30, 8, HUES[(j + k) % 4]) for j in range(5)) + '</g></g>', op=0)
                for k, n in enumerate(NETS))
keys = "".join(R(330 + c * 108, 1262 + r * 96, 92, 78, 16, LINE, id=f"{{id}}-ky{r * 4 + c}") for r in range(2) for c in range(4))
calc = G("calc", R(296, 1080, 488, 390, 38, CARD, stroke=SOFT, stroke_width=5, filter="url(#{id}-sh)") + R(326, 1112, 428, 116, 18, "#0B1F14")
         + txt(734, 1196, "0", 80, "#39FF88", MONO, "end", tid="dsp", weight=700, ls="0") + keys, op=0)
sc.a("".join(pop(f"-tl{k}", kr - .3 + k * .12, .3) + F(f"-mf{k}", "y:0", 'y:-78, duration:.5, repeat:13, ease:"none"', kr - .3 + k * .12) for k in range(5)),
     F("-calc", "opacity:0, y:120", 'opacity:1, y:0, duration:.4, ease:"back.out(1.6)"', kcu - .5),
     f'const o5={{v:0}}, e5=document.querySelector(id+"-dsp"); F(o5, {{v:0}}, {{v:40, duration:2.2, ease:"none", onUpdate:()=>{{ const n=Math.floor(o5.v); e5.textContent=((n*7919+13)*(n+3)%900000+1000).toLocaleString("es-AR"); }}}}, {(kcu - .3).js});',
     "".join(F(f"-ky{(k * 3) % 8}", 'fill:"#2B2B3D"', f'fill:"{ACC}", duration:.07, yoyo:true, repeat:1', kcu - .25 + k * .16) for k in range(9)))
for k in range(5):
    sc.s("pop", kr - .3 + k * .12, .6, 400 + k * 70)
for k in range(9):
    sc.s("tecla", kcu - .25 + k * .16, .7)
B.append(sc.beat("Las redes lo adoptaron. Y él, años después, hizo la cuenta:", shell(sc, 5, tiles + calc), deriva=False, golpes=False))

# ---------------------------------------------------------------- 6. 200.000 vidas humanas por día
sc = Sc(); kv, kde = sc.cue("vidas"), sc.cue("deslizando")
man = lambda x, y, c, o=1: C(x, y, 12, c, opacity=o) + R(x - 12, y + 16, 24, 36, 11, c, opacity=o)
ppl = "".join(man(118 + c * 65, 596 + r * 74, "#34344A") for r in range(5) for c in range(14)) + "".join(G(f"pc{c}", "".join(man(118 + c * 65, 596 + r * 74, HUES[(c + r) % 4]) for r in range(5))) for c in range(14))
big = (txt(530, 1214, "0", 246, TX, "Anton", tid="num", ls="0") + txt(540, 1316, "VIDAS HUMANAS", 86, ACC, tid="vh", op=0) + pill(540, 1392, 300, 72, "POR DÍA", YEL, BG, 42, "pd", 0)
       + txt(540, 1466, "LA CUENTA ES DEL PROPIO RASKIN", 24, SOFT, MONO, weight=700, ls=".06em"))
sw2 = G("sw2", C(880, 1180, 46, "#fff", opacity=.26) + C(880, 1180, 46, "none", stroke="#fff", stroke_width=5, opacity=.85), op=0)
sc.a(f'const o6={{v:0}}, e6=document.querySelector(id+"-num"); F(o6, {{v:0}}, {{v:200000, duration:1.0, ease:"power2.out", onUpdate:()=>{{ e6.textContent=Math.round(o6.v).toLocaleString("es-AR"); }}}}, {(T0 + .05).js});',
     pulse("-num", T0 + 1.05, 1, 1.07), slam("-vh", kv - .15, .2, 1.8, 0), pop("-pd", kv + .9, .3),
     "".join(F(f"-pc{c}", "opacity:1", "opacity:0, duration:.35", T0 + .5 + c * .22) for c in range(14)),
     F("-sw2", "opacity:0, y:0", "opacity:1, y:0, duration:.1", kde - .1), F("-sw2", "y:0", 'y:-380, duration:.42, repeat:3, ease:"power2.in"', kde), F("-sw2", "opacity:1", "opacity:0, duration:.1", kde + 1.6))
sc.s("riser", T0 - .1, .6).s("golpe", T0 + 1.05, 1.0).s("caida", T0 + 1.05, .7).s("sello", kv + .02, .7).s("pop", kv + .9, .6)
for k in range(4):
    sc.s("deslizar", kde + k * .42, .6)
B.append(sc.beat("*{200.000|doscientas mil} vidas humanas* gastadas por día, deslizando el dedo.", shell(sc, 6, ppl + big + sw2), deriva=False, golpes=False))

# ---------------------------------------------------------------- 7. lo dijo en un juicio contra Meta
sc = Sc(); kj, km, ka = sc.cue("juicio"), sc.cue("Meta"), sc.cue("arrepiente")
vs = (G("v1", R(130, 680, 340, 136, 28, CARD, stroke=LINE, stroke_width=4) + txt(300, 740, "NUEVO", 40, TX) + txt(300, 788, "MÉXICO", 40, TX), op=0) + txt(540, 772, "VS", 62, ACC, tid="vsx", op=0)
      + G("v2", R(610, 680, 340, 136, 28, "#fff") + logo("meta", 636, 706, 84) + txt(740, 772, "Meta", 60, "#111", "FreeSans", "start", weight=700), op=0))
stand = (R(196, 1150, 688, 54, 12, "#8B5A34") + R(230, 1200, 620, 300, 14, "#6B4226", filter="url(#{id}-sh)") + R(270, 1240, 540, 220, 10, "#7A4D2B")
         + txt(540, 1290, "TESTIGO", 26, "#E8D9A8", MONO, weight=700, ls=".2em") + R(350, 1310, 380, 96, 12, "#D4AF37", id="{id}-plate") + txt(540, 1376, "A. RASKIN", 50, "#3A2A08"))
micro = L(540, 1150, 540, 1046, "#C9CED6", 12) + mic(540, 986, 1.25, "#E8ECFF", "mi") + "".join(
    P(f"M{540 - s * (96 + k * 44)} {936 - k * 14} Q{540 - s * (130 + k * 50)} 986 {540 - s * (96 + k * 44)} {1036 + k * 14}", id=f"{{id}}-mw{k}{'a' if s > 0 else 'b'}", stroke=CYAN, stroke_width=9, stroke_linecap="round", opacity=0)
    for k in range(3) for s in (1, -1))
gavel = G("gv", '<g transform="translate(860 960)">' + R(-150, -16, 190, 32, 14, "#8B5A34") + R(20, -62, 84, 124, 18, "#6B4226", stroke="#8B5A34", stroke_width=6) + '</g>', op=0) + R(770, 1104, 190, 46, 12, "#4A2D18", id="{id}-blk", opacity=0)
tag = pill(540, 596, 720, 62, "SANTA FE, NUEVO MÉXICO · FEB 2026", YEL, BG, 26, "tag", 0, MONO)
decl = pill(540, 860, 520, 66, "DECLARÓ COMO TESTIGO", CARD, TX, 28, "dc", 0, MONO, CYAN, 4)
sc.a(pop("-tag", T0 + .1, .3), F("-gv", "opacity:0", "opacity:1, duration:.15", kj - .5), F("-blk", "opacity:0", "opacity:1, duration:.15", kj - .5),
     F("-gv", 'rotation:-58, svgOrigin:"710 960"', 'rotation:28, svgOrigin:"710 960", duration:.22, ease:"power3.in"', kj - .22), F("-gv", 'rotation:28, svgOrigin:"710 960"', 'rotation:-30, svgOrigin:"710 960", duration:.3, ease:"power2.out"', kj + .02),
     F("-gv", "opacity:1", "opacity:0, duration:.3", km - .5), F("-blk", "opacity:1", "opacity:0, duration:.3", km - .5),
     pop("-v1", km - .45, .25), pop("-vsx", km - .3, .25), slam("-v2", km - .15, .2, 1.8, 0),
     "".join(F(f"-mw{k}{s}", "opacity:0", "opacity:1, duration:.16, yoyo:true, repeat:7", ka - .5 + k * .1) for k in range(3) for s in "ab"), pulse("-mi", ka - .5, 3, 1.08),
     pop("-dc", ka - .1, .3), F("-plate", 'fill:"#D4AF37"', 'fill:"#FFE27A", duration:.3, yoyo:true, repeat:5', ka))
sc.s("swish", T0 + .1, .5).s("madera", kj, 1.0).s("golpe", kj, .8).s("pop", km - .45, .6).s("sello", km + .05, .8).s("ding", ka - .1, .7, 990)
B.append(sc.beat("Este año lo dijo en un juicio contra Meta: *se arrepiente*.", shell(sc, 7, tag + vs + stand + micro + gavel + decl), deriva=False, golpes=False))

# ---------------------------------------------------------------- 8. este video se termina; tu feed, no
sc = Sc(); kt, kfe = sc.cue("termina"), sc.cue("Tu")
finc = G("finc", R(190, 610, 700, 600, 52, CARD, stroke=ACC, stroke_width=8, filter="url(#{id}-sh)") + txt(540, 980, "FIN", 340, TX, "Anton", ls=".02em")
         + R(250, 1060, 580, 28, 14, LINE) + f'<rect id="{{id}}-bar" x="250" y="1060" width="0" height="28" rx="14" fill="{ACC}"/>' + txt(540, 1150, "ESTE VIDEO: 100%", 32, SOFT, MONO, weight=700, ls=".08em"))
inc = G("inc", "".join(post(170, 1990 + k * 340, 740, 310, HUES[(k + 1) % 4]) for k in range(5)))
more = pill(540, 620, 520, 70, "POSTS QUE FALTAN: ∞", YEL, BG, 30, "more", 0, MONO)
sc.a(F("-finc", 'scale:.8, opacity:0, transformOrigin:"50% 50%"', 'scale:1, opacity:1, duration:.35, ease:"back.out(1.8)"', T0), F("-bar", "attr:{width:0}", f'attr:{{width:580}}, duration:{(kt + .2).js}-c.t0, ease:"none"', T0),
     pulse("-finc", kt + .2, 1, 1.04), F("-finc", "y:0", 'y:-1250, duration:1.5, ease:"power2.inOut"', kfe - .25), F("-inc", "y:0", 'y:-1250, duration:1.5, ease:"power2.inOut"', kfe - .25),
     F("-inc", "y:-1250", f'y:-1930, duration:{(T1 - .2).js}-{(kfe + 1.25).js}, ease:"none"', kfe + 1.25), pop("-more", kfe + .35, .3))
sc.s("pop", T0, .5).s("ding", kt + .2, .8).s("deslizar", kfe - .25, 1.0).s("whoosh_bajo", kfe - .25, .6).s("pop", kfe + .35, .6)
B.append(sc.beat("Este video se termina acá. *Tu {feed|fid}, no*.", shell(sc, 8, finc + inc + more), deriva=False, golpes=False))

# ---------------------------------------------------------------- 9. cinco minutos más (y vuelve al principio)
sc = Sc(); kcn = sc.cue("cinco")
chat = (txt(540, 720, "02:47", 190, TX, "Anton", tid="h1", ls="0") + txt(540, 720, "04:12", 190, ACC, "Anton", tid="h2", op=0, ls="0") + txt(540, 776, "DE LA MADRUGADA", 28, SOFT, MONO, weight=700, ls=".14em")
        + G("m1", R(120, 850, 540, 112, 44, CARD, stroke=LINE, stroke_width=4) + txt(164, 920, "¿seguís despierto?", 42, TX, "Space Grotesk", "start", weight=500), op=0)
        + G("m2", R(410, 990, 550, 112, 44, ACC) + txt(918, 1060, "5 minutos más", 46, "#fff", "Space Grotesk", "end", weight=700), op=0))
cta = G("cta", R(150, 1180, 780, 190, 52, YEL, filter="url(#{id}-sh)") + txt(540, 1268, "MANDÁSELO", 76, BG) + txt(540, 1328, "a quien dice eso todas las noches", 36, BG, "Space Grotesk", weight=700))
sc.a(F("-cta", 'scale:.7, opacity:0, transformOrigin:"50% 50%"', 'scale:1, opacity:1, duration:.35, ease:"back.out(2)"', T0 + .05), pulse("-cta", T0 + 1.2, 2, 1.04),
     F("-m1", "opacity:0, x:-60", 'opacity:1, x:0, duration:.3, ease:"power3.out"', T0 + .5), F("-m2", "opacity:0, x:60", 'opacity:1, x:0, duration:.3, ease:"power3.out"', kcn - .15),
     setv("-h1", "opacity:0", kcn + .75), setv("-h2", "opacity:1", kcn + .75), pulse("-h2", kcn + .75, 1, 1.12),
     F("-cam", "y:0", 'y:-1920, duration:.24, ease:"power3.in"', T1 - .26))
sc.s("notif", T0 + .05, .7).s("burbuja", T0 + .5, .6).s("burbuja", kcn - .15, .8, 300).s("tic", kcn + .75, .9, 900).s("deslizar", T1 - .3, 1.0)
B.append(sc.beat("Mandáselo a quien dice: cinco minutos más.", shell(sc, 9, chat + cta, last=True), deriva=False, golpes=False))

GUION = {"etiqueta": "HISTORIA", "fuente": "NPR · BBC · MLex (2026)", "acento": ACC, "tema": "neon", "fondo": "liso", "musica": "tech", "subtitulos": "clasico",
         "portada": True, "sin_cierre": True, "transiciones": ["zoom"] + ["scroll"] * 8, "musica_vol": 0.17, "sfx_vol": 0.5, "beats": B}

CAPTION = """Nunca llegás al final. Alguien lo diseñó así, y hoy pide perdón.

En 2006, las páginas se terminaban: llegabas abajo y había que tocar "siguiente". Aza Raskin, un diseñador de 22 años, pensó que ese clic sobraba e inventó el scroll infinito: lo que sigue se carga solo.

La idea era ahorrarte un paso. Pero al sacar el final, también sacó el momento natural para frenar. Las redes sociales lo adoptaron.

Años después hizo la cuenta: según su propia estimación, el scroll infinito le cuesta a la humanidad unas 200.000 vidas humanas por día, sumando el tiempo de todos.

En febrero de 2026 declaró como testigo en el juicio del estado de Nuevo México contra Meta y volvió a decir que se arrepiente.

Dato que no entró en el video: él mismo contó cómo lo dejó. Se escribió un programa que le agrega un poco de fricción al scroll.

Mandáselo a quien dice "cinco minutos más".

Fuentes: NPR (2026) · BBC Panorama (2018) · MLex y KOB (juicio de Nuevo México, febrero de 2026)
Video hecho con IA.

#scroll #redessociales #instagram #tecnologia #historiadelatecnologia #curiosidades #habitos"""

if __name__ == "__main__":
    voz = [x for x in sys.argv[1:] if x.endswith(".mp3")]
    out = [x for x in sys.argv[1:] if x.endswith(".json")]
    guardar(GUION, out[0] if out else os.path.join(HERE, "..", "scroll.json"), voz)
