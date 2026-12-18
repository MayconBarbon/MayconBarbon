"""Monta a Retrospectiva: segmentos (seg.py) + grafismos animados (gfx.py) + falas (separadas da trilha original quando possível)
+ trilha guia (music.py) + SFX. Uso: assemble.py [--fmt h|v] [--out nome]"""
import os, sys, json, subprocess, importlib, numpy as np, soundfile as sf
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import seg as SG, gfx as GX
FMT = sys.argv[sys.argv.index("--fmt") + 1] if "--fmt" in sys.argv else "h"
EDLMOD = sys.argv[sys.argv.index("--edl") + 1] if "--edl" in sys.argv else "edl"
E = importlib.import_module(EDLMOD)
W, H = (1920, 1080) if FMT == "h" else (1080, 1920)
OUTN = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else f"retro_{FMT}"
FIN = SG.FIN; SR = 48000; FPS = 30
END = E.END
os.makedirs(f"{S}/build", exist_ok=True)

# ---------- 1) vídeo base
paths = SG.render_all(E.SEGS, W, H, f"{S}/segs_{FMT}")
with open(f"{S}/build/concat_{OUTN}.txt", "w") as fh:
    for p in paths: fh.write(f"file '{p}'\n")
base = f"{S}/build/base_{OUTN}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/build/concat_{OUTN}.txt", "-c", "copy", base], check=True)
_bd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", base]))
assert abs(_bd - E.END) < 0.25, f"base {_bd} != END {E.END}"

# ---------- 2) grafismos
V = FMT == "v"
import assemble_gfx as AG
def build(g): return AG.build(g, W, H)
OV = []
for i, g in enumerate(E.GFX):
    fo = 0.5 if g["kind"] in ("chapter", "statement", "logo35_center") else (0.0001 if g["kind"] == "signature" else 0.35)
    fi = 0.0001 if g["kind"] == "signature" else 0.5
    mov, x, y = GX.render(build(g), g["d"], f"{S}/gfxc_{FMT}", f"{i:02d}_{g['kind']}", fi=fi, fo=fo, W=W, H=H)
    OV.append((mov, x, y, g["t0"]))
wm_t = getattr(E, "WM", (15.0, END - 6.5))
wm, wx, wy = GX.render(GX.wm35(W, H), wm_t[1] - wm_t[0], f"{S}/gfxc_{FMT}", "wm35", fi=0.6, fo=0.6, W=W, H=H)
OV.insert(0, (wm, wx, wy, wm_t[0]))

# ---------- 3) áudio
n = int(END * SR)
def load(p, ss, t):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0, ss):.3f}", "-t", f"{t:.3f}", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout, np.float32).astype(np.float64)
def fade(x, a=0.05, b=0.12):
    fa, fb = min(len(x), int(a * SR)), min(len(x), int(b * SR)); x[:fa] *= np.linspace(0, 1, fa); x[len(x) - fb:] *= np.linspace(1, 0, fb); return x
VOX = f"{S}/vox"; os.makedirs(VOX, exist_ok=True)
def voice(f, a, b):
    """trecho de fala; usa a versão com voz isolada (demucs) se existir, senão o áudio do vídeo finalizado."""
    key = f"{VOX}/{f}_{a:.2f}_{b:.2f}"
    if os.path.exists(key + "_vocals.wav"):
        x, sr = sf.read(key + "_vocals.wav"); x = x.mean(axis=1) if x.ndim > 1 else x
        pad = 0.5; x = x[int((pad if a >= pad else a) * SR):][: int((b - a) * SR)]; return x.astype(np.float64)
    return load(f"{FIN}/{f}.mp4", a, b - a)
VO = np.zeros(n)
for s in E.SPEECH:
    x = fade(voice(s["f"], s["a"], s["b"]) * s.get("g", 1.0)); i = int(s["t0"] * SR); VO[i:i + len(x)] += x[:max(0, n - i)]
# nivela a voz (alvo ~ -20 dBFS RMS por trecho)
for s in E.SPEECH:
    i0, i1 = int(s["t0"] * SR), int((s["t0"] + s["b"] - s["a"]) * SR); seg_ = VO[i0:i1]
    r = np.sqrt(np.mean(seg_ ** 2)) + 1e-9; VO[i0:i1] *= min(4.0, 0.10 / r)
