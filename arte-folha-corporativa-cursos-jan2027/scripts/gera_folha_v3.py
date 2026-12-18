"""SIMESPI — Programação de cursos de janeiro 2027 adaptada para a Folha Corporativa (24,5 x 20 cm, 300 dpi).
V3: capa completa no topo da coluna esquerda. V2: segue o layout, as cores e o logo do carrossel "Cursos Janeiro" (14/12) — faixas azul/laranja alternadas,
fundo de fábrica em azul com "JANEIRO" vazado, capa com CURSOS/JANEIRO, painel petróleo com o site e o selo 35 anos.
Conteúdo transcrito do carrossel, reordenado cronologicamente pela data do 1º encontro."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/claude-0/s/058449942270/scratchpad"; F = f"{S}/fonts"; SRC = f"{S}/folha/src"
G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
OUT = "/home/user/MayconBarbon/arte-folha-corporativa-cursos-jan2027"
DPI = 300; MM = DPI / 25.4
W, H = round(245 * MM), round(200 * MM)
# cores amostradas das artes originais
ESCURO = (18, 48, 78)   # azul-marinho escuro da arte (amostrado do JANEIRO original)
AZUL, LARANJA, FUNDO, PETROLEO, SITE, WHITE = (1, 117, 167), (245, 110, 20), (21, 58, 94), (8, 60, 81), (70, 190, 223), (255, 255, 255)
def m(v): return int(round(v * MM))
def pt(v): return int(round(v * DPI / 72))
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", pt(s))
def pop(w, s): return ImageFont.truetype(f"{F}/pop{w}.woff", pt(s))

CURSOS = [  # (datas, horário, título) — "|" = quebra manual
    ("19, 21 e 26/01", "8h30 às 11h30|(ONLINE)", "Gestão da Jornada, Escalas|de Trabalho e Auditoria no|Registro de Ponto"),
    ("19, 21, 26,|28/01 e 02/02", "18h às 21h|(ONLINE)", "Ergonomia Cognitiva: Estratégias|para Aumentar a Produtividade,|Eficiência e Competitividade|nas Organizações"),
    ("19, 21, 26, 28/01|e 02, 04, 11 e 16/02", "18h às 21h", "Laboratório e Práticas Lean"),
    ("21, 26 e 28/01", "13h30 às 16h30", "Líder de Produção"),
    ("25, 26 e 27/01", "18h às 21h", "MOD I - Gestão de Processos|(O Fundamento)"),
    ("25, 27/01 e 01/02", "18h às 21h", "Da Meta à Rotina: Indicadores e|Governança da Execução|Industrial"),
    ("27/01/2027", "18h às 21h", "Palestra: O Fator Humano|na Indústria do Futuro"),
    ("28/01, 02/02|e 04/02", "18h às 21h", "Competências Coletivas e de|Relacionamento Saudável|(Comunicação Assertiva,|Escuta Ativa e Empática)"),
]

# ---------- fundo: foto da campanha desfocada e tingida de azul (como no card da agenda) ----------
src = Image.open(f"{SRC}/grade01.png").convert("RGB")
sc = max(W / src.width, H / src.height)
bg = src.resize((round(src.width * sc), round(src.height * sc)), Image.LANCZOS)
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(m(2.2)))
b = np.array(bg).astype(float); lum = b.mean(2, keepdims=True) / 255
tint = np.array(FUNDO)[None, None, :] * (0.55 + 0.9 * lum)
img = Image.fromarray(np.clip(tint, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(img)

# "JANEIRO" gigante vazado no rodapé, como no card original
LW = m(90)
jl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); jd = ImageDraw.Draw(jl)
jfs = 150
while ImageDraw.Draw(jl).textlength("JANEIRO", font=pop(800, jfs)) > (W - LW) - m(6): jfs -= 2
jd.text((LW + (W - LW) / 2, H - m(1)), "JANEIRO", font=pop(800, jfs), fill=(255, 255, 255, 215), anchor="ms")   # JANEIRO em branco
img.alpha_composite(jl); d = ImageDraw.Draw(img)

# ---------- coluna esquerda: capa completa do carrossel + painel de inscrição (layout do card 3) ----------
cov = src.resize((LW, round(src.height * LW / src.width)), Image.LANCZOS)   # capa inteira, sem cortes
img.paste(cov, (0, 0))
PY = cov.height - m(5)
pn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pn)
pd.rounded_rectangle([0, PY, LW, H + m(20)], radius=m(8), fill=PETROLEO + (255,))
img.alpha_composite(pn); d = ImageDraw.Draw(img)
cx = LW // 2
# elementos do painel, distribuídos por igual na altura disponível
bw, bh = m(70), m(19)
g3 = Image.open(f"{SRC}/grade03.png").convert("RGB").crop((400, 755, 720, 870))   # ícones www / celular da arte original
iw = m(34); ic = g3.resize((iw, round(g3.height * iw / g3.width)), Image.LANCZOS)
la = np.array(ic.convert("L")).astype(float); bgl = np.median(la)
al = np.clip((la - bgl - 12) / (235 - bgl - 12), 0, 1) * 255                  # só o traço branco dos ícones
ic = Image.fromarray(np.dstack([np.full_like(la, 255), np.full_like(la, 255), np.full_like(la, 255), al]).astype(np.uint8), "RGBA")
sf = mont(800, 13); sh = m(4.6)
free = (H - PY) - (bh + ic.height + sh); gp = free / 4
y = PY + gp
d.rounded_rectangle([cx - bw // 2, y, cx + bw // 2, y + bh], radius=m(2.2), fill=LARANJA)
def mixed(parts, yy, fnt_r, fnt_b):
    tw = sum(d.textlength(t, font=fnt_b if b else fnt_r) for t, b in parts); tx = cx - tw / 2
    for t, b in parts:
        f = fnt_b if b else fnt_r; d.text((tx, yy), t, font=f, fill=WHITE, anchor="lm"); tx += d.textlength(t, font=f)
fr, fb = mont(400, 13), mont(800, 13)
mixed([("FAÇA SUA ", False), ("INSCRIÇÃO", True)], y + bh * 0.31, fr, fb)
mixed([("PELO ", False), ("SITE", True)], y + bh * 0.70, fr, fb)
y += bh + gp
img.alpha_composite(ic, (cx - ic.width // 2, round(y))); d = ImageDraw.Draw(img)
y += ic.height + gp
parts = [("WWW.", WHITE), ("SIMESPI", SITE), (".COM.BR", WHITE)]
tw = sum(d.textlength(t, font=sf) for t, _ in parts); tx = cx - tw / 2
for t, c in parts:
    d.text((tx, y + sh / 2), t, font=sf, fill=c, anchor="lm"); tx += d.textlength(t, font=sf)

# ---------- coluna direita: agenda (faixas azul/laranja alternadas, como o card original) ----------
RX0, RX1 = LW + m(7), W - m(7)
CD, CH = m(41), m(31)
top, bot, gap = m(7), H - m(22), m(1.8)
rh = (bot - top - gap * (len(CURSOS) - 1)) / len(CURSOS)
def block(lines, font, x, cy, anchor_x="l", lead=1.2):
    lh = font.size * lead; y0 = cy - lh * (len(lines) - 1) / 2
    for i, ln in enumerate(lines):
        d.text((x, y0 + i * lh), ln, font=font, fill=ESCURO, anchor=anchor_x + "m")
for k, (datas, hora, curso) in enumerate(CURSOS):
    y0 = top + k * (rh + gap); y1 = y0 + rh; cy = (y0 + y1) / 2
    d.rounded_rectangle([RX0, y0, RX1, y1], radius=m(2.6), fill=AZUL if k % 2 == 0 else LARANJA)
    for xs in (RX0 + CD, RX0 + CD + CH):
        d.line([xs, y0 + m(3), xs, y1 - m(3)], fill=WHITE, width=m(0.4))
    dl = datas.split("|"); block(dl, pop(700, 12.5 if len(dl) == 1 else 11.5), RX0 + m(4), cy)
    hl = hora.split("|"); hs = 11
    while max(d.textlength(t, font=mont(600, hs)) for t in hl) > CH - m(5): hs -= 0.2
    block(hl, mont(600, hs), RX0 + CD + CH / 2, cy, "m")
    cl = curso.upper().split("|"); fsz = {1: 11, 2: 10.5, 3: 9.5, 4: 8.6}[len(cl)]
    maxw = RX1 - (RX0 + CD + CH) - m(6)
    while max(d.textlength(t, font=mont(700, fsz)) for t in cl) > maxw: fsz -= 0.2
    block(cl, mont(700, fsz), RX0 + CD + CH + m(4), cy, lead=1.18)

df = mont(600, 10.5); dt = "*Programação sujeita a alterações."; dw = d.textlength(dt, font=df)
d.rounded_rectangle([RX0, H - m(19.5), RX0 + dw + m(8), H - m(11)], radius=m(2), fill=ESCURO)
d.text((RX0 + m(4), H - m(15.25)), dt, font=df, fill=WHITE, anchor="lm")

os.makedirs(OUT, exist_ok=True)
rgb = img.convert("RGB")
base = f"{OUT}/SIMESPI_Cursos_Janeiro_2027_Folha_Corporativa_24,5x20cm"
rgb.save(base + "_RGB.png", dpi=(DPI, DPI))
rgb.save(base + ".pdf", resolution=DPI)
rgb.convert("CMYK").save(base + "_CMYK.jpg", dpi=(DPI, DPI), quality=96)
rgb.resize((W // 3, H // 3), Image.LANCZOS).save(f"{S}/folha/preview.png")
print(W, H, round(rh / MM, 1), "mm por linha")
