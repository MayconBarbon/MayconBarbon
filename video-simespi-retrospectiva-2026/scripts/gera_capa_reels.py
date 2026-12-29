"""SIMESPI — Capa do Reels "Retrospectiva 2026" (1080x1920).
Imagens: quadros do vídeo FINALIZADO (Retrospectiva cronológica 9x16 v5), sem material bruto.
Todo o texto e o mosaico ficam dentro da área central 1080x1350 (recorte 4:5 do feed/grade).
Uso: python3 gera_capa.py <pasta_quadros> <saida_sem_extensao>"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
F = "/tmp/claude-0/s/058449942270/scratchpad/fonts"; G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
W, H = 1080, 1920
NAVY = (14, 51, 73); DEEP = (8, 33, 47); PETRO = (34, 98, 122); TARJA = (0, 140, 172); CY = (93, 197, 223)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", s)
exec(open(__file__.replace("gera_capa_reels.py", "helpers_capa.py")).read())

def rounded(im, rad):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o
def quadro(t, box, w, h):
    im = Image.open(f"{SRC}/{t}.png").convert("RGB").crop(box)
    r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2; return im.crop((x, y, x + w, y + h))

# fundo
yy = np.linspace(0, 1, H)[:, None, None]
bg = np.array(PETRO) * (1 - yy) ** 1.3 + np.array(DEEP) * (1 - (1 - yy) ** 1.3)
img = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
img.alpha_composite(cubos(460, 560, 62, 110, lambda x, y: np.clip(1.25 - 1.5 * np.hypot(1 - x, y), 0, 1)), (W - 460, 0))
img.alpha_composite(cubos(420, 520, 62, 100, lambda x, y: np.clip(1.25 - 1.5 * np.hypot(x, 1 - y), 0, 1)), (0, H - 520))
d = ImageDraw.Draw(img)

# logo 35 + título (dentro da área segura 4:5: y 285–1635)
L = logo_branco(250); img.alpha_composite(L, ((W - L.width) // 2, 320))
y0 = 320 + L.height + 50
d.text((W / 2, y0 + 50), "RETROSPECTIVA", font=mont(800, 100), fill="white", anchor="mm")
d.text((W / 2, y0 + 175), "2026", font=mont(800, 170), fill=CY, anchor="mm")

# mosaico: 1 destaque + 3 menores
X0, GAP, R = 60, 18, 26
TY = y0 + 290
smallY = TY + 360 + GAP; sw = (W - 2 * X0 - 2 * GAP) // 3; sh = 400
tiles = [(13, (0, 150, 1080, 1000), X0, TY, W - 2 * X0, 360),
         (49, (0, 60, 860, 1400), X0, smallY, sw, sh),
         (17, (0, 250, 1080, 1250), X0 + sw + GAP, smallY, sw, sh),
         (61, (0, 120, 1080, 1400), X0 + 2 * (sw + GAP), smallY, sw, sh)]
shl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(shl)
for _, _, x, y, w, h in tiles: ds.rounded_rectangle((x, y + 10, x + w, y + h + 10), R, fill=(0, 15, 25, 120))
img.alpha_composite(shl.filter(ImageFilter.GaussianBlur(14)))
for t, box, x, y, w, h in tiles: img.alpha_composite(rounded(quadro(t, box, w, h), R), (x, y))
print("mosaico até y =", smallY + sh)

rgb = img.convert("RGB"); rgb.save(OUT + ".png"); rgb.save(OUT + ".jpg", quality=95)
