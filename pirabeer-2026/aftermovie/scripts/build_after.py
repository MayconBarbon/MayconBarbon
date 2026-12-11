# -*- coding: utf-8 -*-
"""Render do aftermovie PiraBeer 2026: planos (V1/V2), composições (V3), letterings (V4),
marca-d'água (V5), áudio (A1–A4) e prévia MP4. Uso: python3 build_after.py [etapas...]
Etapas: segs comps text audio final (padrão: todas)."""
import os, sys, json, subprocess, math, glob
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_after import *
import importlib
E = importlib.import_module(os.environ.get('AFTER_EDL', 'edl_after'))

OUT = os.environ.get('AFTER_OUT', os.path.join(ROOT, 'PIRABEER_2026_FINAL'))
SEGD = os.path.join(WORK, 'segs')
SC = os.path.join(WORK, 'scenes')
for d in ['01_XML', '02_PREVIEW_MP4', '03_MOTION_GRAPHICS', '04_VFX', '05_COMPOSICOES', '06_SOUND_DESIGN',
          '07_PROJETOS_EDITAVEIS', '08_IDENTIDADE_VISUAL']:
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

SHOTS = {}
for k, f in [('D26', '26_11'), ('D27', '27_11'), ('D28', '28_11'), ('D29', '29_11')]:
    for line in open(os.path.join(SC, f + '_shots.txt')):
        i, a, b, d = line.split(); SHOTS[f'{k}#{i}'] = (float(a), float(b))


def umax_for(shot, tin):
    base = shot.rstrip('abcdefghijklmnopqrstuvwxyz')
    if base not in SHOTS:
        return None
    return SHOTS[base][1] - tin - 0.04


def seg_path(s):
    key = {k: v for k, v in s.items() if k not in ('t0', 't1', 'blk', 'note', 'lt', 'track')}
    return os.path.join(SEGD, f"s{s['f0']:05d}_{s['kind']}_{h(key)}.mp4")


# ============================================================ composições (V3)
def comp_pin(s):
    seg = dict(src=s['src'], **{'in': s['tin']}, speed=s['speed'], n=s['n'], zoom=(1.0, 1.0))
    frames = render_shot_frames(seg)
    # tracking 2D (similaridade: posição, escala, rotação) encadeado quadro a quadro
    g0 = cv2.cvtColor(cv2.resize(frames[0], (540, 960)), cv2.COLOR_RGB2GRAY)
    M = np.eye(3); Ms = [M.copy()]
    prev = g0
    for f in frames[1:]:
        g = cv2.cvtColor(cv2.resize(f, (540, 960)), cv2.COLOR_RGB2GRAY)
        p0 = cv2.goodFeaturesToTrack(prev, 400, 0.01, 8)
        p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, winSize=(21, 21), maxLevel=3)
        A, inl = cv2.estimateAffinePartial2D(p0[st == 1], p1[st == 1], method=cv2.RANSAC, ransacReprojThreshold=2)
        A3 = np.vstack([A, [0, 0, 1]]); M = A3 @ M; Ms.append(M.copy()); prev = g
    anchor = np.array([580 / 2, 950 / 2, 1.0])
    # pino (desenhado em 2x para nitidez)
    def pin_img(sc):
        R = int(52 * sc); hgt = int(R * 2.75)
        im = Image.new('RGBA', (R * 2 + 40, hgt + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        cx = R + 20
        d.ellipse([20, 20, 20 + 2 * R, 20 + 2 * R], fill=AMBER + (255,))
        d.polygon([(cx - R * 0.82, 20 + R * 1.45), (cx + R * 0.82, 20 + R * 1.45), (cx, 20 + hgt)], fill=AMBER + (255,))
        r2 = R * 0.42; d.ellipse([cx - r2, 20 + R - r2, cx + r2, 20 + R + r2], fill=(255, 255, 255, 255))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.45)))
        sh = sh.filter(ImageFilter.GaussianBlur(8))
        base = Image.new('RGBA', (im.size[0] + 30, im.size[1] + 30), (0, 0, 0, 0))
        base.alpha_composite(sh, (14, 18)); base.alpha_composite(im, (0, 0))
        return np.asarray(base).astype(np.float32) / 255, cx, 20 + hgt
    out = []
    for j, (f, M) in enumerate(zip(frames, Ms)):
        t = j / FPS
        pt = (M @ anchor)[:2] * 2
        sc = math.sqrt(abs(np.linalg.det(M[:2, :2])))
        fr = f.astype(np.float32) / 255
        lay = np.zeros((H, W, 4), np.float32)
        # anéis pulsantes no chão (seguem escala do drone)
        for k0 in (0.85, 2.05, 3.25):
            q = (t - k0) / 1.3
            if 0 < q < 1:
                rr = (30 + 230 * ease_out(q)) * sc; a = 0.85 * (1 - q)
                ring = np.zeros((H, W), np.uint8)
                cv2.ellipse(ring, (int(pt[0]), int(pt[1])), (int(rr), int(rr * 0.92)), 0, 0, 360, 255, max(2, int(5 * sc)), cv2.LINE_AA)
                rg = ring.astype(np.float32) / 255 * a
                lay[..., :3] = lay[..., :3] * (1 - rg[..., None]) + np.array(AMBER) / 255 * rg[..., None]
                lay[..., 3] = np.maximum(lay[..., 3], rg)
        if t > 0.35:
            q = (t - 0.35) / 0.55
            drop = (1 - ease_out_back(q, 2.2)) * -420 if q < 1 else 0
            img, tx, ty = pin_img(max(0.6, sc))
            over(lay, img, pt[0] - tx, pt[1] - ty + drop, alpha=min(1, q * 3))
        fr = fr * (1 - lay[..., 3:4]) + lay[..., :3] * lay[..., 3:4]
        out.append((fr * 255).astype(np.uint8))
    return out


