# Reel "La puerta" (ceguera al cambio, Simons y Levin 1998). En el propio video cambian 4 cosas mientras dura la escena
# de "detrás de la puerta": aparece un perro, el saco del peatón pasa de mostaza a violeta, el árbol pasa a otoño y la
# bandera pasa de azul a roja. Termina rebobinando al primer cuadro (loop). Uso: python3 puerta.py <voz.mp3> [salida.json]
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plantilla"))
from ilu import R, C, E, P, L, G, guardar
from fig import *

ACC, INK, CREAM, MONO = "#FF5A1F", "#14213D", "#FFF8E7", "JetBrains Mono"
DEFS = (grad("sky", [(0, "#BDE4FF"), (.55, "#DFF2FF"), (1, "#F4FAFF")]) + rgrad("sun", "#FFE08A", .9)
        + '<linearGradient id="{id}-veil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EAF6FF" stop-opacity=".95"/>'
          '<stop offset=".66" stop-color="#EAF6FF" stop-opacity=".95"/><stop offset="1" stop-color="#EAF6FF" stop-opacity="0"/></linearGradient>')
VEIL = '<rect x="0" y="0" width="1080" height="500" fill="url(#{id}-veil)"/>'  # bruma arriba: los subtítulos siempre se leen
DUR = "c.t1-c.t0"
MAP = (R(34, -306, 118, 88, 6, CREAM, stroke="#B9B2A0", stroke_width=3) + P("M44 -250 Q70 -290 96 -262 T142 -276", stroke="#3B82F6", stroke_width=5)
       + L(74, -306, 74, -218, "#D9D2C0", 3) + L(112, -306, 112, -218, "#D9D2C0", 3) + C(118, -244, 8, "#EF4444"))


def people():
    t1 = Fig("t1", "clara", "#5A3A1A", "#2563EB", ropa="capucha", s=.85).hold(MAP)
    t2 = Fig("t2", "trigo", "#16161D", "#DC2626", ropa="rayas", s=.98, extra=("barba",), detalle="#FFFFFF").hold(MAP)
    pa = Fig("pa", "palida", "#C9CED6", "#B7791F", pelo="canas", ropa="cardigan", extra=("anteojos",), s=.82)
    pb = Fig("pb", "palida", "#C9CED6", "#7C3AED", pelo="canas", ropa="cardigan", extra=("anteojos",), s=.82)
    return t1, t2, pa, pb


def dog(x, y, op):
    b = "#B7743C"
    return G("dog", f'<g transform="translate({x} {y})">' + E(0, 4, 70, 12, "#000", opacity=.14)
             + P("M-58 -40 Q-84 -74 -66 -98", id="{id}-tail", stroke=b, stroke_width=14, stroke_linecap="round")
             + E(-6, -44, 60, 38, b) + R(-44, -30, 20, 34, 8, shade(b, -.15)) + R(18, -30, 20, 34, 8, shade(b, -.15)) + C(44, -92, 36, b)
             + P("M22 -116 Q10 -150 34 -128 Z", shade(b, -.3)) + P("M58 -122 Q74 -152 70 -112 Z", shade(b, -.3)) + E(66, -82, 20, 14, "#F3D9B8")
             + C(80, -86, 6, "#1B1B24") + C(48, -98, 5.5, "#1B1B24") + P("M60 -72 Q68 -66 76 -72", stroke="#1B1B24", stroke_width=3, stroke_linecap="round")
             + R(20, -66, 44, 10, 5, "#EF4444") + '</g>', op=op)


