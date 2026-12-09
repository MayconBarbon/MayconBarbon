# -*- coding: utf-8 -*-
"""PiraBeer 2026 — aftermovie oficial. Biblioteca de render (frames, velocidade, efeitos, tipografia).
Tudo é gerado a partir dos arquivos originais; nada aqui altera os brutos."""
import os, subprocess, hashlib, json, math, collections
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # .../aftermovie
BRUTOS = os.path.join(ROOT, 'brutos')
WORK = os.environ.get('AFTER_WORK', '/tmp/after_work')
FONTS = os.environ.get('AFTER_FONTS', os.path.join(ROOT, 'fonts'))
LOGOS = os.path.join(os.path.dirname(ROOT), 'logos')

SRC = {  # chave -> (arquivo, fps nativo, nota)
    'D26': (os.path.join(WORK, 'norm', 'D26_norm.mp4'), 30, '26.11 - Chamada.MOV (marca gravada mantida e levada a 70%)'),
    'D27': (os.path.join(BRUTOS, '27.11 - Dia 1.MOV'), 30, ''),
    'D28': (os.path.join(WORK, 'norm', 'D28_norm.mp4'), 30, '28.11 - Dia 2.MOV (enquadramento fixo 1,206x: marca gravada no padrão)'),
    'D29': (os.path.join(BRUTOS, '29.11 - Dia 3.MOV'), 30, '4K'),
    'P':   (os.path.join(BRUTOS, 'IMG_6096.MOV'), 60, 'depoimento Paulo'),
    'A':   (os.path.join(BRUTOS, 'IMG_6097.MOV'), 60, 'depoimento Ana'),
    'K':   (os.path.join(BRUTOS, 'IMG_6098.MOV'), 60, 'depoimento Kaique'),
    'HF':  (os.path.join(ROOT, 'PIRABEER_2026_FINAL', '04_VFX', 'hopflyers', 'IMG_9971_HopFlyers_SDR.mp4'), 60,
            'IMG_9971_HopFlyers.mp4 do cliente (troca de logo no copo), convertido HLG->SDR'),
    # V04: copo-lembrança do PassaChopp (arquivos enviados pelo cliente)
    'C1':  (os.path.join(BRUTOS, 'copy_4E94DA0C-F527-40E5-A596-69579938EBC5.MOV'), 31, 'copo PassaChopp em close (taxa variável -> 30 fps)'),
    'C2':  (os.path.join(BRUTOS, 'IMG_7917.MOV'), 30, 'copo, sacola e cartela PassaChopp'),
}
ORIG = {'D26': '26.11 - Chamada.MOV', 'D27': '27.11 - Dia 1.MOV', 'D28': '28.11 - Dia 2.MOV',
        'D29': '29.11 - Dia 3.MOV', 'P': 'IMG_6096.MOV', 'A': 'IMG_6097.MOV', 'K': 'IMG_6098.MOV',
        'HF': 'IMG_9971_HopFlyers.mp4', 'C1': 'copy_4E94DA0C-F527-40E5-A596-69579938EBC5.MOV', 'C2': 'IMG_7917.MOV'}

AMBER = (246, 168, 28)
GOLD = (255, 196, 64)
WHITE = (255, 255, 255)

# Correção de cor base: cores vivas sem exagero, pele natural, contraste equilibrado.
GRADE = ("eq=contrast=1.05:saturation=1.10,"
         "curves=m='0/0.015 0.2/0.18 0.5/0.5 0.8/0.82 1/0.985',"
         "colorbalance=rm=0.015:bm=-0.02:rh=0.01:bh=-0.015")


def h(obj):
    return hashlib.md5(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:10]


def ease_io(p):
    p = min(max(p, 0.0), 1.0); return p * p * (3 - 2 * p)


def ease_out(p, k=3):
    p = min(max(p, 0.0), 1.0); return 1 - (1 - p) ** k


def ease_in(p, k=3):
    p = min(max(p, 0.0), 1.0); return p ** k


def ease_out_back(p, s=1.7):
    p = min(max(p, 0.0), 1.0); p -= 1; return 1 + (s + 1) * p ** 3 + s * p ** 2


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


