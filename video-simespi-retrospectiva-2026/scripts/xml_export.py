"""Exporta a montagem como XML (Final Cut Pro 7 / xmeml v5), que o Adobe Premiere Pro importa (Arquivo > Importar).
Faixas de vídeo:  V1–V3 planos principais (painéis: até 3 por composição, com escala/posição/corte)
                  V4 fundo marinho  •  V5 títulos, GCs e números (PNG com alfa)  •  V6 selo 35 anos  •  V7 assinatura
Faixas de áudio:  A1 falas (voz isolada)  •  A2 ambiência (vazia: os vídeos finalizados não têm som direto limpo)  •  A3 trilha guia  •  A4 SFX
Marcadores: um por acontecimento.  Mídias: vídeos finalizados por nome (relink na pasta do cliente) + arquivos de 'midia/'.
Uso: xml_export.py <edl_modulo> <saida.xml> <pasta_midia> <W> <H> <nome_seq>"""
import os, sys, importlib, subprocess, shutil
from xml.sax.saxutils import escape
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import seg as SG, gfx as GX
from PIL import Image
E = importlib.import_module(sys.argv[1]); OUT = sys.argv[2]; MD = sys.argv[3]; W, H = int(sys.argv[4]), int(sys.argv[5]); NAME = sys.argv[6]
os.makedirs(MD, exist_ok=True); FPS = 30
def fr(t): return int(round(t * FPS))
files = {}; cid = [0]
def file_el(name, path, dur_s, kind, w=1080, h=1920):
    if name in files: return f'<file id="{files[name]}"/>'
    fid = f"file-{len(files) + 1}"; files[name] = fid
    v = f'<video><samplecharacteristics><width>{w}</width><height>{h}</height></samplecharacteristics></video>'
    a = '<audio><channelcount>2</channelcount></audio>'
    media = {"av": v + a, "img": v, "aud": a}[kind]
    return (f'<file id="{fid}"><name>{escape(name)}</name><pathurl>{escape(path)}</pathurl>'
            f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate><duration>{fr(dur_s)}</duration><media>{media}</media></file>')
DUR = {}
def dur(p):
    if p not in DUR: DUR[p] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    return DUR[p]
def clip(name, path, start, end, cin, cout, kind, d, extra="", w=1080, h=1920):
    cid[0] += 1
    return (f'<clipitem id="clip-{cid[0]}"><name>{escape(name)}</name><enabled>TRUE</enabled><duration>{fr(d)}</duration>'
            f'<rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate><start>{fr(start)}</start><end>{fr(end)}</end>'
            f'<in>{fr(cin)}</in><out>{fr(cout)}</out>{file_el(name, path, d, kind, w, h)}{extra}</clipitem>')
def motion(scale_pct, cx_px, cy_px, crop):
    """posição do centro do clipe em pixels da sequência -> coordenadas normalizadas do FCP (-1..1 sobre meia largura/altura)."""
    hx = (cx_px - W / 2) / (W / 2); hy = (cy_px - H / 2) / (H / 2)
    l, r, t, b = crop
    return ('<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype>'
            f'<mediatype>video</mediatype><parameter><parameterid>scale</parameterid><name>Scale</name><value>{scale_pct:.2f}</value></parameter>'
            f'<parameter><parameterid>center</parameterid><name>Center</name><value><horiz>{hx:.4f}</horiz><vert>{hy:.4f}</vert></value></parameter></effect></filter>'
            '<filter><effect><name>Crop</name><effectid>crop</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype><mediatype>video</mediatype>'
            f'<parameter><parameterid>left</parameterid><name>left</name><value>{l:.2f}</value></parameter>'
            f'<parameter><parameterid>right</parameterid><name>right</name><value>{r:.2f}</value></parameter>'
            f'<parameter><parameterid>top</parameterid><name>top</name><value>{t:.2f}</value></parameter>'
            f'<parameter><parameterid>bottom</parameterid><name>bottom</name><value>{b:.2f}</value></parameter></effect></filter>')

V = [[], [], []]
for sg in E.SEGS:
    bx = SG.boxes(sg["lay"], W, H)
    for k, (p, (x, y, bw, bh)) in enumerate(zip(sg["p"], bx)):
        if p is None or k > 2: continue
        src = f"{SG.FIN}/{p['f']}.mp4"; sw, sh = SG.probe(src)
        top = int(round(sh * p.get("top", 0.16))) // 2 * 2 if sh > sw else 0
        rx, ry, rw, rh = p.get("rect", (0, top, sw, sh - top))
        z = p.get("z", 1.0); s = max(bw / rw, bh / rh) * z * 1.03
        tw, th = rw * s, rh * s
        x0 = min(max(p.get("cx", 0.5) * tw - bw / 2, 0), tw - bw); y0 = min(max(p.get("cy", 0.5) * th - bh / 2, 0), th - bh)
        # posição do quadro-fonte inteiro na sequência
        fx = x - x0 - rx * s; fy = y - y0 - ry * s; cx_px = fx + sw * s / 2; cy_px = fy + sh * s / 2
        # corte (em % do quadro-fonte) para limitar ao painel
        l = max(0, (x - fx) / (sw * s) * 100); r = max(0, (fx + sw * s - (x + bw)) / (sw * s) * 100)
        t = max(0, (y - fy) / (sh * s) * 100); b = max(0, (fy + sh * s - (y + bh)) / (sh * s) * 100)
        spd = p.get("spd", 1.0); fn = os.path.basename(src)
        V[k].append(clip(fn, fn, sg["t"], sg["t"] + sg["d"], p["i"], p["i"] + sg["d"] * spd, "av", dur(src), motion(s * 100, cx_px, cy_px, (l, r, t, b)), sw, sh))

# fundo
bg = f"{MD}/fundo_marinho.png"; Image.new("RGB", (W, H), (6, 30, 38)).save(bg)
V4 = [clip("fundo_marinho.png", "midia/fundo_marinho.png", 0, E.END, 0, E.END, "img", E.END + 5, "", W, H)]
# grafismos: PNG no estado final (a animação de entrada/saída está no vídeo exportado; no Premiere use transição de 15 quadros)
V5, V7 = [], []
import assemble_gfx as AG
for i, g in enumerate(E.GFX):
    parts = AG.build(g, W, H)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for (pim, px, py, dl, sl) in parts: im.alpha_composite(pim, (px, py))
    nm = f"g{i:02d}_{g['kind']}.png"; im.save(f"{MD}/{nm}")
    (V7 if g["kind"] == "signature" else V5).append(clip(nm, f"midia/{nm}", g["t0"], g["t0"] + g["d"], 0, g["d"], "img", E.END + 5, "", W, H))
wm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for (pim, px, py, dl, sl) in GX.wm35(W, H): wm.alpha_composite(pim, (px, py))
wm.save(f"{MD}/selo_35anos.png")
V6 = [clip("selo_35anos.png", "midia/selo_35anos.png", E.WM[0], E.WM[1], 0, E.WM[1] - E.WM[0], "img", E.END + 5, "", W, H)]
# áudio
A1 = []
for s_ in E.SPEECH:
    key = f"{s_['f']}_{s_['a']:.2f}_{s_['b']:.2f}"; src = f"{S}/vox/{key}_vocals.wav"
    nm = f"fala_{key.replace(' ', '_')}.wav"; dst = f"{MD}/{nm}"
    pad = 0.5 if s_["a"] >= 0.5 else s_["a"]
    if not os.path.exists(dst): shutil.copy(src, dst)
    A1.append(clip(nm, f"midia/{nm}", s_["t0"], s_["t0"] + s_["b"] - s_["a"], pad, pad + s_["b"] - s_["a"], "aud", dur(dst)))
A3 = [clip("trilha_guia.wav", "midia/trilha_guia.wav", 0, E.END, 0, E.END, "aud", E.END)]
A4 = [clip("sfx.wav", "midia/sfx.wav", 0, E.END, 0, E.END, "aud", E.END)]
def track(items): return f"<track>{''.join(items)}</track>"
markers = "".join(f"<marker><name>{escape(n)}</name><comment></comment><in>{fr(t)}</in><out>-1</out></marker>" for t, n in E.MARK)
xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="5"><sequence id="seq-1">'
       f'<name>{escape(NAME)}</name><duration>{fr(E.END)}</duration><rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate>{markers}'
       '<media><video><format><samplecharacteristics>'
       f'<width>{W}</width><height>{H}</height><pixelaspectratio>square</pixelaspectratio><rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate>'
       f'</samplecharacteristics></format>{track(V4)}{track(V[0])}{track(V[1])}{track(V[2])}{track(V5)}{track(V6)}{track(V7)}</video>'
       f'<audio>{track(A1)}{track([])}{track(A3)}{track(A4)}</audio></media></sequence></xmeml>\n')
open(OUT, "w").write(xml); print("ok", OUT, [len(x) for x in V], len(V5), len(A1))