def world(tree_b=False, flag_b=False, dog_b=False, both=False):
    """Plano general del campus. `both` deja las dos variantes de cada cosa (para el rebobinado)."""
    o = lambda on: 1 if on else 0
    w = R(-200, -200, 1480, 1560, 0, "url(#{id}-sky)") + C(930, 610, 150, "url(#{id}-sun)") + C(930, 610, 50, "#FFD866")
    w += cloud(240, 590, 1.3, "#fff", "cl0") + cloud(800, 700, 1.0, "#fff", "cl1", .92)
    w += E(140, 1350, 560, 190, "#BFE3B4") + E(940, 1360, 600, 210, "#CDEBC2")
    # edificio con torre, reloj y bandera
    w += R(300, 800, 500, 540, 6, "#C8553D") + R(280, 782, 540, 36, 6, "#8E3B2A") + R(490, 640, 120, 160, 4, "#C8553D") + P("M474 642 L550 566 L626 642 Z", "#8E3B2A")
    w += C(550, 716, 38, CREAM, stroke="#8E3B2A", stroke_width=7) + L(550, 716, 550, 692, INK, 5) + L(550, 716, 566, 724, INK, 5)
    w += "".join(R(340 + k * 150, 868 + r * 160, 90, 112, 10, "#FFE9B8", stroke="#8E3B2A", stroke_width=6) + L(385 + k * 150, 868 + r * 160, 385 + k * 150, 980 + r * 160, "#8E3B2A", 5)
                 for k in range(3) for r in range(2) if not (k == 1 and r == 1))
    w += P("M500 1340 L500 1190 Q550 1140 600 1190 L600 1340 Z", "#6E2F22") + C(586, 1270, 6, "#F2C94C")
    w += L(550, 566, 550, 484, "#6B7280", 6)
    if both or not flag_b:
        w += P("M553 488 L640 496 L553 540 Z", "#2563EB", id="{id}-flA", opacity=o(not flag_b))
    if both or flag_b:
        w += P("M553 488 L640 496 L553 540 Z", "#DC2626", id="{id}-flB", opacity=o(flag_b))
    # árbol (verde / otoño), banco y farol
    if both or not tree_b:
        w += G("trA", tree(150, 1340, 1.9, "#3FA75A"), op=o(not tree_b))
    if both or tree_b:
        w += G("trB", tree(150, 1340, 1.9, "#E8842C"), op=o(tree_b))
    w += R(36, 1220, 250, 14, 6, "#8B5E34") + R(36, 1262, 250, 18, 6, "#8B5E34") + L(62, 1262, 62, 1336, "#5E3D20", 12) + L(260, 1262, 260, 1336, "#5E3D20", 12)
    w += L(968, 1340, 968, 850, "#374151", 12) + P("M968 856 Q968 820 1004 820", stroke="#374151", stroke_width=10) + C(1012, 836, 24, "#FFF3C4", stroke="#374151", stroke_width=6)
    # camino y pasto
    w += R(-200, 1336, 1480, 180, 0, "#EADBB9") + R(-200, 1500, 1480, 700, 0, "#8FCB7A") + R(-200, 1500, 1480, 14, 0, "#7DBB69")
    w += "".join(C(x, y, 9, c) + C(x, y, 3.5, "#FFE08A") for x, y, c in ((120, 1570, "#fff"), (300, 1640, "#FFB5C8"), (760, 1590, "#fff"), (940, 1660, "#FFB5C8"), (560, 1700, "#fff")))
    if both or dog_b:
        w += dog(880, 1432, o(dog_b))
    return w


def cast(t1, t2, pa, pb, who="1", card="a", both=False):
    s = ""
    if both or who == "1":
        s += t1.svg(400, 1430, op=1 if who == "1" else 0)
    if both or who == "2":
        s += t2.svg(400, 1430, op=1 if who == "2" else 0)
    if both or card == "a":
        s += pa.svg(690, 1430, flip=True, op=1 if card == "a" else 0)
    if both or card == "b":
        s += pb.svg(690, 1430, flip=True, op=1 if card == "b" else 0)
    return s


def door_group(x0, op=1):
    w1 = Fig("w1", "media", "#2B2118", "#F59E0B", ropa="overol", hat="#FACC15", s=.86)
    w2 = Fig("w2", "oscura", "#16161D", "#F59E0B", ropa="overol", hat="#FACC15", s=.86)
    return G("dg", f'<g transform="translate({x0} 0)">' + w1.svg(-16, 1444) + w2.svg(318, 1444) + door(0, 800, 300, 646, "dr") + '</g>', op=op), w1, w2


