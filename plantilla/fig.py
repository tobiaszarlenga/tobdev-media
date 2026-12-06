"""Personajes y ayudas de animación para escenas `ilustracion` (v3.1). Uso: from fig import *

- `Fig`: personaje plano articulado (genérico: nunca alguien real). Se dibuja con `.svg(x, y)` (x, y = pies) y se anima con
  métodos que devuelven JS para `anim`: walk, arm, wave, point, talk, blink, nod, no, look, jump, surprise, idle, shrug.
- `Sc`: arma un beat juntando animación (`a`), efectos de sonido (`s`) y cues por palabra (`cue`).
- Tiempos: `T0` (arranque de la escena), `T1` (final), `sc.cue("palabra")`; se les suma o resta segundos: `T0 + .3`.
- Utilería: bubble_icon, sneaker, mic, cloud, tree, door, lamp, building, bench, router, magnifier, envelope, cam().
Todo en coordenadas del SVG 1080x1920. Lo que aparece más tarde nace con opacity 0 (el motor no aplica el estado inicial).
"""
import math
from ilu import R, C, E, P, L, G, T, _a  # noqa: F401

SKIN = {"clara": "#F6CDA8", "media": "#E3A977", "trigo": "#C98B5E", "oscura": "#8A5A3C", "palida": "#FBDCC4"}


class Tm:
    """Momento relativo a la escena: sirve igual para el JS de la animación y para los efectos de sonido."""
    def __init__(self, ref, off=0.0): self.ref, self.off = ref, off
    def __add__(self, x): return Tm(self.ref, self.off + x)
    def __sub__(self, x): return Tm(self.ref, self.off - x)
    @property
    def js(self):
        base = {"t0": "c.t0", "t1": "c.t1"}.get(self.ref, f"cue({self.ref})")
        return f"({base}{self.off:+.3f})"
    def __str__(self): return self.js
    __repr__ = __str__


T0, T1 = Tm("t0"), Tm("t1")


def _t(t): return t.js if isinstance(t, Tm) else str(t)


class Sc:
    """Un beat `ilustracion`: sc.a(js), sc.s(tipo, t, vol), sc.cue(palabra) -> Tm, sc.beat(texto, svg)."""
    def __init__(self): self.js, self.fx, self.en = [], [], []
    def a(self, *code):
        self.js += [c for c in code if c]; return self
    def s(self, tipo, t=T0, vol=1.0, arg=None):
        self.fx.append([tipo, t.ref, round(t.off, 3), vol] + ([arg] if arg is not None else [])); return self
    def cue(self, word):
        if word not in self.en: self.en.append(word)
        return Tm(self.en.index(word))
    def beat(self, texto, svg_code, **kw):
        e = {"tipo": "ilustracion", "html": svg_code, "anim": "\n".join(self.js), "en": list(self.en), "pantalla": "completa", "sfx": self.fx}
        e.update(kw)
        return {"texto": texto, "escena": e}


def F(sel, frm, to, t):
    return f'F(id+"{sel}", {{{frm}}}, {{{to}}}, {_t(t)});'


def show(sel, t, d=.3, dy=40, dx=0, ease="power3.out"):
    return F(sel, f"opacity:0, x:{dx}, y:{dy}", f'opacity:1, x:0, y:0, duration:{d}, ease:"{ease}"', t)


def hide(sel, t, d=.2, dy=0):
    return F(sel, "opacity:1, y:0", f"opacity:0, y:{dy}, duration:{d}", t)


def pop(sel, t, d=.35, k=.4, ease="back.out(2)"):
    return F(sel, f'opacity:0, scale:{k}, transformOrigin:"50% 50%"', f'opacity:1, scale:1, duration:{d}, ease:"{ease}"', t)


def slam(sel, t, d=.22, k=2.4, rot=8):
    """Sello / golpe: entra grande y cae."""
    return F(sel, f'opacity:0, scale:{k}, rotation:{rot}, transformOrigin:"50% 50%"', f'opacity:1, scale:1, rotation:0, duration:{d}, ease:"power4.in"', t)


def setv(sel, props, t):
    """Cambio instantáneo (corte)."""
    return f'tl.set(id+"{sel}", {{{props}}}, {_t(t)});'


def shake(sel, t, n=5, a=10, d=.05):
    return F(sel, "x:0", f"x:{a}, duration:{d}, yoyo:true, repeat:{n if n % 2 else n + 1}", t)


