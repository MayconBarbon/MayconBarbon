# Refaz só a mixagem (duck configurável) a partir das stems salvas e remuxa sobre o vídeo já renderizado
import sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve
def ma(x, k): return fftconvolve(x, np.ones(k) / k, "same")
S = "/tmp/claude-0/s/058449942270/scratchpad/rt"; OUTN, NEW, D = sys.argv[1], sys.argv[2], float(sys.argv[3])
VO, SR = sf.read(f"{S}/build/vo_{OUTN}.wav"); SFX, _ = sf.read(f"{S}/build/sfx_{OUTN}.wav"); n = len(VO)
M, _ = sf.read(f"{S}/build/music_{OUTN}.wav"); M = M[:n]; M = np.pad(M, ((0, n - len(M)), (0, 0)))
env = ma(np.abs(VO), int(0.08 * SR))
duck = 1 - D * np.clip(env / 0.03, 0, 1); duck = ma(duck, int(0.5 * SR))
M = M * (duck * 0.9)[:, None]
mix = M + (VO + SFX)[:, None]
sf.write(f"{S}/build/mix_raw_{NEW}.wav", mix.astype(np.float32), SR, subtype="FLOAT")
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{S}/build/mix_raw_{NEW}.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(o[o.rindex("{"):o.rindex("}") + 1]); gain = -14 - float(j["input_i"])
mixp = f"{S}/build/mix_{NEW}.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/build/mix_raw_{NEW}.wav", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=0", "-ar", str(SR), mixp], check=True)
sf.write(f"{S}/build/mus_ducked_{NEW}.wav", M.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/build/{OUTN}.mp4", "-i", mixp, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest", f"{S}/build/{NEW}.mp4"], check=True)
print("ok", NEW, round(gain, 2))
