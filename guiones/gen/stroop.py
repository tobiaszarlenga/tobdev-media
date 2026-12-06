# Reel sin voz "Decí el color, no la palabra" (BUG DEL CEREBRO #3): efecto Stroop (J. R. Stroop, 1935).
# Uso: python3 stroop.py <carpeta de trabajo> [--render salida.mp4]
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plantilla"))
from libre import build, snapshot, render

NAVY, CREAM = "#0A0F1E", "#F4F0E6"
COL = {"ROJO": "#FF3B30", "AZUL": "#2F9BFF", "VERDE": "#27C257", "AMARILLO": "#FFD400", "VIOLETA": "#B36BFF"}
TH = 3.0                                    # fin del gancho
EASY = [("ROJO", "ROJO"), ("AZUL", "AZUL"), ("VERDE", "VERDE")]            # (palabra, tinta): calentamiento
HARD = [("AZUL", "ROJO"), ("VERDE", "AMARILLO"), ("ROJO", "AZUL"), ("AMARILLO", "VERDE"), ("VIOLETA", "ROJO"), ("ROJO", "VERDE"),
        ("VERDE", "VIOLETA"), ("AZUL", "AMARILLO"), ("AMARILLO", "AZUL"), ("ROJO", "VIOLETA"), ("VIOLETA", "VERDE"), ("AZUL", "ROJO")]
T_EASY = TH + .2
D_EASY = .95
T_MID = T_EASY + len(EASY) * D_EASY          # cartel "ahora en serio"
T_HARD = T_MID + 1.7
DUR_H = [1.05, 1.0, .95, .9, .85, .8, .75, .7, .66, .62, .58, .55]
starts, t = [], T_HARD
for d in DUR_H:
    starts.append(round(t, 3)); t += d
TR = round(t, 3)                              # remate
D = round(TR + 7.4, 3)

words = "".join(f'<div class="w" id="e{k}" style="color:{COL[ink]}">{w}</div>' for k, (w, ink) in enumerate(EASY))
words += "".join(f'<div class="w" id="w{k}" style="color:{COL[ink]}">{w}</div>' for k, (w, ink) in enumerate(HARD))
body = f"""
<div id="bg" class="clip" data-start="0" data-duration="{D}" data-track-index="0"><div id="glow"></div></div>
<div id="ui" class="clip" data-start="0" data-duration="{D}" data-track-index="2">
  <div id="hook"><div class="hl">DECÍ EL COLOR</div><div class="hl no" id="h2"><b>NO LA PALABRA</b></div><div id="hsub">En voz alta. Parece fácil.</div></div>
  <div id="rule">DECÍ EL <b>COLOR</b> DE LAS LETRAS</div>
  <div id="stage">{words}</div>
  <div id="timer"><i id="tbar"></i></div>
  <div id="count">{"".join(f'<span class="cn" id="c{k}">{k + 1} / {len(HARD)}</span>' for k in range(len(HARD)))}</div>
  <div id="mid"><b>FÁCIL, ¿NO?</b><span>Ahora en serio.</span></div>
  <div id="q"><b>¿TE TRABASTE?</b></div>
  <div id="exp"><b>TU CEREBRO <i>LEE SOLO</i>,</b><b>AUNQUE NO QUIERAS</b><span>EFECTO STROOP · 1935</span></div>
  <div id="cta"><b>MANDÁSELO A ALGUIEN</b><span>y que lo diga en voz alta</span></div>
</div>
<div id="hdr" class="clip" data-start="0" data-duration="{D}" data-track-index="3"><img src="assets/mark-white.svg" alt=""/><span class="h">tobdev.ia</span><span class="d">BUG DEL CEREBRO · 03</span></div>
<div id="prog"></div>
"""

