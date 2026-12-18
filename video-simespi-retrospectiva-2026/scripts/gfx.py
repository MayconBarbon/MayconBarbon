"""Grafismos da Retrospectiva SIMESPI 2026 — identidade SIMESPI (marinho/ciano) + selo 35 anos.
Cada grafismo vira um clipe curto com alfa (qtrle) já animado (entrada em fade + deslize, saída em fade)."""
import os, subprocess, hashlib, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = os.path.dirname(os.path.abspath(__file__))
F = "/tmp/claude-0/s/058449942270/scratchpad/fonts"; G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
NAVY = (10, 54, 67); DEEP = (6, 30, 38); CYAN = (59, 185, 216); LIGHT = (178, 226, 240); WHITE = (255, 255, 255)
GC_CYAN = (91, 196, 222)
FPS = 30
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", s)
def serif(s): return ImageFont.truetype(f"{F}/pf500i.woff", s)
def pop(w, s): return ImageFont.truetype(f"{F}/pop{w}.woff", s)

def layer(W, H): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def shadowed(lay, r=8, a=140, off=(0, 3)):
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, a), (0, 0), lay.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(r)); out = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    out.alpha_composite(sh, off); out.alpha_composite(lay); return out
def tracked(d, xy, text, font, fill, track=0, anchor="ls"):
    """texto com espaçamento entre letras; anchor 'ls' (esq) ou 'ms' (centro)."""
    if track == 0: d.text(xy, text, font=font, fill=fill, anchor=anchor); return d.textlength(text, font=font)
    w = sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)
    x, y = xy; x = x - w / 2 if anchor == "ms" else x
    for c in text: d.text((x, y), c, font=font, fill=fill, anchor="ls"); x += d.textlength(c, font=font) + track
    return w
def logo(name, w, color=None):
    lg = Image.open(f"{G}/{name}.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    lg = lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
    if color:
        a = lg.split()[3]; lg = Image.new("RGBA", lg.size, color + (0,)); lg.putalpha(a)
    return lg

# ---------------- peças (cada uma: lista de partes [(img, x, y, atraso, deslize_px)])
def part(img, x, y, delay=0.0, slide=26): return (img, x, y, delay, slide)

def vignette_bottom_left(W, H, strength=170):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); d.ellipse((-W * 0.45, H * 0.45, W * 0.62, H * 1.55), fill=strength)
    m = m.filter(ImageFilter.GaussianBlur(140)); v = Image.new("RGBA", (W, H), DEEP + (0,)); v.putalpha(m); return v

def event_label(title, sub, W=1920, H=1080, vertical=False):
    """identificação do acontecimento: barrinha ciano + nome + data/local (canto inferior esquerdo)."""
    x = 96 if not vertical else 72; yb = H - (118 if not vertical else 300)
    t = layer(W, H); d = ImageDraw.Draw(t)
    ft = mont(800, 46 if not vertical else 50); fs = mont(500, 27 if not vertical else 30)
    T = title.upper(); tw = sum(d.textlength(c, font=ft) for c in T) + 1.5 * (len(T) - 1)
    if tw > W - 2 * x:   # título longo (vertical): quebra em duas linhas
        if "  •  " in T: l1, l2 = T.split("  •  ", 1)
        else:
            w = T.split(" "); h = (len(w) + 1) // 2; l1, l2 = " ".join(w[:h]), " ".join(w[h:])
        d.rectangle((x, yb - 88 - 58, x + 54, yb - 82 - 58), fill=CYAN)
        tracked(d, (x, yb - 30 - 58), l1, ft, WHITE, 1.5); tracked(d, (x, yb - 30), l2, ft, WHITE, 1.5)
    else:
        d.rectangle((x, yb - 88, x + 54, yb - 82), fill=CYAN)
        tracked(d, (x, yb - 30), T, ft, WHITE, 1.5)
    s = layer(W, H); ds = ImageDraw.Draw(s)
    lines = [sub]
    if ds.textlength(sub, font=fs) > W - 2 * x: lines = sub.split("  •  ")
    for k, l in enumerate(lines): tracked(ds, (x, yb + 16 + 40 * k), l, fs, LIGHT, 0.5)
    if len(lines) > 1:   # sobe o bloco para caber
        t = t.transform(t.size, Image.AFFINE, (1, 0, 0, 0, 1, 40 * (len(lines) - 1))); s = s.transform(s.size, Image.AFFINE, (1, 0, 0, 0, 1, 40 * (len(lines) - 1)))
    return [part(vignette_bottom_left(W, H), 0, 0, 0, 0), part(shadowed(t, 7, 150), 0, 0, 0.0), part(shadowed(s, 6, 150), 0, 0, 0.15)]

