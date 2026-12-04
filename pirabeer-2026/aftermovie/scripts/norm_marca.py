# -*- coding: utf-8 -*-
"""Normaliza a marca gravada (Secretaria de Turismo / Prefeitura) dos brutos 26.11 e 28.11 SEM desfoque e SEM remoção.
Medição (casamento do logo oficial com a marca gravada, subpixel):
  26.11 - Chamada : largura 439 px, x 588.5, y 99.0, opacidade 48%
  28.11 - Dia 2   : largura 364 px, x 631.0, y 176.5, opacidade 70%
Padrão adotado = posição/escala do 26.11 com opacidade 70% (a do 28.11, a maior parte do material marcado):
  - 28.11: enquadramento fixo 1,206x (sem animação) que leva a marca gravada exatamente para o padrão;
  - 26.11: a mesma marca oficial é sobreposta no mesmo lugar com 42,3% para a soma chegar a 70%
           (1-(1-0,48)(1-0,423)=0,70);
  - demais vídeos: a marca-d'água (V5) é aplicada no padrão, 70%.
Os brutos não são alterados; saem cópias em WORK/norm."""
import os, sys, subprocess, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from lib_after import BRUTOS, WORK, LOGOS, W, H

STD = dict(w=439.0, x=588.5, y=99.0, op=0.70)
M26 = dict(w=439.0, x=588.5, y=99.0, op=0.48)
M28 = dict(w=364.0, x=631.0, y=176.5, op=0.70)


def logo_alpha():
    A = np.asarray(Image.open(os.path.join(LOGOS, 'secretaria-turismo_branco.png')).convert('RGBA'))[..., 3].astype(np.float32) / 255
    s = STD['w'] / A.shape[1]
    M = np.array([[s, 0, STD['x']], [0, s, STD['y']]], np.float32)
    return cv2.warpAffine(A, M, (W, H), flags=cv2.INTER_AREA)


def run(src, dst, fn):
    cap = cv2.VideoCapture(src)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30',
                            '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '10', '-preset', 'slow',
                            '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-shortest', dst], stdin=subprocess.PIPE)
    while True:
        ok, f = cap.read()
        if not ok:
            break
        enc.stdin.write(fn(f).tobytes())
    enc.stdin.close(); enc.wait()


if __name__ == '__main__':
    out = os.path.join(WORK, 'norm'); os.makedirs(out, exist_ok=True)
    s = STD['w'] / M28['w']
    A28 = np.array([[s, 0, STD['x'] - s * M28['x']], [0, s, STD['y'] - s * M28['y']]], np.float32)
    run(os.path.join(BRUTOS, '28.11 - Dia 2.MOV'), os.path.join(out, 'D28_norm.mp4'),
        lambda f: cv2.warpAffine(f, A28, (W, H), flags=cv2.INTER_LANCZOS4))
    b = 1 - (1 - STD['op']) / (1 - M26['op'])
    a = (logo_alpha() * b)[..., None]
    run(os.path.join(BRUTOS, '26.11 - Chamada.MOV'), os.path.join(out, 'D26_norm.mp4'),
        lambda f: np.clip(f * (1 - a) + 255 * a + 0.5, 0, 255).astype(np.uint8))
    print('ok', round(s, 4), round(b, 4))
