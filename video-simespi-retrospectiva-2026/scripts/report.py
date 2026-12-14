"""Gera os documentos de apoio a partir da EDL real (tabela dos 14 acontecimentos, decupagem, falas, roteiro)."""
import os, sys, csv
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import edl as E, edl_t as TZ
OUT = sys.argv[1]
def tc(t): m, s = divmod(t, 60); return f"{int(m)}:{s:04.1f}"
D = "https://drive.google.com/file/d/"
IG = "https://www.instagram.com/reel/"
EV = [  # (nº, acontecimento, data, arquivos usados [(arquivo, id Drive)], versões encontradas/observação, instagram, marcador)
 (1, "Posse da Diretoria 2026-2028", "27/01", [("POSSE FESTIVA 2026 - SIMESPI.mp4", "1VFJ6t9lfFWf6J4i9T0MWfzqqAysfiIHB")],
  "Existe também a versão “(legendado)” (26/01): é a mesma edição em outro formato. Usada a versão sem legenda, sem GC queimado no trecho escolhido.", IG + "DUBEZQNjRnn/", "Representatividade — Posse da Diretoria"),
 (2, "COPLACAMPO 2026", "27/02", [("CoplaCampo.mp4", "1TcWskA3JLmzYZWDLn-yWnvhUrDrVaeR2")],
  "Versão única (720×1280). Legenda antiga queimada na base: recorte exclui a faixa.", IG + "DVRp370lbSa/", "Conhecimento — COPLACAMPO"),
 (3, "Podcast Opinião Empresarial", "mar–out (21 vídeos)", [("02. Aline - CORTE 2 V2.mp4", "1A3nMuodg5pvyfZj7LMEd6UbqVxPLHVGy"), ("02. Maryse - CORTE 1 v2.mp4", "1syXxTSDMXv4roLylraxAU8IgyAlx5EfU")],
  "Aline: V2 substitui “CORTE 2” (V1). Maryse: v2. Estreia com o presidente (04/03) e cortes de abr–out não localizados como finalizados na pasta recebida.", "lista de 21 links no PDF (p. 6)", "Podcast Opinião Empresarial"),
 (4, "Reforma Tributária com CORECON-SP", "17/06", [("CORECON V2.mp4", "14PT8zGvndHFRIZYXei9oogVjTsiv8IVj")], "V2 (última).", IG + "DZsak-mwIu-/", "Reforma Tributária com CORECON-SP"),
 (5, "Jornada Jurídica 2026 (2 dias)", "18 e 19/06", [("Jornada Juridica D1 - V1.mp4", "1T3llCm6Q9ybEXItgISniRzWryx94UlyI"), ("Jornada Juridica D2 - V2.mp4", "1uOomZTcwZfjpvTj47KXaFbDy-8EJo8sl")],
  "D1: V1 é a única versão recebida. D2: V2.", IG + "DZxl_gyhxIn/ e " + IG + "DZvgri-MoHI/", "Jornada Jurídica"),
 (6, "35 anos do SIMESPI", "03/07, 07/07, 13/07", [("35 anos PodCast - Presidentes corte.mp4", "1xPFE9Z-rN9CS9rmZ29yf_g93GVGpCMg_"), ("Aniversário V2.mp4", "1lJvTBc2XXvJ4p13-CzBsOmxSfnGkjihZ")],
  "Vídeo do telão (2688×672) avaliado e não usado (formato panorâmico sem planos aproveitáveis). CHURRASCO (07/07) NÃO LOCALIZADO entre os finalizados.", IG + "DavRY5tsie6/ • " + IG + "DagrCZnNeL0/ • " + IG + "DaWJo5usHLp/", "35 anos — História e fundadores"),
 (7, "Missão a Brasília (Alckmin)", "10/08", [("Reunião com Vice-presidente V2.mp4", "1uFAu_9nEvw7X4oeOkoX3s8wKgybVcS-H")], "V2.", IG + "DdpGBynJ2F3/", "Missão a Brasília"),
 (8, "Indústria do Amanhã", "18/08", [("Indústria do Amanhã V2.mp4", "1uOw2Z53unuEa-prnxQRKIA6topGTaEjc")], "V2. Legenda queimada na base: recorte exclui a faixa.", IG + "DcMoFimAWqE/ (atribuído pela cronologia dos posts; conferir)", "Pessoas — Indústria do Amanhã"),
 (9, "CongreCerva 2026 (3ª edição)", "24/09 (post TBT)", [("Congracerva.mp4", "1oJ_-2eqqv2uAXZ58biWlmAMe4mL2VBmK")], "Versão única. Data do post é TBT: no vídeo aparece “3ª edição” em vez de data.", IG + "DdreT8cvqqI/", "CongreCerva"),
 (10, "4ª Festa das Crianças", "12/10 (post 22/10)", [("Dia das crianças.mp4", "1kt2uFdxcCxUkcwX-ELvs7ixnNbkzqwrv")], "A versão “Story” é outro formato da mesma edição (não usada).", IG + "Dezh52CPKas/ (atribuído pela cronologia dos posts; conferir)", "4ª Festa das Crianças"),
 (11, "Outubro Rosa", "outubro", [("Outubro Rosa V2 .mp4", "1WrZBqGZQWhX1hE_ift25ggsoIZSfbbo_")], "V2.", "link não consta no PDF de aprovação", "Outubro Rosa"),
 (12, "ApexBrasil — Conexões Produtivas", "29/10", [("APEX V2.mp4", "151jR4JxgxyWC8IIkftPlD47j4Wjy4rOU")], "V2. Número usado: 188 empresas INSCRITAS (conforme PDF).", IG + "DftapqPgssQ/", "ApexBrasil — Conexões Produtivas"),
 (13, "Celebra SIMESPI 2026", "14/11", [("Celebra (mp4, 720×1280 60p)", "19dknE3XZeX2XvFSLR66mkXtqgRXoGvaL")], "Versão única. Discurso do presidente tem legenda queimada: usado o áudio, com imagem coberta ou recortada acima da legenda.", IG + "DfF-6wjBo8D/", "Celebra SIMESPI"),
 (14, "Novembro Azul — COMESPI", "19/11", [("Novembro Azul V2.mp4", "15IUsxCu9AwIPlfvYhXwx9tJaJDMhRxN5")], "V2 substitui “NovAzul_FABRICIO - NOVEMBRO AZUL” (478×850).", IG + "Df69IpUBS0D/ (atribuído pela cronologia dos posts; conferir)", "Novembro Azul COMESPI"),
]
marks = dict((n, t) for t, n in E.MARK); order = [t for t, n in E.MARK]
def span(name):
    t = marks[name]; nxt = min([x for x in order if x > t] + [E.END]); return f"{tc(t)}–{tc(nxt)}"
