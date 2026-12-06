# Reel sin voz "Tu cerebro tiene una falla" (BUG DEL CEREBRO #1): ilusión del efecto posterior de movimiento.
# Uso: python3 espiral.py <carpeta de trabajo> [--render salida.mp4]
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plantilla"))
from libre import build, snapshot, render

NAVY, CREAM, RED = "#0A0F1E", "#F4F0E6", "#FF3B30"
TH, TI, AD = 3.0, 5.2, 16.0        # fin del gancho, fin de la instrucción, segundos de adaptación
TR = TI + AD                        # momento del remate
TF = TR + 7.0                       # giro final (remate infiel)
D = TF + 3.6
CX, CY = 540, 960


def spiral_path(arms=4, b=.35, r0=5, rmax=1330, duty=.5):
    """Brazos de una espiral logarítmica (al girar se ve como contracción continua)."""
    d = []
    fmax = math.log(rmax / r0) / b
    n = int(fmax / .07) + 1
    for k in range(arms):
        o1 = k * 2 * math.pi / arms
        o2 = o1 + duty * 2 * math.pi / arms
        pts = []
        for i in range(n + 1):
            f = fmax * i / n; r = r0 * math.exp(b * f)
            pts.append((CX + r * math.cos(f + o1), CY + r * math.sin(f + o1)))
        for i in range(n, -1, -1):
            f = fmax * i / n; r = r0 * math.exp(b * f)
            pts.append((CX + r * math.cos(f + o2), CY + r * math.sin(f + o2)))
        d.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z")
    return " ".join(d)


dots = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{CREAM}"/>' for y in range(24, 1920, 72) for x in range(36, 1080, 72)
               if not (150 < x < 930 and 800 < y < 1120))
nums = "".join(f'<div class="num" id="n{n}">{n}</div>' for n in range(1, int(AD) + 1))

body = f"""
<div id="sp" class="clip" data-start="0" data-duration="{TR}" data-track-index="0">
  <svg viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" fill="{NAVY}"/>
  <g id="spg"><path d="{spiral_path()}" fill="{CREAM}"/></g>
  <radialGradient id="vg" cx="50%" cy="50%" r="62%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
  <rect width="1080" height="1920" fill="url(#vg)"/></svg>
</div>
<div id="rev" class="clip" data-start="{TR}" data-duration="{round(D - TR, 3)}" data-track-index="1">
  <svg viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" fill="{NAVY}"/>{dots}
  <rect x="150" y="800" width="780" height="320" rx="40" fill="{NAVY}" stroke="{CREAM}" stroke-width="7"/></svg>
  <div id="quieta"><span>ESTA IMAGEN</span><span>ESTÁ QUIETA</span></div>
</div>
<div id="ui" class="clip" data-start="0" data-duration="{D}" data-track-index="2">
  <div id="scrim"></div>
  <div id="hook"><div class="hl" id="h1">TU CEREBRO</div><div class="hl" id="h2">TIENE UNA</div><div class="hl falla" id="h3"><b>FALLA</b></div>
    <div id="hsub">Dame 20 segundos y te la muestro.</div></div>
  <div id="mareo">Si te marea, pasá al siguiente.</div>
  <div id="inst"><b>MIRÁ FIJO</b><b>EL PUNTO ROJO</b></div>
  <div id="inst2">y no lo sueltes</div>
  <div id="fix"><svg viewBox="0 0 200 200" width="200" height="200">
    <circle cx="100" cy="100" r="64" fill="{NAVY}" opacity=".92"/>
    <circle id="ring" cx="100" cy="100" r="52" fill="none" stroke="{CREAM}" stroke-width="9" stroke-linecap="round" stroke-dasharray="326.7" stroke-dashoffset="0" transform="rotate(-90 100 100)"/>
    <circle id="dot" cx="100" cy="100" r="19" fill="{RED}" stroke="#fff" stroke-width="5"/></svg></div>
  <div id="badge">{nums}</div>
  <div class="micro" id="m1">no lo sueltes</div><div class="micro" id="m2">seguí mirando el punto</div><div class="micro" id="m3">ya casi…</div><div class="micro" id="m4">ahora mirá esto</div>
  <div id="q"><b>¿LA VES</b><b>MOVERSE?</b></div>
  <div id="exp"><b>TUS NEURONAS QUE</b><b>DETECTAN MOVIMIENTO</b><b><i>SE CANSARON</i></b><span>EFECTO POSTERIOR DE MOVIMIENTO</span></div>
  <div id="cta"><b>MANDÁSELO A ALGUIEN</b><span>sin decirle qué va a pasar</span></div>
  <div id="inf"><b class="a">SI NO SE MUEVE</b><b class="b">ES PORQUE</b><b class="c">SOS INFIEL</b></div>
  <div id="inf2">mandáselo a tu pareja</div>
</div>
<div id="hdr" class="clip" data-start="0" data-duration="{D}" data-track-index="3"><img src="assets/mark-white.svg" alt=""/><span class="h">tobdev.ia</span><span class="d">BUG DEL CEREBRO · 01</span></div>
<div id="prog"></div>
"""

