"""EDL da Retrospectiva SIMESPI 2026 — versão principal 16:9.
Somente vídeos FINALIZADOS (pasta entregue pelo cliente). Tempos em segundos.
Compasso da trilha = 2,5 s; blocos alinhados à grade."""
P = "01_Posse_POSSE FESTIVA 2026 - SIMESPI"; CP = "02_CoplaCampo"; AL = "03_Podcast_02. Aline - CORTE 2 V2"; MA = "03_Podcast_02. Maryse - CORTE 1 v2"
CO = "04_CORECON V2"; J1 = "05_Jornada Juridica D1 - V1"; J2 = "05_Jornada Juridica D2 - V2"; PR = "06_35 anos PodCast - Presidentes corte"
AN = "06_Aniversario V2"; BR = "07_Reuniao com Vice-presidente V2"; IA = "08_Industria do Amanha V2"; CC = "09_Congracerva"; FC = "10_Dia das criancas"
OR = "11_Outubro Rosa V2"; AP = "12_APEX V2"; CE = "13_Celebra"; NA = "14_Novembro Azul V2"
PR_IN = (0, 652, 1080, 608)   # janela do vídeo horizontal (mesa redonda) dentro da moldura vertical

SEGS, SPEECH, GFX, MARK = [], [], [], []
T = [0.0]
def v(f, i, **k): d = dict(f=f, i=i); d.update(k); return d
def seg(d, lay, *panels, st=0.0, note=""):
    SEGS.append(dict(t=round(T[0], 3), d=d, lay=lay, p=list(panels), stagger=st, note=note)); T[0] += d; return SEGS[-1]
def say(t0, f, a, b, who="", g=1.0, text=""): SPEECH.append(dict(t0=round(t0, 3), f=f, a=a, b=b, who=who, g=g, text=text))
def sync(f, speech_t0, a, seg_t, **k):
    """painel de quem fala, sincronizado com o áudio que começa em speech_t0 (fonte em 'a')."""
    return v(f, a + (seg_t - speech_t0), **k)
def gfx(kind, t0, dur, *args, **kw): GFX.append(dict(kind=kind, t0=round(t0, 3), d=dur, args=args, kw=kw))
def mark(name): MARK.append((round(T[0], 3), name))

# ============ 1. ABERTURA (0–15) ============
mark("Abertura")
seg(3.0, "full", v(CE, 0.4, z=1.15, cy=0.45))
gfx("year_open", 0.25, 2.75)
seg(1.25, "tri", v(FC, 9.2), v(BR, 57.0), v(AP, 75.0), st=0.08)
seg(1.25, "tri", v(IA, 0.4), v(P, 210.4), v(CC, 147.0), st=0.08)
seg(1.25, "tri", v(OR, 30.2), v(J1, 33.0), v(CP, 6.0), st=0.08)
seg(1.25, "tri", v(NA, 15.4), v(AN, 27.0), v(FC, 72.0), st=0.08)
seg(4.0, "full", v(CE, 87.0, cy=0.4))
gfx("statement", 7.2, 3.6, [("Um ano de representatividade,", "bold"), ("transformação e conquistas.", "serif")])
seg(3.0, "full", v(CE, 93.2, cy=0.45, z=1.1))
gfx("logo35_center", 11.1, 3.9)

# ============ 2. REPRESENTATIVIDADE (15–55) ============
mark("Representatividade — Posse da Diretoria")
seg(2.5, "tri", v(P, 87.0), v(P, 60.5), v(P, 33.0), st=0.1)
gfx("chapter", 15.0, 2.6, "01", "Representatividade", "A voz da indústria onde as decisões acontecem")
S1 = 17.6; say(S1, P, 0.0, 16.2, "Paulo Estevam Camargo (Posse)", text="Assumir a presidência do SIMESPI não é apenas um passo institucional na minha trajetória nessa entidade. É um momento pessoal muito importante que carrega história, aprendizados e, sobretudo, compromisso com o futuro.")
seg(6.0, "duo", v(P, 15.4), v(P, 62.6), st=0.0)
gfx("event_label", 18.0, 4.6, "Posse da Diretoria", "27 de janeiro")
t = T[0]; seg(10.0, "wide_r", sync(P, S1, 0.0, t, z=1.25, cy=0.30), v(P, 107.0))
gfx("gc", t + 0.4, 4.2, "Paulo Estevam Camargo", "Presidente do SIMESPI")

