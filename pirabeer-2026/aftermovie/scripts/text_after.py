# -*- coding: utf-8 -*-
"""Letterings (V4), lower thirds e marca-d'água (V5) — camadas com canal alfa (ProRes 4444)."""
import os, sys, json
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_after import *
import importlib
E = importlib.import_module(os.environ.get('AFTER_EDL', 'edl_after'))

OUT = os.environ.get('AFTER_OUT', os.path.join(ROOT, 'PIRABEER_2026_FINAL'))
MG = os.path.join(OUT, '03_MOTION_GRAPHICS')
ID = os.path.join(OUT, '08_IDENTIDADE_VISUAL')
os.makedirs(MG, exist_ok=True); os.makedirs(ID, exist_ok=True)


def write_layer(name, n, fn, still_at=None):
    path = os.path.join(MG, name + '.mov')
    if os.path.exists(path) and not os.environ.get('FORCE'):
        return path
    w = AlphaWriter(path + '.tmp.mov')
    for j in range(n):
        fr = fn(j / FPS)
        rgba = np.clip(fr * 255, 0, 255).astype(np.uint8)
        w.write(rgba)
        if still_at is not None and j == int(still_at * FPS):
            Image.fromarray(rgba).save(os.path.join(MG, name + '_still.png'))
    w.close(); os.rename(path + '.tmp.mov', path)
    print('layer', name, flush=True)
    return path


def stack_text(spec):
    """Texto 1: tipografia cinética sincronizada — uma frase por batida forte, empilhando."""
    fnt = font('BarlowCondensed-ExtraBold.ttf', 128)
    lh = 136
    sprites = []
    for i, ph in enumerate(spec['phrases']):
        spr, gl, pad, adv = sprite_text(ph, fnt, AMBER if i == 0 else WHITE, shadow=0.6, srad=14, soff=6)
        sprites.append((spr, gl, pad, adv))
    y0 = 1010 - lh * 2
    dur = spec['t1'] - spec['t0']

    def fn(t):
        out = np.zeros((H, W, 4), np.float32)
        ga = ease_out(t / 0.4) * (1 - (ease_in((t - (dur - 0.3)) / 0.3) if t > dur - 0.3 else 0))
        yy = np.arange(H)[:, None]
        out[..., 3] = (np.clip(1 - np.abs(yy - 1010) / 620, 0, 1) ** 1.3 * 0.45 * ga)
        for i, (spr, gl, pad, adv) in enumerate(sprites):
            ts = spec['beats'][i] - spec['t0']
            q = ease_out((t - ts) / 0.38, 4)
            if q <= 0:
                continue
            y = y0 + i * lh; x = (W - adv) / 2
            dy = (1 - q) * lh * 0.95
            qo = ease_in((t - (dur - 0.36 + i * 0.03)) / 0.28, 2) if t > dur - 0.36 + i * 0.03 else 0
            dy -= qo * lh
            s2 = spr
            if 0 < t - ts < 0.55:   # sweep de luz na entrada da frase
                s2 = spr.copy(); cxs = (t - ts) / 0.55 * (spr.shape[1] + 500) - 250
                xs = np.arange(spr.shape[1])[None, :] + 0.4 * np.arange(spr.shape[0])[:, None]
                band = np.exp(-((xs - cxs) / 60) ** 2) * 0.7
                s2[..., :3] = np.clip(s2[..., :3] + band[..., None] * gl[..., None], 0, 1)
            over(out, s2, x - pad, y - pad + dy, alpha=min(1, q * 1.5), clip=(0, int(y - 10), W, int(y + lh + 20)))
        return out
    return fn


# posição do GC por depoimento (respeita os ajustes do cliente na Pira_final.xml: Paulo mais alto, Ana à direita e acima)
LT_POS = {'paulo': ('left', 1080), 'kaique': ('left', 1330), 'ana': ('right', 1230)}
LT_MARGIN = 64   # margem segura lateral (px)


