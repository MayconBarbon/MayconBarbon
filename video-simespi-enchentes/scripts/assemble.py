"""Monta o vídeo final: planos + grafismos (GCs, letterings, marca d'água, cartela) + legendas opcionais + mixagem.
Uso: assemble.py --sub | --nosub"""
import os, sys, json, re, difflib, unicodedata, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
from edl import SHOTS, SPEECH, END
SUB = "--sub" in sys.argv
W, H, FPS = 1080, 1920, 30
F = f"{S}/fonts"; G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
GD = f"{S}/gfx"; os.makedirs(GD, exist_ok=True)
NAVY = (10, 54, 67); CYAN = (59, 185, 216); WHITE = (255, 255, 255)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", s)
SERIF = lambda s: ImageFont.truetype(f"{F}/pf500i.woff", s)

def canvas(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def shadowed(lay, r=6, a=150, off=(2, 3)):
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, a), (0, 0), lay.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(r)); out = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    out.alpha_composite(sh, off); out.alpha_composite(lay); return out
def save(im, name): p = f"{GD}/{name}.png"; im.save(p); return p

# ---------- elementos
def wm35():
    lg = Image.open(f"{G}/card_35.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    w = 200; lg = lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
    a = lg.split()[3].point(lambda v: int(v * 0.88)); white = Image.new("RGBA", lg.size, WHITE + (0,)); white.putalpha(a)
    c = canvas(); c.alpha_composite(shadowed(white.copy() if False else white, 4, 60, (0, 2)), (W - w - 56, 96)); return c

def soft_band(y0, h, peak):
    """faixa escura com bordas suaves em cima e embaixo"""
    g = Image.new("L", (1, h))
    for y in range(h):
        u = y / (h - 1); v = min(1, u / 0.35, (1 - u) / 0.35); g.putpixel((0, y), int(peak * (0.5 - 0.5 * np.cos(np.pi * max(0, v)))))
    b = Image.new("RGBA", (W, h), (8, 20, 26, 255)); b.putalpha(g.resize((W, h))); c = canvas(); c.alpha_composite(b, (0, y0)); return c

GC_CYAN = (91, 196, 222); GC_ORANGE = (10, 54, 67); CAP_CYAN = (87, 186, 213); CAP_NEXT = (178, 222, 235)   # caixa do nome em marinho SIMESPI (sem laranja)
def pop(w, s): return ImageFont.truetype(f"{F}/pop{w}.woff", s)
def gc(name, role):
    """GC no padrão do vídeo 'Posse Festiva 2026 - SIMESPI': faixa ciano com o cargo + caixa laranja com o nome."""
    c = canvas(); d = ImageDraw.Draw(c)
    first, last = name.upper().split(" ", 1)
    fn = pop(800, 70); fr_ = pop(700, 34)
    lines = [role.upper()]
    if d.textlength(lines[0], font=fr_) > 760:
        wds = role.upper().split(); best = None
        for k in range(1, len(wds)):
            l1, l2 = " ".join(wds[:k]), " ".join(wds[k:]); m = max(d.textlength(l1, font=fr_), d.textlength(l2, font=fr_))
            if best is None or m < best[0]: best = (m, [l1, l2])
        lines = best[1]
    nw = d.textlength(first + " ", font=fn) + d.textlength(last, font=fn); rw = max(d.textlength(l, font=fr_) for l in lines)
    x0 = 110; bar_h = 56 + 42 * (len(lines) - 1); y0 = 1250 - bar_h
    bar_w = rw + 64
    ox, oy = x0 + 100, y0 + bar_h - 12; ow, oh = nw + 72, 104
    if ox + ow > W - 30: ox = W - 30 - ow
    d.rounded_rectangle((x0, y0, x0 + bar_w, y0 + bar_h), radius=14, fill=GC_CYAN)
    for i, l in enumerate(lines): d.text((x0 + 32, y0 + 28 + 42 * i), l, font=fr_, fill=WHITE, anchor="lm")
    d.rounded_rectangle((ox, oy, ox + ow, oy + oh), radius=18, fill=GC_ORANGE)
    tx = ox + 36
    d.text((tx, oy + oh / 2 + 3), first + " ", font=fn, fill=WHITE, anchor="lm")
    d.text((tx + d.textlength(first + " ", font=fn), oy + oh / 2 + 3), last, font=fn, fill=(214, 240, 248), anchor="lm")
    return shadowed(c, 6, 70, (0, 3))

def donors():
    c = canvas(); lay = canvas(); d = ImageDraw.Draw(lay); x, y = 96, 380
    box = canvas(); ImageDraw.Draw(box).rounded_rectangle((60, y - 96, 60 + 880, y + 232), radius=24, fill=NAVY + (232,)); c.alpha_composite(box)
    d.rectangle((x, y - 62, x + 64, y - 55), fill=CYAN)
    d.text((x, y), "Doação", font=mont(500, 36), fill=WHITE, anchor="ls")
    d.text((x, y + 70), "SIMESPI  •  COMESPI", font=mont(700, 58), fill=WHITE, anchor="ls")
    d.text((x, y + 128), "e as empresas associadas", font=mont(300, 34), fill=WHITE, anchor="ls")
    d.text((x, y + 194), "Fundiart  •  TR Equipamentos", font=mont(700, 52), fill=(150, 228, 248), anchor="ls")
    c.alpha_composite(lay); return c

def opening(line):
    lay = canvas(); d = ImageDraw.Draw(lay)
    if line == 1:
        d.rectangle((W / 2 - 34, 812, W / 2 + 34, 818), fill=CYAN)
        d.text((W / 2, 900), "Piracicaba, dezembro de 2026", font=mont(600, 50), fill=WHITE, anchor="ms")
    else:
        d.text((W / 2, 1000), "Áreas da cidade foram", font=SERIF(66), fill=WHITE, anchor="ms")
        d.text((W / 2, 1082), "invadidas pela água.", font=SERIF(66), fill=WHITE, anchor="ms")
    return shadowed(lay, 8, 170)

def key_line():
    lay = canvas(); d = ImageDraw.Draw(lay); y = 196
    box = canvas(); ImageDraw.Draw(box).rounded_rectangle((44, y - 70, 44 + 560, y + 92), radius=20, fill=NAVY + (228,))
    d.rectangle((80, y - 42, 140, y - 36), fill=CYAN)
    d.text((80, y + 6), "Direto para as", font=mont(600, 42), fill=WHITE, anchor="ls")
    d.text((80, y + 62), "famílias atingidas", font=mont(700, 50), fill=CYAN, anchor="ls")
    c = canvas(); c.alpha_composite(box); c.alpha_composite(lay); return c

def final_line():
    lay = canvas(); d = ImageDraw.Draw(lay)
    d.rectangle((W / 2 - 34, 400, W / 2 + 34, 406), fill=CYAN)
    d.text((W / 2, 500), "Juntos por", font=mont(700, 76), fill=WHITE, anchor="ms")
    d.text((W / 2, 600), "Piracicaba.", font=SERIF(96), fill=WHITE, anchor="ms")
    c = canvas(); v = Image.new("RGBA", (W, H), (8, 20, 26, 0))
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m); dm.ellipse((-200, 220, W + 200, 820), fill=140); m = m.filter(ImageFilter.GaussianBlur(120))
    v.putalpha(m); c.alpha_composite(v); c.alpha_composite(shadowed(lay, 8, 170)); return c

