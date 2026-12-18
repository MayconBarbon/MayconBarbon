"""SIMESPI — Cursos de janeiro 2027 · Folha Corporativa (24,5 x 20 cm, 300 dpi).
V4: mesmo conteúdo da V3, no layout da arte de Recesso Coletivo V2 (aprovada): gradiente petróleo com luzes,
título branco forte + ciano leve com traço ciano, selo 35 anos, calendários, faixa clara com o "telhado" do logo
SIMESPI, logo SIMESPI e rodapé com ícone. Eventos em ordem cronológica pelo 1º encontro."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage
S = "/tmp/claude-0/s/058449942270/scratchpad"; F = f"{S}/fonts"
G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
OUT = "/home/user/MayconBarbon/arte-folha-corporativa-cursos-jan2027"
DPI = 300; K = DPI / 25.4                       # px por mm — todo o layout é desenhado em mm
WM, HM = 245, 200; W, H = round(WM * K), round(HM * K)
NAVY, DEEP, TEAL, CYAN, LIGHT, WHITE, INK, SOFT = (10, 52, 67), (7, 38, 50), (31, 110, 134), (56, 196, 228), (244, 246, 247), (255, 255, 255), (40, 82, 98), (170, 215, 228)
def P(*v): return tuple(int(round(x * K)) for x in v)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", int(round(s * DPI / 72)))   # s em pt

CURSOS = [  # (1º dia, título, datas, horário, online?)
    ("19", "Gestão da Jornada, Escalas de Trabalho e Auditoria no Registro de Ponto", "19, 21 e 26/01", "8h30 às 11h30", True),
    ("19", "Ergonomia Cognitiva: Estratégias para Aumentar a Produtividade, Eficiência e Competitividade nas Organizações", "19, 21, 26, 28/01 e 02/02", "18h às 21h", True),
    ("19", "Laboratório e Práticas Lean", "19, 21, 26, 28/01 e 02, 04, 11 e 16/02", "18h às 21h", False),
    ("21", "Líder de Produção", "21, 26 e 28/01", "13h30 às 16h30", False),
    ("25", "MOD I - Gestão de Processos (O Fundamento)", "25, 26 e 27/01", "18h às 21h", False),
    ("25", "Da Meta à Rotina: Indicadores e Governança da Execução Industrial", "25, 27/01 e 01/02", "18h às 21h", False),
    ("27", "Palestra: O Fator Humano na Indústria do Futuro", "27/01/2027", "18h às 21h", False),
    ("28", "Competências Coletivas e de Relacionamento Saudável (Comunicação Assertiva, Escuta Ativa e Empática)", "28/01, 02/02 e 04/02", "18h às 21h", False),
]

# ---------- fundo: gradiente diagonal marinho → petróleo (como no recesso) ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / K
t = np.clip((xx * 0.55 + (HM - yy) * 0.45) / (WM * 0.55 + HM * 0.45), 0, 1) ** 1.3
bg = np.zeros((H, W, 3), np.float32)
for i in range(3): bg[..., i] = DEEP[i] * (1 - t) + TEAL[i] * t
img = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
# luzes desfocadas (bokeh) nas cores da marca, no alto
bok = Image.new("RGBA", img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bok); rng = np.random.default_rng(7)
for _ in range(30):
    cx, cy = rng.uniform(40, 250), rng.uniform(-5, 60); r = rng.uniform(2.5, 10)
    col = (CYAN if rng.random() < .6 else (150, 225, 240)) + (int(rng.uniform(20, 55)),)
    bd.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=col)
img.alpha_composite(bok.filter(ImageFilter.GaussianBlur(0.8 * K))); d = ImageDraw.Draw(img)

# ---------- logos oficiais ----------
def logo(name, w_mm, white=False):
    lg = Image.open(f"{G}/{name}.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    if white:
        a = np.array(lg).astype(int); al = a[..., 3] > 40
        q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48
        e = np.zeros_like(al)
        for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            e |= al & np.roll(np.roll(al, dy, 0), dx, 1) & (np.abs(np.roll(np.roll(q, dy, 0), dx, 1) - q) > 60)
        o = np.zeros_like(a); o[..., :3] = 255; o[..., 3] = np.where(e, 0, a[..., 3]); lg = Image.fromarray(o.astype(np.uint8), "RGBA")
    w = round(w_mm * K); return lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
img.alpha_composite(logo("card_35", 34, True), P(14, 11)); d = ImageDraw.Draw(img)

# ---------- coluna esquerda: título no estilo do recesso ----------
LX = 14
d.rounded_rectangle([P(LX + 1, 46), P(LX + 14, 47.6)], radius=int(0.8 * K), fill=CYAN)
d.text(P(LX - 1, 50), "CURSOS", font=mont(800, 52), fill=WHITE)
d.text(P(LX - 0.5, 70), "JANEIRO", font=mont(300, 52), fill=CYAN)
d.text(P(LX, 92), "2027", font=mont(700, 22), fill=WHITE)

def rich(segs, x, y, maxw, lh):
    """texto com trechos de pesos/cores diferentes e quebra automática (x, y, maxw, lh em mm)"""
    words = []
    for t_, f, c in segs:
        glue = bool(words) and not t_.startswith((" ", "\n"))
        for i, w_ in enumerate(t_.replace("\n", " \n ").split(" ")):
            if w_ == "": continue
            words.append([w_, f, c, glue and i == 0])
    lines, cur, cw = [], [], 0
    for w_, f, c, gl in words:
        if w_ == "\n": lines.append(cur); cur, cw = [], 0; continue
        ww = d.textlength(w_, font=f); sp = 0 if (gl or not cur) else d.textlength(" ", font=f)
        if cur and not gl and cw + sp + ww > maxw * K: lines.append(cur); cur, cw = [], 0; sp = 0
        cur.append((w_, f, c, sp)); cw += sp + ww
    lines.append(cur)
    for ln in lines:
        cx = x * K
        for w_, f, c, sp in ln:
            cx += sp; d.text((cx, y * K), w_, font=f, fill=c); cx += d.textlength(w_, font=f)
        y += lh
    return y
r4, b7 = mont(400, 13.5), mont(700, 13.5)
y = rich([("O SIMESPI apresenta a programação de", r4, WHITE), (" cursos e palestra de janeiro", b7, CYAN), (".", r4, WHITE)], LX, 112, 74, 6.8)

# ---------- coluna direita: agenda com mini-calendários (linguagem dos calendários do recesso) ----------
RX0, RX1 = 96, 233
top, bot = 10, 150
rh = (bot - top) / len(CURSOS)
CW_, CH_, SH_ = 12.5, rh - 3.2, 4.6                       # mini-calendário
fn, fdt = mont(700, 9.6), mont(500, 8.6)
for k, (dia, curso, datas, hora, online) in enumerate(CURSOS):
    y0 = top + k * rh; cy = y0 + rh / 2
    cx0, cy0 = RX0, cy - CH_ / 2
    d.rounded_rectangle([P(cx0, cy0), P(cx0 + CW_, cy0 + CH_)], radius=int(1.4 * K), fill=WHITE)
    d.rounded_rectangle([P(cx0, cy0), P(cx0 + CW_, cy0 + SH_)], radius=int(1.4 * K), fill=TEAL)
    d.rectangle([P(cx0, cy0 + SH_ - 1.4), P(cx0 + CW_, cy0 + SH_)], fill=TEAL)
    for rx in (cx0 + 3.6, cx0 + CW_ - 3.6):                # argolas
        d.rounded_rectangle([P(rx - 0.5, cy0 - 1.2), P(rx + 0.5, cy0 + 1.1)], radius=int(0.5 * K), fill=LIGHT)
    d.text(P(cx0 + CW_ / 2, cy0 + SH_ / 2 + 0.1), "JAN", font=mont(700, 7.2), fill=WHITE, anchor="mm")
    d.text(P(cx0 + CW_ / 2, cy0 + SH_ + (CH_ - SH_) / 2 + 0.2), dia, font=mont(800, 17), fill=NAVY, anchor="mm")
    # título + datas/horário
    tx = cx0 + CW_ + 5; maxw = RX1 - tx
    words, lines, cur = curso.upper().split(), [], ""
    for w_ in words:
        tt = (cur + " " + w_).strip()
        if d.textlength(tt, font=fn) <= maxw * K: cur = tt
        else: lines.append(cur); cur = w_
    lines.append(cur)
    det = [(datas, mont(700, 8.6), CYAN), ("  •  " + hora, fdt, SOFT)] + ([("  •  ", fdt, SOFT), ("ONLINE", mont(700, 8.6), WHITE)] if online else [])
    lh = 4.05; blk = lh * len(lines) + 4.4
    ty = cy - blk / 2
    for ln in lines:
        d.text(P(tx, ty), ln, font=fn, fill=WHITE); ty += lh
    xx_ = tx * K; ty += 0.7
    for t_, f_, c_ in det:
        d.text((xx_, ty * K), t_, font=f_, fill=c_); xx_ += d.textlength(t_, font=f_)
    if k < len(CURSOS) - 1:
        d.line([P(tx, y0 + rh), P(RX1, y0 + rh)], fill=(255, 255, 255, 60), width=max(1, int(0.25 * K)))
# linha vertical fina ligando os calendários (linha do tempo)
img2 = Image.new("RGBA", img.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(img2)
d2.line([P(RX0 + CW_ / 2, top + rh / 2), P(RX0 + CW_ / 2, top + rh * (len(CURSOS) - 0.5))], fill=CYAN + (110,), width=int(0.5 * K))
img = Image.alpha_composite(img2, img); d = ImageDraw.Draw(img)   # atrás dos calendários

# ---------- faixa clara + "telhado" do logo SIMESPI (traço retirado do arquivo oficial do logo) ----------
lgs = Image.open(f"{G}/card_simespi.png").convert("RGBA"); lgs = lgs.crop(lgs.getbbox())
roof = np.array(lgs)[:60, :, 3].astype(np.float32) / 255
RW, RH, RX, RY = 320, 26, -46, 152                           # mm: telhado ampliado cruzando a peça
ra = Image.fromarray((roof * 255).astype(np.uint8)).resize(P(RW, RH), Image.BICUBIC)
ra = np.clip((np.array(ra, np.float32) / 255 - 0.30) / 0.32, 0, 1)
stroke = Image.new("RGBA", ra.shape[::-1], CYAN + (0,)); stroke.putalpha(Image.fromarray((ra * 255).astype(np.uint8)))
layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
layer.alpha_composite(stroke.crop((int(-RX * K), 0, min(stroke.width, int(-RX * K) + W), stroke.height)), (0, int(RY * K)))
sa = np.array(layer.split()[3]) > 70
barrier = ndimage.binary_dilation(sa, iterations=int(0.8 * K))
lab, _ = ndimage.label(~barrier); comp = lab == lab[-1, W // 2]
comp = ndimage.binary_dilation(comp, iterations=int(1.2 * K)) & (np.arange(H)[:, None] > RY * K - 4)
img.paste(Image.new("RGBA", img.size, LIGHT + (255,)), (0, 0), Image.fromarray((comp * 255).astype(np.uint8)))
img.alpha_composite(layer); d = ImageDraw.Draw(img)

# rodapé na faixa clara
fy = 184
gx, gy, gr = LX + 3.6, fy + 1.2, 3.6                           # ícone de globo (site), desenhado
d.ellipse([P(gx - gr, gy - gr), P(gx + gr, gy + gr)], outline=TEAL, width=int(0.45 * K))
d.ellipse([P(gx - gr * 0.45, gy - gr), P(gx + gr * 0.45, gy + gr)], outline=TEAL, width=int(0.4 * K))
d.line([P(gx - gr, gy), P(gx + gr, gy)], fill=TEAL, width=int(0.4 * K))
d.line([P(gx - gr * 0.85, gy - gr * 0.5), P(gx + gr * 0.85, gy - gr * 0.5)], fill=TEAL, width=int(0.35 * K))
d.line([P(gx - gr * 0.85, gy + gr * 0.5), P(gx + gr * 0.85, gy + gr * 0.5)], fill=TEAL, width=int(0.35 * K))
i4, i7 = mont(400, 11.5), mont(700, 11.5)
tx = gx + gr + 3.5
d.text(P(tx, gy), "Faça sua inscrição: ", font=i4, fill=INK, anchor="lm")
d.text((tx * K + d.textlength("Faça sua inscrição: ", font=i4), gy * K), "www.simespi.com.br", font=i7, fill=TEAL, anchor="lm")
d.text(P(LX, fy + 9.5), "*Programação sujeita a alterações.", font=mont(500, 9.5), fill=INK, anchor="lm")
sl = logo("card_simespi", 46); img.alpha_composite(sl, (int(232 * K) - sl.width, int(fy + 5.5 * 1) * 0 + int((fy + 3) * K) - sl.height // 2))
d = ImageDraw.Draw(img)

os.makedirs(OUT, exist_ok=True)
rgb = img.convert("RGB")
base = f"{OUT}/SIMESPI_Cursos_Janeiro_2027_Folha_Corporativa_24,5x20cm"
rgb.save(base + "_RGB.png", dpi=(DPI, DPI))
rgb.save(base + ".pdf", resolution=DPI)
rgb.convert("CMYK").save(base + "_CMYK.jpg", dpi=(DPI, DPI), quality=96)
rgb.resize((W // 3, H // 3), Image.LANCZOS).save(f"{S}/folha/preview.png")
print(W, H, round(rh, 1), "mm por linha")
