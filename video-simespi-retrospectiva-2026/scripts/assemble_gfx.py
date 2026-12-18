import gfx as GX
def build(g, W, H):
    V = H > W; k, a, kw = g["kind"], list(g["args"]), dict(g["kw"])
    if k == "event_label": return GX.event_label(*a, W=W, H=H, vertical=V)
    if k == "chapter": return GX.chapter(*a, W=W, H=H)
    if k == "number": return GX.number(*a, W=W, H=H, vertical=V, **kw)
    if k == "gc": return GX.gc(*a, W=W, H=H, vertical=V, **({"ybar": 1180} if V else {}))
    if k == "statement": return GX.statement(*a, W=W, H=H, size=64 if not V else 58, **kw)
    if k == "year_open": return GX.year_open(W, H)
    if k == "open35": return GX.open35(W, H)
    if k == "logo35_center": return GX.logo35_center(W, H, w=560 if not V else 640)
    if k == "signature": return GX.signature(W, H)
    raise ValueError(k)
