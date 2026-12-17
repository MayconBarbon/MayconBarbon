"""Trilha GUIA orquestral (síntese própria, sem samples) — Retrospectiva SIMESPI 2026, versão "realização / homenagem".
Três faixas diferentes, emendadas com fusão de 1,6 s SOB falas (aniversário e encerramento), para a emenda não aparecer:
 1) Inspiração  100 BPM, Ré maior: spiccato de cordas em colcheias, piano, pizzicato, violino entra na metade
 2) Conquista   116 BPM, Sol maior: ostinato de cordas em semicolcheias, graves marcados, percussão épica, violino solo
 3) Homenagem    88 BPM, Ré maior: cordas legato crescendo, violino solo expressivo, tímpanos, acorde final.
Mesma interface de music.py: saida.wav DUR SECT HITS"""
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; BPM = 96; BEAT = 60 / BPM; BAR = 4 * BEAT
OUT = sys.argv[1]; DUR = float(sys.argv[2]); SECT = json.loads(sys.argv[3]); HITS = json.loads(sys.argv[4]) if len(sys.argv) > 4 else []
N = int(SR * DUR); rng = np.random.default_rng(7)
bus = {k: np.zeros((2, N)) for k in ("pad", "keys", "str", "bass", "drm", "fx")}
def midi(n): return 440 * 2 ** ((n - 69) / 12)
def put(b, sig, t, pan=0.0, g=1.0):
    i = int(round(t * SR))
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    s = sig[:N - i] * g; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[b][0, i:i + len(s)] += s * l; bus[b][1, i:i + len(s)] += s * r
def env(n, a, d, s, r, sus):
    e = np.ones(n) * s; A, D, R = int(a * SR), int(d * SR), int(r * SR); H = max(0, int(sus * SR))
    e[:A] = np.linspace(0, 1, A) if A else 1
    e[A:A + D] = np.linspace(1, s, len(e[A:A + D]))
    if H + R < n: e[H:H + R] = np.linspace(e[min(H, n - 1)], 0, len(e[H:H + R])); e[H + R:] = 0
    return e
def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR / 2.2) / (SR / 2), "low", output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), "high", output="sos"), x)

def piano(note, dur, vel=0.5):
    n = int((dur + 2.5) * SR); t = np.arange(n) / SR; f = midi(note); x = np.zeros(n)
    for h in range(1, 9):
        fh = f * h * (1 + 0.0004 * h * h); x += np.sin(2 * np.pi * fh * t) * (0.6 / h ** 1.3) * np.exp(-t * (0.9 + 0.55 * h))
    x *= env(n, 0.004, 0.1, 1, 0.5, dur + 0.3); x += 0.02 * rng.standard_normal(n) * np.exp(-t * 60)
    return lp(x, 2200 + 2600 * vel) * vel
def string(note, dur, att=0.8, bright=1800):
    n = int((dur + 1.4) * SR); t = np.arange(n) / SR; f = midi(note); x = np.zeros(n)
    for dt in (-0.07, 0.0, 0.06):
        ph = 2 * np.pi * f * (1 + dt / 100) * t + 0.002 * np.sin(2 * np.pi * 5.2 * t)
        x += (2 / np.pi) * np.arctan(np.tan(ph / 2 + 1e-9)) * 0.33   # serra
    x = lp(x, bright, 2); return x * env(n, att, 0.3, 0.9, 1.2, dur)
def pad(note, dur):
    n = int((dur + 2) * SR); t = np.arange(n) / SR; f = midi(note)
    x = sum(np.sin(2 * np.pi * f * k * (1 + dd) * t) / k ** 1.6 for k in (1, 2, 3, 4) for dd in (-0.002, 0.002))
    return lp(x, 1400) * env(n, 1.5, 0.5, 0.85, 1.8, dur) * 0.25
def sub(note, dur):
    n = int((dur + 0.4) * SR); t = np.arange(n) / SR; f = midi(note)
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t); return lp(x, 300) * env(n, 0.01, 0.2, 0.8, 0.3, dur)
def kick(g=1):
    n = int(0.5 * SR); t = np.arange(n) / SR; fr = 45 + 110 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 7) * g