sp_by = {}
for s in E.SPEECH:
    tag = next((n for t, n in sorted(E.MARK, reverse=True) if t <= s["t0"] + 0.01), "")
    sp_by.setdefault(tag, []).append(s)
L = ["# 01 — Mapeamento dos materiais\n",
     "Fonte: somente vídeos **editados e finalizados**. Nenhum material bruto foi usado. Quando havia mais de uma versão, foi usada a mais recente (V2 > V1);",
     "versões de formato (legendado, story) não foram tratadas como versões novas.\n",
     "Pasta recebida: Drive “FEITO” (12VfD339hf9FgzXqiG2Jo1kZ_1bdgIErS); Posse e Podcast vieram das pastas de export de #2026 no mesmo Drive.\n",
     "| # | Acontecimento | Data | Arquivo usado (Drive) | Versões / observações | Instagram | Minutagem na retrospectiva | Falas usadas |", "|---|---|---|---|---|---|---|---|"]
for (n, name, dt, files, obs, ig, mk) in EV:
    fl = "<br>".join(f"[{f}]({D}{i}/view)" for f, i in files)
    falas = "<br>".join(f"{s['who']}: “{s['text'][:70]}…”" for s in sp_by.get(mk, [])) or "—"
    if n == 6: falas = "<br>".join(f"{s['who']}: “{s['text'][:70]}…”" for s in sp_by.get(mk, []) + sp_by.get("Aniversário de 35 anos", []))
    if n == 13: falas = "<br>".join(f"{s['who']}: “{s['text'][:70]}…”" for s in sp_by.get(mk, []))
    mm = span(mk) + (" e " + span("Aniversário de 35 anos") if n == 6 else "")
    L.append(f"| {n} | {name} | {dt} | {fl} | {obs} | {ig} | {mm} | {falas} |")
