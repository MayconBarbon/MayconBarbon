# -*- coding: utf-8 -*-
"""Áudio do aftermovie: A1 depoimentos tratados, A2 ambiente, A3 trilha (3 faixas: expectativa, rock, euforia; com ducking),
A4 efeitos sonoros (sintetizados + biblioteca do projeto). Gera stems e a mixagem final."""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
from scipy import signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_after import WORK, ROOT, SRC, FPS
import importlib
E = importlib.import_module(os.environ.get('AFTER_EDL', 'edl_after'))

SR = 48000
OUT = os.environ.get('AFTER_OUT', os.path.join(ROOT, 'PIRABEER_2026_FINAL'))
SD = os.path.join(OUT, '06_SOUND_DESIGN'); os.makedirs(os.path.join(SD, 'sfx'), exist_ok=True)
os.makedirs(os.path.join(SD, 'depoimentos_tratados'), exist_ok=True)
MUSIC_DIR = os.path.join(WORK, 'music3', 'dl')
# (faixa, início no vídeo, fim no vídeo, início na fonte)
MUSIC_PLAN = getattr(E, 'MUSIC_PLAN', [('T1_expectativa', 0.0, 27.05, 1.48), ('T2_rock', 27.05, 95.05, 0.03), ('T3_euforia', 95.05, 140.0, 5.03)])
MUSIC_FADES = getattr(E, 'MUSIC_FADES', {})
SFXLIB = os.path.join(os.path.dirname(ROOT), 'sfx')
N = int(E.TOTAL * SR)


def load(path, mono=False):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1' if mono else '2', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True).stdout
    a = np.frombuffer(p, np.float32)
    return a if mono else a.reshape(-1, 2)


def db(x): return 10 ** (x / 20)


def place(buf, clip, t, gain=1.0):
    i = int(t * SR)
    if clip.ndim == 1:
        clip = np.stack([clip, clip], 1)
    j = min(len(buf), i + len(clip))
    if j > i:
        buf[i:j] += clip[:j - i] * gain


def fades(x, fi=0.008, fo=0.008):
    x = x.copy(); a = int(fi * SR); b = int(fo * SR)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None] if x.ndim > 1 else np.linspace(0, 1, a)
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None] if x.ndim > 1 else np.linspace(1, 0, b)
    return x


# ------------------------------------------------ síntese de efeitos
def riser(d, f0=180, f1=2400):
    n = int(d * SR); t = np.arange(n) / SR
    noise = np.random.default_rng(1).standard_normal(n)
    out = np.zeros(n); hop = 1024
    for k in range(0, n, hop):
        p = k / n; fc = f0 * (f1 / f0) ** p
        b, a = signal.butter(2, [fc * 0.7 / (SR / 2), min(fc * 1.4, 20000) / (SR / 2)], 'band')
        seg = noise[max(0, k - 512):k + hop]
        y = signal.lfilter(b, a, seg)[-min(hop, n - k):]
        out[k:k + len(y)] = y
    ph = 2 * np.pi * np.cumsum(f0 * 0.5 * (f1 / f0 * 0.5) ** (t / d)) / SR
    tone = np.sin(ph) * 0.25
    env = (t / d) ** 2.2
    x = (out / (np.abs(out).max() + 1e-9) * 0.8 + tone) * env
    x[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    return np.stack([x, x * 0.97], 1).astype(np.float32) * 0.6


def bass_hit(d=1.4):
    n = int(d * SR); t = np.arange(n) / SR
    f = 42 + 90 * np.exp(-t / 0.045)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.55)
    x = np.tanh(x * 1.8) * 0.9
    click = np.random.default_rng(2).standard_normal(n) * np.exp(-t / 0.004) * 0.25
    x = x + click
    return np.stack([x, x], 1).astype(np.float32) * 0.8


def tick(f=1900):
    n = int(0.09 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.018) * 0.35 + np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t / 0.01) * 0.12
    return np.stack([x, x], 1).astype(np.float32)


def shutter():
    n = int(0.16 * SR); t = np.arange(n) / SR; rng = np.random.default_rng(5)
    x = np.zeros(n)
    for t0, dd in ((0.0, 0.012), (0.07, 0.018)):
        i = int(t0 * SR); m = int(0.05 * SR)
        x[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR / dd)
    b, a = signal.butter(2, 1500 / (SR / 2), 'high'); x = signal.lfilter(b, a, x) * 0.5
    return np.stack([x, x], 1).astype(np.float32)