def card():
    c = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    lg = Image.open(f"{G}/card_simespi.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    w = 700; lg = lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
    c.alpha_composite(lg, ((W - w) // 2, (H - lg.height) // 2 - 40)); return c

# ---------- legendas (alinhadas às palavras da transcrição)
def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(ch for ch in w if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)
TR = json.load(open(f"{S}/w/8386.json"))
ALLW = [(w.strip(), a, b) for s in TR for (w, a, b) in s["words"]]
EQ = {"simesp": "simespi", "valkyria": "valkiria", "precadastro": "precadastro", "100": "100", "acolha": "acolhe"}
def caption_chunks():
    out = []
    for (t0, a, b, who, text) in SPEECH:
        ws = [(w, s, e) for (w, s, e) in ALLW if s >= a - 0.05 and e <= b + 0.05]
        cw = text.split(); A = [EQ.get(norm(x), norm(x)) for x in cw]; B = [EQ.get(norm(w), norm(w)) for w, _, _ in ws]
        tm = [None] * len(cw); sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op in ("equal", "replace"):
                for k in range(i2 - i1):
                    j = min(j1 + int(k * (j2 - j1) / max(1, i2 - i1)), j2 - 1) if j2 > j1 else None
                    if j is not None: tm[i1 + k] = (ws[j][1], ws[j][2])
        for i in range(len(tm)):
            if tm[i] is None:
                p = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), a); q = next((tm[j][0] for j in range(i + 1, len(tm)) if tm[j]), b)
                tm[i] = (p, max(p + 0.05, q))
        cur = []
        for k, (w, (s, e)) in enumerate(zip(cw, tm)):
            cur.append((w, s, e))
            if (re.search(r"[.,:;!?]$", w) and len(cur) >= 3) or len(cur) >= 6 or k == len(cw) - 1:
                out.append((t0 + cur[0][1] - a - 0.05, t0 + cur[-1][2] - a + 0.20, " ".join(x for x, _, _ in cur))); cur = []
    for i in range(len(out) - 1): out[i] = (out[i][0], min(out[i][1], out[i + 1][0]), out[i][2])
    return out

def caption_words():
    """como caption_chunks, mas mantém o tempo de cada palavra; blocos curtos (até 3 palavras / 24 caracteres)."""
    out = []
    for (t0, a, b, who, text) in SPEECH:
        ws = [(w, s_, e) for (w, s_, e) in ALLW if s_ >= a - 0.05 and e <= b + 0.05]
        cw = text.split(); A = [EQ.get(norm(x), norm(x)) for x in cw]; B = [EQ.get(norm(w), norm(w)) for w, _, _ in ws]
        tm = [None] * len(cw); sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op in ("equal", "replace") and j2 > j1:
                for k in range(i2 - i1):
                    j = min(j1 + int(k * (j2 - j1) / max(1, i2 - i1)), j2 - 1); tm[i1 + k] = (ws[j][1], ws[j][2])
        for i in range(len(tm)):
            if tm[i] is None:
                p_ = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), a); q = next((tm[j][0] for j in range(i + 1, len(tm)) if tm[j]), b)
                tm[i] = (p_, max(p_ + 0.05, q))
        cur = []
        for k, (w, (s_, e)) in enumerate(zip(cw, tm)):
            cur.append((w, t0 + s_ - a, t0 + e - a))
            ln = len(" ".join(x for x, _, _ in cur))
            if re.search(r"[.,:;!?]$", w) or len(cur) >= 3 or ln >= 20 or k == len(cw) - 1:
                out.append([cur[0][1] - 0.04, cur[-1][2] + 0.18, cur]); cur = []
    for i in range(len(out) - 1): out[i][1] = min(out[i][1], out[i + 1][0])
    return out

