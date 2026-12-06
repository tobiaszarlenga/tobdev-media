#!/usr/bin/env python3
"""Efectos de sonido procedurales para escenas `ilustracion` (v3.1). Sin archivos externos ni licencias.

Uso desde el motor: el guion (o cada escena `ilustracion`) trae `sfx`: [[tipo, ref, desfase, volumen], ...]
  ref: "t0" (arranque de la escena), "t1" (final), un entero (cue de `en`), o un número con "abs" a nivel guion.
CLI: python3 sfx.py salida.wav DURACION '[{"t":1.2,"tipo":"pop","vol":1}]'

Tipos: whoosh, whoosh_bajo, swish, pop, clic, tic, ding, notif, golpe, sello, riser, error, tecla, obturador,
       rebobinar, brillo, caida, latido, madera, moneda, burbuja, zumbido, deslizar
"""
import json, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100


def _t(d): return np.arange(int(d * SR)) / SR
def _lp(x, fc, o=2): return sosfilt(butter(o, min(fc, SR / 2 - 100), "low", fs=SR, output="sos"), x)
def _hp(x, fc, o=2): return sosfilt(butter(o, fc, "high", fs=SR, output="sos"), x)
def _bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, SR / 2 - 100)], "band", fs=SR, output="sos"), x)
def _noise(n, seed): return np.random.default_rng(seed).standard_normal(n)
def _exp(t, tau): return np.exp(-t / tau)


def _sweep_noise(dur, f0, f1, seed=3, q=.9, bands=7):
    """Ruido con barrido de frecuencia: capas pasa-banda que se relevan en el tiempo."""
    n = int(dur * SR); t = np.arange(n) / n
    src = _noise(n, seed); out = np.zeros(n)
    for k in range(bands):
        c = k / (bands - 1)
        fc = f0 * (f1 / f0) ** c
        w = np.exp(-((t - c) ** 2) / (2 * (1.2 / bands) ** 2))
        out += _bp(src, fc / (1 + q * .5), fc * (1 + q * .5)) * w
    return out


def whoosh(dur=.42, up=True, seed=3):
    y = _sweep_noise(dur, 300 if up else 4200, 4200 if up else 300, seed)
    t = np.arange(len(y)) / len(y)
    return y * np.sin(np.pi * t) ** 1.6 * .5


def whoosh_bajo(dur=.6, seed=5):
    y = _sweep_noise(dur, 90, 900, seed, q=1.2)
    t = np.arange(len(y)) / len(y)
    return y * np.sin(np.pi * t) ** 1.3 * .7


def swish(dur=.18, seed=9):
    y = _sweep_noise(dur, 1800, 7000, seed, bands=5)
    t = np.arange(len(y)) / len(y)
    return y * np.sin(np.pi * t) ** 2 * .35


def pop(f=520, dur=.11):
    t = _t(dur)
    fr = f * (1 + 1.4 * np.exp(-t / .012))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * _exp(t, .03) * .55


def burbuja(f=380, dur=.16):
    t = _t(dur)
    fr = f * (1 + .9 * t / dur) ** 2
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / dur) * .4


def clic(seed=11):
    t = _t(.05)
    return (_hp(_noise(len(t), seed), 2500) * _exp(t, .004) * .5 + np.sin(2 * np.pi * 1900 * t) * _exp(t, .01) * .25)


def tic(f=2200):
    t = _t(.04)
    return np.sin(2 * np.pi * f * t) * _exp(t, .006) * .35


def tecla(k=0):
    t = _t(.06)
    f = 1500 + (k * 137) % 600
    return (_bp(_noise(len(t), 20 + k), 1200, 5200) * _exp(t, .006) * .45 + np.sin(2 * np.pi * f * t) * _exp(t, .008) * .12)


def ding(f=1320, dur=.9):
    t = _t(dur)
    y = sum(a * np.sin(2 * np.pi * f * m * t) * _exp(t, tau) for m, a, tau in ((1, 1, .28), (2.01, .45, .18), (2.99, .22, .12), (4.2, .1, .07)))
    return y * .28 * np.minimum(1, t / .003)


def notif():
    a, b = ding(1175, .5), ding(1568, .7)
    y = np.zeros(int(.82 * SR)); y[:len(a)] += a; i = int(.11 * SR); y[i:i + len(b)] += b[:len(y) - i]
    return y * .9


def brillo():
    y = np.zeros(int(1.0 * SR))
    for k, f in enumerate((1568, 2093, 2637, 3136)):
        d = ding(f, .6) * .6; i = int(k * .055 * SR); y[i:i + len(d)] += d[:len(y) - i]
    return y


def golpe(dur=.42, seed=13):
    t = _t(dur)
    fr = 44 + 110 * np.exp(-t / .03)
    body = np.sin(2 * np.pi * np.cumsum(fr) / SR) * _exp(t, .12)
    return body * .9 + _lp(_noise(len(t), seed), 900) * _exp(t, .03) * .5


def sello(seed=17):
    y = golpe(.36, seed)
    t = _t(.09)
    slap = _bp(_noise(len(t), seed + 1), 900, 6000) * _exp(t, .012) * .7
    y[:len(slap)] += slap
    return y


def madera(seed=19):
    t = _t(.16)
    return (np.sin(2 * np.pi * 240 * t) * _exp(t, .03) * .6 + np.sin(2 * np.pi * 610 * t) * _exp(t, .015) * .3
            + _bp(_noise(len(t), seed), 500, 3000) * _exp(t, .008) * .35)


