"""Teaser vertical 9:16 (~38 s) da Retrospectiva SIMESPI 2026 — mesmos critérios: só vídeos finalizados."""
from edl import P, CP, AL, MA, CO, J1, J2, PR, AN, BR, IA, CC, FC, OR, AP, CE, NA
SEGS, SPEECH, GFX, MARK = [], [], [], []
T = [0.0]
def v(f, i, **k): d = dict(f=f, i=i); d.update(k); return d
def seg(d, *p): SEGS.append(dict(t=round(T[0], 3), d=d, lay="full", p=list(p), stagger=0.0)); T[0] += d
def say(t0, f, a, b, who="", text=""): SPEECH.append(dict(t0=round(t0, 3), f=f, a=a, b=b, who=who, g=1.0, text=text))
def gfx(kind, t0, dur, *args, **kw): GFX.append(dict(kind=kind, t0=round(t0, 3), d=dur, args=args, kw=kw))
CAPF = dict(z=1.25, cy=0.40)

MARK.append((0.0, "Abertura"))
seg(3.0, v(CE, 0.4)); gfx("year_open", 0.2, 2.8)
for f, i, k in [(FC, 9.2, {}), (BR, 57.0, {}), (AP, 75.0, {}), (IA, 0.4, CAPF), (P, 210.4, {}), (CC, 147.0, CAPF), (OR, 30.2, {}), (NA, 15.4, {})]:
    seg(0.625, v(f, i, **k))
seg(4.0, v(CE, 87.0))
gfx("statement", 8.2, 3.8, [("Um ano de", "bold"), ("representatividade,", "bold"), ("transformação e conquistas.", "serif")])
MARK.append((T[0], "Fala — Celebra"))
SE = T[0] + 0.2
say(SE, CE, 73.8, 81.8, "Paulo Estevam Camargo (Celebra)", "Quando a indústria se une, sua voz ganha força. E quando essa união se transforma em ação, os resultados aparecem.")
for f, i, k in [(BR, 183.0, {}), (AP, 84.2, {}), (FC, 150.2, {}), (IA, 75.2, CAPF), (CP, 9.2, CAPF), (J2, 81.2, {}), (P, 213.2, {}), (AN, 90.2, {})]:
    seg(1.0, v(f, i, **k))
SF = T[0] + 0.2
say(SF, AN, 65.5, 73.4, "Paulo Estevam Camargo (35 anos)", "Mais do que celebrar a data, celebramos as pessoas, as parcerias e a confiança que construíram essa trajetória.")
for f, i in [(CE, 101.0), (CE, 35.0), (FC, 72.4), (OR, 84.2)]:
    seg(2.0, v(f, i))
seg(4.2, v(CE, 93.0))
gfx("logo35_center", T[0] - 4.2, 1.9)
gfx("statement", T[0] - 2.2, 2.2, [("35 anos", "caps"), ("construindo histórias.", "serif")])
MARK.append((T[0], "Assinatura"))
SIG = T[0]; seg(5.5, v(CE, 16.0)); gfx("signature", SIG, 5.5)
END = round(T[0], 3)
WM = (3.0, SIG - 4.4)
MUSIC_SECT = [[0, SE - 0.2, 1], [SE - 0.2, SIG, 3], [SIG, END, 4]]
HITS = [SE - 0.2]
WHOOSH = [3.0, SE - 0.2]
