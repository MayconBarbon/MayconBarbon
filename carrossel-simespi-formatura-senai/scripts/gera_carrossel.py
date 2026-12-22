"""SIMESPI — Carrossel "Formatura SENAI" (1080x1350), no padrão do feed SIMESPI (post "25 anos Danpower", Canva FEED SIMESPI p. 328/329):
topo marinho com a foto do slide desfocada ao fundo + padrão de cubos em linha; tarja azul com rótulo leve + título branco extra-negrito;
foto(s) com cantos arredondados; base ciano com padrão de cubos e logo SIMESPI branco.
Uso: python3 gera_carrossel.py <pasta_fotos> <pasta_saida>"""
import sys, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
F = "/tmp/claude-0/s/058449942270/scratchpad/fonts"; G = "/home/user/MayconBarbon/video-simespi-dama/grafismos"
W, H = 1080, 1350
NAVY = (14, 51, 73); TARJA = (0, 140, 172); C1 = (72, 170, 198); C2 = (88, 192, 218)
def mont(w, s): return ImageFont.truetype(f"{F}/mont{w}.woff", s)

# ---------- tratamento das fotos ----------
def tratar(p, par=None):
    im = p if isinstance(p, Image.Image) else ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255
    if par is None:
        m = a.reshape(-1, 3).mean(0); g = m.mean() / m; b = a * (1 + 0.45 * (g - 1))
        par = (g, np.percentile(b, 0.4), np.percentile(b, 99.6))
    g, lo, hi = par
    # balanço de branco parcial (mundo cinza, 45%) — tira o cast vermelho/amarelo da iluminação do palco
    a = a * (1 + 0.45 * (g - 1))
    # níveis automáticos suaves (0,4% / 99,6%)
    a = np.clip((a - lo) / (hi - lo), 0, 1)
    # levanta sombras, segura altas
    a = a + 0.10 * a * (1 - a) ** 2 * 4 - 0.03 * a ** 4
    # vibração leve (satura mais o que está pouco saturado)
    l = a.mean(2, keepdims=True); s = np.abs(a - l).max(2, keepdims=True); a = l + (a - l) * (1 + 0.18 * (1 - np.clip(s * 3, 0, 1)))
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    return (im, par) if isinstance(p, Image.Image) else im

def cover(im, w, h, fy=0.5, fx=0.5, z=1.0):
    r = max(w / im.width, h / im.height) * z; im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = round((im.width - w) * fx); y = round((im.height - h) * fy); return im.crop((x, y, x + w, y + h))

def rounded(im, rad):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o

# ---------- padrão de cubos isométricos em linha (com nós) ----------
def cubos(w, h, s, alpha, fade):
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    dx = s * math.cos(math.pi / 6); col = (255, 255, 255, alpha)
    for j in range(-1, int(h / (1.5 * s)) + 2):
        for i in range(-1, int(w / (2 * dx)) + 2):
            cx = i * 2 * dx + (dx if j % 2 else 0); cy = j * 1.5 * s
            pts = [(cx + s * math.cos(math.radians(60 * k - 30)), cy + s * math.sin(math.radians(60 * k - 30))) for k in range(6)]
            d.line(pts + [pts[0]], fill=col, width=2)
            for k in (1, 3, 5): d.line([(cx, cy), pts[k]], fill=col, width=2)
            for (x, y) in pts[::2]: d.ellipse((x - 3.5, y - 3.5, x + 3.5, y + 3.5), outline=col, width=2)
    a = np.asarray(L).astype(np.float32); yy, xx = np.mgrid[0:h, 0:w]
    a[..., 3] *= fade(xx / w, yy / h); return Image.fromarray(a.astype(np.uint8), "RGBA")

def logo_branco(w, nome="card_35"):
    """Selo 35 anos em branco, preservando os vãos entre as formas (mesma técnica da arte da Folha)."""
    lg = Image.open(f"{G}/{nome}.png").convert("RGBA"); lg = lg.crop(lg.getbbox())
    a = np.array(lg).astype(int); al = a[..., 3] > 40
    q = (a[..., 0] // 48) * 100 + (a[..., 1] // 48) * 10 + a[..., 2] // 48
    e = np.zeros_like(al)
    for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        e |= al & np.roll(np.roll(al, dy, 0), dx, 1) & (np.abs(np.roll(np.roll(q, dy, 0), dx, 1) - q) > 60)
    o = np.zeros_like(a); o[..., :3] = 255; o[..., 3] = np.where(e, 0, a[..., 3]); lg = Image.fromarray(o.astype(np.uint8), "RGBA")
    return lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)

PAT_TL = cubos(330, 360, 62, 150, lambda x, y: np.clip(1.25 - 1.6 * np.hypot(x, y * 1.1), 0, 1))
PAT_BR = cubos(260, 230, 62, 150, lambda x, y: np.clip(1.6 * np.hypot(x, y) - 0.55, 0, 1))
LOGO = logo_branco(190)

