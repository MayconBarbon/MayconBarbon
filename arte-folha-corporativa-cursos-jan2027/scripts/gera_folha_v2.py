"""SIMESPI — Programação de cursos de janeiro 2027 adaptada para a Folha Corporativa (24,5 x 20 cm, 300 dpi).
V2: segue o layout, as cores e o logo do carrossel "Cursos Janeiro" (14/12) — faixas azul/laranja alternadas,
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
LW = m(86)
jl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); jd = ImageDraw.Draw(jl)
jfs = 150
while ImageDraw.Draw(jl).textlength("JANEIRO", font=pop(800, jfs)) > (W - LW) - m(6): jfs -= 2
jd.text((LW + (W - LW) / 2, H - m(1)), "JANEIRO", font=pop(800, jfs), fill=(110, 140, 170, 95), anchor="ms")
img.alpha_composite(jl); d = ImageDraw.Draw(img)

# ---------- coluna esquerda: foto da capa + painel petróleo (layout da capa e do card de inscrição) ----------
cap = src.crop((250, 40, 870, 556))                       # trecho da foto da capa acima do título original
cap = cap.resize((LW, round(cap.height * LW / cap.width)), Image.LANCZOS)
img.paste(cap, (0, 0))
PY = cap.height - m(3)
pn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pn)
pd.rounded_rectangle([0, PY, LW, H + m(20)], radius=m(9), fill=PETROLEO + (255,))
pd.rectangle([0, PY + m(9), m(9), H], fill=PETROLEO + (255,))
img.alpha_composite(pn); d = ImageDraw.Draw(img)
d.arc([LW - m(30), -m(30), LW + m(14), m(30)], 90, 180, fill=WHITE, width=m(0.45))  # arco branco das artes originais

cx = LW // 2
y = PY + m(21)
d.text((cx, y), "CURSOS", font=mont(800, 46), fill=WHITE, anchor="ms")
y += m(14.5); d.text((cx, y), "JANEIRO", font=mont(300, 32), fill=WHITE, anchor="ms")
y += m(8); bw, bh = m(66), m(11)                          # botão laranja no estilo "CONFIRA A AGENDA!"
d.rounded_rectangle([cx - bw // 2, y, cx + bw // 2, y + bh], radius=bh // 2, fill=LARANJA)
bf1, bf2 = mont(400, 11), mont(700, 11); t1, t2 = "FAÇA SUA ", "INSCRIÇÃO"
tw = d.textlength(t1, font=bf1) + d.textlength(t2, font=bf2); tx = cx - tw / 2
d.text((tx, y + bh / 2), t1, font=bf1, fill=WHITE, anchor="lm"); d.text((tx + d.textlength(t1, font=bf1), y + bh / 2), t2, font=bf2, fill=WHITE, anchor="lm")
y += bh + m(12); sf = mont(800, 13.5)
parts = [("WWW.", WHITE), ("SIMESPI", SITE), (".COM.BR", WHITE)]
tw = sum(d.textlength(t, font=sf) for t, _ in parts); tx = cx - tw / 2
for t, c in parts:
    d.text((tx, y), t, font=sf, fill=c, anchor="ls"); tx += d.textlength(t, font=sf)

def logo(name, w):  # logo oficial SIMESPI 35 anos em branco (vazios entre as formas preservados)
    lg = Image.open(f"{G}/{name}.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    a = np.array(lg).astype(int); al = a[..., 3] > 40
    q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48
    e = np.zeros_like(al)
    for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        e |= al & np.roll(np.roll(al, dy, 0), dx, 1) & (np.abs(np.roll(np.roll(q, dy, 0), dx, 1) - q) > 60)
    o = np.zeros_like(a); o[..., :3] = 255; o[..., 3] = np.where(e, 0, a[..., 3])
    lg = Image.fromarray(o.astype(np.uint8), "RGBA")
    return lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
lg = logo("card_35", m(46)); ly = round(y + (H - y - lg.height) / 2 - m(1)); img.alpha_composite(lg, (cx - lg.width // 2 + m(2), ly))
d = ImageDraw.Draw(img)

# ---------- coluna direita: agenda (faixas azul/laranja alternadas, como o card original) ----------
RX0, RX1 = LW + m(7), W - m(7)
CD, CH = m(41), m(31)
top, bot, gap = m(7), H - m(22), m(1.8)
rh = (bot - top - gap * (len(CURSOS) - 1)) / len(CURSOS)
def block(lines, font, x, cy, anchor_x="l", lead=1.2):
    lh = font.size * lead; y0 = cy - lh * (len(lines) - 1) / 2
    for i, ln in enumerate(lines):
        d.text((x, y0 + i * lh), ln, font=font, fill=WHITE, anchor=anchor_x + "m")
for k, (datas, hora, curso) in enumerate(CURSOS):
    y0 = top + k * (rh + gap); y1 = y0 + rh; cy = (y0 + y1) / 2
    d.rounded_rectangle([RX0, y0, RX1, y1], radius=m(2.6), fill=AZUL if k % 2 == 0 else LARANJA)
    for xs in (RX0 + CD, RX0 + CD + CH):
        d.line([xs, y0 + m(3), xs, y1 - m(3)], fill=WHITE, width=m(0.4))
    dl = datas.split("|"); block(dl, pop(700, 12.5 if len(dl) == 1 else 11.5), RX0 + m(4), cy)
    hl = hora.split("|"); block(hl, mont(400, 11), RX0 + CD + CH / 2, cy, "m")
    cl = curso.upper().split("|"); fsz = {1: 11, 2: 10.5, 3: 9.5, 4: 8.6}[len(cl)]
    block(cl, mont(500, fsz), RX0 + CD + CH + m(4), cy, lead=1.18)

d.text((RX0 + m(1), H - m(14)), "*Programação sujeita a alterações.", font=mont(600, 10.5), fill=WHITE, anchor="ls")

os.makedirs(OUT, exist_ok=True)
rgb = img.convert("RGB")
base = f"{OUT}/SIMESPI_Cursos_Janeiro_2027_Folha_Corporativa_24,5x20cm"
rgb.save(base + "_RGB.png", dpi=(DPI, DPI))
rgb.save(base + ".pdf", resolution=DPI)
rgb.convert("CMYK").save(base + "_CMYK.jpg", dpi=(DPI, DPI), quality=96)
rgb.resize((W // 3, H // 3), Image.LANCZOS).save(f"{S}/folha/preview.png")
print(W, H, round(rh / MM, 1), "mm por linha")