def amb(n=12):
    """Vida de fondo: nubes que se corren y bandera que flamea."""
    return (F("-cl0", "x:0", 'x:70, duration:9, ease:"none"', T0) + F("-cl1", "x:0", 'x:-50, duration:9, ease:"none"', T0)
            + "".join(F(s, 'skewY:0, transformOrigin:"0% 50%"', f'skewY:6, duration:.5, yoyo:true, repeat:{n * 2 + 1}, ease:"sine.inOut"', T0) for s in ("-flA", "-flB"))
            + F("-tail", 'rotation:-14, svgOrigin:"-58 -40"', 'rotation:16, svgOrigin:"-58 -40", duration:.18, yoyo:true, repeat:61, ease:"sine.inOut"', T0))


def pose(f, side="R", up=55, bend=65): return f.arm(T0, up, bend, side, .001)
def mainshot(inner, over=""): return scene(cam(inner) + VEIL + over, DEFS, bg="#BDE4FF")  # `over`: carteles fijos en pantalla (no se mueven con la cámara)


B = []
# ---------------------------------------------------------------- 1. gancho: lo cambian delante suyo
sc = Sc(); cm = Cam(1.5, 545, 1150); t1, t2, pa, pb = people()
kc, kn = sc.cue("cambian"), sc.cue("no")
ring = C(400, 1180, 150, "none", stroke=ACC, stroke_width=16, id="{id}-ring", opacity=0)
ok = pill(700, 925, 290, 60, "TODO NORMAL", "#14213D", "#fff", 26, "okp", 0, MONO)
sc.a(amb(), cm.drift(T0, DUR, .08), pose(t1), pose(t2), pose(pa, "R", 50, 40),
     t1.talk(T0 + .05, 1.0), pa.talk(T0 + 1.1, 3.2), pa.nod(T0 + .5, 1), pa.blink(T0 + 2.2), t1.blink(T0 + .7),
     pa._f("fR", 'rotation:-40, svgOrigin:"70 -322"', 'rotation:-62, svgOrigin:"70 -322", duration:.3, yoyo:true, repeat:9, ease:"sine.inOut"', T0 + 1.1),
     setv("-t1", "opacity:0", kc), setv("-t2", "opacity:1", kc), F("-ring", 'opacity:1, scale:.5, transformOrigin:"50% 50%"', 'opacity:0, scale:1.5, duration:.45, ease:"power2.out"', kc),
     t2._f("b", "y:0", 'y:-18, duration:.12, yoyo:true, repeat:1', kc), t2.nod(kc + .5, 2), t2.blink(kc + 1.2),
     pop("-okp", kn - .15, .3), F("-okp", "y:0", 'y:-8, duration:.5, yoyo:true, repeat:5, ease:"sine.inOut"', kn + .2))
sc.s("pop", kc, 1.0, 300).s("swish", kc - .05, .8).s("burbuja", kn - .15, .7)
B.append(sc.beat("Te cambian a la persona con la que estás hablando. Y *no te das cuenta*.",
                 mainshot(world() + t1.svg(400, 1430) + t2.svg(400, 1430, op=0) + pa.svg(690, 1430, flip=True) + ring + ok), deriva=False, golpes=False))

# ---------------------------------------------------------------- 2. Cornell, 1998: el del mapa frena a alguien
sc = Sc(); cm = Cam(1.0, 540, 1000); t1, t2, pa, pb = people()
ku, kf, kp = sc.cue("Universidad"), sc.cue("frena"), sc.cue("pide")
tag = pill(310, 556, 420, 62, "CORNELL · EE.UU. · 1998", INK, "#fff", 26, "tag", 0, MONO)
sc.a(amb(), cm.drift(T0, f"{(kf - .2).js}-c.t0", .03), cm.to(kf - .2, 1.3, 1.25, 545, 1120, "power2.inOut"), pop("-tag", T0 + .15, .3), F("-tag", "opacity:1, x:0", "opacity:0, x:-60, duration:.25", kf - .45),
     setv("-pa", "x:520", T0), pa.walk(kf - 2.3, 2.4, -520, 520), t1.wave(kf - .5, 3), t1.arm(kf + .55, 55, 65, d=.3), t1.talk(kf + .6, 1.6),
     pa.arm(kp, 50, 40, d=.3), pa.nod(kp + .2, 2), t1.blink(T0 + 1.0, kp + .4), pa.blink(kf + 1.0),
     pa.talk(kp + .6, 1.2))
