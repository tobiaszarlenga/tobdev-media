# Reel "Tu celular no te escuchó" (mito del celular que escucha). Uso: python3 escucha.py <voz.mp3> [salida.json]
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plantilla"))
from ilu import R, C, E, P, L, G, guardar, arrow, waves
from fig import *

ACC, CYAN, RED, CREAM, INK = "#FFD60A", "#22D3EE", "#FF4D4D", "#F4F0E6", "#0B1026"
DEFS = grad("bg", [(0, "#090D22"), (.55, "#141A44"), (1, "#1C1646")]) + rgrad("gl", "#4C5BFF", .34)
MONO = "JetBrains Mono"
DUR = "c.t1-c.t0"


def bg(gx=540, gy=980, floor=1300):
    return (R(-200, -200, 1480, 2320, 0, "url(#{id}-bg)") + C(gx, gy, 780, "url(#{id}-gl)") + bokeh()
            + ((R(-200, floor, 1480, 1000, 0, "#0C112C") + L(-200, floor, 1280, floor, "#2B3470", 4)) if floor else ""))


def stamp(cx, cy, w, h, s, color, sid, rot=-7, size=110):
    return (f'<g id="{{id}}-{sid}" opacity="0"><g transform="rotate({rot} {cx} {cy})">'
            + R(cx - w / 2, cy - h / 2, w, h, 28, INK, opacity=.92) + R(cx - w / 2, cy - h / 2, w, h, 28, "none", stroke=color, stroke_width=14)
            + txt(cx, cy + size * .36, s, size, color) + '</g></g>')


def ad(x, y, w, h, gid="ad"):
    """Publicidad de zapatillas (marca inventada)."""
    cx = x + w / 2
    return G(gid, R(x, y, w, h, 24, CREAM) + R(x, y, w, 66, 24, RED) + R(x, y + 36, w, 30, 0, RED) + txt(cx, y + 48, "OFERTA", 38, "#fff")
             + sneaker(cx, y + h * .5, w / 300, "#2563EB") + txt(cx, y + h * .78, "-30%", 52, INK)
             + R(cx - w * .36, y + h * .84, w * .72, 46, 23, INK) + txt(cx, y + h * .84 + 32, "COMPRAR", 24, "#fff", "Space Grotesk", weight=700), op=0)


HANDPHONE = R(46, -306, 48, 86, 10, "#0B0F1A", stroke="#39425A", stroke_width=3) + R(51, -300, 38, 70, 6, "#9CC7FF")
VOS = dict(skin="clara", hair="#5A3A1A", top="#F97316", ropa="remera", manga="corta")
AMI = dict(skin="trigo", hair="#16161D", top="#2563EB", pelo="rulos", ropa="capucha")
B = []

# ---------------------------------------------------------------- 1. gancho
sc = Sc(); cm = Cam(1.2, 350, 930); v, a = Fig("vos", **VOS), Fig("ami", **AMI)
kz, ka, kn = sc.cue("zapatillas"), sc.cue("aparece"), sc.cue("no")
eq = "".join(R(524 + k * 26, 1090, 14, 64, 7, CYAN, id=f"{{id}}-eq{k}") for k in range(4))
idle = G("idle", txt(540, 950, "22:47", 70, "#C9D1FF", "Space Grotesk", weight=700) + mic(478, 1122, .55, "#C9D1FF") + eq
         + txt(540, 1250, "¿te escucha?", 34, "#7C8BFF", "Space Grotesk", weight=700))
ph = G("phw", phone2(360, 800, 360, 700, "ph", inner=idle + ad(388, 930, 304, 430), screen="#131A3F"))
bub = bubble_tail(150, 516, 350, 200, "bub", CREAM, "left", inner=sneaker(325, 622, .98, RED))
body = bg(540, 1050, 1440) + C(540, 1560, 320, "url(#{id}-gl)") + v.svg(196, 1440) + a.svg(884, 1440, flip=True) + ph + bub + stamp(540, 1170, 680, 250, "MITO", RED, "st", -9, 176)
sc.a(bokeh_anim(), cm.drift(T0, f"{(ka - .3).js}-c.t0", .07), cm.to(ka - .3, .32, 1.26, 540, 1130), cm.drift(ka + .02, f"{(kn - .22).js}-{(ka + .02).js}", .05),
     cm.to(kn - .22, .22, 1.0, 540, 1000, "power2.in"),
     v.talk(T0 + .05, 1.3), v.arm(T0 + .1, 60, 75), a.idle(T0, 6), v.blink(T0 + 1.9), a.blink(T0 + .9, T0 + 2.6),
     F("-bub", 'scale:.5, transformOrigin:"30% 100%"', 'scale:1, duration:.4, ease:"back.out(2.4)"', T0), pulse("-bub", kz - .1, 1, 1.08),
     F("-bub", "y:0", 'y:-10, duration:.9, yoyo:true, repeat:7, ease:"sine.inOut"', kz + .3), a.nod(kz + .35),
     "".join(F(f"-eq{k}", 'scaleY:.25, transformOrigin:"50% 100%"', f'scaleY:1, duration:{.17 + k * .04}, yoyo:true, repeat:41, ease:"sine.inOut"', T0 + k * .05) for k in range(4)),
     shake("-phw", ka - .12, 7, 9), hide("-idle", ka - .05, .12), pop("-ad", ka, .3, .6), hide("-bub", ka - .2, .2),
     v.rest(ka + .1), v.surprise(ka + .2), a.surprise(ka + .3), v.head(ka + .2, 14), a.head(ka + .3, 14),
     slam("-st", kn - .04), cm.shake(kn + .18, 5, 14), v.calm(kn + .5), a.calm(kn + .5))