# ---------------------------------------------------------------- velocidade
def speed_curve(spec, n_out):
    """Retorna array u[j] (segundos de fonte, relativos ao ponto de entrada) para j=0..n_out,
    a partir de velocidade constante ou de nós [(fração, velocidade)] com transição suave."""
    t = np.arange(n_out + 1) / FPS
    if isinstance(spec, (int, float)):
        return t * float(spec)
    knots = sorted(spec)
    T = n_out / FPS
    fr = t / max(T, 1e-6)
    sp = np.empty_like(t)
    for i, f in enumerate(fr):
        if f <= knots[0][0]:
            sp[i] = knots[0][1]; continue
        if f >= knots[-1][0]:
            sp[i] = knots[-1][1]; continue
        for (f0, s0), (f1, s1) in zip(knots, knots[1:]):
            if f0 <= f <= f1:
                p = ease_io((f - f0) / (f1 - f0)); sp[i] = s0 + (s1 - s0) * p; break
    u = np.concatenate([[0], np.cumsum((sp[1:] + sp[:-1]) / 2) / FPS])
    return u


class FrameSource:
    """Decodifica um trecho da fonte (com correção de cor e interpolação opcional) e entrega
    o quadro para qualquer instante crescente de fonte, com mistura de quadros (motion blur)."""

    def __init__(self, key, t_in, span, rate=30, size=(W, H), crop=None, grade=True, extra_vf=None):
        path, nfps, _ = SRC[key]
        self.R = rate; self.size = size
        pad = 0.15
        self.t0 = max(t_in - 0.0, 0)
        vf = []
        if nfps != 30:
            vf.append('fps=30')
        if crop:   # crop em coordenadas 1080x1920 normalizadas (x,y,w,h frações)
            cx, cy, cw, ch = crop
            vf.append(f"scale={W}:{H}:flags=lanczos,crop=iw*{cw}:ih*{ch}:iw*{cx}:ih*{cy}")
        vf.append(f"scale={size[0]}:{size[1]}:flags=lanczos,setsar=1")
        if grade:
            vf.append(GRADE)
        if extra_vf:
            vf.append(extra_vf)
        if rate != 30:
            vf.append(f"minterpolate=fps={rate}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1")
        vf.append('format=rgb24')
        cmd = ['ffmpeg', '-v', 'error', '-ss', f'{self.t0:.3f}', '-t', f'{span + pad:.3f}', '-i', path,
               '-vf', ','.join(vf), '-an', '-f', 'rawvideo', '-']
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10 ** 8)
        self.buf = collections.OrderedDict(); self.next_i = 0; self.last = None
        self.fb = size[0] * size[1] * 3

    def _read(self):
        b = self.p.stdout.read(self.fb)
        if len(b) < self.fb:
            return None
        return np.frombuffer(b, np.uint8).reshape(self.size[1], self.size[0], 3)

    def get_index(self, i):
        while self.next_i <= i:
            f = self._read()
            if f is None:
                break
            self.buf[self.next_i] = f; self.last = f; self.next_i += 1
            while len(self.buf) > 16:
                self.buf.popitem(last=False)
        return self.buf.get(i, self.last)

    def frame(self, u0, u1=None):
        """u0/u1: segundos relativos ao ponto de entrada. Se o intervalo cobre >1 quadro, faz média."""
        i0 = int(round(u0 * self.R))
        if u1 is None:
            return self.get_index(i0).astype(np.float32)
        i1 = max(i0, int(round(u1 * self.R)))
        acc = None; n = 0
        for i in range(i0, i1 + 1):
            f = self.get_index(i).astype(np.float32)
            acc = f if acc is None else acc + f; n += 1
        return acc / n

    def close(self):
        try:
            self.p.stdout.close(); self.p.kill()
        except Exception:
            pass