for k in range(8):
    sc.s("tic", T0 + .15 + k * .3, .35, 700 + (k % 2) * 90)
sc.s("swish", T0 + .15, .5).s("pop", kf - .5, .6, 620).s("whoosh_bajo", kf - .2, .5)
B.append(sc.beat("Universidad de {Cornell|Cornel}, {1998|mil novecientos noventa y ocho}. Un hombre con un mapa frena a alguien y le pide indicaciones.",
                 mainshot(world() + cast(t1, t2, pa, pb, "1", "a"), tag), deriva=False, golpes=False))

# ---------------------------------------------------------------- 3. la puerta entra y tapa al del mapa
sc = Sc(); cm = Cam(1.25, 545, 1120); t1, t2, pa, pb = people(); dg, w1, w2 = door_group(-470)
kd, kpu = sc.cue("dos"), sc.cue("puerta")
sc.a(amb(), cm.drift(T0, DUR, .05), pose(t1), pose(pa, "R", 50, 40), pa.talk(T0, 2.2), t1.nod(T0 + .6, 2), t1.blink(T0 + 1.5),
     pa._f("fR", 'rotation:-40, svgOrigin:"70 -322"', 'rotation:-62, svgOrigin:"70 -322", duration:.3, yoyo:true, repeat:7, ease:"sine.inOut"', T0),
     pose(w1, "R", 80, 10), pose(w2, "L", 80, 10), pose(w1, "L", 70, 20), pose(w2, "R", 60, 30),
     F("-dg", "x:0", f'x:720, duration:{(T1 - .02).js}-{(kd - .35).js}, ease:"none"', kd - .35),
     w1.walk(kd - .35, 3.2, 0, arms=False), w2.walk(kd - .35, 3.2, 0, arms=False),
     pa.surprise(kpu - .2), pa.head(kpu - .2, -10))
sc.s("whoosh_bajo", kd - .35, .9)
for k in range(9):
    sc.s("madera", kd - .25 + k * .28, .35)
B.append(sc.beat("En medio de la charla, dos personas cruzan entre ellos cargando *una puerta*.",
                 mainshot(world() + cast(t1, t2, pa, pb, "1", "a") + dg), deriva=False, golpes=False))

# ---------------------------------------------------------------- 4. detrás de la puerta: otro hombre
sc = Sc(); cm = Cam(1.0, 540, 1000); t1, t2, _, _ = people()
kr, kal, kv = sc.cue("ropa"), sc.cue("altura"), sc.cue("voz")
back = (R(-200, -200, 1480, 2320, 0, "#F3EBDD") + R(226, 520, 628, 1040, 16, "#6B4226") + R(246, 540, 588, 1000, 10, "#8B5A34")
        + R(290, 590, 500, 300, 10, "#7A4D2B") + R(290, 940, 500, 540, 10, "#7A4D2B") + C(286, 1050, 15, "#F2C94C") + R(-200, 1500, 1480, 700, 0, "#E4D9C4"))
chk = lambda cy, s, pid: G(pid, R(336, cy - 38, 318, 76, 38, CREAM, filter="url(#{id}-sh2)") + C(378, cy, 22, "#16A34A") + P(f"M367 {cy} l8 9 l14 -17", stroke="#fff", stroke_width=6, stroke_linecap="round", stroke_linejoin="round")
                           + txt(412, cy + 12, s, 32, INK, anchor="start"), op=0)
