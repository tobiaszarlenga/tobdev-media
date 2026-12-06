# Reel sin voz "Vas a ver colores que no están" (BUG DEL CEREBRO #2): posimagen negativa.
# 16 s mirando un punto sobre el dibujo en negativo; al pasar a blanco y negro, el cerebro le pone los colores.
# Uso: python3 posimagen.py <carpeta de trabajo> [--render salida.mp4]
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plantilla"))
from libre import build, snapshot, render

NAVY, CREAM, RED = "#0A0F1E", "#F4F0E6", "#FF3B30"
TH, TI, AD = 3.0, 5.2, 16.0
TR = TI + AD
D = TR + 8.0
CX, CY = 540, 960


def paisaje():
    """Dibujo de colores planos y saturados (lo que mejor funciona para la posimagen)."""
    s = '<rect width="1080" height="1920" fill="#2F9BFF"/>'
    s += '<circle cx="820" cy="420" r="150" fill="#FFD400"/>'
    s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff"/>' for x, y, rx, ry in ((230, 520, 150, 56), (300, 480, 90, 60), (160, 480, 70, 46), (760, 760, 120, 44), (820, 730, 70, 46)))
    # globo aerostático
    s += '<path d="M250 760 C250 640 430 640 430 760 C430 840 370 880 340 930 C310 880 250 840 250 760 Z" fill="#E6007E"/>'
    s += '<path d="M310 668 C290 720 296 830 340 930 C384 830 390 720 370 668 C350 660 330 660 310 668 Z" fill="#FFD400"/><rect x="318" y="950" width="44" height="34" rx="6" fill="#7A4B2A"/>'
    s += '<path d="M324 930 L322 950 M356 930 L358 950" stroke="#5E3D20" stroke-width="4"/>'
    # montañas, colinas y campo
    s += '<path d="M-20 1220 L260 860 L470 1130 L700 800 L1100 1260 L1100 1400 L-20 1400 Z" fill="#7B4BD6"/><path d="M700 800 L640 886 L700 868 L760 890 Z" fill="#fff"/><path d="M260 860 L212 922 L262 908 L304 916 Z" fill="#fff"/>'
    s += '<ellipse cx="200" cy="1420" rx="560" ry="230" fill="#1FAE4B"/><ellipse cx="900" cy="1470" rx="620" ry="250" fill="#27C257"/><rect y="1470" width="1080" height="450" fill="#1FAE4B"/>'
    # casa roja y árbol naranja
    s += '<rect x="560" y="1180" width="330" height="290" fill="#E3261B"/><path d="M530 1190 L725 1020 L920 1190 Z" fill="#8E130C"/><rect x="690" y="1320" width="80" height="150" rx="8" fill="#FFD400"/>'
    s += '<rect x="596" y="1240" width="70" height="70" rx="6" fill="#9FE3FF"/><rect x="792" y="1240" width="70" height="70" rx="6" fill="#9FE3FF"/>'
    s += '<rect x="196" y="1290" width="44" height="200" rx="10" fill="#7A4B2A"/><circle cx="218" cy="1200" r="140" fill="#FF7A00"/><circle cx="130" cy="1270" r="84" fill="#FF7A00"/><circle cx="310" cy="1264" r="90" fill="#FF7A00"/>'
    # camino y flores
    s += '<path d="M700 1470 C680 1600 520 1680 420 1920 L760 1920 C760 1700 780 1580 770 1470 Z" fill="#F2C879"/>'
    s += "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="{c}"/><circle cx="{x}" cy="{y}" r="8" fill="#FFD400"/>' for x, y, c in ((140, 1640, "#E6007E"), (300, 1760, "#fff"), (920, 1700, "#E6007E"), (980, 1560, "#fff"), (90, 1820, "#fff")))
    return f'<svg viewBox="0 0 1080 1920" width="1080" height="1920">{s}</svg>'


