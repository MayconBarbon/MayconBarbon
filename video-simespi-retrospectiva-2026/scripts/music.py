"""Trilha GUIA original (síntese própria, sem samples de terceiros) para a Retrospectiva SIMESPI 2026.
96 BPM (compasso = 2,5 s). Três atmosferas: 1) impacto/protagonismo  2) desenvolvimento e pessoas (piano, cordas, pulso)
3) legado e celebração (emocional, crescendo).  Uso: music.py saida.wav DUR '[[ini,fim,modo],...]' '[hits]'"""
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

# harmonia (graus em Ré maior); cada acorde = 1 compasso
CH = {"Bm": [47, 54, 59, 62, 66], "G": [43, 50, 55, 59, 62], "D": [50, 57, 62, 66, 69], "A": [45, 52, 57, 61, 64],
      "Em": [40, 52, 55, 59, 64], "F#m": [42, 49, 54, 57, 61]}
PROG = {4: ["D"], 1: ["Bm", "G", "D", "A"], 2: ["D", "A", "Bm", "G"], 3: ["G", "D", "A", "Bm", "G", "D", "Em", "A"], 0: ["D"]}
def mode_at(t):
    for a, b, m in SECT:
        if a <= t < b: return m
    return 0

nbars = int(np.ceil(DUR / BAR))
for bi in range(nbars):
    t0 = bi * BAR; m = mode_at(t0 + 0.01)
    if m == 0: continue
    sec = [s for s in SECT if s[0] <= t0 + 0.01 < s[1]][0]; k = int(round((t0 - sec[0]) / BAR)); nb = int(round((sec[1] - sec[0]) / BAR))
    prog = PROG[m]; ch = CH[prog[k % len(prog)]]; prog_u = k / max(1, nb - 1)
    root = ch[0] - 12 if ch[0] > 44 else ch[0]
    if m == 1:   # impacto: pulso de cordas em colcheias, sub, bumbo, caixa no 3
        for b in range(8):
            for nn in ch[1:4]: put("str", string(nn + 12, BEAT / 2 * 0.8, 0.01, 2600), t0 + b * BEAT / 2, (nn % 5 - 2) / 3, 0.07)
        put("bass", sub(root, BAR * 0.95), t0, 0, 0.55)
        for b in range(4): put("drm", kick(0.7 if b % 2 == 0 else 0.45), t0 + b * BEAT)
        put("drm", snare(0.35), t0 + 2 * BEAT, 0.1); put("drm", snare(0.18), t0 + 3.75 * BEAT, -0.1)
        for b in range(8): put("drm", tick(0.12), t0 + b * BEAT / 2 + BEAT / 4, 0.4)
        put("pad", pad(ch[2], BAR), t0, 0, 0.8)
    elif m == 2:   # piano em arpejo + cordas suaves + pulso leve
        arp = [ch[1], ch[2], ch[3], ch[4], ch[3] + 12 if False else ch[4] + 5 - 5, ch[3], ch[2], ch[3]]
        for b in range(8): put("keys", piano(arp[b] + 12, BEAT * 0.9, 0.32 + 0.08 * (b == 0)), t0 + b * BEAT / 2, (b % 3 - 1) * 0.3)
        put("keys", piano(root + 12, BAR, 0.38), t0, -0.2)
        put("str", string(ch[2], BAR, 1.0, 1300), t0, -0.3, 0.12); put("str", string(ch[4], BAR, 1.0, 1300), t0, 0.3, 0.10)
        put("bass", sub(root, BAR * 0.9), t0, 0, 0.32)
        for b in range(4): put("drm", kick(0.32), t0 + b * BEAT) if b in (0, 2) else None
        for b in range(8): put("drm", tick(0.07), t0 + b * BEAT / 2 + BEAT / 4, -0.3)
    elif m == 3:   # legado: piano em semínimas + cordas largas crescendo + tímpanos na 2ª metade
        g = 0.55 + 0.6 * prog_u
        for b in range(4): put("keys", piano(ch[1 + b % 4] + 12, BEAT, 0.36), t0 + b * BEAT, (b - 1.5) * 0.2)
        mel = [ch[4] + 12, ch[3] + 12, ch[4] + 12, ch[2] + 12]
        put("keys", piano(mel[k % 4], BAR * 0.9, 0.42), t0, 0.1)
        for j, nn in enumerate(ch):
            put("str", string(nn + (12 if j > 2 else 0), BAR, 0.6, 1500 + 1500 * prog_u), t0, (j - 2) / 3, 0.075 * g)
        put("pad", pad(ch[2] + 12, BAR), t0, 0, 0.7 * g)
        put("bass", sub(root, BAR * 0.95), t0, 0, 0.45 * g)
        if prog_u > 0.35:
            put("drm", boom(0.35 * g) [: int(BAR * SR)], t0)
            for b in (1, 2, 3): put("drm", kick(0.45 * g), t0 + b * BEAT)
            put("drm", snare(0.25 * g), t0 + 2 * BEAT)
    elif m == 4:   # resolução final (assinatura): acorde longo
        for j, nn in enumerate(CH["D"]): put("str", string(nn + (12 if j > 2 else 0), BAR * 2, 0.2, 1700), t0, (j - 2) / 3, 0.08)
        put("keys", piano(62 + 12, BAR * 2, 0.5), t0); put("keys", piano(50, BAR * 2, 0.45), t0); put("pad", pad(66, BAR * 2), t0, 0, 0.8)
        put("bass", sub(38, BAR * 2), t0, 0, 0.5)
        break

for h in HITS:   # impactos e risers sincronizados com cortes
    put("fx", riser(1.8, 0.16), h - 1.8, 0); put("drm", boom(0.75), h)

# reverb simples (IR sintética)
ir_n = int(2.6 * SR); ti = np.arange(ir_n) / SR
IR = np.stack([rng.standard_normal(ir_n) * np.exp(-ti * 2.6) for _ in range(2)]); IR = lp(IR, 5000); IR /= np.abs(IR).sum(axis=1, keepdims=True) / 18
mix = np.zeros((2, N))
send = {"pad": 0.6, "keys": 0.35, "str": 0.45, "bass": 0.0, "drm": 0.12, "fx": 0.3}
gain = {"pad": 1.0, "keys": 1.0, "str": 1.0, "bass": 1.0, "drm": 0.9, "fx": 0.9}
wet = np.zeros((2, N))
for k, x in bus.items(): mix += x * gain[k]; wet += x * send[k]
for c in range(2): mix[c] += fftconvolve(wet[c], IR[c])[:N] * 0.35
mix = hp(mix, 28); mix /= np.abs(mix).max() / 0.85
f = int(1.2 * SR); mix[:, -f:] *= np.linspace(1, 0, f) ** 2
sf.write(OUT, mix.T.astype(np.float32), SR); print("ok", OUT)