css = f"""
#scrim{{position:absolute;inset:0;background:{NAVY};opacity:.78}}
#hook{{position:absolute;left:0;right:0;top:560px;text-align:center}}
.hl{{font-family:"Archivo Black";font-size:118px;line-height:1.02;color:{CREAM};letter-spacing:-.02em;text-shadow:0 8px 40px rgba(0,0,0,.6)}}
.hl.falla{{margin-top:22px}} .hl.falla b{{display:inline-block;font-weight:400;font-size:210px;line-height:1;background:{RED};color:#fff;padding:6px 44px 0;border-radius:26px;transform:rotate(-3deg)}}
#hsub{{margin-top:54px;font-family:"Space Grotesk";font-weight:700;font-size:48px;color:{CREAM};opacity:0}}
#mareo{{position:absolute;left:0;right:0;top:1418px;text-align:center;font-family:"JetBrains Mono";font-weight:500;font-size:26px;letter-spacing:.06em;color:{CREAM};opacity:0}}
#inst{{position:absolute;left:0;right:0;top:598px;text-align:center;opacity:0}}
#inst b{{display:table;margin:0 auto 10px;font-family:"Archivo Black";font-weight:400;font-size:72px;line-height:1.05;color:{NAVY};background:{CREAM};padding:10px 34px 4px;border-radius:20px;box-shadow:0 14px 40px rgba(0,0,0,.45)}}
#inst2{{position:absolute;left:0;right:0;top:1150px;text-align:center;font-family:"Space Grotesk";font-weight:700;font-size:50px;color:{CREAM};opacity:0;text-shadow:0 4px 18px #000,0 0 40px #000}}
#fix{{position:absolute;left:{CX - 100}px;top:{CY - 100}px;width:200px;height:200px;opacity:0}}
#badge{{position:absolute;left:{CX - 62}px;top:1090px;width:124px;height:124px;border-radius:50%;background:{NAVY};border:6px solid {CREAM};opacity:0}}
.num{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:"Archivo Black";font-size:60px;color:{CREAM};opacity:0;padding-top:6px}}
.micro{{position:absolute;left:0;right:0;top:1240px;text-align:center;font-family:"Space Grotesk";font-weight:700;font-size:40px;color:{CREAM};opacity:0;text-shadow:0 3px 14px #000,0 0 34px #000,0 0 60px #000}}
#quieta{{position:absolute;left:150px;width:780px;top:842px;text-align:center}}
#quieta span{{display:block;font-family:"Archivo Black";font-size:94px;line-height:1.16;color:{CREAM};letter-spacing:-.02em}}
#q{{position:absolute;left:0;right:0;top:300px;text-align:center;opacity:0}}
#q b{{display:table;margin:0 auto 12px;font-family:"Archivo Black";font-weight:400;font-size:112px;line-height:1.04;color:#fff;background:{RED};padding:12px 40px 2px;border-radius:24px;box-shadow:0 16px 44px rgba(0,0,0,.5)}}
#exp{{position:absolute;left:100px;right:100px;top:282px;text-align:center;background:{NAVY};border:7px solid {CREAM};border-radius:36px;padding:44px 20px 38px;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#exp b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:58px;line-height:1.16;color:{CREAM};letter-spacing:-.01em}}
#exp i{{font-style:normal;color:{RED}}}
#exp span{{display:block;margin-top:22px;font-family:"JetBrains Mono";font-weight:700;font-size:27px;letter-spacing:.1em;color:#9AA3C7}}
#cta{{position:absolute;left:100px;right:100px;top:1232px;text-align:center;background:{RED};border-radius:36px;padding:38px 20px 34px;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#cta b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:62px;line-height:1.1;color:#fff}}
#cta span{{display:block;margin-top:10px;font-family:"Space Grotesk";font-weight:700;font-size:44px;color:#fff}}
#inf{{position:absolute;left:0;right:0;top:250px;text-align:center;opacity:0}}
#inf b{{display:table;margin:0 auto 14px;font-family:"Archivo Black";font-weight:400;line-height:1.04;letter-spacing:-.02em}}
#inf .a,#inf .b{{font-size:92px;color:{CREAM};background:{NAVY};padding:8px 30px 0;border-radius:20px}}
#inf .c{{font-size:136px;color:#fff;background:{RED};padding:12px 42px 2px;border-radius:26px;transform:rotate(-3deg);box-shadow:0 18px 50px rgba(0,0,0,.6)}}
#inf2{{position:absolute;left:0;right:0;top:1262px;text-align:center;font-family:"Space Grotesk";font-weight:700;font-size:50px;color:{CREAM};opacity:0;text-shadow:0 4px 18px #000,0 0 40px #000}}
#hdr{{position:absolute;left:100px;right:auto;top:128px;bottom:auto;height:64px;display:flex;align-items:center;gap:14px;background:rgba(10,15,30,.9);border-radius:32px;padding:0 26px;width:880px}}
#hdr img{{height:34px}} #hdr .h{{font-family:"Space Grotesk";font-weight:700;font-size:30px;color:#fff}}
#hdr .d{{margin-left:auto;font-family:"JetBrains Mono";font-weight:700;font-size:23px;letter-spacing:.14em;color:#B9C1E0}}
#prog{{position:absolute;left:0;bottom:0;width:100%;height:8px;background:linear-gradient(90deg,#5B6FE4,#11BFD6);transform-origin:0 50%;z-index:9}}
"""