def boom(g=1):   # impacto cinematográfico
    n = int(3.5 * SR); t = np.arange(n) / SR; fr = 32 + 70 * np.exp(-t * 9)
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 1.6) + lp(rng.standard_normal(n), 900) * np.exp(-t * 5) * 0.5
    return x * g
def snare(g=1):
    n = int(0.35 * SR); t = np.arange(n) / SR
    return (hp(rng.standard_normal(n), 1500) * np.exp(-t * 18) * 0.6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25) * 0.5) * g
def tick(g=1):
    n = int(0.06 * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 7000) * np.exp(-t * 90) * g
def riser(d, g=1):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); out = np.zeros(n)
    for k in range(0, n, SR // 20):
        u = k / n; seg = x[k:k + SR // 20]; out[k:k + len(seg)] = lp(hp(seg, 300 + 3000 * u), 800 + 9000 * u)
    return out * (t / d) ** 2.2 * g

def bowed(note, dur, att=0.06, bright=3200, vib=0.0045, g=1.0):
    """violino/viola solo: serra com vibrato que cresce, brilho com formante"""
    n = int((dur + 0.8) * SR); t = np.arange(n) / SR; f = midi(note)
    vd = vib * np.clip(t / 0.35, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * (1 + vd * np.sin(2 * np.pi * 5.6 * t))) / SR
    x = (2 / np.pi) * np.arctan(np.tan(ph / 2 + 1e-9)) * 0.5
    x = lp(x, bright, 2) + 0.35 * hp(lp(x, 3400, 2), 2200, 2)
    return x * env(n, att, 0.2, 0.85, 0.45, dur) * g
def spicc(note, g=1.0, bright=3600):
    n = int(0.28 * SR); t = np.arange(n) / SR; f = midi(note)
    x = sum((2 / np.pi) * np.arctan(np.tan(np.pi * f * (1 + dd) * t + 1e-9)) for dd in (-0.003, 0.0, 0.003)) / 3
    return lp(x, bright, 2) * np.exp(-t * 16) * np.clip(t / 0.006, 0, 1) * g
def pizz(note, g=1.0):
    n = int(0.6 * SR); t = np.arange(n) / SR; f = midi(note)
    return lp(np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t), 900) * np.exp(-t * 7) * g
def timp(note=38, g=1.0):
    n = int(1.6 * SR); t = np.arange(n) / SR; f = midi(note) * (1 + 0.04 * np.exp(-t * 20))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.8) + lp(rng.standard_normal(n), 400) * np.exp(-t * 25) * 0.4
    return x * g
def tom(g=1.0):
    n = int(0.7 * SR); t = np.arange(n) / SR; fr = 70 + 60 * np.exp(-t * 18)
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 6) + hp(rng.standard_normal(n), 900) * np.exp(-t * 40) * 0.25) * g

CH = {"D": [50, 57, 62, 66, 69], "A": [45, 52, 57, 61, 64], "Bm": [47, 54, 59, 62, 66], "G": [43, 50, 55, 59, 62],
      "Em": [40, 52, 55, 59, 64], "C": [48, 55, 60, 64, 67], "F#m": [42, 54, 57, 61, 66]}
TRK = {1: dict(bpm=100, prog=["D", "A", "Bm", "G"]),
       2: dict(bpm=116, prog=["Em", "C", "G", "D"]),
       3: dict(bpm=88, prog=["G", "D", "A", "Bm", "G", "D", "Em", "A"])}