nums = "".join(f'<div class="num" id="n{n}">{n}</div>' for n in range(1, int(AD) + 1))
body = f"""
<div id="neg" class="clip" data-start="0" data-duration="{TR}" data-track-index="0"><div class="pic inv">{paisaje()}</div></div>
<div id="gray" class="clip" data-start="{TR}" data-duration="{round(D - TR, 3)}" data-track-index="1"><div class="pic bw">{paisaje()}</div><div class="pic" id="col">{paisaje()}</div></div>
<div id="ui" class="clip" data-start="0" data-duration="{D}" data-track-index="2">
  <div id="scrim"></div>
  <div id="hook"><div class="hl">VAS A VER</div><div class="hl col" id="h3"><b>COLORES</b></div><div class="hl">QUE NO ESTÁN</div><div id="hsub">Dame 20 segundos y te lo muestro.</div></div>
  <div id="inst"><b>MIRÁ FIJO</b><b>EL PUNTO DEL CENTRO</b></div>
  <div id="inst2">y no muevas los ojos</div>
  <div id="fix"><svg viewBox="0 0 200 200" width="200" height="200">
    <circle cx="100" cy="100" r="62" fill="{NAVY}" opacity=".9"/>
    <circle id="ring" cx="100" cy="100" r="50" fill="none" stroke="{CREAM}" stroke-width="9" stroke-linecap="round" stroke-dasharray="314.2" stroke-dashoffset="0" transform="rotate(-90 100 100)"/>
    <circle id="dot" cx="100" cy="100" r="17" fill="#fff" stroke="{RED}" stroke-width="7"/></svg></div>
  <div id="badge">{nums}</div>
  <div class="micro" id="m1">no muevas los ojos</div><div class="micro" id="m2">seguí mirando el punto</div><div class="micro" id="m3">ya casi…</div><div class="micro" id="m4">ahora no parpadees</div>
  <div id="q"><b>¿LA VES</b><b>EN COLORES?</b></div>
  <div id="exp"><b>ESTÁ EN <i>BLANCO Y NEGRO</i></b><b>LOS COLORES LOS PUSO</b><b>TU CEREBRO</b><span>POSIMAGEN NEGATIVA</span></div>
  <div id="cta"><b>MANDÁSELO A ALGUIEN</b><span>sin decirle qué va a pasar</span></div>
  <div id="real">ASÍ ERA EN COLORES DE VERDAD</div>
</div>
<div id="hdr" class="clip" data-start="0" data-duration="{D}" data-track-index="3"><img src="assets/mark-white.svg" alt=""/><span class="h">tobdev.ia</span><span class="d">BUG DEL CEREBRO · 02</span></div>
<div id="prog"></div>
"""