mus_p = f"{S}/build/music_{OUTN}.wav"
if not os.path.exists(mus_p) or "--remus" in sys.argv:
    subprocess.run([sys.executable, f"{S}/" + os.environ.get("MUSIC_GEN", "music.py"), mus_p, f"{END:.2f}", json.dumps(E.MUSIC_SECT), json.dumps(E.HITS)], check=True)
M, _ = sf.read(mus_p); M = M[:n]; M = np.pad(M, ((0, n - len(M)), (0, 0)))
from scipy.signal import fftconvolve as _fc; env = _fc(np.abs(VO), np.ones(int(0.08 * SR)) / int(0.08 * SR), "same")
duck = 1 - float(os.environ.get("DUCK", "0.72")) * np.clip(env / 0.03, 0, 1); from scipy.signal import fftconvolve; duck = fftconvolve(duck, np.ones(int(0.5 * SR)) / int(0.5 * SR), "same")
M = M * (duck * 0.9)[:, None]
# SFX: whoosh nas aberturas de bloco
rng = np.random.default_rng(3); SFX = np.zeros(n)
for t in E.WHOOSH:
    d = 0.9; k = int(d * SR); x = rng.standard_normal(k); u = np.linspace(0, 1, k)
    from scipy.signal import butter, sosfilt
    y = np.zeros(k)
    for j in range(0, k, 2400):
        w = u[j]; seg_ = x[j:j + 2400]; y[j:j + len(seg_)] = sosfilt(butter(2, [300 + 2500 * w, 1500 + 7000 * w], "band", fs=SR, output="sos"), seg_)
    y *= np.sin(np.pi * u) ** 2 * 0.05; i = int((t - d * 0.7) * SR); SFX[max(0, i):i + k] += y[max(0, -i):][: n - max(0, i)]
mix = M + (VO + SFX)[:, None]
sf.write(f"{S}/build/mix_raw_{OUTN}.wav", mix.astype(np.float32), SR, subtype="FLOAT")
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{S}/build/mix_raw_{OUTN}.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(o[o.rindex("{"):o.rindex("}") + 1]); gain = -14 - float(j["input_i"])
mixp = f"{S}/build/mix_{OUTN}.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/build/mix_raw_{OUTN}.wav", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=0", "-ar", str(SR), mixp], check=True)
sf.write(f"{S}/build/sfx_{OUTN}.wav", SFX.astype(np.float32), SR); sf.write(f"{S}/build/vo_{OUTN}.wav", VO.astype(np.float32), SR); sf.write(f"{S}/build/mus_ducked_{OUTN}.wav", M.astype(np.float32), SR)

# ---------- 4) composição
args = ["ffmpeg", "-v", "error", "-y", "-i", base]
for (mov, x, y, t0) in OV: args += ["-itsoffset", f"{t0:.3f}", "-i", mov]
args += ["-i", mixp]
fc = ["[0:v]setpts=PTS-STARTPTS,format=yuv420p[v0]"]; prev = "v0"
for k, (mov, x, y, t0) in enumerate(OV):
    fc.append(f"[{prev}][{k + 1}:v]overlay=x={x}:y={y}:eof_action=pass:format=auto[v{k + 1}]"); prev = f"v{k + 1}"
fc.append(f"[{prev}]trim=duration={END:.3f},format=yuv420p[vout]")
open(f"{S}/build/fc_{OUTN}.txt", "w").write(";\n".join(fc))
OUT = f"{S}/build/{OUTN}.mp4"
args += ["-filter_complex_script", f"{S}/build/fc_{OUTN}.txt", "-map", "[vout]", "-map", f"{len(OV) + 1}:a", "-c:v", "libx264", "-preset", "slow",
         "-b:v", "14M" if FMT == "h" else "12M", "-maxrate", "20M", "-bufsize", "30M", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-r", "30", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-t", f"{END:.3f}", OUT]
subprocess.run(args, check=True)
print("ok", OUT, "ganho", round(gain, 2))
