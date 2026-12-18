"""EDL da Retrospectiva SIMESPI 2026 — VERSÃO CRONOLÓGICA (até 2 min), 16:9.
Os 14 acontecimentos aprovados em ordem de data, um bloco por acontecimento. Só vídeos finalizados.
Encerramento: fala do presidente no Celebra (14/11) sobre imagens do ano + assinatura."""
from edl import P, CP, AL, MA, CO, J1, J2, PR, AN, BR, IA, CC, FC, OR, AP, CE, NA, PR_IN

SEGS, SPEECH, GFX, MARK = [], [], [], []
T = [0.0]
def v(f, i, **k): d = dict(f=f, i=i); d.update(k); return d
def seg(d, lay, *panels, st=0.0):
    SEGS.append(dict(t=round(T[0], 3), d=d, lay=lay, p=list(panels), stagger=st, note="")); T[0] += d; return SEGS[-1]
def say(t0, f, a, b, who="", text=""): SPEECH.append(dict(t0=round(t0, 3), f=f, a=a, b=b, who=who, g=1.0, text=text))
def sync(f, speech_t0, a, seg_t, **k): return v(f, a + (seg_t - speech_t0), **k)
def gfx(kind, t0, dur, *args, **kw): GFX.append(dict(kind=kind, t0=round(t0, 3), d=dur, args=args, kw=kw))
def mark(name): MARK.append((round(T[0], 3), name))
def label(title, sub, dur=4.4): gfx("event_label", T[0] - SEGS[-1]["d"] + 0.25, dur, title, sub)

# Vídeo institucional SIMESPI 2026 (versão validada "Dezembro 2026", finalizado) e institucional Dama Bier v15.
# O institucional tem legenda queimada na base (y > 0,82) e selo 35 anos no canto superior direito:
# recorte z 1,25 ancorado no topo-esquerdo mostra só a área limpa (y 0,02–0,80; x 0,04–0,82).
INST = "16_SIMESPI_Institucional_2026_horizontal_Dezembro"
INSTV = "16_SIMESPI_Institucional_2026_vertical_Dezembro"   # usado na 9:16 (vt = tempo do mesmo plano no vertical)
DAMA = "15_DamaBier_institucional_v15"
MANIF = "17_Manifesto_SIMESPI_v5_LIBRAS"   # manifesto finalizado (versão com LIBRAS e legenda queimadas: só recortes limpos)
def vi(i, vt=None, **k):
    d = dict(z=1.25, cx=0.43, cy=0.41); d.update(k); p = v(INST, i, **d)
    if vt is not None: p["vt"] = vt
    return p

# ---------- abertura ----------
mark("Abertura")
# fachada da sede (institucional) e direto para a Posse; SIMESPI centralizado
# rev5: abertura do manifesto (finalizado) — fachada "clareando" (timelapse noite → dia), 5,55–9,35 s do manifesto,
# antes do texto "UM ELO"; recorte sem a intérprete de LIBRAS (x > 1540) e sem a legenda (y > 980). Logo comemorativa por cima.
seg(5.0, "full", v(MANIF, 5.55, rect=(40, 140, 1476, 830), spd=0.76)); gfx("open35", 0.45, 4.35)

# ---------- 01 · Posse · 27/01 ----------
mark("Janeiro — Posse da Diretoria")
SP = T[0] + 0.6
say(SP, P, 8.45, 16.2, "Paulo Estevam Camargo (Posse)", "É um momento pessoal muito importante que carrega história, aprendizados e, sobretudo, compromisso com o futuro.")
seg(3.0, "tri", v(P, 87.0), v(P, 60.5), v(P, 33.0), st=0.1); label("Posse da Diretoria", "27 de janeiro")
t = T[0]; seg(6.5, "wide_r", sync(P, SP, 8.45, t, z=1.25, cy=0.30), v(P, 107.0))
gfx("gc", t + 0.3, 4.0, "Paulo Estevam Camargo", "Presidente do SIMESPI")

# ---------- 02 · COPLACAMPO · 27/02 ----------
mark("Fevereiro — COPLACAMPO")
seg(3.0, "full", v(CP, 3.2)); label("COPLACAMPO 2026", "27 de fevereiro")
seg(2.5, "tri", v(CP, 12.2), v(CP, 63.0), v(CP, 99.0), st=0.1)