def pulse(sel, t, n=2, k=1.1, d=.16):
    return F(sel, 'scale:1, transformOrigin:"50% 50%"', f'scale:{k}, duration:{d}, yoyo:true, repeat:{n * 2 - 1}, ease:"sine.inOut"', t)


def cam(body, cid="cam"):
    """Envuelve la escena en un grupo de cámara (`-cam`: zoom y paneo; `-cams`: temblores)."""
    return f'<g id="{{id}}-{cid}"><g id="{{id}}-{cid}s">{body}</g></g>'


class Cam:
    """Cámara de una escena envuelta con cam(): encuadres sin saltos. `to(t, d, k, px, py)` lleva el punto (px, py) del dibujo
    al centro útil de la pantalla (540, cy) con zoom k. El fondo tiene que sobrar (scene() lo pasa 200 px por lado)."""
    def __init__(self, k=1.0, px=540, py=1000, cid="cam", cy=1000):
        self.cid, self.cy, self.k, self.px, self.py = cid, cy, k, px, py

    def _st(self, k, px, py):
        return f'scale:{k}, x:{round(-(px - 540) * k, 1)}, y:{round(self.cy - 960 - (py - 960) * k, 1)}, svgOrigin:"540 960"'

    def to(self, t, d, k=None, px=None, py=None, ease="power3.inOut"):
        k = self.k if k is None else k; px = self.px if px is None else px; py = self.py if py is None else py
        js = F("-" + self.cid, self._st(self.k, self.px, self.py), self._st(k, px, py) + f', duration:{d}, ease:"{ease}"', t)
        self.k, self.px, self.py = k, px, py
        return js

    def drift(self, t, d, dk=.05, dx=0, dy=0):
        return self.to(t, d, round(self.k + dk, 3), self.px + dx, self.py + dy, "none")

    def shake(self, t, n=5, a=12):
        return F("-" + self.cid + "s", "x:0, y:0", f"x:{a}, y:{-a * .6:.1f}, duration:.05, yoyo:true, repeat:{n if n % 2 else n + 1}", t)


def bokeh(n=7, color="#7C8BFF", y0=520, y1=1700):
    """Luces desenfocadas de fondo que flotan (profundidad). Animar con bokeh_anim(n)."""
    return "".join(C(90 + (k * 397) % 900, y0 + (k * 613) % (y1 - y0), 26 + (k * 29) % 54, color, id=f"{{id}}-bk{k}", opacity=round(.05 + (k % 3) * .03, 2)) for k in range(n))


def bokeh_anim(n=7):
    return "".join(F(f"-bk{k}", "x:0, y:0", f'x:{(-1) ** k * (30 + k * 9)}, y:{-70 - k * 14}, duration:{4 + k * .7:.1f}, yoyo:true, repeat:5, ease:"sine.inOut"', T0) for k in range(n))


def zoom(t, d, k0=1.0, k1=1.12, cx=540, cy=960, ease="sine.inOut", cid="cam", x0=0, y0=0, x1=0, y1=0):
    mv = bool(x0 or y0 or x1 or y1)  # sin x/y cuando no hay paneo, así un shake() de la cámara no pelea con el zoom
    return F("-" + cid, f'scale:{k0}, ' + (f'x:{x0}, y:{y0}, ' if mv else '') + f'svgOrigin:"{cx} {cy}"',
             f'scale:{k1}, ' + (f'x:{x1}, y:{y1}, ' if mv else '') + f'svgOrigin:"{cx} {cy}", duration:{d}, ease:"{ease}"', t)