wave = lambda x, y, amp, f, c: P("M" + " L".join(f"{x + k * 9} {y + round(math.sin(k * f) * amp * math.sin(k * .21 + .5))}" for k in range(19)), stroke=c, stroke_width=7, stroke_linecap="round", stroke_linejoin="round")
bub1 = bubble_tail(88, 690, 250, 130, "b1", "#fff", "left", wave(132, 756, 22, .9, "#2563EB"), 0, "#C9C3B3")
bub2 = bubble_tail(742, 600, 250, 130, "b2", "#fff", "right", wave(786, 666, 44, 1.9, "#DC2626"), 0, "#C9C3B3")
hl = (L(150, 938, 520, 938, "#2563EB", 6, stroke_dasharray="14 12", id="{id}-h1", opacity=0) + L(560, 862, 930, 862, "#DC2626", 6, stroke_dasharray="14 12", id="{id}-h2", opacity=0)
      + G("hd", L(540, 866, 540, 934, INK, 7) + P("M526 882 L540 866 L554 882", stroke=INK, stroke_width=7, stroke_linecap="round", stroke_linejoin="round")
          + P("M526 918 L540 934 L554 918", stroke=INK, stroke_width=7, stroke_linecap="round", stroke_linejoin="round"), op=0))
rings = C(238, 1130, 128, "none", stroke=ACC, stroke_width=12, id="{id}-r1", opacity=0) + C(822, 1094, 140, "none", stroke=ACC, stroke_width=12, id="{id}-r2", opacity=0)
body = back + t1.svg(238, 1440, flip=True) + t2.svg(822, 1440, flip=True) + rings + hl + bub1 + bub2 + chk(1250, "OTRA ROPA", "k0") + chk(1340, "OTRA ALTURA", "k1") + chk(1430, "OTRA VOZ", "k2")
sc.a(cm.drift(T0, DUR, .05), t1.walk(T0, .9, -170, 170), t2.walk(T0, 1.0, -250, 250), t1.blink(T0 + 1.6), t2.blink(T0 + 2.2),
     "".join(F(s, 'opacity:1, scale:.6, transformOrigin:"50% 50%"', 'opacity:.9, scale:1, duration:.3, ease:"back.out(2)"', kr - .15) + F(s, "opacity:.9", "opacity:0, duration:.3", kal - .2) for s in ("-r1", "-r2")),
     pop("-k0", kr - .1, .3), F("-h1", "opacity:0", "opacity:1, duration:.2", kal - .15), F("-h2", "opacity:0", "opacity:1, duration:.2", kal - .05), pop("-hd", kal + .1, .25), pop("-k1", kal - .1, .3),
     pop("-b1", kv - .25, .3), pop("-b2", kv - .05, .3), t1.talk(kv - .25, .8, False), t2.talk(kv - .05, 1.2, False), pop("-k2", kv, .3))
sc.s("whoosh", T0, .6).s("pop", kr - .1, .8, 440).s("pop", kal - .1, .8, 520).s("burbuja", kv - .25, .7).s("burbuja", kv - .05, .7, 300).s("pop", kv, .8, 620)
B.append(sc.beat("Detrás de la puerta, el del mapa se cambia por otro: otra ropa, otra altura, *otra voz*.", scene(cam(body), DEFS, bg="#F3EBDD"), deriva=False, golpes=False))

# ---------------------------------------------------------------- 5. la charla sigue (ya cambiaron las 4 cosas)
sc = Sc(); cm = Cam(1.22, 560, 1130); t1, t2, pa, pb = people(); dg, w1, w2 = door_group(770)
km = sc.cue("mitad")
man = lambda k, c: C(452 + k * 34, 618, 12, c) + R(441 + k * 34, 634, 22, 36, 10, c)
ppl = "".join(man(k, "#60A5FA") + (G(f"x{k}", man(k, "#6B7280"), op=0) if k >= 7 else "") for k in range(15))
stat = G("stat", R(410, 566, 560, 176, 26, INK, opacity=.94, filter="url(#{id}-sh2)") + ppl + txt(690, 714, "15 PEATONES · 8 NO LO NOTARON", 23, "#fff", MONO, weight=700, ls=".02em"), op=0)
sc.a(amb(), cm.drift(T0, f"{(km - .3).js}-c.t0", .02), cm.to(km - .3, .5, 1.0, 540, 1000), pose(t2), pose(pb, "R", 50, 40),
     F("-dg", "x:0", 'x:560, duration:1.0, ease:"none"', T0), w1.walk(T0, 1.0, 0, arms=False), w2.walk(T0, 1.0, 0, arms=False), pose(w1, "R", 80, 10), pose(w2, "L", 80, 10),
     pb.talk(T0 + .2, 2.2), t2.nod(T0 + .8, 2), t2.blink(T0 + 1.4), pb.blink(T0 + 2.4),
     pb._f("fR", 'rotation:-40, svgOrigin:"70 -322"', 'rotation:-62, svgOrigin:"70 -322", duration:.3, yoyo:true, repeat:7, ease:"sine.inOut"', T0 + .2),
     F("-stat", "opacity:0, y:40", 'opacity:1, y:0, duration:.35, ease:"power3.out"', km - .2),
     "".join(F(f"-x{k}", "opacity:0", "opacity:1, duration:.12", km + .35 + (k - 7) * .07) for k in range(7, 15)))