MEL = {1: [74, 73, 71, 69, 71, 73, 74, 76], 2: [76, 79, 78, 74, 76, 72, 74, 78], 3: [78, 76, 74, 73, 74, 76, 78, 81]}
XF = 1.6
stems = []
for a, b, m in SECT:
    if m == 4:
        st = {k: np.zeros((2, N)) for k in bus}; bus_bak = bus
        globals()["bus"] = st
        t0 = a
        for j, nn in enumerate(CH["D"]): put("str", string(nn + (12 if j > 2 else 0), 4.0, 0.15, 2600), t0, (j - 2) / 3, 0.09)
        put("str", bowed(81, 3.5, 0.1, 3600, g=0.16), t0, 0.15); put("keys", piano(62 + 12, 4, 0.5), t0); put("keys", piano(50, 4, 0.45), t0)
        put("bass", sub(38, 4.0), t0, 0, 0.55); put("drm", timp(38, 0.8), t0); put("drm", boom(0.4), t0)
        globals()["bus"] = bus_bak; stems.append((a, b, st)); continue
    cfg = TRK[m]; BEAT = 60 / cfg["bpm"]; BAR = 4 * BEAT; S8 = BEAT / 2; S16 = BEAT / 4
    st = {k: np.zeros((2, N)) for k in bus}; bus_bak = bus; globals()["bus"] = st
    a0 = max(0, a - XF); nb = int(np.ceil((b + XF - a0) / BAR))
    for k in range(nb):
        t0 = a0 + k * BAR; u = k / max(1, nb - 1); ch = CH[cfg["prog"][k % len(cfg["prog"])]]
        root = ch[0] - 12 if ch[0] > 44 else ch[0]
        if m == 1:
            g = 0.6 + 0.4 * u
            for s8 in range(8):   # spiccato em colcheias (violas/violinos 2)
                nn = [ch[2], ch[3], ch[4], ch[3]][s8 % 4] + 12
                put("str", spicc(nn, 0.10 * g * (1.25 if s8 % 2 == 0 else 1)), t0 + s8 * S8, 0.3 if s8 % 2 else -0.3)
            for s8 in (0, 3, 6): put("bass", pizz(root + 12, 0.35 * g), t0 + s8 * S8, -0.2)
            put("bass", sub(root, BAR * 0.95), t0, 0, 0.3 * g)
            for b4 in range(4): put("keys", piano(ch[1 + b4] + 12, BEAT, 0.26), t0 + b4 * BEAT, (b4 - 1.5) * 0.2)
            put("str", string(ch[2], BAR, 0.5, 1500), t0, -0.3, 0.06 * g); put("str", string(ch[4], BAR, 0.5, 1500), t0, 0.3, 0.05 * g)
            put("drm", tom(0.35 * g), t0); put("drm", tom(0.22 * g), t0 + 2 * BEAT)
            for b4 in range(4): put("drm", tick(0.05), t0 + b4 * BEAT + S8, 0.3)
            if k >= 4:   # violino solo entra
                m0 = MEL[1][(2 * k) % 8]; m1 = MEL[1][(2 * k + 1) % 8]
                put("str", bowed(m0, BEAT * 1.8, g=0.15 * g), t0, 0.1); put("str", bowed(m1, BEAT * 1.8, g=0.13 * g), t0 + 2 * BEAT, 0.1)
        elif m == 2:
            g = 0.7 + 0.3 * u
            arp = [ch[1], ch[2], ch[3], ch[2], ch[4], ch[3], ch[2], ch[3]]
            for s16 in range(16):   # ostinato em semicolcheias
                put("str", spicc(arp[s16 % 8] + 12, 0.08 * g * (1.3 if s16 % 4 == 0 else 1), 4200), t0 + s16 * S16, 0.35 if s16 % 2 else -0.35)
            for s8 in range(8): put("bass", spicc(root + (12 if s8 % 2 else 0), 0.22 * g, 900), t0 + s8 * S8, 0)
            put("bass", sub(root, BAR * 0.95), t0, 0, 0.4 * g)
            for j, nn in enumerate(ch[1:]): put("pad", string(nn + 12, BAR, 0.3, 2200), t0, (j - 1.5) / 3, 0.035 * g)   # "metais" suaves
            put("drm", kick(0.7 * g), t0); put("drm", kick(0.5 * g), t0 + 1.5 * BEAT); put("drm", kick(0.6 * g), t0 + 2 * BEAT)
            put("drm", snare(0.22 * g), t0 + BEAT); put("drm", snare(0.26 * g), t0 + 3 * BEAT)
            put("drm", tom(0.3 * g), t0 + 3.5 * BEAT)
            if k % 4 == 3:
                for j in range(4): put("drm", tom(0.18 + 0.06 * j), t0 + 3 * BEAT + j * S16)
            mel = MEL[2]; put("str", bowed(mel[(2 * k) % 8], BEAT * 1.9, 0.05, 3800, g=0.17 * g), t0, 0.1)
            put("str", bowed(mel[(2 * k + 1) % 8], BEAT * 1.4, 0.05, 3800, g=0.15 * g), t0 + 2 * BEAT, 0.1)
            put("str", bowed(mel[(2 * k + 1) % 8] - 2, BEAT * 0.45, 0.03, 3800, g=0.12 * g), t0 + 3.5 * BEAT, 0.1)
        elif m == 3:
            g = 0.55 + 0.6 * u
            for j, nn in enumerate(ch):   # cordas legato largas
                put("str", string(nn + (12 if j > 2 else 0), BAR, 0.5, 1500 + 1800 * u), t0, (j - 2) / 3, 0.075 * g)
            put("bass", sub(root, BAR * 0.95), t0, 0, 0.45 * g)
            for b4 in range(4): put("keys", piano(ch[1 + b4 % 4] + 12, BEAT, 0.3), t0 + b4 * BEAT, (b4 - 1.5) * 0.2)
            mel = MEL[3]; put("str", bowed(mel[k % 8], BAR * 0.95, 0.12, 3400, 0.006, g=0.2 * g), t0, 0.12)
            if u > 0.3:
                for s8 in range(8): put("str", spicc(ch[3] + 12, 0.06 * g), t0 + s8 * S8, 0.3 if s8 % 2 else -0.3)
                put("drm", timp(root + 12 if root + 12 < 46 else root, 0.5 * g), t0); put("drm", timp(root + 12 if root + 12 < 46 else root, 0.3 * g), t0 + 2 * BEAT)
            if u > 0.75:
                for j in range(8): put("drm", timp(38, 0.08 + 0.03 * j), t0 + 3 * BEAT + j * BEAT / 8)
    globals()["bus"] = bus_bak; stems.append((a, b, st))