js = f"""
const TH={TH}, TI={TI}, AD={AD}, TR={TR};
F("#spg", {{rotation:0, svgOrigin:"{CX} {CY}"}}, {{rotation:180*TR, svgOrigin:"{CX} {CY}", duration:TR, ease:"none"}}, 0);
F("#prog", {{scaleX:0}}, {{scaleX:1, duration:D, ease:"none"}}, 0);
// gancho: la primera línea ya está en el cuadro 0
F("#hook", {{scale:1.16, transformOrigin:"50% 40%"}}, {{scale:1, transformOrigin:"50% 40%", duration:.5, ease:"back.out(2.4)"}}, 0);
F("#h3", {{scale:1, rotation:0}}, {{scale:1.14, rotation:-2, duration:.12, yoyo:true, repeat:1, ease:"power2.out"}}, .55);
F("#hook", {{x:0}}, {{x:12, duration:.05, yoyo:true, repeat:5}}, .6);
F("#hsub", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, 1.15);
F("#mareo", {{opacity:0}}, {{opacity:.75, duration:.4}}, 1.5);
F("#hook", {{y:0, opacity:1}}, {{y:-260, opacity:0, duration:.3, ease:"power2.in"}}, TH-.3);
F("#mareo", {{opacity:.75}}, {{opacity:0, duration:.2}}, TH-.3);
F("#scrim", {{opacity:.78}}, {{opacity:0, duration:.6, ease:"power2.out"}}, TH-.2);
// punto de fijación e instrucción
F("#fix", {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2.4)"}}, TH-.15);
F("#dot", {{scale:1, transformOrigin:"50% 50%"}}, {{scale:1.35, transformOrigin:"50% 50%", duration:.28, yoyo:true, repeat:5, ease:"sine.inOut"}}, TH+.25);
F("#inst", {{opacity:0, y:-40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(1.8)"}}, TH+.05);
F("#inst2", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, ease:"power3.out"}}, TH+.75);
F("#inst", {{opacity:1, y:0}}, {{opacity:0, y:-60, duration:.25, ease:"power2.in"}}, TI-.25);
F("#inst2", {{opacity:1}}, {{opacity:0, duration:.2}}, TI-.25);
// cuenta regresiva pegada al punto (para no sacar la vista del centro)
F("#badge", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, TI-.05);
F("#ring", {{strokeDashoffset:0}}, {{strokeDashoffset:326.7, duration:AD, ease:"none"}}, TI);
for (let k=0;k<AD;k++){{ const n=AD-k, t=TI+k;
  F("#n"+n, {{opacity:0, scale:1.5}}, {{opacity:1, scale:1, duration:.18, ease:"power2.out"}}, t);
  F("#n"+n, {{opacity:1}}, {{opacity:0, duration:.08}}, t+.92); }}
[["#m1",2.2],["#m2",6.2],["#m3",11.2],["#m4",14.3]].forEach(([s,t]) => {{
  F(s, {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.3}}, TI+t); F(s, {{opacity:1}}, {{opacity:0, duration:.3}}, TI+t+(s==="#m4"?1.6:2.3)); }});
F("#badge", {{scale:1}}, {{scale:1.16, duration:.12, yoyo:true, repeat:5, ease:"sine.inOut"}}, TR-3);
// remate: corte seco a la imagen quieta
F("#fix", {{opacity:1}}, {{opacity:0, duration:.01}}, TR-.01);
F("#badge", {{opacity:1}}, {{opacity:0, duration:.01}}, TR-.01);
F("#q", {{opacity:0, scale:.6, y:40}}, {{opacity:1, scale:1, y:0, duration:.34, ease:"back.out(2)"}}, TR+1.3);
F("#q", {{opacity:1, y:0}}, {{opacity:0, y:-50, duration:.22, ease:"power2.in"}}, TR+3.0);
F("#exp", {{opacity:0, y:50}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, TR+3.2);
F("#cta", {{opacity:0, y:70, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.4, ease:"back.out(1.6)"}}, TR+4.9);
F("#cta", {{scale:1}}, {{scale:1.04, duration:.3, yoyo:true, repeat:3, ease:"sine.inOut"}}, TR+5.5);
// giro final: el remate infiel
const TF={TF};
F("#exp", {{opacity:1, y:0}}, {{opacity:0, y:-60, duration:.22, ease:"power2.in"}}, TF-.25);
F("#cta", {{opacity:1, y:0}}, {{opacity:0, y:60, duration:.22, ease:"power2.in"}}, TF-.25);
F("#inf", {{opacity:0}}, {{opacity:1, duration:.01}}, TF);
F("#inf .a", {{opacity:0, y:-40}}, {{opacity:1, y:0, duration:.3, ease:"power3.out"}}, TF);
F("#inf .b", {{opacity:0, y:-40}}, {{opacity:1, y:0, duration:.3, ease:"power3.out"}}, TF+.75);
F("#inf .c", {{opacity:0, scale:2.6, rotation:-3}}, {{opacity:1, scale:1, rotation:-3, duration:.22, ease:"power4.in"}}, TF+1.35);
F("#inf", {{x:0}}, {{x:14, duration:.04, yoyo:true, repeat:7}}, TF+1.57);
F("#inf2", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, ease:"power3.out"}}, TF+2.3);
"""

