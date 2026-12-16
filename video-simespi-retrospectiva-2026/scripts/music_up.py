"""Trilha GUIA ANIMADA (síntese própria, sem samples) — Retrospectiva SIMESPI 2026, versão mais animada.
124 BPM, pop/corporativo energético: bumbo 4x4, palmas no 2 e 4, chimbal no contratempo, baixo sincopado,
arpejo de synth em semicolcheias e acordes brilhantes (I–V–vi–IV em Ré). Mesma interface de music.py."""
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; BPM = 124; BEAT = 60 / BPM; BAR = 4 * BEAT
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

def clap(g=1):
    n = int(0.3 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for o in (0.0, 0.011, 0.022):
        i = int(o * SR); m = n - i; tt = np.arange(m) / SR
        x[i:] += hp(rng.standard_normal(m), 1200) * np.exp(-tt * (60 if o < 0.02 else 16))
    return lp(x, 7000) * 0.5 * g
def ohat(g=1):
    n = int(0.22 * SR); t = np.arange(n) / SR; return hp(rng.standard_normal(n), 8000) * np.exp(-t * 22) * g
def pluck(note, dur, g=1, bright=4200):
    n = int((dur + 0.5) * SR); t = np.arange(n) / SR; f = midi(note)
    x = sum((2 / np.pi) * np.arctan(np.tan(np.pi * f * (1 + dd) * t + 1e-9)) for dd in (-0.004, 0.004)) * 0.5
    x = lp(x, bright, 2); return x * np.exp(-t * 9) * g
def stab(ch, dur, g=1):
    return sum(string(nn + 12, dur, 0.005, 3800) for nn in ch[1:]) * g
def bass_s(note, dur, g=1):
    n = int((dur + 0.15) * SR); t = np.arange(n) / SR; f = midi(note)
    x = (2 / np.pi) * np.arctan(np.tan(np.pi * f * t + 1e-9)) * 0.6 + np.sin(2 * np.pi * f * t) * 0.7
    return lp(x, 650) * env(n, 0.004, 0.08, 0.7, 0.06, dur) * g

CH = {"D": [50, 57, 62, 66, 69], "A": [45, 52, 57, 61, 64], "Bm": [47, 54, 59, 62, 66], "G": [43, 50, 55, 59, 62],
      "Em": [40, 52, 55, 59, 64]}
PROG = {1: ["D", "A", "Bm", "G"], 2: ["G", "D", "A", "Bm"], 3: ["D", "A", "Bm", "G", "Em", "G", "A", "A"], 4: ["D"], 0: ["D"]}
def mode_at(t):
    for a, b, m in SECT:
        if a <= t < b: return m
    return 0
S16 = BEAT / 4
nbars = int(np.ceil(DUR / BAR))
for bi in range(nbars):
    t0 = bi * BAR; m = mode_at(t0 + 0.01)
    if m == 0: continue
    sec = [s for s in SECT if s[0] <= t0 + 0.01 < s[1]][0]; k = int(round((t0 - sec[0]) / BAR)); nb = max(1, int(round((sec[1] - sec[0]) / BAR)))
    ch = CH[PROG[m][k % len(PROG[m])]]; u = k / max(1, nb - 1); root = ch[0] - 12 if ch[0] > 44 else ch[0]
    if m == 4:   # assinatura: acorde final brilhante + bumbo/prato
        put("str", stab(CH["D"], BAR * 1.5, 0.05), t0, 0); put("pad", pad(66, BAR * 2), t0, 0, 0.9)
        put("bass", sub(38, BAR * 1.5), t0, 0, 0.55); put("drm", boom(0.5), t0); put("drm", ohat(0.25), t0)
        break
    intro = (m == 1 and k == 0)
    # bateria
    for b in range(4):
        put("drm", kick(0.85 if m != 2 else 0.7), t0 + b * BEAT)
        put("drm", ohat(0.10 if m == 2 else 0.14), t0 + b * BEAT + BEAT / 2, 0.25)
        if not intro and b in (1, 3): put("drm", clap(0.55 if m != 2 else 0.4), t0 + b * BEAT, -0.05)
    for s16 in range(16):
        if s16 % 2: put("drm", tick(0.05 + 0.03 * (s16 % 4 == 3)), t0 + s16 * S16, -0.35)
    if m == 3 and k % 4 == 3:   # virada a cada 4 compassos
        for j in range(4): put("drm", snare(0.18 + 0.06 * j), t0 + 3 * BEAT + j * S16, 0.1)
    # baixo sincopado (oitavas)
    pat = [(0, 0), (3, 12), (6, 0), (8, 0), (10, 12), (12, 0), (14, 12)]
    for s16, o in pat: put("bass", bass_s(root + o, S16 * 1.6, 0.5), t0 + s16 * S16)
    # arpejo de synth em semicolcheias
    arp = [ch[1], ch[2], ch[3], ch[4], ch[3], ch[2], ch[4] + 0, ch[3]]
    for s16 in range(16):
        nn = arp[s16 % 8] + 12
        put("keys", pluck(nn, S16, 0.20 if m != 2 else 0.15, 3200 + 2500 * (m == 3) * u), t0 + s16 * S16, 0.35 if s16 % 2 else -0.35)
    # acordes: stabs no contratempo (1 e 3) ou pad em 2
    if m == 2:
        put("pad", pad(ch[2] + 12, BAR), t0, 0, 0.7)
        put("keys", piano(ch[4] + 12, BAR * 0.9, 0.35), t0, 0.1)
    else:
        for s16 in (0, 3, 6, 10, 12): put("str", stab(ch, S16 * 1.5, 0.045 * (1.15 if m == 3 else 1.0)), t0 + s16 * S16, 0)
        put("pad", pad(ch[2] + 12, BAR), t0, 0, 0.5 + 0.3 * (m == 3))
        if m == 3:   # melodia simples de lead nos tempos fortes
            mel = [ch[4] + 12, ch[3] + 12, ch[4] + 12, ch[4] + 14]
            put("keys", pluck(mel[k % 4], BEAT * 1.5, 0.28, 5200), t0, 0.05)
            put("keys", pluck(mel[(k + 1) % 4], BEAT, 0.2, 5200), t0 + 2.5 * BEAT, 0.05)

for h in HITS:
    put("fx", riser(1.6, 0.14), h - 1.6, 0); put("drm", boom(0.6), h); put("drm", ohat(0.3), h)

ir_n = int(1.8 * SR); ti = np.arange(ir_n) / SR
IR = np.stack([rng.standard_normal(ir_n) * np.exp(-ti * 3.4) for _ in range(2)]); IR = lp(IR, 6000); IR /= np.abs(IR).sum(axis=1, keepdims=True) / 18
mix = np.zeros((2, N)); wet = np.zeros((2, N))
send = {"pad": 0.5, "keys": 0.25, "str": 0.25, "bass": 0.0, "drm": 0.06, "fx": 0.3}
gain = {"pad": 0.9, "keys": 1.0, "str": 1.0, "bass": 1.1, "drm": 1.0, "fx": 0.9}
for k_, x in bus.items(): mix += x * gain[k_]; wet += x * send[k_]
# sidechain leve do bumbo (pump)
pump = np.ones(N); kl = int(0.18 * SR); shape = 1 - 0.35 * np.exp(-np.arange(kl) / SR * 18)
for bi in range(int(DUR / BEAT) + 1):
    i = int(bi * BEAT * SR)
    if i < N: pump[i:i + kl] = shape[:N - i]
for c in range(2): mix[c] = (mix[c] - bus["drm"][c] * gain["drm"]) * pump + bus["drm"][c] * gain["drm"] + fftconvolve(wet[c], IR[c])[:N] * 0.3
mix = hp(mix, 28); mix /= np.abs(mix).max() / 0.85
f = int(1.2 * SR); mix[:, -f:] *= np.linspace(1, 0, f) ** 2
sf.write(OUT, mix.T.astype(np.float32), SR); print("ok", OUT)