def sweep_whoosh(d=0.45):
    n = int(d * SR); t = np.arange(n) / SR
    noise = np.random.default_rng(9).standard_normal(n)
    b, a = signal.butter(2, [400 / (SR / 2), 5000 / (SR / 2)], 'band'); y = signal.lfilter(b, a, noise)
    env = np.sin(np.pi * t / d) ** 2
    pan = np.linspace(-0.6, 0.6, n)
    return np.stack([y * env * (1 - pan) * 0.5, y * env * (1 + pan) * 0.5], 1).astype(np.float32) * 0.5


# ------------------------------------------------ depoimentos
def dialog_clip(key, a, b):
    path = SRC[key][0]
    af = ("highpass=f=90,afftdn=nr=14:nf=-38:tn=1,"
          "equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,equalizer=f=8000:t=q:w=1.5:g=-1.5,"
          "acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=2")
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a - 0.5:.3f}', '-t', f'{b - a + 1.0:.3f}', '-i', path,
                        '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(p, np.float32).copy()
    return x


def main():
    # A3 — três trilhas encadeadas no grid de 120 BPM (batidas das fontes em 0,03 + 0,5n -> vídeo em 0,05 + 0,5n)
    #   T1 expectativa 0–27,05 (entrada da banda no impacto de 7,05) | T2 rock 27,05–95,05 | T3 euforia 95,05–fim
    #   (golpe final da T3 em 136,05 — termina "no auge")
    mus = np.zeros((N, 2), np.float32)
    for name, t0, t1, src0 in MUSIC_PLAN:
        m = load(os.path.join(MUSIC_DIR, name + '.mp3'))
        a = int(src0 * SR); n = int((t1 - t0) * SR) + int(0.03 * SR)
        x = m[a:a + n].copy()
        if t0 > 0:
            fi = int(getattr(E, 'MUSIC_FADE_IN', {}).get(name, 0.004) * SR)
            x[:fi] *= np.linspace(0, 1, fi)[:, None]
        xf = int(MUSIC_FADES.get(name, 0.03) * SR)
        if t1 < E.TOTAL and len(x) > xf:
            x[-xf:] *= np.linspace(1, 0, xf)[:, None]
        i0 = int(t0 * SR); x = x[:N - i0]
        mus[i0:i0 + len(x)] += x
    mus[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR))[:, None]
    sf.write(os.path.join(SD, 'A3_TRILHA_3_faixas_sem_ducking.wav'), mus, SR)

    # A1 — depoimentos tratados (corte por palavra; handles de 0,5 s nos arquivos individuais)
    dia = np.zeros((N, 2), np.float32)
    bites = []
    for k, (t, key, a_, b_) in enumerate(E.DIALOG):
        x = dialog_clip(key, a_, b_)
        fn = os.path.join(SD, 'depoimentos_tratados', f'A1_{k + 1:02d}_{key}_{a_:.2f}-{b_:.2f}.wav')
        sf.write(fn, x, SR)
        core = x[int(0.5 * SR):int((0.5 + b_ - a_) * SR)]
        core = fades(core, 0.012, 0.03)
        place(dia, core, t)
        bites.append(dict(t=t, key=key, a=a_, b=b_, file=fn))
    # nivela voz em -16 LUFS (medido)
    sf.write(os.path.join(WORK, 'dia_tmp.wav'), dia, SR)
    meas = subprocess.run(['ffmpeg', '-hide_banner', '-i', os.path.join(WORK, 'dia_tmp.wav'), '-af', 'ebur128', '-f', 'null', '-'],
                          capture_output=True, text=True).stderr
    I = float([l for l in meas.splitlines() if l.strip().startswith('I:')][-1].split()[1])
    dia *= db(-16 - I)
    # o integrado inclui silêncio entre falas -> ajuste usando apenas as regiões com fala
    act = np.zeros(N, bool)
    for t, key, a_, b_ in E.DIALOG:
        act[int(t * SR):int((t + b_ - a_) * SR)] = True
    rms_sp = np.sqrt(np.mean(dia[act] ** 2)); dia *= 0.085 / rms_sp
    sf.write(os.path.join(SD, 'A1_DEPOIMENTOS_tratados_stem.wav'), dia, SR)

    # ducking da trilha (-12 dB sob as falas, rampas suaves)
    env = np.ones(N, np.float32)
    g = db(-12)
    for t, key, a_, b_ in E.DIALOG:
        t0, t1 = t - 0.25, t + (b_ - a_) + 0.35
        env[int(t0 * SR):int(t1 * SR)] = g
    k = int(0.3 * SR); kern = np.hanning(k); kern /= kern.sum()
    env = signal.fftconvolve(env, kern, mode='same').astype(np.float32)
    # trilha um pouco mais baixa sob os textos longos (respiro de leitura não é necessário — mantém energia)
    musd = mus * env[:, None] * db(-3)
    sf.write(os.path.join(SD, 'A3_TRILHA_com_ducking_stem.wav'), musd, SR)

    # A4 — efeitos
    fx = np.zeros((N, 2), np.float32); events = []
    lib = {k: load(os.path.join(SFXLIB, k + '.mp3')) for k in ('whoosh', 'impact', 'pour', 'clink', 'cheer')}
    syn = {'riser4': riser(4.0), 'riser2': riser(2.0, 220, 3000), 'bass': bass_hit(), 'tick': tick(), 'tick2': tick(1500),
           'shutter': shutter(), 'swoosh': sweep_whoosh()}
    for k, v in syn.items():
        sf.write(os.path.join(SD, 'sfx', f'SFX_{k}.wav'), v, SR)

    def ev(name, t, gain, buf=fx):
        clip = syn.get(name)
        if clip is None:
            clip = lib[name]
        place(buf, clip, t, gain); events.append((round(t, 3), name, gain))
    if hasattr(E, 'SFX'):
        for name, t, g in E.SFX:
            ev(name, t, g)
    else:
        ev('riser4', 3.05, 0.55); ev('bass', 7.05, 0.9); ev('impact', 7.02, 0.55)
        for t in (9.05, 11.05, 13.05):
            ev('tick', t + 0.0, 0.35)
        ev('riser2', 13.05, 0.4); ev('bass', 15.05, 0.55)
        ev('tick2', 15.40, 0.35)   # pino caindo
        ev('impact', 33.03, 0.45); ev('clink', 33.10, 0.35)
        ev('riser2', 41.05, 0.45); ev('bass', 43.05, 0.95); ev('impact', 43.03, 0.5)
        for i in range(6):
            ev('tick', 39.15 + 0.22 * i, 0.22)
        ev('swoosh', 42.65, 0.6)
        ev('pour', 54.05, 0.32)
        ev('riser2', 63.05, 0.35); ev('bass', 65.05, 0.5)
        ev('bass', 69.05, 0.7)
        for i in range(3):
            ev('swoosh', 69.05 + 0.45 * i, 0.5)
        ev('swoosh', 72.45, 0.5); ev('impact', 73.03, 0.35)
        ev('shutter', 88.05, 0.7); ev('bass', 88.05, 0.45)
        ev('riser2', 93.05, 0.4); ev('bass', 95.05, 0.7); ev('impact', 95.03, 0.45)
        ev('clink', 103.1, 0.35); ev('riser2', 117.05, 0.35); ev('bass', 119.05, 0.6)
        ev('impact', 131.03, 0.5); ev('bass', 131.05, 0.6)
    for sp in E.TEXTS:
        ev('tick2', sp['t0'] + 0.1, 0.18)
    for s in E.segments():
        if 'whip_out' in s.get('fx', []):
            ev('whoosh', s['t1'] - 0.32, 0.4)
    sf.write(os.path.join(SD, 'A4_SFX_stem.wav'), fx, SR)

    # A2 — ambiente (reações de público da biblioteca do projeto; o áudio original das peças diárias contém música)
    amb = np.zeros((N, 2), np.float32)
    for t, g in getattr(E, 'AMBIENT', ((3.05, 0.22), (73.05, 0.25), (102.05, 0.25), (109.0, 0.18), (136.05, 0.22))):
        place(amb, fades(lib['cheer'], 0.3, 1.0), t, g); events.append((t, 'cheer(A2)', g))
    # som original do palco (trecho curto da apresentação, sem trilha por cima)
    for st in getattr(E, 'STAGE_AUDIO', []):
        t, key, a_, d_, g = st[:5]; fi_, fo_ = (st[5], st[6]) if len(st) > 5 else (0.02, 0.12)
        p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a_:.3f}', '-t', f'{d_:.3f}', '-i', SRC[key][0], '-vn',
                            '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        x = np.frombuffer(p, np.float32).reshape(-1, 2).copy()
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.12
        place(amb, fades(x, fi_, fo_), t, g); events.append((t, f'palco {key} {a_:.2f}(A2)', g))
    sf.write(os.path.join(SD, 'A2_AMBIENTE_stem.wav'), amb, SR)

    mix = dia + musd + fx * 0.9 + amb
    sf.write(os.path.join(WORK, 'mix_pre.wav'), mix, SR)
    # loudnorm em duas passagens (linear) -> -14 LUFS, TP -1.5
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', os.path.join(WORK, 'mix_pre.wav'), '-af',
                        'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    js = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
          f"aresample={SR}")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(WORK, 'mix_pre.wav'), '-af', af, '-ar', str(SR),
                    os.path.join(SD, 'MIX_FINAL_estereo.wav')], check=True)
    json.dump(dict(bites=bites, sfx=events), open(os.path.join(WORK, 'audio.json'), 'w'), indent=1)
    print('audio ok', js['input_i'])


if __name__ == '__main__':
    main()