mark("Missão a Brasília")
S2 = T[0] + 0.3
say(S2, BR, 0.0, 4.95, "Paulo Estevam Camargo (Brasília)", text="Acabamos de sair da reunião com o vice-presidente Geraldo Alckmin")
say(S2 + 5.3, BR, 15.72, 22.02, "Paulo Estevam Camargo (Brasília)", text="marcamos aí o posicionamento do SIMESPI na defesa das empresas associadas, das empresas exportadoras")
seg(3.5, "tri", v(BR, 3.0), v(BR, 0.6), v(BR, 15.0), st=0.1)
gfx("event_label", T[0] - 3.3, 5.0, "Missão a Brasília", "10 de agosto  •  Reunião com o vice-presidente Geraldo Alckmin")
seg(4.0, "wide_l", v(BR, 66.0, cx=0.45), v(BR, 57.0))
seg(4.0, "duo", v(BR, 180.2, cy=0.55), v(BR, 120.5))

mark("ApexBrasil — Conexões Produtivas")
SA = T[0] + 0.4
say(SA, AP, 27.4, 39.9, "Paulo Estevam Camargo (ApexBrasil)", text="Essa parceria com o SIMESPI, com a ApexBrasil, com o Ministério do Desenvolvimento e Comércio, é fundamental para auxiliar as empresas que estão sendo afetadas e também abrir novas oportunidades para as empresas que gostariam de exportar.")
t = T[0]; seg(3.4, "wide_r", sync(AP, SA, 27.4, t, z=1.25, cy=0.30), v(AP, 72.3))
gfx("event_label", t + 0.3, 4.6, "ApexBrasil  •  Conexões Produtivas", "29 de outubro  •  Sede do SIMESPI")
seg(4.6, "tri", v(AP, 0.3), v(AP, 78.0), v(AP, 33.2), st=0.1)
gfx("number", T[0] - 4.3, 4.0, "188", "empresas inscritas")
seg(4.8, "wide_l", v(AP, 75.2), v(AP, 36.0))

# ============ 3. CONHECIMENTO E DESENVOLVIMENTO (55–95) ============
mark("Conhecimento — COPLACAMPO")
seg(2.5, "tri", v(CO, 12.2), v(J1, 54.0), v(CC, 30.2), st=0.1)
gfx("chapter", T[0] - 2.5, 2.6, "02", "Conhecimento", "Informação que fortalece as decisões da indústria")
seg(3.0, "full", v(CP, 3.2, cy=0.5))
gfx("event_label", T[0] - 2.8, 5.6, "COPLACAMPO 2026", "27 de fevereiro")
seg(3.0, "tri", v(CP, 12.2), v(CP, 63.0), v(CP, 99.0), st=0.1)

mark("Reforma Tributária com CORECON-SP")
S3 = T[0] + 0.2
say(S3, CO, 45.7, 54.0, "Convidado CORECON-SP", text="A gente precisava de verdade da reforma tributária. O Brasil tem um dos piores sistemas tributários do mundo e precisa modificar esse quadro.")
seg(4.5, "duo", v(CO, 3.2), v(CO, 48.6))
gfx("event_label", T[0] - 4.3, 5.0, "Reforma Tributária com CORECON-SP", "17 de junho")
seg(4.5, "tri", v(CO, 54.0), v(CO, 15.2), v(CO, 30.4))

mark("Jornada Jurídica")
S4 = T[0] + 0.3
say(S4, J1, 90.0, 96.5, "Convidado Jornada Jurídica", text="É um evento que já criou uma tradição realmente, até pela relevância que ele tem e sempre abordando assuntos de muita importância.")
seg(3.5, "tri", v(J1, 0.6), v(J1, 48.0), v(J2, 102.0), st=0.1)
gfx("event_label", T[0] - 3.3, 5.0, "Jornada Jurídica", "18 e 19 de junho  •  dois dias de programação")
seg(3.5, "duo", v(J2, 96.2), v(J1, 99.0))

mark("Podcast Opinião Empresarial")
S5 = T[0] + 2.6
say(S5, AL, 104.0, 109.6, "Aline (Podcast)", text="Minha mensagem é que apostem realmente nas mulheres e deem oportunidade. Porque a gente precisa só de uma oportunidade.")
seg(2.5, "tri", v(MA, 60.0, cy=0.42), v(AL, 60.0, cy=0.42), v(MA, 90.0, cy=0.42), st=0.1)
gfx("event_label", T[0] - 2.3, 4.6, "Podcast Opinião Empresarial", "Março a outubro  •  21 vídeos publicados")
t = T[0]; seg(6.0, "wide_l", v(AL, 80.0, cy=0.85, z=1.0), sync(AL, S5, 104.0, t, cy=0.40))
gfx("gc", t + 1.0, 4.0, "Aline Santos", "Grupo Exal  •  Podcast Opinião Empresarial")