def comp_collage(s):
    n = s['n']; tiles = s['tiles']
    m, gap, top = 40, 14, 190
    tw = (W - 2 * m - gap) // 2; th = (H - 2 * top - 2 * gap) // 3
    ch = (W / (tw / th)) / H
    clips = []
    for i, tile in enumerate(tiles):
        src, tin, shot, sp = tile[:4]
        crop = tuple(tile[4]) if len(tile) > 4 else (0, (1 - ch) / 2, 1, ch)
        ts = 0.22 * i - (0.12 if i == 0 else 0.0)   # V03: 1º quadro já visível no 1º frame (sem quadros escuros)
        nn = n - int(ts * FPS)
        seg = dict(src=src, **{'in': tin}, speed=sp, n=nn, size=(tw, th), crop=crop,
                   umax=umax_for(shot, tin))
        clips.append((ts, render_shot_frames(seg)))
    # etiqueta com o número e o nome da cervejaria em cada quadro
    labels = []
    fnum = ImageFont.truetype(os.path.join(FONTS, 'BarlowCondensed-ExtraBold.ttf'), 44)
    fnam = ImageFont.truetype(os.path.join(FONTS, 'BarlowCondensed-Bold.ttf'), 40)
    for num, nm in s.get('names', []):
        num_s = f'{num:02d}'
        wn = fnum.getlength(num_s); wm = fnam.getlength(nm)
        lw, lh = int(wn + wm + 58), 62
        lab = Image.new('RGBA', (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(lab)
        d.rounded_rectangle([0, 0, lw - 1, lh - 1], 14, fill=(12, 10, 8, 200))
        d.text((16, 6), num_s, font=fnum, fill=AMBER + (255,))
        d.text((16 + wn + 14, 10), nm, font=fnam, fill=(255, 255, 255, 255))
        la = np.asarray(lab).astype(np.float32)
        labels.append((la[..., :3], la[..., 3:] / 255))
    # cantos arredondados
    rm = Image.new('L', (tw, th), 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, tw - 1, th - 1], 22, fill=255)
    rmask = np.asarray(rm).astype(np.float32)[..., None] / 255
    shadow = cv2.GaussianBlur(np.pad(rmask[..., 0], 40), (0, 0), 16) * 0.6
    out = []
    bgc = np.array([18, 16, 14], np.float32)
    for j in range(n):
        t = j / FPS
        fr = np.ones((H, W, 3), np.float32) * bgc
        for i, (ts, cf) in enumerate(clips):
            q = (t - ts) / 0.42
            if q <= 0:
                continue
            k = min(len(cf) - 1, j - int(ts * FPS))
            img = cf[max(k, 0)].astype(np.float32)
            if i < len(labels):
                lc, la = labels[i]; lh_, lw_ = la.shape[:2]; ly, lx = th - lh_ - 18, 18
                img[ly:ly + lh_, lx:lx + lw_] = lc * la + img[ly:ly + lh_, lx:lx + lw_] * (1 - la)
            sc = 0.78 + 0.22 * ease_out_back(min(q, 1), 1.6); al = min(1, q * 2.2)
            col, row = i % 2, i // 2
            cx = m + col * (tw + gap) + tw / 2; cy = top + row * (th + gap) + th / 2
            ww, hh = max(2, int(tw * sc)), max(2, int(th * sc))
            im2 = cv2.resize(img, (ww, hh)); mk = cv2.resize(rmask, (ww, hh))[..., None] * al
            shw = cv2.resize(shadow, (ww + int(80 * sc), hh + int(80 * sc)))[..., None] * al
            x0, y0 = int(cx - ww / 2), int(cy - hh / 2)
            sx0, sy0 = x0 - int(40 * sc), y0 - int(40 * sc) + 10
            sl = fr[max(sy0, 0):sy0 + shw.shape[0], max(sx0, 0):sx0 + shw.shape[1]]
            shc = shw[max(0, -sy0):max(0, -sy0) + sl.shape[0], max(0, -sx0):max(0, -sx0) + sl.shape[1]]
            sl[:] = sl * (1 - shc)
            reg = fr[y0:y0 + hh, x0:x0 + ww]
            reg[:] = im2[:reg.shape[0], :reg.shape[1]] * mk[:reg.shape[0], :reg.shape[1]] + reg * (1 - mk[:reg.shape[0], :reg.shape[1]])
        # saída: zoom para dentro com desfoque radial + flash
        te = n / FPS - t
        if te < 0.45:
            q = ease_in(1 - te / 0.45, 2)
            acc = np.zeros_like(fr)
            for k in range(5):
                acc += affine(fr, 1 + q * (0.7 + 0.06 * k))
            fr = acc / 5
            fr = fr + (255 - fr) * max(0, (q - 0.6) / 0.4) * 0.9
        out.append(np.clip(fr, 0, 255).astype(np.uint8))
    return out


_REMBG = None


def person_mask(rgb_small):
    global _REMBG
    from rembg import remove, new_session
    if _REMBG is None:
        _REMBG = new_session('isnet-general-use')
    m = remove(Image.fromarray(rgb_small), session=_REMBG, only_mask=True)
    return np.asarray(m).astype(np.float32) / 255


def comp_roto18(s):
    seg = dict(src=s['src'], **{'in': s['tin']}, speed=s['speed'], n=s['n'], zoom=(1.0, 1.05), umax=umax_for(s['shot'], s['tin']))
    frames = render_shot_frames(seg)
    fnt = font('Anton-Regular.ttf', 860)
    cache = {}

    def num_img(v):
        if v not in cache:
            spr, gl, pad, adv = sprite_text(str(v), fnt, AMBER, shadow=0.5, srad=24, soff=12)
            cache[v] = (spr, gl, pad, adv)
        return cache[v]
    out = []; mprev = None
    os.makedirs(os.path.join(OUT, '04_VFX', 'roto_mascaras_18'), exist_ok=True)
    for j, f in enumerate(frames):
        t = j / FPS
        m = person_mask(cv2.resize(f, (540, 960)))
        m = cv2.resize(m, (W, H))
        m = m if mprev is None else 0.55 * m + 0.45 * mprev; mprev = m
        mm = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]
        cv2.imwrite(os.path.join(OUT, '04_VFX', 'roto_mascaras_18', f'mask_{j:04d}.png'), (mm[..., 0] * 255).astype(np.uint8))
        fr = f.astype(np.float32) / 255
        q = (t - 0.12) / 0.75
        v = int(round(18 * ease_out(min(max(q, 0), 1), 3)))
        if q > 0:
            spr, gl, pad, adv = num_img(max(v, 1) if q > 0.02 else 1)
            sc = 1.12 - 0.12 * ease_out(min(q, 1), 3)
            al = min(1, q * 2.5)
            if 1.3 < t < 2.3:   # light sweep
                spr = spr.copy(); ww_ = spr.shape[1]
                cxs = (t - 1.3) * (ww_ + 600) - 300
                xs = np.arange(ww_)[None, :] + 0.35 * np.arange(spr.shape[0])[:, None]
                band = np.exp(-((xs - cxs) / 90) ** 2) * 0.6
                spr[..., :3] = np.clip(spr[..., :3] + band[..., None] * gl[..., None], 0, 1)
            if abs(sc - 1) > 1e-3:
                spr = cv2.resize(spr, (int(spr.shape[1] * sc), int(spr.shape[0] * sc)))
            lay = np.zeros((H, W, 4), np.float32)
            over(lay, spr, W / 2 - spr.shape[1] / 2 + 14, 650 - spr.shape[0] / 2, al)
            bg = fr * (1 - lay[..., 3:4]) + lay[..., :3] * lay[..., 3:4]
            fr = mm * fr + (1 - mm) * bg
        if t < 0.12:
            fr = fr + (1 - fr) * (1 - t / 0.12) * 0.9
        out.append((np.clip(fr, 0, 1) * 255).astype(np.uint8))
    return out