sc.s("whoosh_bajo", T0, .5).s("swish", km - .2, .6)
for k in range(8):
    sc.s("tic", km + .35 + k * .07, .5, 900 - k * 40)
B.append(sc.beat("La charla sigue como si nada. La mitad *no notó* el cambio.",
                 mainshot(world(True, True, True) + cast(t1, t2, pa, pb, "2", "b") + dg, stat), deriva=False, golpes=False))

# ---------------------------------------------------------------- 6. ceguera al cambio: no filma, guarda un resumen
sc = Sc(); cm = Cam(1.0, 540, 1000)
kcg, kfi, kre = sc.cue("ceguera"), sc.cue("filma"), sc.cue("resumen")


def frame(x):
    return (R(x, 0, 250, 190, 8, "#BDE4FF") + R(x, 130, 250, 60, 0, "#8FCB7A") + R(x + 86, 60, 78, 72, 4, "#C8553D") + C(x + 60, 110, 13, "#2563EB") + R(x + 49, 124, 22, 40, 9, "#2563EB")
            + C(x + 186, 112, 13, "#B7791F") + R(x + 175, 126, 22, 38, 9, "#B7791F") + C(x + 216, 38, 15, "#FFD866"))


strip = G("strip", '<g transform="rotate(-5 540 700)">' + R(-200, 572, 1500, 256, 0, "#1B1B24")
          + "".join(R(-176 + k * 62, 584, 30, 20, 5, "#F3EBDD") + R(-176 + k * 62, 796, 30, 20, 5, "#F3EBDD") for k in range(24))
          + f'<g id="{{id}}-fr" transform="translate(0 605)">' + "".join(frame(-190 + k * 272) for k in range(6)) + '</g></g>')
ex = G("ex", L(380, 560, 700, 840, "#DC2626", 46) + L(700, 560, 380, 840, "#DC2626", 46), op=0)
rec = G("rec", C(150, 560, 16, "#DC2626") + txt(180, 574, "REC", 40, "#DC2626", anchor="start"))
note = G("note", R(170, 930, 740, 540, 22, "#fff", filter="url(#{id}-sh)") + R(170, 930, 740, 84, 22, "#FDE68A") + R(170, 980, 740, 34, 0, "#FDE68A")
         + "".join(C(230 + k * 80, 930, 13, "#F3EBDD", stroke="#9CA3AF", stroke_width=5) for k in range(9))
         + txt(210, 996, "RESUMEN", 40, INK, anchor="start")
         + "".join(G(f"n{k}", C(232, 1090 + k * 96, 11, ACC) + txt(264, 1106 + k * 96, s, 54, INK, "Lora", "start", weight=600, extra=' font-style="italic"'), op=0) for k, s in enumerate(("un hombre", "con un mapa", "pide ayuda")))
         + "".join(G(f"m{k}", txt(880, 1106 + k * 96, s, 40, "#6B7280", MONO, "end", weight=700) + L(686, 1094 + k * 96, 886, 1094 + k * 96, "#DC2626", 6), op=0) for k, s in enumerate(("¿ropa?", "¿altura?", "¿voz?"))), op=0)