def slide(fotos, rotulo, titulo, nome, focos=None, fundo=None):
    """Um item de fotos pode ser "VIDEO": o espaço fica reservado e a função devolve a base e o encaixe (x, y, w, h)."""
    slot = None
    focos = [(f + (1.0,))[:3] for f in (focos or [(0.5, 0.5)] * len(fotos))]
    img = Image.new("RGB", (W, H), C1)
    # base ciano em degradê
    g = np.linspace(0, 1, H)[:, None, None]; base = np.array(C1) * (1 - g) + np.array(C2) * g
    img = Image.fromarray(np.broadcast_to(base, (H, W, 3)).astype(np.uint8))
    # painel superior: foto desfocada + véu marinho, cantos inferiores arredondados
    bg = cover(fundo or fotos[0], W, 860).filter(ImageFilter.GaussianBlur(6))
    bg = Image.blend(bg, Image.new("RGB", bg.size, NAVY), 0.80)
    m = Image.new("L", (W, 860), 0); ImageDraw.Draw(m).rounded_rectangle((-80, -80, W + 79, 850), 60, fill=255)
    img.paste(bg, (0, 0), m)
    img = img.convert("RGBA"); img.alpha_composite(PAT_TL, (0, 0)); img.alpha_composite(PAT_BR, (W - PAT_BR.width, H - PAT_BR.height))
    d = ImageDraw.Draw(img)
    # tarja + título
    f1 = mont(300, 56); tw = d.textlength(rotulo, font=f1); bw = max(427, tw + 90)
    d.rectangle(((W - bw) / 2, 110, (W + bw) / 2, 173), fill=TARJA)
    d.text((W / 2, 142), rotulo, font=f1, fill="white", anchor="mm")
    f2 = mont(800, 86); d.text((W / 2, 226), titulo, font=f2, fill="white", anchor="mm")
    # fotos
    X0, Y0, BW, BH, GAP, R = 95, 346, 903, 772, 18, 30
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    n = len(fotos); cw = (BW - GAP * (n - 1)) // n
    for k in range(n):
        x = X0 + k * (cw + GAP); ds.rounded_rectangle((x, Y0 + 10, x + cw, Y0 + BH + 10), R, fill=(0, 20, 30, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    for k, (f, (fx, fy, z)) in enumerate(zip(fotos, focos)):
        x = X0 + k * (cw + GAP)
        if isinstance(f, str): slot = (x, Y0, cw, BH, R); continue
        img.alpha_composite(rounded(cover(f, cw, BH, fy=fy, fx=fx, z=z), R), (x, Y0))
    img.alpha_composite(LOGO, ((W - LOGO.width) // 2, 1118 + (H - 1118 - LOGO.height) // 2))
    p = f"{OUT}/{nome}"
    if slot: return img, slot
    img.convert("RGB").save(p + ".png"); img.convert("RGB").save(p + ".jpg", quality=95)
    return p

P = {k: tratar(f"{SRC}/{k:02d}.jpg") for k in (3, 4, 7, 8, 10)}
R, T = "FORMATURA", "SENAI"
slide([P[8]], R, T, "01_capa", [(0.5, 0.55)])
slide([P[4]], R, T, "03", [(0.5, 0.6, 1.22)])
slide([P[7], P[10]], R, T, "04", [(0.4, 0.75, 1.35), (0.42, 0.78, 1.4)])
# ---------- slide 2: vídeo da entrada (sem áudio) + foto do discurso ----------
VID = f"{SRC}/entrada.mp4"; import subprocess, tempfile, shutil
base, (vx, vy, vw, vh, vr) = slide(["VIDEO", P[3]], R, T, "02_video", [(0.5, 0.5), (0.42, 0.72, 1.3)], fundo=P[3])
base.convert("RGB").save(f"{OUT}/02_video_capa.png")
tmp = tempfile.mkdtemp(); subprocess.run(["ffmpeg", "-v", "error", "-i", VID, f"{tmp}/f%04d.png"], check=True)
fr = sorted(os.listdir(tmp)); _, par = tratar(Image.open(f"{tmp}/{fr[len(fr) // 2]}").convert("RGB"))
for i, f in enumerate(fr):
    q, _ = tratar(Image.open(f"{tmp}/{f}").convert("RGB"), par)
    o = base.copy(); o.alpha_composite(rounded(cover(q, vw, vh, fy=0.5), vr), (vx, vy)); o.convert("RGB").save(f"{tmp}/o{i:04d}.png")
    if i == len(fr) // 2: o.convert("RGB").save(f"{OUT}/02_video_capa.png"); o.convert("RGB").save(f"{OUT}/02_video_capa.jpg", quality=95)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", f"{tmp}/o%04d.png", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
                "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", f"{OUT}/02_video.mp4"], check=True)
shutil.rmtree(tmp)
print("ok")
