#!/usr/bin/env python3
"""Composición libre (v3.1): videos que no salen de un guion con voz (ilusiones, tipografía cinética, piezas sin locución).

    from libre import build, snapshot, render
    build(work, body, css, js, D, musica="suspenso", escenas=[0, 5], sfx=[{"t": 1, "tipo": "pop"}])
    snapshot(work, [0, 2.5, 10])      # hojas de contacto para revisar
    render(work, "/ruta/salida.mp4")  # MP4 1080x1920

`body` son clips HyperFrames (div.clip con data-start / data-duration / data-track-index) dentro de la composición;
`js` recibe `tl` (timeline GSAP pausado), `F(el, desde, hasta, t)` y `D`. Todo seek-safe: nada de Math.random() ni animaciones CSS.
"""
import glob, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HF = "hyperframes@0.8.157"
FONTS = """
@font-face{font-family:"FreeSans";font-weight:400;src:url("assets/fonts/FreeSans-400.ttf") format("truetype");font-display:block}
@font-face{font-family:"FreeSans";font-weight:700;src:url("assets/fonts/FreeSans-700.ttf") format("truetype");font-display:block}
@font-face{font-family:"JetBrains Mono";font-weight:500;src:url("assets/fonts/JetBrainsMono-500.woff2") format("woff2");font-display:block}
@font-face{font-family:"JetBrains Mono";font-weight:700;src:url("assets/fonts/JetBrainsMono-700.woff2") format("woff2");font-display:block}
@font-face{font-family:"Poppins";font-weight:400;src:url("assets/fonts/Poppins-400.ttf") format("truetype");font-display:block}
@font-face{font-family:"Poppins";font-weight:700;src:url("assets/fonts/Poppins-700.ttf") format("truetype");font-display:block}
@font-face{font-family:"Anton";font-weight:400;src:url("assets/fonts/Anton-400.woff2") format("woff2");font-display:block}
@font-face{font-family:"Archivo Black";font-weight:400;src:url("assets/fonts/ArchivoBlack-400.woff2") format("woff2");font-display:block}
@font-face{font-family:"Space Grotesk";font-weight:500;src:url("assets/fonts/SpaceGrotesk-500.woff2") format("woff2");font-display:block}
@font-face{font-family:"Space Grotesk";font-weight:700;src:url("assets/fonts/SpaceGrotesk-700.woff2") format("woff2");font-display:block}
"""


def browser_env():
    env = dict(os.environ)
    if not env.get("HYPERFRAMES_BROWSER_PATH"):
        for pat in ("/opt/pw-browsers/chromium_headless_shell-*/chrome-linux*/headless_shell", "/opt/pw-browsers/chromium-*/chrome-linux*/chrome"):
            hits = sorted(glob.glob(pat))
            if hits:
                env["HYPERFRAMES_BROWSER_PATH"] = hits[-1]
                break
    return env


def audio(work, D, musica="suspenso", escenas=(0,), sfx=(), hits=(), ticks=(), cards=(), musica_vol=0.5, sfx_vol=0.8, semilla=7):
    sys.path.insert(0, HERE)
    import sfx as _sfx
    mw, fw = os.path.join(work, "music.wav"), os.path.join(work, "sfx.wav")
    subprocess.run([sys.executable, os.path.join(HERE, "music.py"), mw, str(round(D + .2, 3)),
                    json.dumps({"scenes": list(escenas), "cards": list(cards), "hits": list(hits), "ticks": list(ticks), "estilo": musica, "semilla": semilla})],
                   check=True, stdout=subprocess.DEVNULL)
    _sfx.write_wav(fw, _sfx.render(list(sfx), D))
    out = os.path.join(work, "assets", "audio.mp3")
    fade = f"afade=t=out:st={max(0, D - 0.5):.2f}:d=0.5"
    fc = (f"[0:a]volume={musica_vol}[m];[1:a]volume={sfx_vol}[fx];[m][fx]amix=inputs=2:normalize=0:duration=longest,"
          f"loudnorm=I=-15:TP=-1.5:LRA=11,{fade}[o]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mw, "-i", fw, "-filter_complex", fc, "-map", "[o]", "-t", str(round(D, 3)),
                    "-c:a", "libmp3lame", "-b:a", "192k", out], check=True)


def build(work, body, css, js, D, **audio_kw):
    os.makedirs(os.path.join(work, "assets"), exist_ok=True)
    shutil.copytree(os.path.join(HERE, "fonts"), os.path.join(work, "assets", "fonts"), dirs_exist_ok=True)
    for f in ("mark-white.svg", "grain.png"):
        shutil.copy(os.path.join(HERE, "marca", f), os.path.join(work, "assets", f))
    shutil.copy(os.path.join(HERE, "gsap.min.js"), os.path.join(work, "assets", "gsap.min.js"))
    chk = os.path.join(work, "_chk.js")
    open(chk, "w").write("function _(tl,F,D){\n" + js + "\n}")
    r = subprocess.run(["node", "--check", chk], capture_output=True, text=True)
    if r.returncode:
        print("ERROR JS:", r.stderr[:1200]); sys.exit(2)
    html = f"""<!doctype html>
<html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{FONTS}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"FreeSans",sans-serif}}
.clip{{position:absolute;inset:0}}
{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{round(D, 3)}" data-width="1080" data-height="1920">
{body}
<audio id="el-audio" src="assets/audio.mp3" data-start="0" data-duration="{round(D, 3)}" data-track-index="11" data-volume="1"></audio>
</div>
<script>(function(){{
const tl = gsap.timeline({{paused:true}});
const D = {round(D, 3)};
function F(el, from, to, at){{ to.immediateRender = false; return tl.fromTo(el, from, to, at); }}
{js}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
}})();</script></body></html>"""
    open(os.path.join(work, "index.html"), "w").write(html)
    open(os.path.join(work, "meta.json"), "w").write('{"id":"reel","name":"reel"}')
    audio(work, D, **audio_kw)
    print("WORK", work, "DUR", D)


def snapshot(work, times):
    r = subprocess.run(["npx", "--yes", HF, "snapshot", "--at", ",".join(str(round(t, 2)) for t in times)], cwd=work, env=browser_env(), capture_output=True, text=True)
    sheets = re.findall(r"(\S+contact-sheet[^\s]*\.jpg)", r.stdout + r.stderr)
    if not sheets:
        print((r.stdout + r.stderr)[-1500:]); sys.exit(3)
    for sh in sheets:
        print("REVISAR", sh if os.path.isabs(sh) else os.path.join(work, sh))
    return sheets


def render(work, out, D=None):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    tmp = out[:-4] + ".tmp.mp4"
    subprocess.run(["npx", "--yes", HF, "render", "-o", tmp, "--quality", "high", "--video-bitrate", "10M", "--quiet", "--no-low-memory-mode", "--workers", "2"],
                   cwd=work, env=browser_env(), check=True)
    os.replace(tmp, out)
    pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height", "-of", "json", out], capture_output=True, text=True, check=True)
    info = json.loads(pr.stdout)
    print("OK", out, round(float(info["format"]["duration"]), 1), "s", [(s.get("width"), s.get("height")) for s in info["streams"] if s.get("width")])