body = R(-200, -200, 1480, 2320, 0, "#F3EBDD") + strip + rec + ex + note
sc.a(cm.drift(T0, DUR, .04), F("-fr", "x:0", 'x:-272, duration:1.1, repeat:5, ease:"none"', T0), F("-rec", "opacity:1", "opacity:.2, duration:.4, yoyo:true, repeat:15", T0),
     slam("-ex", kfi - .25, .2, 2.2, 0), F("-strip", "opacity:1", "opacity:.45, duration:.3", kfi), F("-rec", "opacity:1", "opacity:0, duration:.1", kfi - .2), cm.shake(kfi - .05, 3, 10),
     F("-note", "opacity:0, y:120, rotation:3", 'opacity:1, y:0, rotation:0, duration:.45, ease:"back.out(1.5)"', kfi + .3),
     "".join(F(f"-n{k}", "opacity:0, x:-30", 'opacity:1, x:0, duration:.25, ease:"power2.out"', kre - .3 + k * .22) for k in range(3)),
     "".join(pop(f"-m{k}", kre + .45 + k * .14, .25) for k in range(3)))
sc.s("deslizar", T0, .5).s("sello", kfi - .05, 1.0).s("whoosh_baja", kfi + .3, .5).s("tecla", kre - .3, .8).s("tecla", kre - .08, .8).s("tecla", kre + .14, .8).s("pop", kre + .45, .5, 700)
B.append(sc.beat("Se llama *ceguera al cambio*: tu cerebro no filma, guarda un resumen.", scene(cam(body), DEFS, bg="#F3EBDD"), deriva=False, golpes=False))

# ---------------------------------------------------------------- 7. en este video cambiaron cuatro cosas
sc = Sc(); cm = Cam(1.0, 540, 1000); t1, t2, pa, pb = people()
kq = sc.cue("cuatro")
qm = "".join(G(f"q{k}", C(228 + k * 208, 640, 82, ACC, filter="url(#{id}-sh2)") + C(228 + k * 208, 640, 82, "none", stroke="#fff", stroke_width=8) + txt(228 + k * 208, 688, "?", 130, "#fff"), op=0) for k in range(4))
sc.a(amb(), cm.drift(T0, DUR, .07), pose(t2), pose(pb, "R", 50, 40), pb.talk(T0, 4), t2.nod(T0 + 1, 2), t2.blink(T0 + .6, T0 + 2.8), pb.blink(T0 + 1.7),
     pb._f("fR", 'rotation:-40, svgOrigin:"70 -322"', 'rotation:-62, svgOrigin:"70 -322", duration:.3, yoyo:true, repeat:13, ease:"sine.inOut"', T0),
     "".join(pop(f"-q{k}", kq - .3 + k * .13, .3, .3) + F(f"-q{k}", "y:0", 'y:-14, duration:.45, yoyo:true, repeat:7, ease:"sine.inOut"', kq + .1 + k * .13) for k in range(4)))
sc.s("riser", kq - 1.3, .5)
for k in range(4):
    sc.s("pop", kq - .3 + k * .13, .9, 380 + k * 90)
B.append(sc.beat("¿No me creés? Mientras te contaba esto, en este video cambiaron *cuatro cosas*.",
                 mainshot(world(True, True, True) + cast(t1, t2, pa, pb, "2", "b"), qm), deriva=False, golpes=False))