css = f"""
.pic{{position:absolute;inset:0}} .pic.inv{{filter:invert(1)}} .pic.bw{{filter:grayscale(1)}} #col{{opacity:0}}
#scrim{{position:absolute;inset:0;background:{NAVY};opacity:.74}}
#hook{{position:absolute;left:0;right:0;top:560px;text-align:center}}
.hl{{font-family:"Archivo Black";font-size:98px;line-height:1.04;color:{CREAM};letter-spacing:-.02em;text-shadow:0 8px 40px rgba(0,0,0,.7)}}
.hl.col{{margin:18px 0 22px}} .hl.col b{{display:inline-block;font-weight:400;font-size:138px;line-height:1;color:#fff;padding:8px 32px 0;border-radius:26px;transform:rotate(-3deg);
  background:linear-gradient(90deg,#E6007E,#FF7A00,#FFD400,#27C257,#2F9BFF,#7B4BD6)}}
#hsub{{margin-top:50px;font-family:"Space Grotesk";font-weight:700;font-size:48px;color:{CREAM};opacity:0}}
#inst{{position:absolute;left:0;right:0;top:590px;text-align:center;opacity:0}}
#inst b{{display:table;margin:0 auto 10px;font-family:"Archivo Black";font-weight:400;font-size:66px;line-height:1.05;color:{NAVY};background:{CREAM};padding:10px 30px 4px;border-radius:20px;box-shadow:0 14px 40px rgba(0,0,0,.45)}}
#inst2{{position:absolute;left:0;right:0;top:1150px;text-align:center;font-family:"Space Grotesk";font-weight:700;font-size:50px;color:#fff;opacity:0;text-shadow:0 4px 18px #000,0 0 40px #000}}
#fix{{position:absolute;left:{CX - 100}px;top:{CY - 100}px;width:200px;height:200px;opacity:0}}
#badge{{position:absolute;left:{CX - 62}px;top:1090px;width:124px;height:124px;border-radius:50%;background:{NAVY};border:6px solid {CREAM};opacity:0}}
.num{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:"Archivo Black";font-size:60px;color:{CREAM};opacity:0;padding-top:6px}}
.micro{{position:absolute;left:0;right:0;top:1240px;text-align:center;font-family:"Space Grotesk";font-weight:700;font-size:40px;color:#fff;opacity:0;text-shadow:0 3px 14px #000,0 0 34px #000,0 0 60px #000}}
#q{{position:absolute;left:0;right:0;top:290px;text-align:center;opacity:0}}
#q b{{display:table;margin:0 auto 12px;font-family:"Archivo Black";font-weight:400;font-size:104px;line-height:1.04;color:#fff;background:{NAVY};padding:12px 40px 2px;border-radius:24px;box-shadow:0 16px 44px rgba(0,0,0,.5)}}
#exp{{position:absolute;left:100px;right:100px;top:270px;text-align:center;background:{NAVY};border:7px solid {CREAM};border-radius:36px;padding:40px 16px 34px;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#exp b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:54px;line-height:1.18;color:{CREAM};letter-spacing:-.01em}}
#exp i{{font-style:normal;color:{RED}}}
#exp span{{display:block;margin-top:20px;font-family:"JetBrains Mono";font-weight:700;font-size:27px;letter-spacing:.1em;color:#9AA3C7}}
#cta{{position:absolute;left:100px;right:100px;top:1250px;text-align:center;background:{RED};border-radius:36px;padding:38px 20px 34px;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#cta b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:62px;line-height:1.1;color:#fff}}
#cta span{{display:block;margin-top:10px;font-family:"Space Grotesk";font-weight:700;font-size:44px;color:#fff}}
#real{{position:absolute;left:190px;right:190px;top:1130px;text-align:center;font-family:"JetBrains Mono";font-weight:700;font-size:27px;letter-spacing:.06em;color:#fff;background:{NAVY};border-radius:30px;padding:16px 0 14px;opacity:0}}
#hdr{{position:absolute;left:100px;right:auto;top:128px;bottom:auto;height:64px;display:flex;align-items:center;gap:14px;background:rgba(10,15,30,.9);border-radius:32px;padding:0 26px;width:880px}}
#hdr img{{height:34px}} #hdr .h{{font-family:"Space Grotesk";font-weight:700;font-size:30px;color:#fff}}
#hdr .d{{margin-left:auto;font-family:"JetBrains Mono";font-weight:700;font-size:23px;letter-spacing:.14em;color:#B9C1E0}}
#prog{{position:absolute;left:0;bottom:0;width:100%;height:8px;background:linear-gradient(90deg,#5B6FE4,#11BFD6);transform-origin:0 50%;z-index:9}}
"""

js = f"""
const TH={TH}, TI={TI}, AD={AD}, TR={TR};
F("#prog", {{scaleX:0}}, {{scaleX:1, duration:D, ease:"none"}}, 0);
F("#hook", {{scale:1.16, transformOrigin:"50% 40%"}}, {{scale:1, transformOrigin:"50% 40%", duration:.5, ease:"back.out(2.4)"}}, 0);
F("#h3", {{scale:1, rotation:0}}, {{scale:1.12, rotation:-2, duration:.12, yoyo:true, repeat:1, ease:"power2.out"}}, .55);
F("#hook", {{x:0}}, {{x:12, duration:.05, yoyo:true, repeat:5}}, .6);
F("#hsub", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, 1.15);
F("#hook", {{y:0, opacity:1}}, {{y:-260, opacity:0, duration:.3, ease:"power2.in"}}, TH-.3);
F("#scrim", {{opacity:.74}}, {{opacity:0, duration:.6, ease:"power2.out"}}, TH-.2);
F("#fix", {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2.4)"}}, TH-.15);
F("#dot", {{scale:1, transformOrigin:"50% 50%"}}, {{scale:1.35, transformOrigin:"50% 50%", duration:.28, yoyo:true, repeat:5, ease:"sine.inOut"}}, TH+.25);
F("#inst", {{opacity:0, y:-40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(1.8)"}}, TH+.05);
F("#inst2", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, ease:"power3.out"}}, TH+.75);
F("#inst", {{opacity:1, y:0}}, {{opacity:0, y:-60, duration:.25, ease:"power2.in"}}, TI-.25);
F("#inst2", {{opacity:1}}, {{opacity:0, duration:.2}}, TI-.25);
F("#badge", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, TI-.05);
F("#ring", {{strokeDashoffset:0}}, {{strokeDashoffset:314.2, duration:AD, ease:"none"}}, TI);
for (let k=0;k<AD;k++){{ const n=AD-k, t=TI+k;
  F("#n"+n, {{opacity:0, scale:1.5}}, {{opacity:1, scale:1, duration:.18, ease:"power2.out"}}, t);
  F("#n"+n, {{opacity:1}}, {{opacity:0, duration:.08}}, t+.92); }}
[["#m1",2.2],["#m2",6.2],["#m3",11.2],["#m4",14.2]].forEach(([s,t]) => {{
  F(s, {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.3}}, TI+t); F(s, {{opacity:1}}, {{opacity:0, duration:.3}}, TI+t+(s==="#m4"?1.6:2.3)); }});
// remate: corte seco al mismo dibujo en blanco y negro; el punto queda un rato para que no se muevan los ojos
F("#badge", {{opacity:1}}, {{opacity:0, duration:.01}}, TR-.01);
F("#ring", {{opacity:1}}, {{opacity:0, duration:.01}}, TR-.01);
F("#fix", {{opacity:1}}, {{opacity:0, duration:.4}}, TR+3.2);
F("#q", {{opacity:0, scale:.6, y:40}}, {{opacity:1, scale:1, y:0, duration:.34, ease:"back.out(2)"}}, TR+1.2);
F("#q", {{opacity:1, y:0}}, {{opacity:0, y:-50, duration:.22, ease:"power2.in"}}, TR+3.2);
F("#exp", {{opacity:0, y:50}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, TR+3.4);
F("#cta", {{opacity:0, y:70, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.4, ease:"back.out(1.6)"}}, TR+5.2);
F("#col", {{opacity:0}}, {{opacity:1, duration:.5}}, TR+6.6);
F("#real", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, TR+6.7);
"""