def chapter(num, title, sub, W=1920, H=1080):
    """abertura de bloco: número, título em caixa alta espaçada e frase em serifada itálica, sobre véu marinho."""
    veil = Image.new("RGBA", (W, H), DEEP + (150,))
    a = layer(W, H); d = ImageDraw.Draw(a); cy = H // 2
    tracked(d, (W / 2, cy - 92), num, mont(600, 30), CYAN, 6, "ms")
    d.rectangle((W / 2 - 30, cy - 70, W / 2 + 30, cy - 65), fill=CYAN)
    b = layer(W, H); db = ImageDraw.Draw(b); tracked(db, (W / 2, cy + 22), title.upper(), mont(800, 84 if W > 1200 else 64), WHITE, 6, "ms")
    c = layer(W, H); dc = ImageDraw.Draw(c); dc.text((W / 2, cy + 92), sub, font=serif(44 if W > 1200 else 40), fill=LIGHT, anchor="ms")
    return [part(veil, 0, 0, 0, 0), part(shadowed(a), 0, 0, 0.05), part(shadowed(b, 10, 160), 0, 0, 0.18), part(shadowed(c), 0, 0, 0.42)]

def number(big, small, W=1920, H=1080, side="right", vertical=False):
    """destaque numérico (dados conferidos no relatório)."""
    t = layer(W, H); d = ImageDraw.Draw(t)
    fb = mont(800, 150 if not vertical else 140); fs = mont(600, 34 if not vertical else 36)
    if vertical: x, y, anc = W / 2, H * 0.36, "ms"
    else: x, y, anc = (W - 110, 300, "rs") if side == "right" else (110, 300, "ls")
    d.text((x, y), big, font=fb, fill=WHITE, anchor=anc)
    s = layer(W, H); ds = ImageDraw.Draw(s)
    lines = small.split("\n")
    for k, l in enumerate(lines): ds.text((x, y + 58 + 44 * k), l.upper(), font=fs, fill=LIGHT, anchor=anc)
    bw = d.textlength(big, font=fb); bar = layer(W, H); db = ImageDraw.Draw(bar)
    bx = (x - bw if anc == "rs" else x if anc == "ls" else x - 30)
    db.rectangle((bx if anc != "ms" else x - 30, y - 168, (bx if anc != "ms" else x - 30) + 60, y - 162), fill=CYAN)
    glow = layer(W, H); dg = ImageDraw.Draw(glow)
    if vertical: dg.ellipse((-200, y - 360, W + 200, y + 260), fill=DEEP + (150,))
    elif side == "right": dg.ellipse((W - 1000, -150, W + 300, 620), fill=DEEP + (160,))
    else: dg.ellipse((-300, -150, 1000, 620), fill=DEEP + (160,))
    glow = glow.filter(ImageFilter.GaussianBlur(110))
    return [part(glow, 0, 0, 0, 0), part(shadowed(bar), 0, 0, 0.0), part(shadowed(t, 10, 150), 0, 0, 0.08), part(shadowed(s), 0, 0, 0.3)]

def gc(name, role, W=1920, H=1080, x0=96, ybar=None, vertical=False):
    """GC no padrão aprovado (Posse Festiva 2026): faixa ciano com o cargo + caixa marinho com o nome."""
    c = layer(W, H); d = ImageDraw.Draw(c)
    first, last = (name.upper().split(" ", 1) + [""])[:2]
    fn = pop(800, 52); fr = pop(700, 26)
    rw = d.textlength(role.upper(), font=fr); nw = d.textlength(first + " " + last, font=fn)
    y0 = ybar if ybar else H - 232; bar_h = 44
    d.rounded_rectangle((x0, y0, x0 + rw + 48, y0 + bar_h), radius=11, fill=GC_CYAN)
    d.text((x0 + 24, y0 + bar_h / 2 + 1), role.upper(), font=fr, fill=WHITE, anchor="lm")
    ox, oy = x0 + 70, y0 + bar_h - 9; ow, oh = nw + 56, 80
    d.rounded_rectangle((ox, oy, ox + ow, oy + oh), radius=14, fill=NAVY)
    d.text((ox + 28, oy + oh / 2 + 2), first + " ", font=fn, fill=WHITE, anchor="lm")
    d.text((ox + 28 + d.textlength(first + " ", font=fn), oy + oh / 2 + 2), last, font=fn, fill=(214, 240, 248), anchor="lm")
    return [part(shadowed(c, 6, 80), 0, 0, 0.0, 20)]