def comp_split(s):
    n = s['n']; bands = s['bands']; bh = H // 3
    clips = []
    for i, (src, tin, shot, sp) in enumerate(bands):
        seg = dict(src=src, **{'in': tin}, speed=sp, n=n, umax=umax_for(shot, tin))
        clips.append(render_shot_frames(seg))
    out = []
    for j in range(n):
        t = j / FPS
        fr = np.zeros((H, W, 3), np.float32) + 10
        te = n / FPS - t
        ex = ease_io(1 - te / 0.6) if te < 0.6 else 0.0   # expansão final do painel central
        for i in range(3):
            q = (t - (0.08 + 0.45 * i)) / 0.5
            if q <= 0:
                continue
            src = clips[i][j].astype(np.float32)
            dirn = -1 if i % 2 == 0 else 1
            dx = (1 - ease_out(min(q, 1), 4)) * W * dirn
            vel = abs(dx) * 0.25
            if i == 1:
                y0 = int(bh - bh * ex); y1 = int(2 * bh + bh * ex)
            else:
                y0, y1 = i * bh, (i + 1) * bh
                y0 += int((-1 if i == 0 else 1) * ex * bh * 1.05); y1 += int((-1 if i == 0 else 1) * ex * bh * 1.05)
            y0c, y1c = max(y0, 0), min(y1, H)
            if y1c <= y0c:
                continue
            band = src[y0c:y1c]
            if dx:
                band = hblur(affine(band, 1.0, 0.5, 0.5, dx), vel)
            if i == 1 or ex == 0:
                fr[y0c:y1c] = band
            else:
                fr[y0c:y1c] = band
        if ex < 1:   # divisórias âmbar
            for yy in (bh, 2 * bh):
                q = ease_out((t - 0.9) / 0.4) * (1 - ex)
                if q > 0:
                    L_ = int(W * q); fr[yy - 3:yy + 3, (W - L_) // 2:(W + L_) // 2] = np.array(AMBER)
        if j < 4:
            fr = fr + (255 - fr) * (1 - j / 4) * 0.6
        out.append(np.clip(fr, 0, 255).astype(np.uint8))
    return out


def comp_freeze(s):
    n = s['n']; nplay = 45
    seg = dict(src=s['src'], **{'in': s['tin']}, speed=s['speed'], n=nplay, umax=umax_for(s['shot'], s['tin']))
    play = render_shot_frames(seg)
    last = play[-1].astype(np.float32)
    bgb = cv2.GaussianBlur(last, (0, 0), 28) * 0.45 + np.array(AMBER, np.float32) * 0.06
    out = list(play)
    bord = 18
    for j in range(n - nplay):
        t = j / FPS
        p = ease_out(t / 0.5, 3)
        sc = 1.0 - 0.33 * p + 0.02 * (t / ((n - nplay) / FPS)); rot = -4.5 * p
        cy = H * (0.5 - 0.11 * p)
        card = cv2.copyMakeBorder(last, bord, bord, bord, bord, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        ch_, cw_ = card.shape[:2]
        M = cv2.getRotationMatrix2D((cw_ / 2, ch_ / 2), rot, sc)
        M[0, 2] += W / 2 - cw_ / 2; M[1, 2] += cy - ch_ / 2
        warped = cv2.warpAffine(card, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0))
        mk = cv2.warpAffine(np.ones((ch_, cw_), np.float32), M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        sh = cv2.GaussianBlur(cv2.warpAffine(np.ones((ch_, cw_), np.float32), M, (W, H)), (0, 0), 30)
        sh = np.roll(sh, 24, axis=0)[..., None] * 0.65 * p
        bg = last * (1 - p) + bgb * p
        bg = bg * (1 - sh)
        fr = warped * mk + bg * (1 - mk)
        if j < 3:
            fr = fr + (255 - fr) * (1 - j / 3) * 0.8
        out.append(np.clip(fr, 0, 255).astype(np.uint8))
    return out


def comp_endcard(s, prev_path):
    n = s['n']
    # fundo: último quadro do plano anterior, desfocado e escurecido
    tmp = os.path.join(WORK, 'last.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', prev_path, '-frames:v', '1', tmp])
    last = cv2.cvtColor(cv2.imread(tmp), cv2.COLOR_BGR2RGB).astype(np.float32)
    bgb = cv2.GaussianBlur(last, (0, 0), 40) * 0.32
    bgf = None
    if s.get('bg'):   # fundo vivo: take aéreo em câmera lenta com interpolação por mistura de quadros + push-in
        bsrc, btin, bshot, bsp = s['bg']
        nsrc = int(math.ceil(n / FPS * bsp * FPS)) + 2
        raw = render_shot_frames(dict(src=bsrc, **{'in': btin}, speed=1.0, n=nsrc, umax=umax_for(bshot, btin)))
        raw = [f.astype(np.float32) for f in raw]

        def bgf(j):
            u = j * bsp; i0 = min(int(u), len(raw) - 1); i1 = min(i0 + 1, len(raw) - 1); w = u - int(u)
            f = raw[i0] * (1 - w) + raw[i1] * w
            z = 1.22 + 0.08 * (j / max(n - 1, 1))   # V03: centro baixo, a faixa da marca gravada fica fora do quadro
            f = affine(f, zoom=z, cy=0.78)
            return cv2.GaussianBlur(f, (0, 0), 2.2) * 0.42
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - W / 2) / 620) ** 2 + ((yy - H * 0.46) / 760) ** 2))[..., None] * np.array(AMBER, np.float32) * 0.16
    pb = Image.open(os.path.join(LOGOS, 'pirabeer_4ed_branco_transparente.png')).convert('RGBA')
    st = Image.open(os.path.join(LOGOS, 'secretaria-turismo_branco.png')).convert('RGBA')
    pb = pb.resize((640, round(pb.height * 640 / pb.width)), Image.LANCZOS)
    sw = s.get('st_w', 500)   # V04: largura visível da marca da Secretaria = largura visível do logo 4º PiraBeer
    st = st.resize((sw, round(st.height * sw / st.width)), Image.LANCZOS)
    gap = 120; tot = pb.height + gap + st.height; y0 = (H - tot) / 2 - 40
    pba = np.asarray(pb).astype(np.float32) / 255; sta = np.asarray(st).astype(np.float32) / 255
    items = [(pba, 0.25, y0), (sta, 0.75, y0 + pb.height + gap)]
    if s.get('regua'):   # V04: régua de logos do Governo do Estado, exatamente como enviada, numa faixa da mesma cor do fundo do arquivo
        rg = Image.open(os.path.join(LOGOS, s['regua'])).convert('RGB')
        rw = 1000; rg = rg.resize((rw, round(rg.height * rw / rg.width)), Image.LANCZOS)
        rga = np.asarray(rg).astype(np.float32) / 255
        bgc = np.median(np.concatenate([rga[:2].reshape(-1, 3), rga[-2:].reshape(-1, 3)]), axis=0)
        ph = rga.shape[0] + 56
        plate = np.ones((ph, W, 4), np.float32); plate[..., :3] = bgc
        plate[28:28 + rga.shape[0], (W - rw) // 2:(W - rw) // 2 + rw, :3] = rga
        ptop = H - 330 - ph / 2
        items.append((plate, 1.25, ptop))
        # V04: marca da Secretaria (Prefeitura) centrada entre o fim visível do 4º PiraBeer e o topo da faixa do Estado
        def vis(a):
            r = np.where(a[..., 3].max(axis=1) > 0.08)[0]; return r[0], r[-1]
        p0, p1 = vis(pba); s0, s1 = vis(sta)
        sy = (y0 + p1 + ptop) / 2 - (s0 + s1) / 2
        if s.get('st_center'):
            items[1] = (sta, 0.75, sy)
    bub = bubbles_layer(46, seed=7)
    out = []
    for j in range(n):
        t = j / FPS
        a_in = ease_io(t / 0.5)
        fr = ((bgf(j) if bgf else bgb) + glow) / 255
        if not bgf:
            fr = fr * a_in
        b = bub(t, 0.55 * a_in)
        fr = fr * (1 - b[..., 3:4]) + b[..., :3] * b[..., 3:4]
        lay = np.zeros((H, W, 4), np.float32)
        for img, ts, yy0 in items:
            q = ease_out((t - ts) / 0.8, 3)
            if q <= 0:
                continue
            sc = 0.93 + 0.07 * q
            im = cv2.resize(img, (int(img.shape[1] * sc), int(img.shape[0] * sc)), interpolation=cv2.INTER_AREA)
            if q < 1:
                im = cv2.GaussianBlur(im, (0, 0), max(0.1, (1 - q) * 6))
            over(lay, im, W / 2 - im.shape[1] / 2, yy0 + img.shape[0] / 2 - im.shape[0] / 2, q)
        fr = fr * (1 - lay[..., 3:4]) + lay[..., :3] * lay[..., 3:4]
        te = n / FPS - t
        if te < 0.7:
            fr = fr * ease_io(te / 0.7)
        out.append((np.clip(fr, 0, 1) * 255).astype(np.uint8))
    return out


# ============================================================ etapa: segmentos
def render_seg(s):
    path = seg_path(s)
    if os.path.exists(path):
        return path
    k = s['kind']
    if k == 'shot':
        seg = dict(s)
        if seg['src'] not in ('P', 'A', 'K'):
            seg['umax'] = umax_for(s['shot'], s['in'])
        fr = render_shot_frames(seg)
    elif k == 'pin':
        fr = comp_pin(s)
    elif k == 'collage':
        fr = comp_collage(s)
    elif k == 'roto18':
        fr = comp_roto18(s)
    elif k == 'split':
        fr = comp_split(s)
    elif k == 'freeze':
        fr = comp_freeze(s)
    elif k == 'endcard':
        return None
    assert len(fr) == s['n'], (s['kind'], s['t0'], len(fr), s['n'])
    encode(fr, path + '.tmp.mp4'); os.rename(path + '.tmp.mp4', path)
    print('ok', s['t0'], k, s.get('shot', ''), flush=True)
    return path


def stage_segs():
    segs = E.segments()
    heavy = [s for s in segs if s['kind'] in ('roto18',)]
    light = [s for s in segs if s['kind'] not in ('roto18', 'endcard')]
    with Pool(4) as p:
        p.map(render_seg, light, chunksize=1)
    for s in heavy:
        render_seg(s)
    # cartela final (depende do último plano)
    end = [s for s in segs if s['kind'] == 'endcard'][0]
    prev = [s for s in segs if s['f1'] == end['f0']][0]
    path = seg_path(end)
    if not os.path.exists(path):
        encode(comp_endcard(end, seg_path(prev)), path)


if __name__ == '__main__':
    st = sys.argv[1:] or ['segs']
    E.check_unique()
    if 'segs' in st:
        stage_segs()
