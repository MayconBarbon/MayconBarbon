import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = os.path.dirname(os.path.abspath(__file__)); F = f"{S}/fonts"; G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
W, H = 1080, 1920; CYAN = (59, 185, 216); WHITE = (255, 255, 255)
im = Image.open(f"{S}/src/IMG_8384.jpg").convert("RGB")
cw = int(im.height * 9 / 16); cx = int(im.width * 0.505); x0 = max(0, min(im.width - cw, cx - cw // 2))
im = im.crop((x0, 0, x0 + cw, im.height)).resize((W, H), Image.LANCZOS)
from PIL import ImageEnhance
im = ImageEnhance.Contrast(im).enhance(1.05); im = ImageEnhance.Color(im).enhance(1.06)
c = im.convert("RGBA")
g = Image.new("L", (1, 900)); [g.putpixel((0, y), int(235 * (1 - y / 899) ** 1.2)) for y in range(900)]
band = Image.new("RGBA", (W, 900), (8, 20, 26, 255)); band.putalpha(g.resize((W, 900))); c.alpha_composite(band)
lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
mont = lambda w, s: ImageFont.truetype(f"{F}/mont{w}.woff", s); serif = ImageFont.truetype(f"{F}/pf500i.woff", 92)
x, y = 72, 330
d.text((x, y + 30), "Solidariedade", font=mont(800, 96), fill=WHITE, anchor="ls")
d.text((x, y + 128), "em ação.", font=serif, fill=WHITE, anchor="ls")
d.text((x, y + 206), "Doação de colchões às famílias", font=mont(500, 42), fill=WHITE, anchor="ls")
d.text((x, y + 260), "atingidas pelas enchentes", font=mont(700, 42), fill=WHITE, anchor="ls")
# quem doou, no chão da foto
g2 = Image.new("L", (1, 560)); [g2.putpixel((0, yy), int(215 * (yy / 559) ** 1.1)) for yy in range(560)]
band2 = Image.new("RGBA", (W, 560), (8, 20, 26, 255)); band2.putalpha(g2.resize((W, 560))); c.alpha_composite(band2, (0, H - 560))
yb = 1545
d.text((W / 2, yb), "Doação", font=mont(500, 38), fill=WHITE, anchor="ms")
d.text((W / 2, yb + 78), "SIMESPI  •  COMESPI", font=mont(800, 66), fill=WHITE, anchor="ms")
d.text((W / 2, yb + 136), "e as empresas associadas", font=mont(500, 36), fill=WHITE, anchor="ms")
d.text((W / 2, yb + 206), "Fundiart  •  TR Equipamentos", font=mont(700, 56), fill=(150, 228, 248), anchor="ms")
sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), lay.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(6))
c.alpha_composite(sh, (2, 3)); c.alpha_composite(lay)
lg = Image.open(f"{G}/card_35.png").convert("RGBA"); lg = lg.crop(lg.getbbox()); w = 200; lg = lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)
wh = Image.new("RGBA", lg.size, WHITE + (0,)); wh.putalpha(lg.split()[3].point(lambda v: int(v * 0.9))); c.alpha_composite(wh, (W - w - 56, 96))
c.convert("RGB").save(sys.argv[1], quality=95); print("ok")