def riser(dur=1.2, seed=21):
    n = int(dur * SR); t = np.arange(n) / n
    ns = _sweep_noise(dur, 400, 7000, seed, bands=9) * .35
    fr = 180 * (6 ** t)
    tone = np.sin(2 * np.pi * np.cumsum(fr) / SR) * .12
    return (ns + tone) * t ** 2.2


def caida(dur=.9):
    t = _t(dur)
    fr = 150 * np.exp(-t / .35) + 32
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * _exp(t, .4) * np.minimum(1, t / .01) * .85


def error():
    t = _t(.34)
    y = np.sign(np.sin(2 * np.pi * 150 * t)) * .22 + np.sign(np.sin(2 * np.pi * 113 * t)) * .18
    e = np.minimum(1, t / .005) * np.where(t < .14, 1, np.where(t < .18, 0, 1)) * np.minimum(1, (.34 - t) / .02)
    return _lp(y, 2400) * e


def zumbido(dur=.5):
    t = _t(dur)
    y = np.sin(2 * np.pi * 155 * t) * (1 + .5 * np.sin(2 * np.pi * 34 * t))
    e = np.minimum(1, t / .01) * np.minimum(1, (dur - t) / .03) * (np.sin(2 * np.pi * 4.2 * t) > -.2)
    return _lp(y, 800) * e * .4


def obturador(seed=23):
    t = _t(.16); y = np.zeros(len(t))
    for i, a in ((0, .6), (int(.07 * SR), .45)):
        c = _bp(_noise(int(.03 * SR), seed + i), 1500, 7000) * _exp(_t(.03), .006) * a
        y[i:i + len(c)] += c
    return y


def rebobinar(dur=.9, seed=25):
    n = int(dur * SR); t = np.arange(n) / n
    fr = 300 + 2400 * t ** 1.5
    wob = np.sin(2 * np.pi * np.cumsum(fr * (1 + .08 * np.sin(2 * np.pi * 38 * t * dur))) / SR)
    ns = _bp(_noise(n, seed), 2000, 8000) * .25
    return (wob * .22 + ns * (0.5 + .5 * np.sin(2 * np.pi * 26 * t * dur))) * np.minimum(1, t / .05) * np.minimum(1, (1 - t) / .06)


def latido():
    t = _t(.5); y = np.zeros(len(t))
    for i, a in ((0, 1.0), (int(.16 * SR), .7)):
        tt = _t(.2); b = np.sin(2 * np.pi * (50 + 40 * np.exp(-tt / .02)) * tt) * _exp(tt, .06) * a
        y[i:i + len(b)] += b[:len(y) - i]
    return y * .8


def moneda():
    a, b = ding(1976, .25), ding(2637, .7)
    y = np.zeros(int(.8 * SR)); y[:len(a)] += a; i = int(.07 * SR); y[i:i + len(b)] += b[:len(y) - i]
    return y * .7


def deslizar(dur=.3, seed=27):
    y = _sweep_noise(dur, 700, 2600, seed, bands=5, q=1.4)
    t = np.arange(len(y)) / len(y)
    return y * np.sin(np.pi * t) ** 1.2 * .3


KINDS = {"whoosh": whoosh, "whoosh_baja": lambda: whoosh(.42, False), "whoosh_bajo": whoosh_bajo, "swish": swish, "pop": pop,
         "burbuja": burbuja, "clic": clic, "tic": tic, "tecla": tecla, "ding": ding, "notif": notif, "brillo": brillo, "golpe": golpe,
         "sello": sello, "madera": madera, "riser": riser, "caida": caida, "error": error, "zumbido": zumbido, "obturador": obturador,
         "rebobinar": rebobinar, "latido": latido, "moneda": moneda, "deslizar": deslizar}
PAN = {"whoosh": 0, "pop": 0, "ding": .15, "notif": .1}


def render(events, D):
    """events: [{"t": s, "tipo": str, "vol": float, "pan": -1..1, "arg": número opcional}] -> estéreo float (N, 2)."""
    n = int((D + .3) * SR)
    out = np.zeros((n, 2))
    for k, ev in enumerate(sorted(events, key=lambda e: e["t"])):
        fn = KINDS.get(ev.get("tipo"))
        if not fn or ev["t"] < 0 or ev["t"] >= D:
            continue
        arg = ev.get("arg")
        try:
            y = fn(arg) if arg is not None else (fn(k) if ev["tipo"] == "tecla" else fn())
        except TypeError:
            y = fn()
        y = np.asarray(y, dtype=float) * float(ev.get("vol", 1.0))
        fade = min(len(y), int(.004 * SR))
        if fade:
            y[-fade:] *= np.linspace(1, 0, fade)
        i = int(ev["t"] * SR); y = y[: n - i]
        pan = float(ev.get("pan", ((k * 37) % 7 - 3) * .06))
        out[i:i + len(y), 0] += y * np.cos((pan + 1) * np.pi / 4) * 1.3
        out[i:i + len(y), 1] += y * np.sin((pan + 1) * np.pi / 4) * 1.3
    return np.tanh(out * 1.1) / 1.1


def write_wav(path, data):
    pcm = (np.clip(data, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    write_wav(sys.argv[1], render(json.loads(sys.argv[3]), float(sys.argv[2])))