def render_caption_layer(caps):
    f = pop(700, 50); cache = {}
    def img(ws, k):
        key = (id(ws), k)
        if key in cache: return cache[key]
        lay = canvas(); d = ImageDraw.Draw(lay)
        words = [w.rstrip(",;:") if i < len(ws) - 1 else w.rstrip(",;:") for i, (w, _, _) in enumerate(ws)]
        sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in words) + sp * (len(words) - 1)
        x = (W - tw) / 2; y = 1480; pad_x, pad_y = 28, 16
        d.rounded_rectangle((x - pad_x, y - 34 - pad_y, x + tw + pad_x, y + 30 + pad_y), radius=14, fill=(255, 255, 255, 248))
        for i, w in enumerate(words):
            d.text((x, y), w, font=f, fill=CAP_CYAN if i < k else CAP_NEXT, anchor="lm"); x += d.textlength(w, font=f) + sp
        out = np.array(shadowed(lay, 6, 60, (0, 3))); cache[key] = out; return out
    path = f"{S}/captions_layer.mov"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "qtrle", "-pix_fmt", "argb", path], stdin=subprocess.PIPE)
    blank = np.zeros((H, W, 4), np.uint8)
    for fi in range(int(END * FPS)):
        t = fi / FPS; fr_ = blank
        for a_, b_, ws in caps:
            if a_ <= t < b_:
                k = sum(1 for _, s_, _ in ws if s_ <= t + 0.02); fr_ = img(ws, max(1, k))
                al = min(1, (t - a_) / 0.08, (b_ - t) / 0.08)
                if al < 1: fr_ = fr_.copy(); fr_[:, :, 3] = (fr_[:, :, 3] * al).astype(np.uint8)
                break
        enc.stdin.write(fr_.tobytes())
    enc.stdin.close(); enc.wait(); return path