# emenda: cada faixa entra com fusão de XF s antes do seu início (sob as falas) e sai com fusão de XF s após o fim
ti = np.arange(N) / SR
for a, b, st in stems:
    w = np.clip((ti - (a - XF)) / XF, 0, 1) * np.clip(((b + XF) - ti) / XF, 0, 1) if a > 0 else np.clip(((b + XF) - ti) / XF, 0, 1)
    if b >= DUR - 0.01: w = np.clip((ti - (a - XF)) / XF, 0, 1) if a > 0 else np.ones(N)
    w = np.sin(w * np.pi / 2)
    for k_ in bus: bus[k_] += st[k_] * w

for h in HITS:
    put("fx", riser(1.8, 0.12), h - 1.8, 0); put("drm", timp(38, 0.7), h); put("drm", boom(0.45), h)

ir_n = int(2.8 * SR); tt = np.arange(ir_n) / SR
IR = np.stack([rng.standard_normal(ir_n) * np.exp(-tt * 2.3) for _ in range(2)]); IR = lp(IR, 5500); IR /= np.abs(IR).sum(axis=1, keepdims=True) / 18
mix = np.zeros((2, N)); wet = np.zeros((2, N))
send = {"pad": 0.55, "keys": 0.35, "str": 0.42, "bass": 0.05, "drm": 0.15, "fx": 0.3}
gain = {"pad": 1.0, "keys": 0.9, "str": 1.1, "bass": 1.0, "drm": 0.85, "fx": 0.9}
for k_, x in bus.items(): mix += x * gain[k_]; wet += x * send[k_]
for c in range(2): mix[c] += fftconvolve(wet[c], IR[c])[:N] * 0.38
mix = hp(mix, 28); mix /= np.abs(mix).max() / 0.85
f = int(1.2 * SR); mix[:, -f:] *= np.linspace(1, 0, f) ** 2
sf.write(OUT, mix.T.astype(np.float32), SR); print("ok", OUT)