# ---------- 03 · Podcast · mar–out ----------
mark("Março — Podcast Opinião Empresarial")
S5 = T[0] + 1.4
say(S5, AL, 104.0, 109.6, "Aline (Podcast)", "Minha mensagem é que apostem realmente nas mulheres e deem oportunidade. Porque a gente precisa só de uma oportunidade.")
seg(2.0, "tri", v(MA, 60.0, cy=0.42), v(AL, 60.0, cy=0.42), v(MA, 90.0, cy=0.42), st=0.1)
gfx("event_label", T[0] - 1.75, 4.4, "Podcast Opinião Empresarial", "Março a outubro  •  21 vídeos publicados")
t = T[0]; seg(5.2, "wide_l", v(AL, 80.0, cy=0.85, z=1.0), sync(AL, S5, 104.0, t, cy=0.40))
gfx("gc", t + 1.6, 3.4, "Aline Santos", "Grupo Exal  •  Podcast Opinião Empresarial")

# ---------- 04 · CORECON · 17/06 ----------
mark("Junho — Reforma Tributária com CORECON-SP")
seg(2.5, "duo", v(CO, 3.2), v(CO, 48.6)); label("Reforma Tributária com CORECON-SP", "17 de junho")
seg(2.5, "tri", v(CO, 54.0), v(CO, 15.2), v(CO, 30.4), st=0.08)

# ---------- 05 · Jornada Jurídica · 18 e 19/06 ----------
mark("Junho — Jornada Jurídica")
seg(2.5, "tri", v(J1, 0.6), v(J1, 48.0), v(J2, 102.0), st=0.1); label("Jornada Jurídica", "18 e 19 de junho")
seg(2.5, "duo", v(J2, 96.2), v(J1, 99.0))

# ---------- 06 · 35 anos · 03 e 04/07 ----------
mark("Julho — 35 anos")
seg(3.0, "full", v(PR, 63.0, rect=PR_IN, cy=0.4, z=1.1)); label("35 anos  •  História e fundadores", "3 de julho", 3.0)
S6 = T[0] + 0.3
say(S6, AN, 65.5, 73.4, "Paulo Estevam Camargo (35 anos)", "Mais do que celebrar a data, celebramos as pessoas, as parcerias e a confiança que construíram essa trajetória.")
seg(4.0, "tri", v(AN, 24.2), v(AN, 48.2), v(AN, 90.0), st=0.1); label("Aniversário de 35 anos", "4 de julho  •  Celebração na sede")
seg(4.4, "duo", v(AN, 36.2), v(AN, 30.2))

# ---------- 07 · Brasília · 10/08 ----------
mark("Agosto — Encontro com o vice-presidente")
SB = T[0] + 0.3
say(SB, BR, 0.0, 4.95, "Paulo Estevam Camargo (vice-presidente)", "Acabamos de sair da reunião com o vice-presidente Geraldo Alckmin")
seg(3.0, "tri", v(BR, 3.0), v(BR, 0.6), v(BR, 15.0), st=0.1); label("Encontro com o vice-presidente", "10 de agosto  •  Geraldo Alckmin  •  São Paulo")
seg(3.0, "wide_l", v(BR, 66.0, cx=0.45), v(BR, 120.5))

# ---------- Cursos e capacitações (imagens do institucional 2026) ----------
mark("Ao longo do ano — Cursos e capacitações")
seg(1.6, "full", vi(121.1, 120.72, spd=0.5, vspd=0.45))   # sala de aula com telão (trechos limpos, sem fusão)
seg(1.6, "full", vi(119.3, 121.72, spd=0.9, vspd=0.5))    # sala de aula (16:9: travelling pela coluna; 9:16: carteiras)
gfx("event_label", T[0] - 3.2 + 0.25, 3.6, "Cursos e capacitações", "Ao longo do ano  •  Sede do SIMESPI")
seg(1.2, "full", vi(114.5, 114.5, spd=0.75))                              # auditório da sede

# ---------- 09 · CongreCerva · set ----------
mark("Setembro — CongreCerva")
seg(2.8, "tri", v(CC, 3.2), v(CC, 45.2, cy=0.35), v(CC, 147.2), st=0.1); label("CongreCerva", "3ª edição  •  Cadeia produtiva cervejeira")
seg(2.4, "duo", v(CC, 33.2, cy=0.4), v(CC, 63.2, cy=0.4))

# ---------- 10 · Festa das Crianças · 12/10 ----------
mark("Outubro — 4ª Festa das Crianças")
seg(3.0, "full", v(FC, 165.0, cy=0.55)); label("4ª Festa das Crianças", "12 de outubro  •  Engenho Central  •  SIMESPI e Acipi")
seg(3.0, "tri", v(FC, 72.4), v(FC, 117.0), v(FC, 141.2), st=0.08); gfx("number", T[0] - 2.9, 2.8, "12 mil", "pessoas, aproximadamente")