class Fig:
    """Personaje plano articulado. Coordenadas locales: (0, 0) = pies; mide ~590 px con s=1."""
    SH, EL, HIP, NECK = (70, -420), (70, -322), (30, -236), (0, -462)

    def __init__(self, name, skin="clara", hair="#2B2118", top="#3B82F6", bottom="#27324A", shoes="#151A26", pelo="corto",
                 ropa="lisa", manga="larga", s=1.0, extra=(), hat=None, detalle=None):
        self.n, self.skin, self.hair, self.top, self.bottom, self.shoes = name, SKIN.get(skin, skin), hair, top, bottom, shoes
        self.pelo, self.ropa, self.manga, self.s, self.extra, self.hat = pelo, ropa, manga, s, set(extra), hat
        self.det = detalle or _shade(top, -.18)
        self.ang = {"aR": 0, "fR": 0, "aL": 0, "fL": 0, "h": 0}
        self.prop = {"R": "", "L": ""}
        self.pos = (0, 0); self.flip = False

    # ---------- dibujo ----------
    def hold(self, svg_code, hand="R"):
        """Objeto en la mano (coordenadas locales; la mano derecha está en (70, -226))."""
        self.prop[hand] = svg_code; return self

    def _arm(self, side):
        sx = 1 if side == "R" else -1
        x, (ys, ye, yh) = 70 * sx, (-420, -322, -226)
        fore = self.top if self.manga == "larga" else self.skin
        cuff = L(x, yh + 14, x, yh + 22, self.det, 42) if self.manga == "larga" and self.ropa in ("traje", "bata", "cardigan") else ""
        return (f'<g id="{{id}}-{self.n}-a{side}">' + L(x, ys, x, ye, self.top, 42)
                + f'<g id="{{id}}-{self.n}-f{side}">' + L(x, ye, x, yh, fore, 40) + cuff + C(x, yh + 4, 23, self.skin)
                + f'<g id="{{id}}-{self.n}-p{side}">{self.prop[side]}</g></g></g>')

    def _leg(self, side):
        x = 30 if side == "R" else -30
        return (f'<g id="{{id}}-{self.n}-l{side}">' + L(x, -236, x, -34, self.bottom, 54)
                + P(f"M{x - 30} -8 Q{x - 32} -44 {x - 2} -44 L{x + 30} -40 Q{x + 62} -34 {x + 62} -8 Z", self.shoes) + '</g>')

    def _torso(self):
        t, d = self.top, self.det
        base = P("M-78 -404 Q-78 -446 -36 -446 L36 -446 Q78 -446 78 -404 L72 -232 Q72 -212 52 -212 L-52 -212 Q-72 -212 -72 -232 Z", t)
        extra = ""
        if self.ropa == "capucha":
            extra = (P("M-52 -448 Q0 -410 52 -448 Q40 -472 0 -474 Q-40 -472 -52 -448 Z", d) + R(-34, -300, 68, 46, 18, d)
                     + L(-12, -440, -14, -396, "#fff", 5, opacity=.8) + L(12, -440, 14, -396, "#fff", 5, opacity=.8))
        elif self.ropa == "traje":
            extra = (P("M-20 -446 L0 -410 L20 -446 Z", "#fff") + P("M-36 -446 L-20 -446 L0 -410 L-12 -330 Z", d) + P("M36 -446 L20 -446 L0 -410 L12 -330 Z", d)
                     + P("M-7 -412 L7 -412 L10 -330 L0 -316 L-10 -330 Z", "#D92D3A"))
        elif self.ropa == "bata":
            base = P("M-80 -404 Q-80 -446 -36 -446 L36 -446 Q80 -446 80 -404 L84 -150 L-84 -150 Z", t)
            extra = (P("M-18 -446 L0 -404 L18 -446 Z", "#7FB7E6") + L(0, -404, 0, -152, d, 4) + R(-62, -300, 40, 44, 6, "none", stroke=d, stroke_width=4)
                     + L(-54, -306, -54, -280, "#2563EB", 5))
        elif self.ropa == "rayas":
            extra = "".join(R(-76, y, 152, 20, 0, d) for y in (-400, -352, -304, -256))
            extra = f'<clipPath id="{{id}}-{self.n}-tc">{P("M-78 -404 Q-78 -446 -36 -446 L36 -446 Q78 -446 78 -404 L72 -232 Q72 -212 52 -212 L-52 -212 Q-72 -212 -72 -232 Z", "#000")}</clipPath><g clip-path="url(#{{id}}-{self.n}-tc)">{extra}</g>'
        elif self.ropa == "overol":
            extra = (R(-46, -360, 92, 150, 14, self.bottom) + L(-34, -446, -34, -352, self.bottom, 16) + L(34, -446, 34, -352, self.bottom, 16)
                     + C(-34, -352, 7, "#FACC15") + C(34, -352, 7, "#FACC15"))
        elif self.ropa == "cardigan":
            extra = (P("M-22 -446 L0 -380 L22 -446 Z", "#F8FAFC") + L(0, -380, 0, -214, d, 5) + "".join(C(10, y, 5, d) for y in (-350, -310, -270)))
        elif self.ropa == "remera":
            extra = P("M-26 -446 Q0 -424 26 -446 Z", self.skin)
        return base + extra

    def _head(self):
        sk, hr = self.skin, self.hair
        back = front = ""
        if self.pelo == "largo":
            back = P("M-72 -534 C-82 -618 82 -618 72 -534 L78 -428 C44 -414 -44 -414 -78 -428 Z", hr)
            front = P("M-66 -532 C-54 -604 44 -606 66 -532 C40 -566 -6 -574 -66 -532 Z", hr)
        elif self.pelo == "rulos":
            front = "".join(C(x, y, r, hr) for x, y, r in ((-52, -560, 26), (-22, -584, 28), (16, -588, 28), (48, -566, 26), (-66, -530, 20), (64, -536, 20)))
        elif self.pelo == "colita":
            back = C(-74, -512, 26, hr) + C(-92, -478, 18, hr)
            front = P("M-66 -524 C-72 -596 -18 -604 8 -600 C52 -598 74 -562 66 -522 C58 -552 38 -564 12 -562 C-16 -560 -42 -554 -54 -532 Z", hr)
        elif self.pelo == "calvo":
            front = P("M-62 -540 C-66 -556 -60 -566 -54 -572 C-56 -556 -56 -548 -62 -540 Z", hr) + P("M62 -540 C66 -556 60 -566 54 -572 C56 -556 56 -548 62 -540 Z", hr)
        elif self.pelo == "canas":
            front = P("M-66 -520 C-74 -590 -24 -602 4 -598 C50 -598 74 -566 66 -518 C60 -546 44 -556 30 -556 C10 -574 -30 -570 -50 -540 C-56 -532 -62 -522 -66 -520 Z", hr)
        else:  # corto
            front = P("M-66 -524 C-72 -596 -18 -604 8 -600 C52 -598 74 -562 66 -522 C58 -552 38 -564 12 -562 C-16 -560 -42 -554 -54 -532 C-58 -526 -62 -520 -66 -524 Z", hr)
        hat = ""
        if self.hat:
            hat = P("M-68 -548 C-68 -612 68 -612 68 -548 Z", self.hat) + P("M30 -556 L104 -552 Q112 -544 104 -538 L30 -540 Z", _shade(self.hat, -.2))
        eyes = (f'<g id="{{id}}-{self.n}-eyes">' + C(-16, -526, 7.5, "#1B1B24") + C(30, -526, 7.5, "#1B1B24")
                + C(-13.5, -528.5, 2.4, "#fff") + C(32.5, -528.5, 2.4, "#fff") + '</g>')
        brows = (f'<g id="{{id}}-{self.n}-br">' + L(-26, -546, -6, -548, _shade(hr, -.1) if self.pelo != "canas" else "#8A8F99", 5)
                 + L(20, -548, 40, -546, _shade(hr, -.1) if self.pelo != "canas" else "#8A8F99", 5) + '</g>')
        mouth = (P("M-6 -492 Q8 -480 24 -492", id=f"{{id}}-{self.n}-sm", stroke="#1B1B24", stroke_width=5, stroke_linecap="round")
                 + E(9, -488, 12, 10, "#3A1418", id=f"{{id}}-{self.n}-mo", opacity=0))
        glasses = ""
        if "anteojos" in self.extra:
            glasses = (C(-16, -526, 17, "none", stroke="#1B1B24", stroke_width=4.5) + C(30, -526, 17, "none", stroke="#1B1B24", stroke_width=4.5)
                       + L(1, -526, 13, -526, "#1B1B24", 4.5) + L(-33, -528, -62, -534, "#1B1B24", 4.5))
        beard = P("M-44 -506 Q-40 -452 8 -450 Q52 -452 56 -506 Q40 -474 8 -474 Q-26 -474 -44 -506 Z", _shade(hr, .05)) if "barba" in self.extra else ""
        bigote = P("M-8 -500 Q8 -510 26 -500 Q8 -496 -8 -500 Z", hr) if "bigote" in self.extra else ""
        ear = C(-62, -518, 12, _shade(sk, -.08))
        cheek = C(44, -504, 10, "#F28B82", opacity=.35)
        phones = (P("M-66 -530 A66 66 0 0 1 66 -530", stroke="#111827", stroke_width=9) + R(-80, -540, 22, 44, 9, "#111827")) if "auriculares" in self.extra else ""
        return (back + f'<g id="{{id}}-{self.n}-h">' + R(-17, -470, 34, 36, 10, _shade(sk, -.1)) + ear + C(0, -522, 64, sk) + cheek + beard + front + hat
                + brows + eyes + glasses + bigote + mouth + phones + '</g>')

    def svg(self, x, y, flip=False, op=None, shadow=True):
        self.pos, self.flip = (x, y), flip
        sx = -self.s if flip else self.s
        mochila = R(-104, -436, 54, 150, 22, "#F97316") + R(-98, -380, 40, 50, 10, "#EA580C") if "mochila" in self.extra else ""
        body = (self._arm("L") + mochila + self._leg("L") + self._leg("R") + f'<g id="{{id}}-{self.n}-t">{self._torso()}</g>' + self._head() + self._arm("R"))
        sh = E(x, y + 4, 96 * self.s, 16 * self.s, "#000", opacity=.16, id=f"{{id}}-{self.n}-sh") if shadow else ""
        o = f' opacity="{op}"' if op is not None else ""
        return (f'<g id="{{id}}-{self.n}"{o}>{sh}<g transform="translate({x:g} {y:g}) scale({sx:g} {self.s:g})">'
                f'<g id="{{id}}-{self.n}-b">{body}</g></g></g>')

    # ---------- animación (devuelven JS) ----------
    def _f(self, part, frm, to, t): return F(f"-{self.n}-{part}" if part else f"-{self.n}", frm, to, t)

    def _rot(self, part, a, t, d, origin, ease="back.out(1.5)"):
        a0 = self.ang.get(part, 0); self.ang[part] = a
        return self._f(part, f'rotation:{a0}, svgOrigin:"{origin[0]} {origin[1]}"', f'rotation:{a}, svgOrigin:"{origin[0]} {origin[1]}", duration:{d}, ease:"{ease}"', t)

    def arm(self, t, up=0, bend=0, side="R", d=.35, ease="back.out(1.5)"):
        """Brazo: `up` grados hacia adelante/arriba (0 colgando, 90 horizontal, 170 arriba), `bend` flexión del codo."""
        sx = 1 if side == "R" else -1
        return (self._rot("a" + side, -up, t, d, (70 * sx, -420), ease) + self._rot("f" + side, -bend, t, d, (70 * sx, -322), ease))

    def arms_up(self, t, d=.3): return self.arm(t, 165, 10, "R", d) + self.arm(t, 165, 10, "L", d)
    def rest(self, t, d=.3): return self.arm(t, 0, 0, "R", d, "power2.out") + self.arm(t, 0, 0, "L", d, "power2.out")

    def wave(self, t, n=3, side="R"):
        sx = 1 if side == "R" else -1
        js = self.arm(t, 150, 30, side, .25)
        js += self._f("f" + side, f'rotation:-30, svgOrigin:"{70 * sx} -322"', f'rotation:-75, svgOrigin:"{70 * sx} -322", duration:.16, yoyo:true, repeat:{n * 2 - 1}, ease:"sine.inOut"', t + .25)
        return js

    def point(self, t, up=85, side="R", d=.3): return self.arm(t, up, 0, side, d)

    def shrug(self, t, d=.25):
        js = self.arm(t, 38, 96, "R", d) + self.arm(t, 38, 96, "L", d)
        js += self._f("t", "y:0", "y:-10, duration:.2, yoyo:true, repeat:1", t)
        return js

    def typing(self, t, dur):
        n = max(2, int(dur / .12)); n += n % 2
        return (self.arm(t, 40, 70, "R", .2) + self.arm(t, 40, 70, "L", .2)
                + self._f("fR", 'rotation:-70, svgOrigin:"70 -322"', f'rotation:-58, svgOrigin:"70 -322", duration:.06, yoyo:true, repeat:{n}', t + .2)
                + self._f("fL", 'rotation:-58, svgOrigin:"-70 -322"', f'rotation:-70, svgOrigin:"-70 -322", duration:.06, yoyo:true, repeat:{n}', t + .23))

    def talk(self, t, dur, nod=True):
        n = max(2, int(dur / .15)); n += (n + 1) % 2
        js = (self._f("sm", "opacity:1", "opacity:0, duration:.01", t) + self._f("mo", "opacity:0", "opacity:1, duration:.01", t)
              + self._f("mo", 'scaleY:.25, transformOrigin:"50% 50%"', f'scaleY:1, duration:.075, yoyo:true, repeat:{n}, ease:"sine.inOut"', t)
              + self._f("mo", "opacity:1", "opacity:0, duration:.01", t + dur) + self._f("sm", "opacity:0", "opacity:1, duration:.01", t + dur))
        if nod:
            js += self._f("h", 'rotation:0, svgOrigin:"0 -462"', f'rotation:4, svgOrigin:"0 -462", duration:.3, yoyo:true, repeat:{max(1, int(dur / .3) | 1)}, ease:"sine.inOut"', t)
        return js

    def blink(self, *ts):
        return "".join(self._f("eyes", 'scaleY:1, transformOrigin:"50% 50%"', 'scaleY:.1, duration:.06, yoyo:true, repeat:1', t) for t in ts)

    def look(self, t, dx=6, dy=0, d=.2): return self._f("eyes", "x:0, y:0", f"x:{dx}, y:{dy}, duration:{d}", t)

    def head(self, t, a, d=.25): return self._rot("h", a, t, d, (0, -462), "power2.out")

    def nod(self, t, n=2):
        return self._f("h", 'rotation:0, svgOrigin:"0 -462"', f'rotation:9, svgOrigin:"0 -462", duration:.14, yoyo:true, repeat:{n * 2 - 1}, ease:"sine.inOut"', t)

    def no(self, t, n=2):
        return self._f("h", "x:0", f'x:9, duration:.11, yoyo:true, repeat:{n * 2 + 1}, ease:"sine.inOut"', t)

    def surprise(self, t):
        return (self._f("br", "y:0", "y:-12, duration:.15", t) + self._f("eyes", 'scale:1, transformOrigin:"50% 50%"', "scale:1.35, duration:.15", t)
                + self._f("sm", "opacity:1", "opacity:0, duration:.01", t) + self._f("mo", "opacity:0", "opacity:1, duration:.01", t)
                + self._f("b", "y:0", 'y:-26, duration:.14, yoyo:true, repeat:1, ease:"power2.out"', t))

    def calm(self, t):
        return (self._f("br", "y:-12", "y:0, duration:.2", t) + self._f("eyes", 'scale:1.35, transformOrigin:"50% 50%"', "scale:1, duration:.2", t)
                + self._f("mo", "opacity:1", "opacity:0, duration:.01", t) + self._f("sm", "opacity:0", "opacity:1, duration:.01", t))

    def jump(self, t, h=60, n=1):
        return self._f("b", "y:0", f'y:{-h}, duration:.18, yoyo:true, repeat:{n * 2 - 1}, ease:"power2.out"', t)

    def idle(self, t, dur):
        n = max(1, int(dur / 1.4)) | 1
        return self._f("t", 'scaleY:1, svgOrigin:"0 -212"', f'scaleY:1.025, svgOrigin:"0 -212", duration:1.4, yoyo:true, repeat:{n}, ease:"sine.inOut"', t)

    def walk(self, t, dur, dx, x0=0, arms=True, step=.26):
        """Camina `dx` px desde el desplazamiento `x0` (con dx=0 camina en el lugar). Las piernas terminan derechas."""
        n = max(2, int(dur / step)); n += n % 2
        st = dur / (n + 1)
        js = ""
        if dx or x0:
            js += self._f("", f"x:{x0}", f'x:{x0 + dx}, duration:{dur}, ease:"none"', t)
        js += self._f("lR", 'rotation:24, svgOrigin:"30 -236"', f'rotation:-24, svgOrigin:"30 -236", duration:{st:.3f}, yoyo:true, repeat:{n}, ease:"sine.inOut"', t)
        js += self._f("lL", 'rotation:-24, svgOrigin:"-30 -236"', f'rotation:24, svgOrigin:"-30 -236", duration:{st:.3f}, yoyo:true, repeat:{n}, ease:"sine.inOut"', t)
        js += self._f("b", "y:0", f'y:-9, duration:{st / 2:.3f}, yoyo:true, repeat:{2 * n + 1}, ease:"sine.inOut"', t)
        js += self._f("lR", 'rotation:-24, svgOrigin:"30 -236"', 'rotation:0, svgOrigin:"30 -236", duration:.14', t + dur)
        js += self._f("lL", 'rotation:24, svgOrigin:"-30 -236"', 'rotation:0, svgOrigin:"-30 -236", duration:.14', t + dur)
        if arms:
            if self.ang["aR"] == 0:
                js += self._f("aR", 'rotation:-20, svgOrigin:"70 -420"', f'rotation:20, svgOrigin:"70 -420", duration:{st:.3f}, yoyo:true, repeat:{n}, ease:"sine.inOut"', t)
                js += self._f("aR", 'rotation:20, svgOrigin:"70 -420"', 'rotation:0, svgOrigin:"70 -420", duration:.14', t + dur)
            if self.ang["aL"] == 0:
                js += self._f("aL", 'rotation:20, svgOrigin:"-70 -420"', f'rotation:-20, svgOrigin:"-70 -420", duration:{st:.3f}, yoyo:true, repeat:{n}, ease:"sine.inOut"', t)
                js += self._f("aL", 'rotation:-20, svgOrigin:"-70 -420"', 'rotation:0, svgOrigin:"-70 -420", duration:.14', t + dur)
        return js

    def fade(self, t, to=1, d=.3): return self._f("", f"opacity:{0 if to else 1}", f"opacity:{to}, duration:{d}", t)