def lower_third(name, role, dur, pos='kaique'):
    """GC de nome — V02: nome 104 px / função 58 px, painel escuro (80%) com barra âmbar, hierarquia clara.
    Legível em tela de celular (ver simulação no relatório)."""
    f1 = font('BarlowCondensed-ExtraBold.ttf', 104); f2 = font('BarlowCondensed-SemiBold.ttf', 58)
    s1 = sprite_text(name.upper(), f1, WHITE, shadow=0.35, srad=6, soff=3)
    s2 = sprite_text(role, f2, (255, 214, 150), shadow=0.35, srad=5, soff=2)
    padx, pady, bar = 40, 22, 14
    tw = max(s1[3], s2[3]); pw = int(tw + 2 * padx + bar); ph = int(104 * 1.0 + 58 * 1.05 + 2 * pady)
    align, y = LT_POS.get(pos, LT_POS['kaique'])
    x = LT_MARGIN if align == 'left' else W - LT_MARGIN - pw
    panel = np.zeros((ph, pw, 4), np.float32)
    pim = Image.new('L', (pw, ph), 0); ImageDraw.Draw(pim).rounded_rectangle([0, 0, pw - 1, ph - 1], 18, fill=255)
    pm = np.asarray(pim).astype(np.float32) / 255
    panel[..., :3] = np.array([14, 12, 10], np.float32) / 255; panel[..., 3] = pm * 0.80
    bx0 = 0 if align == 'left' else pw - bar
    panel[:, bx0:bx0 + bar, :3] = np.array(AMBER, np.float32) / 255; panel[:, bx0:bx0 + bar, 3] = pm[:, bx0:bx0 + bar]
    tx = x + (bar if align == 'left' else 0) + padx

    def fn(t):
        out = np.zeros((H, W, 4), np.float32)
        p = ease_out(t / 0.4, 3); q = ease_in((t - (dur - 0.35)) / 0.35, 2) if t > dur - 0.35 else 0
        vis = p * (1 - q)
        cw = int(pw * vis)
        if cw > 1:
            sub = panel[:, :cw] if align == 'left' else panel[:, pw - cw:]
            over(out, sub, x if align == 'left' else x + pw - cw, y, alpha=1)
        for k, (spr, gl, pad, adv) in enumerate((s1, s2)):
            pk = ease_out((t - 0.15 - 0.1 * k) / 0.35, 3) * (1 - q)
            if pk <= 0:
                continue
            yy = y + pady - 14 + (0 if k == 0 else 104)
            over(out, spr, tx - pad, yy - pad + (1 - pk) * 26, alpha=pk, clip=(x, y, x + pw, y + ph))
        return out
    return fn


def brand_tags(tags, t0, dur):
    """Etiqueta de cada cervejaria na montagem rápida: contador 01/18 + nome (troca a cada corte)."""
    fnum = font('BarlowCondensed-ExtraBold.ttf', 56); fnam = font('BarlowCondensed-ExtraBold.ttf', 88)
    sp = []
    for (t, num, nm) in tags:
        sp.append((t - t0, sprite_text(f'{num:02d}/18', fnum, AMBER, shadow=0.6), sprite_text(nm, fnam, WHITE, shadow=0.7, srad=12, soff=5)))
    x, y = 110, 1440

    def fn(t):
        out = np.zeros((H, W, 4), np.float32)
        p = ease_out(t / 0.3); q = ease_in((t - (dur - 0.25)) / 0.25, 2) if t > dur - 0.25 else 0
        bh = int(150 * p * (1 - q))
        if bh > 0:
            out[y + 6:y + 6 + bh, x - 30:x - 20, :3] = np.array(AMBER) / 255; out[y + 6:y + 6 + bh, x - 30:x - 20, 3] = 1
        cur = [e for e in sp if e[0] <= t + 1e-6]
        if not cur or q >= 1:
            return out
        ts, (s1, g1, p1, a1), (s2, g2, p2, a2) = cur[-1]
        k = ease_out((t - ts) / 0.14, 3)
        over(out, s1, x - p1, y - p1, alpha=1 - q, clip=(x - 8, y - 6, W, y + 66))
        dx = -(1 - k) * 60
        over(out, s2, x - p2 + dx, y + 62 - p2, alpha=min(1, k * 1.4) * (1 - q), clip=(x - 8, y + 56, W, y + 170))
        return out
    return fn


