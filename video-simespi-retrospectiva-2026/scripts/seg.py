"""Renderiza cada segmento da EDL da Retrospectiva em 1920x1080 (ou 1080x1920 para a versão vertical).
Cada segmento é uma composição de painéis recortados dos vídeos FINALIZADOS (nunca brutos)."""
import os, sys, subprocess, json, hashlib
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
FIN = "/tmp/claude-0/s/058449942270/scratchpad/retro/fin"
GAP = 8; BG = "0x061e26"; FPS = 30
_probe = {}
def probe(p):
    if p not in _probe:
        o = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p]).decode().split(",")
        _probe[p] = (int(o[0]), int(o[1]))
    return _probe[p]

def boxes(layout, W, H):
    g = GAP
    if layout == "full": return [(0, 0, W, H)]
    if layout == "duo": w = (W - g) // 2; return [(0, 0, w, H), (w + g, 0, W - w - g, H)]
    if layout == "tri": w = (W - 2 * g) // 3; return [(0, 0, w, H), (w + g, 0, w, H), (2 * w + 2 * g, 0, W - 2 * w - 2 * g, H)]
    if layout == "quad": w = (W - 3 * g) // 4; return [(i * (w + g), 0, w if i < 3 else W - 3 * (w + g), H) for i in range(4)]
    if layout == "wide_l":   # painel largo à esquerda (2/3) + painel vertical à direita (1/3)
        w = (W - 2 * g) // 3; return [(0, 0, 2 * w + g, H), (2 * w + 2 * g, 0, W - 2 * w - 2 * g, H)]
    if layout == "wide_r":
        w = (W - 2 * g) // 3; return [(0, 0, w, H), (w + g, 0, W - w - g, H)]
    if layout == "band": return [(0, (H - 608) // 2, W, 608)]
    # vertical (9:16)
    if layout == "vduo": h = (H - g) // 2; return [(0, 0, W, h), (0, h + g, W, H - h - g)]
    if layout == "vtri": h = (H - 2 * g) // 3; return [(0, i * (h + g), W, h if i < 2 else H - 2 * (h + g)) for i in range(3)]
    raise ValueError(layout)

def panel_filter(idx, p, bw, bh, dur, delay):
    """p: dict(f=arquivo, i=entrada, cx, cy, z, rect=(x,y,w,h) opcional, pan=(dx,dy) fração, spd)"""
    src = f"{FIN}/{p['f']}.mp4"; sw, sh = probe(src)
    top = int(round(sh * p.get("top", 0.16))) // 2 * 2 if sh > sw else 0   # corta a marca d'água antiga do topo
    rx, ry, rw, rh = p.get("rect", (0, top, sw, sh - top))
    z = p.get("z", 1.0); pdx, pdy = p.get("pan", (0, 0))
    s = max(bw / rw, bh / rh) * z * (1 + 0.03 + abs(pdx) + abs(pdy))
    tw, th = int(round(rw * s / 2)) * 2, int(round(rh * s / 2)) * 2
    cx, cy = p.get("cx", 0.5), p.get("cy", 0.5)
    x0 = min(max(cx * tw - bw / 2, 0), tw - bw); y0 = min(max(cy * th - bh / 2, 0), th - bh)
    # deriva lenta (push/pan) durante o segmento
    ax = pdx * tw if pdx else 0.012 * tw; ay = pdy * th
    xe = f"max(0,min({tw - bw},{x0 - ax / 2:.1f}+{ax:.1f}*t/{dur:.3f}))"
    ye = f"max(0,min({th - bh},{y0 - ay / 2:.1f}+{ay:.1f}*t/{dur:.3f}))"
    spd = p.get("spd", 1.0)
    f = [f"crop={rw}:{rh}:{rx}:{ry}", f"scale={tw}:{th}:flags=lanczos", f"fps={FPS}"]
    if spd != 1.0: f += [f"setpts=PTS/{spd}"]
    f += ["setpts=PTS-STARTPTS", f"crop={bw}:{bh}:'{xe}':'{ye}'", p.get("grade", "eq=contrast=1.02:saturation=1.03")]
    if delay > 0: f += ["format=rgba", f"fade=in:st=0:d=0.30:alpha=1", f"setpts=PTS+{delay:.3f}/TB"]
    return f"[{idx}:v]" + ",".join(f) + f"[p{idx}]"

def render(i, seg, W, H, outdir, force=False):
    key = hashlib.md5(json.dumps([seg, W, H], sort_keys=True).encode()).hexdigest()[:10]
    out = f"{outdir}/g{i:03d}_{key}.mp4"
    if os.path.exists(out) and not force:
        try:
            d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
            if abs(d - seg["d"]) < 0.06: return out
        except Exception: pass
    dur = seg["d"]; bx = boxes(seg["lay"], W, H); st = seg.get("stagger", 0.0)
    args = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={BG}:s={W}x{H}:r={FPS}:d={dur + 0.1}"]
    fc = []; prev = "0:v"
    for k, (p, (x, y, bw, bh)) in enumerate(zip(seg["p"], bx)):
        if p is None: continue
        spd = p.get("spd", 1.0)
        args += ["-ss", f"{p['i']:.3f}", "-t", f"{dur * spd + 0.4:.3f}", "-i", f"{FIN}/{p['f']}.mp4"]
        n = len([a for a in args if a == "-i"]) - 1
        delay = k * st
        fc.append(panel_filter(n, p, bw, bh, dur, delay))
        yy = f"{y}+max(0,1-(t-{delay:.3f})/0.45)^3*{36 if delay > 0 else 0}"
        fc.append(f"[{prev}][p{n}]overlay=x={x}:y='{yy}':eof_action=repeat:shortest=0" + f"[v{n}]"); prev = f"v{n}"
    fc.append(f"[{prev}]trim=duration={dur:.4f},format=yuv420p[vo]")
    args += ["-filter_complex", ";".join(fc), "-map", "[vo]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-r", str(FPS),
             "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-f", "mp4", out + ".part"]
    subprocess.run(args, check=True); os.replace(out + ".part", out); return out

def render_all(segs, W, H, outdir, workers=4):
    os.makedirs(outdir, exist_ok=True)
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda a: render(a[0], a[1], W, H, outdir), enumerate(segs)))