# ---------------------------------------------------------------- transformações por quadro
def affine(img, zoom=1.0, cx=0.5, cy=0.5, dx=0.0, dy=0.0, rot=0.0):
    hh, ww = img.shape[:2]
    M = cv2.getRotationMatrix2D((ww * cx, hh * cy), rot, zoom)
    M[0, 2] += dx + (ww * 0.5 - ww * cx) * 0; M[1, 2] += dy
    return cv2.warpAffine(img, M, (ww, hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def hblur(img, length):
    L = int(abs(length))
    if L < 3:
        return img
    k = np.ones((1, L), np.float32) / L
    return cv2.filter2D(img, -1, k, borderType=cv2.BORDER_REFLECT)


def render_shot_frames(seg):
    """Gera os quadros (float32 RGB 1080x1920) de um plano do V1/V2 conforme a especificação."""
    n = seg['n']
    sp = seg.get('speed', 1.0)
    u = speed_curve(sp, n)
    if seg.get('umax') is not None:
        u = np.minimum(u, seg['umax'])
    vals = [sp] if isinstance(sp, (int, float)) else [s for _, s in sp]
    smin = min(vals)
    rate = 30 if smin >= 0.99 else int(min(120, 30 * math.ceil(1 / smin)))
    span = u[-1] + 0.2
    fs = FrameSource(seg['src'], seg['in'], span, rate=rate, crop=seg.get('crop'),
                     extra_vf=seg.get('vf'), size=seg.get('size', (W, H)))
    fx = seg.get('fx', [])
    z0, z1 = seg.get('zoom', (1.0, 1.0))
    zc = seg.get('zc', (0.5, 0.5))
    out = []
    WP = 0.2  # duração do whip
    for j in range(n):
        t = j / FPS
        a, b = u[j], u[j] + (u[j + 1] - u[j]) * 0.5   # obturador 180°
        spd = (u[j + 1] - u[j]) * FPS
        f = fs.frame(a, b if spd > 1.3 else None)
        p = j / max(n - 1, 1)
        z = z0 + (z1 - z0) * ease_io(p)
        dx = 0.0; blur = 0.0
        if 'whip_out' in fx and t > n / FPS - WP:
            q = ease_in((t - (n / FPS - WP)) / WP, 2); dx = -q * 900 * seg.get('wdir', 1); blur = 260 * q
        if 'whip_in' in fx and t < WP:
            q = 1 - ease_out(t / WP, 2); dx = q * 900 * seg.get('wdir', 1); blur = 260 * q
        if 'punch' in fx:   # pulso de escala no início (batida)
            z *= 1 + 0.06 * (1 - ease_out(t / 0.25, 2))
        if abs(z - 1) > 1e-4 or dx:
            f = affine(f, z, zc[0], zc[1], dx)
        if blur:
            f = hblur(f, blur)
        if 'flash_in' in fx and t < 0.2:
            f = f + (255 - f) * (1 - t / 0.2) * 0.85
        if 'fade_in' in fx:
            f = f * ease_io(t / seg.get('fade_d', 0.6))
        if 'fade_out' in fx:
            f = f * ease_io((n / FPS - t) / seg.get('fade_d', 0.6))
        out.append(np.clip(f, 0, 255).astype(np.uint8))
    fs.close()
    return out


def encode(frames, path, fps=FPS):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    hh, ww = frames[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{ww}x{hh}',
                          '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast',
                          '-pix_fmt', 'yuv420p', '-r', str(fps), path], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()


class AlphaWriter:
    """Grava camada RGBA como ProRes 4444 com canal alfa (para o Premiere) — premultiplicação não usada."""

    def __init__(self, path, ww=W, hh=H):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{ww}x{hh}',
                                   '-r', str(FPS), '-i', '-', '-c:v', 'prores_ks', '-profile:v', '4444',
                                   '-pix_fmt', 'yuva444p10le', '-vendor', 'apl0', '-alpha_bits', '16', path],
                                  stdin=subprocess.PIPE)

    def write(self, rgba):
        self.p.stdin.write(np.ascontiguousarray(rgba).tobytes())

    def close(self):
        self.p.stdin.close(); self.p.wait()


# ---------------------------------------------------------------- tipografia
def sprite_text(txt, fnt, color=WHITE, shadow=0.55, srad=10, soff=5, stroke=0):
    """Palavra pré-renderizada com sombra suave. Retorna RGBA (np.float32 0..1) e baseline offset."""
    asc, desc = fnt.getmetrics()
    bbox = fnt.getbbox(txt)
    pad = srad * 3
    ww = bbox[2] - min(bbox[0], 0) + pad * 2; hh = asc + desc + pad * 2
    img = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
    sh = Image.new('L', (ww, hh), 0)
    ImageDraw.Draw(sh).text((pad, pad + soff), txt, font=fnt, fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(srad))
    shadow_img = Image.new('RGBA', (ww, hh), (0, 0, 0, 0)); shadow_img.putalpha(sh.point(lambda v: int(v * shadow)))
    img = Image.alpha_composite(img, shadow_img)
    d = ImageDraw.Draw(img)
    d.text((pad, pad), txt, font=fnt, fill=color + (255,))
    glyph = Image.new('L', (ww, hh), 0); ImageDraw.Draw(glyph).text((pad, pad), txt, font=fnt, fill=255)
    arr = np.asarray(img).astype(np.float32) / 255
    return arr, np.asarray(glyph).astype(np.float32) / 255, pad, fnt.getlength(txt)


