import math, numpy as np
from PIL import Image, ImageDraw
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