L += ["\n**Excluídos (conforme aprovação):** Boteco da Imprensa, Termo de Cooperação, Feira de Benefícios Dedini, Visita ao Instituto Formar, cursos, eleições, reportagens de emissoras, influenciadores e collabs.",
      "Também fora: “REVISTA V1” e “SIMESPI_DamaBier_lancamento_v10 REDES” (não são acontecimentos aprovados) e “COMESPI 15 ANOS V4” (era só exemplo de versionamento).\n",
      "## Pendências", "- **35 anos — churrasco (07/07):** vídeo finalizado não localizado. O bloco 35 anos usa o vídeo de história/fundadores e a celebração na sede.",
      "- **Podcast:** estreia com o presidente (04/03) e cortes de abril a outubro não estavam entre os finalizados recebidos. Usados os cortes de Aline Santos (V2) e Maryse (v2).",
      "- **Datas:** “24/09” do CongreCerva é data do post (TBT) e “22/10” da Festa é data do post (festa em 12/10). No vídeo, a Festa aparece com 12/10 e o CongreCerva como “3ª edição”.",
      "- **Celebração na sede dos 35 anos:** o PDF cita 04/07 como data do encontro (post de 13/07); no vídeo aparece “4 de julho”.",
      "- **Nomes não identificados:** os convidados do CORECON-SP e da Jornada Jurídica falam em off (sem GC), porque o trecho escolhido não permite confirmar quem fala.",
      "- **Trilha:** a trilha do vídeo é uma **trilha guia original** (composta por síntese, sem samples de terceiros). Deve ser trocada pelas faixas licenciadas que a Doc.Me escolher (ver 04).",
      "- **Instagram:** links por evento vêm do PDF de aprovação Na página 5 do PDF os links não têm legenda: Indústria do Amanhã, Festa e Novembro Azul foram atribuídos pela cronologia do ID dos posts e precisam ser conferidos. Outubro Rosa não tem link no PDF."]
os.makedirs(f"{OUT}/01_Mapeamento_dos_materiais", exist_ok=True)
open(f"{OUT}/01_Mapeamento_dos_materiais/MAPEAMENTO.md", "w").write("\n".join(L) + "\n")