sfx = [{"t": 0, "tipo": "whoosh_bajo", "vol": .9}, {"t": .02, "tipo": "golpe", "vol": .7}, {"t": .55, "tipo": "brillo", "vol": .8},
       {"t": 1.15, "tipo": "swish", "vol": .5}, {"t": TH - .3, "tipo": "whoosh", "vol": .8}, {"t": TH + .05, "tipo": "ding", "vol": .7}, {"t": TH + .75, "tipo": "pop", "vol": .5}]
sfx += [{"t": TI + k, "tipo": "tic", "vol": .55 if k < AD - 3 else .95, "arg": 1700 if k % 2 else 2100} for k in range(int(AD))]
sfx += [{"t": TR - 3, "tipo": "latido", "vol": .7}, {"t": TR - 2, "tipo": "latido", "vol": .8}, {"t": TR - 1.25, "tipo": "riser", "vol": .9},
        {"t": TR, "tipo": "obturador", "vol": 1}, {"t": TR + .01, "tipo": "caida", "vol": .8}, {"t": TR + 1.2, "tipo": "pop", "vol": .8},
        {"t": TR + 3.4, "tipo": "sello", "vol": .8}, {"t": TR + 5.2, "tipo": "notif", "vol": .9}, {"t": TR + 6.6, "tipo": "brillo", "vol": .8}]

CAPTION = """Vas a ver colores que no están. Dame 20 segundos.

Mirá fijo el punto del centro y no muevas los ojos hasta que termine la cuenta. Cuando el dibujo cambie, lo vas a ver en colores durante un par de segundos. Está en blanco y negro.

Los colores los pone tu cerebro. Las células del ojo que detectan cada color se cansan después de mirar lo mismo un rato. Cuando aparece una imagen gris, responden menos que las demás y gana el color opuesto. Se llama posimagen negativa.

Dato que no entró en el video: es una de las razones que se dan para que la ropa de quirófano sea verde o azul. Después de mirar rojo mucho rato, sobre algo blanco aparecen manchas verdes; sobre verde no se notan.

Si pestañeás, vuelve un segundo más. Probalo.

Mandáselo a alguien sin decirle qué va a pasar.

Video hecho con código.

#ilusionoptica #cerebro #neurociencia #curiosidades #psicologia #experimento #colores"""

if __name__ == "__main__":
    work = sys.argv[1]
    build(work, body, css, js, D, musica="suave", escenas=[0, TH, TI, TR], sfx=sfx, musica_vol=.6, sfx_vol=.75)
    if "--render" in sys.argv:
        render(work, sys.argv[sys.argv.index("--render") + 1])
    else:
        snapshot(work, [0.0, 1.6, 4.4, 12.0, TR + .5, TR + 2.2, TR + 4.4, TR + 6.2, D - .4])
