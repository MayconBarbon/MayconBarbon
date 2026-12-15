"""SIMESPI — Recesso Coletivo 2026 V2 (nova composição): linha do tempo em calendários + traço em zigue-zague da marca."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/claude-0/s/058449942270/scratchpad"; R = f"{S}/recesso"; F = f"{S}/fonts"
G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
W, H, K = 1080, 1350, 2
NAVY, DEEP, TEAL, CYAN, LIGHT, WHITE = (10, 52, 67), (7, 38, 50), (31, 110, 134), (56, 196, 228), (244, 246, 247), (255, 255, 255)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", int(s * K))
def P(*v): return tuple(int(round(x * K)) for x in v)

# ---------- fundo: gradiente diagonal marinho → petróleo ----------
yy, xx = np.mgrid[0:H * K, 0:W * K].astype(np.float32) / K
t = np.clip((xx * 0.55 + (H - yy) * 0.45) / (W * 0.55 + H * 0.45), 0, 1) ** 1.3
bg = np.zeros((H * K, W * K, 3), np.float32)
for i in range(3): bg[..., i] = DEEP[i] * (1 - t) + TEAL[i] * t
img = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")

# ---------- luzes de fim de ano (bokeh desenhado, nas cores da marca) ----------
bok = Image.new("RGBA", img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bok)
rng = np.random.default_rng(7)
for _ in range(26):
    cx, cy = rng.uniform(640, 1100), rng.uniform(-20, 470); r = rng.uniform(10, 46)
    col = (CYAN if rng.random() < .6 else (150, 225, 240)) + (int(rng.uniform(26, 70)),)
    bd.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=col)
bok = bok.filter(ImageFilter.GaussianBlur(3 * K)); img.alpha_composite(bok)
d = ImageDraw.Draw(img)

# ---------- logos oficiais ----------
def logo(name, w, white=False):
    lg = Image.open(f"{G}/{name}.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    if white:
        a = np.array(lg).astype(int); al = a[..., 3] > 40
        q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48
        e = np.zeros_like(al)
        for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            e |= al & np.roll(np.roll(al, dy, 0), dx, 1) & (np.abs(np.roll(np.roll(q, dy, 0), dx, 1) - q) > 60)
        o = np.zeros_like(a); o[..., :3] = 255; o[..., 3] = np.where(e, 0, a[..., 3]); lg = Image.fromarray(o.astype(np.uint8), "RGBA")
    return lg.resize((int(w * K), int(lg.height * w / lg.width * K)), Image.LANCZOS)
img.alpha_composite(logo("card_35", 158, True), P(80, 58))

# ---------- texto rico com quebra automática ----------
def rich(segs, x, y, maxw, lh, align="left"):
    words = []
    for t_, f, c in segs:
        glue = bool(words) and not t_.startswith((" ", "\n"))
        for i, w_ in enumerate(t_.replace("\n", " \n ").split(" ")):
            if w_ == "": continue
            words.append([w_, f, c, glue and i == 0]); 
    lines, cur, cw = [], [], 0
    for w_, f, c, gl in words:
        if w_ == "\n": lines.append(cur); cur, cw = [], 0; continue
        ww = d.textlength(w_, font=f); sp = 0 if (gl or not cur) else d.textlength(" ", font=f)
        if cur and not gl and cw + sp + ww > maxw * K: lines.append(cur); cur, cw = [], 0; sp = 0
        cur.append((w_, f, c, sp)); cw += sp + ww
    lines.append(cur)
    for ln in lines:
        lw = sum(d.textlength(w_, font=f) + sp for w_, f, c, sp in ln)
        cx = x * K if align == "left" else (x * K + (maxw * K - lw) / 2)
        for w_, f, c, sp in ln:
            cx += sp; d.text((cx, y * K), w_, font=f, fill=c); cx += d.textlength(w_, font=f)
        y += lh
    return y

# ---------- título: peso forte branco + peso leve ciano (linguagem das peças aprovadas) ----------
d.rounded_rectangle([P(82, 204), P(150, 212)], radius=4 * K, fill=CYAN)
d.text(P(76, 220), "RECESSO", font=mont(800, 120), fill=WHITE)
d.text(P(74, 336), "COLETIVO", font=mont(300, 120), fill=CYAN)

# ---------- linha do tempo em calendários ----------
TY = 532; CW, CH, SH = 214, 196, 58
def cal(x, day, month, hi=False, label=None):
    body = CYAN if hi else WHITE; strip = NAVY if hi else TEAL; num = NAVY
    if hi:  # brilho suave atrás do destaque
        gl = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle([P(x - 8, TY - 8), P(x + CW + 8, TY + CH + 8)], radius=26 * K, fill=CYAN + (90,))
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14 * K)))
    dd = ImageDraw.Draw(img)
    dd.rounded_rectangle([P(x, TY), P(x + CW, TY + CH)], radius=18 * K, fill=body)
    dd.rounded_rectangle([P(x, TY), P(x + CW, TY + SH)], radius=18 * K, fill=strip)
    dd.rectangle([P(x, TY + SH - 18), P(x + CW, TY + SH)], fill=strip)
    for rx in (x + 58, x + CW - 58):   # argolas do calendário
        dd.rounded_rectangle([P(rx - 6, TY - 16), P(rx + 6, TY + 14)], radius=6 * K, fill=LIGHT if not hi else WHITE)
    fm = mont(700, 25); tw = dd.textlength(month, font=fm); dd.text(((x + CW / 2) * K - tw / 2, (TY + 17) * K), month, font=fm, fill=WHITE)
    fd = mont(800, 92); tw = dd.textlength(day, font=fd); dd.text(((x + CW / 2) * K - tw / 2, (TY + SH + 14) * K), day, font=fd, fill=num)
    if label:
        fl = mont(700, 20); tw = dd.textlength(label, font=fl)
        dd.text(((x + CW / 2) * K - tw / 2, (TY - 50) * K), label, font=fl, fill=CYAN if hi else (170, 215, 228))
x1, x2, x3 = 80, 404, 786
cal(x1, "21", "DEZ 2026", label="INÍCIO DO RECESSO"); cal(x2, "03", "JAN 2027", label="FIM DO RECESSO"); cal(x3, "04", "JAN 2027", hi=True, label="RETORNO")
d = ImageDraw.Draw(img); my = TY + CH / 2
for xs in np.arange(x1 + CW + 14, x2 - 14, 16): d.line([P(xs, my), P(xs + 8, my)], fill=(150, 210, 228), width=3 * K)
pc = (x1 + CW + x2) / 2; d.ellipse([P(pc - 27, my - 27), P(pc + 27, my + 27)], fill=NAVY, outline=CYAN, width=3 * K)
for bx in (pc - 8, pc + 4): d.rounded_rectangle([P(bx, my - 11), P(bx + 5, my + 11)], radius=2 * K, fill=CYAN)   # ícone de pausa
ax0, ax1 = x2 + CW + 18, x3 - 22
d.line([P(ax0, my), P(ax1 - 6, my)], fill=CYAN, width=5 * K)
d.polygon([P(ax1, my), P(ax1 - 20, my - 13), P(ax1 - 20, my + 13)], fill=CYAN)

# ---------- textos oficiais ----------
r4, b7 = mont(400, 31), mont(700, 31)
y = rich([("O SIMESPI informa que estará em recesso no período de", r4, WHITE),
          ("\n21 de dezembro de 2026 a 3 de janeiro de 2027", b7, WHITE), (".", r4, WHITE)], 80, 768, 920, 44)
y = rich([("Retomaremos nossas atividades e o atendimento\nàs empresas associadas no dia", r4, (205, 230, 238)),
          ("\n4 de janeiro de 2027 (segunda-feira).", b7, CYAN)], 80, y + 18, 920, 44)

# ---------- faixa clara + "telhado" do logo SIMESPI (traço retirado do arquivo oficial do logo) ----------
lgs = Image.open(f"{G}/card_simespi.png").convert("RGBA"); lgs = lgs.crop(lgs.getbbox())
roof = np.array(lgs)[:60, :, 3].astype(np.float32) / 255          # só o telhado (acima das letras)
RW, RH, RX, RY = 1400, 136, -236, 1018                              # telhado ampliado, cruzando a peça
ra = Image.fromarray((roof * 255).astype(np.uint8)).resize((RW * K, RH * K), Image.BICUBIC)
ra = np.clip((np.array(ra, np.float32) / 255 - 0.30) / 0.32, 0, 1)  # bordas nítidas na ampliação
stroke = Image.new("RGBA", (RW * K, RH * K), CYAN + (0,)); stroke.putalpha(Image.fromarray((ra * 255).astype(np.uint8)))
layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
layer.alpha_composite(stroke.crop((-RX * K, 0, min(RW * K, -RX * K + W * K), RH * K)), (0, RY * K))
from scipy import ndimage
sa = np.array(layer.split()[3]) > 70
barrier = ndimage.binary_dilation(sa, iterations=4 * K)                      # fecha falhas do pincel seco
lab, _ = ndimage.label(~barrier); comp = lab == lab[-1, W * K // 2]          # região abaixo do telhado
comp = ndimage.binary_dilation(comp, iterations=6 * K) & (np.arange(H * K)[:, None] > RY * K - 4)
white = Image.new("RGBA", img.size, LIGHT + (255,)); img.paste(white, (0, 0), Image.fromarray((comp * 255).astype(np.uint8)))
img.alpha_composite(layer); d = ImageDraw.Draw(img)

g4, g7 = mont(400, 27), mont(700, 27)
rich([("Agradecemos a parceria ao longo deste ano e desejamos a todos", g4, (40, 82, 98)),
      (" boas festas e um 2027 de novas conquistas!", g7, TEAL)], 80, 1180, 600, 39)
img.alpha_composite(logo("card_simespi", 230), P(770, 1172))

# detalhe de boas festas: estrela fina de 4 pontas, discreta
def spark(cx, cy, r, col):
    pts = [(cx, cy - r), (cx + r * .15, cy - r * .15), (cx + r, cy), (cx + r * .15, cy + r * .15), (cx, cy + r), (cx - r * .15, cy + r * .15), (cx - r, cy), (cx - r * .15, cy - r * .15)]
    ImageDraw.Draw(img).polygon([P(*p) for p in pts], fill=col)
spark(800, 236, 24, WHITE + (235,)); spark(838, 200, 10, CYAN + (220,)); spark(770, 276, 7, WHITE + (170,))

out = img.convert("RGB").resize((W, H), Image.LANCZOS)
out.save(sys.argv[1] if len(sys.argv) > 1 else f"{R}/SIMESPI_RECESSO_COLETIVO_2026_V2.png", optimize=True); print("ok", y)