def statement(lines, W=1920, H=1080, y=None, size=64, veil=110):
    """frase de impacto centralizada (1–2 linhas), primeira em Montserrat, segunda em serifada."""
    parts = []
    if veil:
        v = layer(W, H); dv = ImageDraw.Draw(v); yy = y or H / 2
        dv.ellipse((-W * 0.1, yy - 330, W * 1.1, yy + 330), fill=DEEP + (veil,)); parts.append(part(v.filter(ImageFilter.GaussianBlur(120)), 0, 0, 0, 0))
    yy = (y or H / 2) - (len(lines) - 1) * size * 0.62
    for k, (txt, style) in enumerate(lines):
        t = layer(W, H); d = ImageDraw.Draw(t)
        f = serif(int(size * 1.08)) if style == "serif" else mont(800 if style == "bold" else 600, size)
        if style == "caps": tracked(d, (W / 2, yy + 18), txt.upper(), mont(800, int(size * 0.9)), WHITE, 5, "ms")
        else: d.text((W / 2, yy + 18), txt, font=f, fill=LIGHT if style == "serif" else WHITE, anchor="ms")
        parts.append(part(shadowed(t, 10, 160), 0, 0, 0.12 + 0.28 * k)); yy += size * 1.24
    return parts

def year_open(W=1920, H=1080):
    t = layer(W, H); d = ImageDraw.Draw(t)
    tracked(d, (W / 2, H / 2 + 110), "2026", mont(800, 330 if W > 1200 else 300), WHITE, 18, "ms")
    s = layer(W, H); ds = ImageDraw.Draw(s); tracked(ds, (W / 2, H / 2 + 190), "RETROSPECTIVA SIMESPI", mont(600, 34), CYAN, 10, "ms")
    return [part(shadowed(t, 14, 170), 0, 0, 0.0, 40), part(shadowed(s), 0, 0, 0.35)]

def logo35_white(w):
    """logo 35 anos em branco preservando os vazios entre as formas (não vira silhueta chapada)"""
    import numpy as np
    lg = logo("card_35", w); a = np.array(lg).astype(int); al = a[..., 3] > 40
    q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48
    e = np.zeros_like(al)
    for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        e |= al & np.roll(np.roll(al, dy, 0), dx, 1) & (np.abs(np.roll(np.roll(q, dy, 0), dx, 1) - q) > 60)
    o = np.zeros_like(a); o[..., :3] = 255; o[..., 3] = np.where(e, 0, a[..., 3]); return Image.fromarray(o.astype(np.uint8), "RGBA")