def _shade(hexc, k):
    """Aclara (k>0) u oscurece (k<0) un color hex."""
    h = hexc.lstrip("#")
    if len(h) != 6:
        return hexc
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    f = (lambda v: v + (255 - v) * k) if k > 0 else (lambda v: v * (1 + k))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(f(v)))) for v in (r, g, b))


shade = _shade


# ---------- utilería ----------
def scene(body, defs="", bg="#0B1020"):
    """SVG de escena a pantalla completa (el fondo se pasa un poco para aguantar movimientos de cámara)."""
    return (f'<svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"><defs>'
            f'<filter id="{{id}}-sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#000" flood-opacity=".35"/></filter>'
            f'<filter id="{{id}}-sh2" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000" flood-opacity=".28"/></filter>'
            f'<filter id="{{id}}-blur"><feGaussianBlur stdDeviation="14"/></filter>'
            f'{defs}</defs><rect x="-200" y="-200" width="1480" height="2320" fill="{bg}"/>{body}</svg>')


def grad(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{{id}}-{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>'


def rgrad(gid, color, a0=.6, a1=0):
    return (f'<radialGradient id="{{id}}-{gid}"><stop offset="0" stop-color="{color}" stop-opacity="{a0}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="{a1}"/></radialGradient>')


def txt(x, y, s, size=60, fill="#fff", font="Archivo Black", anchor="middle", tid="", op=None, weight=400, ls="-.01em", extra=""):
    i = f' id="{{id}}-{tid}"' if tid else ""
    o = f' opacity="{op}"' if op is not None else ""
    return (f'<text{i} x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="{font}, FreeSans, sans-serif" letter-spacing="{ls}"{o}{extra}>{s}</text>')


def pill(cx, cy, w, h, s, fill="#fff", ink="#0B1020", size=40, pid="", op=None, font="Archivo Black", stroke=None, sw=0):
    o = f' opacity="{op}"' if op is not None else ""
    i = f' id="{{id}}-{pid}"' if pid else ""
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<g{i}{o}><rect x="{cx - w / 2:g}" y="{cy - h / 2:g}" width="{w}" height="{h}" rx="{h / 2:g}" fill="{fill}"{st}/>'
            + txt(cx, cy + size * .36, s, size, ink, font) + '</g>')


def sneaker(cx, cy, s=1.0, color="#FF4D4D", sole="#fff", sid=""):
    """Zapatilla de perfil (dibujo propio, sin marca)."""
    i = f' id="{{id}}-{sid}"' if sid else ""
    return (f'<g{i} transform="translate({cx:g} {cy:g}) scale({s:g})">'
            + P("M-120 20 Q-124 -40 -96 -62 L-52 -66 Q-30 -20 20 -14 L84 4 Q124 12 124 34 L124 44 L-120 44 Z", color)
            + P("M-124 40 L126 40 Q130 66 110 66 L-108 66 Q-128 66 -124 40 Z", sole)
            + P("M-52 -66 Q-30 -20 20 -14", stroke="#fff", stroke_width=7, stroke_linecap="round")
            + "".join(L(-34 + k * 20, -40 + k * 9, -14 + k * 20, -52 + k * 9, "#fff", 6) for k in range(3))
            + P("M40 6 Q70 0 96 22", stroke=_shade(color, -.25), stroke_width=8, stroke_linecap="round") + '</g>')


def mic(cx, cy, s=1.0, color="#E8ECFF", mid=""):
    i = f' id="{{id}}-{mid}"' if mid else ""
    return (f'<g{i} transform="translate({cx:g} {cy:g}) scale({s:g})">' + R(-22, -62, 44, 80, 22, color)
            + P("M-40 -6 Q-40 42 0 42 Q40 42 40 -6", stroke=color, stroke_width=9, stroke_linecap="round") + L(0, 42, 0, 66, color, 9) + L(-24, 68, 24, 68, color, 9) + '</g>')


def cloud(cx, cy, s=1.0, color="#fff", cid="", op=1):
    i = f' id="{{id}}-{cid}"' if cid else ""
    return (f'<g{i} opacity="{op}" transform="translate({cx:g} {cy:g}) scale({s:g})">' + E(0, 0, 90, 40, color) + C(-44, -18, 42, color) + C(14, -34, 52, color) + C(60, -8, 36, color) + '</g>')


def tree(x, y, s=1.0, leaf="#3FA75A", trunk="#7A4B2A", tid=""):
    i = f' id="{{id}}-{tid}"' if tid else ""
    return (f'<g{i} transform="translate({x:g} {y:g}) scale({s:g})">' + R(-16, -170, 32, 170, 8, trunk)
            + C(0, -250, 110, leaf) + C(-78, -190, 70, leaf) + C(78, -196, 74, leaf) + C(-30, -300, 60, _shade(leaf, .12)) + C(46, -270, 44, _shade(leaf, .12)) + '</g>')


def door(x, y, w=250, h=520, did="door", wood="#B5773F"):
    """Puerta de madera suelta; (x, y) = esquina superior izquierda."""
    return (f'<g id="{{id}}-{did}">' + R(x, y, w, h, 10, wood, stroke=_shade(wood, -.3), stroke_width=8)
            + R(x + 30, y + 34, w - 60, h * .34, 8, _shade(wood, -.12)) + R(x + 30, y + h * .34 + 64, w - 60, h * .46, 8, _shade(wood, -.12))
            + C(x + w - 34, y + h * .52, 13, "#F2C94C", stroke="#9A7B1E", stroke_width=4) + '</g>')


def magnifier(cx, cy, s=1.0, mid="lupa", color="#E8ECFF", op=None):
    o = f' opacity="{op}"' if op is not None else ""
    return (f'<g id="{{id}}-{mid}"{o}><g transform="translate({cx:g} {cy:g}) scale({s:g})">' + L(46, 46, 116, 116, color, 24)
            + C(0, 0, 66, "#9BD3FF", opacity=.22) + C(0, 0, 66, "none", stroke=color, stroke_width=14) + P("M-38 -18 Q-26 -44 0 -48", stroke="#fff", stroke_width=7, stroke_linecap="round", opacity=.8) + '</g></g>')


def envelope(cx, cy, s=1.0, eid="", paper="#F4F0E6", line="#B9B2A0"):
    i = f' id="{{id}}-{eid}"' if eid else ""
    return (f'<g{i}><g transform="translate({cx:g} {cy:g}) scale({s:g})">' + R(-70, -46, 140, 92, 10, paper, stroke=line, stroke_width=5)
            + P("M-70 -40 L0 14 L70 -40", stroke=line, stroke_width=5, stroke_linejoin="round") + '</g></g>')


def router(cx, cy, s=1.0, rid="rt"):
    return (f'<g id="{{id}}-{rid}"><g transform="translate({cx:g} {cy:g}) scale({s:g})">' + L(-50, -20, -66, -90, "#CBD5E1", 9) + L(50, -20, 66, -90, "#CBD5E1", 9)
            + R(-90, -24, 180, 60, 16, "#E2E8F0") + "".join(C(-50 + k * 26, 6, 6, c) for k, c in enumerate(("#22C55E", "#22C55E", "#FACC15"))) + R(30, 0, 40, 10, 5, "#94A3B8") + '</g></g>')


def bubble_tail(x, y, w, h, bid, fill="#fff", tail="left", inner="", op=None, stroke=None):
    """Globo de diálogo con contenido libre (`inner` en coordenadas absolutas)."""
    tx = x + 70 if tail == "left" else x + w - 70
    o = f' opacity="{op}"' if op is not None else ""
    st = f' stroke="{stroke}" stroke-width="6"' if stroke else ""
    return (f'<g id="{{id}}-{bid}"{o}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="{fill}"{st}/>'
            + P(f"M{tx - 26} {y + h - 4} L{tx - 6} {y + h + 46} L{tx + 30} {y + h - 4} Z", fill) + inner + '</g>')


def phone2(x, y, w=380, h=780, pid="ph", inner="", screen="#101828", body="#0B0F1A", edge="#39425A"):
    """Celular con pantalla recortada; el contenido va en `inner` (coordenadas absolutas dentro de la pantalla)."""
    return (f'<g id="{{id}}-{pid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="58" fill="{body}" stroke="{edge}" stroke-width="6" filter="url(#{{id}}-sh)"/>'
            f'<clipPath id="{{id}}-{pid}c"><rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h - 32}" rx="44"/></clipPath>'
            f'<g clip-path="url(#{{id}}-{pid}c)"><rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h - 32}" fill="{screen}"/>{inner}</g>'
            f'<rect x="{x + w / 2 - 52}" y="{y + 28}" width="104" height="28" rx="14" fill="#05070D"/></g>')