def caption_png(text):
    lay = canvas(); d = ImageDraw.Draw(lay); f = mont(600, 46); maxw = W - 160
    words = text.split(); lines = [[]]
    for w in words:
        if lines[-1] and d.textlength(" ".join(lines[-1] + [w]), font=f) > maxw: lines.append([])
        lines[-1].append(w)
    y = 1470 - (len(lines) - 1) * 62
    for ln in lines:
        d.text((W / 2, y), " ".join(ln), font=f, fill=WHITE, anchor="ms", stroke_width=2, stroke_fill=(10, 20, 25, 150)); y += 62
    return shadowed(lay, 6, 230, (2, 3))

# ---------- lista de overlays: (png, t0, t1, fade_in, fade_out)
OV = [
    (save(opening(1), "op1"), 0.35, 4.75, 0.5, 0.35),
    (save(opening(2), "op2"), 1.55, 4.75, 0.6, 0.35),
    (save(wm35(), "wm35"), 0.0, 71.7, 0.6, 0.3),
    (save(gc("Erick Gomes", "Vice-presidente do SIMESPI"), "gc_erick"), 5.15, 8.70, 0.3, 0.3),
    (save(gc("Valkíria Callovi", "Presidente do Fundo Social de Solidariedade de Piracicaba"), "gc_valk"), 16.00, 19.90, 0.3, 0.3),
    (save(donors(), "donors"), 25.30, 33.90, 0.4, 0.4),
    (save(key_line(), "key"), 41.70, 47.20, 0.4, 0.35),
    (save(final_line(), "final"), 67.40, 71.85, 0.6, 0.4),
]
CAPMOV = None
if SUB:
    caps = caption_words(); json.dump([(a_, b_, " ".join(w for w, _, _ in ws)) for a_, b_, ws in caps], open(f"{S}/captions.json", "w"), ensure_ascii=False, indent=0)
    CAPMOV = render_caption_layer(caps)
save(card(), "card")

# ---------- vídeo base (concat)
with open(f"{S}/concat.txt", "w") as fh:
    for i, sh in enumerate(SHOTS):
        if sh[2] != "CARD": fh.write(f"file '{S}/shots/s{i:02d}.mp4'\n")
base = f"{S}/out_base.mp4"
if not os.path.exists(base) or "--rebase" in sys.argv:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/concat.txt", "-c", "copy", base], check=True)
card_t = [x[0] for x in SHOTS if x[2] == "CARD"][0]

# ---------- áudio
SR = 48000; n = int(END * SR)
def load(p, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error", "-y"] + (["-ss", f"{ss}"] if ss is not None else []) + (["-t", f"{t}"] if t is not None else []) + \
          ["-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout, np.float32).copy()
def fade(x, a=0.04, b=0.06):
    fa, fb = int(a * SR), int(b * SR); x[:fa] *= np.linspace(0, 1, fa); x[-fb:] *= np.linspace(1, 0, fb); return x
# voz: limpeza no arquivo inteiro e recorte das falas
clean = f"{S}/w/8386_clean.wav"
if not os.path.exists(clean):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/src/IMG_8386.MOV", "-ac", "1", "-ar", str(SR), "-af",
                    "highpass=f=90,afftdn=nf=-28:nr=12,equalizer=f=250:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.4:g=2.2,"
                    "acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=3", clean], check=True)
cv, _ = sf.read(clean)
VO = np.zeros(n)
for (t0, a, b, who, _) in SPEECH:
    seg = fade(cv[int(a * SR):int(b * SR)].astype(np.float64).copy()); i = int(t0 * SR); VO[i:i + len(seg)] += seg[:n - i]
