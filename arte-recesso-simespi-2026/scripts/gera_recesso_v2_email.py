"""SIMESPI — Recesso Coletivo 2026 V2, versão para E-MAIL: a peça aprovada (V2) + faixa final com o contato de urgência.
A arte V2 não é alterada: ela é colada inteira no topo e a faixa clara continua abaixo dela."""
import sys
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/058449942270/scratchpad"; F = f"{S}/fonts"
BASE = "/home/user/MayconBarbon/arte-recesso-simespi-2026/SIMESPI_RECESSO_COLETIVO_2026_V2.png"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/MayconBarbon/arte-recesso-simespi-2026/SIMESPI_RECESSO_COLETIVO_2026_V2_EMAIL.png"
K = 2; EXTRA = 142
LIGHT, TEAL, INK, CYAN, LINE = (244, 246, 247), (31, 110, 134), (40, 82, 98), (56, 196, 228), (214, 226, 231)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", int(s * K))
base = Image.open(BASE).convert("RGB"); W, H = base.size
img = Image.new("RGB", (W * K, (H + EXTRA) * K), LIGHT)
img.paste(base.resize((W * K, H * K), Image.LANCZOS), (0, 0))
d = ImageDraw.Draw(img)
y0 = H + 6
d.line([(80 * K, y0 * K), ((W - 80) * K, y0 * K)], fill=LINE, width=2 * K)           # divisória discreta
# ícone de envelope (desenhado)
ex, ey, ew, eh = 80, y0 + 38, 44, 31
vy = ey + 16                                                                       # envelope centrado nas 2 linhas
d.rounded_rectangle([ex * K, vy * K, (ex + ew) * K, (vy + eh) * K], radius=5 * K, outline=TEAL, width=3 * K)
d.line([(ex + 3) * K, (vy + 4) * K, (ex + ew / 2) * K, (vy + eh * 0.58) * K, (ex + ew - 3) * K, (vy + 4) * K], fill=TEAL, width=3 * K, joint="curve")
r4, b7 = mont(400, 26), mont(700, 26)
tx = ex + ew + 20
t1 = "Em caso de urgência, entre em contato pelo e-mail "
d.text((tx * K, (ey - 4) * K), t1, font=r4, fill=INK)
w1 = d.textlength(t1, font=r4) / K
mail = "gerencia@simespi.com.br"
if tx + w1 + d.textlength(mail, font=b7) / K > W - 80:                               # quebra se não couber
    d.text((tx * K, (ey + 30) * K), mail, font=b7, fill=TEAL)
else:
    d.text(((tx + w1) * K, (ey - 4) * K), mail, font=b7, fill=TEAL)
img.resize((W, H + EXTRA), Image.LANCZOS).save(OUT, optimize=True); print("ok", OUT, (W, H + EXTRA))