sc.s("whoosh_bajo", T0, .6).s("burbuja", T0 + .05).s("whoosh", ka - .32, .7).s("zumbido", ka - .14, .8).s("notif", ka, .9).s("whoosh_baja", kn - .25, .5).s("sello", kn + .16, 1.0).s("caida", kn + .16, .6)
B.append(sc.beat("Nombrás unas *zapatillas*, y al rato te aparece la publicidad. Tu celular *no te escuchó*.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 2. la empresa que lo vendía
sc = Sc(); cm = Cam(1.14, 540, 880); ven = Fig("ven", "media", "#3A2A1A", "#1F2937", ropa="traje", s=.95)
buy = [Fig(f"by{k}", sk, hr, tp, pelo=pl, ropa=rp, s=.56) for k, (sk, hr, tp, pl, rp) in enumerate(
    (("clara", "#7A4B2A", "#0EA5E9", "largo", "lisa"), ("oscura", "#16161D", "#A855F7", "corto", "traje"), ("trigo", "#3A2A1A", "#10B981", "colita", "rayas")))]
ke, km, kan = sc.cue("escucha"), sc.cue("micrófono"), sc.cue("anunciantes")
slide = (f'<clipPath id="{{id}}-slc"><rect x="110" y="560" width="860" height="560" rx="28"/></clipPath>'
         + R(110, 560, 860, 560, 28, CREAM, filter="url(#{id}-sh)") + '<g clip-path="url(#{id}-slc)">' + R(110, 560, 860, 84, 0, INK)
         + txt(150, 614, "SERVICIO PARA ANUNCIANTES", 30, ACC, MONO, "start", weight=700, ls=".06em")
         + C(300, 880, 112, "#E4DECF") + "".join(C(300, 880, 150, "none", stroke=RED, stroke_width=9, id=f"{{id}}-w{k}", opacity=0) for k in range(3)) + '</g>'
         + pill(880, 602, 130, 46, "2023", ACC, INK, 28) + mic(300, 886, 1.3, INK, "mi")
         + txt(690, 840, "ESCUCHA", 96, INK, tid="t1", op=0) + txt(690, 942, "ACTIVA", 96, RED, tid="t2", op=0)
         + txt(690, 1000, "“Active Listening”", 34, "#5B6170", "Space Grotesk", weight=700)
         + "".join(pill(254 + k * 286, 1064, 258, 60, s, INK, CREAM, 26, f"ch{k}", 0, MONO) for k, s in enumerate(("CELULARES", "TELES", "PARLANTES"))))
bx = ((150, 1620), (330, 1670), (510, 1620))
aud = "".join(buy[k].svg(x, y) + pill(x, y - 395, 92, 76, "$", ACC, INK, 50, f"d{k}", 0) for k, (x, y) in enumerate(bx))
body = bg(540, 860, 0) + G("sl", slide) + aud + ven.svg(890, 1700, flip=True)
sc.a(bokeh_anim(), cm.drift(T0, f"{(kan - .35).js}-c.t0", .05), cm.to(kan - .35, .4, 1.0, 540, 1000),
     F("-sl", "y:70, opacity:0", 'y:0, opacity:1, duration:.4, ease:"power3.out"', T0), ven.point(T0 + .25, 140), ven.talk(T0 + .2, 2.4), ven.blink(T0 + 1.5),
     slam("-t1", ke - .1, .2, 2.0, 0), slam("-t2", ke + .22, .2, 2.0, 0), shake("-sl", ke + .4, 3, 8),
     pulse("-mi", km - .05, 3, 1.12),
     "".join(F(f"-w{k}", 'opacity:.9, scale:.7, transformOrigin:"50% 50%"', 'opacity:0, scale:1.7, duration:.9, repeat:3, ease:"power1.out"', km - .05 + k * .3) for k in range(3)),
     "".join(pop(f"-ch{k}", km + .15 + k * .16, .25) for k in range(3)),
     "".join(pop(f"-d{k}", kan - .05 + k * .14, .3) + F(f"-d{k}", "y:0", 'y:-16, duration:.5, yoyo:true, repeat:5, ease:"sine.inOut"', kan + .35 + k * .14)
             + buy[k].arms_up(kan + k * .14) + buy[k].jump(kan + .05 + k * .14, 34, 2) + buy[k].blink(T0 + .8 + k * .5) for k in range(3)),
     ven.rest(kan), ven.nod(kan + .2, 2))
sc.s("whoosh", T0, .6).s("golpe", ke + .08, .8).s("golpe", ke + .4, .9).s("pop", km + .15, .6).s("pop", km + .31, .6).s("pop", km + .47, .6).s("whoosh_baja", kan - .35, .5)
sc.s("moneda", kan - .05, .8).s("moneda", kan + .09, .7).s("moneda", kan + .23, .7)
B.append(sc.beat("Una empresa vendía justo eso: *escucha activa*. Tu micrófono, para los anunciantes.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 3. la investigación
sc = Sc(); cm = Cam(1.0, 540, 1000); inv = Fig("inv", "palida", "#C9CED6", "#0F766E", pelo="canas", ropa="cardigan", extra=("anteojos",), s=.95)
ki, kno = sc.cue("investigó"), sc.cue("No")
wv = "M170 920 " + " ".join(f"L{170 + k * 10} {920 + round(math.sin(k * .55) * 104 * math.sin(k * .09 + .4) + math.sin(k * 1.7) * 30)}" for k in range(1, 75))
mon = (R(130, 690, 820, 460, 30, "#060A1A", stroke="#2B3470", stroke_width=6, filter="url(#{id}-sh)")
       + "".join(L(130 + k * 82, 700, 130 + k * 82, 1140, "#141B42", 2) for k in range(1, 10)) + "".join(L(140, 690 + k * 92, 940, 690 + k * 92, "#141B42", 2) for k in range(1, 5))
       + L(170, 920, 910, 920, RED, 9, id="{id}-flat", opacity=0) + P(wv, id="{id}-wv", stroke=CYAN, stroke_width=9, stroke_linejoin="round", stroke_linecap="round")
       + txt(164, 748, "MICRÓFONO · SEÑAL DE AUDIO", 26, "#7C8BFF", MONO, "start", weight=700, ls=".08em") + C(904, 740, 11, RED, id="{id}-rec"))
zero = G("zero", R(140, 1196, 620, 150, 36, RED, filter="url(#{id}-sh2)") + txt(450, 1300, "AUDIO: 0", 104, "#fff"), op=0)
body = (bg(540, 900, 0) + pill(540, 590, 800, 64, "COMISIÓN FEDERAL DE COMERCIO · EE.UU. · 2026", ACC, INK, 25, "tag", 0, MONO) + mon
        + magnifier(250, 920, 1.5, "lupa", op=0) + zero + inv.svg(884, 1720, flip=True))
sc.a(bokeh_anim(), cm.drift(T0, f"{(kno - .2).js}-c.t0", .06), cm.to(kno - .2, .22, 1.14, 540, 1010, "power2.out"),
     pop("-tag", T0 + .05, .3), F("-rec", "opacity:1", "opacity:.15, duration:.35, yoyo:true, repeat:21", T0),
     F("-lupa", "x:-330, y:40, opacity:0", "x:-330, y:40, opacity:1, duration:.2", T0 + .1),
     F("-lupa", "x:-330, y:40", 'x:120, y:-30, duration:1.1, ease:"sine.inOut"', ki - .5), F("-lupa", "x:120, y:-30", 'x:420, y:60, duration:.9, ease:"sine.inOut"', ki + .6),
     inv.point(T0 + .3, 122), inv.look(T0 + .3, -4, -2), inv.blink(T0 + 1.2),
     F("-wv", 'scaleY:1, svgOrigin:"540 920"', 'scaleY:0, svgOrigin:"540 920", duration:.5, ease:"elastic.out(1, .45)"', kno - .08),
     F("-flat", "opacity:0", "opacity:1, duration:.15", kno + .1), F("-lupa", "opacity:1", "opacity:0, duration:.2", kno - .1),
     slam("-zero", kno + .3, .2, 2.2, -6), cm.shake(kno + .5, 5, 12), inv.rest(kno), inv.no(kno + .1, 2))
sc.s("swish", T0 + .05, .5).s("deslizar", ki - .5, .7).s("deslizar", ki + .6, .6).s("error", kno - .08, .8).s("sello", kno + .5, 1.0)
B.append(sc.beat("Este año, Estados Unidos la investigó. *No escuchaba nada*.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 4. lo que había adentro + multa
sc = Sc(); cm = Cam(1.12, 540, 900); kr, kmu, kme = sc.cue("Revendía"), sc.cue("Multa"), sc.cue("mentir")
rows = "".join(R(326, 668 + k * 50, 28, 28, 7, "#22C55E") + txt(370, 692 + k * 50, m, 27, "#1F2937", MONO, "start", weight=500, ls="0")
               for k, m in enumerate(("ana.p***@correo.com", "jl_***@correo.com", "mari***@correo.com", "tomi***@correo.com")))
sheet = G("sheet", R(286, 560, 508, 320, 22, CREAM, filter="url(#{id}-sh)") + R(286, 560, 508, 76, 22, "#16A34A") + R(286, 606, 508, 30, 0, "#16A34A")
          + txt(318, 612, "lista_correos.csv", 32, "#fff", MONO, "start", weight=700, ls="0") + rows, op=0)
box = (R(290, 1010, 500, 320, 16, "#A9743F", filter="url(#{id}-sh)") + R(290, 1010, 500, 60, 16, "#8B5E34") + R(330, 1116, 420, 130, 14, CREAM)
       + txt(540, 1172, "ESCUCHA", 46, INK) + txt(540, 1222, "ACTIVA™", 46, RED))
flaps = (P("M290 1014 L540 1014 L540 966 L306 966 Z", "#8B5E34", id="{id}-fl", stroke="#6E4A28", stroke_width=5)
         + P("M790 1014 L540 1014 L540 966 L774 966 Z", "#8B5E34", id="{id}-fr", stroke="#6E4A28", stroke_width=5))
envs = "".join(envelope(540, 990, .95, f"e{k}") for k in range(5))
ticket = G("tk", '<g transform="rotate(-5 540 1180)">' + R(116, 1000, 848, 370, 30, ACC, filter="url(#{id}-sh)")
           + "".join(C(116, 1046 + k * 56, 17, "#0C112C") + C(964, 1046 + k * 56, 17, "#0C112C") for k in range(6))
           + txt(540, 1086, "MULTA", 56, INK, MONO, weight=700, ls=".3em") + txt(540, 1220, "US$ 930.000", 100, INK)
           + G("why", R(240, 1264, 600, 70, 35, INK) + txt(540, 1311, "POR ENGAÑAR A SUS CLIENTES", 31, ACC, MONO, weight=700, ls=".03em"), op=0) + '</g>', op=0)
tgt = ((-370, -230, -14), (-330, -420, 10), (372, -250, 12), (334, -430, -9), (20, -330, 4))
body = bg(540, 1000, 1330) + box + envs + sheet + flaps + ticket
sc.a(bokeh_anim(), cm.drift(T0, f"{(kmu - .25).js}-c.t0", .05), cm.to(kmu - .25, .25, 1.0, 540, 1000, "power2.in"),
     F("-fl", 'rotation:0, svgOrigin:"290 1014"', 'rotation:-128, svgOrigin:"290 1014", duration:.4, ease:"back.out(1.7)"', kr - .15),
     F("-fr", 'rotation:0, svgOrigin:"790 1014"', 'rotation:128, svgOrigin:"790 1014", duration:.4, ease:"back.out(1.7)"', kr - .1),
     "".join(F(f"-e{k}", 'opacity:0, x:0, y:0, scale:.3, rotation:0, transformOrigin:"50% 50%"', f'opacity:1, x:{dx}, y:{dy}, scale:1, rotation:{r}, duration:.65, ease:"power3.out"', kr + .05 + k * .09)
             + F(f"-e{k}", f"y:{dy}", f'y:{dy - 14}, duration:.8, yoyo:true, repeat:7, ease:"sine.inOut"', kr + .75 + k * .09) for k, (dx, dy, r) in enumerate(tgt)),
     F("-sheet", "opacity:0, y:300, scale:.6", 'opacity:1, y:0, scale:1, duration:.5, ease:"back.out(1.4)"', kr + .3), F("-sheet", "opacity:1", "opacity:.4, duration:.25", kmu - .1),
     slam("-tk", kmu - .06, .22, 2.3, 10), cm.shake(kmu + .16, 5, 14), pop("-why", kme - .2, .3))
sc.s("madera", kr - .15, .9).s("swish", kr + .05, .6).s("swish", kr + .25, .5).s("swish", kr + .4, .5).s("whoosh_baja", kmu - .28, .5).s("sello", kmu + .14, 1.0).s("caida", kmu + .14, .7).s("pop", kme - .2, .7)
B.append(sc.beat("Revendía listas de correos. Multa: *casi un millón* de dólares, por mentir.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 5. el estudio de 2018
sc = Sc(); cm = Cam(1.0, 540, 1000); k18, k17, kni = sc.cue("2018"), sc.cue("17.000"), sc.cue("ninguna")
COLS = ("#EF4444", "#3B82F6", "#22C55E", "#F59E0B", "#A855F7", "#EC4899", "#14B8A6", "#F97316")


def app(k, x, y):
    c = COLS[(k * 5 + k // 6) % len(COLS)]
    gl = [C(x + 55, y + 55, 24, "#fff"), R(x + 30, y + 32, 50, 46, 10, "#fff"), P(f"M{x + 32} {y + 80} L{x + 55} {y + 30} L{x + 78} {y + 80} Z", "#fff"),
          L(x + 32, y + 38, x + 78, y + 38, "#fff", 11) + L(x + 32, y + 56, x + 66, y + 56, "#fff", 11) + L(x + 32, y + 74, x + 74, y + 74, "#fff", 11)][k % 4]
    ok = G(f"ok{k}", C(x + 98, y + 12, 24, INK) + C(x + 98, y + 12, 18, "#22C55E") + P(f"M{x + 88} {y + 12} l7 8 l12 -14", stroke=INK, stroke_width=6, stroke_linecap="round", stroke_linejoin="round"), op=0)
    return G(f"ap{k}", R(x, y, 110, 110, 28, c) + gl, op=0) + ok


grid = "".join(app(r * 6 + c, 132 + c * 138, 660 + r * 138) for r in range(4) for c in range(6))
scan = G("scan", R(100, 632, 880, 70, 0, CYAN, opacity=.16) + R(100, 696, 880, 10, 5, CYAN), op=0)
zero = G("zero", R(140, 730, 800, 450, 44, INK, opacity=.96) + R(140, 730, 800, 450, 44, "none", stroke=ACC, stroke_width=9) + txt(540, 1010, "0", 310, ACC)
         + txt(540, 1116, "MANDARON AUDIO A ESCONDIDAS", 36, "#fff", MONO, weight=700, ls=".02em"), op=0)
body = (bg(540, 900, 0) + pill(540, 590, 640, 62, "NORTHEASTERN UNIVERSITY · 2018", ACC, INK, 26, "tag", 0, MONO) + grid + scan
        + txt(540, 1352, "0", 116, "#fff", tid="cnt") + txt(540, 1410, "APPS ANALIZADAS", 30, "#9AA6FF", MONO, weight=700, ls=".16em") + zero)
sc.a(bokeh_anim(), cm.drift(T0, f"{(kni - .2).js}-c.t0", .05), cm.to(kni - .2, .25, 1.1, 540, 980, "power2.out"), pop("-tag", k18 - .15, .3),
     "".join(pop(f"-ap{k}", T0 + .05 + (k % 6 + k // 6) * .035, .25, .5) for k in range(24)),
     F("-scan", "opacity:0, y:0", "opacity:1, y:0, duration:.15", k17 - .35), F("-scan", "y:0", 'y:520, duration:1.5, ease:"sine.inOut"', k17 - .3), F("-scan", "opacity:1", "opacity:0, duration:.2", k17 + 1.2),
     "".join(pop(f"-ok{k}", k17 - .3 + .2 + (k // 6) * .36 + (k % 6) * .03, .2, .3) for k in range(24)),
     f'const o5={{v:0}}, e5=document.querySelector(id+"-cnt"); F(o5, {{v:0}}, {{v:17260, duration:1.7, ease:"power2.out", onUpdate:()=>{{ e5.textContent=Math.round(o5.v).toLocaleString("es-AR"); }}}}, {(k17 - .4).js});',
     pop("-zero", kni - .12, .35, .5), cm.shake(kni + .2, 3, 8))
sc.s("pop", T0 + .05, .5).s("swish", k18 - .15, .5).s("riser", k17 - .5, .5)
for k in range(8):
    sc.s("tic", k17 - .1 + k * .17, .4, 1500 + k * 120)
sc.s("ding", kni - .12, .9).s("golpe", kni - .1, .8)
B.append(sc.beat("Y en {2018|dos mil dieciocho}, investigadores probaron {17.000|diecisiete mil} {apps|aps}: *ninguna* mandó audio a escondidas.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 6. no les hace falta
sc = Sc(); cm = Cam(1.0, 540, 1000); kc, kno = sc.cue("cómo"), sc.cue("No")


def eye(cx, k):
    return (G(f"ey{k}", E(cx, 1010, 86, 104, "#fff") + G(f"pu{k}", C(cx, 1016, 46, "#1D4ED8") + C(cx, 1016, 23, "#05070D") + C(cx + 14, 998, 11, "#fff")), op=0)
            + P(f"M{cx - 78} 1016 Q{cx} 1064 {cx + 78} 1016", id=f"{{id}}-lid{k}", stroke="#C9D1FF", stroke_width=12, stroke_linecap="round"))


ph = G("phw", phone2(270, 570, 540, 940, "ph", inner=eye(418, 0) + eye(662, 1)
                     + G("nomic", mic(540, 1290, 1.05, "#55608F") + L(472, 1222, 608, 1358, RED, 16) + txt(540, 1420, "MICRÓFONO: NO HACE FALTA", 25, "#7C8BFF", MONO, weight=700), op=0), screen="#111840"))
qs = "".join(txt(x, y, "?", s, ACC, tid=f"q{k}", op=0) for k, (x, y, s) in enumerate(((158, 820, 200), (928, 770, 170), (166, 1320, 150), (922, 1280, 190))))
body = bg(540, 1040, 0) + ph + qs
sc.a(bokeh_anim(), cm.drift(T0, f"{(kno - .15).js}-c.t0", .04), cm.to(kno - .15, .25, 1.16, 540, 1040, "back.out(2)"),
     F("-phw", 'rotation:-2.5, transformOrigin:"50% 50%"', 'rotation:2.5, duration:1.6, yoyo:true, repeat:5, ease:"sine.inOut"', T0),
     "".join(pop(f"-q{k}", kc - .35 + k * .13, .3) + F(f"-q{k}", "y:0, rotation:-8", 'y:-22, rotation:8, duration:.7, yoyo:true, repeat:7, ease:"sine.inOut"', kc + k * .13) for k in range(4)),
     "".join(F(f"-q{k}", "opacity:1", "opacity:0, duration:.15", kno - .2 + k * .04) for k in range(4)),
     "".join(F(f"-lid{k}", "opacity:1", "opacity:0, duration:.05", kno - .05) + F(f"-ey{k}", 'opacity:1, scaleY:0, transformOrigin:"50% 50%"', 'opacity:1, scaleY:1, duration:.3, ease:"back.out(2.6)"', kno - .05)
             + F(f"-pu{k}", "x:-24", 'x:24, duration:.55, yoyo:true, repeat:9, ease:"sine.inOut"', kno + .4)
             + F(f"-ey{k}", 'scaleY:1, transformOrigin:"50% 50%"', "scaleY:.08, duration:.07, yoyo:true, repeat:1", kno + 1.5) for k in range(2)),
     pop("-nomic", kno + .55, .3), cm.shake(kno, 3, 8))
sc.s("pop", kc - .35, .7).s("pop", kc - .22, .6).s("pop", kc - .09, .6).s("pop", kc + .04, .6).s("whoosh_baja", kno - .25, .6).s("ding", kno - .05, .9, 880).s("error", kno + .55, .5)
B.append(sc.beat("¿Entonces cómo adivinan? *No les hace falta* escucharte.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 7. lo que ya saben
sc = Sc(); cm = Cam(1.0, 540, 1000); ks = [sc.cue(w) for w in ("buscaste", "estuviste", "compraste", "quién")]
lab = lambda x, y, s: txt(x, y, s, 27, "#5B6170", MONO, "start", weight=700, ls=".04em")
card = lambda x, y, cid, inner: G(cid, R(x, y, 390, 210, 30, CREAM, filter="url(#{id}-sh2)") + inner, op=0)
c0 = card(96, 556, "c0", R(124, 590, 334, 68, 34, "#fff", stroke="#C9C3B3", stroke_width=4) + C(164, 624, 15, "none", stroke=INK, stroke_width=6) + L(175, 635, 188, 648, INK, 6)
          + txt(204, 636, "zapatillas ru…", 31, INK, "Space Grotesk", "start", weight=700) + lab(124, 724, "LO QUE BUSCASTE"))
c1 = card(594, 556, "c1", R(622, 584, 334, 104, 18, "#CFE8D5") + P("M622 660 Q716 606 800 648 T956 624", stroke="#fff", stroke_width=14)
          + P("M786 606 C786 574 834 574 834 606 C834 630 810 650 810 662 C810 650 786 630 786 606 Z", RED) + C(810, 604, 9, "#fff") + lab(622, 734, "DÓNDE ESTUVISTE"))
c2 = card(96, 1264, "c2", R(124, 1292, 120, 120, 18, "#E4DECF") + sneaker(184, 1356, .36, "#2563EB") + R(264, 1300, 180, 16, 8, "#B9B2A0") + R(264, 1330, 120, 16, 8, "#CFC8B8")
          + txt(264, 1402, "$ 89.990", 36, INK, "Space Grotesk", "start", weight=700) + lab(124, 1452, "LO QUE COMPRASTE"))
c3 = card(594, 1264, "c3", "".join(C(x, 1340, 46, c) + C(x, 1326, 18, "#fff") + P(f"M{x - 30} 1372 Q{x} 1338 {x + 30} 1372 Z", "#fff") for x, c in ((690, "#F97316"), (880, "#2563EB")))
          + L(742, 1340, 828, 1340, INK, 7, stroke_dasharray="4 14") + lab(622, 1452, "CON QUIÉN TE JUNTÁS"))
barc = (ACC, CYAN, "#22C55E", "#F472B6")
prof = G("prof", R(320, 850, 440, 350, 38, "#1B2256", stroke="#5B6FE4", stroke_width=6, filter="url(#{id}-sh)") + C(420, 952, 56, "#2B3470") + C(420, 936, 23, "#C9D1FF") + P("M380 994 Q420 950 460 994 Z", "#C9D1FF")
         + txt(500, 944, "TU PERFIL", 42, "#fff", anchor="start") + txt(500, 986, "para anunciantes", 27, "#9AA6FF", "Space Grotesk", "start", weight=700)
         + "".join(R(360, 1042 + k * 36, 360, 20, 10, "#2B3470") + f'<rect id="{{id}}-bar{k}" x="360" y="{1042 + k * 36}" width="0" height="20" rx="10" fill="{barc[k]}"/>' for k in range(4)))
lns = "".join(P(d, id=f"{{id}}-ln{k}", stroke=barc[k], stroke_width=7, stroke_dasharray="16 14", stroke_linecap="round", opacity=0)
              for k, d in enumerate(("M290 770 Q296 880 372 904", "M790 770 Q784 880 708 904", "M290 1260 Q296 1190 372 1160", "M790 1260 Q784 1190 708 1160")))
body = bg(540, 1010, 0) + lns + prof + c0 + c1 + c2 + c3
sc.a(bokeh_anim(), cm.drift(T0, DUR, .06), F("-prof", "y:50, opacity:0", 'y:0, opacity:1, duration:.4, ease:"power3.out"', T0))
for k in range(4):
    t = ks[k] - .12
    sc.a(pop(f"-c{k}", t, .32, .5), F(f"-ln{k}", "opacity:0", "opacity:1, duration:.15", t + .2), F(f"-ln{k}", "strokeDashoffset:120", 'strokeDashoffset:0, duration:.9, repeat:5, ease:"none"', t + .2),
         F(f"-bar{k}", "attr:{width:0}", f'attr:{{width:{(300, 340, 250, 320)[k]}}}, duration:.5, ease:"power2.out"', t + .3))
    sc.s("pop", t, .7, 420 + k * 90).s("tic", t + .3, .5, 1600 + k * 200)
sc.a(pulse("-prof", ks[3] + .5, 2, 1.06)).s("ding", ks[3] + .5, .7)
B.append(sc.beat("Ya saben qué buscaste, dónde estuviste, qué compraste, y *con quién te juntás*.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- 8. tu amigo
sc = Sc(); cm = Cam(1.0, 540, 1000); v, a = Fig("vos", s=.9, **VOS).hold(HANDPHONE), Fig("ami", s=.9, **AMI).hold(HANDPHONE)
kz, ka, kl = sc.cue("zapatillas"), sc.cue("amigo"), sc.cue("lado")
res = "".join(R(104, 716 + k * 84, 252, 70, 14, "#E4DECF") + sneaker(150, 752 + k * 84, .26, c) + R(198, 734 + k * 84, 130, 12, 6, "#B9B2A0") + R(198, 756 + k * 84, 90, 12, 6, "#CFC8B8")
              for k, c in enumerate((RED, "#2563EB", "#22C55E")))
sa = G("sa", R(80, 610, 300, 380, 34, CREAM, filter="url(#{id}-sh)") + P("M196 986 L228 1036 L268 986 Z", CREAM)
       + R(104, 636, 252, 58, 29, "#fff", stroke="#C9C3B3", stroke_width=4) + C(134, 665, 12, "none", stroke=INK, stroke_width=5) + L(143, 674, 153, 684, INK, 5)
       + f'<clipPath id="{{id}}-tyc"><rect id="{{id}}-ty" x="160" y="642" width="0" height="46"/></clipPath><g clip-path="url(#{{id}}-tyc)">' + txt(164, 676, "zapatillas", 31, INK, "Space Grotesk", "start", weight=700) + '</g>'
       + G("res", res, op=0), op=0)
sb = G("sb", R(700, 610, 300, 380, 34, "#131A3F", stroke="#39425A", stroke_width=5, filter="url(#{id}-sh)") + P("M812 986 L852 1036 L884 986 Z", "#131A3F")
       + txt(850, 830, "…", 96, "#55608F", tid="zz") + ad(724, 640, 252, 320, "ad2"), op=0)
wf = router(540, 760, 1.05) + waves(540, 700, "wf", 3, 34, 30, CYAN, 8)
arr = arrow(388, 800, 466, 764, "a1", ACC, 9) + arrow(614, 764, 692, 800, "a2", ACC, 9)
side = G("side", L(346, 1340, 734, 1340, ACC, 9) + P("M368 1318 L346 1340 L368 1362", stroke=ACC, stroke_width=9, stroke_linecap="round", stroke_linejoin="round")
         + P("M712 1318 L734 1340 L712 1362", stroke=ACC, stroke_width=9, stroke_linecap="round", stroke_linejoin="round") + pill(540, 1340, 280, 80, "AL LADO", ACC, INK, 42), op=0)
body = (bg(540, 1000, 1560) + pill(230, 566, 260, 56, "TU AMIGO", ACC, INK, 29, "la", 0) + pill(850, 566, 150, 56, "VOS", CYAN, INK, 29, "lb", 0)
        + wf + pill(540, 846, 250, 50, "MISMO WIFI", "#1B2256", "#C9D1FF", 24, "mw", 0, MONO, "#5B6FE4", 4) + arr + a.svg(230, 1560) + v.svg(850, 1560, flip=True) + sa + sb + side)
sc.a(bokeh_anim(), cm.drift(T0, DUR, .05), pop("-sa", T0 + .05, .3, .6), pop("-sb", T0 + .15, .3, .6), pop("-la", T0 + .1, .25), pop("-lb", T0 + .2, .25),
     a.arm(T0, 30, 105, d=.2), v.arm(T0, 30, 105, d=.2), a.head(T0 + .1, 12), v.head(T0 + .1, 12),
     a._f("fR", 'rotation:-105, svgOrigin:"70 -322"', 'rotation:-98, svgOrigin:"70 -322", duration:.07, yoyo:true, repeat:13', kz - .55),
     F("-ty", "attr:{width:0}", 'attr:{width:190}, duration:.8, ease:"steps(10)"', kz - .55), F("-res", "opacity:0, y:30", "opacity:1, y:0, duration:.3", kz + .3),
     "IL.draw(id+\"-a1l\", " + (ka - .1).js + ", 90, .3); IL.fade(id+\"-a1h\", " + (ka + .15).js + ", .1);",
     "".join(F(f"-wf{k}", "opacity:0", "opacity:1, duration:.15, yoyo:true, repeat:5", ka + .25 + k * .1) for k in range(3)), pop("-mw", ka + .3, .25),
     "IL.draw(id+\"-a2l\", " + (ka + .5).js + ", 90, .3); IL.fade(id+\"-a2h\", " + (ka + .75).js + ", .1);",
     F("-zz", "opacity:1", "opacity:0, duration:.1", ka + .8), pop("-ad2", ka + .85, .3, .6), v.surprise(ka + 1.0),
     pop("-side", kl - .2, .3), a.head(kl, -6), v.head(kl, -6), v.calm(kl + .2), a.blink(kl + .4), v.blink(kl + .6))
for k in range(7):
    sc.s("tecla", kz - .55 + k * .11, .6)
sc.s("pop", T0 + .05, .6).s("swish", ka - .1, .6).s("swish", ka + .5, .6).s("notif", ka + .85, .9).s("ding", kl - .2, .8)
B.append(sc.beat("Capaz las zapatillas las buscó *tu amigo*. Y vos estabas al lado.", scene(cam(body), DEFS), deriva=False))

# ---------------------------------------------------------------- cierre
B.append({"texto": "Mandáselo a quien jura que el celular lo escucha.",
          "escena": {"tipo": "cierre", "sub": "Mitos de la tecnología", "cta": "Mandáselo a quien jura que lo escuchan"}})

GUION = {"etiqueta": "MITO TECH", "fuente": "FTC (2026) · Northeastern University (2018)", "acento": ACC, "tema": "noche", "musica": "urgente", "subtitulos": "bloque",
         "portada": True, "transiciones": ["zoom", "whip", "flash", "whip", "slide", "flash", "whip", "zoom", "flash"], "musica_vol": 0.17, "sfx_vol": 0.5, "beats": B}

CAPTION = """Nombrás unas zapatillas y al rato te aparece la publicidad. Tu celular no te escuchó.

En 2023 y 2024, una empresa de marketing de Estados Unidos (Cox Media Group) les vendía a los anunciantes un servicio llamado "Active Listening": decía que captaba conversaciones por el micrófono de celulares, teles y parlantes.

En mayo de 2026, la Comisión Federal de Comercio (FTC) cerró el caso: el servicio no escuchaba nada. Revendía listas de correos compradas a otros. La empresa y sus dos socias acordaron pagar 930.000 dólares por engañar a sus clientes.

Antes, en 2018, investigadores de la Universidad Northeastern probaron más de 17.000 apps de Android: no encontraron ninguna que prendiera el micrófono y mandara audio sin que se lo pidieras.

Dato que no entró en el video: lo que sí encontraron fueron apps que grababan la pantalla y se la mandaban a terceros. Y aclararon que el estudio no prueba que sea imposible; solo que no lo vieron.

No les hace falta escucharte: con lo que buscás, dónde estás, qué comprás y con quién te juntás, alcanza.

Mandáselo a quien jura que el celular lo escucha.

Fuentes: FTC (mayo de 2026) · Northeastern University, estudio "Panoptispy" (2018) · 404 Media
Video hecho con IA.

#privacidad #celular #publicidad #mitos #tecnologia #ciberseguridad #curiosidades"""

if __name__ == "__main__":
    voz = [x for x in sys.argv[1:] if x.endswith(".mp3")]
    out = [x for x in sys.argv[1:] if x.endswith(".json")]
    guardar(GUION, out[0] if out else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "escucha.json"), voz)