mark("CongreCerva")
seg(3.0, "tri", v(CC, 3.2), v(CC, 45.2, cy=0.35), v(CC, 147.2), st=0.1)
gfx("event_label", T[0] - 2.8, 4.8, "CongreCerva", "3ª edição  •  Cadeia produtiva cervejeira")
seg(2.8, "duo", v(CC, 33.2, cy=0.4), v(CC, 63.2, cy=0.4))

# ============ 4. PESSOAS E COMUNIDADE (95–135) ============
mark("Pessoas — Indústria do Amanhã")
seg(2.5, "tri", v(FC, 3.0), v(IA, 24.2), v(OR, 45.2), st=0.1)
gfx("chapter", T[0] - 2.5, 2.6, "03", "Pessoas e comunidade", "Uma indústria que transforma vidas")
S8 = T[0] + 0.3
say(S8, IA, 31.7, 39.8, "Estudante (Indústria do Amanhã)", text="Para quem quer ingressar na indústria, os jovens que querem ingressar na indústria, o SIMESPI é um ótimo começo para quem quer ingressar.")
seg(4.0, "tri", v(IA, 0.6), v(IA, 9.2, cy=0.4), v(IA, 66.2, cy=0.4), st=0.1)
gfx("event_label", T[0] - 3.8, 4.6, "Indústria do Amanhã", "18 de agosto")
t = T[0]; seg(4.0, "wide_l", v(IA, 105.2, cy=0.45), sync(IA, S8, 31.7, t, cy=0.36, z=1.15))
gfx("number", T[0] - 3.8, 3.6, "100", "estudantes")

mark("4ª Festa das Crianças")
seg(4.0, "full", v(FC, 165.0, cy=0.55))
gfx("event_label", T[0] - 3.8, 5.0, "4ª Festa das Crianças", "12 de outubro  •  Engenho Central  •  SIMESPI e Acipi")
seg(3.5, "tri", v(FC, 72.4), v(FC, 117.0), v(FC, 141.2), st=0.08)
gfx("number", T[0] - 3.3, 3.4, "12 mil", "pessoas, aproximadamente")
seg(3.5, "tri", v(FC, 69.0), v(FC, 0.3), v(FC, 102.0), st=0.08)

mark("Outubro Rosa")
SO = T[0] + 2.0
say(SO, OR, 40.9, 46.0, "Daniela Couper (Outubro Rosa)", text="porque o cuidado e o cuidar de si começa com uma pausa.")
seg(4.0, "tri", v(OR, 18.2), v(OR, 27.0), v(OR, 30.0), st=0.1)
gfx("event_label", T[0] - 3.8, 4.8, "Outubro Rosa", "Prevenção e cuidado com a saúde da mulher")
t = T[0]; seg(4.3, "duo", sync(OR, SO, 40.9, t, cy=0.35), v(OR, 84.2))

mark("Novembro Azul COMESPI")
SN = T[0] + 0.8
say(SN, NA, 53.4, 59.4, "Fabrício Dorigati (Novembro Azul)", text="Nós homens falamos muito pouco disso, muitas vezes fugimos inclusive a respeito disso,")
t = T[0]; seg(4.0, "duo", v(NA, 18.2), sync(NA, SN, 53.4, t, cy=0.32, z=1.1))
gfx("event_label", t + 0.2, 4.6, "Novembro Azul  •  COMESPI", "19 de novembro  •  Masculinidades e a saúde integral do homem")
seg(4.0, "tri", v(NA, 48.2), v(NA, 60.2, cy=0.3), v(NA, 63.2, cy=0.3), st=0.1)

# ============ 5. 35 ANOS (135–165) ============
mark("35 anos — História e fundadores")
seg(2.5, "full", v(PR, 6.3, rect=PR_IN))
gfx("chapter", T[0] - 2.5, 2.6, "04", "35 anos", "Uma história construída por muitas mãos")
S6 = T[0] + 0.3
say(S6, PR, 19.66, 22.70, "Fundador (mesa dos ex-presidentes)", text="Eu acho que sempre quando a gente tem um problema a gente se une, essa é a verdade.")
say(S6 + 3.4, PR, 54.98, 62.54, "Ex-presidente (mesa)", text="Nós conseguimos crescer o número de associados, crescemos a receita, continuamos com o trabalho.")
t = T[0]; seg(3.4, "full", sync(PR, S6, 19.66, t, rect=PR_IN, cy=0.35, z=1.15))
gfx("event_label", t + 0.2, 4.6, "35 anos  •  História e fundadores", "3 de julho  •  Opinião Empresarial especial")
seg(7.6, "full", v(PR, 63.0, rect=PR_IN, cy=0.4, z=1.1))

