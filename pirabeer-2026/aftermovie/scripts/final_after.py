# -*- coding: utf-8 -*-
"""Montagem da prévia MP4 de conferência: concat dos segmentos + letterings/lower thirds (alfa) +
marca-d'água + acabamento leve (vinheta/grão) + mixagem final."""
import os, sys, json, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_after import WORK, ROOT, FPS, W, H
import importlib
E = importlib.import_module(os.environ.get('AFTER_EDL', 'edl_after'))
import build_after as B

OUT = os.environ.get('AFTER_OUT', os.path.join(ROOT, 'PIRABEER_2026_FINAL'))


def main(name=None):
    name = name or getattr(E, 'SEQ', 'PIRABEER_2026_AFTER_MOVIE_OFICIAL_V01') + '_REFERENCIA.mp4'
    segs = E.segments()
    lst = os.path.join(WORK, 'concat.txt')
    with open(lst, 'w') as f:
        for s in segs:
            p = B.seg_path(s); assert os.path.exists(p), ('falta', s['t0'], s['kind'])
            f.write(f"file '{p}'\n")
    base = os.path.join(WORK, 'base.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
    layers = json.load(open(os.path.join(WORK, 'layers.json')))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', base]
    # V03: a marca-d'água (V5) entra ANTES da vinheta, igual à marca gravada nos brutos -> mesma aparência nos dois casos
    wms = [L for L in layers if L['track'] == 'V5']
    k = 1
    if wms:
        en = '+'.join(f"between(t,{L['t0']:.4f},{L['t0'] + L['dur'] - 0.0005:.4f})" for L in wms)
        cmd += ['-loop', '1', '-t', f'{E.TOTAL:.3f}', '-i', wms[0]['file']]
        fc = [f"[1:v]format=rgba[wm]", f"[0:v]setpts=PTS-STARTPTS[b0]",
              f"[b0][wm]overlay=enable='{en}':format=auto,vignette=angle=0.32,noise=c0s=3:c0f=t+u,format=yuva420p[v0]"]
        k = 2
    else:
        fc = ["[0:v]setpts=PTS-STARTPTS,vignette=angle=0.32,noise=c0s=3:c0f=t+u,format=yuva420p[v0]"]
    last = 'v0'
    for L in layers:
        if L['track'] == 'V5':
            continue
        else:
            cmd += ['-i', L['file']]
            fc.append(f"[{k}:v]format=rgba,setpts=PTS-STARTPTS+{L['t0']:.4f}/TB[l{k}]")
        fc.append(f"[{last}][l{k}]overlay=eof_action=pass:format=auto[o{k}]")
        last = f'o{k}'; k += 1
    fc.append(f"[{last}]format=yuv420p[vout]")
    mix = os.path.join(OUT, '06_SOUND_DESIGN', 'MIX_FINAL_estereo.wav')
    cmd += ['-i', mix, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', f'{k}:a',
            '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '17', '-r', str(FPS), '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{E.TOTAL:.3f}',
            os.path.join(OUT, '02_PREVIEW_MP4', name)]
    subprocess.run(cmd, check=True)
    print('final ok')


if __name__ == '__main__':
    main()