sfx = [{"t": 0, "tipo": "whoosh_bajo", "vol": .9}, {"t": .02, "tipo": "golpe", "vol": .7}, {"t": .55, "tipo": "sello", "vol": .9},
       {"t": 1.15, "tipo": "swish", "vol": .5}, {"t": TH - .3, "tipo": "whoosh", "vol": .8}, {"t": TH + .05, "tipo": "ding", "vol": .7}, {"t": TH + .75, "tipo": "pop", "vol": .5}]
sfx += [{"t": TI + k, "tipo": "tic", "vol": .55 if k < AD - 3 else .95, "arg": 1700 if k % 2 else 2100} for k in range(int(AD))]
sfx += [{"t": TR - 3, "tipo": "latido", "vol": .7}, {"t": TR - 2, "tipo": "latido", "vol": .8}, {"t": TR - 1.25, "tipo": "riser", "vol": .9},
        {"t": TR, "tipo": "caida", "vol": 1}, {"t": TR + .01, "tipo": "golpe", "vol": 1}, {"t": TR + 1.3, "tipo": "pop", "vol": .8},
        {"t": TR + 3.2, "tipo": "swish", "vol": .6}, {"t": TR + 4.9, "tipo": "notif", "vol": .9},
        {"t": TF - .25, "tipo": "whoosh", "vol": .7}, {"t": TF, "tipo": "pop", "vol": .7}, {"t": TF + .75, "tipo": "pop", "vol": .8},
        {"t": TF + 1.33, "tipo": "whoosh_baja", "vol": .8}, {"t": TF + 1.57, "tipo": "sello", "vol": 1}, {"t": TF + 1.58, "tipo": "golpe", "vol": .9},
        {"t": TF + 2.3, "tipo": "swish", "vol": .5}]

CAPTION = """Tu cerebro tiene una falla. Y este video la activa.

Mirá fijo el punto rojo hasta que termine la cuenta. Cuando aparezca la imagen quieta, la vas a ver agrandarse sola.

No es el video: es tu cerebro. Las neuronas que detectan movimiento hacia adentro se cansan después de unos segundos, y por un rato ganan las que detectan el movimiento contrario. Se llama efecto posterior de movimiento (también "ilusión de la cascada").

Dato que no entró en el video: Aristóteles ya lo había notado hace más de 2.300 años, mirando un río.

Probalo de nuevo, pero esta vez, cuando termine, mirá tu mano.

Mandáselo a alguien sin decirle qué va a pasar. Y si no se te movió... no se lo mandes a tu pareja.

Si te marea, no lo mires de nuevo.
Video hecho con código.

#ilusionoptica #cerebro #neurociencia #curiosidades #psicologia #experimento #tecnologia"""

if __name__ == "__main__":
    work = sys.argv[1]
    build(work, body, css, js, D, musica="suspenso", escenas=[0, TH, TI, TR], sfx=sfx, musica_vol=.55, sfx_vol=.75)
    if "--render" in sys.argv:
        render(work, sys.argv[sys.argv.index("--render") + 1])
    else:
        snapshot(work, [0.0, .5, 1.6, 3.4, 4.6, 8.0, 17.5, TR - .2, TR + .5, TR + 2.2, TR + 4.2, TF + .9, TF + 1.7, D - .3])
