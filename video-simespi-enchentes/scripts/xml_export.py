"""Gera XML (Final Cut Pro 7 / xmeml v5) compatível com Adobe Premiere Pro:
V1 = planos (arquivos originais com entrada/saída e escala/posição do reenquadramento),
V2 = grafismos PNG (GCs, letterings, legendas, marca d'água, cartela),
A1 = falas (IMG_8386), A2 = som ambiente dos planos, A3 = trilha.
Os arquivos ficam referenciados pelo nome na pasta 'midia/' ao lado do XML (relink no Premiere se necessário)."""
import os, sys, json
from xml.sax.saxutils import escape
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
from edl import SHOTS, SPEECH, END
FPS = 30
def fr(t): return int(round(t * FPS))
caps = json.load(open(f"{S}/captions.json"))
GFX = [("op1.png", 0.35, 4.75), ("op2.png", 1.55, 4.75), ("wm35.png", 0.0, 71.7), ("gc_erick.png", 5.15, 8.70), ("gc_valk.png", 16.0, 19.9),
       ("donors.png", 25.3, 30.45), ("key.png", 41.7, 47.2), ("final.png", 67.4, 71.85), ("card.png", 72.0, 75.0)]
files = {}
def file_el(name, dur_s, kind):
    if name in files: return f'<file id="{files[name]}"/>'
    fid = f"file-{len(files) + 1}"; files[name] = fid
    media = ('<media><video><samplecharacteristics><width>2160</width><height>3840</height></samplecharacteristics></video>'
             '<audio><channelcount>2</channelcount></audio></media>') if kind == "av" else \
            ('<media><video><samplecharacteristics><width>1080</width><height>1920</height></samplecharacteristics></video></media>' if kind == "img"
             else '<media><audio><channelcount>2</channelcount></audio></media>')
    return (f'<file id="{fid}"><name>{escape(name)}</name><pathurl>midia/{escape(name)}</pathurl>'
            f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate><duration>{fr(dur_s)}</duration>{media}</file>')
DUR = {}
import subprocess
def dur(p):
    if p not in DUR:
        DUR[p] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    return DUR[p]
cid = [0]
def clip(name, start, end, cin, cout, kind, extra=""):
    cid[0] += 1
    src = f"{S}/src/{name}" if kind == "av" else (f"{S}/mus/{name}" if kind == "aud" else None)
    d = dur(src) if src else END + 5
    return (f'<clipitem id="clip-{cid[0]}"><name>{escape(name)}</name><enabled>TRUE</enabled><duration>{fr(d)}</duration>'
            f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate><start>{fr(start)}</start><end>{fr(end)}</end>'
            f'<in>{fr(cin)}</in><out>{fr(cout)}</out>{file_el(name, d, kind)}{extra}</clipitem>')
def motion(z, cx, cy):
    # Premiere: escala em % sobre a mídia 2160x3840 numa sequência 1080x1920 (50% = quadro inteiro)
    sc = 50 * z; hx = (0.5 - cx) * 2 * z; hy = (0.5 - cy) * 2 * z
    return ('<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype>'
            f'<mediatype>video</mediatype><parameter><parameterid>scale</parameterid><name>Scale</name><value>{sc:.2f}</value></parameter>'
            f'<parameter><parameterid>center</parameterid><name>Center</name><value><horiz>{hx:.4f}</horiz><vert>{hy:.4f}</vert></value></parameter>'
            '</effect></filter>')
v1, a2 = [], []
for (t0, d, name, inp, spd, z, cx, cy, g) in SHOTS:
    if name in ("CARD", "OPEN"): continue
    fn = f"{name}.MOV"; extra = motion(z, cx, cy)
    if spd != 1:
        extra += (f'<filter><effect><name>Time Remap</name><effectid>timeremap</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype>'
                  f'<mediatype>video</mediatype><parameter><parameterid>speed</parameterid><name>speed</name><value>{spd * 100:.1f}</value></parameter></effect></filter>')
    v1.append(clip(fn, t0, t0 + d, inp, inp + d * spd, "av", extra))
    if name != "IMG_8386" and spd == 1: a2.append(clip(fn, t0, t0 + d, inp, inp + d, "av"))
v2 = [clip(p, a, b, 0, b - a, "img") for p, a, b in GFX]
v3 = [clip("captions_layer.mov", 0, END, 0, END, "img")]   # legendas palavra a palavra (camada com alfa)
a1 = [clip("IMG_8386.MOV", t0, t0 + (b - a), a, b, "av") for (t0, a, b, who, txt) in SPEECH]
a3 = [clip("trilha_m1.mp3", 0, END, 0, END, "aud")]
def track(items, kind): return f"<track>{''.join(items)}</track>"
xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="5"><sequence id="seq-1">'
       f'<name>SIMESPI_Enchentes_Reels_9x16</name><duration>{fr(END)}</duration><rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate>'
       '<media><video><format><samplecharacteristics><width>1080</width><height>1920</height><pixelaspectratio>square</pixelaspectratio>'
       f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate></samplecharacteristics></format>'
       f'{track(v1, "v")}{track(v2, "v")}{track(v3, "v")}</video>'
       f'<audio>{track(a1, "a")}{track(a2, "a")}{track(a3, "a")}</audio></media></sequence></xmeml>\n')
open(sys.argv[1], "w").write(xml); print("ok", len(v1), len(v2), len(v3), len(a1))