# ---------------------------------------------------------------- 8. rebobinar hasta el primer cuadro (loop)
sc = Sc(); cm = Cam(1.07, 540, 1000); t1, t2, pa, pb = people(); dg, w1, w2 = door_group(1190)
km = sc.cue("mandáselo")
lines = "".join(R(-200, y, 1480, 5, 0, "#fff", opacity=.22) for y in range(40, 1920, 46))
vhs = G("vhs", lines + R(100, 760, 420, 96, 18, INK, opacity=.92) + P("M134 808 L172 782 L172 834 Z", "#fff") + P("M176 808 L214 782 L214 834 Z", "#fff") + txt(236, 824, "REBOBINAR", 40, "#fff", MONO, "start", weight=700), op=0)
cta = G("cta", R(150, 548, 780, 160, 44, ACC, filter="url(#{id}-sh)") + txt(540, 620, "MANDÁSELO A ALGUIEN", 54, "#fff") + txt(540, 676, "a ver cuántas encuentra", 36, "#fff", "Space Grotesk", weight=700), op=0)
RW = T0 + .75   # arranca el rebobinado
sc.a(amb(), pose(t1), pose(t2), pose(pa, "R", 50, 40), pose(pb, "R", 50, 40), pb.talk(T0, .7), pa.talk(RW + 1.2, 2.5), t1.nod(RW + 1.4, 2),
     F("-vhs", "opacity:0", "opacity:1, duration:.08", RW), F("-vhs", "opacity:1", "opacity:0, duration:.15", RW + .95), cm.shake(RW, 9, 6),
     F("-dg", "x:0", 'x:-1700, duration:.9, ease:"none"', RW), w1.walk(RW, .9, 0, arms=False, step=.09), w2.walk(RW, .9, 0, arms=False, step=.09),
     setv("-dog", "opacity:0", RW + .18), setv("-pb", "opacity:0", RW + .3), setv("-pa", "opacity:1", RW + .3),
     setv("-t2", "opacity:0", RW + .46), setv("-t1", "opacity:1", RW + .46),
     setv("-trB", "opacity:0", RW + .62), setv("-trA", "opacity:1", RW + .62), setv("-flB", "opacity:0", RW + .4), setv("-flA", "opacity:1", RW + .4),
     cm.to(RW + .95, f"{(T1 - .05).js}-{(RW + .95).js}", 1.5, 545, 1150, "power2.inOut"),
     pop("-cta", km - .2, .35, .5), F("-cta", "opacity:1", "opacity:0, duration:.25", T1 - .4))
sc.s("rebobinar", RW, 1.0).s("whoosh_bajo", RW, .7).s("ding", km - .2, .8)
B.append(sc.beat("Miralo de nuevo. Y mandáselo a alguien, a ver cuántas encuentra.",
                 mainshot(world(True, True, True, both=True) + cast(t1, t2, pa, pb, "2", "b", both=True) + dg, vhs + cta), deriva=False, golpes=False))

GUION = {"etiqueta": "TU CEREBRO", "fuente": "Simons y Levin (1998)", "acento": ACC, "tema": "claro", "fondo": "liso", "musica": "retro", "subtitulos": "karaoke",
         "portada": True, "sin_cierre": True, "transiciones": ["zoom", "corte", "continuo", "whip", "whip", "zoom", "flash", "continuo"],
         "musica_vol": 0.16, "sfx_vol": 0.5, "beats": B}

CAPTION = """Te cambian a la persona con la que estás hablando. Y no te das cuenta.

Universidad de Cornell, 1998. Los psicólogos Daniel Simons y Daniel Levin mandaron a un hombre con un mapa a pedirle indicaciones a la gente que pasaba. En medio de la charla, dos personas cruzaban entre ellos cargando una puerta, y detrás de la puerta el del mapa se cambiaba por otro: otra ropa, otra altura, otra voz.

De 15 peatones, solo 7 notaron el cambio.

Se llama ceguera al cambio: no guardamos la escena completa, guardamos un resumen ("un hombre con un mapa") y completamos el resto.

Dato que no entró en el video: lo repitieron con los dos hombres vestidos de obreros y fue peor: lo notaron 4 de 12.

En este video cambiaron 4 cosas (sin contar al hombre del mapa). ¿Cuántas encontraste? Comentá el número.

Mandáselo a alguien, a ver cuántas ve.

Fuente: Simons y Levin, "Failure to detect changes to people during a real-world interaction", Psychonomic Bulletin & Review (1998) · APA Monitor (2006)
Video hecho con IA.

#cerebro #psicologia #atencion #experimento #curiosidades #neurociencia #ilusion"""

RESPUESTAS = "Respuestas (para un comentario fijado): 1) aparece un perro · 2) el saco del señor pasa de mostaza a violeta · 3) el árbol pasa de verde a otoño · 4) la bandera pasa de azul a roja."

if __name__ == "__main__":
    voz = [x for x in sys.argv[1:] if x.endswith(".mp3")]
    out = [x for x in sys.argv[1:] if x.endswith(".json")]
    guardar(GUION, out[0] if out else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "puerta.json"), voz)