def open35(W=1920, H=1080):
    """abertura: logo comemorativa 35 anos + RETROSPECTIVA 2026 sobre a fachada do manifesto"""
    V = H > W; lg = logo35_white(600 if V else 480)
    y = 330 if V else 92                                    # bloco inteiro no céu (o prédio começa em ~45% da altura)
    s = layer(W, H); ds = ImageDraw.Draw(s)
    tracked(ds, (W / 2, y + lg.height + (110 if V else 82)), "RETROSPECTIVA 2026", mont(700, 46 if V else 36), WHITE, 12, "ms")
    ds.rounded_rectangle([W / 2 - 40, y + lg.height + (140 if V else 104), W / 2 + 40, y + lg.height + (147 if V else 110)], radius=3, fill=CYAN)
    return [part(shadowed(lg, 14, 150), (W - lg.width) // 2, y, 0.0, 20), part(shadowed(s, 10, 150), 0, 0, 0.45)]

def logo35_center(W=1920, H=1080, w=560, white=True):
    lg = logo("card_35", w, WHITE if white else None)
    return [part(shadowed(lg, 10, 120), (W - lg.width) // 2, (H - lg.height) // 2 - 10, 0.0, 20)]

def signature(W=1920, H=1080):
    """assinatura final: fundo branco com SIMESPI + 35 anos (padrão das peças aprovadas)."""
    bg = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    a = logo("card_simespi", 560 if W > 1200 else 640); b = logo("card_35", 420 if W > 1200 else 470)
    if W > 1200:
        gap = 150; tot = a.width + gap + b.width; x = (W - tot) // 2
        A = part(a, x, (H - a.height) // 2, 0.25, 18); B = part(b, x + a.width + gap, (H - b.height) // 2 - 6, 0.45, 18)
        ln = layer(W, H); ImageDraw.Draw(ln).rectangle((x + a.width + gap // 2 - 1, H // 2 - 90, x + a.width + gap // 2 + 1, H // 2 + 90), fill=(200, 222, 230))
        L = part(ln, 0, 0, 0.35, 0)
    else:
        A = part(a, (W - a.width) // 2, H // 2 - a.height - 90, 0.25, 18); B = part(b, (W - b.width) // 2, H // 2 + 60, 0.45, 18)
        ln = layer(W, H); ImageDraw.Draw(ln).rectangle((W // 2 - 90, H // 2 - 16, W // 2 + 90, H // 2 - 14), fill=(200, 222, 230)); L = part(ln, 0, 0, 0.35, 0)
    s = layer(W, H); ds = ImageDraw.Draw(s)
    tracked(ds, (W / 2, H - (130 if W > 1200 else 260)), "WWW.SIMESPI.COM.BR", mont(600, 26), NAVY, 6, "ms")
    return [part(bg, 0, 0, 0, 0), A, L, B, part(s, 0, 0, 0.7, 0)]

def wm35(W=1920, H=1080):
    lg = logo("card_35", 150 if W > 1200 else 170, WHITE); a = lg.split()[3].point(lambda v: int(v * 0.85)); lg.putalpha(a)
    return [part(shadowed(lg, 4, 70), W - lg.width - (60 if W > 1200 else 56), 48 if W > 1200 else 96, 0, 0)]

# ---------------- render do clipe animado
def render(parts, dur, outdir, name, fi=0.45, fo=0.35, W=1920, H=1080):
    """devolve (caminho_mov, x, y) do clipe com alfa, recortado à área útil."""
    os.makedirs(outdir, exist_ok=True)
    ims = [(np.array(p[0]).astype(np.float32), p[1], p[2], p[3], p[4]) for p in parts]
    # área útil
    x0, y0, x1, y1 = W, H, 0, 0
    for (a, x, y, dl, sl) in ims:
        al = a[:, :, 3] > 0
        if not al.any(): continue
        ys, xs = np.where(al); x0 = min(x0, x + xs.min()); x1 = max(x1, x + xs.max() + 1); y0 = min(y0, y + ys.min()); y1 = max(y1, y + ys.max() + 1 + max(0, sl))
    x0 -= x0 % 2; y0 -= y0 % 2; x1 = min(W, x1 + (x1 - x0) % 2); y1 = min(H, y1 + (y1 - y0) % 2)
    bw, bh = x1 - x0, y1 - y0
    key = hashlib.md5((name + str(dur) + str(fi) + str(fo) + str([(p[1], p[2], p[3], p[4], p[0].size, np.array(p[0])[::37, ::37].tobytes()) for p in parts])).encode()).hexdigest()[:8]
    out = f"{outdir}/{name}_{key}.mov"
    if os.path.exists(out): return out, x0, y0
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{bw}x{bh}", "-r", str(FPS), "-i", "-",
                            "-c:v", "qtrle", "-pix_fmt", "argb", out], stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    for k in range(n):
        t = k / FPS; fr = np.zeros((bh, bw, 4), np.float32)
        out_a = min(1.0, max(0.0, (dur - t) / fo)) if fo > 0 else 1.0
        for (a, x, y, dl, sl) in ims:
            u = (t - dl) / fi
            if u <= 0: continue
            u = min(1.0, u); e = 1 - (1 - u) ** 3; alpha = e * out_a
            if alpha <= 0: continue
            oy = int(round((1 - e) * sl))
            ph, pw = a.shape[:2]
            # região de destino
            dx, dy = x - x0, y - y0 + oy
            sx0, sy0 = max(0, -dx), max(0, -dy); ex, ey = min(pw, bw - dx), min(ph, bh - dy)
            if ex <= sx0 or ey <= sy0: continue
            src = a[sy0:ey, sx0:ex]; dst = fr[dy + sy0:dy + ey, dx + sx0:dx + ex]
            sa = src[:, :, 3:4] / 255.0 * alpha; da = dst[:, :, 3:4] / 255.0
            oa = sa + da * (1 - sa)
            rgb = (src[:, :, :3] * sa + dst[:, :, :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
            dst[:, :, :3] = rgb; dst[:, :, 3:4] = oa * 255
        enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); return out, x0, y0