# 02 decupagem
os.makedirs(f"{OUT}/02_Selecao_de_imagens", exist_ok=True)
with open(f"{OUT}/02_Selecao_de_imagens/DECUPAGEM_16x9.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["inicio", "fim", "layout", "painel", "arquivo_finalizado", "entrada_s", "saida_s", "zoom", "centro_x", "centro_y"])
    for sg in E.SEGS:
        for k, p in enumerate(sg["p"]):
            if not p: continue
            w.writerow([tc(sg["t"]), tc(sg["t"] + sg["d"]), sg["lay"], k + 1, p["f"], round(p["i"], 2), round(p["i"] + sg["d"], 2), p.get("z", 1.0), p.get("cx", 0.5), p.get("cy", 0.5)])
open(f"{OUT}/02_Selecao_de_imagens/LEIA-ME.md", "w").write(
    "# 02 — Seleção de imagens\n\n`DECUPAGEM_16x9.csv`: cada plano da versão principal, com o vídeo finalizado de origem, entrada e saída (segundos) e reenquadramento.\n\n"
    "Layouts: `full` (tela cheia), `duo`/`tri` (2 ou 3 painéis verticais lado a lado), `wide_l`/`wide_r` (painel largo + painel vertical).\n"
    "Os vídeos de origem são verticais; na 16:9 eles aparecem em painéis para manter a resolução nativa, sem fundo desfocado.\n"
    "Corte superior de 16% em todos os verticais para tirar o selo “35” que já vinha nas edições; legendas queimadas (COPLACAMPO, CongreCerva, Indústria do Amanhã) ficam fora do recorte.\n\n"
    "As folhas de contato (1 quadro a cada 3 s de cada vídeo finalizado) estão em `folhas_de_contato/`.\n")
# 03 falas
os.makedirs(f"{OUT}/03_Selecao_de_falas", exist_ok=True)
F = ["# 03 — Seleção de falas\n", "Falas reais, sem alteração de sentido. Voz isolada da trilha original de cada vídeo com separação por IA (Demucs, modelo htdemucs).",
     "Quando uma fala foi encurtada, o corte é entre frases inteiras, na ordem original.\n",
     "| Na retrospectiva | Quem | Vídeo de origem | TC origem | Texto |", "|---|---|---|---|---|"]
for s in E.SPEECH:
    F.append(f"| {tc(s['t0'])}–{tc(s['t0'] + s['b'] - s['a'])} | {s['who']} | {s['f']} | {tc(s['a'])}–{tc(s['b'])} | {s['text']} |")
F += ["\n## Teaser 9:16", "| No teaser | Quem | Vídeo de origem | TC origem | Texto |", "|---|---|---|---|---|"]
for s in TZ.SPEECH:
    F.append(f"| {tc(s['t0'])}–{tc(s['t0'] + s['b'] - s['a'])} | {s['who']} | {s['f']} | {tc(s['a'])}–{tc(s['b'])} | {s['text']} |")
open(f"{OUT}/03_Selecao_de_falas/FALAS.md", "w").write("\n".join(F) + "\n")
# roteiro
txt = {"year_open": lambda a: "2026 / RETROSPECTIVA SIMESPI", "statement": lambda a: " ".join(x for x, _ in a[0]), "logo35_center": lambda a: "[selo SIMESPI 35 anos]",
       "chapter": lambda a: f"{a[0]} {a[1].upper()} — {a[2]}", "event_label": lambda a: f"{a[0]} | {a[1]}", "number": lambda a: f"{a[0]} {a[1]}",
       "gc": lambda a: f"GC: {a[0]} — {a[1]}", "signature": lambda a: "Assinatura: SIMESPI + 35 anos + www.simespi.com.br"}
R = ["# Roteiro executado — Retrospectiva SIMESPI 2026 (16:9)\n", f"Duração: {tc(E.END)}. Conceito: *35 anos de história. Um presente de conquistas. Um futuro de possibilidades.*\n",
     "Fio condutor sem locução nova: as falas do presidente Paulo Estevam Camargo (Posse → Brasília → Apex → 35 anos → Celebra) costuram os blocos; convidados e participantes entram como testemunhos curtos.\n"]
items = [(t, "BLOCO", n) for t, n in E.MARK] + [(g["t0"], "TELA", txt[g["kind"]](g["args"])) for g in E.GFX] + [(s["t0"], "FALA", f"{s['who']}: “{s['text']}”") for s in E.SPEECH]
for t, k, x in sorted(items, key=lambda z: (z[0], {"BLOCO": 0, "TELA": 1, "FALA": 2}[z[1]])):
    R.append(f"\n## {tc(t)} — {x}" if k == "BLOCO" else f"- `{tc(t)}` **{k}** {x}")
R += ["\n## Trilha (atmosferas)"] + [f"- {tc(a)}–{tc(b)}: " + {1: "Impacto e protagonismo (pulso de cordas, percussão)", 2: "Desenvolvimento e pessoas (piano, cordas suaves, pulso leve)", 3: "Legado e celebração (piano, cordas amplas em crescendo)", 4: "Resolução na assinatura"}[m] for a, b, m in E.MUSIC_SECT]
os.makedirs(f"{OUT}/09_Relatorio_de_execucao", exist_ok=True)
open(f"{OUT}/09_Relatorio_de_execucao/ROTEIRO_EXECUTADO.md", "w").write("\n".join(R) + "\n")
print("ok")
