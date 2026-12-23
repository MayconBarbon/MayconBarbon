"""SIMESPI — Card "Reforma Tributária: cobrança adiada para 1º de março de 2027" (1080x1350, feed).
Padrão do feed SIMESPI: fundo marinho/petróleo com padrão de cubos em linha, selo 35 anos branco, tarja azul,
título branco extra-negrito, destaque ciano, base ciano clara com chamada. Texto exatamente como a copy enviada.
Uso: python3 gera_card.py <saida_sem_extensao>"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]
F = "/tmp/claude-0/s/058449942270/scratchpad/fonts"; G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
W, H = 1080, 1350
NAVY = (14, 51, 73); DEEP = (8, 33, 47); PETRO = (34, 98, 122); TARJA = (0, 140, 172); CY = (93, 197, 223); C1 = (72, 170, 198); C2 = (88, 192, 218)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", s)
exec(open(__file__.replace("gera_card.py", "helpers.py")).read())

# fundo: degradê petróleo -> marinho
yy, xx = np.mgrid[0:H, 0:W]; t = np.clip(0.55 * yy / H + 0.45 * (1 - np.hypot(xx - 300, yy - 200) / 1400), 0, 1)[..., None]
bg = np.array(DEEP) * (1 - t) * 0 + np.array(PETRO) * (1 - t) ** 1.2 * 0.0 + (np.array(PETRO) * (1 - yy[..., None] / H) + np.array(DEEP) * (yy[..., None] / H))
img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
img.alpha_composite(cubos(460, 520, 62, 110, lambda x, y: np.clip(1.6 * np.hypot(1 - x, y * 1.1) * 0 + 1.25 - 1.5 * np.hypot(1 - x, y), 0, 1)), (W - 460, 0))
img.alpha_composite(cubos(300, 300, 62, 90, lambda x, y: np.clip(1.25 - 1.5 * np.hypot(x, 1 - y), 0, 1)), (0, 860))

# base ciano arredondada (como no card de site do feed)
BY = 1130
g = np.linspace(0, 1, H - BY)[:, None, None]; base = Image.new("RGB", (W, H - BY), "white")
m = Image.new("L", base.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - BY + 80), 60, fill=255)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((0, BY - 6, W, H + 80), 60, fill=(0, 15, 25, 120))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18))); img.paste(base, (0, BY), m)
d = ImageDraw.Draw(img)

# selo 35 anos
# canto branco curvo com o logo 35 anos colorido (padrão dos posts de curso do feed)
cn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(cn).ellipse((-520, -560, 520, 300), fill=(0, 10, 20, 110))
img.alpha_composite(cn.filter(ImageFilter.GaussianBlur(16)))
ImageDraw.Draw(img).ellipse((-520, -580, 520, 290), fill="white")
L35 = Image.open(f"{G}/card_35.png").convert("RGBA"); L35 = L35.crop(L35.getbbox()); L35 = L35.resize((300, round(L35.height * 300 / L35.width)), Image.LANCZOS)
# centraliza o logo na área branca visível do canto (elipse centro (0,-145), semieixos 520x435, recortada em y>=0)
yy0, xx0 = np.mgrid[0:300, 0:540]; msk = ((xx0 / 520) ** 2 + ((yy0 + 145) / 435) ** 2) <= 1
gx, gy = xx0[msk].mean(), yy0[msk].mean()
img.alpha_composite(L35, (round(gx - L35.width / 2), round(gy - L35.height / 2)))

# tarja + título
f1 = mont(600, 44); tt = "REFORMA TRIBUTÁRIA"; tw = d.textlength(tt, font=f1)
d.rectangle((80, 340, 80 + tw + 56, 408), fill=TARJA); d.text((108, 374), tt, font=f1, fill="white", anchor="lm")
d.text((80, 500), "COBRANÇA", font=mont(800, 96), fill="white", anchor="ls")
d.text((80, 602), "ADIADA PARA", font=mont(800, 96), fill="white", anchor="ls")
d.text((80, 718), "1º DE MARÇO", font=mont(800, 104), fill=CY, anchor="ls")
d.text((80, 818), "DE 2027", font=mont(800, 104), fill=CY, anchor="ls")

# ícone calendário (lado direito)
cx, cy, cw, ch = 740, 120, 260, 250
ic = Image.new("RGBA", (W, H), (0, 0, 0, 0)); di = ImageDraw.Draw(ic)
di.rounded_rectangle((cx, cy, cx + cw, cy + ch), 34, fill=(255, 255, 255, 255))
di.rounded_rectangle((cx, cy, cx + cw, cy + 84), 34, fill=TARJA + (255,)); di.rectangle((cx, cy + 50, cx + cw, cy + 84), fill=TARJA + (255,))
for k in (0.28, 0.72):
    x = cx + cw * k; di.rounded_rectangle((x - 12, cy - 30, x + 12, cy + 28), 12, fill=(255, 255, 255, 255)); di.rounded_rectangle((x - 6, cy - 24, x + 6, cy + 22), 6, fill=NAVY + (255,))
di.text((cx + cw / 2, cy + 46), "MARÇO", font=mont(700, 36), fill="white", anchor="mm")
di.text((cx + cw / 2, cy + 150), "01", font=mont(800, 108), fill=NAVY, anchor="mm")
di.text((cx + cw / 2, cy + 218), "2027", font=mont(600, 34), fill=TARJA, anchor="mm")
s2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s2).rounded_rectangle((cx + 8, cy + 18, cx + cw + 8, cy + ch + 18), 34, fill=(0, 10, 20, 130))
s2 = s2.filter(ImageFilter.GaussianBlur(16)); img.alpha_composite(s2); img.alpha_composite(ic.rotate(-6, center=(cx + cw / 2, cy + ch / 2), resample=Image.BICUBIC))
d = ImageDraw.Draw(img)

# traço + texto de apoio
d.rectangle((80, 880, 86, 1066), fill=CY)
fb = mont(400, 38); fbb = mont(700, 38)
linhas = [[("Decisão está em vigor, ", fb)], [("mas ainda depende de confirmação", fb)], [("pelo ", fb), ("Plenário do Supremo Tribunal", fbb)], [("Federal (STF).", fbb)]]
y = 906
for ln in linhas:
    x = 116
    for txt, f in ln: d.text((x, y), txt, font=f, fill="white", anchor="lm"); x += d.textlength(txt, font=f)
    y += 52

# chamada na base
fc = mont(700, 40); tc = "VEJA MAIS NA LEGENDA"; wc = d.textlength(tc, font=fc)
px, py = (W - wc - 110) / 2, BY + (H - BY - 80) / 2
d.text((px + 40, py + 40), tc, font=fc, fill=DEEP, anchor="lm")
ax = px + wc + 62; d.ellipse((ax - 4, py + 16, ax + 44, py + 64), fill=DEEP)
d.line([(ax + 8, py + 34), (ax + 20, py + 46), (ax + 32, py + 34)], fill="white", width=6, joint="curve")  # seta para baixo (legenda)


rgb = img.convert("RGB"); rgb.save(OUT + ".png"); rgb.save(OUT + ".jpg", quality=95)
print("ok")
