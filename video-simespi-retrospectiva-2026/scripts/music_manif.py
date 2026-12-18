"""Trilha da Retrospectiva cronológica rev5: música do Manifesto SIMESPI (2025), separada da narração (Demucs htdemucs, two-stems)
e editada para 113,8 s.  Uso: python3 music_manif.py <saida.wav> <END> [ignorados...]
Estrutura: o manifesto usa duas músicas em sequência (A: 0–59 s, ~120 BPM; B: ~60–167 s, ~125 BPM, com final para logo).
  alvo 0–8 s   <- A 0–8 s (abertura da fachada)        | crossfade 7,4–8,6 s (sob a fala)
  alvo 7,4–END <- B 60,2–167 s (final da música B cai exatamente no fim do vídeo / assinatura)
A trilha original estava abaixada (ducking) sob a narração do manifesto; o ganho é devolvido com uma curva lenta
(só sobe, máx. +16 dB), mantendo intactos os trechos em que a música já estava cheia."""
import sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, resample_poly
SRC = "/tmp/claude-0/s/058449942270/scratchpad/manif/sep/htdemucs/manif/no_vocals.wav"
out, END = sys.argv[1], float(sys.argv[2]); SR = 48000
x, sr = sf.read(SRC); x = resample_poly(x, SR, sr, axis=0)
# --- devolve o ganho abaixado sob a narração (seguidor de nível lento)
mono = x.mean(1); w = int(1.2 * SR)
L = 10 * np.log10(fftconvolve(mono ** 2, np.ones(w) / w, "same").clip(1e-12))
T = -24.0; g_db = np.clip(T - L, 0, 16)
w2 = int(0.6 * SR); g_db = fftconvolve(g_db, np.ones(w2) / w2, "same")
x = x * (10 ** (g_db / 20))[:, None]
def cut(a, b): return x[int(a * SR):int(b * SR)]
n = int(END * SR); M = np.zeros((n, 2))
XA, XF = 7.4, 1.2                      # início e duração do crossfade A -> B
A = cut(0, XA + XF); fa = np.ones(len(A)); k = int(XF * SR); fa[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2
fa[:int(0.25 * SR)] *= np.linspace(0, 1, int(0.25 * SR)); M[:len(A)] += A * fa[:, None]
OFF = 167.0 - 0.4 - END                # fim útil da música B (antes do corte do vídeo) -> fim do vídeo
B = cut(XA + OFF, END + OFF); fb = np.ones(len(B)); fb[:k] = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
fo = int(0.5 * SR); fb[-fo:] *= np.linspace(1, 0, fo)
i0 = int(XA * SR); M[i0:i0 + len(B)] += (B * fb[:, None])[:n - i0]
M *= 10 ** (-19.0 / 20) / (np.sqrt(np.mean(M ** 2)) + 1e-12)     # nível médio da trilha (RMS -19 dBFS)
import subprocess, os
tmp = out + ".raw.wav"; sf.write(tmp, M.astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "alimiter=limit=0.89:attack=5:release=80:level=0", "-ar", str(SR), "-c:a", "pcm_f32le", out], check=True)
os.remove(tmp)
print("ok", out, "OFF", round(OFF, 2))