def over(dst, src, x, y, alpha=1.0, clip=None):
    """Compõe RGBA float src sobre dst (RGBA float) na posição x,y, com recorte opcional (x0,y0,x1,y1)."""
    x, y = int(round(x)), int(round(y))
    hh, ww = src.shape[:2]
    X0, Y0, X1, Y1 = 0, 0, dst.shape[1], dst.shape[0]
    if clip:
        X0, Y0, X1, Y1 = max(X0, clip[0]), max(Y0, clip[1]), min(X1, clip[2]), min(Y1, clip[3])
    sx0, sy0 = max(X0 - x, 0), max(Y0 - y, 0)
    sx1, sy1 = min(ww, X1 - x), min(hh, Y1 - y)
    if sx1 <= sx0 or sy1 <= sy0:
        return
    s = src[sy0:sy1, sx0:sx1]
    d = dst[y + sy0:y + sy1, x + sx0:x + sx1]
    a = s[..., 3:4] * alpha
    d[..., :3] = s[..., :3] * a + d[..., :3] * (1 - a)
    d[..., 3:4] = a + d[..., 3:4] * (1 - a)


class Lettering:
    """Bloco de texto cinético: palavras reveladas por máscara (sobem de dentro da linha),
    barra de acento âmbar, light sweep após a revelação e saída por máscara.
    O texto é exatamente o aprovado; apenas a quebra de linhas é definida aqui."""

    def __init__(self, lines, size=78, fname='BarlowCondensed-ExtraBold.ttf', x=96, y=None, yc=None,
                 align='left', highlight=(), lead=1.08, stagger=0.075, word_d=0.42, bar=True,
                 sweep=True, grad=True, hl_color=AMBER, color=WHITE, maxw=900, nobreak=(), manual=None):
        self.fnt = font(fname, size); self.size = size
        hlw = None
        if isinstance(lines, str):   # quebra automática pela largura; frases-chave não são quebradas
            text = lines
            hlmask = [False] * len(text)
            for ph in highlight:
                i0 = text.find(ph)
                while i0 >= 0:
                    for c in range(i0, i0 + len(ph)): hlmask[c] = True
                    i0 = text.find(ph, i0 + 1)
            words, pos = [], 0
            for w_ in text.split(' '):
                words.append((w_, any(hlmask[pos:pos + len(w_)]) and hlmask[pos])); pos += len(w_) + 1
            keep = list(nobreak)
            toks = []   # grupos inseparáveis
            i = 0
            while i < len(words):
                grp = [words[i]]
                for kb in keep:
                    kw = kb.split(' ')
                    if [w for w, _ in words[i:i + len(kw)]] == kw:
                        grp = words[i:i + len(kw)]; break
                toks.append(grp); i += len(grp)
            lines, cur = [], []
            for g in toks:
                cand = cur + g
                if self.fnt.getlength(' '.join(w for w, _ in cand)) > maxw and cur:
                    lines.append(cur); cur = list(g)
                else:
                    cur = cand
            lines.append(cur)
            if manual:   # quebras manuais (texto idêntico, só a divisão muda)
                assert ' '.join(manual) == text, 'quebra manual altera o texto'
                lines, k_ = [], 0
                for ml in manual:
                    nw = len(ml.split(' ')); lines.append(words[k_:k_ + nw]); k_ += nw
            hlw = [[f for _, f in ln] for ln in lines]
            lines = [' '.join(w for w, _ in ln) for ln in lines]
        self.lines = lines; self.align = align; self.bar = bar; self.sweep = sweep; self.grad = grad
        self.stagger = stagger; self.word_d = word_d
        asc, desc = self.fnt.getmetrics(); self.lh = int(size * lead)
        self.words = []   # (sprite, glyph, pad, x, y, line_idx, order)
        tot_h = self.lh * len(lines)
        if y is None:
            y = (yc if yc is not None else 1300) - tot_h / 2
        self.y = y; self.x = x
        k = 0
        space = self.fnt.getlength(' ')
        for li, line in enumerate(lines):
            ws = line.split(' ')
            lw = sum(self.fnt.getlength(w) for w in ws) + space * (len(ws) - 1)
            cx = x if align == 'left' else (W - lw) / 2
            for wi, w in enumerate(ws):
                if hlw is not None:
                    col = hl_color if hlw[li][wi] else color
                else:
                  col = hl_color if any(w.strip(',.–').lower() == hw.lower() or w.lower().startswith(hw.lower()) and len(hw) > 3 for hw in highlight) else color
                spr, gl, pad, adv = sprite_text(w, self.fnt, col)
                self.words.append((spr, gl, pad, cx, y + li * self.lh, li, k))
                cx += adv + space; k += 1
        self.nwords = k
        self.box = (x - 30, y - 10, W - 40, y + tot_h + 20)

    def frame(self, t, dur):
        """RGBA float (H,W,4) no instante t (s) de um bloco com duração dur."""
        out = np.zeros((H, W, 4), np.float32)
        x0, y0, x1, y1 = self.box
        out_p = ease_in((t - (dur - 0.35)) / 0.35, 2) if t > dur - 0.35 else 0.0
        in_p = ease_out(t / 0.5)
        if self.grad:  # gradiente escuro para leitura
            g0 = int(max(y0 - 380, 0)); g1 = min(int(y1 + 380), H)
            yy = np.arange(g0, g1)[:, None]
            mid = (y0 + y1) / 2; half = (g1 - g0) / 2
            a = np.clip(1 - np.abs(yy - mid) / half, 0, 1) ** 1.2 * 0.5 * in_p * (1 - out_p)
            out[g0:g1, :, 3] = a
        if self.bar and self.align == 'left':
            p = ease_out(t / 0.45) * (1 - out_p)
            bh = int((y1 - y0 - 10) * p)
            if bh > 0:
                out[int(y0) + 6:int(y0) + 6 + bh, self.x - 34:self.x - 22, :3] = np.array(AMBER) / 255
                out[int(y0) + 6:int(y0) + 6 + bh, self.x - 34:self.x - 22, 3] = 1
        sweep_t0 = 0.25 + self.nwords * self.stagger + self.word_d
        for spr, gl, pad, wx, wy, li, k in self.words:
            ts = 0.12 + k * self.stagger
            p = ease_out((t - ts) / self.word_d, 4)
            if p <= 0:
                continue
            dy = (1 - p) * self.lh * 0.9
            # saída: sobe e sai pela máscara da linha, escalonada por linha
            q = ease_in((t - (dur - 0.42 + li * 0.04)) / 0.32, 2) if t > dur - 0.42 + li * 0.04 else 0
            dy -= q * self.lh * 0.9
            clip = (0, int(wy - 6), W, int(wy + self.lh + 14))
            spr2 = spr
            if self.sweep and sweep_t0 < t < sweep_t0 + 1.0:
                sp = spr.copy()
                ww_ = spr.shape[1]
                cxs = (t - sweep_t0) / 1.0 * (W + 600) - 300 - wx
                xs = np.arange(ww_)[None, :] + 0.35 * np.arange(spr.shape[0])[:, None]
                band = np.exp(-((xs - cxs) / 70) ** 2) * 0.75
                sp[..., :3] = np.clip(sp[..., :3] + band[..., None] * gl[..., None], 0, 1)
                spr2 = sp
            over(out, spr2, wx - pad, wy - pad + dy, alpha=min(1, p * 1.4) * (1 - q * 0.3), clip=clip)
        return out