css = f"""
#bg{{background:{NAVY}}} #glow{{position:absolute;left:-200px;top:300px;width:1480px;height:1300px;background:radial-gradient(circle,rgba(91,111,228,.28),rgba(91,111,228,0) 62%)}}
#hook{{position:absolute;left:0;right:0;top:590px;text-align:center}}
.hl{{font-family:"Archivo Black";font-size:92px;line-height:1.04;color:{CREAM};letter-spacing:-.02em}}
.hl.no{{margin-top:26px}} .hl.no b{{display:inline-block;font-weight:400;font-size:78px;line-height:1;background:#FF3B30;color:#fff;padding:16px 30px 8px;border-radius:26px;transform:rotate(-3deg)}}
#hsub{{margin-top:56px;font-family:"Space Grotesk";font-weight:700;font-size:50px;color:{CREAM};opacity:0}}
#rule{{position:absolute;left:100px;right:100px;top:560px;text-align:center;font-family:"JetBrains Mono";font-weight:700;font-size:34px;letter-spacing:.06em;color:#9AA3C7;opacity:0}}
#rule b{{color:{CREAM}}}
#stage{{position:absolute;left:0;right:0;top:800px;height:320px}}
.w{{position:absolute;left:0;right:0;top:0;text-align:center;font-family:"Archivo Black";font-size:190px;line-height:320px;letter-spacing:-.03em;opacity:0}}
#timer{{position:absolute;left:240px;right:240px;top:1190px;height:22px;border-radius:11px;background:#1B2340;overflow:hidden;opacity:0}}
#tbar{{position:absolute;left:0;top:0;bottom:0;width:100%;background:{CREAM};border-radius:11px;transform-origin:0 50%}}
#count{{position:absolute;left:0;right:0;top:1250px;height:60px;font-family:"JetBrains Mono";font-weight:700;font-size:40px;color:#9AA3C7;opacity:0}}
.cn{{position:absolute;left:0;right:0;text-align:center;opacity:0}}
#mid{{position:absolute;left:0;right:0;top:790px;text-align:center;opacity:0}}
#mid b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:120px;color:{CREAM}}} #mid span{{display:block;margin-top:14px;font-family:"Space Grotesk";font-weight:700;font-size:60px;color:#FFD400}}
#q{{position:absolute;left:0;right:0;top:600px;text-align:center;opacity:0}}
#q b{{display:inline-block;font-family:"Archivo Black";font-weight:400;font-size:84px;line-height:1.04;color:#fff;background:#FF3B30;padding:16px 34px 6px;border-radius:26px;transform:rotate(-2deg)}}
#exp{{position:absolute;left:100px;right:100px;top:830px;text-align:center;background:#111A33;border:7px solid {CREAM};border-radius:36px;padding:44px 16px 38px;opacity:0}}
#exp b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:58px;line-height:1.18;color:{CREAM}}} #exp i{{font-style:normal;color:#FFD400}}
#exp span{{display:block;margin-top:22px;font-family:"JetBrains Mono";font-weight:700;font-size:28px;letter-spacing:.1em;color:#9AA3C7}}
#cta{{position:absolute;left:100px;right:100px;top:1240px;text-align:center;background:#FF3B30;border-radius:36px;padding:38px 20px 34px;opacity:0}}
#cta b{{display:block;font-family:"Archivo Black";font-weight:400;font-size:62px;line-height:1.1;color:#fff}} #cta span{{display:block;margin-top:10px;font-family:"Space Grotesk";font-weight:700;font-size:44px;color:#fff}}
#hdr{{position:absolute;left:100px;right:auto;top:128px;bottom:auto;height:64px;display:flex;align-items:center;gap:14px;background:rgba(17,26,51,.95);border-radius:32px;padding:0 26px;width:880px}}
#hdr img{{height:34px}} #hdr .h{{font-family:"Space Grotesk";font-weight:700;font-size:30px;color:#fff}} #hdr .d{{margin-left:auto;font-family:"JetBrains Mono";font-weight:700;font-size:23px;letter-spacing:.14em;color:#B9C1E0}}
#prog{{position:absolute;left:0;bottom:0;width:100%;height:8px;background:linear-gradient(90deg,#5B6FE4,#11BFD6);transform-origin:0 50%;z-index:9}}
"""