# ---------- 11 · Outubro Rosa ----------
mark("Outubro — Outubro Rosa")
SO = T[0] + 1.4
say(SO, OR, 40.9, 46.0, "Daniela Couper (Outubro Rosa)", "porque o cuidado e o cuidar de si começa com uma pausa.")
seg(2.4, "tri", v(OR, 18.2), v(OR, 27.0), v(OR, 30.0), st=0.1); label("Outubro Rosa", "Prevenção e cuidado com a saúde da mulher")
t = T[0]; seg(4.3, "duo", sync(OR, SO, 40.9, t, cy=0.35), v(OR, 84.2))

# ---------- 12 · ApexBrasil · 29/10 ----------
mark("Outubro — ApexBrasil Conexões Produtivas")
seg(3.0, "tri", v(AP, 0.3), v(AP, 78.0), v(AP, 33.2), st=0.1); label("ApexBrasil  •  Conexões Produtivas", "29 de outubro  •  Sede do SIMESPI")
seg(3.0, "wide_l", v(AP, 75.2), v(AP, 36.0)); gfx("number", T[0] - 2.9, 2.8, "188", "empresas inscritas")

# ---------- 13 · Celebra · 14/11 ----------
mark("Novembro — Celebra SIMESPI")
seg(3.0, "tri", v(CE, 3.2), v(CE, 6.2), v(CE, 9.2), st=0.1); label("Celebra SIMESPI", "14 de novembro  •  Golden Hall")
seg(3.0, "duo", v(CE, 28.8, cy=0.4), v(CE, 32.0, cy=0.4))   # sem bar/bebidas (CE 23,5–28,4 e 100–101,5 evitados)

# ---------- 14 · Novembro Azul · 19/11 ----------
mark("Novembro — Novembro Azul COMESPI")
SN = T[0] + 0.6
say(SN, NA, 53.4, 59.4, "Fabrício Dorigati (Novembro Azul)", "Nós homens falamos muito pouco disso, muitas vezes fugimos inclusive a respeito disso,")
t = T[0]; seg(3.6, "duo", v(NA, 18.2), sync(NA, SN, 53.4, t, cy=0.32, z=1.1)); label("Novembro Azul  •  COMESPI", "19 de novembro  •  Masculinidades e a saúde integral do homem")
seg(3.2, "tri", v(NA, 48.2), v(NA, 50.3), v(NA, 57.3), st=0.1)   # sem as fotos em grade (cabeças cortadas)

# ---------- encerramento ----------
mark("Encerramento")
SE = T[0] + 0.3
say(SE, CE, 73.8, 81.8, "Paulo Estevam Camargo (Celebra)", "Quando a indústria se une, sua voz ganha força. E quando essa união se transforma em ação, os resultados aparecem.")
# imagens do institucional 2026: a importância do SIMESPI para a indústria (sob a fala do presidente)
seg(2.0, "full", vi(106.3, 106.3))                                                                   # distrito industrial
seg(2.0, "tri", vi(101.85, 101.85, spd=0.55), vi(42.4, 42.4, spd=0.5), vi(45.5, 45.5, spd=0.6), st=0.06)   # solda, usinagem, aço
seg(2.0, "full", vi(103.05, 103.05, spd=0.78))                                                          # equipe na fábrica
seg(2.0, "tri", vi(109.7, 109.7, spd=0.5), vi(164.85, 164.85, spd=0.45), vi(156.65, 156.65, spd=0.5), st=0.06)
STM = T[0]; seg(3.0, "full", vi(86.65, 87.6, spd=0.8, vspd=0.49))                                              # vista industrial
gfx("statement", STM + 0.15, 2.8, [("Geramos empregos,", "caps"), ("movimentamos cadeias produtivas", "serif"), ("e impulsionamos a inovação.", "serif")])
seg(2.6, "full", vi(158.05, 158.0, spd=0.53, vspd=0.49))                                                         # Piracicaba vista de cima
gfx("statement", T[0] - 2.5, 2.5, [("35 anos", "caps"), ("construindo histórias.", "serif")])
mark("Assinatura")
SIG = T[0]; seg(4.5, "full", v(CE, 16.0)); gfx("signature", SIG, 4.5)
END = round(T[0], 3)
WM = (5.0, SIG - 0.2)
_m = dict((n.split(" — ")[-1], t) for t, n in MARK)
B2, B3, B4 = _m["Reforma Tributária com CORECON-SP"], _m["Celebra SIMESPI"], _m["Encerramento"]
MUSIC_SECT = [[0, S6, 1], [S6, SE, 2], [SE, SIG, 3], [SIG, END, 4]]
HITS = [5.0, B2, B3, STM]
WHOOSH = [5.0, B2, _m["Encontro com o vice-presidente"], B3, B4]

CAPS = {CP, CC, IA}
for _s in SEGS:
    for _p in _s["p"]:
        if _p and _p["f"] in CAPS:
            _p["z"] = max(_p.get("z", 1.0), 1.25); _p["cy"] = min(_p.get("cy", 0.40), 0.40)