def bubbles_layer(n=40, seed=3, dur=8.0):
    """Partículas sutis (bolhas/bokeh dourado) subindo — retorna função t->RGBA float."""
    rng = np.random.default_rng(seed)
    P = [dict(x=rng.uniform(0, W), y=rng.uniform(0, H), r=rng.uniform(4, 22), v=rng.uniform(40, 140),
              a=rng.uniform(0.15, 0.55), ph=rng.uniform(0, 6.28), sw=rng.uniform(8, 30)) for _ in range(n)]
    cache = {}

    def disc(r):
        r = int(r)
        if r not in cache:
            s = r * 4
            im = Image.new('L', (s, s), 0); ImageDraw.Draw(im).ellipse([s / 4, s / 4, s * 3 / 4, s * 3 / 4], fill=255)
            im = im.filter(ImageFilter.GaussianBlur(r * 0.35))
            a = np.asarray(im).astype(np.float32) / 255
            rgba = np.zeros((s, s, 4), np.float32); rgba[..., 0] = GOLD[0] / 255; rgba[..., 1] = GOLD[1] / 255
            rgba[..., 2] = GOLD[2] / 255; rgba[..., 3] = a
            cache[r] = rgba
        return cache[r]

    def f(t, alpha=1.0):
        out = np.zeros((H, W, 4), np.float32)
        for p in P:
            y = (p['y'] - p['v'] * t) % (H + 100) - 50
            x = p['x'] + math.sin(t * 1.3 + p['ph']) * p['sw']
            d = disc(p['r']); over(out, d, x - d.shape[1] / 2, y - d.shape[0] / 2, p['a'] * alpha)
        return out
    return f
