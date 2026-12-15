"""SIMESPI — Recesso Coletivo 2026 V2 (1080x1350), no padrão do comunicado de feriado aprovado."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/claude-0/s/058449942270/scratchpad"; R = f"{S}/recesso"; F = f"{S}/fonts"
G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
W, H, K = 1080, 1350, 2                      # super-amostragem 2x
TEAL, NAVY, PILL = (39, 110, 132), (13, 52, 69), (61, 147, 174)
BOXT, BOXB, CYAN, WHITE = (84, 133, 150), (46, 110, 133), (110, 205, 230), (255, 255, 255)
def mont(w, s):
    f = ImageFont.truetype(f"{F}/mont{w}.woff", s * K)
    return f
def P(*v): return tuple(int(x * K) for x in v)

img = Image.new("RGBA", P(W, H), TEAL + (255,)); d = ImageDraw.Draw(img)

# ---- padrão geométrico (cubos isométricos em linha fina), como nas artes aprovadas ----
def cubes(layer, ox, oy, cols, rows, s, col):
    dd = ImageDraw.Draw(layer); h = s * 0.866
    for r in range(rows):
        for c in range(cols):
            cx = ox + c * 2 * h + (h if r % 2 else 0); cy = oy + r * 1.5 * s
            pts = [(cx, cy - s), (cx + h, cy - s / 2), (cx + h, cy + s / 2), (cx, cy + s), (cx - h, cy + s / 2), (cx - h, cy - s / 2)]
            dd.line([P(*p) for p in pts + [pts[0]]], fill=col, width=2 * K)
            dd.line([P(cx, cy), P(cx, cy + s)], fill=col, width=2 * K)
            dd.line([P(cx, cy), P(cx - h, cy - s / 2)], fill=col, width=2 * K)
            dd.line([P(cx, cy), P(cx + h, cy - s / 2)], fill=col, width=2 * K)
            for p in (pts[1], pts[4]): dd.ellipse([P(p[0] - 4, p[1] - 4), P(p[0] + 4, p[1] + 4)], fill=col)
def masked_pattern(ox, oy, cols, rows, s, col, cx, cy, rad):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); cubes(lay, ox, oy, cols, rows, s, col)
    yy, xx = np.mgrid[0:img.size[1], 0:img.size[0]] / K
    fade = np.clip(1 - np.hypot(xx - cx, yy - cy) / rad, 0, 1) ** 0.8
    a = np.array(lay.split()[3], float) * fade; lay.putalpha(Image.fromarray(a.astype(np.uint8))); return lay
img.alpha_composite(masked_pattern(760, -40, 5, 6, 62, (98, 178, 200, 150), 1080, 60, 470))

# ---- base azul-marinho com cantos arredondados (como no comunicado de feriado) ----
NY = 812
d.rounded_rectangle([P(0, NY), P(W, H + 200)], radius=150 * K, fill=NAVY)
img.alpha_composite(masked_pattern(-60, 1010, 5, 6, 62, (60, 120, 140, 150), 0, 1350, 430))
d = ImageDraw.Draw(img)

# ---- logo SIMESPI 35 anos em versão branca (arquivo oficial; vazios entre as formas preservados) ----
lg = Image.open(f"{G}/card_35.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
a = np.array(lg).astype(int); al = a[..., 3] > 40
q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48          # regiões de cor
edge = np.zeros_like(al)
for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
    sh = np.roll(np.roll(q, dy, 0), dx, 1); sa = np.roll(np.roll(al, dy, 0), dx, 1)
    edge |= al & sa & (np.abs(sh - q) > 60)
out = np.zeros_like(a); out[..., :3] = 255; out[..., 3] = np.where(edge, 0, a[..., 3])
lgw = Image.fromarray(out.astype(np.uint8), "RGBA")
LW = 200; lgw = lgw.resize((LW * K, int(lgw.height * LW / lgw.width) * K), Image.LANCZOS)
img.alpha_composite(lgw, (int((W - LW) / 2 * K), 52 * K))

# ---- texto com destaques ----
def draw_lines(lines, cy, lh, anchor_center=True):
    y = cy
    for segs in lines:
        tw = sum(d.textlength(t, font=f) for t, f, c in segs); x = (W * K - tw) / 2
        for t, f, c in segs:
            d.text((x, y * K), t, font=f, fill=c); x += d.textlength(t, font=f)
        y += lh
    return y

# título
ft = mont(800, 70); t = "RECESSO COLETIVO"; tw = d.textlength(t, font=ft)
d.text(((W * K - tw) / 2, 228 * K), t, font=ft, fill=WHITE)

# foto (fachada do SIMESPI, do comunicado aprovado) + caixa branca
ref = Image.open(f"{R}/ref/41.jpg").convert("RGB")
X0, X1, Y0, YB, Y1 = 100, 980, 330, 690, 862
ph = ref.crop((100, 262, 980, 262 + (YB - Y0))).resize(P(X1 - X0, YB - Y0), Image.LANCZOS)
m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ph.size[0] - 1, ph.size[1] + 40 * K], radius=18 * K, fill=255)
img.paste(ph, P(X0, Y0), m)
d.rounded_rectangle([P(X0, YB), P(X1, Y1)], radius=10 * K, fill=WHITE)
d.rectangle([P(X0, YB), P(X1, YB + 14)], fill=WHITE)
r5, b7 = mont(500, 30), mont(700, 30)
draw_lines([[("O ", r5, BOXT), ("SIMESPI", b7, BOXB), (" informa que estará em recesso", r5, BOXT)],
            [("no período de ", r5, BOXT), ("21 de dezembro de 2026", b7, BOXB)],
            [("a 3 de janeiro de 2027", b7, BOXB), (".", r5, BOXT)]], 718, 43)

# retorno + pílula com a data
w4, w7 = mont(400, 33), mont(700, 33)
y = draw_lines([[("Retomaremos", w7, WHITE), (" nossas atividades e o atendimento", w4, WHITE)],
                [("às empresas associadas no dia", w4, WHITE)]], 908, 46)
pf = mont(800, 36); pt = "4 DE JANEIRO DE 2027"; ps = " (SEGUNDA-FEIRA)."
pf2 = mont(600, 26)
pw = d.textlength(pt, font=pf) + d.textlength(ps, font=pf2) + 70 * K; px = (W * K - pw) / 2; py = (y + 14) * K
d.rounded_rectangle([px, py, px + pw, py + 76 * K], radius=14 * K, fill=PILL)
xx = px + 35 * K; d.text((xx, py + 17 * K), pt, font=pf, fill=NAVY); xx += d.textlength(pt, font=pf)
d.text((xx, py + 27 * K), ps, font=pf2, fill=NAVY)

# agradecimento
g4, g7 = mont(400, 31), mont(700, 31)
y2 = draw_lines([[("Agradecemos a parceria ao longo deste ano e", g4, (205, 228, 236))],
                 [("desejamos a todos ", g7, CYAN), ("boas festas e um 2027", g7, CYAN)],
                 [("de novas conquistas!", g7, CYAN)]], py / K + 76 + 50, 44)

# detalhe comemorativo discreto: dois brilhos finos de 4 pontas
def spark(cx, cy, r, col):
    pts = [(cx, cy - r), (cx + r * .16, cy - r * .16), (cx + r, cy), (cx + r * .16, cy + r * .16), (cx, cy + r), (cx - r * .16, cy + r * .16), (cx - r, cy), (cx - r * .16, cy - r * .16)]
    d.polygon([P(*p) for p in pts], fill=col)
spark(978, 1262, 20, (110, 205, 230, 230)); spark(1012, 1226, 10, (110, 205, 230, 180)); spark(96, 1150, 12, (110, 205, 230, 150))

out = img.convert("RGB").resize((W, H), Image.LANCZOS)
out.save(sys.argv[1] if len(sys.argv) > 1 else f"{R}/SIMESPI_RECESSO_COLETIVO_2026_V2.png", optimize=True)
print("ok", y, py / K, y2)
