"""SIMESPI — Programação de cursos de janeiro 2027 adaptada para a Folha Corporativa (24,5 x 20 cm, 300 dpi).
Conteúdo transcrito do carrossel "Cursos Janeiro" (14/12), reordenado cronologicamente pela data do 1º encontro."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/058449942270/scratchpad"; F = f"{S}/fonts"; SRC = f"{S}/folha/src"
G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
OUT = "/home/user/MayconBarbon/arte-folha-corporativa-cursos-jan2027"
DPI = 300; MM = DPI / 25.4
W, H = round(245 * MM), round(200 * MM)
NAVY, DEEP, TEAL, CYAN, LIGHT, WHITE, INK = (10, 52, 67), (7, 38, 50), (31, 110, 134), (56, 196, 228), (244, 246, 247), (255, 255, 255), (40, 82, 98)
def m(v): return int(round(v * MM))
def pt(v): return int(round(v * DPI / 72))
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", pt(s))

CURSOS = [  # (datas, horário, título, observação)
    ("19, 21 e 26/01", "8h30 às 11h30", "Gestão da Jornada, Escalas de Trabalho e Auditoria no Registro de Ponto", "ONLINE"),
    ("19, 21, 26,|28/01 e 02/02", "18h às 21h", "Ergonomia Cognitiva: Estratégias para Aumentar a Produtividade, Eficiência e Competitividade nas Organizações", "ONLINE"),
    ("19, 21, 26, 28/01|e 02, 04, 11 e 16/02", "18h às 21h", "Laboratório e Práticas Lean", ""),
    ("21, 26 e 28/01", "13h30 às 16h30", "Líder de Produção", ""),
    ("25, 26 e 27/01", "18h às 21h", "MOD I – Gestão de Processos|(O Fundamento)", ""),
    ("25, 27/01|e 01/02", "18h às 21h", "Da Meta à Rotina: Indicadores e Governança da Execução Industrial", ""),
    ("27/01", "18h às 21h", "Palestra: O Fator Humano na Indústria do Futuro", ""),
    ("28/01, 02/02|e 04/02", "18h às 21h", "Competências Coletivas e de Relacionamento Saudável (Comunicação Assertiva, Escuta Ativa e Empática)", ""),
]

img = Image.new("RGBA", (W, H), WHITE + (255,)); d = ImageDraw.Draw(img)

# ---------- coluna esquerda: foto da campanha + título ----------
LW = m(84)
yy = np.linspace(0, 1, H)[:, None]; col = np.zeros((H, LW, 3))
for i in range(3): col[..., i] = NAVY[i] * (1 - yy) + DEEP[i] * yy
img.paste(Image.fromarray(col.astype(np.uint8)), (0, 0))
ph = Image.open(f"{SRC}/grade01.png").convert("RGB").crop((0, 40, 1122, 556))      # trecho da foto acima do título original
ph = ph.resize((LW, round(ph.height * LW / ph.width)), Image.LANCZOS)
pa = np.array(ph).astype(float); n = pa.shape[0]
fade = np.clip((np.arange(n) / n - 0.62) / 0.38, 0, 1)[:, None, None] ** 1.1
pa = np.clip(pa * 1.35 + 8, 0, 255) * (1 - fade) + np.array(NAVY)[None, None, :] * fade
img.paste(Image.fromarray(pa.astype(np.uint8)), (0, 0))
d = ImageDraw.Draw(img)

x0 = m(9); y = ph.height - m(6)
d.text((x0, y), "CURSOS", font=mont(800, 40), fill=WHITE, anchor="ls")
y += m(14); d.text((x0, y), "JANEIRO 2027", font=mont(300, 26), fill=WHITE, anchor="ls")
y += m(6); d.rectangle([x0, y, x0 + m(22), y + m(1.1)], fill=CYAN)
y += m(9)
for ln in ("Capacitação para a indústria:", "cursos presenciais e online", "e palestra."):
    d.text((x0, y), ln, font=mont(400, 10.5), fill=(214, 232, 238), anchor="ls"); y += m(5.2)

def logo(name, w):
    lg = Image.open(f"{G}/{name}.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    a = np.array(lg).astype(int); al = a[..., 3] > 40
    q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48
    e = np.zeros_like(al)
    for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        e |= al & np.roll(np.roll(al, dy, 0), dx, 1) & (np.abs(np.roll(np.roll(q, dy, 0), dx, 1) - q) > 60)
    o = np.zeros_like(a); o[..., :3] = 255; o[..., 3] = np.where(e, 0, a[..., 3])
    lg = Image.fromarray(o.astype(np.uint8), "RGBA")
    return lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
lg = logo("card_35", m(40)); img.alpha_composite(lg, (x0, H - m(31) - lg.height))
d = ImageDraw.Draw(img)
d.text((x0, H - m(17)), "INSCRIÇÕES", font=mont(600, 9), fill=CYAN, anchor="ls")
d.text((x0, H - m(10)), "www.simespi.com.br", font=mont(700, 15), fill=WHITE, anchor="ls")

# ---------- coluna direita: agenda em ordem cronológica ----------
RX0, RX1 = LW + m(7), W - m(7)
CD, CH = m(43), m(32)                      # largura das colunas Data e Horário
ty = m(9)
hf = mont(700, 8.5)
d.text((RX0 + m(4), ty), "DATAS", font=hf, fill=TEAL, anchor="ls")
d.text((RX0 + CD + m(4), ty), "HORÁRIO", font=hf, fill=TEAL, anchor="ls")
d.text((RX0 + CD + CH + m(4), ty), "CURSO", font=hf, fill=TEAL, anchor="ls")
top, bot, gap = m(12), H - m(17), m(1.6)
rh = (bot - top - gap * (len(CURSOS) - 1)) / len(CURSOS)

def wrap(text, font, maxw):
    if "|" in text: return [t.strip() for t in text.split("|")]
    out, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w_
    return out + [cur]
def block(lines, font, cx, cy, fill, anchor_x="l", lead=1.22):
    lh = font.size * lead; y0 = cy - lh * (len(lines) - 1) / 2
    for i, ln in enumerate(lines):
        d.text((cx, y0 + i * lh), ln, font=font, fill=fill, anchor=anchor_x + "m")

for k, (datas, hora, curso, obs) in enumerate(CURSOS):
    y0 = top + k * (rh + gap); y1 = y0 + rh; cy = (y0 + y1) / 2
    d.rounded_rectangle([RX0, y0, RX1, y1], radius=m(2.2), fill=NAVY if k % 2 == 0 else TEAL)
    for xs in (RX0 + CD, RX0 + CD + CH):
        d.line([xs, y0 + m(3.2), xs, y1 - m(3.2)], fill=(255, 255, 255, 150), width=m(0.35))
    fd = mont(700, 11)
    block(wrap(datas, fd, CD - m(7)), fd, RX0 + m(4), cy, WHITE)
    fh = mont(500, 10.5)
    if obs:
        block([hora, f"({obs.lower()})"], fh, RX0 + CD + CH / 2, cy, WHITE, "m")
    else:
        block([hora], fh, RX0 + CD + CH / 2, cy, WHITE, "m")
    fc = mont(600, 10 if len(curso) < 75 else (9 if len(curso) < 100 else 8.6))
    block(wrap(curso.upper().replace("|", "|") , fc, RX1 - (RX0 + CD + CH) - m(8)), fc, RX0 + CD + CH + m(4), cy, WHITE, lead=1.2)

# rodapé
d.text((RX0, H - m(8.5)), "*Programação sujeita a alterações.", font=mont(500, 9.5), fill=INK, anchor="ls")
d.text((RX1, H - m(8.5)), "SIMESPI · Piracicaba/SP", font=mont(600, 9.5), fill=TEAL, anchor="rs")
d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=m(0.5))  # fio de contorno para separar do conteúdo do jornal

import os; os.makedirs(OUT, exist_ok=True)
rgb = img.convert("RGB")
base = f"{OUT}/SIMESPI_Cursos_Janeiro_2027_Folha_Corporativa_24,5x20cm"
rgb.save(base + "_RGB.png", dpi=(DPI, DPI))
rgb.save(base + ".pdf", resolution=DPI)
rgb.convert("CMYK").save(base + "_CMYK.jpg", dpi=(DPI, DPI), quality=96)
rgb.resize((W // 3, H // 3), Image.LANCZOS).save(f"{S}/folha/preview.png")
print(W, H, round(rh / MM, 1), "mm por linha")