mark("Aniversário de 35 anos")
S7 = T[0] + 0.4
say(S7, AN, 0.0, 14.5, "Paulo Estevam Camargo (35 anos)", text="Nesses 35 anos enfrentamos desafios, celebramos conquistas e vemos nossa indústria crescer e se transformar. E o SIMESPI esteve presente em cada etapa, sempre ao lado das empresas,")
t = T[0]; seg(7.0, "wide_r", sync(AN, S7, 0.0, t, cy=0.35, z=1.1), v(AN, 30.2))
gfx("event_label", t + 0.3, 4.8, "Aniversário de 35 anos", "4 de julho  •  Celebração na sede")
seg(4.0, "tri", v(AN, 24.2), v(AN, 48.2), v(AN, 90.0), st=0.1)
seg(3.5, "duo", v(AN, 36.2), v(AN, 84.2, cy=0.25, top=0.0))

# ============ 6. CELEBRA E ENCERRAMENTO (165–206) ============
mark("Celebra SIMESPI")
seg(3.0, "tri", v(CE, 3.2), v(CE, 6.2), v(CE, 12.2), st=0.1)
gfx("event_label", T[0] - 2.8, 4.6, "Celebra SIMESPI", "14 de novembro  •  Golden Hall")
CELEBRA_START = T[0]
SC = T[0] + 0.2
say(SC, CE, 44.8, 50.9, "Paulo Estevam Camargo (Celebra)", text="Se os desafios foram grandes, nossa disposição para enfrentá-los foi ainda maior.")
t = T[0]; seg(6.6, "wide_r", sync(CE, SC, 44.8, t, z=1.8, cy=0.28, top=0.0), v(CE, 33.2))
SD = T[0] + 0.3
say(SD, CE, 63.5, 73.8, "Paulo Estevam Camargo (Celebra)", text="Gratidão pela confiança das empresas associadas, pelo apoio dos nossos parceiros e pelo empenho de todos que ajudam a fortalecer nossa entidade.")
seg(3.5, "tri", v(P, 213.2), v(OR, 84.0), v(FC, 162.2, cy=0.25, top=0.0), st=0.08)
seg(3.5, "tri", v(AN, 90.2), v(CE, 30.2), v(AP, 123.0), st=0.08)
seg(3.6, "duo", v(P, 210.2), v(CE, 84.2))
SE = T[0] + 0.2
say(SE, CE, 73.8, 81.8, "Paulo Estevam Camargo (Celebra)", text="Quando a indústria se une, sua voz ganha força. E quando essa união se transforma em ação, os resultados aparecem.")
seg(2.0, "tri", v(BR, 183.0), v(CO, 21.0, cy=0.35), v(IA, 75.2), st=0.06)
seg(2.0, "tri", v(J2, 81.2), v(CP, 9.2), v(CC, 120.2), st=0.06)
seg(2.0, "tri", v(FC, 150.2), v(AP, 84.2), v(NA, 63.0, cy=0.3), st=0.06)
seg(2.2, "full", v(FC, 24.0, cy=0.55))
SF = T[0] + 0.2
say(SF, AN, 65.5, 73.4, "Paulo Estevam Camargo (35 anos)", text="Mais do que celebrar a data, celebramos as pessoas, as parcerias e a confiança que construíram essa trajetória.")
seg(4.0, "full", v(CE, 28.8, cy=0.4))
seg(4.2, "duo", v(CE, 35.0, cy=0.45), v(CE, 21.0, cy=0.4))
gfx("statement", T[0] - 3.9, 3.9, [("35 anos", "caps"), ("construindo histórias.", "serif")])
seg(4.4, "full", v(CE, 100.6, cy=0.45, z=1.1))
gfx("statement", T[0] - 4.3, 4.4, [("Juntos, fortalecendo a indústria", "bold"), ("e construindo o futuro.", "serif")])
mark("Assinatura")
SIG = T[0]; seg(6.0, "full", v(CE, 16.0))   # sob a cartela branca (coberta)
gfx("signature", SIG, 6.0)
END = round(T[0], 3)
WM = (15.0, SIG - 0.2)
_m = dict((n.split(" — ")[0], t) for t, n in MARK)
B2, B3, B4, B5, B6 = _m["Conhecimento"], _m["Pessoas"], _m["35 anos"], _m["Celebra SIMESPI"], SIG
MUSIC_SECT = [[0, B2, 1], [B2, B4, 2], [B4, B5, 3], [B5, SIG, 3], [SIG, END, 4]]
HITS = [15.0, B2, B3, B4, SE]
WHOOSH = [15.0, B2, B3, B4, B5]

# fontes cujas edições têm legenda queimada na base: recorte que exclui a faixa da legenda
CAPS = {CP, CC, IA}
for _s in SEGS:
    for _p in _s["p"]:
        if _p and _p["f"] in CAPS:
            _p["z"] = max(_p.get("z", 1.0), 1.25); _p["cy"] = min(_p.get("cy", 0.40), 0.40)