def watermark_png():
    """Marca-d'água oficial (arquivo original, sem alteração de cor/forma), dimensionada para a sequência."""
    lg = Image.open(os.path.join(LOGOS, 'secretaria-turismo_branco.png')).convert('RGBA')
    if getattr(E, 'WATERMARK_GEO', None):   # V03: geometria/opacidade medidas na marca gravada (norm_marca.py)
        gw, gx, gy, gop = E.WATERMARK_GEO
        A = np.asarray(lg).astype(np.float32)
        sc = gw / A.shape[1]
        M = np.array([[sc, 0, gx], [0, sc, gy]], np.float32)
        al = cv2.warpAffine(A[..., 3] / 255, M, (W, H), flags=cv2.INTER_AREA) * gop
        canvas = np.zeros((H, W, 4), np.uint8); canvas[..., :3] = 255
        canvas[..., 3] = np.clip(al * 255 + 0.5, 0, 255).astype(np.uint8)
        p = os.path.join(ID, 'MARCA_DAGUA_secretaria_1080x1920.png')
        Image.fromarray(canvas).save(p)
        return p, dict(x=gx, y=gy, w=gw, h=round(A.shape[0] * sc, 1), opacity=gop)
    wm = getattr(E, 'WATERMARK', None)
    sc, cx, cy, op = wm or (1.0, 0.0, 0.0, 1.0)
    w0, x0, y0 = 441, 587, 139
    hgt0 = lg.height * w0 / lg.width
    w = round(w0 * sc); hgt = round(lg.height * w / lg.width)
    x = round(W / 2 + (x0 - W / 2) * sc + cx * W / 2); y = round(H / 2 + (y0 - H / 2) * sc + cy * H / 2)
    lg = lg.resize((w, hgt), Image.LANCZOS)
    a = np.asarray(lg).astype(np.float32); a[..., 3] *= 0.8 * op
    canvas = np.zeros((H, W, 4), np.uint8)
    canvas[y:y + hgt, x:x + w] = a.astype(np.uint8)
    p = os.path.join(ID, 'MARCA_DAGUA_secretaria_1080x1920.png')
    Image.fromarray(canvas).save(p)
    return p, dict(x=x, y=y, w=w, h=hgt, opacity=round(0.8 * op, 3))


def main():
    layers = []
    for sp in E.TEXTS:
        dur = sp['t1'] - sp['t0']; n = round(dur * FPS)
        if sp.get('kind') == 'stack':
            fn = stack_text(sp)
        else:
            L = Lettering(sp['text'], size=sp.get('size', 76), highlight=sp.get('hl', ()), yc=sp.get('yc', 1400),
                          stagger=sp.get('stagger', 0.08), maxw=860, nobreak=sp.get('nobreak', ()), manual=sp.get('manual'))
            fn = (lambda L, dur: (lambda t: L.frame(t, dur)))(L, dur)
        name = f"{sp['id']}_lettering"
        p = write_layer(name, n, fn, still_at=dur * 0.7)
        layers.append(dict(file=p, t0=sp['t0'], dur=dur, track='V4', name=name, text=sp.get('text') or ' '.join(sp['phrases'])))
    for s in E.segments():
        if s.get('lt'):
            dur = s.get('lt_dur') or min(3.2, s['t1'] - s['t0'] - 0.1); n = round(dur * FPS)
            name = f"LT_{s['lt'][0]}_{int(s['t0'] * 100):05d}"
            pos = s['lt'][2] if len(s['lt']) > 2 else 'kaique'
            p = write_layer(name, n, lower_third(s['lt'][0], s['lt'][1], dur, pos), still_at=dur * 0.5)
            layers.append(dict(file=p, t0=s['t0'] + 0.25, dur=dur, track='V4', name=name, text=f"{s['lt'][0]} — {s['lt'][1]}"))
    wm, geo = watermark_png()
    # V03: a marca-d'água não entra sobre os planos que já trazem a marca gravada (D26/D28 normalizados)
    gaps = []
    for s in E.segments():
        if s['t0'] >= E.END_CONTENT:
            break
        marc = s.get('src') in getattr(E, 'MARCADOS', ())
        if not marc:
            if gaps and abs(gaps[-1][1] - s['t0']) < 1e-6:
                gaps[-1][1] = s['t1']
            else:
                gaps.append([s['t0'], s['t1']])
    for a_, b_ in gaps:
        layers.append(dict(file=wm, t0=a_, dur=min(b_, E.END_CONTENT) - a_, track='V5', name='MARCA_DAGUA', geo=geo))
    json.dump(layers, open(os.path.join(WORK, 'layers.json'), 'w'), indent=1, ensure_ascii=False)
    print('layers ok', len(layers))


if __name__ == '__main__':
    main()