# som ambiente dos planos (só velocidade normal; mais presente nos trechos sem fala)
AMB = np.zeros(n)
for (t0, dur, name, inp, spd, *_r) in SHOTS:
    if name in ("CARD", "OPEN", "IMG_8386") or spd < 1: continue
    x = fade(load(f"{S}/src/{name}.MOV", inp, dur).astype(np.float64), 0.08, 0.12); i = int(t0 * SR); AMB[i:i + len(x)] += x[:n - i]
amb_env = np.full(n, 0.10)
for a, b in ((25.0, 30.5), (63.3, 72.0)): amb_env[int(a * SR):int(b * SR)] = 0.32
amb_env = np.convolve(amb_env, np.ones(int(0.3 * SR)) / int(0.3 * SR), "same"); AMB *= amb_env
AMB[int(card_t * SR):] *= np.linspace(1, 0, n - int(card_t * SR)) ** 2
# trilha com ducking sob a voz
mus = load(f"{S}/mus/m1.mp3").astype(np.float64); M = np.zeros(n); M[:min(n, len(mus))] = mus[:n]
env = np.abs(VO); k = int(0.08 * SR); env = np.convolve(env, np.ones(k) / k, "same")
duck = 1 - 0.78 * np.clip(env / 0.02, 0, 1); k = int(0.45 * SR); duck = np.convolve(duck, np.ones(k) / k, "same")
mlev = np.full(n, 0.55); mlev[int(63.3 * SR):int(72 * SR)] = 0.85; mlev[:int(5 * SR)] = 0.8
mlev = np.convolve(mlev, np.ones(int(0.8 * SR)) / int(0.8 * SR), "same")
M *= duck * mlev; M[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
mix = VO * 1.0 + AMB + M
sf.write(f"{S}/mix_raw.wav", mix, SR, subtype="FLOAT")
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{S}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
j = json.loads(o[o.rindex("{"):o.rindex("}") + 1]); gain = -14 - float(j["input_i"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/mix_raw.wav", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=0",
                "-ac", "2", "-ar", str(SR), f"{S}/mix.wav"], check=True)

# ---------- composição final
args = ["ffmpeg", "-v", "error", "-y", "-i", base, "-loop", "1", "-framerate", str(FPS), "-t", f"{END - card_t + 0.1}", "-i", f"{GD}/card.png"]
for p, *_ in OV: args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{END + 0.5}", "-i", p]
if CAPMOV: args += ["-i", CAPMOV]
args += ["-i", f"{S}/mix.wav"]
fc = [f"[0:v]setpts=PTS-STARTPTS,format=yuv420p[b0]",
      f"[1:v]format=rgba,fade=in:st=0:d=0.45:alpha=1,setpts=PTS-STARTPTS+{card_t}/TB[cd]",
      f"[b0]tpad=stop_mode=clone:stop_duration=4[b1]", f"[b1][cd]overlay=eof_action=pass:format=auto[v0]"]
prev = "v0"
for k, (p, a, b, fi, fo) in enumerate(OV):
    fc.append(f"[{k + 2}:v]format=rgba,trim=duration={b:.3f},fade=in:st={a:.3f}:d={fi}:alpha=1,fade=out:st={b - fo:.3f}:d={fo}:alpha=1[o{k}]")
    fc.append(f"[{prev}][o{k}]overlay=enable='between(t,{a:.3f},{b:.3f})':format=auto[v{k + 1}]"); prev = f"v{k + 1}"
if CAPMOV:
    fc.append(f"[{len(OV) + 2}:v]format=rgba,setpts=PTS-STARTPTS[capv]"); fc.append(f"[{prev}][capv]overlay=eof_action=pass:format=auto[vc]"); prev = "vc"
fc.append(f"[{prev}]trim=duration={END},format=yuv420p[vout]")
open(f"{S}/fc.txt", "w").write(";\n".join(fc))
OUT = f"{S}/out_{'legendado' if SUB else 'sem_legenda'}.mp4"
args += ["-filter_complex_script", f"{S}/fc.txt", "-map", "[vout]", "-map", f"{len(OV) + 2 + (1 if CAPMOV else 0)}:a", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
         "-profile:v", "high", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-r", "30",
         "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-t", f"{END}", OUT]
subprocess.run(args, check=True)
print("ok", OUT, "ganho", round(gain, 2))