js = f"""
const TH={TH}, TE={T_EASY}, DE={D_EASY}, TM={T_MID}, TR={TR}, ST={starts}, DH={DUR_H};
F("#prog", {{scaleX:0}}, {{scaleX:1, duration:D, ease:"none"}}, 0);
F("#hook", {{scale:1.07, transformOrigin:"50% 40%"}}, {{scale:1, transformOrigin:"50% 40%", duration:.5, ease:"back.out(2.4)"}}, 0);
F("#h2", {{scale:1, rotation:0}}, {{scale:1.1, rotation:-2, duration:.12, yoyo:true, repeat:1, ease:"power2.out"}}, .55);
F("#hook", {{x:0}}, {{x:12, duration:.05, yoyo:true, repeat:5}}, .6);
F("#hsub", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, 1.1);
F("#hook", {{y:0, opacity:1}}, {{y:-240, opacity:0, duration:.28, ease:"power2.in"}}, TH-.3);
F("#rule", {{opacity:0}}, {{opacity:1, duration:.3}}, TH);
const word = (sel, t, d) => {{ F(sel, {{opacity:0, scale:.7}}, {{opacity:1, scale:1, duration:.12, ease:"back.out(2.5)"}}, t); F(sel, {{opacity:1}}, {{opacity:0, duration:.06}}, t+d-.07); }};
for (let k=0;k<{len(EASY)};k++) word("#e"+k, TE+k*DE, DE);
F("#mid", {{opacity:0, scale:.8}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, TM+.05);
F("#mid", {{opacity:1}}, {{opacity:0, duration:.2}}, TM+1.45);
F("#timer", {{opacity:0}}, {{opacity:1, duration:.2}}, ST[0]-.2); F("#count", {{opacity:0}}, {{opacity:1, duration:.2}}, ST[0]-.2);
ST.forEach((t, k) => {{ word("#w"+k, t, DH[k]); F("#tbar", {{scaleX:1}}, {{scaleX:0, duration:DH[k]-.04, ease:"none"}}, t);
  F("#c"+k, {{opacity:0}}, {{opacity:1, duration:.01}}, t-.02); if (k < ST.length-1) F("#c"+k, {{opacity:1}}, {{opacity:0, duration:.01}}, ST[k+1]-.03); }});
F("#timer", {{opacity:1}}, {{opacity:0, duration:.15}}, TR); F("#count", {{opacity:1}}, {{opacity:0, duration:.15}}, TR); F("#rule", {{opacity:1}}, {{opacity:0, duration:.15}}, TR);
F("#q", {{opacity:0, scale:1.8}}, {{opacity:1, scale:1, duration:.25, ease:"power4.in"}}, TR+.15);
F("#exp", {{opacity:0, y:50}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, TR+1.7);
F("#cta", {{opacity:0, y:70, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.4, ease:"back.out(1.6)"}}, TR+3.9);
F("#cta", {{scale:1}}, {{scale:1.04, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, TR+4.5);
"""

sfx = [{"t": 0, "tipo": "whoosh_bajo", "vol": .9}, {"t": .02, "tipo": "golpe", "vol": .7}, {"t": .55, "tipo": "sello", "vol": .9}, {"t": TH - .3, "tipo": "whoosh", "vol": .7}]
sfx += [{"t": T_EASY + k * D_EASY, "tipo": "pop", "vol": .7, "arg": 440 + k * 60} for k in range(len(EASY))]
sfx += [{"t": T_MID + .05, "tipo": "ding", "vol": .8}, {"t": T_HARD - .9, "tipo": "riser", "vol": .6}]
sfx += [{"t": s, "tipo": "tic", "vol": .7 + k * .02, "arg": 1500 + k * 70} for k, s in enumerate(starts)]
sfx += [{"t": TR + .15, "tipo": "sello", "vol": 1}, {"t": TR + .15, "tipo": "caida", "vol": .7}, {"t": TR + 1.7, "tipo": "swish", "vol": .6}, {"t": TR + 3.9, "tipo": "notif", "vol": .9}]

CAPTION = """Decí el color, no la palabra. En voz alta. Parece fácil.

Si te trabaste, no sos vos: es el efecto Stroop. Leer es tan automático que tu cerebro lee la palabra aunque no quieras, y esa lectura choca con el color que estás tratando de decir. Por eso tardás más y te equivocás.

Lo publicó el psicólogo John Ridley Stroop en 1935 y es uno de los experimentos más repetidos de la historia de la psicología.

Dato que no entró en el video: el test original no era en una pantalla. Eran láminas con 100 palabras y se medía cuánto tardaba cada persona en decir todos los colores.

¿Hasta qué número llegaste sin trabarte? Comentalo.

Mandáselo a alguien y que lo diga en voz alta.

Video hecho con código.

#cerebro #psicologia #desafio #atencion #curiosidades #neurociencia #experimento"""

if __name__ == "__main__":
    work = sys.argv[1]
    build(work, body, css, js, D, musica="urgente", escenas=[0, TH, T_MID, T_HARD, TR], sfx=sfx, musica_vol=.5, sfx_vol=.8)
    if "--render" in sys.argv:
        render(work, sys.argv[sys.argv.index("--render") + 1])
    else:
        snapshot(work, [0.0, 1.5, T_EASY + .4, T_MID + .6, starts[0] + .4, starts[5] + .3, starts[11] + .3, TR + .8, TR + 3.0, D - .5])
